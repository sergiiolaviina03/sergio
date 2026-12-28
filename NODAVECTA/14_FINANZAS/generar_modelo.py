#!/usr/bin/env python3
"""Genera modelo-financiero.xlsx (fórmulas vivas). Precios desde _sistema/datos/negocio.json.
Uso: python3 14_FINANZAS/generar_modelo.py   (después recalcular con LibreOffice; ver README al final de la hoja Léeme)
Regenerar SOBRESCRIBE los cambios hechos a mano en el Excel."""
import json
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.chart import LineChart, BarChart, Reference
from openpyxl.formatting.rule import CellIsRule, FormulaRule

AQUI = Path(__file__).resolve().parent
NEG = json.loads((AQUI.parent/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))
P = NEG['precios']
PK = {p['id']: p for p in P['paquetes']}
MT = {m['id']: m for m in P['mantenimiento']}
OT = P['otros']

F = 'Arial'
TINTA, COBALTO, PAPEL, SENAL = '0E1726', '2440E6', 'F5F2EB', 'FF6A2B'
BLUE = Font(name=F, color='0000FF'); NOR = Font(name=F); B = Font(name=F, bold=True)
H = Font(name=F, bold=True, color='FFFFFF'); T = Font(name=F, bold=True, size=16, color=TINTA)
NOTE = Font(name=F, italic=True, size=9, color='4A5468')
FILL_IN = PatternFill('solid', fgColor='FFFFE0'); FILL_H = PatternFill('solid', fgColor=TINTA)
FILL_S = PatternFill('solid', fgColor=PAPEL)
THIN = Border(bottom=Side(style='thin', color='DCD7CB'))
EUR = '#,##0 €;(#,##0 €);"-"'; EUR2 = '#,##0.00 €;(#,##0.00 €);"-"'; PCT = '0.0%;(0.0%);"-"'
NUM = '#,##0.0;(#,##0.0);"-"'; INT = '#,##0;(#,##0);"-"'

wb = Workbook()
def sheet(name, widths, first=False):
    ws = wb.active if first else wb.create_sheet()
    ws.title = name; ws.sheet_view.showGridLines = False
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65+i) if i < 26 else 'A'+chr(65+i-26)].width = w
    return ws
def put(ws, ref, v, fmt=None, font=None, fill=None):
    c = ws[ref]; c.value = v; c.font = font or NOR
    if fmt: c.number_format = fmt
    if fill: c.fill = fill
    return c
def inp(ws, ref, v, fmt=None): return put(ws, ref, v, fmt, BLUE, FILL_IN)
def head(ws, row, vals, col=1):
    for i, v in enumerate(vals):
        c = ws.cell(row, col+i, v); c.font = H; c.fill = FILL_H
        c.alignment = Alignment(wrap_text=True, vertical='center')
def title(ws, text, sub):
    put(ws, 'A1', text, font=T); put(ws, 'A2', sub, font=NOTE)

# ---------------------------------------------------------------- Léeme
ws = sheet('Léeme', [28, 100], first=True)
title(ws, 'Nodavecta · Modelo financiero', 'Estimaciones para decidir. NO son ingresos garantizados ni datos de mercado: no hay clientes ni histórico.')
for i, (a, b) in enumerate([
    ('Qué editar', 'Solo las celdas con texto AZUL y fondo amarillo (hojas Supuestos y Proyecto). El resto son fórmulas.'),
    ('Ejemplo de entrada', 'Supuestos, «Horas de trabajo al mes» = 140. Hoja Proyecto: un piloto al precio vigente con 24 h reales (EJEMPLO FICTICIO).'),
    ('Supuestos', 'Precios (negocio.json), capacidad, costes, ventas previstas por escenario, cobros e impuestos.'),
    ('Paquetes', 'Margen por paquete y precio mínimo sostenible.'),
    ('Proyecto', 'Rentabilidad de un proyecto concreto (presupuesto frente a horas reales).'),
    ('Conservador / Intermedio / Ambicioso', '36 meses cada uno. Misma estructura de fórmulas.'),
    ('Precios_anteriores', 'Comparación: escenario intermedio con los precios anteriores (450 / 1.400 / 1.200 / 3.500 €).'),
    ('Precios vigentes', 'Desde el 28/12/2026: 550 / 1.700 / 1.900 / 5.200 €. Salen de costes, no de datos de mercado; pendientes de validar con clientes.'),
    ('Equilibrio', 'Punto de equilibrio en ventas y horas.'),
    ('Dashboard', 'Resumen anual, caja, ingresos recurrentes y capacidad.'),
    ('IVA', 'Todo sin IVA. Se supone que el IVA repercutido y soportado se liquida aparte (modelo 303).'),
    ('IRPF', 'Provisión plana sobre el resultado mensual positivo: simplificación. No sustituye a la gestoría ni calcula la tarifa progresiva.'),
    ('Regenerar', 'python3 14_FINANZAS/generar_modelo.py (sobrescribe los cambios manuales).'),
], start=4):
    put(ws, f'A{i}', a, font=B); put(ws, f'B{i}', b).alignment = Alignment(wrap_text=True, vertical='top')

# ---------------------------------------------------------------- Autónomos
au = sheet('Autónomos', [10, 22, 18, 18, 18])
title(au, 'Cuota de autónomos (RETA): base mínima por tramo de rendimiento neto mensual',
      'Bases: Orden PJC/297/2026 (BOE-A-2026-7296) y tabla de seg-social.es; para 2027 el RDL 46/2026 (BOE-A-2026-26373) mantiene las tablas de 2025 (iguales). Consultado 28/12/2026.')
