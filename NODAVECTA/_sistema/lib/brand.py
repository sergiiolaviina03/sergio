"""Genera la identidad Nodavecta: SVG con texto trazado, PNG, favicon y redes. Ejecutar: python3 _sistema/lib/brand.py"""
import json, re, subprocess, tempfile
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parents[2]
C = json.loads((ROOT/'_sistema/datos/marca.json').read_text())['colores']
OUT = ROOT/'02_IDENTIDAD_CORPORATIVA'
FONT = TTFont(ROOT/'_sistema/fuentes/InterDisplay-Bold.otf')

def text_path(text, size, x, y, fill, track=-0.02):
    gs = FONT.getGlyphSet(); cmap = FONT.getBestCmap(); upm = FONT['head'].unitsPerEm
    s = size/upm; cx = 0; parts = []
    for ch in text:
        g = cmap[ord(ch)]; pen = SVGPathPen(gs); gs[g].draw(pen)
        parts.append(f'<path transform="translate({x+cx:.2f},{y}) scale({s:.5f},{-s:.5f})" d="{pen.getCommands()}"/>')
        cx += gs[g].width*s + track*size
    return f'<g fill="{fill}">{"".join(parts)}</g>', cx - track*size

def mark(line, start, end, tx=0, ty=0, k=1.0):
    """Isotipo en retícula 64×64: trazo en N, nodo de entrada (círculo) y salida (cuadrado)."""
    return (f'<g transform="translate({tx},{ty}) scale({k})">'
            f'<path d="M12 50V14L52 50V16" fill="none" stroke="{line}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<circle cx="12" cy="52" r="8" fill="{start}"/><rect x="44" y="4" width="16" height="16" rx="3" fill="{end}"/></g>')

def svg(w, h, body, bg=None, label='Nodavecta'):
    r = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{label}">{r}{body}</svg>'

VARIANTS = {  # nombre: (línea, nodo, salida, texto)
    'color':   (C['cobalto'], C['cobalto'], C['senal'], C['tinta']),
    'inverso': (C['papel'], C['papel'], C['senal'], C['papel']),
    'tinta':   (C['tinta'],)*4,
    'blanco':  (C['blanco'],)*4,
}

def build():
    for d in ['logo/svg','logo/png','favicon','redes','patrones','iconos','ilustraciones','papeleria']:
        (OUT/d).mkdir(parents=True, exist_ok=True)
    files = {}
    for n,(l,s,e,t) in VARIANTS.items():
        tp, tw = text_path('nodavecta', 44, 80, 48, t)
        files[f'horizontal-{n}'] = svg(80+tw+4, 64, mark(l,s,e)+tp)
        tp, tw = text_path('nodavecta', 34, 0, 0, t)
        W = max(tw, 64)+8
        files[f'vertical-{n}'] = svg(W, 112, mark(l,s,e,tx=(W-64)/2)+f'<g transform="translate({(W-tw)/2},104)">{tp}</g>')
        files[f'isotipo-{n}'] = svg(64, 64, mark(l,s,e), label='Isotipo Nodavecta')
    files['favicon'] = svg(64,64,f'<rect width="64" height="64" rx="14" fill="{C["tinta"]}"/>'+mark(C['papel'],C['papel'],C['senal'],8,8,.75))
    files['avatar'] = svg(400,400,mark(C['papel'],C['papel'],C['senal'],80,80,3.75), bg=C['cobalto'])
    def banner(w,h,title,sub,size):
        t1,_=text_path(title[0],size,w*.07,h*.40,C['papel']); t2,_=text_path(title[1],size,w*.07,h*.40+size*1.12,C['cobalto_claro'])
        t3,_=text_path(sub,size*.36,w*.07,h*.40+size*2.0,C['papel'],0)
        k=h/170
        return svg(w,h,t1+t2+t3+mark(C['cobalto_claro'],C['papel'],C['senal'],w-64*k-w*.06,(h-64*k)/2,k), bg=C['tinta'])
    files['linkedin-cabecera'] = banner(1584,396,('Menos tareas repetidas.','Más control del proceso.'),'Automatización e IA para pymes',62)
    files['social-og'] = banner(1200,630,('Procesos que avanzan.','Decisiones tuyas.'),'Automatización, integración e IA para pymes',70)
    # patrón: retícula de recorridos
    cells=''.join(f'<circle cx="{x}" cy="{y}" r="2" fill="{C["grafito"]}" opacity=".45"/>' for x in range(20,480,40) for y in range(20,320,40))
    path=f'<path d="M20 260H140V100H300V220H460" fill="none" stroke="{C["cobalto"]}" stroke-width="3"/><circle cx="20" cy="260" r="7" fill="{C["cobalto"]}"/><rect x="292" y="92" width="16" height="16" rx="3" fill="{C["senal"]}"/><circle cx="460" cy="220" r="7" fill="{C["validado"]}"/>'
    files['patron-recorrido']=svg(480,320,cells+path,bg=C['papel'],label='Patrón de recorrido')
    where={'favicon':'favicon','avatar':'redes','linkedin-cabecera':'redes','social-og':'redes','patron-recorrido':'patrones'}
    paths={}
    for n,s in files.items():
        p=OUT/where.get(n,'logo/svg')/f'{n}.svg'; p.write_text(s); paths[n]=p
    return paths

def pngs(paths):
    jobs=[]
    def add(src,w,h,dest): jobs.append({'svg':str(src),'w':w,'h':h,'out':str(dest)})
    for n,p in paths.items():
        w,h=map(int,re.search(r'width="(\d+)" height="(\d+)"',p.read_text()).groups())
        if n.startswith(('horizontal','vertical')): add(p,w*5,h*5,OUT/'logo/png'/f'{n}.png')
        elif n.startswith('isotipo'): add(p,1024,1024,OUT/'logo/png'/f'{n}.png')
        elif n=='favicon':
            for z in (32,180,192,512): add(p,z,z,OUT/'favicon'/f'favicon-{z}.png')
        else: add(p,w,h,p.with_suffix('.png'))
    with tempfile.NamedTemporaryFile('w',suffix='.json',delete=False) as f: json.dump(jobs,f)
    subprocess.run(['node',str(ROOT/'_sistema/lib/render.js'),f.name],check=True)
    from PIL import Image
    Image.open(OUT/'favicon/favicon-192.png').save(OUT/'favicon/favicon.ico',sizes=[(16,16),(32,32),(48,48)])

if __name__=='__main__':
    p=build(); pngs(p); print(len(p),'SVG generados')
