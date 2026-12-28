#!/usr/bin/env python3
"""Genera plantillas en blanco y ejemplos cumplimentados desde maestro/*.md.

Uso: python3 11_PLANTILLAS_CLIENTES/generar.py   (y después comprobar.py)

Sintaxis del maestro: {{Etiqueta::valor del ejemplo}} -> [ETIQUETA] en la plantilla.
El valor puede usar {claves} calculadas aquí. Líneas «%T » solo en plantilla; «%E » solo en ejemplo.
"""
import json, re, subprocess, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parent
NEG = json.loads((ROOT/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))
CRIT = NEG['indice_noda']['criterios']
PAQ = {p['id']: p for p in NEG['precios']['paquetes']}
BASE = NEG['precios']['mantenimiento'][0]

# ---------- hipótesis de la empresa ficticia ----------
COSTE_HORA = 20          # coste hora del personal del cliente
APROVECHA = 0.70         # parte de la capacidad liberada que se usa de verdad
PILOTO = 2400            # precio ofertado (dentro del intervalo del estimador, >= «desde»)
DESCUENTO = PAQ['diagnostico']['precio'] // 2
TERCEROS = 25
EVITABLE_H, EVITABLE_EUR = 6, 22   # horas extra de cierre pagadas y su coste
IVA = 0.21
ORDEN_CRIT = [c['id'] for c in CRIT]
# En las plantillas en blanco, la persona de Nodavecta ya viene puesta; los ejemplos siguen siendo ficticios.
PERSONA = {'Responsable en Nodavecta': NEG['empresa']['responsable'], 'Firma Nodavecta': NEG['empresa']['responsable']+' (firma)'}
# ops/mes, min manual, min auto, % excepciones, min por excepción, inversión, terceros/mes, puntuaciones
PROCESOS = [
 ('p1','Captura y registro de facturas de proveedor',420,6,1.5,15,5, None,TERCEROS,(5,3,4,4,5,4,None,3,3)),
 ('p2','Recordatorios de cobro',90,7,1,10,8, 1900,9,(4,3,3,3,4,4,None,2,3)),
 ('p3','Pedidos recibidos por correo',600,5,1.5,25,5, 5200,40,(5,3,4,4,3,3,None,4,4)),
 ('p4','Informe semanal de ventas',4,150,20,0,0, 1900,10,(3,5,1,2,4,4,None,2,1)),
 ('p5','Alta de clientes nuevos',12,25,8,20,10, 1900,10,(3,4,1,2,2,2,None,3,3)),
]

def noda(v):
    t = sum(c['peso']*(((6-v[c['id']]) if c['inverso'] else v[c['id']])-1)/4 for c in CRIT)
    return int(t + 0.5)

def puntos_retorno(meses):
    if meses is None or meses > 24: return 1
    return 2 if meses > 12 else 3 if meses > 8 else 4 if meses >= 4 else 5

def n(x, d=0):
    s = f'{x:,.{d}f}'.replace(',', '_').replace('.', ',').replace('_', '.')
    return s
def eur(x, d=0): return n(x, d) + ' €'

