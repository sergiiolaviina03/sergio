"""Markdown → PDF (WeasyPrint) + DOCX editable, con identidad Nodavecta.

Uso:  python3 _sistema/lib/docgen.py fuente.md [más.md ...] [--out CARPETA]
Por defecto escribe PDF y DOCX junto a la carpeta padre de `fuentes/` (…/fuentes/x.md → …/x.pdf).

Cabecera obligatoria del .md:
---
titulo: ...
subtitulo: ...
tipo: Guía | Manual | Informe | Plantilla | Ejemplo cumplimentado ...
version: 1.0
fecha: 2026-12-28
clasificacion: Público | Interno | Cliente
denso: (opcional) si = composición compacta, con listas a dos columnas
aviso: (opcional) texto visible en portada, p. ej. EJEMPLO FICTICIO
---
Sintaxis: # ## ### · párrafos · **negrita** *cursiva* `código` [texto](url) · listas - y 1. ·
tablas | a | b | · ![pie](ruta relativa al .md) · > [!NOTA|AVISO|EJEMPLO|CTA|LEGAL] y líneas > siguientes ·
<!-- salto --> · bloques de diagrama:
```flujo
inicio: Llega el correo
paso: Extraer datos
humano: Revisar excepción
fin: Registro en ERP
```
"""
import re, sys, html, json, hashlib, tempfile
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from datos_empresa import rellenar, enlazable

ROOT = Path(__file__).resolve().parents[2]
C = json.loads((ROOT/'_sistema/datos/marca.json').read_text())['colores']
FONTS = ROOT/'_sistema/fuentes'
LOGO = ROOT/'02_IDENTIDAD_CORPORATIVA/logo'
CALLOUTS = {'NOTA':('Nota',C['cobalto']),'AVISO':('Atención',C['senal']),'EJEMPLO':('Ejemplo',C['validado']),
            'CTA':('Siguiente paso',C['cobalto']),'LEGAL':('Requiere revisión jurídica profesional',C['senal_texto'])}

