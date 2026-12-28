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
from openpyxl.worksheet.datavalidation import DataValidation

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
_DV = {}
def validar(ws, ref, lo, hi):
    """Validación numérica de una celda de entrada (una regla por hoja y rango)."""
    if (ws.title, lo, hi) not in _DV:
        d = DataValidation(type='decimal', operator='between', formula1=str(lo), formula2=str(hi), allow_blank=False,
                           showErrorMessage=True, errorTitle='Valor no válido', error=f'Escribe un número entre {lo} y {hi}.')
        ws.add_data_validation(d); _DV[(ws.title, lo, hi)] = d
    _DV[(ws.title, lo, hi)].add(ref)
def inp(ws, ref, v, fmt=None, lim=None):
    validar(ws, ref, *(lim or ((0, 1) if fmt == PCT else (0, 1000000))))
    return put(ws, ref, v, fmt, BLUE, FILL_IN)
def head(ws, row, vals, col=1):
    for i, v in enumerate(vals):
        c = ws.cell(row, col+i, v); c.font = H; c.fill = FILL_H
        c.alignment = Alignment(wrap_text=True, vertical='center')
def title(ws, text, sub):
    put(ws, 'A1', text, font=T); put(ws, 'A2', sub, font=NOTE)

# ---------------------------------------------------------------- Léeme
ws = sheet('Léeme', [38, 100], first=True)
title(ws, 'Nodavecta · Modelo financiero', 'Estimaciones para decidir. NO son ingresos garantizados ni datos de mercado: no hay clientes ni histórico.')
for i, (a, b) in enumerate([
    ('Qué puedes editar', 'Solo las celdas con texto AZUL y fondo amarillo (Supuestos, Proyecto, Paquetes, Autónomos y Sensibilidad). Todas tienen validación de rango. El resto son fórmulas.'),
    ('Por dónde empezar', '1) Dashboard: resultado y veredicto. 2) Sensibilidad: qué pasa si te equivocas. 3) Supuestos: cambia las hipótesis por tus datos reales.'),
    ('Quién trabaja', 'Sergio Laviña Pérez, una sola persona. Lo que no cabe en tus horas solo existe si contratas colaboradores (Supuestos, bloque 7), con su coste.'),
    ('Veredicto de viabilidad', 'VIABLE = los colaboradores necesarios no superan el máximo previsto, las horas de venta caben en tus horas no facturables y la caja no baja de cero.'),
    ('Supuestos', 'Precios (negocio.json), capacidad, costes, ventas previstas, cobros, impuestos y colaboradores.'),
    ('Paquetes', 'Margen por paquete y precio mínimo sostenible.'),
    ('Proyecto', 'Rentabilidad de un proyecto concreto (presupuesto frente a horas reales). Precargado con un EJEMPLO FICTICIO.'),
    ('Conservador / Intermedio / Ambicioso', '36 meses cada uno, misma estructura de fórmulas.'),
    ('Precios_anteriores', 'Comparación: escenario intermedio con los precios anteriores (450 / 1.400 / 1.200 / 3.500 €).'),
    ('Sensibilidad', 'El escenario intermedio recalculado cambiando una hipótesis cada vez, y márgenes por precio y desviación. Los cálculos están en las hojas ocultas S01 a S10.'),
    ('Equilibrio', 'Punto de equilibrio en ventas y horas.'),
    ('IVA', 'Todo sin IVA. Se supone que el IVA repercutido y soportado se liquida aparte (modelo 303).'),
    ('IRPF', 'Provisión plana sobre el resultado mensual positivo: simplificación. No sustituye a la gestoría ni calcula la tarifa progresiva.'),
    ('Regenerar y comprobar', 'python3 14_FINANZAS/generar_modelo.py (sobrescribe los cambios manuales) y python3 14_FINANZAS/verificar_modelo.py.'),
], start=4):
    put(ws, f'A{i}', a, font=B).alignment = Alignment(vertical='top')
    put(ws, f'B{i}', b).alignment = Alignment(wrap_text=True, vertical='top')
    ws.row_dimensions[i].height = 15 * (1 + len(b) // 105)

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
s = sheet('Supuestos', [52, 15, 15, 15, 15, 15, 15, 15, 15, 15, 75])
title(s, 'Supuestos editables', 'Azul/amarillo = editable. ESTIMACIÓN = hipótesis propia sin dato de mercado: sustituir por datos reales en cuanto existan.')
R = {}
def block(r, text):
    put(s, f'A{r}', text, font=Font(name=F, bold=True, size=12, color=COBALTO))
def row(r, key, label, val, fmt, note='', lim=None):
    put(s, f'A{r}', label); inp(s, f'B{r}', val, fmt, lim); put(s, f'K{r}', note, font=NOTE); R[key] = f'Supuestos!$B${r}'

block(4, '1. Capacidad y tiempos (una persona)')
row(5, 'horas', 'Horas de trabajo al mes', 140, INT, 'ESTIMACIÓN: ~7,5 h/día, descontadas vacaciones y festivos.', (1, 250))
row(6, 'fact', '% de horas dedicadas a entrega (facturable)', .60, PCT, 'ESTIMACIÓN: el resto es venta, administración y formación propia.', (0.1, 1))
put(s, 'A7', 'Capacidad de entrega (h/mes)', font=B); put(s, 'B7', '=B5*B6', NUM, B); R['cap'] = 'Supuestos!$B$7'
row(8, 'desv', 'Desviación de horas sobre lo previsto', .25, PCT, 'ESTIMACIÓN: sin histórico, se asume que todo cuesta un 25 % más.', (0, 3))
row(9, 'colab', 'Coste por hora de colaborador externo (€)', 38, EUR, 'ESTIMACIÓN: pedir presupuestos antes de contar con ello.')
row(10, 'coord', 'Tu tiempo de coordinación (% de horas subcontratadas)', .15, PCT, 'ESTIMACIÓN.', (0, 0.6))
row(11, 'colabh', 'Horas al mes que aporta cada colaborador', 80, INT, 'ESTIMACIÓN (media jornada).', (1, 168))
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
row(26, 'capital', 'Capital inicial aportado (€)', 6000, EUR, 'ESTIMACIÓN: decisión tuya.')
row(27, 'inicial', 'Gastos de puesta en marcha, mes 1 (€)', 1800, EUR, 'ESTIMACIÓN: revisión legal de plantillas, marca, equipo menor. Sin verificar.')
row(28, 'cobro', '% de cada proyecto cobrado en el mes de venta', .50, PCT, 'Condición propuesta: 50 % al aceptar, 50 % al entregar.')
row(29, 'mora', 'Impagos (% de la facturación)', .03, PCT, 'ESTIMACIÓN.')
row(30, 'irpf', 'Provisión de IRPF sobre resultado positivo', .20, PCT, 'Simplificación; la gestoría debe revisarlo.')
row(31, 'retiro', 'Tu retiro mensual desde el mes 7 (€)', 1500, EUR, 'Objetivo personal; no es un gasto deducible.')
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
put(s, 'K36', 'Precios vigentes y horas: negocio.json. Precio anterior: solo para comparar. Preventa, garantía y variables: ESTIMACIÓN. Formación: 3 h de sesión + 2 h de preparación.', font=NOTE)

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
head(s, 53, ['Producto', 'Conserv. año 1', 'Conserv. año 2', 'Conserv. año 3', 'Interm. año 1', 'Interm. año 2', 'Interm. año 3', 'Ambic. año 1', 'Ambic. año 2', 'Ambic. año 3'])
ventas = {'diagnostico': [8, 12, 14, 12, 18, 20, 14, 24, 28], 'auditoria': [1, 2, 3, 2, 4, 5, 2, 5, 7],
          'piloto': [3, 6, 7, 6, 9, 10, 7, 12, 14], 'proyecto': [1, 2, 2, 2, 3, 4, 2, 5, 7],
          'formacion': [1, 2, 3, 2, 4, 5, 3, 5, 6], 'bolsa': [1, 2, 2, 2, 3, 4, 2, 4, 5]}
VR = {}
for i, (k, vals) in enumerate(ventas.items(), start=54):
    put(s, f'A{i}', s[f'A{PROD[k]}'].value); VR[k] = i
    for j, v in enumerate(vals):
        inp(s, f'{"BCDEFGHIJ"[j]}{i}', v, INT)
ESC = {'Conservador': 'BCD', 'Intermedio': 'EFG', 'Ambicioso': 'HIJ'}
put(s, 'A60', 'Parámetros por escenario'); head(s, 60, ['Parámetro', 'Conservador', 'Intermedio', 'Ambicioso'])
for r, (l, vals, fmt) in enumerate([('% de pilotos y proyectos que contratan mantenimiento', [.35, .45, .5], PCT),
                                    ('Gasto en marketing y captación (€/mes)', [80, 150, 400], EUR),
                                    ('Conversaciones gratuitas por cliente nuevo', [6, 5, 4], NUM),
                                    ('% de pilotos que vienen de un diagnóstico (descuento 50 %)', [.6, .6, .6], PCT)], start=61):
    put(s, f'A{r}', l)
    for c, v in zip('BCD', vals): inp(s, f'{c}{r}', v, fmt)
put(s, 'A66', 'Rampa del año 1 (peso de cada mes; suma 12)')
ramp = [0, .25, .5, .75, 1, 1, 1.25, 1.25, 1.5, 1.5, 1.5, 1.5]
for i, v in enumerate(ramp):
    r = 67+i; put(s, f'A{r}', f'Mes {i+1}'); inp(s, f'B{r}', v, '0.00', (0, 3))
put(s, 'A79', 'Comprobación: suma de la rampa'); put(s, 'B79', '=SUM(B67:B78)', '0.00', B)
block(81, '7. Colaboradores externos (lo que no cabe en tus horas)')
head(s, 82, ['Parámetro', 'Conserv. año 1', 'Conserv. año 2', 'Conserv. año 3', 'Interm. año 1', 'Interm. año 2', 'Interm. año 3', 'Ambic. año 1', 'Ambic. año 2', 'Ambic. año 3'])
put(s, 'A83', 'Máximo de colaboradores a media jornada disponibles')
for j, v in enumerate([0, 0, 0, 0, 1, 1, 1, 2, 2]):
    inp(s, f'{"BCDEFGHIJ"[j]}83', v, INT, (0, 4))
row(84, 'alta', 'Coste de incorporar cada colaborador (€, una vez)', 400, EUR, 'ESTIMACIÓN: contrato, encargo de tratamiento, accesos y primera formación.')
row(85, 'maxv', '% máximo de tus horas no facturables dedicable a vender', .80, PCT, 'ESTIMACIÓN: el resto es administración.')
put(s, 'A87', 'Antes de contar con un colaborador: contrato mercantil, encargo de tratamiento y prueba pagada. Vigila el riesgo de falso autónomo o TRADE con tu gestoría. No hay ningún colaborador comprometido.', font=NOTE)
put(s, 'C48', s['C48'].value, NUM, B)
put(s, 'F48', s['F48'].value, EUR2, B)
put(s, 'H48', '=IF(ABS(E48-1)>0.001,"REVISA: el reparto de clientes debe sumar 100 %","")', font=Font(name=F, bold=True, color='C00000'))
put(s, 'C79', '=IF(ABS(B79-12)>0.001,"REVISA: la rampa debe sumar 12","")', font=Font(name=F, bold=True, color='C00000'))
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
        'Cobros', 'Provisión IRPF', 'Retiro titular', 'Flujo de caja', 'Caja acumulada', 'Clientes nuevos', 'Horas comerciales necesarias',
        'Colaboradores activos', 'Alta de colaboradores']
