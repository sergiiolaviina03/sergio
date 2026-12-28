# 08 · Contactos y seguimiento comercial (CRM)

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Los contactos de la web, ferias y teléfono se apuntan en sitios distintos y se olvida llamar.

## Qué hace
Importa los contactos, los une por email, puntúa, asigna etapa y crea la siguiente tarea con fecha.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 08-crm       # ejecución limpia; salidas en 08-crm/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/08-crm
python3 -m unittest             # todas las pruebas
```

Entrada: Uno o varios CSV: nombre;empresa;email;telefono;origen;interes;presupuesto;fecha.

- `leads_feria.csv`
- `leads_web.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Importar contactos"]:::auto
  P1["Sin consentimiento o dato erróneo"]:::humano
  P2["Unir por email y puntuar"]:::auto
  P3["Crear tarea con fecha"]:::auto
  P0 --> P1 --> P2 --> P3
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Importar contactos → [PERSONA: Sin consentimiento o dato erróneo] → Unir por email y puntuar → Crear tarea con fecha

## Documentación técnica
SQLite (contacto, actividad, tarea) con claves que impiden duplicar; puntuación por reglas; tareas en día laborable.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- CRM de demostración en SQLite; en un cliente se conecta a su CRM por API.
- Puntuación de ejemplo con reglas fijas, no predictiva.

## Documentación comercial
**Mensaje:** Ningún contacto se queda sin siguiente paso.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 80 operaciones al mes · 6 min a mano · 1 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 3,3 | 73,33 € | -46,67 € | no se recupera |
| Base | 6,7 | 146,67 € | 26,67 € | no se recupera |
| Alto (150 %) | 10,0 | 220,00 € | 100,00 € | 19 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Sustituir SQLite por la API del CRM elegido.
2. Ajustar la puntuación con el histórico de ventas cuando lo haya.
3. Documentar la base jurídica de cada origen de contactos.
