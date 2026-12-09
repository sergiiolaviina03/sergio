"""Genera los PDF desde content/ con Chromium (Playwright vía node).
Uso: python3 tools/build_pdf.py [book|topics|atlas|postits|tablas|intel|casos|all]"""
import json, os, sys, glob, html, subprocess, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = lambda *p: os.path.join(ROOT, 'content', *p)
CSS = open(C('design', 'vmm.css')).read()
TEM = json.load(open(C('data', 'temario.json')))
ORDER = [(b, t) for b in TEM['bloques'] for t in b['temas']]
TMP = os.path.join(ROOT, 'tools', '.build'); os.makedirs(TMP, exist_ok=True)
E = html.escape

def data(tid):
    p = C('data', f'topic_{tid}.json')
    try: return json.load(open(p)) if os.path.exists(p) else {}
    except Exception: return {}
def chapter(tid):
    p = C('chapters', f'{tid}.html'); return open(p).read() if os.path.exists(p) else ''

EXTRA = """
.cover{height:250mm; box-sizing:border-box; display:flex; flex-direction:column; justify-content:center; break-after:page; border-radius:14px !important;
  background:linear-gradient(160deg,#0F2A44 0%,#0F4C81 55%,#C8243A 140%); color:#fff; margin:0; padding:20mm 18mm; overflow:hidden}
.cover h1{color:#fff; font-size:44pt; line-height:1; margin:0} .cover h2{color:#fff; border:none; font-weight:600; margin:.4em 0}
.cover .k{letter-spacing:.3em; text-transform:uppercase; font-size:10pt; opacity:.85} .cover .foot{margin-top:30mm; font-size:9.5pt; opacity:.85}
.toc{break-after:page} .toc a{color:inherit; text-decoration:none} .toc li{margin:.25em 0}
.toc .blk{font-weight:800; margin-top:.8em; list-style:none}
.blockpage{break-before:page; break-after:page; height:240mm; display:flex; flex-direction:column; justify-content:center}
.blockpage h1{font-size:32pt}
.chapter{break-before:page}
.note{font-size:9pt; color:#6B7280}
.atlas-item{break-inside:avoid; margin-bottom:10mm}
"""

def page(title, body, header=True):
    hdr = f"<!--title:{E(title)}-->"
    return f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{E(title)}</title><style>{CSS}{EXTRA}</style></head><body>{hdr}{body}</body></html>"

def cover(title, subtitle, extra=''):
    return f"""<section class="cover"><div class="k">Clínica Médica Veterinaria II · USC · Curso 2026/2027</div><h1>{title}</h1><h2>{subtitle}</h2>
    <div class="foot">Material de estudio original generado a partir del temario oficial (guía docente USC 2025/26), recopilatorios de preguntas de estudiantes (uso personal) y bibliografía veterinaria de referencia. {extra}<br>Generado el {datetime.date.today().strftime('%d/%m/%Y')}.</div></section>"""

def render(html_path, pdf_path, title):
    js = os.path.join(TMP, 'print.js')
    open(js, 'w').write("""const { chromium } = require('playwright');
(async () => { const [,, inp, out, title] = process.argv; const b = await chromium.launch(); const p = await b.newPage();
 await p.goto('file://' + inp, { waitUntil: 'load' });
 await p.pdf({ path: out, format: 'A4', printBackground: true, outline: true, tagged: true, displayHeaderFooter: true,
  headerTemplate: `<div style="font-size:7px;width:100%;padding:0 16mm;color:#8A94A3;font-family:Inter,sans-serif;display:flex;justify-content:space-between"><span>VET MEDICAL MASTER</span><span>${title}</span></div>`,
  footerTemplate: '<div style="font-size:7px;width:100%;text-align:center;color:#8A94A3;font-family:Inter,sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>',
  margin: { top: '18mm', bottom: '16mm', left: '16mm', right: '16mm' } });
 await b.close(); })();""")
    subprocess.run(['node', js, html_path, pdf_path, title], check=True)