head(au, 4, ['Tramo', 'Rendimiento desde (€/mes)', 'Base mínima (€)', 'Cuota 2027 (€/mes)'])
tramos = [('R1', 0, 653.59), ('R2', 670.01, 718.95), ('R3', 900.01, 849.67), ('G1', 1166.70, 950.98), ('G2', 1300.01, 960.78),
          ('G3', 1500.01, 960.78), ('G4', 1700.01, 1143.79), ('G5', 1850.01, 1209.15), ('G6', 2030.01, 1274.51), ('G7', 2330.01, 1356.21),
          ('G8', 2760.01, 1437.91), ('G9', 3190.01, 1519.61), ('G10', 3620.01, 1601.31), ('G11', 4050.01, 1732.03), ('G12', 6000.01, 1928.10)]
for i, (n, d, b) in enumerate(tramos, start=5):
    put(au, f'A{i}', n); inp(au, f'B{i}', d, EUR2); inp(au, f'C{i}', b, EUR2); put(au, f'D{i}', f'=C{i}*$B$26', EUR2)
for r, (a, v) in enumerate([('Contingencias comunes', .283), ('Contingencias profesionales', .013), ('Cese de actividad', .009),
                            ('Formación profesional', .001), ('MEI 2027', .010)], start=21):
    put(au, f'A{r}', a); inp(au, f'B{r}', v, '0.00%')
put(au, 'A26', 'Tipo total 2027', font=B); put(au, 'B26', '=SUM(B21:B25)', '0.00%', B)
put(au, 'A27', 'Cuota reducida inicio (tarifa plana)'); inp(au, 'B27', 80, EUR2)
put(au, 'A28', 'Base usada para el MEI en tarifa plana'); inp(au, 'B28', 960.78, EUR2)
put(au, 'A29', 'Cuota total meses 1-12', font=B); put(au, 'B29', '=B27+B28*B25', EUR2, B)
put(au, 'A30', 'Tarifa plana de 80 €: RDL 46/2026. MEI 2027 = 1,00 %: disp. transitoria 43ª LGSS (verificado en texto de orden 2027 en borrador; confirmar con la orden publicada). La base del MEI en tarifa plana es estimación: confirmar en el simulador de la Seguridad Social.', font=NOTE)
put(au, 'A31', 'A partir del mes 13 se supone cuota por tramo (base mínima). La prórroga de 12 meses de tarifa plana (si el rendimiento < SMI) no se ha contado: prudente. Se asume alta nueva con derecho a tarifa plana.', font=NOTE)
au.column_dimensions['A'].width = 40

# ---------------------------------------------------------------- Supuestos
s = sheet('Supuestos', [44, 16, 16, 16, 16, 16, 16, 16, 16, 60])
title(s, 'Supuestos editables', 'Azul/amarillo = editable. ESTIMACIÓN = hipótesis propia sin dato de mercado: sustituir por datos reales en cuanto existan.')
R = {}
def block(r, text):
    put(s, f'A{r}', text, font=Font(name=F, bold=True, size=12, color=COBALTO))
def row(r, key, label, val, fmt, note=''):
    put(s, f'A{r}', label); inp(s, f'B{r}', val, fmt); put(s, f'J{r}', note, font=NOTE); R[key] = f'Supuestos!$B${r}'

block(4, '1. Capacidad y tiempos (una persona)')
row(5, 'horas', 'Horas de trabajo al mes', 140, INT, 'ESTIMACIÓN: ~7,5 h/día, descontadas vacaciones y festivos.')
row(6, 'fact', '% de horas dedicadas a entrega (facturable)', .60, PCT, 'ESTIMACIÓN: el resto es venta, administración y formación propia.')
put(s, 'A7', 'Capacidad de entrega (h/mes)', font=B); put(s, 'B7', '=B5*B6', NUM, B); R['cap'] = 'Supuestos!$B$7'
row(8, 'desv', 'Desviación de horas sobre lo previsto', .25, PCT, 'ESTIMACIÓN: sin histórico, se asume que todo cuesta un 25 % más.')
row(9, 'colab', 'Coste por hora de colaborador externo (€)', 38, EUR, 'ESTIMACIÓN: pedir presupuestos antes de contar con ello.')
row(10, 'coord', 'Tiempo del titular en coordinar (% de horas subcontratadas)', .15, PCT, 'ESTIMACIÓN.')
row(11, 'colabh', 'Horas al mes que aporta cada colaborador', 80, INT, 'ESTIMACIÓN (media jornada).')
row(12, 'rate', 'Tarifa hora de referencia (€)', P['tarifa_hora_referencia'], EUR, 'negocio.json')

block(14, '2. Costes fijos mensuales (€, sin IVA)')
fixed = [('Gestoría / asesoría', 70, 'ESTIMACIÓN: pedir 3 presupuestos.'), ('Software (correo, ofimática, gestor de contraseñas, facturación)', 60, 'ESTIMACIÓN.'),
         ('Infraestructura (VPS n8n/monitorización, copias, pruebas)', 35, 'ESTIMACIÓN.'), ('Licencias de automatización e IA para pruebas y demos', 60, 'ESTIMACIÓN: las licencias del cliente las paga el cliente.'),
         ('Seguro de responsabilidad civil profesional', 30, 'ESTIMACIÓN: pedir oferta.'), ('Teléfono e internet (parte profesional)', 35, 'ESTIMACIÓN.'),
         ('Dominio, alojamiento web y varios', 15, 'ESTIMACIÓN.'), ('Desplazamientos y representación', 60, 'ESTIMACIÓN.')]
