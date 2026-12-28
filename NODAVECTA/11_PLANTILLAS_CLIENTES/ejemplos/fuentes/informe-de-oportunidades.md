---
titulo: Informe de oportunidades (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Qué automatizar, qué arreglar antes y qué no tocar
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-01-28
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Cliente | Distribuciones Arroyo Claro, S. L. (ficticia), Getafe |
| Interlocutor | Lucía Ferrer, gerente |
| Responsable en Nodavecta | Responsable de proyecto (ficticio) |
| Referencia | AC-OPO-001 |

## Puntuaciones

Orden de criterios: frecuencia, tiempo, volumen, errores, estabilidad, datos, retorno, complejidad, riesgo.

| Proceso | Puntuaciones (1-5) | Índice | Banda |
|---|---|---|---|
| Captura y registro de facturas de proveedor | 5 · 3 · 4 · 4 · 5 · 4 · 3 · 3 · 3 | 70 | Prioridad alta |
| Recordatorios de cobro | 4 · 3 · 2 · 3 · 4 · 4 · 1 · 2 · 3 | 51 | Con condiciones |
| Pedidos recibidos por correo | 5 · 3 · 4 · 4 · 3 · 3 · 1 · 4 · 4 | 48 | No todavía |
| Informe semanal de ventas | 3 · 5 · 1 · 2 · 4 · 4 · 1 · 2 · 1 | 54 | Con condiciones |
| Alta de clientes nuevos | 3 · 4 · 1 · 2 · 2 · 2 · 1 · 3 · 3 | 31 | No todavía |

## Cálculo del proceso prioritario

| Criterio | Peso | Valor | Aportación |
|---|---|---|---|
| Frecuencia | 10 | 5 | 10,0 |
| Tiempo | 10 | 3 | 5,0 |
| Volumen | 10 | 4 | 7,5 |
| Errores | 10 | 4 | 7,5 |
| Estabilidad | 15 | 5 | 15,0 |
| Datos | 10 | 4 | 7,5 |
| Retorno | 15 | 3 | 7,5 |
| Complejidad (inverso) | 10 | 3 | 5,0 |
| Riesgo (inverso) | 10 | 3 | 5,0 |
| **Índice NODA** | | | 70 |

Fórmula: suma de peso × (valor − 1) / 4, con (6 − valor) en los criterios inversos.

## Lectura por proceso

| Proceso | Qué proponemos | Condición previa |
|---|---|---|
| P1 | Piloto | Maestro de proveedores depurado y buzón único |
| P2 | Plantillas y calendario manual de reclamación | Cobros registrados dos veces por semana |
| P3 | No automatizar aún | Catálogo con sinónimos y unidades unificadas |
| P4 | Plantilla de hoja de cálculo, sin desarrollo | Criterio de ventas acordado |
| P5 | Formulario único de alta | Campos obligatorios definidos |

> [!NOTA]
> El retorno se puntúa suponiendo que cada automatización paga su propio mantenimiento. Una segunda automatización dentro del mismo plan tendría menos coste y habría que volver a puntuarla.
