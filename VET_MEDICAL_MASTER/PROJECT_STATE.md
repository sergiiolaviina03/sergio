# PROJECT_STATE — VET MEDICAL MASTER (Clínica Médica Veterinaria II, USC)
Última actualización: 2026-12-08 (sesión 1)

## Cómo retomar
1. Lee este archivo, `TASKS.md` y `DECISIONS.md`.
2. Fuente única de contenido: `content/` (capítulos HTML en `content/chapters/<ID>.html`, datos en `content/data/topic_<ID>.json`).
3. Todo lo entregable (PDF, web, Anki, simulacros) se GENERA con `python3 tools/build_all.py` desde `content/`. No edites a mano las salidas.
4. Especificación de autoría para nuevos temas o correcciones: `content/AUTHORING_SPEC.md`.

## Estado por fase
| Fase | Estado |
|---|---|
| 1 Auditoría herramientas/archivos | HECHO (ver 01_INVESTIGACION/inventario_fuentes.csv) |
| 2 Investigación de fuentes | PARCIAL: guía docente USC 2025/26 obtenida; Wuolah/Studocu requieren sesión (no accesibles) |
| 3 Temario | HECHO con guía 2025/26; 2026/27 NO publicado (página USC "Sin docencia (Extinguida)") |
| 4 Histórico de exámenes | HECHO: 488 ítems extraídos de 2 recopilatorios (ver 02_INTELIGENCIA_EXAMEN) |
| 5 Prioridades | HECHO (ranking por frecuencia histórica + peso curricular) |
| 6 Sistema gráfico | HECHO (content/design/vmm.css) |
| 7–14 Contenido por tema | EN CURSO (subagentes por tema) — ver TASKS.md |
| 15 Plataforma web | ver TASKS.md |
| 16–17 Vídeos | ver TASKS.md |
| 18–20 Auditoría/entrega | ver TASKS.md |
