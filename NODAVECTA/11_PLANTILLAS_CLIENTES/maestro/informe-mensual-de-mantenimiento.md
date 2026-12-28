---
titulo: Informe mensual de mantenimiento
subtitulo: Cuidado Base: revisión del mes
subtitulo_plantilla: Revisión del mes
fecha_ejemplo: 2027-06-07
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia)}} |
| Mes | {{Mes::Mayo de 2027}} |
| Plan | {{Plan y cuota::Cuidado Base, {mant} al mes sin IVA ({mant_total} con IVA)}} |

## 1. Resumen

{{Resumen en dos frases::El flujo funcionó todo el mes. Dos incidencias menores, ambas resueltas.}}

## 2. Cifras

| Indicador | Mes anterior | Este mes |
|---|---|---|
| {{Casos recibidos::Facturas recibidas}} | {{Recibidas anterior::{abr_fact}}} | {{Recibidas::{may_fact}}} |
| Registradas sin revisión | {{Automáticas anterior::{abr_auto}}} | {{Automáticas::{may_auto}}} |
| A revisión | {{Revisión anterior::{abr_exc}}} | {{Revisión::{may_exc}}} |
| Porcentaje a revisión | {{Porcentaje anterior::{abr_pct}}} | {{Porcentaje::{may_pct}}} |

## 3. Incidencias

| Fecha | Prioridad | Qué pasó | Solución |
|---|---|---|---|
| {{Fecha 1::11-05}} | {{Prioridad 1::P2}} | {{Incidencia 1::Un proveedor cambió el diseño de su factura}} | {{Solución 1::Regla ajustada; flujo 1.1}} |
| {{Fecha 2::24-05}} | {{Prioridad 2::P3}} | {{Incidencia 2::Duda sobre una factura en otra moneda}} | {{Solución 2::Explicado el procedimiento manual}} |

## 4. Horas

| Concepto | Horas |
|---|---|
| Revisión mensual | {{Horas revisión::0,50}} |
| Incidencias | {{Horas incidencias::0,75}} |
| **Total consumido de {{Horas incluidas::{mant_h}}}** | {{Total horas::1,25}} |

## 5. Riesgos y propuestas

- {{Riesgo::Ningún cambio de proveedor anunciado este mes.}}
- {{Propuesta::Pedir a los tres proveedores con más escaneados que envíen PDF con texto.}}
