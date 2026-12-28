# 06 · Registro y escalado de incidencias

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Las incidencias llegan por varios canales, nadie sabe cuál va primero ni cuándo vence.

## Qué hace
Clasifica cada incidencia, calcula la fecha límite en horario laborable, agrupa repetidas y marca las vencidas.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 06-incidencias       # ejecución limpia; salidas en 06-incidencias/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/06-incidencias
python3 -m unittest             # todas las pruebas
```

Entrada: incidencias.json: fecha de referencia y lista de avisos.

- `incidencias.json`

## Diagrama
```mermaid
flowchart LR
  P0["Recibir aviso"]:::auto
  P1["Equipo y prioridad"]:::auto
  P2["Sin señales: triaje"]:::humano
  P3["Plazo en horas laborables"]:::auto
  P4["Escalar vencidas"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Recibir aviso → Equipo y prioridad → [PERSONA: Sin señales: triaje] → Plazo en horas laborables → Escalar vencidas

## Documentación técnica
Matriz impacto × urgencia por palabras clave; SLA de 4, 9, 27 y 45 horas laborables; agrupación de repetidos del mismo cliente en 3 días.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Calendario de ejemplo: lunes a viernes 9:00–18:00 y festivos nacionales de fecha fija.
- Clasificación por palabras clave; los casos sin señal van a una persona.
- No envía avisos: los prepara.

## Documentación comercial
**Mensaje:** Cada aviso con responsable y fecha límite; lo vencido sale a la luz solo.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 150 operaciones al mes · 6 min a mano · 1,5 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 5,6 | 123,75 € | 3,75 € | no se recupera |
| Base | 11,2 | 247,50 € | 127,50 € | 15 meses |
| Alto (150 %) | 16,9 | 371,25 € | 251,25 € | 8 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Acordar plazos, equipos y calendario laboral (incluidos festivos autonómicos y locales).
2. Entrada desde formulario, correo o teléfono.
3. Avisos por correo o mensajería tras autorización.