from openpyxl.utils import get_column_letter as L
C = {n: L(i+1) for i, n in enumerate(COLS)}
FIRST, LAST = 5, 40
def escenario(name, cols, pidx, anterior=False, shock=None):
    """cols: columnas de ventas en Supuestos; pidx: columna de parámetros (B,C,D); shock: hipótesis sustituidas (sensibilidad)."""
    sh = {'ventas': '1', 'precio': '1', 'fijos': '1', 'desv': R['desv'], 'baja': R['baja'], 'colab': R['colab'], 'cobro': R['cobro'], **(shock or {})}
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
            w(col, f'=Supuestos!${cols[yr-1]}${VR[k]}/12*{C["Rampa"]}{r}*{sh["ventas"]}', '0.00')
        units = [f'{C[c]}{r}' for c in COLS[3:9]]
        d, a, pi, py, fo, bo = units
        w('Altas mant.', f'=({pi}+{py})*Supuestos!${pidx}$61', '0.00')
        base = 0 if m == 1 else f'{C["Clientes mant."]}{prev}*(1-{sh["baja"]})'
        w('Clientes mant.', f'={base}+{C["Altas mant."]}{r}', '0.00')
        w('Ingresos puntuales', '=(' + '+'.join(f'{u}*Supuestos!${price}${PROD[k]}' for u, k in zip(units, ventas)) + f')*{sh["precio"]}')
        w('Descuentos diagnóstico', f'=MIN({pi}*Supuestos!${pidx}$64,{d})*Supuestos!${price}${PROD["diagnostico"]}*0.5*{sh["precio"]}')
        mp = 'G' if anterior else 'B'
        w('Ingresos recurrentes', f'={C["Clientes mant."]}{r}*Supuestos!${mp}$48*{sh["precio"]}')
        w('Ingresos totales', f'={C["Ingresos puntuales"]}{r}-{C["Descuentos diagnóstico"]}{r}+{C["Ingresos recurrentes"]}{r}')
        h = '+'.join(f'{u}*(Supuestos!$C${PROD[k]}*(1+{sh["desv"]})+Supuestos!$E${PROD[k]})' for u, k in zip(units, ventas))
        w('Horas de entrega necesarias', f'={h}+{C["Clientes mant."]}{r}*(Supuestos!$C$48*{R["uso"]}+Supuestos!$D$48)', NUM)
        w('Capacidad titular (h)', f'={R["cap"]}', NUM)
        need, cap = f'{C["Horas de entrega necesarias"]}{r}', f'{C["Capacidad titular (h)"]}{r}'
        w('Horas colaborador', f'=MAX(0,{need}-{cap})/(1-{R["coord"]})', NUM)
        w('Horas titular', f'=MIN({need},{cap})', NUM)
        w('Coste colaborador', f'={C["Horas colaborador"]}{r}*{sh["colab"]}')
        v = '+'.join(f'{u}*Supuestos!$F${PROD[k]}' for u, k in zip(units, ventas))
        w('Variables', f'={v}+{C["Clientes mant."]}{r}*Supuestos!$F$48')
        w('Fijos', f'={R["fijos"]}*{sh["fijos"]}'); w('Marketing', f'=Supuestos!${pidx}$62')
        w('Puesta en marcha', f'={R["inicial"]}' if m == 1 else 0)
        w('Resultado antes de cuota', f'={C["Ingresos totales"]}{r}*(1-{R["mora"]})' + ''.join(f'-{C[c]}{r}' for c in ('Coste colaborador', 'Variables', 'Fijos', 'Marketing', 'Puesta en marcha', 'Alta de colaboradores')))
        if yr == 1: q = "='Autónomos'!$B$29"
        else:
            rng = f'${C["Resultado antes de cuota"]}${FIRST}:${C["Resultado antes de cuota"]}${LAST}'
            q = f"=INDEX('Autónomos'!$D$5:$D$19,MATCH(MAX(0,SUMIF($B${FIRST}:$B${LAST},B{r},{rng})*(1-{R['gdj']})/12),'Autónomos'!$B$5:$B$19,1))"
        w('Cuota autónomo', q)
        w('Resultado antes de titular e IRPF', f'={C["Resultado antes de cuota"]}{r}-{C["Cuota autónomo"]}{r}')
        punt = lambda rr: f'({C["Ingresos puntuales"]}{rr}-{C["Descuentos diagnóstico"]}{rr})'
        cob = f'{C["Ingresos recurrentes"]}{r}+{punt(r)}*{sh["cobro"]}' + ('' if m == 1 else f'+{punt(prev)}*(1-{sh["cobro"]})')
        w('Cobros', f'=({cob})*(1-{R["mora"]})')
        w('Provisión IRPF', f'=MAX(0,{C["Resultado antes de titular e IRPF"]}{r})*{R["irpf"]}')
        w('Retiro titular', f'={R["retiro"]}' if m >= 7 else 0)
        out = ''.join(f'-{C[c]}{r}' for c in ('Coste colaborador', 'Variables', 'Fijos', 'Marketing', 'Puesta en marcha', 'Alta de colaboradores', 'Cuota autónomo', 'Provisión IRPF', 'Retiro titular'))
        w('Flujo de caja', f'={C["Cobros"]}{r}{out}')
        w('Caja acumulada', f'={R["capital"]}+{C["Flujo de caja"]}{r}' if m == 1 else f'={C["Caja acumulada"]}{prev}+{C["Flujo de caja"]}{r}')
        w('Clientes nuevos', f'={d}+{a}+{pi}*(1-Supuestos!${pidx}$64)', '0.00')
        w('Horas comerciales necesarias', f'={C["Clientes nuevos"]}{r}*Supuestos!${pidx}$63*0.75+({a}+{pi}+{py})*3', NUM)
        w('Colaboradores activos', f'=ROUNDUP(ROUND({C["Horas colaborador"]}{r}/{R["colabh"]},4),0)', INT)
        ac = C['Colaboradores activos']
        antes = '0' if m == 1 else f'MAX({ac}$5:{ac}{prev})'
        w('Alta de colaboradores', f'=MAX(0,{ac}{r}-{antes})*{R["alta"]}')
    ws.freeze_panes = 'D5'
    ws.conditional_formatting.add(f'{C["Caja acumulada"]}5:{C["Caja acumulada"]}40', CellIsRule(operator='lessThan', formula=['0'], font=Font(name=F, color='C00000', bold=True)))
    ws.conditional_formatting.add(f'{C["Horas colaborador"]}5:{C["Horas colaborador"]}40', CellIsRule(operator='greaterThan', formula=['0.05'], fill=PatternFill('solid', bgColor='FFE3D6')))
    return ws

