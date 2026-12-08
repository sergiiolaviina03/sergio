# TASKS (estado al cortar la sesión 1 por límite de uso)
## Hecho
- [x] Extracción de 488 preguntas históricas con respuesta marcada (tools/extract_questions.py) → content/historico/
- [x] Clasificación por tema (tools/classify.py) e inteligencia de examen (tools/exam_intel.py) → 02_INTELIGENCIA_EXAMEN/ (CSV, stats.json, 4 gráficos)
- [x] Guía docente USC 2025/26 → content/data/temario.json (temario, profesorado, evaluación)
- [x] Sistema de diseño (content/design/vmm.css), especificación (content/AUTHORING_SPEC.md), previsualizador (tools/preview.js)
- [x] Plataforma web: código (13_PLATAFORMA_WEB/codigo_fuente) — FALTA tools/build_web.py que genera datos/data.js
## A medias (capítulos HTML parciales, SIN json de datos todavía; verificar y completar)
C05 D01 D04 D06 D08 E01 P01 P04 R01 R03 R04
## Pendiente
- [ ] Capítulos no empezados: C01 C02 C03 C04 C06 D02 D03 D05 D07 P02 P03 R02
- [ ] topic_<ID>.json de los 23 temas (preguntas, flashcards, post-its, casos, glosario, auditoría)
- [ ] build_web.py, build_pdf (libro, atlas, tablas, post-its, repaso), simulacros, Anki (.apkg), vídeos, auditorías
