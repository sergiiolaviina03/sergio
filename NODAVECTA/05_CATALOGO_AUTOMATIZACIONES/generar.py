#!/usr/bin/env python3
"""Genera desde datos/*.json: el Excel con fórmulas vivas y los dos Markdown (con su PDF y DOCX).

Uso: python3 05_CATALOGO_AUTOMATIZACIONES/generar.py [--sin-documentos]
"""
import json, sys, subprocess, datetime
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter as L
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.worksheet.datavalidation import DataValidation

D = Path(__file__).parent; ROOT = D.parent
sys.path.insert(0, str(D/'datos/origen'))
from construir_catalogo import indice, payback
def leer(p): return json.loads(p.read_text(encoding='utf-8'))
cat = leer(D/'datos/catalogo.json'); A = cat['automatizaciones']; DEP = {d['id']:d for d in cat['departamentos']}
SEC = leer(D/'datos/sectores.json')['sectores']
NEG = leer(ROOT/'_sistema/datos/negocio.json'); COL = {k:v.lstrip('#') for k,v in leer(ROOT/'_sistema/datos/marca.json')['colores'].items()}
CRIT = NEG['indice_noda']['criterios']; BANDAS = NEG['indice_noda']['bandas']
PREC = {p['id']:p['precio'] for p in NEG['precios']['paquetes']}
FECHA = datetime.date.today().isoformat()

# ---------------------------------------------------------------- Excel
BLANCO = Font(name='Calibri', bold=True, color='FFFFFF')
RELLENO = lambda c: PatternFill('solid', fgColor=c)
LINEA = Border(bottom=Side(style='hair', color=COL['linea']))

def cabecera(ws, fila, textos, anchos=None):
    for i,t in enumerate(textos,1):
        c = ws.cell(fila,i,t); c.font = BLANCO; c.fill = RELLENO(COL['tinta']); c.alignment = Alignment(wrap_text=True, vertical='center')
    ws.row_dimensions[fila].height = 32
    for i,w in enumerate(anchos or [],1): ws.column_dimensions[L(i)].width = w

