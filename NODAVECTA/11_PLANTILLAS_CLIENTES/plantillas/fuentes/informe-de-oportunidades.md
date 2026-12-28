---
titulo: Informe de oportunidades
subtitulo: Qué automatizar, qué arreglar antes y qué no tocar
tipo: Plantilla
version: 1.0
fecha: 2026-12-28
clasificacion: Cliente
aviso: PLANTILLA. Sustituir todos los campos entre corchetes y borrar las notas de uso antes de entregar.
---
| Campo | Valor |
|---|---|
| Cliente | [CLIENTE] |
| Interlocutor | [INTERLOCUTOR Y CARGO] |
| Responsable en Nodavecta | Sergio Laviña Pérez |
| Referencia | [REFERENCIA] |

## Puntuaciones

Orden de criterios: frecuencia, tiempo, volumen, errores, estabilidad, datos, retorno, complejidad, riesgo.

| Proceso | Puntuaciones (1-5) | Índice | Banda |
|---|---|---|---|
| [PROCESO 1] | [PUNTUACIONES 1] | [ÍNDICE 1] | [BANDA 1] |
| [PROCESO 2] | [PUNTUACIONES 2] | [ÍNDICE 2] | [BANDA 2] |
| [PROCESO 3] | [PUNTUACIONES 3] | [ÍNDICE 3] | [BANDA 3] |
| [PROCESO 4] | [PUNTUACIONES 4] | [ÍNDICE 4] | [BANDA 4] |
| [PROCESO 5] | [PUNTUACIONES 5] | [ÍNDICE 5] | [BANDA 5] |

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
| Frecuencia | 10 | [VALOR FRECUENCIA] | [APORTACIÓN FRECUENCIA] |
| Tiempo | 10 | [VALOR TIEMPO] | [APORTACIÓN TIEMPO] |
| Volumen | 10 | [VALOR VOLUMEN] | [APORTACIÓN VOLUMEN] |
| Errores | 10 | [VALOR ERRORES] | [APORTACIÓN ERRORES] |
| Estabilidad | 15 | [VALOR ESTABILIDAD] | [APORTACIÓN ESTABILIDAD] |
| Datos | 10 | [VALOR DATOS] | [APORTACIÓN DATOS] |
| Retorno | 15 | [VALOR RETORNO] | [APORTACIÓN RETORNO] |
| Complejidad (inverso) | 10 | [VALOR COMPLEJIDAD (INVERSO)] | [APORTACIÓN COMPLEJIDAD (INVERSO)] |
| Riesgo (inverso) | 10 | [VALOR RIESGO (INVERSO)] | [APORTACIÓN RIESGO (INVERSO)] |
| **Índice NODA** | | | [ÍNDICE DEL PROCESO] |

Fórmula: suma de peso × (valor − 1) / 4, con (6 − valor) en los criterios inversos.

## Lectura por proceso

| Proceso | Qué proponemos | Condición previa |
|---|---|---|
| P1 | [PROPUESTA 1] | [CONDICIÓN 1] |
| P2 | [PROPUESTA 2] | [CONDICIÓN 2] |
| P3 | [PROPUESTA 3] | [CONDICIÓN 3] |
| P4 | [PROPUESTA 4] | [CONDICIÓN 4] |
| P5 | [PROPUESTA 5] | [CONDICIÓN 5] |

> [!NOTA]
> El retorno se puntúa suponiendo que cada automatización paga su propio mantenimiento. Una segunda automatización dentro del mismo plan tendría menos coste y habría que volver a puntuarla.