for i, (l, v, n) in enumerate(fixed, start=15):
    row(i, f'fx{i}', l, v, EUR, n)
put(s, 'A23', 'Total costes fijos sin cuota de autónomo', font=B); put(s, 'B23', '=SUM(B15:B22)', EUR, B); R['fijos'] = 'Supuestos!$B$23'

block(25, '3. Caja, cobros e impuestos')
row(26, 'capital', 'Capital inicial aportado (€)', 6000, EUR, 'ESTIMACIÓN: decisión del titular.')
row(27, 'inicial', 'Gastos de puesta en marcha, mes 1 (€)', 1800, EUR, 'ESTIMACIÓN: revisión legal de plantillas, marca, equipo menor. Sin verificar.')
row(28, 'cobro', '% de cada proyecto cobrado en el mes de venta', .50, PCT, 'Condición propuesta: 50 % al aceptar, 50 % al entregar.')
row(29, 'mora', 'Impagos (% de la facturación)', .03, PCT, 'ESTIMACIÓN.')
row(30, 'irpf', 'Provisión de IRPF sobre resultado positivo', .20, PCT, 'Simplificación; la gestoría debe revisarlo.')
row(31, 'retiro', 'Retiro mensual del titular desde el mes 7 (€)', 1500, EUR, 'Objetivo personal; no es un gasto deducible.')
row(32, 'gdj', 'Deducción por gastos genéricos en rendimiento computable', .07, PCT, 'RDL 13/2022: 7 % para persona física.')

block(34, '4. Precios, horas y coste variable por unidad')
head(s, 35, ['Producto', 'Precio vigente (€)', 'Horas previstas', 'Horas de preventa', 'Horas de garantía', 'Coste variable (€)', 'Precio anterior (€)'])
prods = [('diagnostico', PK['diagnostico']['nombre'], PK['diagnostico']['precio'], PK['diagnostico']['horas'], 1, 0, 10, 450),
         ('auditoria', PK['auditoria']['nombre']+' (desde)', PK['auditoria']['precio'], PK['auditoria']['horas'], 3, 0, 40, 1400),
         ('piloto', PK['piloto']['nombre']+' (desde)', PK['piloto']['precio'], PK['piloto']['horas'], 4, 3, 40, 1200),
         ('proyecto', PK['proyecto']['nombre']+' (desde)', PK['proyecto']['precio'], PK['proyecto']['horas'], 8, 8, 150, 3500),
         ('formacion', OT[0]['nombre'], OT[0]['precio'], 5, 1, 0, 20, 450),
         ('bolsa', OT[1]['nombre'], OT[1]['precio'], 10, 0.5, 0, 0, 600)]
PROD = {}
for i, (k, l, pr, hh, pre, gar, var, prop) in enumerate(prods, start=36):
    put(s, f'A{i}', l); inp(s, f'B{i}', pr, EUR)
    inp(s, f'C{i}', hh, NUM)
    inp(s, f'D{i}', pre, NUM); inp(s, f'E{i}', gar, NUM); inp(s, f'F{i}', var, EUR); inp(s, f'G{i}', prop, EUR); PROD[k] = i
put(s, 'J36', 'Precios vigentes y horas: negocio.json. Precio anterior: solo para comparar. Preventa, garantía y variables: ESTIMACIÓN. Formación: 3 h de sesión + 2 h de preparación.', font=NOTE)

block(43, '5. Mantenimiento (ingresos recurrentes)')
head(s, 44, ['Plan', 'Cuota €/mes', 'Horas incluidas', 'Horas de gestión e informe', 'Reparto de clientes', 'Coste variable €/mes', 'Cuota anterior'])
for i, (k, g, mix, var, prop) in enumerate([('base', .5, .5, 4, 120), ('activo', 1.0, .35, 10, 290), ('evolutivo', 1.5, .15, 20, 590)], start=45):
    m = MT[k]; put(s, f'A{i}', m['nombre']); inp(s, f'B{i}', m['precio_mes'], EUR); inp(s, f'C{i}', m['horas_mes'], NUM)
    inp(s, f'D{i}', g, NUM); inp(s, f'E{i}', mix, PCT); inp(s, f'F{i}', var, EUR); inp(s, f'G{i}', prop, EUR)
put(s, 'A48', 'Media ponderada por cliente', font=B)
for col, fmt in (('B', EUR2), ('F', EUR2), ('G', EUR2)):
    put(s, f'{col}48', f'=SUMPRODUCT({col}45:{col}47,$E$45:$E$47)', fmt, B)
put(s, 'C48', '=SUMPRODUCT(C45:C47,$E$45:$E$47)', NUM, B); put(s, 'D48', '=SUMPRODUCT(D45:D47,$E$45:$E$47)', NUM, B)
put(s, 'E48', '=SUM(E45:E47)', PCT, B)
row(49, 'uso', '% de horas incluidas que se consumen', .80, PCT, 'ESTIMACIÓN.')
row(50, 'baja', 'Bajas mensuales de mantenimiento (% de clientes)', .03, PCT, 'ESTIMACIÓN: ~31 % anual.')