escenario('Conservador', ESC['Conservador'], 'B')
escenario('Intermedio', ESC['Intermedio'], 'C')
escenario('Ambicioso', ESC['Ambicioso'], 'D')
escenario('Precios_anteriores', ESC['Intermedio'], 'C', anterior=True)
NAMES = ['Conservador', 'Intermedio', 'Ambicioso', 'Precios_anteriores']
MAXCOL = {'Conservador': 'BCD', 'Intermedio': 'EFG', 'Ambicioso': 'HIJ', 'Precios_anteriores': 'EFG'}
def rango(n, col): return f'{n}!${C[col]}$5:${C[col]}$40'
def por_anio(fn, n, col, yr): return f'{fn}({rango(n, col)},{n}!$B$5:$B$40,{yr})'
def veredicto(n, yr, cols='EFG'):
    return (f'IF({por_anio("_xlfn.MAXIFS", n, "Colaboradores activos", yr)}>Supuestos!${cols[yr-1]}$83,"NO: horas",'
            f'IF({rango(n, "Horas comerciales necesarias").join(["SUMIF(" + n + "!$B$5:$B$40," + str(yr) + ",", ")"])}>({R["horas"]}-{R["cap"]})*12*{R["maxv"]},"NO: ventas",'
            f'IF({por_anio("_xlfn.MINIFS", n, "Caja acumulada", yr)}<0,"NO: caja","VIABLE")))')

