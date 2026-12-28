"""Especificación JSON → PowerPoint editable (formas nativas) con identidad Nodavecta.

Uso: python3 _sistema/lib/deckgen.py spec.json [...]  [--out CARPETA] [--pdf]
Spec: {"titulo": "...", "slides": [ {"tipo": ..., "notas": "qué decir", ...}, ... ]}
Tipos y campos:
  portada     kicker, titulo, sub
  seccion     numero, titulo, sub
  frase       kicker, titulo (una idea grande), sub
  puntos      kicker, titulo, puntos:[{t, d}] (2–4, en columnas)
  flujo       kicker, titulo, pasos:[{tipo: inicio|paso|humano|ok|fin, texto}] (3–6), pie
  antes_despues kicker, titulo, antes:[str], despues:[str], pie
  cifras      kicker, titulo, cifras:[{n, t}] (2–4), pie (explica las hipótesis)
  tabla       kicker, titulo, filas:[[cabecera...],[...]] (máx. 7 filas × 5 col), pie
  imagen      kicker, titulo, imagen (ruta relativa al spec), puntos:[str] (0–3), pie
  matriz      kicker, titulo, eje_x, eje_y, items:[{t, x:0-1, y:0-1}], pie
  cierre      titulo, sub, pasos:[str]
Límites: titulo ≤ 60 caracteres; t ≤ 28; d ≤ 130. Toda diapositiva lleva "notas".
"""
import json, sys, subprocess
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches as In, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
C = {k: RGBColor.from_string(v[1:]) for k,v in json.loads((ROOT/'_sistema/datos/marca.json').read_text())['colores'].items()}
LOGO = ROOT/'02_IDENTIDAD_CORPORATIVA/logo/png'

def box(sl,x,y,w,h,fill=None,line=None,shape=S.RECTANGLE,lw=1.25):
    s=sl.shapes.add_shape(shape,In(x),In(y),In(w),In(h)); s.shadow.inherit=False
    if fill: s.fill.solid(); s.fill.fore_color.rgb=C[fill]
    else: s.fill.background()
    if line: s.line.color.rgb=C[line]; s.line.width=Pt(lw)
    else: s.line.fill.background()
    return s

def text(sl,x,y,w,h,t,size=16,color='tinta',bold=False,font='Inter',align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,shape=None):
    s=shape or sl.shapes.add_textbox(In(x),In(y),In(w),In(h)); tf=s.text_frame; tf.word_wrap=True; tf.auto_size=MSO_AUTO_SIZE.NONE
    tf.margin_left=tf.margin_right=In(.08 if shape else 0); tf.margin_top=tf.margin_bottom=In(.02); tf.vertical_anchor=anchor
    for i,line in enumerate(str(t).split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment=align; p.line_spacing=1.05 if size>=28 else 1.15
        r=p.add_run(); r.text=line; f=r.font; f.size=Pt(size); f.bold=bold; f.name=font; f.color.rgb=C[color]
    return s

def header(sl,d,dark=False):
    fg='papel' if dark else 'tinta'
    if d.get('kicker'): text(sl,.7,.45,9,.3,d['kicker'].upper(),12,'senal' if dark else 'senal_texto',font='JetBrains Mono')
    text(sl,.7,.8,11.9,.9,d.get('titulo',''),32,fg,True,'Inter Display')

def footer(sl,n,dark):
    sl.shapes.add_picture(str(LOGO/('horizontal-inverso.png' if dark else 'horizontal-color.png')),In(.7),In(6.98),height=In(.24))
    text(sl,11.8,6.98,.83,.25,f'{n:02d}',11,'cobalto_claro' if dark else 'grafito',font='JetBrains Mono',align=PP_ALIGN.RIGHT)

def arrow(sl,x1,y1,x2,y2,color='cobalto'):
    l=sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,In(x1),In(y1),In(x2),In(y2)); l.line.color.rgb=C[color]; l.line.width=Pt(2.25)
    from pptx.oxml.ns import qn
    ln=l.line._get_or_add_ln(); e=ln.makeelement(qn('a:tailEnd'),{'type':'triangle'}); ln.append(e)

FLOW={'inicio':('tinta','tinta','papel','ENTRADA'),'paso':('blanco','cobalto','tinta','AUTOMÁTICO'),'humano':('blanco','senal','tinta','PERSONA'),
      'ok':('blanco','validado','tinta','CONTROL'),'fin':('cobalto','cobalto','blanco','SALIDA')}