# ---------- análisis ----------
def parse(path):
    text = rellenar(Path(path).read_text(encoding='utf-8'))
    meta = {}
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if m:
        for l in m.group(1).splitlines():
            if ':' in l: k,v = l.split(':',1); meta[k.strip()] = v.strip().strip('"')
        text = text[m.end():]
    lines = text.split('\n'); blocks = []; i = 0
    while i < len(lines):
        l = lines[i]; s = l.strip()
        if not s: i += 1; continue
        if s.startswith('```'):
            lang = s[3:].strip(); body = []; i += 1
            while i < len(lines) and not lines[i].strip().startswith('```'): body.append(lines[i]); i += 1
            i += 1; blocks.append(('flujo' if lang=='flujo' else 'codigo', body)); continue
        if s == '<!-- salto -->': blocks.append(('salto',None)); i += 1; continue
        if s.startswith('<!--'): i += 1; continue
        h = re.match(r'(#{1,4})\s+(.*)', s)
        if h: blocks.append(('h', (len(h.group(1)), h.group(2)))); i += 1; continue
        im = re.match(r'!\[(.*?)\]\((.*?)\)$', s)
        if im:
            p = (Path(path).parent/im.group(2)).resolve()
            if not p.exists(): raise SystemExit(f'{path}: imagen inexistente {im.group(2)}')
            blocks.append(('img', (im.group(1), p))); i += 1; continue
        if s.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not (all(re.fullmatch(r':?-*:?', c) for c in cells) and '-' in ''.join(cells)): rows.append(cells)
                i += 1
            blocks.append(('tabla', rows)); continue
        if s.startswith('>'):
            body = []
            while i < len(lines) and lines[i].strip().startswith('>'): body.append(lines[i].strip()[1:].strip()); i += 1
            k = re.match(r'\[!(\w+)\]\s*(.*)', body[0]); kind = 'NOTA'
            if k: kind = k.group(1).upper(); body[0] = k.group(2)
            blocks.append(('callout', (kind, [b for b in body if b]))); continue
        lm = re.match(r'(\s*)([-*]|\d+\.)\s+(.*)', l)
        if lm:
            ordered = lm.group(2)[0].isdigit(); items = []
            while i < len(lines):
                n = re.match(r'(\s*)([-*]|\d+\.)\s+(.*)', lines[i])
                if n and not (items and not n.group(1) and n.group(2)[0].isdigit()!=ordered): items.append([len(n.group(1))//2, n.group(3)]); i += 1
                elif lines[i].startswith('  ') and lines[i].strip() and items: items[-1][1] += ' '+lines[i].strip(); i += 1
                else: break
            for it in items: it[1] = re.sub(r'^\[ \]', '☐', re.sub(r'^\[[xX]\]', '☑', it[1]))
            blocks.append(('ol' if ordered else 'ul', items)); continue
        para = [s]; i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'(#|\||>|```|!\[|<!--|\s*([-*]|\d+\.)\s)', lines[i]):
            para.append(lines[i].strip()); i += 1
        blocks.append(('p', ' '.join(para)))
    return meta, blocks

INLINE = re.compile(r'(\*\*.+?\*\*|\*[^*\s][^*]*?\*|`[^`]+`|\[[^\]]+\]\([^)]+\))')
def spans(t):
    for part in INLINE.split(t):
        if not part: continue
        if part.startswith('**'): yield 'b', part[2:-2], None
        elif part.startswith('`'): yield 'c', part[1:-1], None
        elif part.startswith('[') and (m := re.fullmatch(r'\[([^\]]+)\]\(([^)]+)\)', part)):
            yield 'a', m.group(1), m.group(2)
        elif part.startswith('*') and len(part)>2: yield 'i', part[1:-1], None
        else: yield 't', part, None

# ---------- diagramas ----------
def flow_png(body):
    from PIL import Image, ImageDraw, ImageFont
    steps = []
    for l in body:
        if ':' in l: k,v = l.split(':',1); steps.append((k.strip(), v.strip()))
    W, BW, BH, GAP = 1800, 1100, 120, 56
    f = ImageFont.truetype(str(FONTS/'Inter-SemiBold.otf'), 38); fs = ImageFont.truetype(str(FONTS/'JetBrainsMono-Medium.ttf'), 24)
    H = len(steps)*(BH+GAP)
    im = Image.new('RGB', (W,H), 'white'); d = ImageDraw.Draw(im)
    style = {'inicio':(C['tinta'],C['tinta'],'white','ENTRADA'),'paso':('white',C['cobalto'],C['tinta'],'AUTOMÁTICO'),
             'humano':('#FFF1EA',C['senal'],C['tinta'],'PERSONA'),'ok':('#EAF5F1',C['validado'],C['tinta'],'CONTROL'),
             'fin':(C['cobalto'],C['cobalto'],'white','SALIDA')}
    x = (W-BW)//2 + 110
    for n,(k,v) in enumerate(steps):
        fill,line,txt,lab = style.get(k, style['paso']); y = n*(BH+GAP)+4
        d.rounded_rectangle([x,y,x+BW,y+BH], 18, fill=fill, outline=line, width=4)
        d.text((x-30,y+BH/2), lab, font=fs, fill=C['senal_texto'] if k=='humano' else C['grafito'], anchor='rm')
        words = v.split(); ls=['']
        for w in words:
            t = (ls[-1]+' '+w).strip()
            if d.textlength(t,font=f) > BW-60: ls.append(w)
            else: ls[-1] = t
        for j,t in enumerate(ls[:2]):
            d.text((x+BW/2, y+BH/2+(j-(len(ls[:2])-1)/2)*44), t, font=f, fill=txt, anchor='mm')
        if n < len(steps)-1:
            cx = x+BW/2; d.line([cx,y+BH,cx,y+BH+GAP-12], fill=C['cobalto'], width=6)
            d.polygon([(cx-14,y+BH+GAP-18),(cx+14,y+BH+GAP-18),(cx,y+BH+GAP)], fill=C['cobalto'])
    p = Path(tempfile.gettempdir())/f'flow-{hashlib.md5(repr(steps).encode()).hexdigest()}.png'
    im.save(p); return p

# ---------- PDF ----------
def h_inline(t):
    out = []
    for k,v,u in spans(t):
        v = html.escape(v)
        out.append({'b':f'<strong>{v}</strong>','i':f'<em>{v}</em>','c':f'<code>{v}</code>','t':v}.get(k) if k!='a'
                   else f'<a href="{html.escape(u)}">{v}</a>' if enlazable(u) else v)
    return ''.join(out)

# niveles de compactación: se usan para que no quede una última página casi vacía
_C1 = '''
html{font-size:9.6pt;line-height:1.46} h2{margin:5mm 0 2mm} h3{margin:3.5mm 0 1.5mm} p{margin:0 0 2.2mm} li{margin-bottom:.8mm} ul,ol{margin:0 0 2.2mm}
table{margin:1mm 0 3.5mm} td{padding:1.4mm 2.2mm} th{padding:1.6mm 2.2mm} figure{margin:2.5mm 0 3.5mm} figure.flow img{max-height:88mm} figure.shot img{max-height:110mm}
.callout{padding:2.5mm 3.5mm;margin:2mm 0 3.5mm}
'''
_C2 = _C1 + '''
@page{margin:20mm 18mm 18mm}
html{font-size:9pt;line-height:1.38} h1{font-size:18pt;margin-bottom:4mm;padding-bottom:2.5mm} h2{font-size:12pt;margin:3.5mm 0 1.5mm} h3{font-size:10pt;margin:2.5mm 0 1mm}
table{font-size:8pt;line-height:1.3;margin:1mm 0 2.5mm} td{padding:.9mm 2mm} p{margin:0 0 1.6mm} li{margin-bottom:.3mm}
figure.flow img{max-height:74mm} .toc a{padding:1.2mm 0}
'''
COMPACTO = ['', _C1, _C2]

def css(meta, nivel=0):
    faces = ''.join(f"@font-face{{font-family:'{fam}';src:url('{(FONTS/f).as_uri()}');font-weight:{w}}}" for fam,f,w in [
        ('NV','Inter-Regular.otf',400),('NV','Inter-Medium.otf',500),('NV','Inter-SemiBold.otf',600),('NV','Inter-Bold.otf',700),
        ('NVD','InterDisplay-SemiBold.otf',600),('NVD','InterDisplay-Bold.otf',700),('NVM','JetBrainsMono-Regular.ttf',400),('NVM','JetBrainsMono-Medium.ttf',500)])
    q = lambda s: s.replace('\\','').replace('"','\\"')
    return faces + f'''
@page{{size:A4;margin:24mm 20mm 22mm;
 @top-left{{content:"nodavecta";font:700 10pt NVD;color:{C['tinta']}}}
 @top-right{{content:"{q(meta.get('titulo',''))}";font:400 7.5pt NVM;color:{C['grafito']}}}
 @bottom-left{{content:"{q(meta.get('clasificacion','Interno'))} · v{q(meta.get('version','1.0'))} · {q(meta.get('fecha',''))}";font:400 7.5pt NVM;color:{C['grafito']}}}
 @bottom-right{{content:counter(page);font:500 8.5pt NVM;color:{C['cobalto']}}}}}
@page cover{{margin:0;@top-left{{content:none}}@top-right{{content:none}}@bottom-left{{content:none}}@bottom-right{{content:none}}}}
html{{font:400 10pt/1.55 NV;color:{C['tinta']}}} body{{margin:0}}
.cover{{page:cover;height:297mm;width:210mm;background:{C['tinta']};color:{C['papel']};position:relative;break-after:page}}
.cover .logo{{position:absolute;top:20mm;left:20mm;width:52mm}} .cover .kind{{position:absolute;top:92mm;left:20mm;font:500 9pt NVM;color:{C['senal']};text-transform:uppercase;letter-spacing:.14em}}
.cover h1{{position:absolute;top:100mm;left:20mm;right:24mm;margin:0;font:700 34pt/1.08 NVD;letter-spacing:-.02em}}
.cover .sub{{position:absolute;top:172mm;left:20mm;right:45mm;font-size:13pt;color:{C['cobalto_claro']}}}
.cover .warn{{position:absolute;bottom:42mm;left:20mm;right:20mm;border:1.5pt solid {C['senal']};padding:4mm 5mm;font-weight:600;font-size:9.5pt}}
.cover .meta{{position:absolute;bottom:20mm;left:20mm;font:400 8pt NVM;color:#AEB6C8}}
.toc{{break-after:page}} .toc h2{{font:700 22pt NVD;margin:0 0 8mm}} .toc a{{display:block;text-decoration:none;color:{C['tinta']};border-bottom:.5pt solid {C['linea']};padding:2.2mm 0;font-weight:600}}
.toc a.l2{{font-weight:400;padding-left:7mm;font-size:9pt;color:{C['grafito']}}} .toc a::after{{content:target-counter(attr(href),page);float:right;font:500 8.5pt NVM;color:{C['cobalto']}}}
h1{{font:700 21pt/1.15 NVD;margin:0 0 6mm;padding-bottom:4mm;border-bottom:2pt solid {C['cobalto']};break-before:page;break-after:avoid}}
h1.first{{break-before:auto}} h2{{font:700 13.5pt/1.25 NVD;margin:7mm 0 2.5mm;break-after:avoid}} h3{{font:600 11pt NVD;margin:5mm 0 2mm;color:{C['cobalto']};break-after:avoid}} h4{{font:600 10pt NV;margin:3mm 0 1mm;break-after:avoid}}
p{{margin:0 0 3mm;orphans:3;widows:3}} a{{color:{C['cobalto']}}} ul,ol{{margin:0 0 3mm;padding-left:5.5mm}} li{{margin-bottom:1.2mm}} li::marker{{color:{C['cobalto']}}}
code{{font:400 8.5pt NVM;background:{C['papel']};padding:0 1mm}} pre{{font:400 8pt/1.45 NVM;background:{C['noche']};color:{C['papel']};padding:4mm;white-space:pre-wrap}}
table{{width:100%;border-collapse:collapse;margin:2mm 0 5mm;font-size:8.5pt;line-height:1.4}} thead{{display:table-header-group}} th{{background:{C['tinta']};color:{C['papel']};text-align:left;font-weight:600;padding:2.2mm 2.5mm}}
td{{padding:2mm 2.5mm;border-bottom:.5pt solid {C['linea']};vertical-align:top;overflow-wrap:break-word}} tbody tr:nth-child(even){{background:{C['papel']}}} tr{{break-inside:avoid}}
table.junta{{break-inside:avoid}} table.larga tbody tr:nth-child(-n+2){{break-after:avoid}} table.larga tbody tr:nth-last-child(-n+2){{break-before:avoid}}
p.rotulo{{break-after:avoid;margin-bottom:1.5mm}}
th code{{background:transparent;color:inherit}} li.casilla{{list-style:none;margin-left:-4mm}} .callout{{break-before:avoid}}
figure{{margin:4mm 0 5mm;break-inside:avoid;text-align:center}} figure img{{max-width:100%;max-height:190mm}} figure.shot img{{border:.6pt solid {C['linea']};max-height:135mm}} figure.flow img{{max-width:74%;max-height:105mm}}
figcaption{{font:400 7.5pt NVM;color:{C['grafito']};margin-top:2mm;text-align:left}}
.callout{{border-left:3pt solid;background:{C['papel']};padding:3.5mm 4.5mm;margin:3mm 0 5mm;break-inside:avoid}} .callout b{{display:block;font:500 7.5pt NVM;text-transform:uppercase;letter-spacing:.1em;margin-bottom:1.5mm}} .callout p:last-child{{margin:0}}
''' + COMPACTO[nivel] + ('h1{break-before:auto;margin-top:8mm} .cover h1{margin-top:0}' if meta.get('continuo')=='si' else '')

def to_html(meta, blocks, nivel=0, indice=True):
    toc=[]; body=[]; n=0; fig=0; first=True
    for t,d in blocks:
        if t=='h':
            lv,tx=d; n+=1; hid=f's{n}'
            cls=' class="first"' if lv==1 and first else ''
            if lv==1: first=False
            if lv<=2: toc.append(f'<a class="l{lv}" href="#{hid}">{h_inline(tx)}</a>')
            body.append(f'<h{lv} id="{hid}"{cls}>{h_inline(tx)}</h{lv}>')
        elif t=='p':
            rot = ' class="rotulo"' if re.fullmatch(r'\*\*[^*]+\*\*:?', d) else ''
            body.append(f'<p{rot}>{h_inline(d)}</p>')
        elif t in('ul','ol'):
            out=f'<{t}>'; depth=0
            for lvl,x in d:
                while depth<lvl: out+=f'<{t}>'; depth+=1
                while depth>lvl: out+=f'</{t}>'; depth-=1
                out+=f'<li class="casilla">{h_inline(x)}</li>' if x[:1] in '☐☑' else f'<li>{h_inline(x)}</li>'
            body.append(out+f'</{t}>'*(depth+1))
        elif t=='tabla':
            head,*rows=d
            body.append(f'<table class="{"junta" if len(rows)<=14 else "larga"}"><thead><tr>'+''.join(f'<th>{h_inline(c)}</th>' for c in head)+'</tr></thead><tbody>'+
                        ''.join('<tr>'+''.join(f'<td>{h_inline(c)}</td>' for c in r)+'</tr>' for r in rows)+'</tbody></table>')
        elif t=='img':
            fig+=1; body.append(f'<figure class="shot"><img src="{d[1].as_uri()}" alt="{html.escape(d[0])}"><figcaption>Figura {fig}. {h_inline(d[0])}</figcaption></figure>')
        elif t=='flujo': body.append(f'<figure class="flow"><img src="{flow_png(d).as_uri()}" alt="Diagrama de flujo"></figure>')
        elif t=='codigo': body.append('<pre>'+html.escape('\n'.join(d))+'</pre>')
        elif t=='callout':
            k,ls=d; lab,col=CALLOUTS.get(k,CALLOUTS['NOTA'])
            body.append(f'<div class="callout" style="border-color:{col}"><b style="color:{col}">{lab}</b>'+''.join(f'<p>{h_inline(x)}</p>' for x in ls)+'</div>')
        elif t=='salto': body.append('<div style="break-after:page"></div>')
    warn=f'<div class="warn">{h_inline(meta["aviso"])}</div>' if meta.get('aviso') else ''
    cover=(f'<section class="cover"><img class="logo" src="{(LOGO/"svg/horizontal-inverso.svg").as_uri()}" alt="Nodavecta">'
           f'<div class="kind">{html.escape(meta.get("tipo","Documento"))}</div><h1 style="border:0;break-before:auto">{html.escape(meta.get("titulo",""))}</h1>'
           f'<div class="sub">{html.escape(meta.get("subtitulo",""))}</div>{warn}<div class="meta">Versión {meta.get("version","1.0")} · {meta.get("fecha","")} · {meta.get("clasificacion","Interno")}</div></section>')
    if sum('class="l2"' in x for x in toc) > 40: toc=[x for x in toc if 'class="l1"' in x]
    tochtml=f'<nav class="toc"><h2>Contenido</h2>{"".join(toc)}</nav>' if indice and len(toc)>=6 else ''
    denso = '.cover~ul{columns:2;column-gap:8mm} ul{columns:2;column-gap:8mm} li{break-inside:avoid}' if meta.get('denso')=='si' else ''
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(meta.get("titulo",""))}</title><meta name="author" content="Nodavecta"><style>{css(meta, nivel)}{denso}</style></head><body>{cover}{tochtml}{"".join(body)}</body></html>'