def calcular():
    d, raw = {}, {}
    for pid, nom, ops, mm, ma, exc, mexc, inv, ter, punt in PROCESOS:
        manual = ops*mm/60; nuevo = ops*(ma + exc/100*mexc)/60; h = manual-nuevo; cap = h*COSTE_HORA
        evit = EVITABLE_H*EVITABLE_EUR if pid == 'p1' else 0
        aprov_h = h - (EVITABLE_H if pid == 'p1' else 0)   # sin contar dos veces las horas extra
        bruto = evit + aprov_h*COSTE_HORA*APROVECHA
        coste = ter + BASE['precio_mes']; neto = bruto-coste
        if inv is None: inv = PAQ['diagnostico']['precio'] + PILOTO - DESCUENTO
        meses = inv/neto if neto > 0 else None
        v = dict(zip(ORDEN_CRIT, punt)); v['retorno'] = puntos_retorno(meses)
        idx = noda(v)
        banda = next(b for b in NEG['indice_noda']['bandas'] if idx >= b['desde'])
        raw[pid] = dict(nombre=nom, ops=ops, mm=mm, ma=ma, exc=exc, mexc=mexc, manual=manual, nuevo=nuevo, h=h, cap=cap,
                        evit=evit, aprov_h=aprov_h, bruto=bruto, coste=coste, neto=neto, inv=inv, meses=meses, v=v, idx=idx)
        d.update({f'{pid}_nombre': nom, f'{pid}_ops': n(ops), f'{pid}_mm': n(mm,1).replace(',0',''), f'{pid}_ma': n(ma,1).replace(',0',''),
                  f'{pid}_exc': n(exc), f'{pid}_manual': n(manual,1), f'{pid}_nuevo': n(nuevo,1), f'{pid}_h': n(h,1),
                  f'{pid}_cap': eur(cap), f'{pid}_inv': eur(inv), f'{pid}_coste': eur(coste), f'{pid}_neto': eur(neto),
                  f'{pid}_meses': n(meses,1)+' meses' if meses else 'no se recupera', f'{pid}_idx': str(idx),
                  f'{pid}_banda': banda['nombre'], f'{pid}_accion': banda['accion'],
                  f'{pid}_punt': ' · '.join(str(v[c]) for c in ORDEN_CRIT)})
        for c in CRIT: d[f'{pid}_{c["id"]}'] = str(v[c['id']])
    p = raw['p1']
    for c in CRIT:
        x = p['v'][c['id']]; x = 6-x if c['inverso'] else x
        d[f'ap_{c["id"]}'] = n(c['peso']*(x-1)/4, 1)
    d['total_h_manual'] = n(sum(r['manual'] for r in raw.values()), 1)
    # escenarios (igual que calculo.js)
    for e, fb, fi in (('pru',0.6,1.25), ('pro',1,1), ('fav',1.15,0.95)):
        inv = p['inv']*fi; neto = p['bruto']*fb - p['coste']; caja = p['evit']*fb - p['coste']
        raw['esc_'+e] = dict(inv=inv, neto=neto, caja=caja, meses=inv/neto if neto > 0 else None, n24=neto*24-inv)
        d.update({f'{e}_inv': eur(inv), f'{e}_neto': eur(neto), f'{e}_caja': eur(caja),
                  f'{e}_meses': n(inv/neto,1)+' meses' if neto > 0 else 'no se recupera', f'{e}_n24': eur(neto*24-inv)})
    # precios
    base_imp = PILOTO - DESCUENTO
    d.update(diag=eur(PAQ['diagnostico']['precio']), diag_iva=eur(PAQ['diagnostico']['precio']*IVA,2), diag_total=eur(PAQ['diagnostico']['precio']*(1+IVA),2),
             piloto=eur(PILOTO), desc=eur(DESCUENTO), base_imp=eur(base_imp), iva=eur(base_imp*IVA,2), total=eur(base_imp*(1+IVA),2),
             pago1=eur(round(base_imp*(1+IVA)/2+1e-9,2),2), pago2=eur(base_imp*(1+IVA)-round(base_imp*(1+IVA)/2+1e-9,2),2),
             mant=eur(BASE['precio_mes']), mant_total=eur(BASE['precio_mes']*(1+IVA),2), mant_h=n(BASE['horas_mes'],1),
             terceros=eur(TERCEROS), coste_mes=eur(TERCEROS+BASE['precio_mes']), coste_hora=eur(COSTE_HORA),
             evit=eur(p['evit']), aprov_h=n(p['aprov_h'],2), aprov_eur=eur(p['aprov_h']*COSTE_HORA*APROVECHA,2), bruto=eur(p['bruto'],2),
             p1_neto2=eur(p['neto'],2), p1_h2=n(p['h'],2))
    # pruebas
    d.update(t_n='60', t_ok1='48', t_rev='9', t_def='3', t_ok2='51', t_pct_ok='85,0 %', t_pct_rev='15,0 %')
    # operación real ficticia: abril, mayo, junio
    meses = {'abr': (431, 63), 'may': (402, 55), 'jun': (447, 61)}
    for k, (f, e) in meses.items():
        d.update({f'{k}_fact': n(f), f'{k}_exc': n(e), f'{k}_auto': n(f-e), f'{k}_pct': n(e/f*100,1)+' %'})
    F = sum(f for f, _ in meses.values()); E = sum(e for _, e in meses.values())
    MA_R, MX_R, EVIT_R = 1.6, 5.5, 5
    man = F*p['mm']/60/3; nue = (F*MA_R + E*MX_R)/60/3; h = man-nue
    bruto = EVIT_R*EVITABLE_EUR + (h-EVIT_R)*COSTE_HORA*APROVECHA; neto = bruto-p['coste']
    raw['real'] = dict(F=F, E=E, man=man, nue=nue, h=h, bruto=bruto, neto=neto, caja=EVIT_R*EVITABLE_EUR-p['coste'], meses=p['inv']/neto)
    d.update(r_fact=n(F), r_exc=n(E), r_auto=n(F-E), r_pct=n(E/F*100,1)+' %', r_ops=n(F/3,1), r_man=n(man,1), r_nue=n(nue,1), r_h=n(h,1),
             r_cap=eur(h*COSTE_HORA), r_evit=eur(EVIT_R*EVITABLE_EUR), r_bruto=eur(bruto), r_neto=eur(neto), r_caja=eur(EVIT_R*EVITABLE_EUR-p['coste']),
             r_meses=n(p['inv']/neto,1)+' meses', r_ma=n(MA_R,1), r_mx=n(MX_R,1))
    return d, raw