block(52, '6. Ventas previstas (unidades al año)  — hipótesis, no previsión de mercado')
head(s, 53, ['Producto', 'Conserv. año 1', 'Conserv. año 2', 'Conserv. año 3', 'Interm. año 1', 'Interm. año 2', 'Interm. año 3', 'Ambic. año 1', 'Ambic. año 2'])
s.cell(53, 10, 'Ambic. año 3').font = H; s.cell(53, 10).fill = FILL_H
ventas = {'diagnostico': [8, 12, 14, 12, 18, 20, 20, 36, 44], 'auditoria': [1, 2, 3, 2, 4, 5, 4, 10, 12],
          'piloto': [3, 6, 7, 6, 9, 10, 10, 20, 24], 'proyecto': [1, 2, 2, 2, 3, 4, 4, 10, 14],
          'formacion': [1, 2, 3, 2, 4, 5, 4, 10, 12], 'bolsa': [1, 2, 2, 2, 3, 4, 3, 8, 10]}
VR = {}
for i, (k, vals) in enumerate(ventas.items(), start=54):
    put(s, f'A{i}', s[f'A{PROD[k]}'].value); VR[k] = i
    for j, v in enumerate(vals):
        inp(s, f'{"BCDEFGHIJ"[j]}{i}', v, INT)
ESC = {'Conservador': 'BCD', 'Intermedio': 'EFG', 'Ambicioso': 'HIJ'}
put(s, 'A60', 'Parámetros por escenario'); head(s, 60, ['Parámetro', 'Conservador', 'Intermedio', 'Ambicioso'])
for r, (l, vals, fmt) in enumerate([('% de pilotos y proyectos que contratan mantenimiento', [.35, .45, .5], PCT),
                                    ('Gasto en marketing y captación (€/mes)', [80, 150, 500], EUR),
                                    ('Conversaciones gratuitas por cliente nuevo', [6, 5, 4], NUM),
                                    ('% de pilotos que vienen de un diagnóstico (descuento 50 %)', [.6, .6, .6], PCT)], start=61):
    put(s, f'A{r}', l)
    for c, v in zip('BCD', vals): inp(s, f'{c}{r}', v, fmt)
put(s, 'A66', 'Rampa del año 1 (peso de cada mes; suma 12)')
ramp = [0, .25, .5, .75, 1, 1, 1.25, 1.25, 1.5, 1.5, 1.5, 1.5]
for i, v in enumerate(ramp):
    r = 67+i; put(s, f'A{r}', f'Mes {i+1}'); inp(s, f'B{r}', v, '0.00')
put(s, 'A79', 'Comprobación: suma de la rampa'); put(s, 'B79', '=SUM(B67:B78)', '0.00', B)
s.freeze_panes = 'B4'

# ---------------------------------------------------------------- Paquetes
pq = sheet('Paquetes', [40, 14, 14, 14, 16, 16, 16, 18, 16, 16])
title(pq, 'Margen por paquete', 'Coste de la hora propia = lo que hay que ingresar para pagar retiro, impuestos, cuota y fijos con la ocupación supuesta.')
put(pq, 'A4', 'Ocupación realista de la capacidad de entrega'); inp(pq, 'B4', .75, PCT)
put(pq, 'A5', 'Cuota de autónomo de referencia (€/mes, tramo G3)'); put(pq, 'B5', "='Autónomos'!D10", EUR2)
put(pq, 'A6', 'Marketing de referencia (€/mes)'); put(pq, 'B6', '=Supuestos!C62', EUR)
put(pq, 'A7', 'Necesidad mensual de ingresos (€)'); put(pq, 'B7', f'={R["retiro"]}/(1-{R["irpf"]})+{R["fijos"]}+B5+B6', EUR)
put(pq, 'A8', 'Coste mínimo de la hora (€)', font=B); put(pq, 'B8', f'=B7/({R["cap"]}*B4)', EUR2, B)
put(pq, 'A9', 'Margen objetivo sobre coste de la hora'); inp(pq, 'B9', .20, PCT)
put(pq, 'A10', 'Tarifa objetivo (€/h)', font=B); put(pq, 'B10', '=B8*(1+B9)', EUR2, B)
head(pq, 12, ['Paquete', 'Precio vigente', 'Horas reales', 'Ingreso efectivo €/h', 'Coste total', 'Margen €', 'Margen %', 'Precio para tarifa objetivo', 'Precio anterior', 'Margen % anterior'])
for i, (k, sr) in enumerate(PROD.items(), start=13):
    put(pq, f'A{i}', f'=Supuestos!A{sr}'); put(pq, f'B{i}', f'=Supuestos!B{sr}', EUR)
    put(pq, f'C{i}', f'=Supuestos!C{sr}*(1+{R["desv"]})+Supuestos!D{sr}+Supuestos!E{sr}', NUM)
    put(pq, f'D{i}', f'=IFERROR((B{i}-Supuestos!F{sr})/C{i},0)', EUR2)
    put(pq, f'E{i}', f'=C{i}*$B$8+Supuestos!F{sr}', EUR); put(pq, f'F{i}', f'=B{i}-E{i}', EUR)
    put(pq, f'G{i}', f'=IFERROR(F{i}/B{i},0)', PCT); put(pq, f'H{i}', f'=CEILING(C{i}*$B$10+Supuestos!F{sr},50)', EUR)
    put(pq, f'I{i}', f'=Supuestos!G{sr}', EUR); put(pq, f'J{i}', f'=IFERROR((I{i}-(C{i}*$B$8+Supuestos!F{sr}))/I{i},0)', PCT)
