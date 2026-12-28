---
titulo: Informe de pruebas
subtitulo: Captura de facturas 1.0
subtitulo_plantilla: [Proceso y versión]
fecha_ejemplo: 2027-03-10
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-PRU-001}} |

| Entorno | {{Entorno::Pruebas, con copias anonimizadas de facturas y destino de prueba}} |
|---|---|
| Fechas | {{Fechas::08 a 10-03-2027}} |
| Muestra | {{Muestra::{t_n} facturas variadas con resultado esperado anotado antes}} |

## 1. Resultado de la muestra

| Pasada | Correctas automáticas | A revisión | Defectos | Total |
|---|---|---|---|---|
| Primera | {{Correctas 1::{t_ok1}}} | {{Revisión 1::{t_rev}}} | {{Defectos 1::{t_def}}} | {{Total 1::{t_n}}} |
| Tras correcciones | {{Correctas 2::{t_ok2}}} | {{Revisión 2::{t_rev}}} | {{Defectos 2::0}} | {{Total 2::{t_n}}} |

Segunda pasada: {{Porcentaje automático::{t_pct_ok}}} automáticas y {{Porcentaje revisión::{t_pct_rev}}} a revisión, sobre {{Muestra total::{t_n}}} casos.

## 2. Casos

| N.º | Caso | Esperado | Obtenido | Conforme |
|---|---|---|---|---|
| 1 | {{Caso 1::Factura normal}} | Registrada | {{Obtenido 1::Registrada}} | {{Conforme 1::Sí}} |
| 2 | Falta el número | A revisión | {{Obtenido 2::A revisión}} | {{Conforme 2::Sí}} |
| 3 | {{Caso 3::Factura repetida}} | No se registra | {{Obtenido 3::Marcada como duplicado}} | {{Conforme 3::Sí}} |
| 4 | PDF dañado | Error controlado | {{Obtenido 4::Error y el resto continúa}} | {{Conforme 4::Sí}} |
| 5 | Escaneado sin texto | A revisión | {{Obtenido 5::A revisión}} | {{Conforme 5::Sí}} |
| 6 | Destino no disponible | Reintento sin duplicar | {{Obtenido 6::Procesado al volver, una sola vez}} | {{Conforme 6::Sí}} |
| 7 | Reversión | Vuelta al modo manual | {{Obtenido 7::Flujo parado en menos de 5 minutos}} | {{Conforme 7::Sí}} |

## 3. Defectos encontrados

| N.º | Severidad | Descripción | Corrección | Estado |
|---|---|---|---|---|
| D1 | {{Severidad 1::Alta}} | {{Defecto 1::Importes con punto de millar mal leídos}} | {{Corrección 1::Regla de importes revisada}} | {{Estado 1::Cerrado}} |
| D2 | {{Severidad 2::Media}} | {{Defecto 2::Fecha escrita con el mes en letra no reconocida}} | {{Corrección 2::Formato añadido}} | {{Estado 2::Cerrado}} |
| D3 | {{Severidad 3::Media}} | {{Defecto 3::NIF con guion tratado como distinto}} | {{Corrección 3::Normalización de NIF}} | {{Estado 3::Cerrado}} |

## 4. Conclusión y límites

{{Conclusión::Cumple los criterios de aceptación en la muestra. No garantiza el comportamiento con diseños de factura no probados, que irán a revisión o exigirán un ajuste.}}