# ---------------------------------------------------------------- Sensibilidad
# (id, descripción, clave, valor por defecto, formato, límites)
SHOCKS = [('S01', 'Base (escenario intermedio)', None, None, None, None),
          ('S02', 'Vendes un 20 % menos', 'ventas', .8, PCT, (0, 3)), ('S03', 'Vendes un 40 % menos', 'ventas', .6, PCT, (0, 3)),
          ('S04', 'Vendes un 20 % más', 'ventas', 1.2, PCT, (0, 3)), ('S05', 'Tienes que bajar precios un 15 %', 'precio', .85, PCT, (0, 3)),
          ('S06', 'Las horas se desvían un 50 %', 'desv', .5, PCT, (0, 3)), ('S07', 'Bajas de mantenimiento del 6 % al mes', 'baja', .06, PCT, (0, 1)),
          ('S08', 'Colaborador a 50 € por hora', 'colab', 50, EUR, (0, 500)), ('S09', 'Todo se cobra al mes siguiente', 'cobro', 0, PCT, (0, 1)),
          ('S10', 'Costes fijos un 30 % mayores', 'fijos', 1.3, PCT, (0, 3))]
se_ = sheet('Sensibilidad', [42, 15, 16, 16, 16, 16, 20, 18])
title(se_, 'Qué pasa si te equivocas', 'Cada fila cambia una sola hipótesis del escenario intermedio (36 meses). El valor de la columna B es editable.')
head(se_, 4, ['Caso', 'Valor supuesto', 'Caja mínima (€)', 'Caja al cierre año 3 (€)', 'Frente a la base (€)', 'Resultado año 3 (€)', 'Pico de colaboradores', 'Veredicto año 3'])
se_.row_dimensions[4].height = 32
for i, (sid, desc, key, val, fmt, lim) in enumerate(SHOCKS, start=5):
    put(se_, f'A{i}', desc)
    if key: inp(se_, f'B{i}', val, '0%' if fmt == PCT else fmt, lim)
    ws_ = escenario(sid, ESC['Intermedio'], 'C', shock={key: f'Sensibilidad!$B${i}'} if key else None)
    ws_.sheet_state = 'hidden'
    put(se_, f'C{i}', f'=MIN({rango(sid, "Caja acumulada")})', EUR); put(se_, f'D{i}', f'={sid}!{C["Caja acumulada"]}40', EUR)
    put(se_, f'E{i}', f'=D{i}-$D$5', EUR); put(se_, f'F{i}', '=' + por_anio('SUMIF', sid, 'Resultado antes de titular e IRPF', 3).replace(f'SUMIF({rango(sid, "Resultado antes de titular e IRPF")},{sid}!$B$5:$B$40,3)', f'SUMIF({sid}!$B$5:$B$40,3,{rango(sid, "Resultado antes de titular e IRPF")})'), EUR)
    put(se_, f'G{i}', f'=MAX({rango(sid, "Colaboradores activos")})', '0')
    put(se_, f'H{i}', f'={veredicto(sid, 3)}')
