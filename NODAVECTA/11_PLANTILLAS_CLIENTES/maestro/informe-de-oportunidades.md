---
titulo: Informe de oportunidades
subtitulo: Qué automatizar, qué arreglar antes y qué no tocar
fecha_ejemplo: 2027-01-28
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-OPO-001}} |

## Puntuaciones

Orden de criterios: frecuencia, tiempo, volumen, errores, estabilidad, datos, retorno, complejidad, riesgo.

| Proceso | Puntuaciones (1-5) | Índice | Banda |
|---|---|---|---|
| {{Proceso 1::{p1_nombre}}} | {{Puntuaciones 1::{p1_punt}}} | {{Índice 1::{p1_idx}}} | {{Banda 1::{p1_banda}}} |
| {{Proceso 2::{p2_nombre}}} | {{Puntuaciones 2::{p2_punt}}} | {{Índice 2::{p2_idx}}} | {{Banda 2::{p2_banda}}} |
| {{Proceso 3::{p3_nombre}}} | {{Puntuaciones 3::{p3_punt}}} | {{Índice 3::{p3_idx}}} | {{Banda 3::{p3_banda}}} |
| {{Proceso 4::{p4_nombre}}} | {{Puntuaciones 4::{p4_punt}}} | {{Índice 4::{p4_idx}}} | {{Banda 4::{p4_banda}}} |
| {{Proceso 5::{p5_nombre}}} | {{Puntuaciones 5::{p5_punt}}} | {{Índice 5::{p5_idx}}} | {{Banda 5::{p5_banda}}} |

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
| Frecuencia | 10 | {{Valor frecuencia::{p1_frecuencia}}} | {{Aportación frecuencia::{ap_frecuencia}}} |
| Tiempo | 10 | {{Valor tiempo::{p1_tiempo}}} | {{Aportación tiempo::{ap_tiempo}}} |
| Volumen | 10 | {{Valor volumen::{p1_volumen}}} | {{Aportación volumen::{ap_volumen}}} |
| Errores | 10 | {{Valor errores::{p1_errores}}} | {{Aportación errores::{ap_errores}}} |
| Estabilidad | 15 | {{Valor estabilidad::{p1_estabilidad}}} | {{Aportación estabilidad::{ap_estabilidad}}} |
| Datos | 10 | {{Valor datos::{p1_datos}}} | {{Aportación datos::{ap_datos}}} |
| Retorno | 15 | {{Valor retorno::{p1_retorno}}} | {{Aportación retorno::{ap_retorno}}} |
| Complejidad (inverso) | 10 | {{Valor complejidad (inverso)::{p1_complejidad}}} | {{Aportación complejidad (inverso)::{ap_complejidad}}} |
| Riesgo (inverso) | 10 | {{Valor riesgo (inverso)::{p1_riesgo}}} | {{Aportación riesgo (inverso)::{ap_riesgo}}} |
| **Índice NODA** | | | {{Índice del proceso::{p1_idx}}} |

Fórmula: suma de peso × (valor − 1) / 4, con (6 − valor) en los criterios inversos.

## Lectura por proceso

| Proceso | Qué proponemos | Condición previa |
|---|---|---|
| P1 | {{Propuesta 1::Piloto}} | {{Condición 1::Maestro de proveedores depurado y buzón único}} |
| P2 | {{Propuesta 2::Plantillas y calendario manual de reclamación}} | {{Condición 2::Cobros registrados dos veces por semana}} |
| P3 | {{Propuesta 3::No automatizar aún}} | {{Condición 3::Catálogo con sinónimos y unidades unificadas}} |
| P4 | {{Propuesta 4::Plantilla de hoja de cálculo, sin desarrollo}} | {{Condición 4::Criterio de ventas acordado}} |
| P5 | {{Propuesta 5::Formulario único de alta}} | {{Condición 5::Campos obligatorios definidos}} |

> [!NOTA]
> El retorno se puntúa suponiendo que cada automatización paga su propio mantenimiento. Una segunda automatización dentro del mismo plan tendría menos coste y habría que volver a puntuarla.