def excel(ruta):
    wb = Workbook()
    info = wb.active; info.title = 'Léeme'
    info.column_dimensions['A'].width = 110
    for i,t in enumerate([
        'Nodavecta · Catálogo de automatizaciones',
        f'Generado el {FECHA} desde datos/catalogo.json. No es una base de resultados reales: todo son HIPÓTESIS de partida.',
        'Celdas en azul: hipótesis editables. Horas, euros, payback, criterios derivados e Índice NODA son fórmulas.',
        'Ahorro bruto = operaciones/mes × (minutos manuales − minutos automatizados) / 60 × coste hora.',
        'Ahorro neto = ahorro bruto − coste mensual medio de terceros. Payback = implantación media / ahorro neto.',
        'El neto no descuenta mantenimiento de Nodavecta ni el tiempo interno de implantación: súmelos antes de decidir.',
        'Las horas liberadas solo son dinero si se dedican a otra cosa útil o evitan contratar o pagar horas extra.',
        'Precios orientativos sin IVA, pendientes de validar en mercado. Licencias y consumos de terceros aparte.',
        NEG['indice_noda']['regla_veto']], 1):
        c = info.cell(i,1,t); c.alignment = Alignment(wrap_text=True, vertical='top')
        if i == 1: c.font = Font(bold=True, size=16, color=COL['tinta'])

    cr = wb.create_sheet('Criterios')
    cabecera(cr, 1, ['Criterio','Peso','Inverso','Cómo puntuar (1 a 5)'], [30,9,10,60])
    for r,c in enumerate(CRIT,2):
        for j,v in enumerate([c['nombre'], c['peso'], 'sí' if c['inverso'] else 'no', c['ayuda']],1): cr.cell(r,j,v)
    n = len(CRIT)+1
    cr.cell(n+1,1,'Total'); cr.cell(n+1,2,f'=SUM(B2:B{n})')
    cr.cell(n+3,1,'Banda desde'); cr.cell(n+3,2,'Nombre'); cr.cell(n+3,4,'Acción')
    for k,b in enumerate(BANDAS):
        r = n+4+k; cr.cell(r,1,b['desde']); cr.cell(r,2,b['nombre']); cr.cell(r,4,b['accion'])
    alta, media = f'Criterios!$A${n+4}', f'Criterios!$A${n+5}'

    ws = wb.create_sheet('Catálogo', 1)
    cols = ['ID','Automatización','Departamento','Complejidad','Sectores','Tecnologías','Demo',
      'Operaciones/mes','Min. manual','Min. automatizado','Coste hora (€)',
      'Implantación desde (€)','Implantación hasta (€)','Terceros/mes desde (€)','Terceros/mes hasta (€)','Plazo mín. (días)','Plazo máx. (días)',
      'Horas ahorradas/mes','Ahorro bruto/mes (€)','Implantación media (€)','Terceros medio/mes (€)','Ahorro neto/mes (€)','Ahorro neto/año (€)','Payback (meses)']
    cols += [c['nombre'] for c in CRIT] + ['Índice NODA','Prioridad','Veto']
    cabecera(ws, 1, cols, [9,52,22,12,34,24,17]+[12]*17+[12]*len(CRIT)+[11,17,9])
    col = {t:L(i) for i,t in enumerate(cols,1)}
    k = {c['id']:col[c['nombre']] for c in CRIT}
    fin = len(A)+1
    for r,a in enumerate(A,2):
        h,c = a['hipotesis'], a['coste']
        base = [a['id'],a['nombre'],DEP[a['departamento']]['nombre'],a['complejidad'],', '.join(a['sectores']),', '.join(a['tecnologias']),a['demo'] or '',
                h['ops_mes'],h['min_manual'],h['min_automatizado'],h['coste_hora'],c['implantacion_desde'],c['implantacion_hasta'],
                c['mensual_terceros_desde'],c['mensual_terceros_hasta'],a['plazo_dias'][0],a['plazo_dias'][1],
                f'=H{r}*(I{r}-J{r})/60', f'=R{r}*K{r}', f'=(L{r}+M{r})/2', f'=(N{r}+O{r})/2', f'=S{r}-U{r}', f'=V{r}*12',
                f'=IF(V{r}>0,T{r}/V{r},"No recupera")']
        for j,v in enumerate(base,1):
            x = ws.cell(r,j,v); x.border = LINEA
            if 8 <= j <= 17: x.font = Font(color=COL['cobalto'])
        ws.cell(r,2).alignment = Alignment(wrap_text=True, vertical='top')
        formulas = {
          'tiempo': f'=1+(I{r}>=2)+(I{r}>=5)+(I{r}>=20)+(I{r}>=60.01)',
          'volumen': f'=1+(H{r}>=20)+(H{r}>=80)+(H{r}>=300)+(H{r}>=1001)',
          'retorno': f'=IF(V{r}<=0,1,IF(X{r}>24,1,IF(X{r}>12,2,IF(X{r}>8,3,IF(X{r}>=4,4,5)))))'}
        for cid,letra in k.items():
            x = ws[f'{letra}{r}']; x.value = formulas.get(cid, a['indice'][cid])
            if cid not in formulas: x.font = Font(color=COL['cobalto'])
        partes = [f"Criterios!$B${i}*({'6-' if q['inverso'] else ''}{k[q['id']]}{r}-{'' if q['inverso'] else '1'})/4" for i,q in enumerate(CRIT,2)]
        partes = [p.replace('6-'+k[q['id']]+str(r)+'-', '(6-'+k[q['id']]+str(r)+')-1') if q['inverso'] else p for p,q in zip(partes,CRIT)]
        ws[f"{col['Índice NODA']}{r}"] = '=ROUND(' + '+'.join(partes) + ',0)'
        ind = f"{col['Índice NODA']}{r}"
        ws[f"{col['Prioridad']}{r}"] = f'=IF({ind}>={alta},Criterios!$B${n+4},IF({ind}>={media},Criterios!$B${n+5},Criterios!$B${n+6}))'
        ws[f"{col['Veto']}{r}"] = f'=IF(OR({k["riesgo"]}{r}=5,{k["datos"]}{r}=1),"SÍ","")'
        for t in ('Horas ahorradas/mes','Payback (meses)'): ws[f'{col[t]}{r}'].number_format = '0.0'
        for t in cols[11:15]+['Ahorro bruto/mes (€)','Implantación media (€)','Terceros medio/mes (€)','Ahorro neto/mes (€)','Ahorro neto/año (€)']:
            ws[f'{col[t]}{r}'].number_format = '#,##0 €'
    ws.freeze_panes = 'C2'; ws.auto_filter.ref = f'A1:{L(len(cols))}{fin}'
    dv = DataValidation(type='whole', operator='between', formula1='1', formula2='5', showErrorMessage=True, error='Valor entre 1 y 5'); ws.add_data_validation(dv)
    for cid in ('frecuencia','errores','estabilidad','datos','complejidad','riesgo'): dv.add(f'{k[cid]}2:{k[cid]}{fin}')
    rng = f"{col['Índice NODA']}2:{col['Índice NODA']}{fin}"
    ws.conditional_formatting.add(rng, CellIsRule(operator='greaterThanOrEqual', formula=[alta], fill=RELLENO('D5EEE4')))
    ws.conditional_formatting.add(rng, CellIsRule(operator='between', formula=[media, f'{alta}-1'], fill=RELLENO('FFE4D6')))

    re_ = wb.create_sheet('Resumen', 2)
    cabecera(re_, 1, ['Departamento','Automatizaciones','Índice NODA medio','Prioridad alta','Horas/mes (suma)','Implantación media (€)','Payback mediano orientativo (meses)'], [34,18,18,15,17,22,30])
    rg = lambda t: f"'Catálogo'!${col[t]}$2:${col[t]}${fin}"
    for r,d in enumerate(cat['departamentos'],2):
        crit = f'{rg("Departamento")},A{r}'
        vals = [d['nombre'], f'=COUNTIF({crit})', f'=AVERAGEIF({crit},{rg("Índice NODA")})', f'=COUNTIFS({crit},{rg("Prioridad")},Criterios!$B${n+4})',
                f'=SUMIF({crit},{rg("Horas ahorradas/mes")})', f'=AVERAGEIF({crit},{rg("Implantación media (€)")})']
        for j,v in enumerate(vals,1): re_.cell(r,j,v)
        fs = [i for i,a in enumerate(A,2) if a['departamento']==d['id']]   # filas contiguas por departamento
        re_.cell(r,7, f"=MEDIAN('Catálogo'!{col['Payback (meses)']}{fs[0]}:{col['Payback (meses)']}{fs[-1]})")
        for j,fmt in ((3,'0'),(5,'0'),(6,'#,##0 €'),(7,'0.0')): re_.cell(r,j).number_format = fmt
    t = len(cat['departamentos'])+2
    re_.cell(t,1,'Total').font = Font(bold=True); re_.cell(t,2,f'=SUM(B2:B{t-1})'); re_.cell(t,4,f'=SUM(D2:D{t-1})')
    re_.cell(t+2,1,'Las horas sumadas no son acumulables en una misma empresa: cada ficha parte de su propia hipótesis de volumen.')
    re_.freeze_panes = 'B2'

    se = wb.create_sheet('Sectores')
    cabecera(se, 1, ['Sector','Regulado','Automatización (ID)','Nombre','Índice NODA','Payback (meses)'], [42,10,18,62,13,16])
    r = 2
    for s in SEC:
        for i in s['automatizaciones']:
            busca = lambda t: f"=INDEX({rg(t)},MATCH(C{r},{rg('ID')},0))"
            for j,v in enumerate([s['nombre'],'sí' if s['regulado'] else 'no',i,busca('Automatización'),busca('Índice NODA'),busca('Payback (meses)')],1):
                se.cell(r,j,v)
            se.cell(r,6).number_format = '0.0'; r += 1
    se.freeze_panes = 'A2'; se.auto_filter.ref = f'A1:F{r-1}'

    for s in wb.worksheets:
        s.page_setup.orientation = 'landscape'; s.page_setup.paperSize = 9; s.sheet_properties.pageSetUpPr.fitToPage = True
        s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
    for _ws in wb.worksheets:  # impresión: apaisado, a lo ancho de una página, cabecera repetida
        _ws.page_setup.orientation = 'landscape'; _ws.page_setup.paperSize = 8 if _ws.max_column > 12 else 9
        _ws.sheet_properties.pageSetUpPr.fitToPage = True; _ws.page_setup.fitToWidth = 1; _ws.page_setup.fitToHeight = 0
        _ws.print_title_rows = _ws.print_title_rows or '1:1'
    wb.save(ruta)