put(se_, 'A16', '«NO: horas» = necesitarías más colaboradores de los previstos: habría que rechazar o aplazar ventas.', font=NOTE)
r0 = 18
for k, nombre in (('piloto', 'Piloto'), ('proyecto', 'Proyecto')):
    sr = PROD[k]
    put(se_, f'A{r0}', f'Margen del paquete {nombre.lower()}: precio (columnas) y desviación de horas (filas)', font=Font(name=F, bold=True, size=12, color=COBALTO))
    put(se_, f'A{r0+1}', 'Desviación de horas ↓ / variación de precio →', font=B)
    for c, v in zip('BCDEF', (-.2, -.1, 0, .1, .2)): inp(se_, f'{c}{r0+1}', v, '+0%;-0%;0%', (-0.9, 2))
    for j, d in enumerate((0, .25, .5, .75), start=r0+2):
        inp(se_, f'A{j}', d, '0%', (0, 3))
        for c in 'BCDEF':
            precio = f'Supuestos!$B${sr}*(1+{c}${r0+1})'
            coste = f'((Supuestos!$C${sr}*(1+$A{j})+Supuestos!$D${sr}+Supuestos!$E${sr})*Paquetes!$B$8+Supuestos!$F${sr})'
            put(se_, f'{c}{j}', f'=IFERROR(1-{coste}/({precio}),0)', PCT)
    se_.conditional_formatting.add(f'B{r0+2}:F{r0+5}', CellIsRule(operator='lessThan', formula=['0'], fill=PatternFill('solid', bgColor='FFD0BA')))
    r0 += 8
