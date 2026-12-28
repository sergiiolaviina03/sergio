# 03 · Presupuestos a partir de solicitudes

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Preparar un presupuesto exige buscar precios, calcular descuentos y maquetar; se envían tarde.

## Qué hace
Lee la solicitud, localiza cada concepto en la tarifa, calcula descuentos, IVA y margen y genera el PDF. Si algo no cuadra, lo para.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 03-presupuestos       # ejecución limpia; salidas en 03-presupuestos/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/03-presupuestos
python3 -m unittest             # todas las pruebas
```

Entrada: tarifa.csv (precios y costes) y solicitudes en .txt (cabecera + líneas «cantidad x concepto»).

- `sol_001.txt`
- `sol_002.txt`
- `sol_003.txt`
- `sol_004.txt`
- `sol_005.txt`
- `tarifa.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Leer solicitud"]:::auto
  P1["Buscar en tarifa"]:::auto
  P2["Descuento, margen e IVA"]:::auto
  P3["Margen bajo o importe alto"]:::humano
  P4["PDF numerado"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Leer solicitud → Buscar en tarifa → Descuento, margen e IVA → [PERSONA: Margen bajo o importe alto] → PDF numerado

## Documentación técnica
Tarifa CSV; coincidencia por código o similitud (difflib, umbral 0,6); descuento del 5 % desde 2.000 €; margen mínimo 30 % y aprobación desde 3.000 € de base; PDF con reportlab; versionado si cambia la solicitud.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Las líneas deben seguir el formato «cantidad x concepto»; el texto libre requeriría otra capa de interpretación.
- Tarifa y reglas de descuento de ejemplo.
- No envía el presupuesto.

## Documentación comercial
**Mensaje:** Presupuestos el mismo día, con los mismos criterios siempre y sin regalar margen por descuido.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 40 operaciones al mes · 30 min a mano · 8 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 7,3 | 161,33 € | 41,33 € | 46 meses |
| Base | 14,7 | 322,67 € | 202,67 € | 9 meses |
| Alto (150 %) | 22,0 | 484,00 € | 364,00 € | 5 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Importar la tarifa y las reglas reales de descuento.
2. Conectar la entrada con el formulario web o el correo.
3. Añadir condiciones legales revisadas y plantilla con la marca del cliente.