# ---------------------------------------------------------------- Markdown
def num(x, d=0):
    return f'{x:,.{d}f}'.replace(',', ' ').replace('.', ',').replace(' ', '.')
def horas(a): h=a['hipotesis']; return h['ops_mes']*(h['min_manual']-h['min_automatizado'])/60
def banda(i): return next(b['nombre'] for b in BANDAS if i >= b['desde'])
def pb(a):
    p = payback(a['coste'], a['hipotesis']); return 'No se recupera' if p is None else f'{num(p,1)} meses'
def tabla(cab, filas): return '\n'.join(['| '+' | '.join(cab)+' |', '|'+'---|'*len(cab)] + ['| '+' | '.join(str(x) for x in f)+' |' for f in filas])
def lista(xs): return '\n'.join(f'- {x}' for x in xs)
def cabeza(titulo, sub, tipo):
    return f'---\ntitulo: {titulo}\nsubtitulo: {sub}\ntipo: {tipo}\nversion: 1.0\nfecha: {FECHA}\nclasificacion: Cliente\naviso: Cifras de coste, plazo y ahorro orientativas (HIPÓTESIS). Los ejemplos son ficticios; no hay casos de clientes.\n---\n'
NOM_SEC = {s['slug']:s['nombre'] for s in SEC}