se_.conditional_formatting.add('H5:H14', FormulaRule(formula=['LEFT(H5,2)="NO"'], font=Font(name=F, color='C00000', bold=True)))

# ---------------------------------------------------------------- Equilibrio
eq = sheet('Equilibrio', [52, 18, 18, 18, 16])
title(eq, 'Punto de equilibrio mensual', 'Cuánto hay que vender para cubrir fijos, cuota, marketing y tu retiro (con IRPF).')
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
db = sheet('Dashboard', [44] + [13]*9)
title(db, 'Nodavecta · Cuadro de mando del plan a 36 meses', 'ESTIMACIONES sobre hipótesis editables (hoja Supuestos). No son ingresos garantizados. Una sola persona, más los colaboradores previstos.')
TRES = [('Conservador', 'B'), ('Intermedio', 'E'), ('Ambicioso', 'H')]
CENTRO = Alignment(horizontal='center', vertical='center')
put(db, 'A4', 'Escenario', font=H, fill=FILL_H); put(db, 'A5', 'Indicador', font=H, fill=FILL_H)
def L_(col, k): return L(col_index(col) + k)
from openpyxl.utils import column_index_from_string as col_index
for n, c0 in TRES:
    db.merge_cells(f'{c0}4:{L_(c0, 2)}4'); put(db, f'{c0}4', n, font=H, fill=FILL_H).alignment = CENTRO
    for k in range(3):
        put(db, f'{L_(c0, k)}5', f'Año {k+1}', font=H, fill=FILL_H).alignment = CENTRO