head(pq, 20, ['Mantenimiento (al mes)', 'Cuota vigente', 'Horas reales', 'Ingreso efectivo €/h', 'Coste total', 'Margen €', 'Margen %', 'Cuota para tarifa objetivo', 'Cuota anterior', 'Margen % anterior'])
for i, sr in enumerate((45, 46, 47), start=21):
    put(pq, f'A{i}', f'=Supuestos!A{sr}'); put(pq, f'B{i}', f'=Supuestos!B{sr}', EUR)
    put(pq, f'C{i}', f'=Supuestos!C{sr}*{R["uso"]}+Supuestos!D{sr}', NUM)
    put(pq, f'D{i}', f'=IFERROR((B{i}-Supuestos!F{sr})/C{i},0)', EUR2)
    put(pq, f'E{i}', f'=C{i}*$B$8+Supuestos!F{sr}', EUR); put(pq, f'F{i}', f'=B{i}-E{i}', EUR)
    put(pq, f'G{i}', f'=IFERROR(F{i}/B{i},0)', PCT); put(pq, f'H{i}', f'=CEILING(C{i}*$B$10+Supuestos!F{sr},10)', EUR)
    put(pq, f'I{i}', f'=Supuestos!G{sr}', EUR); put(pq, f'J{i}', f'=IFERROR((I{i}-E{i})/I{i},0)', PCT)
for rng in ('F13:G18', 'F21:G23', 'J13:J18', 'J21:J23'):
    pq.conditional_formatting.add(rng, CellIsRule(operator='lessThan', formula=['0'], font=Font(name=F, color='C00000', bold=True)))
put(pq, 'A25', 'Margen negativo en rojo: el precio no cubre las horas reales al coste mínimo.', font=NOTE)

# ---------------------------------------------------------------- Proyecto
pr = sheet('Proyecto', [46, 18, 60])
title(pr, 'Rentabilidad de un proyecto concreto', 'EJEMPLO FICTICIO precargado: cambiar las celdas azules.')
for r, (l, v, fmt) in enumerate([('Precio cobrado sin IVA (€)', PK['piloto']['precio'], EUR), ('Horas presupuestadas', 18, NUM), ('Horas reales propias (incluye preventa)', 24, NUM),
                                 ('Horas reales de colaborador', 0, NUM), ('Licencias y consumos a mi cargo (€)', 40, EUR), ('Desplazamientos (€)', 30, EUR), ('Coste comercial de captación (CAC, €)', 120, EUR)], start=4):
    put(pr, f'A{r}', l); inp(pr, f'B{r}', v, fmt)
for r, (l, f, fmt) in enumerate([('Coste de horas propias', '=B6*Paquetes!B8', EUR), ('Coste de colaborador', f'=B7*{R["colab"]}', EUR),
                                 ('Coste total', '=B12+B13+B8+B9+B10', EUR), ('Margen (€)', '=B4-B14', EUR), ('Margen %', '=IFERROR(B15/B4,0)', PCT),
                                 ('Ingreso efectivo por hora propia (€)', '=IFERROR((B4-B13-B8-B9)/B6,0)', EUR2), ('Desviación de horas', '=IFERROR((B6+B7)/B5-1,0)', PCT)], start=12):
    put(pr, f'A{r}', l, font=B); put(pr, f'B{r}', f, fmt)
put(pr, 'A20', 'Veredicto', font=B); put(pr, 'B20', '=IF(B15<0,"PIERDE DINERO",IF(B17<Paquetes!B10,"Por debajo del objetivo","En objetivo"))', font=B)

# ---------------------------------------------------------------- Escenarios
COLS = ['Mes', 'Año', 'Rampa', 'Diagnósticos', 'Auditorías', 'Pilotos', 'Proyectos', 'Formaciones', 'Bolsas',
        'Altas mant.', 'Clientes mant.', 'Ingresos puntuales', 'Descuentos diagnóstico', 'Ingresos recurrentes', 'Ingresos totales',
        'Horas de entrega necesarias', 'Capacidad titular (h)', 'Horas titular', 'Horas colaborador', 'Coste colaborador',
        'Variables', 'Fijos', 'Marketing', 'Puesta en marcha', 'Resultado antes de cuota', 'Cuota autónomo', 'Resultado antes de titular e IRPF',
        'Cobros', 'Provisión IRPF', 'Retiro titular', 'Flujo de caja', 'Caja acumulada', 'Clientes nuevos', 'Horas comerciales necesarias']