# ---------- maquetación ----------
def _llenado(page):
    """Fracción ocupada de la caja de contenido de una página."""
    caja = page._page_box; alto = caja.height; arriba = caja.content_box_y(); fondo = arriba
    for b in caja.descendants():
        if type(b).__name__ in ('TextBox','BlockReplacedBox','InlineReplacedBox','TableCellBox'):
            y = b.position_y + (b.margin_height() if hasattr(b,'margin_height') else 0)
            if b.position_y >= arriba-1 and y <= arriba+alto+1: fondo = max(fondo, y)
    return (fondo-arriba)/alto

def maquetar(meta, blocks, base):
    """Elige índice y compactación. Índice solo si el cuerpo tiene 8 páginas o más."""
    from weasyprint import HTML
    r = lambda n, i: HTML(string=to_html(meta, blocks, n, i), base_url=base).render()
    nivel0 = 2 if meta.get('denso')=='si' else 0
    d = r(nivel0, False); indice = len(d.pages)-1 >= 8
    if indice: d = r(nivel0, True)
    nivel = nivel0
    if meta.get('continuo')=='si': indice = False; d = r(nivel0, False)
    if len(d.pages) > 2 and _llenado(d.pages[-1]) < .4:
        for n in range(nivel0+1, len(COMPACTO)):
            e = r(n, indice)
            if len(e.pages) < len(d.pages): d, nivel = e, n; break
    return d, indice, nivel