def suma(n, col, yr): return f'SUMIF({n}!$B$5:$B$40,{yr},{rango(n, col)})'
FILAS = [
    ('Ingresos estimados (€)', lambda n, y: f'={suma(n, "Ingresos totales", y)}', EUR),
    ('de ellos recurrentes (€)', lambda n, y: f'={suma(n, "Ingresos recurrentes", y)}', EUR),
    ('Resultado antes de tu retiro e IRPF (€)', lambda n, y: f'={suma(n, "Resultado antes de titular e IRPF", y)}', EUR),
    ('Caja al cierre del año (€)', lambda n, y: f'={n}!{C["Caja acumulada"]}{4+12*y}', EUR),
    ('Caja mínima del año (€)', lambda n, y: f'={por_anio("_xlfn.MINIFS", n, "Caja acumulada", y)}', EUR),
    ('Demanda de entrega / tu capacidad', lambda n, y: f'={suma(n, "Horas de entrega necesarias", y)}/({R["cap"]}*12)', '0%'),
    ('Colaboradores a media jornada (pico)', lambda n, y: f'={por_anio("_xlfn.MAXIFS", n, "Colaboradores activos", y)}', '0'),
    ('Coste de colaboradores (€)', lambda n, y: f'={suma(n, "Coste colaborador", y)}+{suma(n, "Alta de colaboradores", y)}', EUR),
    ('Horas de venta / tus horas no facturables', lambda n, y: f'={suma(n, "Horas comerciales necesarias", y)}/(({R["horas"]}-{R["cap"]})*12)', '0%'),
    ('Coste de captar un cliente (€)', lambda n, y: f'=IFERROR(({suma(n, "Marketing", y)}+{suma(n, "Horas comerciales necesarias", y)}*Paquetes!$B$8)/{suma(n, "Clientes nuevos", y)},0)', EUR),
    ('Veredicto', lambda n, y: '=' + veredicto(n, y, MAXCOL[n]), None)]
TOT = {}
for i, (label, f, fmt) in enumerate(FILAS, start=6):
    put(db, f'A{i}', label, font=B if label == 'Veredicto' else NOR)
    for n, c0 in TRES:
        for k in range(3):
            c = put(db, f'{L_(c0, k)}{i}', f(n, k+1), fmt, B if label == 'Veredicto' else NOR, FILL_S if n == 'Intermedio' else None)
            c.alignment = Alignment(horizontal='right'); c.border = THIN
    db[f'A{i}'].border = THIN
    if i == 6: TOT = {(n, y): f'{L_(c0, y-1)}6' for n, c0 in TRES for y in (1, 2, 3)}
