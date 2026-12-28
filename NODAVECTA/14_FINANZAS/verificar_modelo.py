#!/usr/bin/env python3
"""Recalcula modelo-financiero.xlsx con LibreOffice y lo contrasta con una implementación independiente en Python.
Lee solo las celdas de entrada y negocio.json; no reutiliza ninguna fórmula del libro.
Uso: python3 14_FINANZAS/verificar_modelo.py"""
import json, math, subprocess, sys, tempfile
from pathlib import Path
from openpyxl import load_workbook

AQUI = Path(__file__).resolve().parent
P = json.loads((AQUI.parent/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))['precios']
with tempfile.TemporaryDirectory() as t:
    subprocess.run(['soffice', f'-env:UserInstallation=file://{t}/perfil', '--headless', '--convert-to', 'xlsx', '--outdir', t, str(AQUI/'modelo-financiero.xlsx')],
                   check=True, capture_output=True, timeout=300)
    V = load_workbook(Path(t)/'modelo-financiero.xlsx', data_only=True)
S, AU = V['Supuestos'], V['Autónomos']
fallos, hechas = [], 0

def igual(nombre, libro, calc, tol=0.01):
    global hechas
    hechas += 1
    if isinstance(calc, str): ok = libro == calc
    else: ok = isinstance(libro, (int, float)) and abs(libro - calc) <= tol
    if not ok: fallos.append(f'{nombre}: libro={libro!r} python={calc!r}')

errores = [f'{ws.title}!{c.coordinate} {c.value}' for ws in V for row in ws.iter_rows() for c in row
           if isinstance(c.value, str) and c.value.startswith(('#', 'Err:'))]
fallos += errores

# precios del libro = negocio.json
PROD = ['diagnostico', 'auditoria', 'piloto', 'proyecto', 'formacion', 'bolsa']
precios = {p['id']: p['precio'] for p in P['paquetes']}
precios.update(formacion=P['otros'][0]['precio'], bolsa=P['otros'][1]['precio'])
for i, k in enumerate(PROD): igual(f'precio {k}', S[f'B{36+i}'].value, precios[k])
for i, m in enumerate(P['mantenimiento']): igual(f'cuota {m["id"]}', S[f'B{45+i}'].value, m['precio_mes'])

v = lambda r: S[r].value
horas, fact = v('B5'), v('B6'); cap = horas * fact
fijos = sum(v(f'B{r}') for r in range(15, 23))
capital, inicial, mora, irpf, retiro, gdj = (v(f'B{r}') for r in (26, 27, 29, 30, 31, 32))
prod = [{'precio': v(f'B{r}'), 'h': v(f'C{r}'), 'gar': v(f'E{r}'), 'var': v(f'F{r}'), 'ant': v(f'G{r}')} for r in range(36, 42)]
mix = [v(f'E{r}') for r in (45, 46, 47)]
media = lambda c: sum(v(f'{c}{r}') * w for r, w in zip((45, 46, 47), mix))
m_cuota, m_h, m_gest, m_var, m_ant = (media(c) for c in 'BCDFG')
rampa = [v(f'B{r}') for r in range(67, 79)]
tramos = [(AU[f'B{r}'].value, AU[f'C{r}'].value) for r in range(5, 20)]
tipo = sum(AU[f'B{r}'].value for r in range(21, 26))
plana = AU['B27'].value + AU['B28'].value * AU['B25'].value

def simular(cols, pidx, anterior=False, **shock):
    s = dict(ventas=1, precio=1, fijos=1, desv=v('B8'), baja=v('B50'), colab=v('B9'), cobro=v('B28')); s.update(shock)
    meses, clientes, punt_prev, caja, maxact = [], 0, 0, capital, 0
    precio = [p['ant' if anterior else 'precio'] * s['precio'] for p in prod]
    cuota_m = (m_ant if anterior else m_cuota) * s['precio']
    for m in range(1, 37):
        y = (m - 1) // 12
        u = [v(f'{cols[y]}{54+i}') / 12 * (rampa[m-1] if m <= 12 else 1) * s['ventas'] for i in range(6)]
        d, a, pi, py = u[:4]
        altas = (pi + py) * v(f'{pidx}61')
        clientes = clientes * (1 - s['baja']) + altas
        punt = sum(n * p for n, p in zip(u, precio))
        desc = min(pi * v(f'{pidx}64'), d) * precio[0] * 0.5
        rec = clientes * cuota_m
        nec = sum(n * (p['h'] * (1 + s['desv']) + p['gar']) for n, p in zip(u, prod)) + clientes * (m_h * v('B49') + m_gest)
        hc = max(0, nec - cap) / (1 - v('B10'))
        act = math.ceil(round(hc / v('B11'), 4))
        alta = max(0, act - maxact) * v('B84'); maxact = max(maxact, act)
        ccol = hc * s['colab']
        var = sum(n * p['var'] for n, p in zip(u, prod)) + clientes * m_var
        fx, mk, ini = fijos * s['fijos'], v(f'{pidx}62'), inicial if m == 1 else 0
        ing = punt - desc + rec
        pre = ing * (1 - mora) - ccol - var - fx - mk - ini - alta
        nuevos = d + a + pi * (1 - v(f'{pidx}64'))
        meses.append(dict(anio=y + 1, ing=ing, rec=rec, nec=nec, act=act, ccol=ccol, alta=alta, mk=mk, pre=pre, var=var, fx=fx, ini=ini,
                          cobros=(rec + (punt - desc) * s['cobro'] + punt_prev * (1 - s['cobro'])) * (1 - mora),
                          nuevos=nuevos, hcom=nuevos * v(f'{pidx}63') * 0.75 + (a + pi + py) * 3))
        punt_prev = punt - desc
    for y in (1, 2, 3):   # la cuota depende del resultado anual completo
        grupo = [x for x in meses if x['anio'] == y]
        base = max(0, sum(x['pre'] for x in grupo)) * (1 - gdj) / 12
        cuota = plana if y == 1 else [b for d0, b in tramos if d0 <= base][-1] * tipo
        for x in grupo: x['cuota'] = cuota
    for i, x in enumerate(meses):
        x['res'] = x['pre'] - x['cuota']
        x['flujo'] = x['cobros'] - sum(x[k] for k in ('ccol', 'var', 'fx', 'mk', 'ini', 'alta', 'cuota')) - max(0, x['res']) * irpf - (retiro if i >= 6 else 0)
        caja += x['flujo']; x['caja'] = caja
    return meses

