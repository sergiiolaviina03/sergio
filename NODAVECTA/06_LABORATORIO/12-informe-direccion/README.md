# 12 · Informe mensual de dirección

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
El cierre del mes se monta a mano juntando ventas, cobros e incidencias y llega tarde.

## Qué hace
Calcula los indicadores del último mes, los compara con el anterior, dispara alertas por umbral y genera PDF y Excel.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 12-informe-direccion       # ejecución limpia; salidas en 12-informe-direccion/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/12-informe-direccion
python3 -m unittest             # todas las pruebas
```

Entrada: ventas.csv (fecha;linea;importe), cobros.csv (factura;vencimiento;importe;cobrado) e incidencias.csv (fecha;horas_resolucion).

- `cobros.csv`
- `incidencias.csv`
- `ventas.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Leer datos"]:::auto
  P1["Filas erróneas"]:::humano
  P2["Calcular y comparar"]:::auto
  P3["Alertas por umbral"]:::auto
  P4["PDF y Excel"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Leer datos → [PERSONA: Filas erróneas] → Calcular y comparar → Alertas por umbral → PDF y Excel

## Documentación técnica
Agregación en Python; umbrales: caída de ventas >10 %, vencido >15 % de las ventas, resolución >24 h; gráfico vectorial con reportlab. Texto por plantillas.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Indicadores y umbrales de ejemplo, a acordar con cada cliente.
- Las alertas señalan desviaciones; no explican las causas.
- Texto generado por plantillas, sin modelo de lenguaje.

## Documentación comercial
**Mensaje:** El cierre del mes en una página, con las desviaciones señaladas.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 1 operaciones al mes · 360 min a mano · 30 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 2,8 | 60,50 € | -59,50 € | no se recupera |
| Base | 5,5 | 121,00 € | 1,00 € | no se recupera |
| Alto (150 %) | 8,2 | 181,50 € | 61,50 € | 31 mes |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Acordar indicadores, definiciones y umbrales.
2. Conectar las fuentes reales.
3. Programar la generación y revisar con dirección antes de automatizar el envío.
