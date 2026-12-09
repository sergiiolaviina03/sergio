"""Regenera todos los entregables desde content/.  Uso: python3 tools/build_all.py [--fast]  (--fast: sin PDFs)"""
import os, sys, json, glob, csv, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = os.path.join(ROOT, 'tools')
run = lambda *a: subprocess.run([sys.executable, *a], check=True, cwd=ROOT)

# banco de preguntas
B = os.path.join(ROOT, '07_BANCO_DE_PREGUNTAS'); os.makedirs(os.path.join(B, 'preguntas_por_temas'), exist_ok=True)
allq = []
for f in sorted(glob.glob(os.path.join(ROOT, 'content/data/topic_*.json'))):
    try: d = json.load(open(f))
    except Exception as e: print('WARN', f, e); continue
    qs = [{**q, 'topic': d['topic'], 'origen': 'original VMM (no procede de examen real)'} for q in d.get('questions', [])]
    allq += qs; json.dump(qs, open(os.path.join(B, 'preguntas_por_temas', f"{d['topic']}.json"), 'w'), ensure_ascii=False, indent=1)
json.dump(allq, open(os.path.join(B, 'preguntas.json'), 'w'), ensure_ascii=False, indent=1)
cols = ['id', 'topic', 'subtopic', 'species', 'difficulty', 'competence', 'type', 'priority', 'stem', 'A', 'B', 'C', 'D', 'answer', 'explanation', 'ref', 'historical', 'origen']
with open(os.path.join(B, 'preguntas.csv'), 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(cols)
    for q in allq:
        o = q['options'] + [''] * (4 - len(q['options']))
        w.writerow([q.get('id'), q['topic'], q.get('subtopic'), q.get('species'), q.get('difficulty'), q.get('competence'), q.get('type'), q.get('priority'), q['stem'], *o[:4], 'ABCD'[q['answer']], q.get('explanation'), q.get('ref'), ';'.join(q.get('historical') or []), q['origen']])
print('Banco:', len(allq), 'preguntas')

run(os.path.join(T, 'exam_intel.py'))
run(os.path.join(T, 'build_sims.py'), *(['--no-pdf'] if '--fast' in sys.argv else []))
run(os.path.join(T, 'build_anki.py'))
run(os.path.join(T, 'build_web.py'))
if '--fast' not in sys.argv:
    run(os.path.join(T, 'build_pdf.py'), 'all')