CAMPO = re.compile(r'\{\{([^{}]+?)::(.*?)\}\}(?!\})')

def render(txt, d, ejemplo):
    out = []
    for l in txt.split('\n'):
        if l.startswith('%T'):
            if ejemplo: continue
            l = l[3:]
        elif l.startswith('%E'):
            if not ejemplo: continue
            l = l[3:]
        l = CAMPO.sub((lambda m: m.group(2).format(**d)) if ejemplo else
                      (lambda m: PERSONA.get(m.group(1), f'[{m.group(1).upper()}]')), l)
        out.append(l)
    return '\n'.join(out)

def generar():
    d, _ = calcular(); hechos = []
    for m in sorted((AQUI/'maestro').glob('*.md')):
        cab, cuerpo = m.read_text(encoding='utf-8').split('\n---\n', 1)
        meta = dict(l.split(': ', 1) for l in cab.strip('-\n').split('\n'))
        for ej in (False, True):
            h = ['---', f"titulo: {meta['titulo']}" + (' (ejemplo ficticio)' if ej else ''),
                 'subtitulo: ' + (f"Distribuciones Arroyo Claro, S. L. · {meta['subtitulo']}" if ej else meta.get('subtitulo_plantilla', meta['subtitulo'])),
                 f"tipo: {'Ejemplo cumplimentado' if ej else 'Plantilla'}", 'version: 1.0',
                 f"fecha: {meta['fecha_ejemplo'] if ej else '2026-12-28'}", 'clasificacion: Cliente',
                 'aviso: ' + ('EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.' if ej
                              else 'PLANTILLA. Sustituir todos los campos entre corchetes y borrar las notas de uso antes de entregar.'), '---', '']
            dest = AQUI/('ejemplos' if ej else 'plantillas')/'fuentes'/m.name
            dest.write_text('\n'.join(h) + render(cuerpo, d, ej).strip() + '\n', encoding='utf-8')
            hechos.append(dest)
    return hechos

if __name__ == '__main__':
    f = generar()
    subprocess.run([sys.executable, str(ROOT/'_sistema/lib/docgen.py'), *map(str, f)], check=True, stdout=subprocess.DEVNULL)
    print(len(f), 'fuentes generadas y convertidas a PDF y DOCX')
