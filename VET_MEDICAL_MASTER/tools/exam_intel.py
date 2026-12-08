"""Análisis histórico de preguntas (FASE 4–5).
Entrada: content/historico/historico_raw.json (+ auditorías de content/data/topic_*.json si existen)
Salidas: 02_INTELIGENCIA_EXAMEN/analisis_preguntas.csv, stats.json, mapas_de_calor/*.png|svg
"""
import json, re, csv, collections, difflib, os, glob, unicodedata
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '02_INTELIGENCIA_EXAMEN')
os.makedirs(os.path.join(OUT, 'mapas_de_calor'), exist_ok=True)
plt.rcParams['font.family'] = 'Inter'
INK, INK2, GRID = '#1B2330', '#5B6573', '#E5E8EC'
SEQ = ['#cce3fd', '#b6d5f8', '#9dc8f7', '#84b9f3', '#6aabf1', '#519ced', '#338ced', '#257de0', '#2370cd', '#1b64be', '#1757ac', '#0f4a96', '#0e3d7e']

tem = json.load(open(os.path.join(ROOT, 'content/data/temario.json')))
TITLES = {t['id']: t['titulo'] for b in tem['bloques'] for t in b['temas']}
BLOCK = {t['id']: b['id'] for b in tem['bloques'] for t in b['temas']}
ORDER = [t['id'] for b in tem['bloques'] for t in b['temas']]
BLOCK_NAMES = {'D': 'I Digestivo monogástricos', 'R': 'II Digestivo grandes animales', 'P': 'III Respiratorio', 'C': 'IV Cardiovascular'}
BLOCK_OF = lambda t: 'R' if BLOCK[t] == 'R' else BLOCK[t]

data = json.load(open(os.path.join(ROOT, 'content/historico/historico_raw.json')))
Q = data['questions']

# auditorías de los subagentes (si existen) → corrigen tema
audit = {}
for f in glob.glob(os.path.join(ROOT, 'content/data/topic_*.json')):
    try:
        d = json.load(open(f))
        for a in d.get('historical_audit', []):
            audit[a['id']] = a
    except Exception as e:
        print('WARN', f, e)
for q in Q:
    a = audit.get(q['id'])
    if a and a.get('suggested_topic') and a['suggested_topic'] in TITLES:
        q['topic'] = a['suggested_topic']
    q['audit'] = a

def norm(s):
    s = unicodedata.normalize('NFKD', s.lower())
    s = ''.join(c for c in s if not unicodedata.combining(c))
    return re.sub(r'[^a-z0-9 ]+', ' ', s).split()

def key(q):
    return ' '.join(norm(q['stem'])[:60])

# clusters de duplicados (mismo tema, enunciado ≥ 0.82 similar o mismas opciones)
clusters = []
for q in Q:
    k = key(q); ok = ' '.join(sorted(' '.join(norm(o['t']))[:60] for o in q['opts']))
    placed = False
    for c in clusters:
        if c['topic'] != q['topic']: continue
        r1 = difflib.SequenceMatcher(None, k, c['k']).ratio()
        r2 = difflib.SequenceMatcher(None, ok, c['ok']).ratio() if ok and c['ok'] else 0
        if r1 > 0.82 or (r1 > 0.6 and r2 > 0.75):
            c['members'].append(q['id']); q['cluster'] = c['id']; placed = True; break
    if not placed:
        cid = f"K{len(clusters)+1:03d}"
        clusters.append({'id': cid, 'topic': q['topic'], 'k': k, 'ok': ok, 'members': [q['id']]}); q['cluster'] = cid

def qtype(q):
    s = q['stem'].lower(); n_ok = sum(o['ok'] for o in q['opts'])
    if re.search(r'empareja|relaciona|asocia|completa las|indica el porcentaje|selecciona el tipo', s): return 'emparejar/completar'
    if re.search(r'imagen|imágenes|citolog[ií]a.*(imagen|muestra)', s): return 'imagen'
    if len(q['stem']) > 230 or re.search(r'se presenta|acude a consulta|llega a|años de edad|exploraci[oó]n de una vaca|á exploración|exploras', s): return 'caso clínico'
    if len(q['opts']) == 2 and re.match(r'verdader', q['opts'][0]['t'].lower().strip()): return 'verdadero/falso'
    if re.search(r'\bfals[ao]s?\b|\bno\b (es|se|considerar|ayudar|correspond)|salvo', s): return 'negativa (FALSA/NO)'
    if n_ok > 1: return 'multirrespuesta'
    return 'respuesta única'

