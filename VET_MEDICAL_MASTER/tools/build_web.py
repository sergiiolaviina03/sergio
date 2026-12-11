"""Genera 13_PLATAFORMA_WEB/datos/data.js desde content/ (+ copia CSS e imágenes).
Uso: python3 tools/build_web.py"""
import json, os, glob, shutil, datetime, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, '13_PLATAFORMA_WEB')
DAT = os.path.join(WEB, 'datos'); os.makedirs(os.path.join(DAT, 'img'), exist_ok=True)
C = lambda *p: os.path.join(ROOT, 'content', *p)

tem = json.load(open(C('data', 'temario.json')))
stats_p = os.path.join(ROOT, '02_INTELIGENCIA_EXAMEN', 'stats.json')
stats = json.load(open(stats_p)) if os.path.exists(stats_p) else {}
hist = json.load(open(C('historico', 'historico_raw.json')))['questions']
clusters = json.load(open(C('historico', 'clusters.json'))) if os.path.exists(C('historico', 'clusters.json')) else {}
csize = {}
for k, v in clusters.items(): csize[v] = csize.get(v, 0) + 1

topics, audit, missing = [], {}, []
for b in tem['bloques']:
    for t in b['temas']:
        tid = t['id']; html_p = C('chapters', f'{tid}.html'); data_p = C('data', f'topic_{tid}.json')
        d = {}
        if os.path.exists(data_p):
            try: d = json.load(open(data_p))
            except Exception as e: print('WARN JSON inválido', tid, e)
        html = open(html_p).read() if os.path.exists(html_p) else ''
        if not html and not d: missing.append(tid); continue
        st = (stats.get('por_tema') or {}).get(tid, {})
        topics.append({'id': tid, 'title': d.get('title') or t['titulo'], 'block': 'E' if tid.startswith('E') else b['id'],
                       'tier': d.get('tier') or st.get('tier_evidencia'),
                       'tier_reason': d.get('tier_reason') or (f"Estimación: {st.get('unicos')} preguntas únicas en los recopilatorios" if st else ''),
                       'html': html, **{k: d.get(k, []) for k in ['subtopics', 'questions', 'short_questions', 'flashcards', 'postits', 'glossary', 'comparisons', 'cases', 'videos', 'multi_questions']}})
        for a in d.get('historical_audit', []): audit[a['id']] = a

def qtype(q):
    s = q['stem'].lower()
    if len(q['stem']) > 230: return 'caso clínico'
    if len(q['opts']) == 2: return 'verdadero/falso'
    return 'multirrespuesta' if sum(o['ok'] for o in q['opts']) > 1 else 'respuesta única'

H = []
for q in hist:
    a = audit.get(q['id'])
    topic = (a or {}).get('suggested_topic') or q['topic']
    H.append({'id': q['id'], 'topic': topic, 'src': q['src'], 'page': q['page'], 'num': q['num'], 'stem': q['stem'], 'type': qtype(q),
              'cluster_n': csize.get(clusters.get(q['id']), 1),
              'opts': [{'k': o['k'], 't': (o['t'].replace(o.get('red', ''), '').strip() if o.get('red') else o['t']), 'ok': o['ok'], 'note': (o.get('red') or '').strip()} for o in q['opts']],
              'audit': a})

sims = json.load(open(C('data', 'simulacros.json'))) if os.path.exists(C('data', 'simulacros.json')) else []
hard = json.load(open(C('data', 'hard_concepts.json'))) if os.path.exists(C('data', 'hard_concepts.json')) else []
videos = []
vidx_p = os.path.join(ROOT, '11_VIDEOS', 'videos_index.json')
if os.path.exists(vidx_p):
    os.makedirs(os.path.join(DAT, 'videos'), exist_ok=True)
    for tid, v in sorted(json.load(open(vidx_p)).items()):
        mp4 = os.path.join(ROOT, v['file'])
        if not os.path.exists(mp4): continue
        dst = os.path.join(DAT, 'videos', f'{tid}.mp4')
        if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(mp4): shutil.copy(mp4, dst)
        srt = open(os.path.join(ROOT, v['srt']), encoding='utf-8').read()
        open(os.path.join(DAT, 'videos', f'{tid}.vtt'), 'w', encoding='utf-8').write('WEBVTT\n\n' + re.sub(r'(\d\d:\d\d:\d\d),(\d\d\d)', r'\1.\2', srt))
        shutil.copy(os.path.join(ROOT, v['thumb']), os.path.join(DAT, 'videos', f'{tid}.jpg'))
        videos.append({'topic': tid, 'title': v['title'], 'file': f'../datos/videos/{tid}.mp4', 'vtt': f'../datos/videos/{tid}.vtt',
                       'poster': f'../datos/videos/{tid}.jpg', 'duration': f"{v['minutes']} min", 'kind': 'Vídeo explicativo'})

