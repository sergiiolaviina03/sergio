# 09 · Conciliación bancaria

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Puntear el extracto contra las facturas es lento y los cobros parciales o agrupados se atascan.

## Qué hace
Casa por referencia, importe y nombre, detecta cobros agrupados y comisiones y propone las parejas dudosas.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 09-conciliacion       # ejecución limpia; salidas en 09-conciliacion/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/09-conciliacion
python3 -m unittest             # todas las pruebas
```

Entrada: extracto.csv (fecha;concepto;importe) y facturas.csv (numero;fecha;cliente;total).

- `extracto.csv`
- `facturas.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Leer extracto y facturas"]:::auto
  P1["Referencia e importe"]:::auto
  P2["Nombre y agrupados"]:::auto
  P3["Parciales y dudas"]:::humano
  P4["Pendiente de cobro"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Leer extracto y facturas → Referencia e importe → Nombre y agrupados → [PERSONA: Parciales y dudas] → Pendiente de cobro

## Documentación técnica
Dos pasadas: referencia exacta; después importe + nombre, combinaciones de hasta 3 facturas y tolerancia de comisión de 6 € siempre con aprobación.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Solo cobros (importes positivos); los pagos se listan aparte.
- Agrupaciones de hasta 3 facturas.
- El extracto se exporta a CSV desde la banca online; no hay conexión bancaria.

## Documentación comercial
**Mensaje:** Lo evidente se puntea solo; tú decides los casos raros con la propuesta delante.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 250 operaciones al mes · 3 min a mano · 0,8 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 4,6 | 100,83 € | -19,17 € | no se recupera |
| Base | 9,2 | 201,67 € | 81,67 € | 23 meses |
| Alto (150 %) | 13,8 | 302,50 € | 182,50 € | 10 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Adaptar la lectura al formato CSV del banco (o Norma 43).
2. Conectar con el programa de facturación.
3. Ampliar a pagos a proveedores.