def species(q):
    s = (q['stem'] + ' ' + ' '.join(o['t'] for o in q['opts'])).lower()
    sp = []
    for name, rx in [('perro', r'perr|canin|bóxer|boxer|labrador|yorkshire|pastor|golden|bulldog|dóberman|doberman|setter|mastín|terrier|collie|pequinés|husky|carlino'),
                     ('gato', r'gat[oa]|felin|persa|siam'), ('bovino', r'vaca|bovin|frisona|holstein|rumiante|abomaso|rumen|ruminal|retícul'),
                     ('ternero', r'terner|lactante|calostro'), ('équido', r'caball|equin|potro|yegua')]:
        if re.search(rx, s): sp.append(name)
    return '/'.join(sp) or 'general'

def competence(q):
    s = q['stem'].lower()
    for name, rx in [('tratamiento', r'trat|terap|fármac|antibi|manejo|dosis|administr|recomienda'),
                     ('diagnóstico', r'diagn|prueba|radiogr|ecogr|citolog|analít|hallazgo|electrocard|imagen|laborator|exploraci'),
                     ('etiología/epidemiología', r'etiolog|causa|raza|predispon|factor|epidemiol|frecuent'),
                     ('fisiopatología', r'fisiopat|mecanismo|activación|compensa|patogen|trastornos metab'),
                     ('clínica', r'signo|síntoma|clínic|manifestaci|cuadro')]:
        if re.search(rx, s): return name
    return 'conceptos generales'

DISEASES = [
 ('Insuficiencia cardiaca / mecanismos compensadores', r'insuficiencia card|fallo card|neurohorm|renina|natriur|frank'),
 ('Degeneración valvular mitral (DVC)', r'valvular cr|endocardiosis|\bdvc\b|degeneraci[oó]n valvular|estadio b'),
 ('Endocarditis infecciosa', r'endocarditis'),
 ('Cardiomiopatía hipertrófica felina', r'hipertr[oó]fica|\bcmh\b'),
 ('Cardiomiopatía dilatada canina', r'dilatada|\bcmd\b'),
 ('Derrame pericárdico', r'peric[aá]rd'),
 ('Congénitas (CAP, EA, EP, Fallot)', r'ductus|conducto arterioso|estenosis (sub)?a[oó]rtica|estenosis pulmonar|fallot|cong[eé]nit'),
 ('Arritmias / ECG', r'arritm|electrocardiog|fibrilaci|bloqueo'),
 ('Secreción nasal / epistaxis', r'nasal|epistaxis|rin(itis|orrea)'),
 ('Aspergilosis / criptococosis', r'aspergil|criptoc|f[uú]ngica'),
 ('Parálisis laríngea', r'par[aá]lisis lar'),
 ('Síndrome braquicefálico', r'braquic'),
 ('Colapso traqueal', r'colapso traq'),
 ('CIRDC (tos de las perreras)', r'cirdc|perreras|complejo respiratorio'),
 ('Bronquitis crónica canina', r'bronquitis cr'),
 ('Asma felina', r'asma'),
 ('Neumonía bacteriana', r'neumon[ií]a bacter|\bnb\b|neumon[ií]a por aspira'),
 ('Neumonía / bronconeumopatía eosinofílica', r'eosinof'),
 ('Edema pulmonar', r'edema pulmonar'),
 ('Derrame pleural / quilotórax / piotórax', r'derrame pleural|quilot|piot|l[ií]quido pleural'),
 ('Neumotórax', r'neumot'),
 ('Disfagia', r'disfagia'),
 ('Megaesófago / esofagitis / CE esofágico', r'esof|regurgit'),
 ('Gastritis', r'gastritis'),
 ('Úlcera gástrica (pequeños animales)', r'[uú]lcera g[aá]str'),
 ('Dilatación-vólvulo gástrico', r'dilataci[oó]n.v[oó]lvulo|dilataci[oó]n.torsi[oó]n g|\bdvg\b|v[oó]mitos improductivos'),
 ('Diarrea aguda (SDHA, parvovirus)', r'diarrea aguda|hemorr[aá]gica|parvo'),
 ('Diarrea crónica / enteropatías crónicas', r'diarrea cr[oó]nica|enteropat|\bibd\b|cobalamina'),
 ('Colitis / megacolon / estreñimiento', r'colitis|megacolon|constip|estre[ñn]'),
 ('Pancreatitis', r'pancreatitis'),
 ('Insuficiencia pancreática exocrina', r'insuficiencia pancre|\bipe\b|tli'),
 ('Diagnóstico laboratorial hepático', r'laborator.*h[eé]pat|ácidos biliares|fosfatasa|\bggt\b|\balt\b'),
 ('Encefalopatía / insuficiencia hepática', r'encefalopat|insuficiencia h[eé]p'),
 ('Shunt portosistémico', r'shunt|portosist'),
 ('Lipidosis hepática felina', r'lipidosis'),
 ('Colangitis', r'colang'),
 ('Hepatitis por cobre', r'cobre|\bcu\b'),
 ('Timpanismo / meteorismo', r'timpanismo|meteorismo'),
 ('Motilidad ruminal: rumia / eructo', r'\brumia\b|eructo'),
 ('Reticulitis / RPT', r'ret[ií]culo.?peritonitis|reticulitis|\brpt\b'),
 ('Indigestión vagal', r'vagal|rumen en l'),
 ('Indigestión simple', r'indigesti[oó]n (ruminal )?simple'),
 ('Acidosis ruminal', r'acidosis'),
 ('Alcalosis ruminal', r'alcalosis'),
 ('Desplazamiento / vólvulo de abomaso', r'desplazamiento|desprazamento|\bdai\b|\bdad\b|v[oó]lvulo de abomaso|torsi[oó]n'),
 ('Úlcera de abomaso', r'[uú]lcera(s)? de abomaso|[uú]lceras? hemorr|ás [uú]lceras|úlcera de abomaso'),
 ('Impactación de abomaso', r'impactaci[oó]n de abomaso'),
 ('Dilatación de ciego', r'ciego'),
 ('Diarrea neonatal del ternero', r'diarrea neonatal|diarreas? en terneros|criptosporid|halofuginona|calostro|enrofloxacina'),
 ('Ruminal drinking', r'ruminal drinking'),
 ('Abomasitis / indigestión de destete', r'abomasitis|destete'),
 ('Cólico equino', r'c[oó]lico'),
]

