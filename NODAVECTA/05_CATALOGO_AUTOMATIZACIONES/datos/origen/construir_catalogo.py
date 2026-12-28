#!/usr/bin/env python3
"""Compone datos/catalogo.json y datos/sectores.json a partir de los .txt de esta carpeta.

Formato de cada ficha (una clave por línea, listas separadas por « / »):
@ID|Nombre|sectores (coma o «todos»)|tecnologías (coma)|demo o -
Los criterios frecuencia, errores, estabilidad, datos, complejidad y riesgo se valoran a mano (N:).
Volumen, tiempo y retorno se derivan de las hipótesis y del coste, con los umbrales del Índice NODA.
"""
import json, re, unicodedata
from pathlib import Path
O = Path(__file__).parent; D = O.parent
NEG = json.loads((D.parents[1]/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))

DEPTOS = [
 ('ADM','administracion','Administración y finanzas','Facturas, cobros, conciliación, gastos, aprobaciones y traspaso al programa de gestión.'),
 ('COR','correo','Correo y comunicaciones','Clasificar, enrutar, archivar y dar seguimiento al correo sin perder el control de lo que se envía.'),
 ('ATC','atencion-cliente','Atención al cliente','Registrar, priorizar y responder consultas con derivación clara a una persona.'),
 ('VEN','ventas','Ventas','Captación de oportunidades, CRM, presupuestos y seguimiento comercial.'),
 ('MKT','marketing','Marketing','Planificación, publicación, medición y bases de contactos con consentimiento.'),
 ('RRH','rrhh','Recursos humanos','Trámites y documentación de personal. Ninguna decisión sobre personas se toma de forma automática.'),
 ('OPE','operaciones','Operaciones','Pedidos, almacén, partes de trabajo, rutas, mantenimiento y calidad.'),
 ('DAT','datos','Excel y datos','Consolidar, limpiar, cruzar e informar sin copiar y pegar.'),
 ('IAA','ia','Inteligencia artificial aplicada','Lectura de documentos, búsqueda con fuentes, borradores y agentes acotados, siempre con revisión humana.'),
 ('INT','integraciones','Integraciones y RPA','Conectar sistemas por API, webhooks o, si no hay otra vía, robots de interfaz.'),
]
TIPOS = {'i':'inicio','p':'paso','h':'humano','o':'ok','f':'fin'}

def slug(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','-',s).strip('-')

def lista(s): return [x.strip() for x in s.split(' / ') if x.strip()]

def fichas(path):
    cur = None
    for n,l in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
        if not l.strip() or l.startswith('#'): continue
        if l.startswith('@'):
            if cur: yield cur
            cur = {'_cab': l[1:]}
        else:
            k,v = l.split(':',1)
            if k in cur: raise SystemExit(f'{path.name}:{n} clave repetida {k}')
            cur[k] = v.strip()
    if cur: yield cur

def tramo(v, cortes): return 1 + sum(v >= c for c in cortes)

def payback(c, h):
    horas = h['ops_mes']*(h['min_manual']-h['min_automatizado'])/60
    neto = horas*h['coste_hora'] - (c['mensual_terceros_desde']+c['mensual_terceros_hasta'])/2
    return (c['implantacion_desde']+c['implantacion_hasta'])/2/neto if neto > 0 else None

def automatizacion(f):
    i, nombre, sec, tec, demo = f['_cab'].split('|')
    pref = i.split('-')[0]; dep = next(d[1] for d in DEPTOS if d[0]==pref)
    fre,err,est,dat,com,rie = map(int, f['N'].split(','))
    a,b,c,d = map(float, f['C'].split(',')); coste = dict(implantacion_desde=int(a),implantacion_hasta=int(b),mensual_terceros_desde=int(c),mensual_terceros_hasta=int(d))
    o,mm,ma,ch = map(float, f['HY'].split(',')); hip = dict(ops_mes=int(o),min_manual=mm,min_automatizado=ma,coste_hora=int(ch))
    p = payback(coste, hip)
    retorno = 1 if p is None or p > 24 else 2 if p > 12 else 3 if p > 8 else 4 if p >= 4 else 5
    flujo = []
    for s in lista(f['F']):
        k,t = s.split(':',1); flujo.append({'tipo':TIPOS[k.strip()],'texto':t.strip()})
    return {'id':i,'slug':slug(nombre),'nombre':nombre,'departamento':dep,'sectores':sec.split(','),'tecnologias':[t.strip() for t in tec.split(',')],
      'complejidad':'baja' if com<=2 else 'media' if com==3 else 'alta',
      'problema':f['P'],'manual':f['M'],'automatizado':f['A'],'flujo':flujo,'herramientas':lista(f['H']),'requisitos':lista(f['RQ']),
      'entradas':lista(f['IN']),'salidas':lista(f['OUT']),'validaciones':lista(f['V']),'excepciones':lista(f['EX']),'humano':f['HU'],
      'riesgos':lista(f['RI']),'coste':coste,'plazo_dias':[int(x) for x in f['D'].split(',')],'hipotesis':hip,
      'indicadores':lista(f['IND']),'ampliaciones':lista(f['AMP']),'ejemplo':f['E'],'demo':None if demo=='-' else demo,
      'indice':{'frecuencia':fre,'tiempo':tramo(mm,[2,5,20,60.01]),'volumen':tramo(o,[20,80,300,1001]),'errores':err,'estabilidad':est,
                'datos':dat,'retorno':retorno,'complejidad':com,'riesgo':rie}}

def indice(ind):
    return int(.5 + sum(c['peso']*(((6-ind[c['id']]) if c['inverso'] else ind[c['id']])-1)/4 for c in NEG['indice_noda']['criterios']))

def sector(f):
    s, nombre, reg = f['_cab'].split('|')
    return {'slug':s,'nombre':nombre,'resumen':f['R'],'problemas':lista(f['PR']),'oportunidades':lista(f['OP']),
      'automatizaciones':f['AU'].split(),'propuesta_valor':f['PV'],'demos':f['DE'].split(),'mensaje_comercial':f['MC'],
      'argumento_economico':f['AE'],'limitaciones':lista(f['LI']),'regulado':reg=='si'}

def escribir(p, obj): p.write_text(json.dumps(obj, ensure_ascii=False, indent=1)+'\n', encoding='utf-8')

if __name__ == '__main__':
    autos = [automatizacion(f) for p in sorted(O.glob('cat_*.txt')) for f in fichas(p)]
    escribir(D/'catalogo.json', {'departamentos':[{'id':i,'nombre':n,'resumen':r} for _,i,n,r in DEPTOS],'automatizaciones':autos})
    secs = [sector(f) for p in sorted(O.glob('sec_*.txt')) for f in fichas(p)]
    if secs: escribir(D/'sectores.json', {'sectores':secs})
    print(len(autos),'automatizaciones ·',len(secs),'sectores')
