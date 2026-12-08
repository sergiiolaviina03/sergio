# Especificación de autoría — VET MEDICAL MASTER (Clínica Médica Veterinaria II, USC)

Lee este archivo entero antes de escribir. Todo el contenido se escribe en **español de España**, nivel 5º de Veterinaria.

## Contexto verificado
- Temario oficial: `content/data/temario.json` (guía docente USC 2025/26; la de 2026/27 no está publicada).
- Examen (guía 2025/26): test de **respuesta única**, +1 / −0,5, bloques que se aprueban por separado; + **10 preguntas cortas de razonamiento clínico**.
- Preguntas históricas de tu tema: `content/historico/topic_<ID>.md`. Proceden de dos recopilatorios de Wuolah (autoría anónima). `[MARCADA]` = respuesta que marcó el/la estudiante que lo publicó, NO es solucionario oficial. Las notas `[nota alumno: …]` son del estudiante. Muchas preguntas de evaluación continua tienen varias correctas.
- Estas preguntas son tu mejor pista del **énfasis docente**: lo que se pregunta (conceptos, cifras, razas, signos, pruebas, fármacos) DEBE estar explicado en el capítulo. Si una pregunta histórica sugiere un concepto, cúbrelo aunque no lo consideres central.

## Reglas académicas (obligatorias)
1. No inventes datos, cifras, referencias ni dosis. Si incluyes una dosis, debe ser estándar y verificable (especie, vía, frecuencia, unidades) y citar la fuente (p. ej. «consenso ACVIM 2019 DVM»). Si dudas, no pongas dosis: pon el fármaco y el mecanismo.
2. No mezcles especies sin decirlo. Medicina humana solo como analogía explícita.
3. Cuando la respuesta marcada por el estudiante o el enfoque docente difiera de la evidencia actual (ACVIM, IRIS, WSAVA, ISCAID, etc.), explícalo en una caja `.box.discrepancy` con: «Lo que se espera en el examen» vs «Evidencia actual». No cambies en silencio lo que se espera en el examen.
4. Explica SIEMPRE el porqué: cada signo, alteración analítica y tratamiento con su mecanismo (qué ocurre → por qué → qué provoca → cómo se ve → cómo se detecta → cómo se diferencia → cómo se trata).
5. Las fuentes estudiantiles sirven para el énfasis; la exactitud se contrasta con bibliografía (Nelson & Couto 6ª ed., Ettinger 8ª ed., Smith Large Animal IM 6ª ed., Constable Veterinary Medicine 11ª ed., Divers & Peek Rebhun's 3ª ed., MSD Vet Manual, consensos ACVIM/ISCAID/etc.). Cita la fuente en `ref` de forma realista y comprobable (libro + capítulo/tema o consenso + año). Nunca inventes DOI ni páginas.

## Entregables por tema (escríbelos tú con la herramienta Write; rutas exactas)
### 1) `content/chapters/<ID>.html` — fragmento HTML (sin `<html>`, `<head>` ni `<style>`; sin scripts)
Usa SOLO las clases de `content/design/vmm.css`. Estructura:
```html
<section class="chapter" id="<ID>" data-block="<letra del bloque: D|R|E|P|C>">
 <header class="ch-head"><div class="ch-kicker">Bloque … · Tema <ID></div><h1>Título</h1>
  <div class="ch-meta"><span>Prioridad: S|A|B|C|D</span><span>Especies: …</span><span>Preguntas históricas: N</span></div></header>

 <section class="level l1"><span class="level-tag">Nivel 1 · Supervivencia</span> … (repaso en 5 min: definiciones, ideas clave, signos, dx clave, tto esencial, preguntas típicas, esquema)</section>
 <section class="level l2"><span class="level-tag">Nivel 2 · Dominio del examen</span> … (versión principal, ver estructura por enfermedad)</section>
 <section class="level l3"><span class="level-tag">Nivel 3 · Comprensión profunda</span> … (mecanismos difíciles, fisiopatología fina, farmacología, razonamiento)</section>
 <section class="level cierre"> <h2>Cierre del tema</h2> … </section>
</section>
```
En el **Nivel 2**, para cada enfermedad (adapta si es un tema de "aproximación al paciente con X"):
`<h2 id="<ID>-slug">Enfermedad</h2>` →
9.1 Ficha `<dl class="ficha"><dt>Especie</dt><dd>…</dd><dt>Localización</dt>…<dt>Definición</dt>…<dt>Relevancia examen</dt><dd><span class="tier S">S</span> motivo</dd><dt>Gravedad</dt>…<dt>Concepto imprescindible</dt>…</dl>`
9.2 Fisiología normal (con figura SVG) · 9.3 Etiología (causas / predisponentes / factores de riesgo / desencadenantes / complicaciones) · 9.4 Fisiopatología con `<div class="flow">` (`.step.cause` → `.step` → `.step.comp` → `.step.bad` → `.step.sign`/`.step.lab`) · 9.5 Cuadro clínico agrupado por mecanismo, destacando signos discriminantes · 9.6 Diagnóstico (anamnesis, EF, pruebas, hemato, bioquímica, imagen, específicas: qué buscamos y por qué) · 9.7 DD con `<table class="cmp">` cuya última columna es `<th class="pista">La pista que me permite distinguirlas en un examen</th>` · 9.8 Tratamiento (qué, por qué, mecanismo, indicación, contraindicaciones, monitorización, errores) · 9.9 Pronóstico.
Cajas semánticas: `<aside class="box danger|physio|treat|dx|exam|memo|extra|discrepancy"><h4>Título</h4>…</aside>`.
Evidencia histórica: `<p class="hist"><b>Visto en exámenes/evaluaciones:</b> resumen del concepto preguntado (IDs A0123, B0456)</p>`.
**Cierre del tema** (obligatorio): lo imprescindible (`.box.exam`), 5 errores frecuentes (`<ul class="errors">`), conceptos confundibles (`<div class="vs"><div>…</div><div class="vs-mid">VS</div><div>…</div></div>`), mini esquema final (`<div class="mindmap">`), post-its (`<div class="postits"><div class="postit"><h4>…</h4>…</div></div>`), 5–8 preguntas de autoevaluación (`<details class="q"><summary>Pregunta</summary><div class="ans">Respuesta razonada</div></details>`), un caso clínico breve (`<div class="case"><h4>Caso clínico <span class="sim-badge">simulado</span></h4>…</div>`).

**Figuras**: mínimo 4 por tema (más en temas S/A), SVG inline original y médicamente correcto: `<figure class="fig" id="fig-<ID>-n"><svg viewBox="0 0 W H" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="…">…</svg><figcaption><b>Figura <ID>.n.</b> Qué enseña.</figcaption></figure>`. Reglas SVG: ancho de viewBox 600–800; `font-family="Inter, sans-serif"`; texto ≥ 11 px; etiquetas claras; flechas con `<marker>` (ids únicos con prefijo del tema, p. ej. `arr-C02`); colores de la paleta: rojo #C8243A, azul #1E63A8, verde #22885A, morado #6E3AA0, naranja #D9661F, amarillo #E9B21C, gris #6B7280, tinta #1B2330. Esquemático pero anatómicamente correcto (cámaras, válvulas, dirección del flujo, compartimentos digestivos, etc.). Nada decorativo: cada figura explica algo (sano vs enfermo, flujo, presión, secuencia, algoritmo diagnóstico, ECG, ácido-base…). Comprueba que no haya textos solapados ni fuera del viewBox.

Extensión orientativa: 6.000–11.000 palabras de HTML visible por tema (más en temas S). Prefiere esquemas, tablas y figuras a párrafos largos (párrafos ≤ 5 líneas).

### 2) `content/data/topic_<ID>.json` — datos para banco, Anki, plataforma
```json
{
 "topic": "<ID>", "title": "…", "tier": "S|A|B|C|D", "tier_reason": "frecuencia histórica observada (N preguntas en los recopilatorios) + peso curricular + …",
 "subtopics": [{"id":"<ID>-slug","name":"…","tier":"S"}],
 "questions": [ {"id":"<ID>-Q001","subtopic":"<ID>-slug","species":"perro|gato|vaca|caballo|ternero|varias","difficulty":1,"competence":"etiología|fisiopatología|clínica|diagnóstico|interpretación|DD|tratamiento|pronóstico","type":"mcq|tf|case|lab|ecg|image_text|sequence|trap","stem":"…","options":["…","…","…","…"],"answer":0,"explanation":"por qué la correcta es correcta (mecanismo)","why_wrong":["por qué A…","…"],"ref":"fuente","historical":["A0123"],"priority":"S"} ],
 "short_questions": [ {"id":"<ID>-SQ01","q":"pregunta de razonamiento clínico de desarrollo corto (estilo prueba de 10 preguntas)","model_answer":"respuesta modelo de 5–10 líneas","rubric":["punto clave 1 (0,25)","…"]} ],
 "flashcards": [ {"id":"<ID>-F001","type":"basic|cloze|reasoning|sequence|dd","front":"…","back":"…","tags":["<ID>","S"]} ],
 "postits": [ {"id":"<ID>-PI01","title":"MAYÚSCULAS","body":"A → B → C (≤ 40 palabras)","tier":"S"} ],
 "glossary": [ {"term":"…","simple":"…","academic":"…","context":"…","example":"…","related":["…"]} ],
 "comparisons": [ {"title":"X vs Y","columns":["Rasgo","X","Y","La pista que me permite distinguirlas en un examen"],"rows":[["…","…","…","…"]]} ],
 "cases": [ {"id":"<ID>-CASE1","title":"…","species":"…","difficulty":2,"steps":[{"title":"Llega el paciente","text":"reseña y motivo"},{"title":"Anamnesis","text":"…"},{"title":"Datos relevantes","question":"¿Qué datos son relevantes?","options":["…"],"answer":[0,2],"explanation":"…"},{"title":"Diagnóstico diferencial","question":"…","options":["…"],"answer":[1],"explanation":"…"},{"title":"Pruebas","question":"¿Qué pides primero?","options":["…"],"answer":[0],"explanation":"…"},{"title":"Resultados","text":"analítica con unidades y rangos de referencia de la especie","lab":[["Parámetro","Valor","Unidad","Rango ref."]]},{"title":"Interpretación","question":"…","options":["…"],"answer":[2],"explanation":"…"},{"title":"Diagnóstico","question":"…","options":["…"],"answer":[0],"explanation":"por qué es más probable que las alternativas"},{"title":"Tratamiento","question":"…","options":["…"],"answer":[1],"explanation":"…"}],"take_home":"…","simulated":true} ],
 "historical_audit": [ {"id":"A0123","topic_ok":true,"suggested_topic":null,"marked_answer_ok":true,"correct_options":["c"],"comment":"breve: si discrepas, por qué y con qué fuente; si la pregunta está incompleta (imagen, emparejar), dilo"} ],
 "videos": [ {"title":"…","duration_min":6,"why":"concepto difícil","beats":["normal","alteración","…"]} ]
}
```
Cantidades por tema (ajusta al peso del tema; calidad > cantidad):
- `questions`: 35–60 (tema S ≥ 50). **Todas de respuesta única con 4 opciones** (formato del examen), salvo `tf` (2 opciones: Verdadero/Falso). Distractores plausibles basados en confusiones reales. Sin «todas son correctas»/«ninguna» salvo que tenga sentido docente. Mezcla dificultad 1/2/3 (~30/45/25 %). Incluye casos, interpretación de analíticas, secuencias fisiopatológicas, trampas. `answer` es el índice (0–3). Varía la posición de la correcta.
- `short_questions`: 5–8. `flashcards`: 35–60 (un concepto por tarjeta; cloze con sintaxis `{{c1::texto}}`). `postits`: 10–16. `glossary`: 12–25. `comparisons`: 2–5. `cases`: 3 (al menos uno difícil/ambiguo). `historical_audit`: TODAS las preguntas de `topic_<ID>.md`. `videos`: 1–3 propuestas.
- Nunca atribuyas una pregunta propia a un examen real: las tuyas solo enlazan IDs históricos en `historical` cuando evalúan el mismo concepto.

El JSON debe ser válido (compruébalo con `python3 -c "import json;json.load(open('content/data/topic_<ID>.json'))"`). Escribe el JSON en varias pasadas si es largo (p. ej. escribe con Python o en partes), pero el archivo final debe ser un único JSON válido.

## Control de calidad antes de terminar (hazlo tú)
1. Académica: exactitud, especies, unidades, coherencia con el temario. 2. Pedagógica: se entiende desde cero, se explica el porqué. 3. Visual: abre el HTML en Chromium (Playwright está instalado: `require('playwright')`), envuelto con el CSS (`content/design/vmm.css`), haz una captura de cada figura y revísala (solapamientos, textos cortados, flechas). 4. Examen: cada concepto de las preguntas históricas aparece explicado; respuestas inequívocas.
Termina con un informe breve (≤ 15 líneas): qué creaste (recuentos), discrepancias detectadas con las respuestas marcadas, dudas pendientes.