from openpyxl.utils import get_column_letter as L
C = {n: L(i+1) for i, n in enumerate(COLS)}
FIRST, LAST = 5, 40
def escenario(name, cols, pidx, anterior=False):
    """cols: columnas de ventas en Supuestos; pidx: columna de parámetros (B,C,D)."""
    ws = sheet(name, [7, 6, 7]+[13]*(len(COLS)-3))
    title(ws, f'Escenario {name.replace("_", " ").lower()} · 36 meses', 'Unidades = valor esperado (pueden ser decimales). Estimación, no ingresos garantizados.')
    head(ws, 4, COLS); ws.row_dimensions[4].height = 42
    price = 'G' if anterior else 'B'
    for m in range(1, 37):
        r = m+4; prev = r-1; yr = (m-1)//12+1
        def w(col, f, fmt=EUR): put(ws, f'{C[col]}{r}', f, fmt)
        w('Mes', m, INT); w('Año', yr, INT)
        w('Rampa', f'=Supuestos!B{66+m}' if m <= 12 else 1, '0.00')
        for col, k in zip(COLS[3:9], ventas):
            w(col, f'=Supuestos!${cols[yr-1]}${VR[k]}/12*{C["Rampa"]}{r}', '0.00')
        units = [f'{C[c]}{r}' for c in COLS[3:9]]
        d, a, pi, py, fo, bo = units
        w('Altas mant.', f'=({pi}+{py})*Supuestos!${pidx}$61', '0.00')
        base = 0 if m == 1 else f'{C["Clientes mant."]}{prev}*(1-{R["baja"]})'
        w('Clientes mant.', f'={base}+{C["Altas mant."]}{r}', '0.00')
        w('Ingresos puntuales', '=' + '+'.join(f'{u}*Supuestos!${price}${PROD[k]}' for u, k in zip(units, ventas)))
        w('Descuentos diagnóstico', f'=MIN({pi}*Supuestos!${pidx}$64,{d})*Supuestos!${price}${PROD["diagnostico"]}*0.5')
        mp = 'G' if anterior else 'B'
        w('Ingresos recurrentes', f'={C["Clientes mant."]}{r}*Supuestos!${mp}$48')
        w('Ingresos totales', f'={C["Ingresos puntuales"]}{r}-{C["Descuentos diagnóstico"]}{r}+{C["Ingresos recurrentes"]}{r}')
        h = '+'.join(f'{u}*(Supuestos!$C${PROD[k]}*(1+{R["desv"]})+Supuestos!$E${PROD[k]})' for u, k in zip(units, ventas))
        w('Horas de entrega necesarias', f'={h}+{C["Clientes mant."]}{r}*(Supuestos!$C$48*{R["uso"]}+Supuestos!$D$48)', NUM)
        w('Capacidad titular (h)', f'={R["cap"]}', NUM)
        need, cap = f'{C["Horas de entrega necesarias"]}{r}', f'{C["Capacidad titular (h)"]}{r}'
        w('Horas colaborador', f'=MAX(0,{need}-{cap})/(1-{R["coord"]})', NUM)
        w('Horas titular', f'=MIN({need},{cap})', NUM)
        w('Coste colaborador', f'={C["Horas colaborador"]}{r}*{R["colab"]}')
        v = '+'.join(f'{u}*Supuestos!$F${PROD[k]}' for u, k in zip(units, ventas))
        w('Variables', f'={v}+{C["Clientes mant."]}{r}*Supuestos!$F$48')
        w('Fijos', f'={R["fijos"]}'); w('Marketing', f'=Supuestos!${pidx}$62')
        w('Puesta en marcha', f'={R["inicial"]}' if m == 1 else 0)
        w('Resultado antes de cuota', f'={C["Ingresos totales"]}{r}*(1-{R["mora"]})' + ''.join(f'-{C[c]}{r}' for c in ('Coste colaborador', 'Variables', 'Fijos', 'Marketing', 'Puesta en marcha')))
        if yr == 1: q = "='Autónomos'!$B$29"
        else:
            rng = f'${C["Resultado antes de cuota"]}${FIRST}:${C["Resultado antes de cuota"]}${LAST}'
            q = f"=INDEX('Autónomos'!$D$5:$D$19,MATCH(MAX(0,SUMIF($B${FIRST}:$B${LAST},B{r},{rng})*(1-{R['gdj']})/12),'Autónomos'!$B$5:$B$19,1))"
        w('Cuota autónomo', q)
        w('Resultado antes de titular e IRPF', f'={C["Resultado antes de cuota"]}{r}-{C["Cuota autónomo"]}{r}')
        punt = lambda rr: f'({C["Ingresos puntuales"]}{rr}-{C["Descuentos diagnóstico"]}{rr})'
        cob = f'{C["Ingresos recurrentes"]}{r}+{punt(r)}*{R["cobro"]}' + ('' if m == 1 else f'+{punt(prev)}*(1-{R["cobro"]})')
        w('Cobros', f'=({cob})*(1-{R["mora"]})')
        w('Provisión IRPF', f'=MAX(0,{C["Resultado antes de titular e IRPF"]}{r})*{R["irpf"]}')
        w('Retiro titular', f'={R["retiro"]}' if m >= 7 else 0)
        out = ''.join(f'-{C[c]}{r}' for c in ('Coste colaborador', 'Variables', 'Fijos', 'Marketing', 'Puesta en marcha', 'Cuota autónomo', 'Provisión IRPF', 'Retiro titular'))
        w('Flujo de caja', f'={C["Cobros"]}{r}{out}')
        w('Caja acumulada', f'={R["capital"]}+{C["Flujo de caja"]}{r}' if m == 1 else f'={C["Caja acumulada"]}{prev}+{C["Flujo de caja"]}{r}')
        w('Clientes nuevos', f'={d}+{a}+{pi}*(1-Supuestos!${pidx}$64)', '0.00')
        w('Horas comerciales necesarias', f'={C["Clientes nuevos"]}{r}*Supuestos!${pidx}$63*0.75+({a}+{pi}+{py})*3', NUM)
    ws.freeze_panes = 'D5'
    ws.conditional_formatting.add(f'{C["Caja acumulada"]}5:{C["Caja acumulada"]}40', CellIsRule(operator='lessThan', formula=['0'], font=Font(name=F, color='C00000', bold=True)))
    ws.conditional_formatting.add(f'{C["Horas colaborador"]}5:{C["Horas colaborador"]}40', CellIsRule(operator='greaterThan', formula=['0.05'], fill=PatternFill('solid', bgColor='FFE3D6')))
    return ws

