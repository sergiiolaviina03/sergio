"""Extrae preguntas, opciones y respuestas marcadas de los recopilatorios Wuolah.
A (Recopilatorio-examenes-y-evaluac...): respuesta correcta = resaltado amarillo; notas del alumno en rojo.
B (Evaluaciones.pdf): respuesta correcta = emoji amarillo en margen izquierdo.
Uso: python3 extract_questions.py <pdfA> <pdfB> <out.json>"""
import pymupdf, sys, re, json, numpy as np

NOISE = re.compile(r"Reservados todos|a64b0469|Plan Turbo|Descarga carpetas|No se permite la explotaci|Accede al documento|^Anónimo$|Recopilatorio-examenes|Evaluaciones\.pdf|Clínica Médica Veterinaria II$|5º Grado|Facultad de Veterinaria$|Universidad de Santiago")
YEL = (0.992, 0.929, 0.467)

def is_yel(f):
    return f and abs(f[0]-YEL[0])<0.03 and abs(f[1]-YEL[1])<0.03 and abs(f[2]-YEL[2])<0.05

def lines_of(page):
    out=[]
    for blk in page.get_text('dict')['blocks']:
        for l in blk.get('lines',[]):
            spans=[s for s in l['spans'] if s['size']>3]
            txt=''.join(s['text'] for s in spans)
            if not txt.strip() or NOISE.search(txt): continue
            if l['bbox'][0] > 560 or l['bbox'][1] > 815: continue
            red=''.join(s['text'] for s in spans if s['color']==12582912)
            head=any('ADLaM' in s['font'] for s in spans)
            gray=any(s['color']==10921638 for s in spans)
            out.append(dict(x=l['bbox'][0],y=l['bbox'][1],y1=l['bbox'][3],t=txt,red=red,head=head,gray=gray))
    out.sort(key=lambda r:(round(r['y'],0),r['x']))
    # merge same-y fragments
    merged=[]
    for r in out:
        if merged and abs(merged[-1]['y']-r['y'])<2 and r['x']>merged[-1]['x']:
            m=merged[-1]; m['t']+=r['t']; m['red']+=r['red']; m['head']|=r['head']; m['gray']|=r['gray']
        else: merged.append(r)
    return merged

def smileys(page):
    pix=page.get_pixmap(matrix=pymupdf.Matrix(2,2))
    a=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.h,pix.w,pix.n)[:,:,:3].astype(int)
    sub=a[:,40:270]
    yel=(sub[:,:,0]>200)&(sub[:,:,1]>170)&(sub[:,:,2]<120)
    cnt=yel.sum(1); rows=np.where((cnt>2)&(cnt<45))[0]; groups=[]; s=p=None
    for r in rows:
        if p is None or r-p>3:
            if s is not None: groups.append(((s+p)/4))
            s=r
        p=r
    if s is not None: groups.append((s+p)/4)
    return groups

QRE=re.compile(r"^\s*(\d{1,3})[.)]\s+(.*)")
ORE=re.compile(r"^\s*([a-hA-H])[.)]\s*(.*)")

def parse(path, mode):
    doc=pymupdf.open(path); items=[]; cur=None; opt=None; section=None
    for pi,page in enumerate(doc):
        if pi==0: continue
        L=lines_of(page)
        if mode=='A':
            rects=[d['rect'] for d in page.get_drawings() if is_yel(d.get('fill'))]
        else:
            sm=smileys(page)
        for ln in L:
            t=ln['t'].strip()
            if ln['head']:
                section=t; continue
            mq=QRE.match(t); mo=ORE.match(t)
            if mq and ln['x']<140 and not mo:
                cur=dict(src=mode,page=pi+1,num=int(mq.group(1)),section=section,stem=mq.group(2),opts=[],note='',gray=ln['gray'])
                items.append(cur); opt=None; continue
            if cur is None: continue
            if mo and (opt is None or len(cur['opts'])<12):
                marked=False
                if mode=='A':
                    cy=(ln['y']+ln['y1'])/2
                    marked=any(r.x0-2<=ln['x']<=r.x1 and r.y0-1<=cy<=r.y1+1 for r in rects)
                else:
                    marked=any(abs(s-(ln['y']+ln['y1'])/2)<7 for s in sm)
                opt=dict(k=mo.group(1).lower(),t=mo.group(2),ok=marked,red=ln['red'])
                cur['opts'].append(opt); continue
            # continuation
            if opt is not None:
                opt['t']+=' '+t; opt['red']+=ln['red']
                if mode=='A' and not opt['ok']:
                    cy=(ln['y']+ln['y1'])/2
                    if any(r.x0-2<=ln['x']<=r.x1 and r.y0-1<=cy<=r.y1+1 for r in rects): opt['ok']=True
                if mode=='B' and not opt['ok']:
                    if any(abs(s-(ln['y']+ln['y1'])/2)<7 for s in sm): opt['ok']=True
            else:
                cur['stem']+=' '+t
                if mode=='B' and any(abs(s-(ln['y']+ln['y1'])/2)<7 for s in sm): cur.setdefault('stem_mark',True)
    return items

if __name__=='__main__':
    A=parse(sys.argv[1],'A'); B=parse(sys.argv[2],'B')
    for i,q in enumerate(A+B):
        q['id']=f"{q['src']}{i:04d}"
    json.dump(A+B,open(sys.argv[3],'w'),ensure_ascii=False,indent=1)
    print(len(A),len(B), sum(1 for q in A+B if not any(o['ok'] for o in q['opts'])),'sin respuesta marcada')
