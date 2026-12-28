#!/usr/bin/env python3
"""Comprueba las cifras de los ejemplos leyéndolas de los .md generados. No usa los cálculos de generar.py.
Uso: python3 11_PLANTILLAS_CLIENTES/comprobar.py"""
import json, re, shutil, subprocess, sys
from pathlib import Path
A = Path(__file__).resolve().parent; R = A.parent
N = json.loads((R/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))
fallos, hechas = [], 0
def ok(cond, msg):
    global hechas; hechas += 1
    if not cond: fallos.append(msg)
def txt(s): return (A/'ejemplos/fuentes'/f'{s}.md').read_text(encoding='utf-8')
def num(s): return float(re.search(r'-?[\d.]+(?:,\d+)?', s.replace('−', '-')).group().replace('.', '').replace(',', '.'))
def filas(s): return [[c.strip().strip('*') for c in l.strip().strip('|').split('|')] for l in txt(s).split('\n') if l.startswith('|')]
def fila(s, ini): return next(f for f in filas(s) if f[0].startswith(ini))
def cerca(a, b, t=0.051): return abs(a-b) <= t

# ficheros y rótulos
maestros = sorted(p.stem for p in (A/'maestro').glob('*.md'))
ok(len(maestros) == 17, f'se esperaban 17 documentos y hay {len(maestros)}')
for s in maestros:
    for d in ('plantillas', 'ejemplos'):
        for f in (A/d/'fuentes'/f'{s}.md', A/d/f'{s}.pdf', A/d/f'{s}.docx'): ok(f.exists(), f'falta {f}')
        t = (A/d/'fuentes'/f'{s}.md').read_text(encoding='utf-8')
        ok(not re.search(r'\{\{|\}\}|\{\w*\}|::', t), f'{d}/{s}: marcador sin sustituir')
    ok('aviso: EJEMPLO FICTICIO' in txt(s) and '(ejemplo ficticio)' in txt(s), f'{s}: sin rótulo de ficticio')
    pl = (A/'plantillas/fuentes'/f'{s}.md').read_text(encoding='utf-8')
    ok(not re.search('Arroyo|Nuria|Andrés|Lucía', pl), f'{s}: la plantilla contiene datos del ejemplo')

# Índice NODA con la fórmula de negocio.json
C = N['indice_noda']['criterios']
def indice(v): return int(sum(c['peso']*((6-x if c['inverso'] else x)-1)/4 for c, x in zip(C, v)) + 0.5)
indices = {}
for f in filas('informe-de-oportunidades'):
    if len(f) == 4 and '·' in f[1]:
        v = [int(x) for x in f[1].split('·')]; indices[f[0]] = indice(v)
        ok(indice(v) == int(f[2]), f'Índice de {f[0]}: {f[2]} != {indice(v)}')
        ok(f[3] == next(b['nombre'] for b in N['indice_noda']['bandas'] if int(f[2]) >= b['desde']), f'banda de {f[0]}')
ok(len(indices) == 5, 'no hay 5 procesos puntuados')
for s in ('informe-diagnostico', 'matriz-de-priorizacion'):
    for f in filas(s):
        if f[0] in indices: ok(int(f[1] if s == 'informe-diagnostico' else f[3]) == indices[f[0]], f'{s}: índice distinto en {f[0]}')
apor = [num(f[3]) for f in filas('informe-de-oportunidades') if len(f) == 4 and f[1] in ('10', '15')]
ok(len(apor) == 9 and int(sum(apor)+0.5) == int(num(fila('informe-de-oportunidades', 'Índice NODA')[3])), 'aportaciones no suman el índice')

# inventario
inv = [f for f in filas('inventario-de-procesos') if re.fullmatch('P[1-5]', f[0]) and len(f) == 6]
for f in inv: ok(cerca(num(f[3])*num(f[4])/60, num(f[5])), f'horas de {f[0]}')
ok(cerca(sum(num(f[5]) for f in inv), num(next(f for f in filas('inventario-de-procesos') if f[1] == 'Total')[5]), 0.11), 'total de horas')

