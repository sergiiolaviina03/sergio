---
titulo: Informe de pruebas (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Captura de facturas 1.0
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-03-10
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Cliente | Distribuciones Arroyo Claro, S. L. (ficticia), Getafe |
| Interlocutor | Lucía Ferrer, gerente |
| Responsable en Nodavecta | Responsable de proyecto (ficticio) |
| Referencia | AC-PRU-001 |

| Entorno | Pruebas, con copias anonimizadas de facturas y destino de prueba |
|---|---|
| Fechas | 08 a 10-03-2027 |
| Muestra | 60 facturas variadas con resultado esperado anotado antes |

## 1. Resultado de la muestra

| Pasada | Correctas automáticas | A revisión | Defectos | Total |
|---|---|---|---|---|
| Primera | 48 | 9 | 3 | 60 |
| Tras correcciones | 51 | 9 | 0 | 60 |

Segunda pasada: 85,0 % automáticas y 15,0 % a revisión, sobre 60 casos.

## 2. Casos

| N.º | Caso | Esperado | Obtenido | Conforme |
|---|---|---|---|---|
| 1 | Factura normal | Registrada | Registrada | Sí |
| 2 | Falta el número | A revisión | A revisión | Sí |
| 3 | Factura repetida | No se registra | Marcada como duplicado | Sí |
| 4 | PDF dañado | Error controlado | Error y el resto continúa | Sí |
| 5 | Escaneado sin texto | A revisión | A revisión | Sí |
| 6 | Destino no disponible | Reintento sin duplicar | Procesado al volver, una sola vez | Sí |
| 7 | Reversión | Vuelta al modo manual | Flujo parado en menos de 5 minutos | Sí |

## 3. Defectos encontrados

| N.º | Severidad | Descripción | Corrección | Estado |
|---|---|---|---|---|
| D1 | Alta | Importes con punto de millar mal leídos | Regla de importes revisada | Cerrado |
| D2 | Media | Fecha escrita con el mes en letra no reconocida | Formato añadido | Cerrado |
| D3 | Media | NIF con guion tratado como distinto | Normalización de NIF | Cerrado |

## 4. Conclusión y límites

Cumple los criterios de aceptación en la muestra. No garantiza el comportamiento con diseños de factura no probados, que irán a revisión o exigirán un ajuste.
