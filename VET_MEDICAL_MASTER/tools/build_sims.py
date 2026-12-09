"""Genera simulacros (content/data/simulacros.json) y sus PDF: examen limpio, solucionario, hoja de respuestas.
Formato PROVISIONAL (guía 2025/26): respuesta única, +1/−0,5, aprobado por bloques; 60 preguntas (15/bloque), 90 min.
Uso: python3 tools/build_sims.py [--no-pdf]"""
import json, os, sys, random, glob, html
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = lambda *p: os.path.join(ROOT, 'content', *p)
E = html.escape
random.seed(2027)
TEM = json.load(open(C('data', 'temario.json')))
BLK = {t['id']: ('R' if b['id'] == 'R' else b['id']) for b in TEM['bloques'] for t in b['temas']}
BN = {'D': 'Bloque I · Digestivo monogástricos', 'R': 'Bloque II · Digestivo grandes animales', 'P': 'Bloque III · Respiratorio', 'C': 'Bloque IV · Cardiovascular'}
Q = []
for f in sorted(glob.glob(C('data', 'topic_*.json'))):
    try: d = json.load(open(f))
    except Exception: continue
    for q in d.get('questions', []):
        if len(q.get('options', [])) >= 2 and isinstance(q.get('answer'), int):
            q['topic'] = d['topic']; q['tier'] = q.get('priority') or d.get('tier', 'C'); Q.append(q)
use = {q['id']: 0 for q in Q}
W = {'S': 5, 'A': 4, 'B': 3, 'C': 2, 'D': 1}

def pick(pool, n, weight=lambda q: 1):
    pool = [q for q in pool]; out = []
    while pool and len(out) < n:
        m = min(use[q['id']] for q in pool); cand = [q for q in pool if use[q['id']] == m]
        q = random.choices(cand, weights=[weight(x) for x in cand])[0]
        out.append(q); pool.remove(q); use[q['id']] += 1
    return out

def per_block(n_each, filt=lambda q: True, weight=lambda q: W.get(q['tier'], 2)):
    out = []
    for b in 'DRPC': out += pick([q for q in Q if BLK[q['topic']] == b and filt(q)], n_each, weight)
    return out

sims = []
def add(sid, name, kind, qs, minutes, desc):
    if len(qs) < 10: print('SKIP', sid, len(qs)); return
    sims.append({'id': sid, 'name': name, 'kind': kind, 'qids': [q['id'] for q in qs], 'minutes': minutes, 'description': desc, 'pdf': f'../../08_SIMULACROS/examenes/{sid}.pdf'})

if Q:
    for i in range(3): add(f'diag{i+1}', f'Diagnóstico inicial {i+1}', '1 · Diagnóstico inicial', per_block(10, lambda q: q.get('difficulty', 2) <= 2), 60, '40 preguntas fáciles-medias (10/bloque) para medir el punto de partida')
    for i in range(5): add(f'med{i+1}', f'Intermedio {i+1}', '2 · Dificultad intermedia', per_block(15, lambda q: q.get('difficulty', 2) == 2), 90, '60 preguntas (15/bloque), dificultad media')
    for i in range(5): add(f'alto{i+1}', f'Alto {i+1}', '3 · Dificultad alta', per_block(15, lambda q: q.get('difficulty', 2) >= 2, lambda q: 3 if q.get('difficulty') == 3 else 1), 90, '60 preguntas (15/bloque), predominio difíciles')
    for i in range(5): add(f'final{i+1}', f'Final estilo histórico {i+1}', '4 · Finales (estilo histórico)', per_block(15, lambda q: True, lambda q: W.get(q['tier'], 2) * (2 if q.get('historical') else 1)), 90, '60 preguntas ponderadas por prioridad histórica y conceptos ya preguntados')
    for b in 'DRPC': add(f'bloque_{b}', f'Simulacro {BN[b]}', '5 · Por bloques', pick([q for q in Q if BLK[q['topic']] == b], 30, lambda q: W.get(q['tier'], 2)), 45, f'30 preguntas solo del {BN[b]}')
    add('trampas', 'Simulacro de preguntas trampa', '6 · Específicos', pick([q for q in Q if q.get('type') == 'trap'], 40), 60, 'Confusiones frecuentes')
    add('casos', 'Simulacro de casos clínicos e interpretación', '6 · Específicos', pick([q for q in Q if q.get('type') in ('case', 'lab', 'ecg')], 40), 75, 'Casos, analíticas y ECG')
    add('extremo', 'Examen final extremadamente exigente', '7 · Final exigente', per_block(20, lambda q: q.get('difficulty', 2) == 3 or q['tier'] == 'S', lambda q: 3 if q.get('difficulty') == 3 else 1), 120, '80 preguntas difíciles/prioridad S (20/bloque)')