db.conditional_formatting.add('B16:J16', FormulaRule(formula=['LEFT(B16,2)="NO"'], font=Font(name=F, color='C00000', bold=True), fill=PatternFill('solid', bgColor='FFD0BA')))
db.conditional_formatting.add('B9:J10', CellIsRule(operator='lessThan', formula=['0'], font=Font(name=F, color='C00000', bold=True)))
db.freeze_panes = 'B6'
# datos de gráficos
gr = sheet('Datos_graficos', [8]+[18]*9)
head(gr, 1, ['Mes', 'Conservador', 'Intermedio', 'Ambicioso', 'Conservador', 'Intermedio', 'Ambicioso', 'Intermedio', 'Ambicioso', 'Tu capacidad'])
for m in range(1, 37):
    rr = m+1; src = m+4
    put(gr, f'A{rr}', m, INT)
    for c, n in zip('BCD', NAMES): put(gr, f'{c}{rr}', f'={n}!{C["Caja acumulada"]}{src}', EUR)
    for c, n in zip('EFG', NAMES): put(gr, f'{c}{rr}', f'={n}!{C["Ingresos recurrentes"]}{src}', EUR)
    put(gr, f'H{rr}', f'=Intermedio!{C["Horas de entrega necesarias"]}{src}', NUM); put(gr, f'I{rr}', f'=Ambicioso!{C["Horas de entrega necesarias"]}{src}', NUM)
    put(gr, f'J{rr}', f'={R["cap"]}', NUM)
head(gr, 40, ['Año', 'Conservador', 'Intermedio', 'Ambicioso'])
for y in (1, 2, 3):
    put(gr, f'A{40+y}', f'Año {y}')
    for c, n in zip('BCD', NAMES): put(gr, f'{c}{40+y}', f'=Dashboard!{TOT[(n, y)]}', EUR)

COLORS = ['8A93A6', COBALTO, SENAL]
def style(ch, t, ytitle):
    ch.title = t; ch.title.overlay = False; ch.roundedCorners = False; ch.width = 14.2; ch.height = 7.2
    ch.legend.position = 'b'; ch.legend.overlay = False
    ch.x_axis.delete = False; ch.y_axis.delete = False; ch.x_axis.tickLblPos = 'low'; ch.y_axis.number_format = '#,##0'
def line(t, c1, c2, colors, anchor):
    ch = LineChart()
    for i in range(c1, c2+1): ch.add_data(Reference(gr, min_col=i, min_row=1, max_row=37), titles_from_data=True)
    ch.set_categories(Reference(gr, min_col=1, min_row=2, max_row=37))
    for se, col in zip(ch.series, colors):
        se.graphicalProperties.line.solidFill = col; se.graphicalProperties.line.width = 28000; se.smooth = False; se.marker.symbol = 'none'
    style(ch, t, ''); ch.x_axis.tickLblSkip = 6; ch.x_axis.tickMarkSkip = 6
    db.add_chart(ch, anchor)
bar = BarChart()
bar.add_data(Reference(gr, min_col=2, max_col=4, min_row=40, max_row=43), titles_from_data=True)
bar.set_categories(Reference(gr, min_col=1, min_row=41, max_row=43))
for se, col in zip(bar.series, COLORS): se.graphicalProperties.solidFill = col
style(bar, 'Ingresos anuales (€)', ''); db.add_chart(bar, 'A18')
line('Caja acumulada por mes (€)', 2, 4, COLORS, 'E18')
line('Ingresos recurrentes al mes (€)', 5, 7, COLORS, 'A33')
line('Horas de entrega al mes', 8, 10, [COBALTO, SENAL, TINTA], 'E33')

wb.move_sheet('Dashboard', -wb.sheetnames.index('Dashboard')+1)
wb.active = 1
for w in wb.worksheets: w.sheet_view.tabSelected = w.title == 'Dashboard'
for w in wb.worksheets:
    w.page_setup.orientation = 'landscape'; w.page_setup.paperSize = w.PAPERSIZE_A4
    w.sheet_properties.pageSetUpPr.fitToPage = True; w.page_setup.fitToWidth = 1; w.page_setup.fitToHeight = 0
db.page_setup.fitToHeight = 1
for w in wb.worksheets:
    if w['A4'].value == 'Mes':   # hojas de 36 meses: 3 páginas de ancho, repitiendo mes y año
        w.page_setup.fitToWidth = 3; w.print_title_cols = 'A:B'; w.print_title_rows = '4:4'
out = AQUI/'modelo-financiero.xlsx'; wb.save(out); print(out)
