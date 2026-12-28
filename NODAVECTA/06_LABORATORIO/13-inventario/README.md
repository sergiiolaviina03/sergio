# 13 · Control de existencias y reposición

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Se compra por intuición: faltan unas referencias y sobran otras.

## Qué hace
Calcula existencias desde los movimientos, estima el consumo, detecta roturas previstas y prepara pedidos para aprobar.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 13-inventario       # ejecución limpia; salidas en 13-inventario/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/13-inventario
python3 -m unittest             # todas las pruebas
```

Entrada: productos.csv (sku;nombre;proveedor;stock_inicial;coste;plazo_dias;lote) y movimientos.csv (fecha;sku;tipo;cantidad).

- `movimientos.csv`
- `productos.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Calcular existencias"]:::auto
  P1["Consumo y punto de pedido"]:::auto
  P2["Datos incoherentes y pedidos grandes"]:::humano
  P3["Borrador de pedido"]:::auto
  P0 --> P1 --> P2 --> P3
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Calcular existencias → Consumo y punto de pedido → [PERSONA: Datos incoherentes y pedidos grandes] → Borrador de pedido

## Documentación técnica
Consumo medio de 30 días; punto de pedido = consumo × (plazo + 5); objetivo 30 días; lotes mínimos; aprobación desde 500 €.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Consumo medio de los últimos 30 días; no modela estacionalidad.
- Los pedidos se generan como borrador: no se envían.

## Documentación comercial
**Mensaje:** Comprar antes de quedarse sin género, con los números a la vista.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 20 operaciones al mes · 25 min a mano · 5 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 3,3 | 73,33 € | -46,67 € | no se recupera |
| Base | 6,7 | 146,67 € | 26,67 € | no se recupera |
| Alto (150 %) | 10,0 | 220,00 € | 100,00 € | 19 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Depurar el inventario inicial (imprescindible).
2. Leer movimientos del TPV o ERP.
3. Ajustar estacionalidad y mínimos por referencia.