images = {}
cred_p = C('img', 'creditos.json')
if os.path.exists(cred_p):
    cred = json.load(open(cred_p)); parts = []
    for k, v in cred.items():
        src = C('img', f'{k}.jpg')
        if not os.path.exists(src): continue
        shutil.copy(src, os.path.join(DAT, 'img', f'{k}.jpg')); images[k] = f'../datos/img/{k}.jpg'
        parts.append(f'<a href="{v["page"]}" target="_blank" rel="noopener">{v["author"].replace("<", "&lt;")[:60]}</a> ({v["license"]}, Wikimedia Commons)')
    if parts: images['_credits'] = ' · '.join(p for k, p in zip(cred, parts) if '_' not in k or k.startswith('block'))
    for k, v in cred.items():
        m = re.match(r'^([A-Z]\d\d)_\d$', k)
        if m and k in images:
            ttl = re.sub(r'^File:|\.(jpe?g|png)$', '', v['title'], flags=re.I).replace('_', ' ')
            images.setdefault('_topic', {}).setdefault(m.group(1), []).append({'src': images[k], 'title': ttl, 'desc': v.get('desc', ''),
                'credit': f'{v["author"][:60]} · {v["license"]} · Wikimedia Commons', 'page': v['page']})

podcast = []
pidx = os.path.join(ROOT, '11_VIDEOS', 'podcast', 'podcast_index.json')
if os.path.exists(pidx):
    os.makedirs(os.path.join(DAT, 'podcast'), exist_ok=True)
    for k, v in sorted(json.load(open(pidx)).items(), key=lambda x: int(x[0])):
        src = os.path.join(ROOT, v['file'])
        if not os.path.exists(src): continue
        shutil.copy(src, os.path.join(DAT, 'podcast', os.path.basename(src)))
        tr = os.path.join(ROOT, v['transcript'])
        podcast.append({**v, 'file': '../datos/podcast/' + os.path.basename(src), 'text': open(tr, encoding='utf-8').read() if os.path.exists(tr) else ''})

imgs = []
for f in sorted(glob.glob(os.path.join(ROOT, '02_INTELIGENCIA_EXAMEN', 'mapas_de_calor', '*.png'))):
    shutil.copy(f, os.path.join(DAT, 'img', os.path.basename(f))); imgs.append('../datos/img/' + os.path.basename(f))
shutil.copy(C('design', 'vmm.css'), os.path.join(WEB, 'codigo_fuente', 'vmm.css'))

src_md = os.path.join(ROOT, '01_INVESTIGACION', 'bibliografia.md')
sources_html = ''
if os.path.exists(src_md):
    lines = open(src_md).read().splitlines(); out = []
    for l in lines:
        l = re.sub(r'\[(.+?)\]\((.+?)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', l.replace('<', '&lt;'))
        if l.startswith('## '): out.append(f'<h3>{l[3:]}</h3>')
        elif l.startswith('# '): out.append(f'<h2>{l[2:]}</h2>')
        elif l.startswith('- '): out.append(f'<li>{l[2:]}</li>')
        elif l.strip(): out.append(f'<p>{l}</p>')
    sources_html = '\n'.join(out)

pdfs = []
for title, rel in [('Libro completo VET MEDICAL MASTER', '03_LIBRO_DEFINITIVO/VET_MEDICAL_MASTER.pdf'), ('Inteligencia de examen', '02_INTELIGENCIA_EXAMEN/informe_historico.pdf'),
                   ('Atlas visual', '04_ATLAS_VISUAL/ATLAS_VISUAL.pdf'), ('Tablas comparativas', '06_TABLAS_COMPARATIVAS/TABLAS_MEDICA.pdf'),
                   ('Post-its', '05_POSTITS/POSTITS_COMPLETOS.pdf'), ('Casos clínicos', '09_CASOS_CLINICOS/CASOS_CLINICOS.pdf'),
                   ('Repaso 7 días', '12_REPASO_FINAL/REPASO_7_DIAS.pdf'), ('Repaso 48 horas', '12_REPASO_FINAL/REPASO_48_HORAS.pdf'), ('Repaso última hora', '12_REPASO_FINAL/REPASO_ULTIMA_HORA.pdf')]:
    if os.path.exists(os.path.join(ROOT, rel)): pdfs.append({'title': title, 'href': '../../' + rel})

notice = ''
if missing: notice = f"Contenido en construcción: temas aún sin capítulo — {', '.join(missing)}."
data = {'generated': datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'temario': tem, 'topics': topics, 'historical': H, 'stats': stats,
        'simulacros': sims, 'hard': hard, 'videos': videos, 'images': images, 'podcast': podcast, 'intel_images': imgs, 'sources_html': sources_html, 'pdfs': pdfs, 'notice': notice,
        'sim_notice': 'Formato provisional basado en la guía docente 2025/26 (respuesta única, +1/−0,5, aprobado por bloques). El nº de preguntas y la duración oficiales no están publicados.'}
with open(os.path.join(DAT, 'data.js'), 'w') as f:
    f.write('window.VMM_DATA = '); json.dump(data, f, ensure_ascii=False); f.write(';\n')
print(f"data.js: {len(topics)} temas, {sum(len(t['questions']) for t in topics)} preguntas, {sum(len(t['flashcards']) for t in topics)} flashcards, {len(H)} históricas; sin contenido: {missing}")