def veredicto(meses, y, cols):
    g = [x for x in meses if x['anio'] == y]
    if max(x['act'] for x in g) > v(f'{cols[y-1]}83'): return 'NO: horas'
    if sum(x['hcom'] for x in g) > (horas - cap) * 12 * v('B85'): return 'NO: ventas'
    return 'NO: caja' if min(x['caja'] for x in g) < 0 else 'VIABLE'

ESC = [('Conservador', 'BCD', 'B', False, 'BCD'), ('Intermedio', 'EFG', 'C', False, 'EFG'),
       ('Ambicioso', 'HIJ', 'D', False, 'HIJ'), ('Precios_anteriores', 'EFG', 'C', True, 'EFG')]
SIM = {}
for nombre, cols, pidx, ant, _ in ESC:
    SIM[nombre] = simular(cols, pidx, ant)
se = V['Sensibilidad']
claves = [None, 'ventas', 'ventas', 'ventas', 'precio', 'desv', 'baja', 'colab', 'cobro', 'fijos']
for i, clave in enumerate(claves):
    SIM[f'S{i+1:02d}'] = simular('EFG', 'C', **({clave: se[f'B{5+i}'].value} if clave else {}))
for nombre, meses in SIM.items():
    ws = V[nombre]
    col = {ws.cell(4, c).value: c for c in range(1, ws.max_column + 1)}
    for i, x in enumerate(meses):
        for k, titulo in (('ing', 'Ingresos totales'), ('nec', 'Horas de entrega necesarias'), ('act', 'Colaboradores activos'),
                          ('cuota', 'Cuota autónomo'), ('caja', 'Caja acumulada')):
            igual(f'{nombre} mes {i+1} {titulo}', ws.cell(5 + i, col[titulo]).value, x[k])
for i in range(10):
    meses = SIM[f'S{i+1:02d}']
    igual(f'sens {i+1} mínima', se[f'C{5+i}'].value, min(x['caja'] for x in meses))
    igual(f'sens {i+1} cierre', se[f'D{5+i}'].value, meses[-1]['caja'])
    igual(f'sens {i+1} resultado', se[f'F{5+i}'].value, sum(x['res'] for x in meses if x['anio'] == 3))
    igual(f'sens {i+1} veredicto', se[f'H{5+i}'].value, veredicto(meses, 3, 'EFG'))
db = V['Dashboard']
for (nombre, _, _, _, maxc), c0 in zip(ESC[:3], (2, 5, 8)):
    for y in (1, 2, 3):
        g = [x for x in SIM[nombre] if x['anio'] == y]; c = c0 + y - 1
        S_ = lambda k: sum(x[k] for x in g)
        for fila, val in ((6, S_('ing')), (7, S_('rec')), (8, S_('res')), (9, g[-1]['caja']), (10, min(x['caja'] for x in g)),
                          (11, S_('nec') / (cap * 12)), (12, max(x['act'] for x in g)), (13, S_('ccol') + S_('alta'))):
            igual(f'Dashboard {nombre} año {y} fila {fila}', db.cell(fila, c).value, val)
        igual(f'Dashboard {nombre} año {y} veredicto', db.cell(16, c).value, veredicto(SIM[nombre], y, maxc))

# Márgenes por paquete (cálculo a mano de la fórmula de coste)
pq = V['Paquetes']
hora = (retiro / (1 - irpf) + fijos + tramos[5][1] * tipo + v('C62')) / (cap * pq['B4'].value)
igual('coste de la hora', pq['B8'].value, hora)
for i, p in enumerate(prod):
    pre, h = v(f'D{36+i}'), p['h'] * (1 + v('B8')) + p['gar']
    real = h + pre
    igual(f'margen {PROD[i]}', pq[f'G{13+i}'].value, 1 - (real * hora + p['var']) / p['precio'], 1e-6)

print(f'{hechas} comprobaciones, {len(errores)} celdas con error, {len(fallos)} discrepancias')
for f in fallos[:20]: print(' ', f)
sys.exit(1 if fallos else 0)
