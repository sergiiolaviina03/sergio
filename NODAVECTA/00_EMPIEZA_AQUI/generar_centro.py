"""Genera 00_EMPIEZA_AQUI/centro-de-control.html (autocontenido, enlaces relativos)."""
import html, json, re
from pathlib import Path
from urllib.parse import quote
R = Path(__file__).resolve().parents[1]; OUT = R/'00_EMPIEZA_AQUI'
C = json.loads((R/'_sistema/datos/marca.json').read_text())['colores']
E = html.escape
def link(p, label=None):
    rel = quote('../'+p.relative_to(R).as_posix())
    return f'<a href="{rel}">{E(label or nice(p))}</a>'
def nice(p):
    t = re.sub(r'^\d\d-','',p.stem).replace('-',' ').replace('_',' '); return t[:1].upper()+t[1:]
def docs(folder, pattern='*.pdf'):
    items = []
    for p in sorted((R/folder).glob(pattern)):
        if 'fuentes' in p.parts: continue
        extra = [link(p.with_suffix(s), s[1:].upper()) for s in ('.docx','.pptx') if p.with_suffix(s).exists()]
        items.append(f'<li>{link(p)}' + (f' <small>{" · ".join(extra)}</small>' if extra else '') + '</li>')
    return items
def block(title, items, note=''):
    if not items: return f'<section class="b"><h3>{E(title)}</h3><p class="vacio">Sin archivos: pendiente.</p></section>'
    return f'<section class="b"><h3>{E(title)} <span>{len(items)}</span></h3>{f"<p>{E(note)}</p>" if note else ""}<ul>{"".join(items)}</ul></section>'
def files(*paths): return [f'<li>{link(R/p, l)}</li>' for p,l in paths if (R/p).exists()]
def cmd(c): return f'<code>{E(c)}</code>'