rows = []
for q in Q:
    txt = q['stem'] + ' ' + ' '.join(o['t'] for o in q['opts'])
    dis = [n for n, rx in DISEASES if re.search(rx, txt, re.I)]
    a = q.get('audit') or {}
    rows.append({'id': q['id'], 'fuente': 'A (recopilatorio exámenes+evaluaciones, Wuolah)' if q['src'] == 'A' else 'B (Evaluaciones.pdf, Wuolah)',
        'pagina': q['page'], 'num_en_doc': q['num'], 'bloque': BLOCK_NAMES[BLOCK_OF(q['topic'])] if q['topic'] else '',
        'tema': q['topic'] or '', 'tema_titulo': TITLES.get(q['topic'], ''), 'enfermedades': '; '.join(dis),
        'especie': species(q), 'tipo': qtype(q), 'competencia': competence(q), 'n_opciones': len(q['opts']),
        'marcadas_por_autor': ','.join(o['k'] for o in q['opts'] if o['ok']), 'cluster_duplicados': q['cluster'],
        'auditoria_marcada_ok': '' if not a else a.get('marked_answer_ok'), 'auditoria_correctas': '' if not a else ','.join(a.get('correct_options') or []),
        'auditoria_comentario': '' if not a else a.get('comment', ''), 'enunciado': q['stem']})
