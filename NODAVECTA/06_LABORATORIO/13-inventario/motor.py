"""Demo 13 · Existencias: calcula stock y consumo, punto de pedido y propuestas de compra por proveedor."""
import math
from datetime import timedelta
from comun.base import (EntradaInvalida, numero, fecha, euros, leer_csv, escribir_csv, sha, tabla, cifra)
from comun import pdf

META = {
    'slug': '13-inventario', 'nombre': 'Control de existencias y reposición',
    'problema': 'Se compra por intuición: faltan unas referencias y sobran otras.',
    'que_hace': 'Calcula existencias desde los movimientos, estima el consumo, detecta roturas previstas y prepara pedidos para aprobar.',
    'entrada': 'productos.csv (sku;nombre;proveedor;stock_inicial;coste;plazo_dias;lote) y movimientos.csv (fecha;sku;tipo;cantidad).',
    'extensiones': ['.csv'],
    'limitaciones': ['Consumo medio de los últimos 30 días; no modela estacionalidad.', 'Los pedidos se generan como borrador: no se envían.'],
}
VENTANA, COLCHON_DIAS, OBJETIVO_DIAS, LIMITE_AUTO = 30, 5, 30, 500.0

def motor(ctx):
    prod = {}
    filas = leer_csv(ctx.entrada / 'productos.csv')
    for i, p in enumerate(filas, 2):
        try:
            prod[p['sku']] = {'sku': p['sku'], 'nombre': p['nombre'], 'proveedor': p['proveedor'], 'stock': numero(p['stock_inicial']),
                              'coste': numero(p['coste']), 'plazo': numero(p['plazo_dias']), 'lote': max(1, numero(p['lote'])), 'salidas': []}
        except (KeyError, ValueError) as e:
            ctx.excepcion(f'productos:{i}', f'producto no válido: {e}', str(p)[:150], aprobable=False)
    movs = leer_csv(ctx.entrada / 'movimientos.csv')
    validos = []
    for i, m in enumerate(movs, 2):
        try:
            f, q, tipo = fecha(m['fecha']), numero(m['cantidad']), m['tipo'].lower()
            if m['sku'] not in prod: raise ValueError(f"SKU desconocido {m['sku']}")
            if tipo not in ('entrada', 'salida') or q <= 0: raise ValueError('tipo o cantidad no válidos')
            validos.append((f, m['sku'], tipo, q))
        except (KeyError, ValueError) as e:
            ctx.excepcion(f'movimientos:{i}', str(e), str(m)[:150], aprobable=False)
    if not validos:
        raise EntradaInvalida('no hay movimientos válidos')
    corte = max(v[0] for v in validos)
    for f, sku, tipo, q in sorted(validos):
        p = prod[sku]
        p['stock'] += q if tipo == 'entrada' else -q
        if tipo == 'salida' and f > corte - timedelta(VENTANA):
            p['salidas'].append(q)
    estado, pedidos = [], {}
    for p in prod.values():
        diario = sum(p['salidas']) / VENTANA
        punto = math.ceil(diario * (p['plazo'] + COLCHON_DIAS))
        cobertura = p['stock'] / diario if diario else None
        if p['stock'] < 0:
            ctx.excepcion(p['sku'], 'existencias negativas: falta registrar una entrada', f"{p['nombre']}: {p['stock']:g}", aprobable=False)
            sit, pedir = 'Dato incoherente', 0
        elif p['stock'] <= punto and diario > 0:
            pedir = math.ceil(max(diario * (p['plazo'] + OBJETIVO_DIAS) - p['stock'], 0) / p['lote']) * p['lote']
            sit = 'Rotura prevista' if cobertura < p['plazo'] else 'Pedir'
        else:
            pedir, sit = 0, 'Correcto' if diario else 'Sin rotación'
        estado.append([p['sku'], p['nombre'], f"{p['stock']:g}", f'{diario:.1f}'.replace('.', ','), f'{cobertura:.0f}' if cobertura is not None and cobertura >= 0 else '—', punto, f'{pedir:g}', sit])
        if pedir:
            pedidos.setdefault(p['proveedor'], []).append((p, pedir))
    resumen = []
    for prov, lineas in sorted(pedidos.items()):
        total = sum(p['coste'] * q for p, q in lineas)
        pid = 'PED-' + sha(prov + str([(p['sku'], q) for p, q in lineas]) + corte.isoformat())[:6].upper()
        st = 'Borrador listo'
        if total > LIMITE_AUTO:
            d = ctx.excepcion(pid, 'pedido por encima del límite: requiere aprobación', f'{prov}: {euros(total)} (límite {euros(LIMITE_AUTO)})', proveedor=prov, total=round(total, 2))
            st = 'Aprobado' if d == 'aprobar' else 'Rechazado' if d else 'Pendiente de aprobación'
        if st in ('Borrador listo', 'Aprobado'):
            pdf.documento(ctx.salida / f'{pid}.pdf', [pdf.p(f'Pedido {pid} (borrador, no enviado)', pdf.TITULO), pdf.p(f'Proveedor: {prov}\nFecha de corte: {corte:%d/%m/%Y}'), pdf.espacio(),
                pdf.tabla([['SKU', 'Producto', 'Cantidad', 'Coste', 'Importe']] + [[p['sku'], p['nombre'], f'{q:g}', euros(p['coste']), euros(p['coste'] * q)] for p, q in lineas] + [['', 'Total', '', '', euros(total)]], [60, 190, 60, 70, 80])])
        resumen.append([pid, prov, len(lineas), euros(total), st])
        ctx.log('pedido', f'{pid} {prov}: {st}', total=round(total, 2))
    cols = ['SKU', 'Producto', 'Stock', 'Consumo/día', 'Días de cobertura', 'Punto de pedido', 'Pedir', 'Situación']
    estado.sort(key=lambda x: (['Rotura prevista', 'Pedir', 'Dato incoherente', 'Correcto', 'Sin rotación'].index(x[7]), x[0]))
    escribir_csv(ctx.salida / 'situacion_stock.csv', cols, estado)
    return {'mensaje': f'Situación a {corte:%d/%m/%Y}.',
            'cifras': [cifra(len(prod), 'referencias'), cifra(sum(1 for e in estado if e[7] == 'Rotura prevista'), 'roturas previstas'), cifra(len(resumen), 'pedidos propuestos'), cifra(len(ctx.cola), 'por decidir o corregir')],
            'tablas': [tabla('Pedidos por proveedor', ['Pedido', 'Proveedor', 'Líneas', 'Importe', 'Estado'], resumen), tabla('Situación de existencias', cols, estado)]}