def md_catalogo():
    o = [cabeza('Catálogo detallado de automatizaciones', f'{len(A)} fichas en {len(DEP)} departamentos, con flujo, límites y estimación', 'Catálogo'),
      '# Cómo leer este catálogo',
      'Cada ficha describe una automatización posible, no un producto cerrado. Antes de presupuestar se comprueba el proceso real, sus excepciones y el acceso a los sistemas.',
      f"Los precios son orientativos y sin IVA. Referencias actuales: diagnóstico {num(PREC['diagnostico'])} €, auditoría desde {num(PREC['auditoria'])} €, piloto desde {num(PREC['piloto'])} €, proyecto desde {num(PREC['proyecto'])} € y {num(NEG['precios']['tarifa_hora_referencia'])} €/h. Las licencias y consumos de terceros van aparte.",
      'El ahorro bruto se calcula con las hipótesis de cada ficha. El payback descuenta el coste mensual de terceros, pero no el mantenimiento opcional ni el tiempo interno. Una hora liberada no es dinero si no se aprovecha.',
      '> [!AVISO]\n> ' + NEG['indice_noda']['regla_veto'],
      '## Índice NODA', NEG['indice_noda']['descripcion'],
      tabla(['Criterio','Peso','Escala'], [[c['nombre']+(' (resta)' if c['inverso'] else ''), c['peso'], c['ayuda']] for c in CRIT]),
      tabla(['Puntuación','Prioridad','Acción'], [[f"desde {b['desde']}", b['nombre'], b['accion']] for b in BANDAS]),
      '# Índice de fichas']
    for d in DEP.values():
        o += [f"## {d['nombre']}: resumen", tabla(['ID','Automatización','NODA','Desde','Payback'],
              [[a['id'],a['nombre'],indice(a['indice']),f"{num(a['coste']['implantacion_desde'])} €",pb(a)] for a in A if a['departamento']==d['id']])]
    for d in DEP.values():
        o += [f"# {d['nombre']}", d['resumen']]
        for a in (x for x in A if x['departamento']==d['id']):
            c,h,ind = a['coste'], a['hipotesis'], indice(a['indice'])
            veto = ' · VETO: requiere análisis específico antes de un piloto' if a['indice']['riesgo']==5 or a['indice']['datos']==1 else ''
            secs = 'Todos' if a['sectores']==['todos'] else ', '.join(NOM_SEC[s] for s in a['sectores'])
            o += [f"## {a['id']} · {a['nombre']}",
              f"**Índice NODA {ind}** ({banda(ind)}){veto} · Complejidad {a['complejidad']} · Plazo {a['plazo_dias'][0]} a {a['plazo_dias'][1]} días laborables",
              f"**Problema.** {a['problema']}", f"**Hoy, a mano.** {a['manual']}", f"**Automatizado.** {a['automatizado']}",
              '```flujo\n' + '\n'.join(f"{p['tipo']}: {p['texto']}" for p in a['flujo']) + '\n```',
              f"**Decide una persona.** {a['humano']}",
              '### Qué hace falta', tabla(['Herramientas','Requisitos previos'], [['; '.join(a['herramientas']), '; '.join(a['requisitos'])]]),
              tabla(['Entradas','Salidas'], [['; '.join(a['entradas']), '; '.join(a['salidas'])]]),
              '### Controles y límites', '**Validaciones**', lista(a['validaciones']), '**Excepciones**', lista(a['excepciones']), '**Riesgos**', lista(a['riesgos']),
              '### Estimación orientativa',
              tabla(['Concepto','Valor'], [
                ['Implantación', f"{num(c['implantacion_desde'])} a {num(c['implantacion_hasta'])} €"],
                ['Terceros al mes', f"{num(c['mensual_terceros_desde'])} a {num(c['mensual_terceros_hasta'])} €"],
                ['Hipótesis', f"{num(h['ops_mes'])} operaciones/mes; {num(h['min_manual'],1)} min a mano y {num(h['min_automatizado'],1)} min con revisión; {h['coste_hora']} €/h"],
                ['Ahorro estimado', f"{num(horas(a),1)} h/mes; {num(horas(a)*h['coste_hora'])} €/mes brutos"],
                ['Payback (con terceros)', pb(a)]]),
              f"**Indicadores:** {'; '.join(a['indicadores'])}.", f"**Ampliaciones posibles:** {'; '.join(a['ampliaciones'])}.",
              f"**Sectores:** {secs}. **Tecnologías:** {', '.join(a['tecnologias'])}." + (f" **Demostración:** {a['demo']}." if a['demo'] else ''),
              '> [!EJEMPLO]\n> ' + a['ejemplo']]
    return '\n\n'.join(o)+'\n'