with open(os.path.join(OUT, 'analisis_preguntas.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

# ---------- estadística ----------
by_topic = collections.Counter(q['topic'] for q in Q)
uniq_topic = collections.Counter(c['topic'] for c in clusters)
src_topic = collections.Counter((q['topic'], q['src']) for q in Q)
dup_multi = [c for c in clusters if len(c['members']) > 1]
types = collections.Counter(r['tipo'] for r in rows)
comp = collections.Counter(r['competencia'] for r in rows)
dis_cnt = collections.Counter(); dis_uniq = collections.defaultdict(set)
for r in rows:
    for d in [x for x in r['enfermedades'].split('; ') if x]:
        dis_cnt[d] += 1; dis_uniq[d].add(r['cluster_duplicados'])
blocks = collections.Counter(BLOCK_OF(q['topic']) for q in Q if q['topic'])
blocks_u = collections.Counter(BLOCK_OF(c['topic']) for c in clusters if c['topic'])

# ranking S–D por tema: cuota de conceptos únicos dentro de su bloque + peso curricular
tier = {}
for t in ORDER:
    b = BLOCK_OF(t); share = uniq_topic[t] / max(1, blocks_u[b]); n = uniq_topic[t]
    if n >= 25 or share >= 0.24: tier[t] = 'S'
    elif n >= 17 or share >= 0.16: tier[t] = 'A'
    elif n >= 10: tier[t] = 'B'
    elif n >= 5: tier[t] = 'C'
    else: tier[t] = 'D'
stats = {'total_items': len(Q), 'items_A': sum(q['src'] == 'A' for q in Q), 'items_B': sum(q['src'] == 'B' for q in Q),
         'conceptos_unicos': len(clusters), 'clusters_repetidos': len(dup_multi),
         'por_tema': {t: {'items': by_topic[t], 'unicos': uniq_topic[t], 'A': src_topic[(t, 'A')], 'B': src_topic[(t, 'B')], 'tier_evidencia': tier[t], 'titulo': TITLES[t]} for t in ORDER},
         'por_bloque': {BLOCK_NAMES[b]: {'items': blocks[b], 'unicos': blocks_u[b]} for b in ['D', 'R', 'P', 'C']},
         'tipos': dict(types), 'competencias': dict(comp),
         'enfermedades': {d: {'items': dis_cnt[d], 'conceptos_unicos': len(dis_uniq[d])} for d, _ in DISEASES},
         'repetidas_mas_veces': sorted([{'cluster': c['id'], 'tema': c['topic'], 'n': len(c['members']), 'ids': c['members'],
                                         'enunciado': next(q['stem'] for q in Q if q['id'] == c['members'][0])[:200]} for c in dup_multi], key=lambda x: -x['n'])}
json.dump(stats, open(os.path.join(OUT, 'stats.json'), 'w'), ensure_ascii=False, indent=1)

# ---------- gráficos ----------
def style(ax):
    for s in ['top', 'right']: ax.spines[s].set_visible(False)
    for s in ['left', 'bottom']: ax.spines[s].set_color(GRID)
    ax.tick_params(colors=INK2, labelsize=9); ax.xaxis.grid(True, color=GRID, lw=.8); ax.set_axisbelow(True)

# 1) conceptos únicos por tema (barras horizontales, una serie → sin leyenda, etiquetas directas)
fig, ax = plt.subplots(figsize=(9, 8.2), dpi=150)
lab = [f"{t} · {TITLES[t][:46]}{'…' if len(TITLES[t]) > 46 else ''}" for t in ORDER][::-1]
vals = [uniq_topic[t] for t in ORDER][::-1]; tot = [by_topic[t] for t in ORDER][::-1]
TIERC = {'S': '#B3122E', 'A': '#D9661F', 'B': '#C79A0B', 'C': '#4B8B6A', 'D': '#8A94A3'}
bars = ax.barh(lab, vals, color='#2370cd', height=.62)
for i, (v, t_, tid) in enumerate(zip(vals, tot, ORDER[::-1])):
    ax.text(v + .4, i, f"{v}  ({t_} ítems)", va='center', fontsize=8.5, color=INK2)
    ax.text(-0.6, i, tier[tid], va='center', ha='right', fontsize=8.5, color='white', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.25', fc=TIERC[tier[tid]], ec='none'))
ax.set_xlabel('Conceptos únicos preguntados (duplicados entre documentos fusionados)', color=INK2, fontsize=9)
fig.suptitle('Frecuencia histórica por tema (2 recopilatorios Wuolah, 488 ítems)', x=0.02, ha='left', fontsize=12, color=INK, fontweight='bold')
style(ax); ax.yaxis.grid(False); ax.tick_params(axis='y', pad=26); ax.set_xlim(0, max(vals) * 1.45)
plt.tight_layout(); fig.savefig(os.path.join(OUT, 'mapas_de_calor/frecuencia_por_tema.png')); fig.savefig(os.path.join(OUT, 'mapas_de_calor/frecuencia_por_tema.svg')); plt.close(fig)

# 2) mapa de calor tema × tipo de pregunta
TY = ['respuesta única', 'multirrespuesta', 'negativa (FALSA/NO)', 'verdadero/falso', 'caso clínico', 'imagen', 'emparejar/completar']
M = [[sum(1 for r in rows if r['tema'] == t and r['tipo'] == ty) for ty in TY] for t in ORDER]
from matplotlib.colors import LinearSegmentedColormap
cmap = LinearSegmentedColormap.from_list('seq', ['#F4F7FB'] + SEQ[2:])
fig, ax = plt.subplots(figsize=(9, 8.4), dpi=150)
im = ax.imshow(M, cmap=cmap, aspect='auto')
ax.set_xticks(range(len(TY))); ax.set_xticklabels(TY, rotation=30, ha='right', fontsize=8.5, color=INK2)
ax.set_yticks(range(len(ORDER))); ax.set_yticklabels([f"{t} {TITLES[t][:40]}" for t in ORDER], fontsize=8, color=INK2)
mx = max(max(r) for r in M)
for i, r in enumerate(M):
    for j, v in enumerate(r):
        if v: ax.text(j, i, v, ha='center', va='center', fontsize=8, color='white' if v > mx * .55 else INK)
fig.suptitle('Mapa de calor: tema × tipo de pregunta (ítems)', x=0.02, ha='left', fontsize=12, color=INK, fontweight='bold')
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks([x - .5 for x in range(1, len(TY))], minor=True); ax.set_yticks([y - .5 for y in range(1, len(ORDER))], minor=True)
ax.grid(which='minor', color='white', lw=2); ax.tick_params(which='minor', length=0)
cb = fig.colorbar(im, ax=ax, fraction=.03); cb.outline.set_visible(False); cb.ax.tick_params(labelsize=8, colors=INK2)
plt.tight_layout(); fig.savefig(os.path.join(OUT, 'mapas_de_calor/tema_x_tipo.png')); fig.savefig(os.path.join(OUT, 'mapas_de_calor/tema_x_tipo.svg')); plt.close(fig)

# 3) enfermedades más preguntadas (top 30, conceptos únicos)
top = sorted(DISEASES, key=lambda d: -len(dis_uniq[d[0]]))[:30]
fig, ax = plt.subplots(figsize=(9, 8.4), dpi=150)
names = [d[0] for d in top][::-1]; v = [len(dis_uniq[n]) for n in names]
ax.barh(names, v, color='#D9661F', height=.62)
for i, x in enumerate(v): ax.text(x + .3, i, str(x), va='center', fontsize=8.5, color=INK2)
fig.suptitle('Enfermedades/conceptos más preguntados (preguntas únicas, top 30)', x=0.02, ha='left', fontsize=12, color=INK, fontweight='bold')
ax.set_xlabel('Nº de preguntas únicas que los mencionan (una pregunta puede mencionar varios)', fontsize=9, color=INK2)
style(ax); ax.yaxis.grid(False); ax.tick_params(axis='y', labelsize=8.5)
plt.tight_layout(); fig.savefig(os.path.join(OUT, 'mapas_de_calor/enfermedades_top30.png')); fig.savefig(os.path.join(OUT, 'mapas_de_calor/enfermedades_top30.svg')); plt.close(fig)

# 4) competencia evaluada × bloque
CO = ['etiología/epidemiología', 'fisiopatología', 'clínica', 'diagnóstico', 'tratamiento', 'conceptos generales']
BL = ['D', 'R', 'P', 'C']
M2 = [[sum(1 for r in rows if r['competencia'] == c and r['tema'] and BLOCK_OF(r['tema']) == b) for c in CO] for b in BL]
fig, ax = plt.subplots(figsize=(9, 3.6), dpi=150)
im = ax.imshow(M2, cmap=cmap, aspect='auto')
ax.set_xticks(range(len(CO))); ax.set_xticklabels(CO, fontsize=9, color=INK2)
ax.set_yticks(range(len(BL))); ax.set_yticklabels([BLOCK_NAMES[b] for b in BL], fontsize=9, color=INK2)
mx = max(max(r) for r in M2)
for i, r in enumerate(M2):
    for j, x in enumerate(r): ax.text(j, i, x, ha='center', va='center', fontsize=9, color='white' if x > mx * .55 else INK)
for s in ax.spines.values(): s.set_visible(False)
fig.suptitle('Qué se evalúa en cada bloque (ítems; clasificación automática por enunciado)', x=0.02, ha='left', fontsize=11, color=INK, fontweight='bold')
plt.tight_layout(); fig.savefig(os.path.join(OUT, 'mapas_de_calor/competencia_x_bloque.png')); fig.savefig(os.path.join(OUT, 'mapas_de_calor/competencia_x_bloque.svg')); plt.close(fig)

json.dump({q['id']: q['cluster'] for q in Q}, open(os.path.join(ROOT, 'content/historico/clusters.json'), 'w'))
print(json.dumps({k: stats[k] for k in ['total_items', 'conceptos_unicos', 'clusters_repetidos', 'por_bloque', 'tipos']}, ensure_ascii=False, indent=1))
print({t: (stats['por_tema'][t]['unicos'], tier[t]) for t in ORDER})
