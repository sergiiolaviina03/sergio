# 04 · Consolidación de Excel e informe

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Cada tienda envía su Excel con columnas, fechas e importes distintos; consolidar lleva una mañana.

## Qué hace
Detecta la cabecera y las columnas de cada libro, normaliza fechas e importes, aparta las filas dudosas y genera un informe con fórmulas y gráfico.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 04-informes-excel       # ejecución limpia; salidas en 04-informes-excel/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/04-informes-excel
python3 -m unittest             # todas las pruebas
```

Entrada: Ficheros .xlsx de ventas con formatos heterogéneos (se pueden subir más).

- `tienda_centro.xlsx`
- `tienda_norte.xlsx`
- `tienda_online.xlsx`
- `tienda_sur_danado.xlsx`

## Diagrama
```mermaid
flowchart LR
  P0["Abrir cada libro"]:::auto
  P1["Detectar cabecera y columnas"]:::auto
  P2["Normalizar fechas e importes"]:::auto
  P3["Filas dudosas"]:::humano
  P4["Informe con fórmulas y gráfico"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Abrir cada libro → Detectar cabecera y columnas → Normalizar fechas e importes → [PERSONA: Filas dudosas] → Informe con fórmulas y gráfico

## Documentación técnica
openpyxl en lectura; sinónimos de cabecera; conversión de formatos españoles; informe con SUMIFS, celda de control y gráfico de barras.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Reconoce los nombres de columna de una lista de sinónimos ampliable.
- Solo .xlsx (no .xls ni macros).
- Las fórmulas del informe se calculan al abrirlo en Excel o LibreOffice.

## Documentación comercial
**Mensaje:** El informe consolidado en segundos y una lista clara de las filas que hay que corregir en origen.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 4 operaciones al mes · 180 min a mano · 15 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 5,5 | 121,00 € | 1,00 € | no se recupera |
| Base | 11,0 | 242,00 € | 122,00 € | 16 meses |
| Alto (150 %) | 16,5 | 363,00 € | 243,00 € | 8 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Ampliar sinónimos con los ficheros reales.
2. Programar la recogida desde una carpeta compartida.
3. Si el origen es un TPV con API, leer de la API y prescindir del Excel.