def md_sectores():
    por = {a['id']:a for a in A}
    o = [cabeza('Dossier de sectores', f'{len(SEC)} sectores: problemas, propuesta, argumento y límites', 'Dossier comercial').replace('---\n', '---\ndenso: si\n', 1),
      '# Cómo usar este dossier',
      'Sirve para preparar una primera conversación, no para dar por hecho lo que le pasa a una empresa concreta. Los problemas descritos son hipótesis habituales que hay que confirmar. No contiene datos de mercado ni casos de clientes.',
      f"Referencia de entrada: diagnóstico {num(PREC['diagnostico'])} € y piloto desde {num(PREC['piloto'])} € (sin IVA, orientativo).",
      tabla(['Sector','Regulado'], [[s['nombre'], 'Sí: revisar limitaciones' if s['regulado'] else 'No'] for s in SEC])]
    for s in SEC:
        o += [f"# {s['nombre']}", s['resumen']]
        if s['regulado']: o.append('> [!AVISO]\n> Sector con obligaciones reforzadas de privacidad o confidencialidad. Ninguna automatización sustituye la supervisión profesional.')
        o += ['### Problemas habituales', lista(s['problemas']), '### Oportunidades', lista(s['oportunidades']),
          '### Propuesta de valor', s['propuesta_valor'], '**Mensaje comercial:** ' + s['mensaje_comercial'],
          '### Automatizaciones recomendadas', tabla(['ID','Automatización','NODA','Desde','Payback'],
            [[i, por[i]['nombre'], indice(por[i]['indice']), f"{num(por[i]['coste']['implantacion_desde'])} €", pb(por[i])] for i in s['automatizaciones']]),
          '### Argumento económico', s['argumento_economico'], '### Limitaciones', lista(s['limitaciones']),
          f"**Demostraciones relacionadas:** {', '.join(s['demos'])}.", '> [!LEGAL]\n> Las obligaciones normativas citadas son orientativas y deben confirmarse para cada cliente.']
    return '\n\n'.join(o)+'\n'

if __name__ == '__main__':
    excel(D/'catalogo-automatizaciones.xlsx')
    (D/'fuentes').mkdir(exist_ok=True)
    mds = [D/'fuentes/catalogo-detallado-automatizaciones.md', D/'fuentes/dossier-sectores.md']
    mds[0].write_text(md_catalogo(), encoding='utf-8'); mds[1].write_text(md_sectores(), encoding='utf-8')
    if '--sin-documentos' not in sys.argv:
        subprocess.run([sys.executable, str(ROOT/'_sistema/lib/docgen.py'), *map(str, mds)], check=True)
    print('Generado')
