---
titulo: Metodología de proyectos: Método VECTA
subtitulo: Cinco etapas, dos rutas de entrada y el Índice NODA
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Idea general

Cinco etapas. Cada una termina con **un entregable y una decisión del cliente**. Se puede parar al cierre de cualquiera pagando lo ejecutado.

```flujo
inicio: Ver: entender cómo se trabaja hoy
paso: Evaluar: decidir qué merece construirse
paso: Construir: flujo en entorno de pruebas
humano: Testar: el cliente prueba y acepta
fin: Acompañar: medir, mantener, mejorar o retirar
```

| Etapa | Fases | Entregable | Decisión |
|---|---|---|---|
| V · Ver | Captación, primera reunión, cualificación, descubrimiento, auditoría, observación, medición | Mapa actual y línea base | ¿Merece la pena estudiarlo? |
| E · Evaluar | Excepciones, viabilidad, priorización, presupuesto | Índice NODA y propuesta | ¿Se construye, se simplifica o se descarta? |
| C · Construir | Diseño, desarrollo | Flujo en pruebas | ¿Hace lo acordado? |
| T · Testar | Pruebas, implantación, formación | Informe de pruebas y acta | ¿Puede usarse con datos reales? |
| A · Acompañar | Seguimiento, mantenimiento, medición, optimización | Informe de resultados | ¿Qué se mejora o se retira? |

## 2. Rutas de entrada

| | Ruta A · Descubrimiento | Ruta B · Proceso concreto |
|---|---|---|
| Para quién | No sabe qué automatizar | Ya sabe qué tarea quiere |
| Pasos | Conversación, diagnóstico o auditoría, priorización con Índice NODA, piloto | Conversación, ficha de proceso y excepciones, viabilidad y presupuesto, piloto o proyecto |
| Precio de entrada | Diagnóstico 550 € o auditoría desde 1.700 € | Conversación gratuita; se presupuesta el piloto o proyecto |

Criterio de reparto: si el cliente puede nombrar la tarea, quién la hace, cuántas veces al mes y qué sistemas toca, va por B. Si falla alguna, va por A. En la ruta B no se salta la ficha de excepciones ni la puntuación NODA.

> [!NOTA]
> Diagnóstico: hasta 5 procesos, 1 sesión de 90 minutos, informe, matriz, hoja de ruta y devolución. Auditoría: hasta 3 departamentos y 15 procesos, con observación y medición.

## 3. Etapa V · Ver

| Fase | Qué se hace | Salida | Criterio para pasar |
|---|---|---|---|
| Captación | Se registra cliente, contacto y origen | Oportunidad en estado nueva | Hay una forma de contacto legítima |
| Primera reunión | 20 minutos: tarea, dolor, sistemas, urgencia | Notas y ruta A o B | Tiene sentido seguir |
| Cualificación | Responsable, presupuesto orientativo, datos accesibles | Sí, no o más adelante, por escrito | Las tres respuestas existen |
| Descubrimiento | Inventario de procesos candidatos | Lista con dueño y volumen | Cada proceso tiene dueño |
| Auditoría | Entrevistas y revisión de documentos y sistemas | Hallazgos | Fuentes anotadas |
| Observación | Ver hacer el trabajo, al menos 3 casos | Pasos reales y atajos | Lo observado coincide o se explica la diferencia |
| Medición | Cronometrar y contar | Línea base: volumen, minutos, errores | Muestra y método escritos |

- ☐ Guion: ¿qué entra?, ¿quién lo hace?, ¿qué decide?, ¿qué pasa cuando falla?, ¿cuánto se repite?
- ☐ Ningún dato real copiado a herramientas no autorizadas.

## 4. Etapa E · Evaluar

| Fase | Qué se hace | Salida |
|---|---|---|
| Excepciones | Listar casos raros, su frecuencia y quién decide | Tabla de excepciones |
| Viabilidad | Vía técnica (API, fichero, interfaz), permisos, licencias, datos personales | Viable, viable con condiciones o no viable |
| Priorización | Índice NODA y matriz impacto por esfuerzo | Orden de ataque |
| Presupuesto | Horas, riesgos y terceros; escenarios económicos | Propuesta técnica y económica |

## 5. Índice NODA

Puntuación de 0 a 100. Cada criterio de 1 a 5. Fórmula: Índice = suma de peso × (v−1)/4, usando (6−v) en complejidad y riesgo. Redondeo al entero más próximo (0,5 hacia arriba).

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