def write_and_render(name, title, body, out_pdf):
    hp = os.path.join(TMP, name + '.html'); open(hp, 'w').write(page(title, body))
    os.makedirs(os.path.dirname(out_pdf), exist_ok=True); render(hp, out_pdf, title); print('PDF', os.path.relpath(out_pdf, ROOT))

def build_book():
    toc, body = ['<section class="toc"><h1>Índice</h1><ol style="list-style:none;padding:0">'], []
    last = None
    for b, t in ORDER:
        h = chapter(t['id'])
        if b['id'] != last:
            toc.append(f'<li class="blk">{E(b["nombre"])}</li>'); last = b['id']
            body.append(f'<section class="blockpage"><div class="note">BLOQUE</div><h1>{E(b["nombre"])}</h1><p>{len(b["temas"])} temas · {b["horas"]} h de teoría</p></section>')
        if h:
            toc.append(f'<li><a href="#{t["id"]}">{t["id"]} · {E(t["titulo"])}</a></li>'); body.append(h)
        else:
            toc.append(f'<li class="note">{t["id"]} · {E(t["titulo"])} — en preparación</li>')
    toc.append('</ol></section>')
    intro = """<section><h1>Cómo usar este libro</h1><ul>
    <li><b>Nivel 1 · Supervivencia</b> (amarillo): repaso de 5 minutos. <b>Nivel 2 · Dominio del examen</b> (azul): la versión principal. <b>Nivel 3 · Comprensión profunda</b> (morado): mecanismos difíciles.</li>
    <li>Código de cajas (color + icono): ⚠ urgencia/peligro · ⚙ fisiología/mecanismo · ✚ tratamiento · 🔍 diagnóstico · ★ examen · ✎ memoria · ℹ complementario · ⚖ discrepancia apuntes/evidencia.</li>
    <li>Prioridad (S máxima → D complementaria) según frecuencia en los recopilatorios históricos + peso curricular. <b>Cada bloque se aprueba por separado</b> (≥50%): ningún bloque se puede abandonar.</li>
    <li>Las cajas «Visto en exámenes/evaluaciones» enlazan con las preguntas históricas (IDs A#### / B####) del archivo 02_INTELIGENCIA_EXAMEN/analisis_preguntas.csv.</li></ul></section>"""
    write_and_render('book', 'Libro definitivo', cover('VET MEDICAL MASTER', 'Clínica Médica Veterinaria II — Libro definitivo') + ''.join(toc) + intro + ''.join(body),
                     os.path.join(ROOT, '03_LIBRO_DEFINITIVO', 'VET_MEDICAL_MASTER.pdf'))

def build_topics():
    for b, t in ORDER:
        h = chapter(t['id'])
        if not h: continue
        write_and_render('t_' + t['id'], f"Tema {t['id']}", h, os.path.join(ROOT, '03_LIBRO_DEFINITIVO', 'temas_individuales', f"{t['id']}.pdf"))
        m = re.search(r'<section class="level l1".*?</section>', h, re.S)
        if m: write_and_render('r_' + t['id'], f"Resumen {t['id']}", f'<section class="chapter" data-block="{b["id"]}"><h1>{t["id"]} · {E(t["titulo"])}</h1>{m.group(0)}</section>',
                               os.path.join(ROOT, '03_LIBRO_DEFINITIVO', 'resumenes', f"{t['id']}_resumen.pdf"))

def build_atlas():
    parts = [cover('ATLAS VISUAL', 'Entiende Médica — los mecanismos difíciles, dibujados')]
    for b, t in ORDER:
        figs = re.findall(r'<figure class="fig".*?</figure>', chapter(t['id']), re.S)
        if figs: parts.append(f'<section class="chapter" data-block="{b["id"]}"><header class="ch-head"><div class="ch-kicker">{E(b["nombre"])}</div><h1>{t["id"]} · {E(t["titulo"])}</h1></header>' + ''.join(f'<div class="atlas-item">{f}</div>' for f in figs) + '</section>')
    write_and_render('atlas', 'Atlas visual', ''.join(parts), os.path.join(ROOT, '04_ATLAS_VISUAL', 'ATLAS_VISUAL.pdf'))