sections = {
 'Empieza': [block('Lo primero', files(('00_EMPIEZA_AQUI/INFORME_EJECUTIVO.pdf','Informe ejecutivo'),('PENDING_EXTERNAL_ACTIONS.md','Acciones que solo puedes hacer tú'),
               ('13_VENTAS/plan-de-accion-comercial.pdf','Plan comercial: 24 h, 7, 30 y 90 días'),('16_LANZAMIENTO/checklist-de-lanzamiento.pdf','Checklist de lanzamiento'))),
             block('Estado del proyecto', files(('PROGRESS.md','Progreso'),('QUALITY_ASSURANCE.md','Control de calidad'),('CHANGELOG.md','Cambios'),('DECISIONS.md','Decisiones'),('MASTER_PLAN.md','Plan maestro')))],
 'Web y demos': [block('Web', files(('03_WEB/publicar/index.html','Abrir la web (copia local)'),('04_SEO/plan-seo.xlsx','Plan SEO (Excel)'),('04_SEO/documento-seo-maestro.pdf','Documento SEO maestro')), 'Para verla servida: ver 03_WEB.'),
             f'<section class="b"><h3>Demostraciones</h3><p>Desde <b>06_LABORATORIO</b> ejecuta {cmd("python3 app.py")} y abre la dirección que muestre.</p><ul>' +
             ''.join(f'<li>{link(d/"README.md", nice(d))}</li>' for d in sorted((R/"06_LABORATORIO").glob("[0-9][0-9]-*"))) + '</ul></section>',
             block('Capturas y vídeos', [f'<li>{link(p)}</li>' for p in sorted((R/'07_CAPTURAS_REALES').rglob('*.mp4'))] + files(('07_CAPTURAS_REALES/laboratorio/00-portada.png','Laboratorio: portada')))],
 'Vender': [block('Presentaciones', docs('09_PRESENTACIONES')), block('Documentación comercial', docs('08_DOCUMENTACION_COMERCIAL')), block('Ventas', docs('13_VENTAS')),
            block('Catálogo y sectores', docs('05_CATALOGO_AUTOMATIZACIONES')+files(('05_CATALOGO_AUTOMATIZACIONES/catalogo-automatizaciones.xlsx','Catálogo en Excel'))), block('Estrategia', docs('01_ESTRATEGIA'))],
 'Entregar': [block('Plantillas en blanco', docs('11_PLANTILLAS_CLIENTES/plantillas')), block('Ejemplos cumplimentados (ficticios)', docs('11_PLANTILLAS_CLIENTES/ejemplos'))],
 'Gestionar': [f'<section class="b"><h3>Sistema interno</h3><p>Desde <b>12_OPERACIONES/sistema</b>: {cmd("python3 app.py --demo")} (datos ficticios) o {cmd("python3 app.py")} (tu base real).</p><ul>'+''.join(files(('12_OPERACIONES/sistema/README.md','Instrucciones')))+'</ul></section>',
               block('Finanzas', files(('14_FINANZAS/modelo-financiero.xlsx','Modelo financiero (Excel)'))+docs('14_FINANZAS')), block('Manuales de operación', docs('12_OPERACIONES/manuales')), block('Documentación técnica', docs('10_DOCUMENTACION_TECNICA'))],
 'Legal y marca': [block('Legal y seguridad (requiere revisión profesional)', docs('15_LEGAL_Y_SEGURIDAD')), block('Lanzamiento', docs('16_LANZAMIENTO')),
                   block('Identidad', docs('02_IDENTIDAD_CORPORATIVA')+[f'<li>{link(p, "Plantilla: "+p.name)}</li>' for p in sorted((R/'02_IDENTIDAD_CORPORATIVA/plantillas').glob('*.*'))]+files(('02_IDENTIDAD_CORPORATIVA/logo/png/horizontal-color.png','Logotipo'),('02_IDENTIDAD_CORPORATIVA/papeleria/firma-correo.html','Firma de correo')))],
}
nav = ''.join(f'<a href="#s{i}">{E(k)}</a>' for i,k in enumerate(sections))
body = ''.join(f'<h2 id="s{i}">{E(k)}</h2><div class="g">{"".join(v)}</div>' for i,(k,v) in enumerate(sections.items()))
logo = (R/'02_IDENTIDAD_CORPORATIVA/logo/svg/horizontal-inverso.svg').read_text()
(OUT/'centro-de-control.html').write_text(f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Nodavecta · Centro de control</title><style>
body{{margin:0;background:{C['papel']};color:{C['tinta']};font:15px/1.55 Inter,system-ui,sans-serif}}header{{background:{C['tinta']};color:{C['papel']};padding:28px 5vw}}header svg{{width:220px;height:auto}}
nav{{position:sticky;top:0;background:{C['tinta']};padding:10px 5vw;display:flex;gap:18px;flex-wrap:wrap}}nav a{{color:{C['papel']};text-decoration:none;font-weight:600}}
main{{padding:8px 5vw 60px}}h2{{margin:36px 0 14px;border-bottom:2px solid {C['cobalto']};padding-bottom:6px}}.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:14px;align-items:start}}
.b{{background:#fff;border-top:3px solid {C['cobalto']};padding:14px 18px}}h3{{margin:0 0 8px;font-size:16px}}h3 span{{font:500 11px monospace;color:{C['grafito']}}}ul{{margin:0;padding-left:18px;max-height:340px;overflow:auto}}
li{{margin:3px 0}}a{{color:{C['cobalto']}}}small a{{color:{C['grafito']}}}code{{background:{C['papel']};padding:1px 5px}}.vacio{{color:{C['senal_texto']}}}#q{{width:min(420px,90vw);margin-top:14px;padding:10px 12px;border:0;font:inherit}}</style></head>
<body><header>{logo}<p>Centro de control · todo el proyecto desde un archivo</p><input id="q" placeholder="Filtrar archivos…" aria-label="Filtrar archivos"></header><nav>{nav}</nav><main>{body}</main>
<script>q.oninput=()=>{{const v=q.value.toLowerCase();document.querySelectorAll('li').forEach(l=>l.hidden=!l.textContent.toLowerCase().includes(v))}}</script></body></html>''')
print('centro-de-control.html generado')

# Índice para el móvil: se abre en GitHub y cada enlace lleva a un PDF u hoja del repositorio.
def indice_movil():
    from pathlib import Path
    from urllib.parse import quote
    raiz = Path(__file__).resolve().parents[1]
    def titulo(p): return p.stem.replace('-', ' ').replace('_', ' ').capitalize()
    def lin(rel, t=None): return f'- [{t or titulo(Path(rel))}]({quote(rel)})'
    out = ['# Nodavecta en el móvil', '', 'Toca un enlace. Toca una sección para desplegarla.', '', '## Empieza por aquí', '',
           lin('00_EMPIEZA_AQUI/EMPIEZA_AQUI.pdf', 'Qué hacer para lanzar'), lin('17_CONTROL_DE_CALIDAD/auditoria-integral.pdf', 'Auditoría y notas'),
           lin('00_EMPIEZA_AQUI/INFORME_EJECUTIVO.pdf', 'Informe ejecutivo'), lin('PENDING_EXTERNAL_ACTIONS.md', 'Acciones pendientes'), '']
    for d in sorted(p for p in raiz.iterdir() if p.is_dir() and p.name[:2].isdigit() and p.name[:2] not in ('00', '18')):
        fs = sorted(f for f in d.rglob('*') if f.suffix in ('.pdf', '.xlsx', '.mp4') and 'fuentes' not in f.parts and 'datos' not in f.parts and '06_LABORATORIO' != d.name)
        if not fs: continue
        out += ['<details>', f'<summary><b>{d.name[3:].replace("_", " ").capitalize()}</b> ({len(fs)})</summary>', '']
        out += [lin(f.relative_to(raiz).as_posix()) for f in fs] + ['', '</details>', '']
    (raiz / 'INDICE_MOVIL.md').write_text('\n'.join(out), encoding='utf-8')
    print('INDICE_MOVIL.md generado')


indice_movil()
