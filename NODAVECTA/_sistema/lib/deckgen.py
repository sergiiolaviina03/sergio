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
  matriz      kicker, titulo, eje_x, eje_y, items:[{t, x:0-1, y:0-1}], pie (numerada, con leyenda)
  hub         kicker, titulo, centro, fuentes:[str] (3–6), salidas:[str] (2–3), pie
  linea       kicker, titulo, hitos:[{m, t, h:bool}] (4–5; h = decide una persona), pie
  embudo      kicker, titulo, niveles:[{t, d}] (4–5; d = dónde se pierde), pie
  ciclo       kicker, titulo, centro, nodos:[{t, h}] (4–6), pie
  calendario  kicker, titulo, periodos:[str] (4–12), filas:[{t, tramos:[[ini,fin]]}] (3–5), pie
  carriles    kicker, titulo, carriles:[str] (3), pasos:[{c:carril, t, h}] (4–6, en orden), pie
  cierre      titulo, sub, pasos:[str]
Límites: titulo ≤ 60 caracteres; t ≤ 28; d ≤ 130. Toda diapositiva lleva "notas".
Cuerpo mínimo de cualquier texto: 13 pt. Portada y cierre nombran a la persona responsable (negocio.json).
"""
import json, sys, subprocess
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches as In, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from pptx.enum.shapes import MSO_SHAPE as S, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from PIL import Image, ImageFont

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).parent))
C = {k: RGBColor.from_string(v[1:]) for k,v in json.loads((ROOT/'_sistema/datos/marca.json').read_text())['colores'].items()}
LOGO = ROOT/'02_IDENTIDAD_CORPORATIVA/logo/png'
EMPRESA = json.loads((ROOT/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))['empresa']
FIRMA = f"{EMPRESA['responsable']} · {EMPRESA['cargo']}"
F = ROOT/'_sistema/fuentes'
PX_CAPTURA = 26  # cuerpo del texto en las capturas (13 px CSS a escala 2)

def alto_pt(texto, size, ancho_in, bold=False, font='Inter'):
    """Alto aproximado (pt) de un párrafo, medido con las fuentes reales."""
    nombre = 'InterDisplay-Bold.otf' if font=='Inter Display' else ('Inter-Bold.otf' if bold else 'Inter-Regular.otf')
    f = ImageFont.truetype(str(F/nombre), size*20); ancho = (ancho_in*72-2)*20; n = 0
    for par in str(texto).split('\n'):
        cur = ''; n += 1
        for w in par.split(' '):
            t = (cur+' '+w).strip()
            if f.getlength(t) <= ancho or not cur: cur = t
            else: n += 1; cur = w
    return n*size*1.21*(1.05 if size >= 28 else 1.15)

def ajustar(texto, ancho_in, alto_in, maxi, mini, bold=False, font='Inter'):
    nombre = 'InterDisplay-Bold.otf' if font=='Inter Display' else ('Inter-Bold.otf' if bold else 'Inter-Regular.otf')
    for z in range(maxi, mini, -1):
        f = ImageFont.truetype(str(F/nombre), z*20)
        if alto_pt(texto, z, ancho_in, bold, font) <= alto_in*72 and all(f.getlength(w) <= (ancho_in*72-8)*20 for w in str(texto).split()): return z
    return mini

def box(sl,x,y,w,h,fill=None,line=None,shape=S.RECTANGLE,lw=1.25):
    s=sl.shapes.add_shape(shape,In(x),In(y),In(w),In(h)); s.shadow.inherit=False
    st=s._element.find(qn('p:style'))
    if st is not None: s._element.remove(st)   # sin sombras ni estilo heredado
    if fill: s.fill.solid(); s.fill.fore_color.rgb=C[fill]
    else: s.fill.background()
    if line: s.line.color.rgb=C[line]; s.line.width=Pt(lw)
    else: s.line.fill.background()
    return s

def text(sl,x,y,w,h,t,size=16,color='tinta',bold=False,font='Inter',align=PP_ALIGN.LEFT,anchor=MSO_ANCHOR.TOP,shape=None):
    s=shape or sl.shapes.add_textbox(In(x),In(y),In(w),In(h)); tf=s.text_frame; tf.word_wrap=True; tf.auto_size=MSO_AUTO_SIZE.NONE
    tf.margin_left=tf.margin_right=In(.08 if shape else 0); tf.margin_top=tf.margin_bottom=In(.02); tf.vertical_anchor=anchor
    size=max(size,13)
    for i,line in enumerate(str(t).split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.alignment=align; p.line_spacing=1.05 if size>=28 else 1.15
        r=p.add_run(); r.text=line; f=r.font; f.size=Pt(size); f.bold=bold; f.name=font; f.color.rgb=C[color]
    return s

def header(sl,d,dark=False):
    fg='papel' if dark else 'tinta'
    if d.get('kicker'): text(sl,.7,.4,11.9,.34,d['kicker'].upper(),14,'senal' if dark else 'senal_texto',font='JetBrains Mono')
    text(sl,.7,.82,11.9,.75,d.get('titulo',''),32,fg,True,'Inter Display')

def footer(sl,n,dark):
    sl.shapes.add_picture(str(LOGO/('horizontal-inverso.png' if dark else 'horizontal-color.png')),In(.7),In(6.98),height=In(.24))
    text(sl,11.6,6.94,1.03,.3,f'{n:02d}',13,'cobalto_claro' if dark else 'grafito',font='JetBrains Mono',align=PP_ALIGN.RIGHT)

def arrow(sl,x1,y1,x2,y2,color='cobalto'):
    l=sl.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,In(x1),In(y1),In(x2),In(y2)); l.line.color.rgb=C[color]; l.line.width=Pt(2.25)
    ln=l.line._get_or_add_ln(); e=ln.makeelement(qn('a:tailEnd'),{'type':'triangle'}); ln.append(e)

def caja(sl,x,y,w,h,t,size=18,fill='blanco',line='cobalto',fg='tinta',bold=True,mini=14):
    """Caja redondeada con texto centrado que se ajusta al hueco."""
    b=box(sl,x,y,w,h,fill,line,S.ROUNDED_RECTANGLE,2); b.adjustments[0]=.08
    text(sl,0,0,0,0,t,ajustar(t,w-.2,h-.08,size,mini,bold),fg,bold,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,shape=b)
    return b

def pie(sl,d,y=6.3,color='grafito'):
    if d.get('pie'): text(sl,.7,y-.07,11.9,.62,d['pie'],ajustar(d['pie'],11.9,.6,16,14),color,anchor=MSO_ANCHOR.BOTTOM)

FLOW={'inicio':('tinta','tinta','papel','ENTRADA'),'paso':('blanco','cobalto','tinta','AUTOMÁTICO'),'humano':('blanco','senal_texto','tinta','PERSONA'),
      'ok':('blanco','validado','tinta','CONTROL'),'fin':('cobalto','cobalto','blanco','SALIDA')}

def persona(h): return ('blanco','senal_texto') if h else ('blanco','cobalto')

def leyenda(sl,y=1.62):
    box(sl,9.15,y+.07,.16,.16,'cobalto'); text(sl,9.38,y,1.4,.3,'Automático',14,'grafito')
    box(sl,10.9,y+.07,.16,.16,'senal_texto'); text(sl,11.13,y,1.5,.3,'Persona',14,'grafito')

def render(sl,d,base,n):
    t=d['tipo']; dark=t in('portada','seccion','frase','cierre')
    sl.background.fill.solid(); sl.background.fill.fore_color.rgb=C['tinta' if dark else 'papel']
    if t=='portada':
        sl.shapes.add_picture(str(LOGO/'horizontal-inverso.png'),In(.7),In(.6),height=In(.55))
        text(sl,.7,1.75,8.6,.35,d.get('kicker','').upper(),15,'senal',font='JetBrains Mono')
        text(sl,.7,2.2,8.6,2.45,d['titulo'],ajustar(d['titulo'],8.6,2.4,48,34,True,'Inter Display'),'papel',True,'Inter Display')
        text(sl,.7,4.8,8.6,1.2,d.get('sub',''),ajustar(d.get('sub',''),8.6,1.15,20,16),'cobalto_claro')
        sl.shapes.add_picture(str(LOGO/'isotipo-inverso.png'),In(9.7),In(2.1),width=In(2.9))
        box(sl,.7,6.35,.6,.05,'senal'); text(sl,.7,6.55,11.9,.4,FIRMA,18,'papel',True); return
    if t=='seccion':
        text(sl,.7,1.6,3,1.2,d.get('numero',''),72,'senal',True,'Inter Display')
        text(sl,.7,3.1,11,1.4,d['titulo'],44,'papel',True,'Inter Display'); text(sl,.7,4.8,9,1,d.get('sub',''),20,'cobalto_claro')
    elif t=='frase':
        text(sl,.7,1.0,9,.35,d.get('kicker','').upper(),14,'senal',font='JetBrains Mono')
        text(sl,.7,1.65,11.9,3.3,d['titulo'],ajustar(d['titulo'],11.9,3.2,54,36,True,'Inter Display'),'papel',True,'Inter Display')
        box(sl,.7,5.3,1.2,.07,'senal'); text(sl,.7,5.6,11.4,1,d.get('sub',''),22,'cobalto_claro')
    elif t=='cierre':
        text(sl,.7,.8,11.9,1.5,d['titulo'],ajustar(d['titulo'],11.9,1.45,44,32,True,'Inter Display'),'papel',True,'Inter Display')
        text(sl,.7,2.45,11.6,.75,d.get('sub',''),ajustar(d.get('sub',''),11.6,.72,20,16),'cobalto_claro')
        ps=d.get('pasos',[])[:4]
        for i,p in enumerate(ps):
            y=3.45+i*.66; box(sl,.7,y+.03,.42,.42,'senal' if i==0 else 'cobalto',shape=S.ROUNDED_RECTANGLE)
            text(sl,1.35,y+.05,11,.45,p,ajustar(p,11,.42,20,16),'papel')
        text(sl,.7,6.35,11.9,.4,FIRMA,18,'papel',True)
    elif t=='puntos':
        header(sl,d); ps=d['puntos'][:4]
        if len(ps)==4 and d.get('forma','rejilla')=='rejilla':
            for i,p in enumerate(ps):
                x=.7+(i%2)*6.04; y=1.9+(i//2)*2.35; box(sl,x,y,5.89,2.2,'blanco'); box(sl,x,y,.09,2.2,'cobalto')
                text(sl,x+.35,y+.2,.8,.35,f'{i+1:02d}',16,'senal_texto',font='JetBrains Mono')
                text(sl,x+1.1,y+.16,4.6,.45,p['t'],ajustar(p['t'],4.6,.43,24,18,True,'Inter Display'),'tinta',True,'Inter Display')
                text(sl,x+.35,y+.82,5.3,1.3,p.get('d',''),ajustar(p.get('d',''),5.3,1.25,20,16),'grafito')
        elif d.get('forma')=='filas':
            paso=4.7/len(ps)
            for i,p in enumerate(ps):
                y=1.85+i*paso; box(sl,.7,y,11.93,paso-.14,'blanco'); box(sl,.7,y,.09,paso-.14,'senal' if i==0 else 'cobalto')
                text(sl,1.1,y,3.7,paso-.14,p['t'],ajustar(p['t'],3.7,paso-.2,22,17,True,'Inter Display'),'tinta',True,'Inter Display',anchor=MSO_ANCHOR.MIDDLE)
                text(sl,5.0,y,7.4,paso-.14,p.get('d',''),ajustar(p.get('d',''),7.4,paso-.2,20,16),'grafito',anchor=MSO_ANCHOR.MIDDLE)
        else:
            w=(11.93-.3*(len(ps)-1))/len(ps)
            for i,p in enumerate(ps):
                x=.7+i*(w+.3); box(sl,x,1.95,w,4.55,'blanco'); box(sl,x,1.95,w,.09,'cobalto')
                text(sl,x+.25,2.3,w-.5,.6,f'{i+1:02d}',28,'senal_texto',font='JetBrains Mono')
                text(sl,x+.25,3.2,w-.5,1.1,p['t'],ajustar(p['t'],w-.5,1.05,26,18,True,'Inter Display'),'tinta',True,'Inter Display')
                text(sl,x+.25,4.45,w-.5,1.9,p.get('d',''),ajustar(p.get('d',''),w-.5,1.85,20,16),'grafito')
    elif t=='flujo':
        header(sl,d); ps=d['pasos'][:6]; gap=.3; w=(11.93-gap*(len(ps)-1))/len(ps)
        for i,p in enumerate(ps):
            x=.7+i*(w+gap); fill,line,fg,lab=FLOW[p.get('tipo','paso')]
            text(sl,x,1.95,w,.34,lab,13,'senal_texto' if p.get('tipo')=='humano' else 'grafito',font='JetBrains Mono',align=PP_ALIGN.CENTER)
            caja(sl,x,2.4,w,2.8,p['texto'],20,fill,line,fg,mini=14)
            if i<len(ps)-1: arrow(sl,x+w,3.8,x+w+gap,3.8)
        if d.get('pie'): text(sl,.7,5.55,11.9,1.1,d['pie'],ajustar(d['pie'],11.9,1.05,20,15),'tinta')
    elif t=='antes_despues':
        header(sl,d); k=max(len(d['antes']),len(d['despues'])); paso=3.75/k
        for i,(lab,key,col) in enumerate([('HOY, A MANO','antes','senal'),('CON EL FLUJO','despues','cobalto')]):
            x=.7+i*6.11; box(sl,x,1.85,5.82,4.5,'blanco'); box(sl,x,1.85,.09,4.5,col)
            text(sl,x+.4,2.05,5,.34,lab,15,'senal_texto' if i==0 else 'cobalto',font='JetBrains Mono')
            for j,s_ in enumerate(d[key][:5]):
                y=2.55+j*paso
                if j: box(sl,x+.4,y-.03,5.1,.015,'linea')
                text(sl,x+.4,y,5.2,paso-.06,s_,ajustar(s_,5.2,paso-.1,21,16),'tinta',anchor=MSO_ANCHOR.MIDDLE)
        pie(sl,d,6.38)
    elif t=='cifras':
        header(sl,d); cs=d['cifras'][:4]; w=11.93/len(cs)
        for i,c in enumerate(cs):
            x=.7+i*w; box(sl,x,2.1,w-.15,3.4,'blanco'); box(sl,x,2.1,.09,3.4,'cobalto')
            text(sl,x+.3,2.4,w-.45,1.4,c['n'],ajustar(c['n'],w-.5,1.3,72,36,True,'Inter Display'),'cobalto',True,'Inter Display',anchor=MSO_ANCHOR.MIDDLE)
            text(sl,x+.3,4.05,w-.55,1.35,c['t'],ajustar(c['t'],w-.55,1.3,20,15),'tinta')
        if d.get('pie'): text(sl,.7,5.7,11.9,1.1,d['pie'],ajustar(d['pie'],11.9,1.05,18,14),'grafito')
    elif t=='tabla':
        header(sl,d); f=d['filas'][:8]; rows,cols=len(f),len(f[0])
        largo=[max(len(str(f[r][c])) for r in range(rows)) for c in range(cols)]
        pesos=[max(12,min(v,90))**.75 for v in largo]; anchos=[11.93*p/sum(pesos) for p in pesos]
        fb=ImageFont.truetype(str(F/'Inter-Bold.otf'),19*20)
        mins=[max(fb.getlength(w_) for r in range(rows) for w_ in str(f[r][c]).split() or [''])/20/72+.3 for c in range(cols)]
        falta=sum(max(0,m-a_) for m,a_ in zip(mins,anchos)); sobra=sum(max(0,a_-m) for m,a_ in zip(mins,anchos))
        if falta and sobra: anchos=[m if a_<m else a_-(a_-m)*falta/sobra for m,a_ in zip(mins,anchos)]
        disp=(6.2-1.8) if d.get('pie') else (6.7-1.8)
        for z in range(20,13,-1):
            altos=[max(alto_pt(f[r][c],z,anchos[c]-.26,r==0 or c==0) for c in range(cols))/72+.16 for r in range(rows)]
            fz=ImageFont.truetype(str(F/'Inter-Bold.otf'),z*20)
            caben=all(fz.getlength(w_)<=(anchos[c]*72-19)*20 for r in range(rows) for c in range(cols) for w_ in str(f[r][c]).split())
            if sum(altos)<=disp and caben: break
        extra=max(0,min((disp-sum(altos))/rows,.32)); altos=[a+extra for a in altos]
        tb=sl.shapes.add_table(rows,cols,In(.7),In(1.8),In(11.93),In(sum(altos))).table
        for c in range(cols): tb.columns[c].width=In(anchos[c])
        for r in range(rows):
            tb.rows[r].height=In(altos[r])
            for c in range(cols):
                cell=tb.cell(r,c); cell.fill.solid(); cell.fill.fore_color.rgb=C['tinta' if r==0 else 'blanco']
                cell.margin_left=cell.margin_right=In(.12); cell.vertical_anchor=MSO_ANCHOR.MIDDLE
                tf=cell.text_frame; tf.word_wrap=True; p=tf.paragraphs[0]; run=p.add_run(); run.text=str(f[r][c])
                run.font.size=Pt(z); run.font.name='Inter'; run.font.bold=r==0 or c==0; run.font.color.rgb=C['papel' if r==0 else 'tinta']
        pie(sl,d,6.3)
    elif t=='imagen':
        header(sl,d); p=(base/d['imagen']).resolve(); iw,ih=Image.open(p).size; ps=d.get('puntos',[])[:3]
        abajo=min(11.93/iw,(3.55 if ps else 4.55)/ih); lado=min(8.5/iw,4.55/ih) if ps else 0
        k=min(max(abajo,lado),22/(PX_CAPTURA*72)); w,h=iw*k,ih*k; en_lado=lado>abajo
        x=.7 if en_lado else .7+(11.93-w)/2; y=1.75
        box(sl,x-.02,y-.02,w+.04,h+.04,None,'linea'); sl.shapes.add_picture(str(p),In(x),In(y),In(w),In(h))
        if en_lado:
            for j,s_ in enumerate(ps):
                yy=1.8+j*1.5; box(sl,9.45,yy,.09,1.3,'senal' if j==0 else 'cobalto'); text(sl,9.7,yy,2.95,1.35,s_,ajustar(s_,2.95,1.3,20,15),'tinta')
        elif ps:
            ww=(11.93-.3*(len(ps)-1))/len(ps)
            for j,s_ in enumerate(ps):
                xx=.7+j*(ww+.3); box(sl,xx,5.5,.09,.72,'senal' if j==0 else 'cobalto'); text(sl,xx+.25,5.5,ww-.25,.72,s_,ajustar(s_,ww-.25,.7,20,15),'tinta',anchor=MSO_ANCHOR.MIDDLE)
        pie(sl,d,6.3)
    elif t=='matriz':
        header(sl,d); x0,y0,w,h=.7,2.15,7.0,3.85; items=d['items'][:6]
        for i in range(2):
            for j in range(2): box(sl,x0+i*w/2,y0+j*h/2,w/2-.04,h/2-.04,'blanco')
        for q,nom in enumerate(d.get('cuadrantes',[])):
            col,fila=q%2,q//2
            text(sl,x0+col*w/2+.08,y0+(.04 if not fila else h-.36),w/2-.2,.3,nom,13,'grafito',font='JetBrains Mono',align=PP_ALIGN.RIGHT if col else PP_ALIGN.LEFT)
        puestos=[]
        for k,it in enumerate(items,1):
            x=x0+.1+it['x']*(w-.65); y=y0+.36+(1-it['y'])*(h-1.18)
            while any(abs(x-a)<.5 and abs(y-b)<.5 for a,b in puestos):
                x+=.52
                if x>x0+w-.5: x=x0+.1; y+=.52
            puestos.append((x,y)); b=box(sl,x,y,.46,.46,'senal' if k==1 else 'cobalto',shape=S.OVAL)
            text(sl,0,0,0,0,str(k),16,'tinta' if k==1 else 'blanco',True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,shape=b)
            b.text_frame.margin_left=b.text_frame.margin_right=0
            yy=1.75+(k-1)*(4.55/len(items)); b2=box(sl,8.0,yy+.08,.4,.4,'senal' if k==1 else 'cobalto',shape=S.OVAL)
            text(sl,0,0,0,0,str(k),14,'tinta' if k==1 else 'blanco',True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,shape=b2)
            b2.text_frame.margin_left=b2.text_frame.margin_right=0
            text(sl,8.55,yy,4.08,4.55/len(items),it['t'],ajustar(it['t'],4.08,4.55/len(items)-.05,18,14),'tinta')
        text(sl,x0,1.7,5,.34,'↑ '+d.get('eje_y',''),14,'grafito',font='JetBrains Mono')
        text(sl,x0,6.02,w,.34,d.get('eje_x','')+' →',14,'grafito',font='JetBrains Mono',align=PP_ALIGN.RIGHT)
        pie(sl,d,6.38)
    elif t=='hub':
        header(sl,d); fs=d['fuentes'][:6]; ss=d['salidas'][:3]
        text(sl,.7,1.65,3.3,.34,'DE DÓNDE LLEGA',14,'grafito',font='JetBrains Mono'); text(sl,9.33,1.65,3.3,.34,'QUÉ SALE',14,'grafito',font='JetBrains Mono')
        ph=4.2/len(fs)
        for i,s_ in enumerate(fs):
            y=2.05+i*ph; caja(sl,.7,y,3.3,ph-.12,s_,18,line='linea',bold=False); arrow(sl,4.0,y+(ph-.12)/2,5.0,4.1,'grafito')
        cb=box(sl,5.0,2.85,3.3,2.5,'tinta',None,S.ROUNDED_RECTANGLE); cb.adjustments[0]=.1
        text(sl,0,0,0,0,d['centro'],ajustar(d['centro'],3.0,2.3,24,16,True),'papel',True,align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE,shape=cb)
        ph=4.2/len(ss)
        for i,s_ in enumerate(ss):
            y=2.05+i*ph; caja(sl,9.33,y,3.3,ph-.2,s_,20,line='cobalto'); arrow(sl,8.3,4.1,9.33,y+(ph-.2)/2)
        pie(sl,d,6.35)
    elif t=='linea':
        header(sl,d); hs=d['hitos'][:5]; w=11.93/len(hs); leyenda(sl)
        box(sl,.7,3.52,11.93,.07,'linea')
        for i,p in enumerate(hs):
            x=.7+i*w; col='senal_texto' if p.get('h') else 'cobalto'
            text(sl,x,2.35,w-.1,.75,p['m'],ajustar(p['m'],w-.15,.72,22,15,True,'Inter Display'),'tinta',True,'Inter Display',align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.BOTTOM)
            box(sl,x+w/2-.2,3.35,.4,.4,col,shape=S.RECTANGLE if p.get('h') else S.OVAL); box(sl,x+w/2-.015,3.75,.03,.3,col)
            caja(sl,x+.08,4.05,w-.16,2.05,p['t'],19,*persona(p.get('h')),bold=False,mini=15)
        pie(sl,d,6.3)
    elif t=='embudo':
        header(sl,d); ns=d['niveles'][:5]; ph=4.45/len(ns)
        text(sl,7.9,1.6,4.7,.34,'DÓNDE SE PIERDE',14,'senal_texto',font='JetBrains Mono')
        for i,p in enumerate(ns):
            w=6.8-i*(3.4/len(ns)); x=.7+(6.8-w)/2; y=2.0+i*ph
            caja(sl,x,y,w,ph-.12,p['t'],20,'cobalto' if i==len(ns)-1 else 'blanco','cobalto','blanco' if i==len(ns)-1 else 'tinta')
            arrow(sl,x+w+.05,y+(ph-.12)/2,7.75,y+(ph-.12)/2,'senal_texto')
            text(sl,7.9,y,4.73,ph-.12,p['d'],ajustar(p['d'],4.73,ph-.14,18,14),'tinta',anchor=MSO_ANCHOR.MIDDLE)
        pie(sl,d,6.38)
    elif t=='ciclo':
        import math
        header(sl,d); ns=d['nodos'][:6]; cx,cy,rx,ry=6.665,4.07,4.2,1.75; leyenda(sl)
        pos=[(cx+rx*math.sin(2*math.pi*i/len(ns)),cy-ry*math.cos(2*math.pi*i/len(ns))) for i in range(len(ns))]
        o=box(sl,cx-rx,cy-ry,2*rx,2*ry,None,'linea',S.OVAL,5)
        for i,p in enumerate(ns):
            x,y=pos[i]; caja(sl,x-1.35,y-.52,2.7,1.04,p['t'],18,*persona(p.get('h')),bold=bool(p.get('h')))
        text(sl,cx-1.9,cy-.7,3.8,1.4,d.get('centro',''),ajustar(d.get('centro',''),3.8,1.35,24,16,True,'Inter Display'),'cobalto',True,'Inter Display',align=PP_ALIGN.CENTER,anchor=MSO_ANCHOR.MIDDLE)
        pie(sl,d,6.45)
    elif t=='calendario':
        header(sl,d); ps=d['periodos'][:12]; fs=d['filas'][:5]; x0,w=4.3,8.33; cw=w/len(ps); ph=3.9/len(fs)
        for j,m in enumerate(ps): text(sl,x0+j*cw,1.75,cw,.34,m,14,'grafito',font='JetBrains Mono',align=PP_ALIGN.CENTER)
        for i,f_ in enumerate(fs):
            y=2.2+i*ph; box(sl,.7,y,11.93,ph-.12,'blanco')
            text(sl,.9,y,3.3,ph-.12,f_['t'],ajustar(f_['t'],3.3,ph-.14,19,14,True),'tinta',True,anchor=MSO_ANCHOR.MIDDLE)
            for a_,b_ in f_['tramos']:
                box(sl,x0+a_*cw+.04,y+(ph-.12)/2-.17,(b_-a_+1)*cw-.08,.34,'senal_texto' if i==0 else 'cobalto',shape=S.ROUNDED_RECTANGLE)
        pie(sl,d,6.3)
    elif t=='carriles':
        header(sl,d); cs=d['carriles'][:3]; ps=d['pasos'][:6]; ph=1.42; x0=2.9; w=(12.63-x0)/len(ps); leyenda(sl,1.55)
        for i,c in enumerate(cs):
            y=1.95+i*(ph+.05); box(sl,.7,y,11.93,ph,'blanco'); box(sl,.7,y,.09,ph,'tinta')
            text(sl,.95,y,1.85,ph,c,ajustar(c,1.85,ph-.1,18,14,True),'tinta',True,anchor=MSO_ANCHOR.MIDDLE)
        prev=None
        for i,p in enumerate(ps):
            x=x0+i*w+.04; y=1.95+p['c']*(ph+.05)+.16
            if prev: arrow(sl,prev[0],prev[1],x+(w-.12)/2 if prev[2]!=p['c'] else x, (y if p['c']>prev[2] else y+1.1) if prev[2]!=p['c'] else y+.55,'grafito')
            caja(sl,x,y,w-.12,1.1,p['t'],17,*persona(p.get('h')),bold=False,mini=14); prev=(x+w-.12,y+.55,p['c'])
        pie(sl,d,6.42)
    else: raise SystemExit(f'tipo desconocido: {t}')
    footer(sl,n,dark)

def build(spec, outdir=None, pdf=False):
    spec=Path(spec).resolve(); d=json.loads(__import__('datos_empresa').rellenar(spec.read_text(encoding='utf-8')))
    out=Path(outdir) if outdir else (spec.parent.parent if spec.parent.name=='fuentes' else spec.parent); out.mkdir(parents=True,exist_ok=True)
    pr=Presentation(); pr.slide_width,pr.slide_height=In(13.333),In(7.5)
    pr.core_properties.title=d.get('titulo',''); pr.core_properties.author=f"{EMPRESA['responsable']} · Nodavecta"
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