def build_postits():
    parts = [cover('POST-ITS', 'Fichas de memoria — menos de 1 minuto cada una')]
    for b, t in ORDER:
        ps = data(t['id']).get('postits', [])
        if ps: parts.append(f'<section style="break-before:page"><h2>{t["id"]} · {E(t["titulo"])}</h2><div class="postits">' + ''.join(f'<div class="postit"><h4>{E(p["title"])}</h4>{E(p["body"])}<div class="note">{p.get("tier","")}</div></div>' for p in ps) + '</div></section>')
    write_and_render('postits', 'Post-its', ''.join(parts), os.path.join(ROOT, '05_POSTITS', 'POSTITS_COMPLETOS.pdf'))

def build_tablas():
    parts = [cover('TABLAS COMPARATIVAS', 'Lo que se confunde, enfrentado — con la pista para el examen')]
    for b, t in ORDER:
        cs = data(t['id']).get('comparisons', [])
        for c in cs:
            cols = c['columns']; last = len(cols) - 1
            parts.append(f'<section style="break-inside:avoid"><h3>{t["id"]} · {E(c["title"])}</h3><table class="cmp"><tr>' + ''.join(f'<th{" class=pista" if i == last else ""}>{E(x)}</th>' for i, x in enumerate(cols)) + '</tr>' +
                         ''.join('<tr>' + ''.join(f'<td{" class=pista" if i == last else ""}>{E(x)}</td>' for i, x in enumerate(r)) + '</tr>' for r in c['rows']) + '</table></section>')
    write_and_render('tablas', 'Tablas comparativas', ''.join(parts), os.path.join(ROOT, '06_TABLAS_COMPARATIVAS', 'TABLAS_MEDICA.pdf'))

def build_casos():
    parts = [cover('CASOS CLÍNICOS', 'Razonamiento paso a paso — todos los casos son simulados')]
    for b, t in ORDER:
        for c in data(t['id']).get('cases', []):
            s = [f'<section class="case" style="break-before:page"><h4>{t["id"]} · {E(c["title"])} <span class="sim-badge">simulado</span></h4><p class="note">{E(c.get("species",""))} · dificultad {c.get("difficulty","")}</p>']
            for i, st in enumerate(c['steps']):
                s.append(f'<h3>{i+1}. {E(st["title"])}</h3>')
                if st.get('text'): s.append(f'<p>{E(st["text"])}</p>')
                if st.get('lab'): s.append('<table class="cmp">' + ''.join('<tr>' + ''.join((f'<th>{E(str(x))}</th>' if j == 0 else f'<td>{E(str(x))}</td>') for x in r) + '</tr>' for j, r in enumerate(st['lab'])) + '</table>')
                if st.get('question'):
                    s.append(f'<p><b>{E(st["question"])}</b></p><ol type="A">' + ''.join(f'<li>{E(o)}</li>' for o in st['options']) + '</ol>')
                    s.append(f'<details class="q" open><summary>Respuesta: {", ".join("ABCDEFGH"[a] for a in st.get("answer", []))}</summary><div class="ans">{E(st.get("explanation",""))}</div></details>')
            s.append(f'<aside class="box exam"><h4>Mensaje para el examen</h4><p>{E(c.get("take_home",""))}</p></aside></section>')
            parts.append(''.join(s))
    write_and_render('casos', 'Casos clínicos', ''.join(parts), os.path.join(ROOT, '09_CASOS_CLINICOS', 'CASOS_CLINICOS.pdf'))

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'all'
    fns = {'book': build_book, 'topics': build_topics, 'atlas': build_atlas, 'postits': build_postits, 'tablas': build_tablas, 'casos': build_casos}
    for k, f in fns.items():
        if what in (k, 'all'): f()