escenario('Conservador', ESC['Conservador'], 'B')
escenario('Intermedio', ESC['Intermedio'], 'C')
escenario('Ambicioso', ESC['Ambicioso'], 'D')
escenario('Precios_anteriores', ESC['Intermedio'], 'C', anterior=True)
NAMES = ['Conservador', 'Intermedio', 'Ambicioso', 'Precios_anteriores']

# ---------------------------------------------------------------- Equilibrio
eq = sheet('Equilibrio', [52, 18, 18, 18, 16])
title(eq, 'Punto de equilibrio mensual', 'Cuánto hay que vender para cubrir fijos, cuota, marketing y retiro del titular (con IRPF).')
put(eq, 'A4', 'Necesidad mensual (€)', font=B); put(eq, 'B4', '=Paquetes!B7', EUR, B)
head(eq, 6, ['Si solo se vendiera…', 'Contribución por unidad (€)', 'Unidades al mes', 'Horas al mes', '¿Cabe en la capacidad?'])
for i, (k, sr) in enumerate(PROD.items(), start=7):
    put(eq, f'A{i}', f'=Supuestos!A{sr}'); put(eq, f'B{i}', f'=Supuestos!B{sr}*(1-{R["mora"]})-Supuestos!F{sr}', EUR)
    put(eq, f'C{i}', f'=IFERROR($B$4/B{i},0)', NUM); put(eq, f'D{i}', f'=C{i}*Paquetes!C{13+i-7}', NUM)
    put(eq, f'E{i}', f'=IF(D{i}<={R["cap"]},"Sí","NO")')
put(eq, 'A13', 'Solo mantenimiento (clientes, mezcla media)'); put(eq, 'B13', f'=Supuestos!B48*(1-{R["mora"]})-Supuestos!F48', EUR)
put(eq, 'C13', '=IFERROR($B$4/B13,0)', NUM); put(eq, 'D13', f'=C13*(Supuestos!C48*{R["uso"]}+Supuestos!D48)', NUM); put(eq, 'E13', f'=IF(D13<={R["cap"]},"Sí","NO")')
head(eq, 15, ['Escenario', 'Primer mes con resultado mensual ≥ retiro bruto', 'Primer mes en que la caja deja de bajar', 'Caja mínima (€)', 'Capital necesario (€)'])
for i, n in enumerate(NAMES, start=16):
    res = f'{n}!{C["Resultado antes de titular e IRPF"]}5:{C["Resultado antes de titular e IRPF"]}40'
    put(eq, f'A{i}', n.replace('_', ' '))
    put(eq, f'B{i}', f'=IFERROR(MATCH(1,INDEX(--({res}>={R["retiro"]}/(1-{R["irpf"]})),0),0),"No en 36 meses")', INT)
    cj = f'{n}!{C["Caja acumulada"]}5:{C["Caja acumulada"]}40'
    put(eq, f'D{i}', f'=MIN({cj})', EUR); put(eq, f'C{i}', f'=IF(MATCH(D{i},{cj},0)=36,"No en 36 meses",MATCH(D{i},{cj},0)+1)', INT)
    put(eq, f'E{i}', f'=MAX(0,{R["capital"]}-D{i})', EUR)
put(eq, 'A21', 'Capital necesario = capital inicial que haría que la caja nunca bajara de cero.', font=NOTE)

# ---------------------------------------------------------------- Dashboard
db = sheet('Dashboard', [40, 15, 15, 15, 3, 15, 15, 15, 15, 15, 15, 15])
title(db, 'Nodavecta · Cuadro de mando del plan (36 meses)', 'ESTIMACIONES basadas en hipótesis editables. No son ingresos garantizados.')
head(db, 4, ['Indicador', 'Año 1', 'Año 2', 'Año 3'])
r = 5
def annual(n, col, yr, agg='SUMIF'):
    return f'=SUMIF({n}!$B$5:$B$40,{yr},{n}!{C[col]}$5:{C[col]}$40)'
