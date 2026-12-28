"""Demo 06 · Incidencias: prioridad por impacto y urgencia, equipo, plazo en horas laborables y escalado."""
import json, re
from datetime import datetime, timedelta, date, time
from comun.base import (EntradaInvalida, norm, sha, leer_texto, escribir_csv, sin_surrogados, tabla, cifra)

META = {
    'slug': '06-incidencias', 'nombre': 'Registro y escalado de incidencias',
    'problema': 'Las incidencias llegan por varios canales, nadie sabe cuál va primero ni cuándo vence.',
    'que_hace': 'Clasifica cada incidencia, calcula la fecha límite en horario laborable, agrupa repetidas y marca las vencidas.',
    'entrada': 'incidencias.json: fecha de referencia y lista de avisos.',
    'extensiones': ['.json'],
    'limitaciones': ['Calendario de ejemplo: lunes a viernes 9:00–18:00 y festivos nacionales de fecha fija.',
                     'Clasificación por palabras clave; los casos sin señal van a una persona.', 'No envía avisos: los prepara.'],
}
EQUIPOS = {'Informática': r'ordenador|correo|internet|wifi|impresora|contrasena|programa|servidor|red\b',
           'Instalaciones': r'luz|agua|fuga|calefaccion|aire acondicionado|puerta|ascensor|persiana',
           'Facturación': r'factura|cobro|recibo|cargo|reembolso',
           'Logística': r'pedido|entrega|envio|paquete|reparto|mercancia'}
ALTA_IMPACTO = r'todos|nadie puede|tienda|parad|no podemos (vender|cobrar|trabajar)|fuga|sin luz|datos'
ALTA_URGENCIA = r'urgente|hoy|ya\b|cuanto antes|inmediat|humo|inundacion|chispas'
SLA_HORAS = {'P1': 4, 'P2': 9, 'P3': 27, 'P4': 45}
FESTIVOS = {(1, 1), (1, 6), (5, 1), (8, 15), (10, 12), (11, 1), (12, 6), (12, 8), (12, 25)}

def laborable(d):
    return d.weekday() < 5 and (d.month, d.day) not in FESTIVOS

def sumar_horas_laborables(inicio, horas):
    t, resto = inicio, timedelta(hours=horas)
    while True:
        ap, ci = datetime.combine(t.date(), time(9)), datetime.combine(t.date(), time(18))
        if not laborable(t.date()) or t >= ci:
            t = datetime.combine(t.date() + timedelta(1), time(9)); continue
        t = max(t, ap)
        if t + resto <= ci:
            return t + resto
        resto -= ci - t; t = datetime.combine(t.date() + timedelta(1), time(9))

def clasificar(texto):
    n = norm(texto)
    equipos = [e for e, pat in EQUIPOS.items() if re.search(r'\b(?:' + pat + ')', n)]
    i, u = bool(re.search(ALTA_IMPACTO, n)), bool(re.search(ALTA_URGENCIA, n))
    prio = 'P1' if i and u else 'P2' if i else 'P3' if u else 'P4'
    return (equipos[0] if len(equipos) == 1 else None), prio, equipos

def motor(ctx):
    try:
        doc = sin_surrogados(json.loads(leer_texto(ctx.entrada / 'incidencias.json')))
        ahora = datetime.fromisoformat(doc['ahora']).replace(tzinfo=None)
        items = doc['incidencias']
        assert isinstance(items, list) and len(items) <= 1000
    except (ValueError, KeyError, TypeError, AssertionError, RecursionError):
        raise EntradaInvalida('incidencias.json no tiene el formato {"ahora": ISO, "incidencias": [...]}')
    filas, avisos, abiertos = [], [], {}
    registro = ctx.estado.setdefault('escaladas', {})
    validos = []
    for i, it in enumerate(items):
        try:
            validos.append((datetime.fromisoformat(it['fecha']).replace(tzinfo=None), str(it['id']), str(it['texto']), str(it.get('cliente', '—')), bool(it.get('resuelta'))))
        except (KeyError, ValueError, TypeError):
            ctx.excepcion(f'entrada-{i+1}', 'aviso sin id, fecha o texto válidos', json.dumps(it, ensure_ascii=False)[:150], aprobable=False)
    for f, ident, texto, cliente, resuelta in sorted(validos):
        equipo, prio, candidatos = clasificar(texto)
        palabras = {w for w in norm(texto).split() if len(w) > 4}
        rep = next((k for k, (c, eq, pal, fk) in abiertos.items() if c == cliente and eq == equipo and f - fk < timedelta(days=3) and len(palabras & pal) >= 2), None)
        if rep:
            ctx.log('duplicado', f'{ident} se agrupa con {rep}')
            filas.append([ident, cliente, texto[:60], equipo or '—', prio, '—', f'Repetida de {rep}']); continue
        if not equipo:
            d = ctx.excepcion(ident, 'no se puede asignar equipo', f'«{texto[:120]}» · candidatos: {", ".join(candidatos) or "ninguno"}', texto=texto)
            if d != 'aprobar':
                filas.append([ident, cliente, texto[:60], '—', prio, '—', 'Descartada' if d else 'Triaje humano']); continue
            equipo = 'Coordinación'
        limite = sumar_horas_laborables(f, SLA_HORAS[prio])
        if resuelta:
            estado = 'Resuelta'
        else:
            abiertos[ident] = (cliente, equipo, palabras, f)
            if ahora > limite:
                estado = 'VENCIDA · escalada'
                if ident not in registro:
                    registro[ident] = ahora.isoformat()
                    avisos.append(f'[{prio}] {ident} ({equipo}) vencida desde {limite:%d/%m %H:%M}: {texto[:80]}')
                    ctx.log('escalado', f'{ident} escalada a responsable', 'AVISO', limite=limite.isoformat())
            else:
                estado = 'En plazo'
        filas.append([ident, cliente, texto[:60], equipo, prio, f'{limite:%d/%m %H:%M}', estado])
        ctx.log('clasificacion', f'{ident}: {equipo} {prio}')
    filas.sort(key=lambda x: (x[6] in ('Resuelta',), x[4], x[0]))
    cols = ['Id', 'Cliente', 'Aviso', 'Equipo', 'Prioridad', 'Límite', 'Estado']
    escribir_csv(ctx.salida / 'panel_incidencias.csv', cols, filas)
    (ctx.salida / 'avisos_escalado.txt').write_text('EJEMPLO FICTICIO · avisos preparados, no enviados\n' + '\n'.join(avisos) + '\n', encoding='utf-8')
    return {'mensaje': f'{len(items)} avisos procesados a fecha {ahora:%d/%m/%Y %H:%M}.',
            'cifras': [cifra(len(items), 'avisos'), cifra(sum(1 for x in filas if x[6].startswith('VENCIDA')), 'vencidas'), cifra(len(avisos), 'escalados nuevos'), cifra(len(ctx.cola), 'para triaje humano')],
            'tablas': [tabla('Panel por prioridad', cols, filas), tabla('Avisos de escalado preparados en esta ejecución', ['Aviso'], [[a] for a in avisos])]}
