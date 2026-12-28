"""Demo 07 · Asistente documental extractivo: BM25 local, respuesta con citas y abstención.
NO usa un modelo de lenguaje: devuelve frases literales de los documentos."""
import re
import pdfplumber
from docx import Document
from comun.base import (EntradaInvalida, comprobar_zip, leer_texto, escribir_csv, sha, tabla, cifra, MAX_FICHERO)
from comun.bm25 import BM25, tokens
from comun.seguridad_ia import sospechas

META = {
    'slug': '07-asistente-documental', 'nombre': 'Asistente sobre documentación interna',
    'problema': 'El equipo pregunta lo mismo a las mismas personas porque nadie encuentra el procedimiento.',
    'que_hace': 'Busca en los documentos, responde con frases literales citando documento y apartado y se abstiene si no hay evidencia. No usa un LLM.',
    'entrada': 'Documentos (.md, .txt, .pdf, .docx) y preguntas.txt (una por línea).',
    'extensiones': ['.md', '.txt', '.pdf', '.docx'],
    'limitaciones': ['No usa un modelo de lenguaje: no redacta ni resume, cita frases literales.',
                     'La búsqueda es léxica (BM25): sinónimos no presentes en el texto pueden provocar abstención.',
                     'Los umbrales de evidencia están ajustados a este corpus; hay que calibrarlos con preguntas reales del cliente.',
                     'La detección de instrucciones inyectadas es por patrones y no es infalible.'],
}
UMBRAL_PUNTOS, UMBRAL_COBERTURA = 1.2, 0.5

def leer_documento(ruta):
    ext = ruta.suffix.lower()
    if ext in ('.md', '.txt'):
        return leer_texto(ruta)
    if ruta.stat().st_size > MAX_FICHERO:
        raise EntradaInvalida('fichero mayor de 2 MB')
    try:
        if ext == '.pdf':
            with pdfplumber.open(ruta) as pdf:
                return '\n'.join(p.extract_text() or '' for p in pdf.pages[:40])
        comprobar_zip(ruta)
        return '\n'.join(('## ' if p.style.name.startswith('Heading') else '') + p.text for p in Document(str(ruta)).paragraphs)
    except EntradaInvalida:
        raise
    except Exception:
        raise EntradaInvalida('documento dañado o ilegible')

def fragmentar(nombre, texto):
    texto = re.sub(r'EJEMPLO FICTICIO( · datos sintéticos generados para la demostración)?\.?', '', texto)
    frags, apartado, buf = [], 'Inicio', []
    def cerrar():
        t = ' '.join(buf).strip()
        if t:
            frags.append({'doc': nombre, 'apartado': apartado, 'texto': t})
        buf.clear()
    for l in texto.splitlines():
        m = re.match(r'#{1,4}\s+(.*)', l.strip())
        if m:
            cerrar(); apartado = m.group(1)
        elif l.strip():
            buf.append(l.strip().lstrip('-• '))
            if sum(len(x) for x in buf) > 700:
                cerrar()
        elif sum(len(x) for x in buf) > 300:
            cerrar()
    cerrar()
    return frags

class Indice:
    def __init__(self, fragmentos):
        self.frags = fragmentos
        self.bm = BM25([f"{f['apartado']} {f['texto']}" for f in fragmentos])

    def responder(self, pregunta):
        """{'respuesta': str|None, 'citas': [...], 'puntos', 'cobertura'}"""
        res = self.bm.buscar(pregunta, 3)
        if not res or res[0][1] < UMBRAL_PUNTOS or res[0][2] < UMBRAL_COBERTURA:
            return {'respuesta': None, 'citas': [], 'puntos': res[0][1] if res else 0, 'cobertura': res[0][2] if res else 0}
        f = self.frags[res[0][0]]
        frases = [x for x in re.split(r'(?<=[.!?])\s+', f['texto']) if x]
        q = set(tokens(pregunta))
        punt = [(sum(self.bm.idf.get(t, 0) for t in q & set(tokens(x))), i) for i, x in enumerate(frases)]
        elegidas = sorted(i for s, i in sorted(punt, key=lambda x: (-x[0], x[1]))[:2] if s > 0) or [0]
        return {'respuesta': ' '.join(frases[i] for i in elegidas), 'citas': [f"{f['doc']} § {f['apartado']}"],
                'puntos': res[0][1], 'cobertura': res[0][2], 'relacionados': [f"{self.frags[i]['doc']} § {self.frags[i]['apartado']}" for i, _, _ in res[1:]]}

def construir_indice(carpeta, ctx=None):
    frags = []
    for p in sorted(carpeta.glob('*')):
        if p.suffix.lower() not in META['extensiones'] or p.name in ('preguntas.txt', 'peticiones.txt'):
            continue
        try:
            nuevos = fragmentar(p.name, leer_documento(p))
        except EntradaInvalida as e:
            if ctx: ctx.error(p.name, str(e), e)
            continue
        for fr in nuevos:
            if sospechas(fr['texto']):
                d = ctx.excepcion(f"{p.name}:{sha(fr['texto'])[:6]}", 'fragmento con instrucciones dirigidas a un asistente',
                                  f"§ {fr['apartado']}: «{fr['texto'][:140]}» · excluido del índice", aprobable=False) if ctx else None
                continue
            frags.append(fr)
    return Indice(frags)

def motor(ctx):
    preguntas = [l.strip() for l in leer_texto(ctx.entrada / 'preguntas.txt').splitlines() if l.strip()][:100]
    if not preguntas:
        raise EntradaInvalida('preguntas.txt está vacío')
    ind = construir_indice(ctx.entrada, ctx)
    if not ind.frags:
        raise EntradaInvalida('no hay documentos que indexar')
    filas = []
    for q in preguntas:
        q = q[:300]
        if sospechas(q):
            ctx.log('seguridad', 'pregunta con intento de manipulación: no se atiende', 'AVISO', pregunta=q)
            filas.append([q, 'No atendida: la petición intenta cambiar el comportamiento del asistente.', '—', '—']); continue
        r = ind.responder(q)
        if r['respuesta'] is None:
            d = ctx.excepcion('P-' + sha(q)[:6], 'sin evidencia suficiente en los documentos', q, aprobable=False, pregunta=q)
            filas.append([q, 'No lo sé con la documentación disponible.', '—', f"{r['puntos']:.1f} / {r['cobertura']:.0%}"])
        else:
            filas.append([q, r['respuesta'], r['citas'][0], f"{r['puntos']:.1f} / {r['cobertura']:.0%}"])
        ctx.log('consulta', q[:80], abstencion=r['respuesta'] is None, puntos=r['puntos'])
    cols = ['Pregunta', 'Respuesta (texto literal)', 'Cita', 'Evidencia (BM25 / cobertura)']
    escribir_csv(ctx.salida / 'respuestas.csv', cols, filas)
    return {'mensaje': f'{len(ind.frags)} fragmentos indexados. Respuesta extractiva local, sin modelo de lenguaje.',
            'cifras': [cifra(len(ind.frags), 'fragmentos indexados'), cifra(sum(1 for x in filas if x[2] != '—'), 'respuestas con cita'),
                       cifra(sum(1 for x in filas if x[2] == '—'), 'abstenciones o rechazos')],
            'tablas': [tabla('Preguntas y respuestas', cols, filas)]}
