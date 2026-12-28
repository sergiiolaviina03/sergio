---
titulo: Informe de resultados
subtitulo: Tres meses de operación frente a la línea base
subtitulo_plantilla: Operación frente a la línea base
fecha_ejemplo: 2027-07-13
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-RES-001}} |

## 1. Resumen

{{Resumen::En tres meses se procesaron {r_fact} facturas y se liberaron unas {r_h} horas al mes, cerca de lo estimado. En dinero que deja de salir, el coste mensual sigue siendo mayor que el gasto evitado.}}

## 2. Volumen

| Mes | {{Unidad procesada::Facturas}} | Sin revisión | A revisión |
|---|---|---|---|
| {{Mes 1::Abril}} | {{Facturas 1::{abr_fact}}} | {{Automáticas 1::{abr_auto}}} | {{Revisión 1::{abr_exc}}} |
| {{Mes 2::Mayo}} | {{Facturas 2::{may_fact}}} | {{Automáticas 2::{may_auto}}} | {{Revisión 2::{may_exc}}} |
| {{Mes 3::Junio}} | {{Facturas 3::{jun_fact}}} | {{Automáticas 3::{jun_auto}}} | {{Revisión 3::{jun_exc}}} |
| **Total** | {{Total facturas::{r_fact}}} | {{Total automáticas::{r_auto}}} | {{Total revisión::{r_exc}}} |

## 3. Antes y después (media mensual)

| Indicador | Estimado | Medido |
|---|---|---|
| {{Unidad del indicador::Facturas}} | {{Volumen estimado::{p1_ops}}} | {{Volumen medido::{r_ops}}} |
| Horas manuales equivalentes | {{Manual estimado::{p1_manual}}} | {{Manual medido::{r_man}}} |
| Horas con automatización | {{Nuevo estimado::{p1_nuevo}}} | {{Nuevo medido::{r_nue}}} |
| Horas liberadas | {{Liberadas estimado::{p1_h}}} | {{Liberadas medido::{r_h}}} |
| A revisión | {{Excepciones estimado::{p1_exc} %}} | {{Excepciones medido::{r_pct}}} |

Método: {{Método de medición::{r_ma} min por factura automática y {r_mx} min adicionales por excepción, cronometrados en una muestra; volumen del registro del flujo. Las horas manuales equivalentes usan los 6 min de la línea base. El coste mensual completo se aplica a los tres meses, aunque abril estaba en garantía (criterio prudente).}}

## 4. Economía (mensual)

| Magnitud | Valor |
|---|---|
| Capacidad liberada | {{Capacidad::{r_cap}}} |
| Gasto que dejó de salir (horas extra) | {{Gasto evitado::{r_evit}}} |
| Beneficio neto con 70 % de capacidad aprovechada (hipótesis) | {{Neto::{r_neto}}} |
| Solo dinero (gasto evitado − coste mensual) | {{Solo dinero::{r_caja}}} |
| Recuperación de la inversión | {{Recuperación::{r_meses}}} |

> [!AVISO]
> La recuperación depende de que las horas liberadas se usen en trabajo útil. Ese aprovechamiento no se ha medido.

## 5. Decisión

{{Qué se mejora, se mantiene o se retira::Mantener. Revisar en octubre los recordatorios de cobro bajo el mismo plan y medir en qué se emplean las horas liberadas.}}
