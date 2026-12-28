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
| Recordatorios de cobro | 4 · 3 · 3 · 3 · 4 · 4 · 1 · 2 · 3 | 54 | Con condiciones |
| Pedidos recibidos por correo | 5 · 3 · 4 · 4 · 3 · 3 · 1 · 4 · 4 | 48 | No todavía |
| Informe semanal de ventas | 3 · 5 · 1 · 2 · 4 · 4 · 1 · 2 · 1 | 54 | Con condiciones |
| Alta de clientes nuevos | 3 · 4 · 1 · 2 · 2 · 2 · 1 · 3 · 3 | 31 | No todavía |

## Qué significa cada nota

| Criterio (peso) | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Frecuencia (10) | Una vez al año o menos | Cada mes o cada trimestre | Cada semana | A diario | Varias veces al día |
| Tiempo por ejecución (10) | Menos de 2 min | De 2 a menos de 5 min | De 5 a menos de 20 min | De 20 a 60 min | Más de 1 h |
| Volumen mensual (10) | Menos de 20 al mes | De 20 a 79 al mes | De 80 a 299 al mes | De 300 a 1.000 al mes | Más de 1.000 al mes |
| Errores actuales (10) | Casi nunca: menos de 1 de cada 100 | Ocasionales (1 a 3 de cada 100) y se corrigen en minutos | Habituales (más de 3 y hasta 10 de cada 100): obligan a rehacer trabajo | Frecuentes (más de 10 y hasta 20 de cada 100) o llegan al cliente | Muy frecuentes (más de 20 de cada 100) o caros: dinero, plazos o clientes |
| Estabilidad del proceso (15) | Cambia cada semana | Cambia cada mes o cada persona lo hace a su manera | Reglas a medias, cambios cada trimestre y excepciones habituales | Reglas escritas, uno o dos cambios al año y pocas excepciones | Reglas estables y excepciones ya identificadas |
| Disponibilidad de datos (10) | En papel o sin acceso | Digital sin estructura (escaneos, correos libres): hay que leerlo o teclearlo | Estructurado, pero se exporta a mano (Excel, CSV) | Estructurado, con importación o conector automático limitado | Digital y con API |
| Retorno económico (15) | Recuperación en más de 24 meses o sin ahorro | Más de 12 y hasta 24 meses | Más de 8 y hasta 12 meses | De 4 a 8 meses | Menos de 4 meses |
| Complejidad técnica (10, resta) | Simple: un sistema o dos con conector nativo y una regla | Dos sistemas con conector estándar y pocas ramas | Hasta tres sistemas, transformaciones y excepciones, o IA con revisión humana | Varios sistemas, API sin conector o código propio | Muy compleja: sin API, automatizando pantallas o con decisiones difíciles de fijar en reglas |
| Riesgo si falla (10, resta) | Molestia: se repite y ya está | Retraso interno, recuperable en el día | Afecta a un cliente o proveedor, sin daño económico relevante | Pérdida económica o incidente con datos, reparable con esfuerzo | Daño legal, económico o a personas, difícil de deshacer |

Puntúa con datos observados, no de memoria. Si dudas entre dos niveles, elige el que baje el índice y anota por qué. El retorno es implantación dividida entre ahorro neto mensual.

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