# ---------- DOCX ----------
def to_docx(meta, blocks, out, indice=True, nivel=0):
    from docx import Document
    from docx.shared import Pt, Mm, RGBColor, Emu
    from docx.enum.text import WD_BREAK
    from docx.enum.section import WD_SECTION
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    from PIL import Image
    rgb=lambda h: RGBColor.from_string(h.lstrip('#'))
    doc=Document(); s=doc.sections[0]
    s.page_width,s.page_height=Mm(210),Mm(297); s.left_margin=s.right_margin=Mm(20); s.top_margin=Mm(24); s.bottom_margin=Mm(22)
    s.different_first_page_header_footer=True
    if nivel==2: s.left_margin=s.right_margin=Mm(18); s.top_margin=s.bottom_margin=Mm(18)
    cuerpo=[10,9.6,9][nivel]; alto_flujo=Mm([105,88,74][nivel])
    def style(name,size,font='Inter',color=C['tinta'],bold=None,before=0,after=6):
        st=doc.styles[name]; st.font.name=font; st.font.size=Pt(size); st.font.color.rgb=rgb(color)
        if bold is not None: st.font.bold=bold
        rf=st.element.get_or_add_rPr().get_or_add_rFonts()
        for a in ('w:ascii','w:hAnsi','w:cs','w:eastAsia'): rf.set(qn(a),font)
        for a in ('w:asciiTheme','w:hAnsiTheme','w:cstheme','w:eastAsiaTheme'): rf.attrib.pop(qn(a),None)
        st.paragraph_format.space_before=Pt(before); st.paragraph_format.space_after=Pt(after if not nivel else round(after*(1-.25*nivel)))
    style('Normal',cuerpo)
    for nombre in ('List Bullet','List Number','List Bullet 2','List Number 2'): doc.styles[nombre].font.size=Pt(cuerpo)
    style('Title',32,'Inter Display',bold=True,before=120,after=12)
    style('Heading 1',20,'Inter Display',after=12,bold=True); style('Heading 2',13.5,'Inter Display',before=14,bold=True)
    style('Heading 3',11,'Inter Display',C['cobalto'],before=8,bold=True); style('Heading 4',10,bold=True,before=6)
    doc.core_properties.title=meta.get('titulo',''); doc.core_properties.author='Nodavecta'; doc.core_properties.language='es-ES'
    def shade(cell,fill):
        sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:fill'),fill.lstrip('#')); cell._tc.get_or_add_tcPr().append(sh)
    def field(par,instr):
        for kind,val in (('begin',None),(None,instr),('separate',None),('t','1'),('end',None)):
            r=par.add_run()._r
            if kind=='t': t=OxmlElement('w:t'); t.text=val; r.append(t)
            elif kind: e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),kind); r.append(e)
            else: e=OxmlElement('w:instrText'); e.set(qn('xml:space'),'preserve'); e.text=val; r.append(e)
    def inline(par,text,size=None,color=None,bold=False):
        for k,v,u in spans(text):
            if k=='a' and u.startswith(('http','mailto:')) and enlazable(u):
                rid=par.part.relate_to(u,'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',is_external=True)
                h=OxmlElement('w:hyperlink'); h.set(qn('r:id'),rid); r=par.add_run(v); r.font.color.rgb=rgb(C['cobalto']); r.underline=True; h.append(r._r); par._p.append(h)
            else: r=par.add_run(v)
            r.bold=bold or k=='b'; r.italic=k=='i'
            if k=='c': r.font.name='JetBrains Mono'; r.font.size=Pt(8.5)
            if size: r.font.size=Pt(size)
            if color: r.font.color.rgb=rgb(color)
    # portada
    doc.add_picture(str(LOGO/'png/horizontal-color.png'),width=Mm(55))
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(110); inline(p,meta.get('tipo','Documento').upper(),9,C['senal_texto'],True)
    t=doc.add_paragraph(meta.get('titulo',''),style='Title'); t.paragraph_format.space_before=Pt(4)
    inline(doc.add_paragraph(),meta.get('subtitulo',''),13,C['cobalto'])
    if meta.get('aviso'): p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(40); inline(p,meta['aviso'],10,C['senal_texto'],True)
    p=doc.add_paragraph(); p.paragraph_format.space_before=Pt(60); inline(p,f"Versión {meta.get('version','1.0')} · {meta.get('fecha','')} · {meta.get('clasificacion','Interno')}",8,C['grafito'])
    p.add_run().add_break(WD_BREAK.PAGE)
    hp=s.header.paragraphs[0]; inline(hp,f"nodavecta   ·   {meta.get('titulo','')}",8,C['grafito'])
    fp=s.footer.paragraphs[0]; inline(fp,f"{meta.get('clasificacion','Interno')} · v{meta.get('version','1.0')}    Página ",8,C['grafito']); field(fp,'PAGE')
    heads=[(d[0],d[1]) for t_,d in blocks if t_=='h' and d[0]<=2]
    solo1 = sum(lv==2 for lv,_ in heads) > 40
    if indice and len(heads)>=6:
        inline(doc.add_paragraph(),'Contenido',20,C['tinta'],True)
        entradas=[]
        # índice navegable (enlaces internos a marcadores)
        k=0
        for lv,tx in heads:
            k+=1
            if solo1 and lv==2: continue
            p=doc.add_paragraph(); entradas.append(p); p.paragraph_format.space_after=Pt(3); p.paragraph_format.left_indent=Mm(0 if lv==1 else 7)
            h=OxmlElement('w:hyperlink'); h.set(qn('w:anchor'),f'_nv{k}'); r=p.add_run(re.sub(r'[*`]','',tx)); r.bold=lv==1; h.append(r._r); p._p.append(h)
        # campo TOC real: Word puede actualizarlo y añadir los números de página
        def fc(tipo):
            r=OxmlElement('w:r'); e=OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'),tipo); r.append(e); return r
        ins=OxmlElement('w:r'); it=OxmlElement('w:instrText'); it.set(qn('xml:space'),'preserve'); it.text=f'TOC \\o "1-{1 if solo1 else 2}" \\h \\z \\u'; ins.append(it)
        ini=entradas[0]._p; pos=1 if ini.pPr is not None else 0
        for j,x in enumerate((fc('begin'),ins,fc('separate'))): ini.insert(pos+j,x)
        entradas[-1]._p.append(fc('end'))
        doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    usable=Mm(170); k=0; fig=0; firsth1=True
    def picture(path,maxh=Mm(200)):
        w,h=Image.open(path).size; W=usable
        if W*h/w>maxh: W=int(maxh*w/h)
        doc.add_picture(str(path),width=Emu(W))
    for t_,d in blocks:
        if t_=='h':
            lv,tx=d; p=doc.add_heading(level=lv); inline(p,tx)
            if lv==1:
                p.paragraph_format.page_break_before=not firsth1; firsth1=False
            if lv<=2:
                k+=1; a=OxmlElement('w:bookmarkStart'); a.set(qn('w:id'),str(k)); a.set(qn('w:name'),f'_nv{k}'); b=OxmlElement('w:bookmarkEnd'); b.set(qn('w:id'),str(k)); p._p.insert(1,a); p._p.append(b)
        elif t_=='p':
            p=doc.add_paragraph(); inline(p,d)
            if re.fullmatch(r'\*\*[^*]+\*\*:?', d): p.paragraph_format.keep_with_next=True
        elif t_ in('ul','ol'):
            base='List Bullet' if t_=='ul' else 'List Number'; start=None
            for lvl,x in d:
                casilla = x[:1] in '☐☑'
                p=doc.add_paragraph(style='Normal' if casilla else base+(' 2' if lvl else '')); inline(p,x); p.paragraph_format.space_after=Pt(2)
                if casilla: p.paragraph_format.left_indent=Mm(4)
                if t_=='ol' and not lvl and not casilla:
                    # reinicia la numeración en cada lista
                    numbering=doc.part.numbering_part.element; st_num=doc.styles[base].element.pPr.numPr.numId.val
                    if start is None:
                        absid=numbering.num_having_numId(st_num).abstractNumId.val
                        num=numbering.add_num(absid); num.add_lvlOverride(ilvl=0).add_startOverride(1); start=num.numId
                    np_=p._p.get_or_add_pPr().get_or_add_numPr(); np_.get_or_add_numId().val=start; np_.get_or_add_ilvl().val=0
        elif t_=='tabla':
            cols=len(d[0]); tb=doc.add_table(rows=len(d),cols=cols); tb.style='Table Grid'
            # anchos proporcionales al contenido (mínimo por columna)
            ws=[max(6,min(60,sum(len(r[c]) for r in d if c<len(r))/len(d)+4)) for c in range(cols)]
            tot=sum(ws); tb.autofit=False
            # ninguna columna más estrecha que su palabra más larga (evita cortes a media palabra)
            minimos=[Mm(4.5+1.75*min(18,max((len(w) for r in d if c<len(r) for w in re.sub(r'\[([^\]]*)\]\([^)]*\)|[*`]',r'\1',r[c]).split()),default=1))) for c in range(cols)]
            anchos=[usable*wd/tot for wd in ws]; fijas=set()
            while True:
                nuevas={c for c in range(cols) if c not in fijas and anchos[c]<minimos[c]}
                if not nuevas: break
                fijas|=nuevas
                libre=usable-sum(minimos[c] for c in fijas); resto=sum(ws[c] for c in range(cols) if c not in fijas)
                if libre<=0 or not resto: break
                anchos=[minimos[c] if c in fijas else libre*ws[c]/resto for c in range(cols)]
            for c,wd in enumerate(ws):
                W=int(anchos[c]); tb._tbl.tblGrid.findall(qn('w:gridCol'))[c].set(qn('w:w'),str(int(W/635)))
                for cell in tb.columns[c].cells: cell.width=Emu(W)
            for r,row in enumerate(d):
                for c in range(cols):
                    cell=tb.cell(r,c); p=cell.paragraphs[0]; p.paragraph_format.space_after=Pt(0)
                    inline(p,row[c] if c<len(row) else '',8.5,C['papel'] if r==0 else None,r==0)
                    if r==0: shade(cell,C['tinta'])
                    elif r%2==0: shade(cell,C['papel'])
            bordes=OxmlElement('w:tblBorders')   # filetes claros, como en el PDF
            for lado in ('top','left','bottom','right','insideH','insideV'):
                e=OxmlElement(f'w:{lado}'); e.set(qn('w:val'),'single'); e.set(qn('w:sz'),'4'); e.set(qn('w:color'),'D9D4CA'); bordes.append(e)
            tb._tbl.tblPr.append(bordes)
            trPr=tb.rows[0]._tr.get_or_add_trPr(); th=OxmlElement('w:tblHeader'); trPr.append(th)
            for r,fila in enumerate(tb.rows):
                fila._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
                if r < len(d)-1 and (len(d)<=15 or r<2 or r>=len(d)-3):
                    for cell in fila.cells: cell.paragraphs[0].paragraph_format.keep_with_next=True
            sep=doc.add_paragraph(); sep.paragraph_format.space_after=Pt(0); sep.paragraph_format.line_spacing=.8
        elif t_=='img':
            fig+=1; picture(d[1],Mm(125)); inline(doc.add_paragraph(),f'Figura {fig}. {d[0]}',8,C['grafito'])
        elif t_=='flujo': picture(flow_png(d), alto_flujo); doc.paragraphs[-1].alignment=1
        elif t_=='codigo': p=doc.add_paragraph(); r=p.add_run('\n'.join(d)); r.font.name='JetBrains Mono'; r.font.size=Pt(8)
        elif t_=='callout':
            kind,ls=d; lab,col=CALLOUTS.get(kind,CALLOUTS['NOTA']); tb=doc.add_table(rows=1,cols=1); cell=tb.cell(0,0); shade(cell,C['papel'])
            inline(cell.paragraphs[0],lab.upper(),8,col,True)
            for x in ls: inline(cell.add_paragraph(),x)
            tb.rows[0]._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
            doc.add_paragraph().paragraph_format.space_after=Pt(0)
        elif t_=='salto': doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    doc.save(out)

def build(src, outdir=None, formats=('pdf','docx')):
    src=Path(src).resolve(); meta,blocks=parse(src)
    out=Path(outdir) if outdir else (src.parent.parent if src.parent.name=='fuentes' else src.parent)
    out.mkdir(parents=True,exist_ok=True); made=[]
    doc,indice,nivel = maquetar(meta,blocks,str(src.parent))
    if 'pdf' in formats: doc.write_pdf(out/f'{src.stem}.pdf'); made.append(out/f'{src.stem}.pdf')
    if 'docx' in formats: to_docx(meta,blocks,out/f'{src.stem}.docx',indice or (meta.get('continuo')!='si' and len(doc.pages)>=6),max(nivel,int(meta.get('docx_nivel',0)))); made.append(out/f'{src.stem}.docx')
    return made

if __name__=='__main__':
    a=sys.argv[1:]; out=None
    if '--out' in a: i=a.index('--out'); out=a[i+1]; del a[i:i+2]
    for f in a:
        for m in build(f,out): print(m)