json.dump(sims, open(C('data', 'simulacros.json'), 'w'), ensure_ascii=False, indent=1)
print(len(Q), 'preguntas disponibles;', len(sims), 'simulacros')

if '--no-pdf' not in sys.argv and sims:
    import build_pdf as bp
    QI = {q['id']: q for q in Q}; L = 'ABCD'
    for s in sims:
        qs = [QI[i] for i in s['qids']]
        head = f"<h1>{E(s['name'])}</h1><p class='note'>Formato provisional: {len(qs)} preguntas de respuesta única · {s['minutes']} min · acierto +1, error −0,50, blanco 0 · aprobado: ≥50% de la puntuación y ≥50% de aciertos en cada bloque.</p>"
        exam = head + ''.join(f"<div style='break-inside:avoid;margin:8px 0'><b>{n+1}.</b> {E(q['stem'])}<ol type='A' style='margin-top:3px'>" + ''.join(f"<li>{E(o)}</li>" for o in q['options']) + "</ol></div>" for n, q in enumerate(qs))
        bp.write_and_render(f"sim_{s['id']}", s['name'], exam, os.path.join(ROOT, '08_SIMULACROS', 'examenes', f"{s['id']}.pdf"))
        sol = head + "<table class='cmp'><tr><th>#</th><th>Resp.</th><th>Bloque</th><th>Tema</th></tr>" + ''.join(f"<tr><td>{n+1}</td><td><b>{L[q['answer']]}</b></td><td>{BLK[q['topic']]}</td><td>{q['topic']}</td></tr>" for n, q in enumerate(qs)) + "</table>" + \
            ''.join(f"<div style='break-inside:avoid;margin:10px 0;border-top:1px solid #DCE1E8;padding-top:6px'><b>{n+1}. ({q['id']})</b> {E(q['stem'])}<p><b>Correcta: {L[q['answer']]}) {E(q['options'][q['answer']])}</b></p><p>{E(q.get('explanation',''))}</p>" +
                    ("<ul>" + ''.join(f"<li>{E(w)}</li>" for w in q.get('why_wrong', [])) + "</ul>" if q.get('why_wrong') else '') + f"<p class='note'>{E(q.get('ref',''))}</p></div>" for n, q in enumerate(qs))
        bp.write_and_render(f"sol_{s['id']}", 'Solucionario ' + s['name'], sol, os.path.join(ROOT, '08_SIMULACROS', 'solucionarios', f"{s['id']}_solucionario.pdf"))
        sheet = head + "<p>Nombre: ________________________ Fecha: __________</p><table class='cmp'><tr><th>#</th><th>A</th><th>B</th><th>C</th><th>D</th><th>#</th><th>A</th><th>B</th><th>C</th><th>D</th></tr>"
        half = (len(qs) + 1) // 2
        for r in range(half):
            cells = []
            for n in (r, r + half):
                cells.append(f"<td><b>{n+1}</b></td>" + "<td>○</td>" * 4 if n < len(qs) else "<td></td>" * 5)
            sheet += '<tr>' + ''.join(cells) + '</tr>'
        sheet += "</table><p>Aciertos: ____ Errores: ____ × 0,5 = ____ Blancos: ____ → Puntuación: ____ / " + str(len(qs)) + " → Nota: ____ /10</p><p>Por bloque (≥50% de aciertos cada uno): I ____ II ____ III ____ IV ____</p>"
        bp.write_and_render(f"hoja_{s['id']}", 'Hoja de respuestas', sheet, os.path.join(ROOT, '08_SIMULACROS', 'hojas_de_respuesta', f"{s['id']}_hoja.pdf"))