Bandas: **70 o más**, prioridad alta, candidato a piloto. **50 a 69**, con condiciones: simplificar o resolver dependencias. **Menos de 50**, no todavía.

> [!AVISO]
> Regla de veto: con riesgo 5 o datos 1 no se propone piloto sin un análisis específico, puntúe lo que puntúe.

> [!EJEMPLO]
> EJEMPLO FICTICIO. Facturas de proveedor: frecuencia 5, tiempo 3, volumen 4, errores 4, estabilidad 5, datos 4, retorno 3, complejidad 3, riesgo 3. Aportaciones: 10 + 5 + 7,5 + 7,5 + 15 + 7,5 + 7,5 + 5 + 5 = **70**. Prioridad alta.

## 6. Etapas C, T y A

| Fase | Qué se hace | Criterio de salida |
|---|---|---|
| Diseño | Flujo, datos, reglas, puntos humanos, reversión | Anexo técnico firmado |
| Desarrollo | Construcción con datos ficticios o anonimizados | Casos normales pasan en pruebas |
| Pruebas | Plan de casos, errores, duplicados, caídas | Sin defectos críticos ni altos abiertos |
| Implantación | Copia previa, activación controlada, marcha en paralelo | Reversión ensayada |
| Formación | Sesión práctica y manual | El usuario resuelve una excepción solo |
| Seguimiento | Revisión a los 7 y 30 días | Incidencias registradas |
| Mantenimiento | Según plan contratado | Informe o revisión mensual |
| Medición | Comparar con la línea base a los 3 meses | Informe de resultados |
| Optimización | Proponer mejora o retirada | Decisión escrita |

## 7. Puertas de control

- ☐ V a E: línea base firmada o aceptada por correo.
- ☐ E a C: propuesta aceptada, contrato, encargo de tratamiento si hay datos personales y accesos.
- ☐ C a T: anexo técnico y entorno de pruebas.
- ☐ T a A: informe de pruebas y acta de aceptación.

### Criterios de aceptación de cada etapa

**V · Ver** (Mapa actual y línea base)

- ☐ El mapa del proceso actual lo confirma quien lo ejecuta.
- ☐ La línea base recoge volumen, tiempo y errores, con su fuente y el periodo medido.
- ☐ Se anota qué datos, sistemas y accesos hacen falta y quién los concede.

**E · Evaluar** (Índice NODA y propuesta)

- ☐ Cada proceso tiene sus nueve criterios puntuados y justificados.
- ☐ La regla de veto está comprobada.
- ☐ La propuesta fija alcance, exclusiones, precio, plazo y casos de aceptación.

**C · Construir** (Flujo en entorno de pruebas)

- ☐ El flujo se ejecuta en el entorno de pruebas con datos ficticios o anonimizados.
- ☐ Cada regla y excepción acordada tiene un caso de prueba.
- ☐ No hay credenciales en el código ni en las hojas.

**T · Testar** (Informe de pruebas y acta de aceptación)

- ☐ Pasan todos los casos del anexo técnico y no quedan fallos que impidan usarlo.
- ☐ La persona responsable hace una ejecución completa sin ayuda.
- ☐ Se entregan manual y forma de desactivarlo, y se firma el acta de aceptación.

**A · Acompañar** (Informe de resultados)

- ☐ Los resultados se comparan con la línea base usando el mismo método de medida.
- ☐ Los fallos respecto a lo acordado están corregidos o fechados.
- ☐ Decides por escrito si se mantiene, se mejora o se retira.

## 8. Plazos orientativos

| Etapa | Piloto | Proyecto |
|---|---|---|
| V · Ver | 5 días laborables tras la sesión (informe de diagnóstico) | 10 a 20 días laborables |
| E · Evaluar | 2 a 5 días laborables | 5 a 10 días laborables |
| C · Construir | 5 a 15 días laborables | 15 a 30 días laborables |
| T · Testar | 3 a 7 días laborables | 5 a 10 días laborables |
| A · Acompañar | 30 días de corrección de defectos | 60 días de corrección de defectos |

Plazos orientativos: el que obliga es el de cada propuesta. No cuentan los días de espera de accesos, ejemplos o respuestas del cliente. Cada entregable se aprueba o rechaza por escrito en 5 días laborables, según el contrato.