def render(sl,d,base,n):
    t=d['tipo']; dark=t in('portada','seccion','frase','cierre')
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb=C['tinta' if dark else 'papel']
    if t=='portada':
        sl.shapes.add_picture(str(LOGO/'horizontal-inverso.png'),In(.7),In(.6),height=In(.55))
        text(sl,.7,2.1,8,.3,d.get('kicker','').upper(),13,'senal',font='JetBrains Mono')
        text(sl,.7,2.55,8.6,2.3,d['titulo'],44,'papel',True,'Inter Display')
        text(sl,.7,5.15,8,.9,d.get('sub',''),18,'cobalto_claro')
        sl.shapes.add_picture(str(LOGO/'isotipo-inverso.png'),In(9.7),In(2.1),width=In(2.9)); return
    if t=='seccion':
        text(sl,.7,1.6,3,1.2,d.get('numero',''),72,'senal',True,'Inter Display')
        text(sl,.7,3.1,11,1.4,d['titulo'],44,'papel',True,'Inter Display'); text(sl,.7,4.8,9,1,d.get('sub',''),18,'cobalto_claro')
    elif t=='frase':
        text(sl,.7,1.2,9,.3,d.get('kicker','').upper(),12,'senal',font='JetBrains Mono')
        text(sl,.7,1.8,11.5,3.2,d['titulo'],42,'papel',True,'Inter Display'); text(sl,.7,5.4,10,1,d.get('sub',''),18,'cobalto_claro')
    elif t=='cierre':
        text(sl,.7,1.1,11,1.6,d['titulo'],40,'papel',True,'Inter Display'); text(sl,.7,2.8,10,.7,d.get('sub',''),18,'cobalto_claro')
        for i,p in enumerate(d.get('pasos',[])[:4]):
            y=3.9+i*.68; box(sl,.7,y+.07,.34,.34,'senal' if i==0 else 'cobalto',shape=S.ROUNDED_RECTANGLE); text(sl,1.25,y+.07,10,.4,p,17,'papel')
    elif t=='puntos':
        header(sl,d); ps=d['puntos'][:4]; w=(11.93-.3*(len(ps)-1))/len(ps)
        for i,p in enumerate(ps):
            x=.7+i*(w+.3); box(sl,x,2.3,w,4.1,'blanco'); box(sl,x,2.3,w,.09,'cobalto')
            text(sl,x+.25,2.65,w-.5,.4,f'{i+1:02d}',14,'senal_texto',font='JetBrains Mono')
            text(sl,x+.25,3.2,w-.5,1,p['t'],20,'tinta',True,'Inter Display'); text(sl,x+.25,4.35,w-.5,1.9,p.get('d',''),14,'grafito')
    elif t=='flujo':
        header(sl,d); ps=d['pasos'][:6]; gap=.35; w=(11.93-gap*(len(ps)-1))/len(ps)
        for i,p in enumerate(ps):
            x=.7+i*(w+gap); fill,line,fg,lab=FLOW[p.get('tipo','paso')]
            text(sl,x,2.55,w,.3,lab,10,'senal_texto' if p.get('tipo')=='humano' else 'grafito',font='JetBrains Mono',align=PP_ALIGN.CENTER)
            b=box(sl,x,2.95,w,2.2,fill,line,S.ROUNDED_RECTANGLE,2); b.adjustments[0]=.08
            text(sl,0,0,0,0,p['texto'],14 if len(ps)>4 else 16,fg,True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,shape=b)
            if i<len(ps)-1: arrow(sl,x+w,4.05,x+w+gap,4.05)
        text(sl,.7,5.7,11.9,.9,d.get('pie',''),14,'grafito')
    elif t=='antes_despues':
        header(sl,d)
        for i,(lab,key,col) in enumerate([('HOY, A MANO','antes','senal'),('CON EL FLUJO','despues','cobalto')]):
            x=.7+i*6.11; box(sl,x,2.1,5.82,4.2,'blanco'); box(sl,x,2.1,.09,4.2,col)
            text(sl,x+.4,2.35,5,.3,lab,12,'senal_texto' if i==0 else 'cobalto',font='JetBrains Mono')
            for j,s_ in enumerate(d[key][:5]): text(sl,x+.4,2.9+j*.66,5.1,.64,s_,15,'tinta')
        text(sl,.7,6.45,11.9,.4,d.get('pie',''),12,'grafito')
    elif t=='cifras':
        header(sl,d); cs=d['cifras'][:4]; w=11.93/len(cs)
        for i,c in enumerate(cs):
            x=.7+i*w; box(sl,x,2.5,.04,2.8,'cobalto')
            text(sl,x+.25,2.6,w-.35,1.3,c['n'],54 if len(c['n'])<=6 else 36,'cobalto',True,'Inter Display')
            text(sl,x+.25,4.1,w-.45,1.4,c['t'],15,'tinta')
        text(sl,.7,5.85,11.9,.9,d.get('pie',''),12,'grafito')
    elif t=='tabla':
        header(sl,d); f=d['filas'][:8]; rows,cols=len(f),len(f[0])
        tb=sl.shapes.add_table(rows,cols,In(.7),In(2.05),In(11.93),In(.52*rows)).table
        for r in range(rows):
            for c in range(cols):
                cell=tb.cell(r,c); cell.fill.solid(); cell.fill.fore_color.rgb=C['tinta' if r==0 else 'blanco']
                cell.margin_left=cell.margin_right=In(.12); cell.vertical_anchor=MSO_ANCHOR.MIDDLE
                tf=cell.text_frame; tf.word_wrap=True; p=tf.paragraphs[0]; run=p.add_run(); run.text=str(f[r][c])
                run.font.size=Pt(13); run.font.name='Inter'; run.font.bold=r==0 or c==0; run.font.color.rgb=C['papel' if r==0 else 'tinta']
        text(sl,.7,6.45,11.9,.4,d.get('pie',''),12,'grafito')
    elif t=='imagen':
        header(sl,d); p=(base/d['imagen']).resolve(); iw,ih=Image.open(p).size
        maxw=8.4 if d.get('puntos') else 11.9; maxh=4.55; w=maxw; h=w*ih/iw
        if h>maxh: h=maxh; w=h*iw/ih
        box(sl,.68,1.93,w+.04,h+.04,None,'linea'); sl.shapes.add_picture(str(p),In(.7),In(1.95),In(w),In(h))
        for j,s_ in enumerate(d.get('puntos',[])[:3]):
            y=2.05+j*1.45; box(sl,9.45,y,.34,.34,'senal' if j==0 else 'cobalto',shape=S.ROUNDED_RECTANGLE); text(sl,9.95,y,2.7,1.3,s_,14,'tinta')
        text(sl,.7,6.6,11.9,.3,d.get('pie',''),11,'grafito')
    elif t=='matriz':
        header(sl,d); x0,y0,w,h=1.3,2.0,10.8,4.3
        for i in range(2):
            for j in range(2): box(sl,x0+i*w/2,y0+j*h/2,w/2-.04,h/2-.04,'blanco')
        for it in d['items'][:8]:
            x=x0+min(it['x'],.82)*w; y=y0+(1-max(it['y'],.08))*h
            box(sl,x,y,.22,.22,'cobalto',shape=S.OVAL); text(sl,x+.3,y-.04,2.3,.55,it['t'],13,'tinta',True)
        text(sl,x0,6.38,w,.3,d.get('eje_x','')+' →',12,'grafito',font='JetBrains Mono',align=PP_ALIGN.RIGHT)
        text(sl,x0,1.68,5,.3,'↑ '+d.get('eje_y',''),12,'grafito',font='JetBrains Mono')
        text(sl,.7,6.62,9,.3,d.get('pie',''),11,'grafito')
    else: raise SystemExit(f'tipo desconocido: {t}')
    if t!='portada': footer(sl,n,dark)

def build(spec, outdir=None, pdf=False):
    spec=Path(spec).resolve(); d=json.loads(spec.read_text(encoding='utf-8'))
    out=Path(outdir) if outdir else (spec.parent.parent if spec.parent.name=='fuentes' else spec.parent); out.mkdir(parents=True,exist_ok=True)
    pr=Presentation(); pr.slide_width,pr.slide_height=In(13.333),In(7.5)
    pr.core_properties.title=d.get('titulo',''); pr.core_properties.author='Nodavecta'
    for n,s in enumerate(d['slides'],1):
        sl=pr.slides.add_slide(pr.slide_layouts[6]); render(sl,s,spec.parent,n)
        sl.notes_slide.notes_text_frame.text=s.get('notas','')
    f=out/f'{spec.stem}.pptx'; pr.save(f)
    if pdf: subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir',str(out),str(f)],check=True,capture_output=True)
    return f

if __name__=='__main__':
    a=sys.argv[1:]; out=None; pdf='--pdf' in a
    a=[x for x in a if x!='--pdf']
    if '--out' in a: i=a.index('--out'); out=a[i+1]; del a[i:i+2]
    for f in a: print(build(f,out,pdf))