# precios
paq = {p['id']: p for p in N['precios']['paquetes']}; base_m = N['precios']['mantenimiento'][0]
pe = 'propuesta-economica'
precio, desc = num(fila(pe, 'Piloto de captura')[1]), -num(fila(pe, 'Descuento')[1])
base, iva, total = num(fila(pe, 'Base imponible')[1]), num(fila(pe, 'IVA')[1]), num(fila(pe, 'Total')[1])
ok(precio >= paq['piloto']['precio'], 'piloto por debajo del «desde»')
ok(desc == paq['diagnostico']['precio']/2, 'descuento distinto del 50 %')
ok(cerca(base, precio-desc, .001) and cerca(iva, base*.21, .001) and cerca(total, base+iva, .001), 'base, IVA o total')
ok(cerca(num(fila(pe, 'A la firma')[1])+num(fila(pe, 'A la aceptación')[1]), total, .001), 'los pagos no suman el total')
ok(num(fila(pe, 'Cuidado Base')[1]) == base_m['precio_mes'], 'cuota de mantenimiento')
ok(num(txt('acta-de-aceptacion').split('segundo pago (')[1]) == num(fila(pe, 'A la aceptación')[1]), 'segundo pago del acta')

# rentabilidad: recalculada a mano y contrastada con calculo.js
r = 'analisis-de-rentabilidad'
hoy, fut, lib = (num(fila(r, x)[1]) for x in ('Horas manuales hoy', 'Horas con piloto', 'Horas liberadas'))
ok(cerca(hoy, 420*6/60) and cerca(fut, 420*(1.5+.15*5)/60) and cerca(lib, hoy-fut), 'horas del análisis')
evit = num(fila(r, 'Gasto que deja')[1]); coste = num(fila(r, 'Coste mensual')[1]); neto = num(fila(r, 'Beneficio mensual')[1])
ok(coste == 25+base_m['precio_mes'], 'coste mensual')
ok(cerca(neto, evit+(lib-6)*20*.7-coste, .01), 'neto mensual')
inversion = paq['diagnostico']['precio']+precio-desc
ok(f'= {inversion:,.0f}'.replace(',', '.') in txt(r), 'inversión total')
if shutil.which('node'):
    o = dict(inversion=inversion, gastoEvitable=evit, capacidad=(lib-6)*20, pctAprovechado=70, costeMensual=coste, meses=24)
    js = f'console.log(JSON.stringify(require("{R}/03_WEB/src/estatico/calculo.js").roi({json.dumps(o)})))'
    res = json.loads(subprocess.check_output(['node', '-e', js]))
    for e, nom in zip(res, ('Prudente', 'Probable', 'Favorable')):
        f = fila(r, nom)
        for got, exp in ((f[1], e['inversion']), (f[2], e['mensual']), (f[4], e['neto']), (f[5], e['caja'])):
            ok(cerca(num(got), exp, .51), f'escenario {nom}: {got} != {exp:.2f}')
        ok(cerca(num(f[3]), e['recuperacion']), f'recuperación {nom}')
else: print('AVISO: sin node; no se contrastan los escenarios con calculo.js')

# pruebas, mantenimiento y resultados
for f in filas('informe-de-pruebas'):
    if f[0] in ('Primera', 'Tras correcciones'): ok(sum(map(num, f[1:4])) == num(f[4]), f'pruebas: {f[0]} no suma')
m = 'informe-mensual-de-mantenimiento'
for i in (1, 2): ok(num(fila(m, 'Registradas sin')[i])+num(fila(m, 'A revisión')[i]) == num(fila(m, 'Facturas recibidas')[i]), 'mensual: no suma')
h = num(fila(m, 'Revisión mensual')[1])+num(fila(m, 'Incidencias')[1]); ok(cerca(h, num(fila(m, 'Total consumido')[1]), .001) and h <= base_m['horas_mes'], 'horas de mantenimiento')
rs = 'informe-de-resultados'
ms = [fila(rs, x) for x in ('Abril', 'Mayo', 'Junio')]; tot = fila(rs, 'Total')
for i in (1, 2, 3): ok(sum(num(x[i]) for x in ms) == num(tot[i]), 'resultados: totales')
for x in ms: ok(num(x[2])+num(x[3]) == num(x[1]), f'resultados: {x[0]}')
ok([num(c) for c in ms[1][1:]] == [num(fila(m, x)[2]) for x in ('Facturas recibidas', 'Registradas sin', 'A revisión')], 'mayo no coincide entre informes')
F, E = num(tot[1]), num(tot[3]); man, nue = F*6/60/3, (F*1.6+E*5.5)/60/3
ok(cerca(num(fila(rs, 'Horas liberadas')[2]), man-nue), 'horas liberadas medidas')
ok(cerca(num(fila(rs, 'Beneficio neto')[1]), 5*22+(man-nue-5)*20*.7-coste, .51), 'neto medido')

print(f'{hechas} comprobaciones, {len(fallos)} fallos'); print('\n'.join(fallos)); sys.exit(bool(fallos))
