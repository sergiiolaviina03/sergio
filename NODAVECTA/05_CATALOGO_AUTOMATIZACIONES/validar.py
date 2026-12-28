#!/usr/bin/env python3
"""Valida catalogo.json y sectores.json contra _sistema/CONTRATO.md. Sale con 1 si hay errores."""
import json, re, sys, difflib
from collections import Counter
from pathlib import Path
D = Path(__file__).parent; ROOT = D.parent
cat = json.loads((D/'datos/catalogo.json').read_text(encoding='utf-8'))
sec = json.loads((D/'datos/sectores.json').read_text(encoding='utf-8'))
contrato = (ROOT/'_sistema/CONTRATO.md').read_text(encoding='utf-8')
def bloque(t): return [x.strip() for x in re.split(r'[,\n]', contrato.split(t)[1].split('\n## ')[0].split('\n',1)[1]) if x.strip()]
DEPS = bloque('## Departamentos'); SECT = bloque('## Sectores'); DEMOS = bloque('## Demostraciones')
E = []
PRECIOS = {p['id']:p['precio'] for p in json.loads((ROOT/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))['precios']['paquetes']}
PILOTO, PROYECTO = PRECIOS['piloto'], PRECIOS['proyecto']
def err(c, m): E.append(f'{c}: {m}')

STR = 'id slug nombre departamento complejidad problema manual automatizado humano ejemplo'.split()
LST = 'sectores tecnologias herramientas requisitos entradas salidas validaciones excepciones riesgos indicadores ampliaciones'.split()
CRIT = 'frecuencia tiempo volumen errores estabilidad datos retorno complejidad riesgo'.split()
A = cat['automatizaciones']; ids = [a['id'] for a in A]
if len(A) < 110: err('catálogo', f'solo {len(A)} automatizaciones')
if [d['id'] for d in cat['departamentos']] != DEPS: err('departamentos', 'no coinciden con el contrato')
for k in ('id','slug','nombre'):
    for v,n in Counter(a[k] for a in A).items():
        if n > 1: err(v, f'{k} repetido')
for d in DEPS:
    if not any(a['departamento']==d for a in A): err(d, 'departamento vacío')
for a in A:
    i = a.get('id','?')
    esperadas = set(STR+LST+['flujo','coste','plazo_dias','hipotesis','demo','indice'])
    if set(a) != esperadas: err(i, f'campos: {set(a)^esperadas}')
    for k in STR:
        if not str(a.get(k,'')).strip(): err(i, f'{k} vacío')
    for k in LST:
        if not a.get(k): err(i, f'{k} vacío')
    if a['departamento'] not in DEPS: err(i,'departamento desconocido')
    if a['complejidad'] not in ('baja','media','alta'): err(i,'complejidad')
    for s in a['sectores']:
        if s!='todos' and s not in SECT: err(i, f'sector desconocido {s}')
    tipos = [f['tipo'] for f in a['flujo']]
    if len(tipos)<4 or tipos[0]!='inicio' or tipos[-1]!='fin' or 'humano' not in tipos: err(i,'flujo sin inicio, fin o paso humano')
    if set(tipos)-{'inicio','paso','humano','ok','fin'}: err(i,'tipo de paso desconocido')
    if not a['ejemplo'].startswith('EJEMPLO FICTICIO'): err(i,'ejemplo sin rotular')
    c,h,p = a['coste'],a['hipotesis'],a['plazo_dias']
    if not (PILOTO<=c['implantacion_desde']<=c['implantacion_hasta']): err(i,f'coste de implantación incoherente (mínimo piloto {PILOTO})')
    if not (0<=c['mensual_terceros_desde']<=c['mensual_terceros_hasta']): err(i,'coste mensual')
    if a['complejidad']=='alta' and c['implantacion_desde']<PROYECTO: err(i,f'complejidad alta por debajo de proyecto ({PROYECTO})')
    if not (len(p)==2 and 0<p[0]<=p[1]): err(i,'plazo')
    if not (h['ops_mes']>0 and h['min_manual']>h['min_automatizado']>=0 and 15<=h['coste_hora']<=40): err(i,'hipótesis')
    if set(a['indice'])!=set(CRIT) or any(v not in (1,2,3,4,5) for v in a['indice'].values()): err(i,'índice')
    if a['demo'] and a['demo'] not in DEMOS: err(i,'demo desconocida')
for d in DEMOS:
    if not any(a['demo']==d for a in A): err(d,'demo sin ninguna automatización')

# textos repetidos o casi repetidos
textos = []
for a in A:
    for k in STR[5:]: textos.append((a['id'],k,a[k]))
    for k in ('validaciones','excepciones','riesgos','requisitos','indicadores','ampliaciones','salidas','entradas'):
        textos += [(a['id'],k,t) for t in a[k]]
largos = [(i,k,t) for i,k,t in textos if len(t) > 30]
visto = {}
for i,k,t in largos:
    n = re.sub(r'\W+',' ',t.lower()).strip()
    if n in visto: err(i, f'texto duplicado en {k} (igual que {visto[n]}): {t}')
    visto[n] = i
for k in ('problema','manual','automatizado','humano','ejemplo'):
    g = [(a['id'],a[k]) for a in A]
    for x,(i,t) in enumerate(g):
        for j,u in g[x+1:]:
            m = difflib.SequenceMatcher(None,t,u,autojunk=False)
            if m.quick_ratio()>.8 and m.ratio()>.8: err(j, f'{k} casi igual que {i}')

S = sec['sectores']
if sorted(s['slug'] for s in S) != sorted(SECT) or len(S)!=25: err('sectores', f'lista no coincide: {set(SECT)^{s["slug"] for s in S}}')
for s in S:
    i = s['slug']
    for k in ('nombre','resumen','propuesta_valor','mensaje_comercial','argumento_economico'):
        if not s[k].strip(): err(i,f'{k} vacío')
    for k in ('problemas','oportunidades','automatizaciones','demos','limitaciones'):
        if not s[k]: err(i,f'{k} vacío')
    for x in s['automatizaciones']:
        if x not in ids: err(i,f'id inexistente {x}')
        else:
            a = A[ids.index(x)]
            if 'todos' not in a['sectores'] and i not in a['sectores']: err(i, f'{x} no declara este sector')
    if len(set(s['automatizaciones']))!=len(s['automatizaciones']): err(i,'ids repetidos')
    for x in s['demos']:
        if x not in DEMOS: err(i,f'demo desconocida {x}')
    if s['regulado'] and len(s['limitaciones'])<3: err(i,'regulado sin limitaciones suficientes')
frases = Counter(t for s in S for k in ('problemas','oportunidades','limitaciones') for t in s[k])
for t,n in frases.items():
    if n>1: err('sectores', f'frase repetida: {t}')

print('\n'.join(E) if E else f'OK · {len(A)} automatizaciones, {len(S)} sectores, 0 errores')
sys.exit(1 if E else 0)
