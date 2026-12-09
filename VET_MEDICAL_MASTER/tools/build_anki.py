"""Genera 10_ANKI/flashcards.tsv y 10_ANKI/mazo.apkg (genanki) desde content/data/topic_*.json."""
import json, os, glob, re, html, hashlib
import genanki
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '10_ANKI'); os.makedirs(OUT, exist_ok=True)
TEM = json.load(open(os.path.join(ROOT, 'content/data/temario.json')))
BN = {b['id']: b['nombre'].split('—')[0].strip().replace(' ', '_') for b in TEM['bloques']}
BLK = {t['id']: b['id'] for b in TEM['bloques'] for t in b['temas']}
CSS = '.card{font-family:Inter,Arial;font-size:20px;text-align:center;color:#1B2330;background:#fff}.cloze{font-weight:bold;color:#1E63A8}.tag{font-size:12px;color:#6B7280}'
basic = genanki.Model(1607392319, 'VMM Básica', fields=[{'name': 'Frente'}, {'name': 'Reverso'}, {'name': 'Tema'}],
    templates=[{'name': 'Tarjeta', 'qfmt': '{{Frente}}<div class="tag">{{Tema}}</div>', 'afmt': '{{FrontSide}}<hr id="answer">{{Reverso}}'}], css=CSS)
cloze = genanki.Model(998877661, 'VMM Cloze', model_type=genanki.Model.CLOZE, fields=[{'name': 'Texto'}, {'name': 'Extra'}, {'name': 'Tema'}],
    templates=[{'name': 'Cloze', 'qfmt': '{{cloze:Texto}}<div class="tag">{{Tema}}</div>', 'afmt': '{{cloze:Texto}}<br>{{Extra}}'}], css=CSS)
root = genanki.Deck(2059400110, 'VET MEDICAL MASTER — Médica II USC')
decks = {}; rows = []; n = 0
for f in sorted(glob.glob(os.path.join(ROOT, 'content/data/topic_*.json'))):
    try: d = json.load(open(f))
    except Exception: continue
    tid = d['topic']; b = BLK.get(tid, 'X')
    name = f"VET MEDICAL MASTER — Médica II USC::{BN.get(b, b)}::{tid} {d.get('title','')[:60]}"
    deck = decks.setdefault(tid, genanki.Deck(int(hashlib.md5(name.encode()).hexdigest()[:8], 16), name))
    for c in d.get('flashcards', []):
        tags = [re.sub(r'\s+', '_', t) for t in (c.get('tags') or [])] + [tid, 'bloque_' + b, 'tipo_' + (c.get('type') or 'basic')]
        guid = genanki.guid_for(c['id'])
        front = html.escape(c['front']).replace('\n', '<br>'); back = html.escape(c.get('back', '')).replace('\n', '<br>')
        if '{{c' in c['front']:
            deck.add_note(genanki.Note(model=cloze, fields=[front, back, tid], tags=tags, guid=guid))
        else:
            deck.add_note(genanki.Note(model=basic, fields=[front, back, tid], tags=tags, guid=guid))
        rows.append([c['id'], c['front'].replace('\t', ' ').replace('\n', '<br>'), c.get('back', '').replace('\t', ' ').replace('\n', '<br>'), ' '.join(tags)]); n += 1
genanki.Package([root] + list(decks.values())).write_to_file(os.path.join(OUT, 'mazo.apkg'))
with open(os.path.join(OUT, 'flashcards.tsv'), 'w') as fh:
    fh.write('#separator:tab\n#html:true\n#columns:id\tFrente\tReverso\tEtiquetas\n#tags column:4\n')
    for r in rows: fh.write('\t'.join(r) + '\n')
open(os.path.join(OUT, 'INSTRUCCIONES_IMPORTACION.md'), 'w').write(f"""# Importar en Anki
**Opción recomendada:** doble clic en `mazo.apkg` (o Archivo → Importar). Crea el mazo «VET MEDICAL MASTER — Médica II USC» con un submazo por bloque y tema. Tarjetas: {n}.
- Las tarjetas *cloze* (huecos) usan el tipo de nota «VMM Cloze»; el resto «VMM Básica».
- Etiquetas: tema (p. ej. `R03`), `bloque_X`, `tipo_…`, prioridad (`S`, `A`…). Para estudiar solo lo prioritario: Buscar `tag:S`.
- Reimportar una versión nueva actualiza las tarjetas (GUID estable) sin perder tu progreso.

**Alternativa TSV:** Archivo → Importar → `flashcards.tsv` (separador tabulador, HTML activado; columna 4 = etiquetas). Las cloze deben importarse con el tipo de nota «Cloze».
""")
print('Anki:', n, 'tarjetas')
