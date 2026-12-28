"""Demo 09 · Conciliación bancaria: casa movimientos con facturas emitidas y deja las dudas a una persona."""
from itertools import combinations
import re
from comun.base import (EntradaInvalida, norm, numero, fecha, euros, leer_csv, escribir_csv, libro_excel, sha, tabla, cifra)

META = {
    'slug': '09-conciliacion', 'nombre': 'Conciliación bancaria',
    'problema': 'Puntear el extracto contra las facturas es lento y los cobros parciales o agrupados se atascan.',
    'que_hace': 'Casa por referencia, importe y nombre, detecta cobros agrupados y comisiones y propone las parejas dudosas.',
    'entrada': 'extracto.csv (fecha;concepto;importe) y facturas.csv (numero;fecha;cliente;total).',
    'extensiones': ['.csv'],
    'limitaciones': ['Solo cobros (importes positivos); los pagos se listan aparte.', 'Agrupaciones de hasta 3 facturas.',
                     'El extracto se exporta a CSV desde la banca online; no hay conexión bancaria.'],
}
TOLERANCIA_COMISION = 6.0
MAX_APUNTES = 1500          # filas por fichero
MAX_AGRUPABLES = 30         # facturas de un mismo cliente que se combinan

def cargar(ctx, nombre, campos):
    filas = leer_csv(ctx.entrada / nombre)
    if not filas or not set(campos) <= filas[0].keys():
        raise EntradaInvalida(f'{nombre} necesita las columnas {", ".join(campos)}')
    if len(filas) > MAX_APUNTES:
        raise EntradaInvalida(f'{nombre}: demasiadas filas (máximo {MAX_APUNTES})')
    return filas

def coincide_nombre(cliente, concepto):
    c = norm(concepto)
    pal = [p for p in re.findall(r'[a-zñ]{4,}', norm(cliente)) if p not in ('sociedad', 'limitada', 'ejemplo')]
    return bool(pal) and sum(p in c for p in pal) / len(pal) >= 0.5

def motor(ctx):
    movs, facts = [], {}
    for i, f in enumerate(cargar(ctx, 'facturas.csv', ['numero', 'fecha', 'cliente', 'total']), 2):
        try:
            if f['numero'] in facts:
                raise ValueError('número de factura repetido')
            facts[f['numero']] = {'numero': f['numero'], 'fecha': fecha(f['fecha']), 'cliente': f['cliente'], 'total': numero(f['total'])}
        except ValueError as e:
            ctx.excepcion(f'facturas:{i}', str(e), str(f)[:150], aprobable=False)
    for i, m in enumerate(cargar(ctx, 'extracto.csv', ['fecha', 'concepto', 'importe']), 2):
        try:
            movs.append({'id': f'M{i:03d}', 'fecha': fecha(m['fecha']), 'concepto': m['concepto'], 'importe': numero(m['importe'])})
        except ValueError as e:
            ctx.excepcion(f'extracto:{i}', str(e), str(m)[:150], aprobable=False)
    libres = dict(facts)
    casados, pagos, sin = [], [], []
    def casar(m, fs, metodo):
        for f in fs:
            libres.pop(f['numero'])
        dif = round(sum(f['total'] for f in fs) - m['importe'], 2)
        casados.append([m['id'], m['fecha'].isoformat(), m['concepto'], euros(m['importe']), ' + '.join(f['numero'] for f in fs), metodo, euros(dif) if dif else '—'])
        ctx.log('casado', f"{m['id']} -> {', '.join(f['numero'] for f in fs)} ({metodo})")
    pendientes = []
    for m in movs:  # 1ª pasada: referencia explícita
        if m['importe'] <= 0:
            pagos.append([m['fecha'].isoformat(), m['concepto'], euros(m['importe'])]); continue
        ref = [f for n, f in libres.items() if re.search(rf'(?<![A-Z0-9]){re.escape(n.upper())}(?!\d)', m['concepto'].upper())]
        if ref and abs(sum(f['total'] for f in ref) - m['importe']) < 0.005:
            casar(m, ref, 'referencia e importe')
        else:
            pendientes.append((m, ref))
    for m, ref in pendientes:  # 2ª pasada: nombre, grupos, comisiones
        ref = [f for f in ref if f['numero'] in libres]
        exactos = [f for f in libres.values() if abs(f['total'] - m['importe']) < 0.005]
        con_nombre = [f for f in exactos if coincide_nombre(f['cliente'], m['concepto'])]
        if len(con_nombre) == 1:
            casar(m, con_nombre, 'importe y nombre'); continue
        cli = [f for f in libres.values() if coincide_nombre(f['cliente'], m['concepto'])]
        grupos = [g for k in (2, 3) for g in combinations(sorted(cli, key=lambda f: f['fecha'])[:MAX_AGRUPABLES], k) if abs(sum(f['total'] for f in g) - m['importe']) < 0.005]
        if len(grupos) == 1:
            casar(m, list(grupos[0]), 'cobro agrupado'); continue
        propuesta = ref or con_nombre or exactos or [f for f in cli if 0 < f['total'] - m['importe'] <= TOLERANCIA_COMISION] or cli
        if propuesta:
            f0 = min(propuesta, key=lambda f: (abs(f['total'] - m['importe']), f['fecha']))
            dif = f0['total'] - m['importe']
            causa = 'varias facturas posibles' if len(propuesta) > 1 else ('posible comisión bancaria' if 0 < dif <= TOLERANCIA_COMISION else 'cobro parcial' if dif > 0 else 'importe distinto' if dif else 'mismo importe sin nombre ni referencia')
            d = ctx.excepcion(m['id'], causa, f"{m['concepto']} · {euros(m['importe'])} → propuesta {f0['numero']} ({f0['cliente']}, {euros(f0['total'])})",
                              movimiento=m['concepto'], importe=m['importe'], factura=f0['numero'])
            if d == 'aprobar':
                casar(m, [f0], 'aprobado por persona'); continue
        sin.append([m['id'], m['fecha'].isoformat(), m['concepto'], euros(m['importe'])])
    pend = [[f['numero'], f['fecha'].isoformat(), f['cliente'], euros(f['total'])] for f in libres.values()]
    c1 = ['Mov.', 'Fecha', 'Concepto', 'Importe', 'Factura(s)', 'Método', 'Diferencia']
    escribir_csv(ctx.salida / 'conciliados.csv', c1, casados)
    libro_excel(ctx.salida / 'conciliacion.xlsx', [('Conciliados', c1, casados), ('Cobros sin casar', ['Mov.', 'Fecha', 'Concepto', 'Importe'], sin),
                ('Facturas pendientes', ['Número', 'Fecha', 'Cliente', 'Total'], pend), ('Pagos', ['Fecha', 'Concepto', 'Importe'], pagos)])
    n_cobros = sum(1 for m in movs if m['importe'] > 0)
    return {'mensaje': f'{len(casados)} de {n_cobros} cobros conciliados.',
            'cifras': [cifra(f'{len(casados)}/{n_cobros}', 'cobros conciliados'), cifra(len(ctx.cola), 'por decidir'), cifra(euros(sum(f['total'] for f in libres.values())), 'pendiente de cobro')],
            'tablas': [tabla('Conciliados', c1, casados), tabla('Cobros sin casar', ['Mov.', 'Fecha', 'Concepto', 'Importe'], sin), tabla('Facturas pendientes de cobro', ['Número', 'Fecha', 'Cliente', 'Total'], pend)]}
