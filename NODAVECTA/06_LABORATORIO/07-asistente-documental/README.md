# 07 · Asistente sobre documentación interna

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
El equipo pregunta lo mismo a las mismas personas porque nadie encuentra el procedimiento.

## Qué hace
Busca en los documentos, responde con frases literales citando documento y apartado y se abstiene si no hay evidencia. No usa un LLM.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 07-asistente-documental       # ejecución limpia; salidas en 07-asistente-documental/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/07-asistente-documental
python3 -m unittest             # todas las pruebas
```

Entrada: Documentos (.md, .txt, .pdf, .docx) y preguntas.txt (una por línea).

- `manual_interno.md`
- `normas_seguridad.docx`
- `nota_proveedor.txt`
- `preguntas.txt`
- `protocolo_entregas.pdf`

## Diagrama
```mermaid
flowchart LR
  P0["Indexar documentos"]:::auto
  P1["Excluir texto sospechoso"]:::auto
  P2["Recuperar con BM25"]:::auto
  P3["Responder citando"]:::auto
  P4["Sin evidencia: preguntar a una persona"]:::humano
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Indexar documentos → Excluir texto sospechoso → Recuperar con BM25 → Responder citando → [PERSONA: Sin evidencia: preguntar a una persona]

## Documentación técnica
Fragmentación por apartados; BM25 propio con raíces ligeras en castellano; umbrales de puntuación (1,2) y cobertura (50 %). Sin LLM. `comun/llm_adapter.py` queda preparado y sin ejecutar.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- No usa un modelo de lenguaje: no redacta ni resume, cita frases literales.
- La búsqueda es léxica (BM25): sinónimos no presentes en el texto pueden provocar abstención.
- Los umbrales de evidencia están ajustados a este corpus; hay que calibrarlos con preguntas reales del cliente.
- La detección de instrucciones inyectadas es por patrones y no es infalible.

## Documentación comercial
**Mensaje:** Respuestas con la fuente a la vista; y cuando no lo sabe, lo dice.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Proyecto de automatización (desde 5.200,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 120 operaciones al mes · 8 min a mano · 2 min con revisión · coste de la hora de trabajo 22,00 € · implantación 5.200,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 6,0 | 132,00 € | 12,00 € | no se recupera |
| Base | 12,0 | 264,00 € | 144,00 € | 36 meses |
| Alto (150 %) | 18,0 | 396,00 € | 276,00 € | 19 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Reunir la documentación vigente y nombrar responsables de cada documento.
2. Calibrar umbrales con un banco de preguntas reales y medir aciertos y abstenciones.
3. Antes de activar un LLM: contrato de encargado, RGPD, coste por consulta y pruebas de inyección.
