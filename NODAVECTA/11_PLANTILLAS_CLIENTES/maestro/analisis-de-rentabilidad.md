---
titulo: Análisis de rentabilidad
subtitulo: Escenarios para el piloto
subtitulo_plantilla: Escenarios económicos
fecha_ejemplo: 2027-02-02
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-REN-001}} |

> [!AVISO]
> Estimación sobre hipótesis. No es una garantía de ahorro. El tiempo liberado no es dinero que deje de salir.

## 1. Hipótesis

| Dato | Valor | Origen |
|---|---|---|
| {{Unidad de volumen::Facturas al mes}} | {{Volumen::{p1_ops}}} | {{Origen volumen::Programa de gestión}} |
| Minutos manuales por {{Unidad::factura}} | {{Minutos manuales::{p1_mm}}} | {{Origen manual::Cronometrado, 10 casos}} |
| Minutos con piloto | {{Minutos automáticos::{p1_ma}}} | {{Origen automático::Estimado}} |
| Excepciones | {{Porcentaje y minutos::{p1_exc} % con 5 min cada una}} | {{Origen excepciones::Estimado}} |
| Coste hora interno | {{Coste hora::{coste_hora}}} | {{Origen coste::Facilitado por gerencia}} |
| Parte de la capacidad aprovechada | {{Aprovechamiento::70 %}} | {{Origen aprovechamiento::Hipótesis}} |

## 2. Tres magnitudes

| Magnitud | Mensual |
|---|---|
| Horas manuales hoy | {{Horas hoy::{p1_manual} h}} |
| Horas con piloto | {{Horas futuras::{p1_nuevo} h}} |
| Horas liberadas | {{Horas liberadas::{p1_h2} h}} |
| Capacidad (valor de esas horas) | {{Capacidad::{p1_cap}}} |
| Gasto que deja de salir (horas extra) | {{Gasto evitable::{evit}}} |
| Capacidad aprovechada, sin las horas extra ya contadas | {{Capacidad aprovechada::{aprov_h} h × {coste_hora} × 70 % = {aprov_eur}}} |
| Coste mensual (terceros {{Terceros::{terceros}}} + mantenimiento {{Mantenimiento::{mant}}}) | {{Coste mensual::{coste_mes}}} |
| **Beneficio mensual neto estimado** | {{Neto mensual::{p1_neto2}}} |

Inversión: diagnóstico {{Precio diagnóstico::{diag}}} + piloto {{Precio piloto::{piloto}}} − descuento {{Descuento::{desc}}} = {{Inversión::{p1_inv}}} (sin IVA).

## 3. Escenarios a 24 meses

| Escenario | Inversión | Neto mensual | Recuperación | Saldo a 24 meses | Solo dinero/mes |
|---|---|---|---|---|---|
| Prudente (beneficio 60 %, inversión 125 %) | {{Inversión prudente::{pru_inv}}} | {{Neto prudente::{pru_neto}}} | {{Meses prudente::{pru_meses}}} | {{Saldo prudente::{pru_n24}}} | {{Caja prudente::{pru_caja}}} |
| Probable | {{Inversión probable::{pro_inv}}} | {{Neto probable::{pro_neto}}} | {{Meses probable::{pro_meses}}} | {{Saldo probable::{pro_n24}}} | {{Caja probable::{pro_caja}}} |
| Favorable (115 %, 95 %) | {{Inversión favorable::{fav_inv}}} | {{Neto favorable::{fav_neto}}} | {{Meses favorable::{fav_meses}}} | {{Saldo favorable::{fav_n24}}} | {{Caja favorable::{fav_caja}}} |

## 4. Conclusión

{{Conclusión honesta::En dinero que deja de salir, el piloto con mantenimiento apenas se paga o no se paga, según el escenario: las horas extra evitadas quedan cerca del coste mensual. Compensa solo si las horas liberadas se emplean en trabajo útil. En el escenario prudente la recuperación supera los dos años. Recomendamos el piloto como prueba medida, con revisión a los 3 meses.}}
