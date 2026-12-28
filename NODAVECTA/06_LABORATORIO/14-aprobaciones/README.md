# 14 · Aprobación de gastos y compras

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Las autorizaciones se piden de palabra o por mensajería y después nadie sabe quién aprobó qué.

## Qué hace
Aplica las reglas de cada solicitud, aprueba solo lo menor, pide decisión a quien corresponde y deja un registro que delata manipulaciones.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 14-aprobaciones       # ejecución limpia; salidas en 14-aprobaciones/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/14-aprobaciones
python3 -m unittest             # todas las pruebas
```

Entrada: solicitudes.csv (id;fecha;solicitante;categoria;importe;concepto;justificante) y reglas.json.

- `reglas.json`
- `solicitudes.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Recibir solicitud"]:::auto
  P1["Aplicar reglas"]:::auto
  P2["Aprobar o rechazar"]:::humano
  P3["Auditoría encadenada"]:::auto
  P4["Estado visible"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Recibir solicitud → Aplicar reglas → [PERSONA: Aprobar o rechazar] → Auditoría encadenada → Estado visible

## Documentación técnica
Reglas en JSON; separación de funciones; la decisión queda ligada al contenido; cadena SHA-256 verificada en cada ejecución.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Sin autenticación: en la demo quien pulsa «Aprobar» figura como responsable. En producción la identidad viene del inicio de sesión.
- La cadena de hashes detecta cambios en el registro, no los impide.

## Documentación comercial
**Mensaje:** Saber quién aprobó qué, cuándo y por qué.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 60 operaciones al mes · 8 min a mano · 2 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 3,0 | 66,00 € | -54,00 € | no se recupera |
| Base | 6,0 | 132,00 € | 12,00 € | no se recupera |
| Alto (150 %) | 9,0 | 198,00 € | 78,00 € | 24 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Acordar límites y responsables.
2. Autenticar a quien aprueba (cuenta corporativa).
3. Notificar y exportar a contabilidad.