TOT = {}
for n in NAMES:
    put(db, f'A{r}', n.replace('_', ' '), font=B, fill=FILL_S)
    for c in 'BCD': db[f'{c}{r}'].fill = FILL_S
    r += 1
    for label, col, fmt in [('Ingresos estimados (€)', 'Ingresos totales', EUR), ('de ellos recurrentes (€)', 'Ingresos recurrentes', EUR),
                            ('Resultado antes de titular e IRPF (€)', 'Resultado antes de titular e IRPF', EUR), ('Flujo de caja del año (€)', 'Flujo de caja', EUR),
                            ('Horas de entrega necesarias', 'Horas de entrega necesarias', INT), ('Horas subcontratadas', 'Horas colaborador', INT)]:
        put(db, f'A{r}', label)
        for yr, c in enumerate('BCD', start=1): put(db, f'{c}{r}', annual(n, col, yr), fmt)
        TOT[(n, col)] = r; r += 1
    put(db, f'A{r}', 'Demanda / capacidad del titular')
    for yr, c in enumerate('BCD', start=1):
        put(db, f'{c}{r}', f'={c}{r-2}/({R["cap"]}*12)', PCT)
    r += 1
    put(db, f'A{r}', 'Caja al cierre (€)')
    for yr, c in enumerate('BCD', start=1): put(db, f'{c}{r}', f'={n}!{C["Caja acumulada"]}{4+12*yr}', EUR)
    r += 1
    put(db, f'A{r}', 'CAC estimado (€ por cliente nuevo)')
    for yr, c in enumerate('BCD', start=1):
        mk, hc, cl = (annual(n, x, yr)[1:] for x in ('Marketing', 'Horas comerciales necesarias', 'Clientes nuevos'))
        put(db, f'{c}{r}', f'=IFERROR(({mk}+{hc}*Paquetes!$B$8)/{cl},0)', EUR)
    r += 1
    put(db, f'A{r}', 'Colaboradores equivalentes (media del año)')
    for yr, c in enumerate('BCD', start=1): put(db, f'{c}{r}', f'={annual(n, "Horas colaborador", yr)[1:]}/12/{R["colabh"]}', '0.0')
    r += 1
    put(db, f'A{r}', 'Horas comerciales / horas no facturables')
    for yr, c in enumerate('BCD', start=1): put(db, f'{c}{r}', f'={annual(n, "Horas comerciales necesarias", yr)[1:]}/(({R["horas"]}-{R["cap"]})*12)', PCT)
    db.conditional_formatting.add(f'B{r}:D{r}', CellIsRule(operator='greaterThan', formula=['1'], font=Font(name=F, color='C00000', bold=True)))
    r += 2
# datos de gráficos (visibles, a la derecha abajo)
gr = sheet('Datos_graficos', [8]+[16]*10)
head(gr, 1, ['Mes', 'Caja conservador', 'Caja intermedio', 'Caja ambicioso', 'Caja precios anteriores', 'Recurrente conservador', 'Recurrente intermedio', 'Recurrente ambicioso', 'Horas necesarias (interm.)', 'Horas necesarias (ambic.)', 'Capacidad titular'])
for m in range(1, 37):
    rr = m+1; src = m+4
    put(gr, f'A{rr}', m, INT)
    for c, n in zip('BCDE', NAMES): put(gr, f'{c}{rr}', f'={n}!{C["Caja acumulada"]}{src}', EUR)
    for c, n in zip('FGH', NAMES): put(gr, f'{c}{rr}', f'={n}!{C["Ingresos recurrentes"]}{src}', EUR)
    put(gr, f'I{rr}', f'=Intermedio!{C["Horas de entrega necesarias"]}{src}', NUM); put(gr, f'J{rr}', f'=Ambicioso!{C["Horas de entrega necesarias"]}{src}', NUM)
    put(gr, f'K{rr}', f'={R["cap"]}', NUM)
# tabla anual de ingresos para barras
head(gr, 40, ['Año', 'Conservador', 'Intermedio', 'Ambicioso', 'Precios anteriores'])
for yr, c in enumerate('BCD', start=1):
    put(gr, f'A{40+yr}', f'Año {yr}')
    for col, n in zip('BCDE', NAMES): put(gr, f'{col}{40+yr}', f'=Dashboard!{c}{TOT[(n, "Ingresos totales")]}', EUR)

COLORS = ['4A5468', COBALTO, SENAL, '12805C']
def style(ch, t, ytitle):
    ch.title = t; ch.title.overlay = False; ch.roundedCorners = False; ch.width = 19; ch.height = 7.6
    ch.y_axis.title = ytitle; ch.y_axis.title.overlay = False; ch.legend.position = 'b'; ch.legend.overlay = False
    ch.x_axis.delete = False; ch.y_axis.delete = False; ch.x_axis.tickLblPos = 'low'; ch.y_axis.number_format = '#,##0'
def line(t, yt, c1, c2, colors, anchor):
    ch = LineChart()
    for i in range(c1, c2+1): ch.add_data(Reference(gr, min_col=i, min_row=1, max_row=37), titles_from_data=True)
    ch.set_categories(Reference(gr, min_col=1, min_row=2, max_row=37))
    for se, col in zip(ch.series, colors):
        se.graphicalProperties.line.solidFill = col; se.graphicalProperties.line.width = 22000; se.smooth = False
    style(ch, t, yt); ch.x_axis.title = 'Mes'; ch.x_axis.title.overlay = False; ch.x_axis.tickLblSkip = 3
    db.add_chart(ch, anchor)
bar = BarChart()
bar.add_data(Reference(gr, min_col=2, max_col=5, min_row=40, max_row=43), titles_from_data=True)
bar.set_categories(Reference(gr, min_col=1, min_row=41, max_row=43))
for se, col in zip(bar.series, COLORS): se.graphicalProperties.solidFill = col
style(bar, 'Ingresos anuales estimados (€)', '€'); db.add_chart(bar, 'F4')
line('Caja acumulada (€)', '€', 2, 5, COLORS, 'F20')
line('Ingresos recurrentes mensuales (€)', '€', 6, 8, COLORS[:3], 'F36')
line('Horas de entrega al mes: demanda y capacidad', 'h', 9, 11, [COBALTO, SENAL, TINTA], 'F52')

wb.move_sheet('Dashboard', -(len(wb.sheetnames)-2))
for w in wb.worksheets:
    w.page_setup.orientation = 'landscape'; w.page_setup.paperSize = w.PAPERSIZE_A4
    w.sheet_properties.pageSetUpPr.fitToPage = True; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0
db.page_setup.fitToHeight = 1
out = AQUI/'modelo-financiero.xlsx'; wb.save(out); print(out)
