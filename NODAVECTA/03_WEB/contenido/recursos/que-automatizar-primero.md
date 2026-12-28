---
titulo: Qué automatizar primero en una pyme
slug: que-automatizar-primero
descripcion: Cómo elegir el primer proceso a automatizar con criterios puntuables, un ejemplo resuelto con el Índice NODA y las señales para descartar.
categoria: guia
cluster: priorizacion-y-retorno
keyword: qué automatizar primero
intencion: informativa
fecha: 2026-12-28
relacionados: mapear-un-proceso,calcular-roi-automatizacion,errores-al-automatizar
---
Empieza por una tarea que se repita muchas veces, siga reglas que tu equipo sabe explicar, use datos que ya estén en formato digital y cuyo fallo se pueda corregir sin daño grave. No empieces por la que más molesta ni por la más vistosa. La primera automatización tiene que demostrar que el método funciona en tu casa, y para eso conviene que sea acotada y medible.

## El error de partida: elegir por irritación

La tarea que más quejas genera suele ser la peor candidata. Molesta porque tiene excepciones, depende de una persona concreta o nadie ha decidido cómo debe hacerse. Automatizar eso es convertir una discusión pendiente en código. En cambio, hay tareas aburridas y silenciosas (copiar datos de un formulario al programa de gestión, renombrar y archivar justificantes) que nadie menciona y que consumen horas cada semana.

Antes de puntuar, haz un inventario. Durante cinco días laborables, pide a cada persona que anote cada tarea repetitiva: qué la dispara, cuánto tarda, cuántas veces ocurre y qué pasa si sale mal. No hace falta precisión de laboratorio. Una hoja compartida basta.

## Puntuar en lugar de opinar

Usamos el Índice NODA, una puntuación de 0 a 100 con nueve criterios valorados de 1 a 5. Frecuencia, tiempo por ejecución, volumen, errores, disponibilidad de datos pesan 10 puntos cada uno; estabilidad del proceso y retorno económico, 15; complejidad técnica y riesgo si falla restan, con 10 cada uno. La fórmula es la suma de peso × (v−1)/4, usando (6−v) en los dos criterios inversos. A partir de 70 es candidata a piloto; entre 50 y 69 hay que simplificar o resolver dependencias; por debajo de 50, todavía no.

Puedes probarlo en la [herramienta del Índice NODA](/herramientas/indice-noda/).

## Ejemplo resuelto (datos hipotéticos)

Una distribuidora ficticia compara dos tareas. **A:** registrar en el programa de gestión los pedidos que llegan por un formulario web. **B:** preparar presupuestos a medida para obras.

| Criterio (peso) | A: valor | A: puntos | B: valor | B: puntos |
|---|---|---|---|---|
| Frecuencia (10) | 5 | 10 | 3 | 5 |
| Tiempo (10) | 2 | 2,5 | 4 | 7,5 |
| Volumen (10) | 4 | 7,5 | 2 | 2,5 |
| Errores (10) | 3 | 5 | 3 | 5 |
| Estabilidad (15) | 5 | 15 | 2 | 3,75 |
| Datos (10) | 5 | 10 | 2 | 2,5 |
| Retorno (15) | 4 | 11,25 | 3 | 7,5 |
| Complejidad (10, inverso) | 2 | 7,5 | 4 | 2,5 |
| Riesgo (10, inverso) | 2 | 7,5 | 4 | 2,5 |
| **Total** | | **76,25** | | **38,75** |

A es candidata clara a piloto. B, aunque es más pesada para quien la hace, no está lista: cambia según el comercial, parte de fotos y notas sueltas y un precio mal calculado cuesta dinero. El trabajo útil en B es estandarizar partidas y tarifas primero; luego se vuelve a puntuar.

## La secuencia de decisión

```flujo
inicio: Lista de tareas repetitivas
paso: Descartar las de baja frecuencia
paso: Puntuar el resto con nueve criterios
humano: Revisar vetos de riesgo y datos
ok: Elegir una con puntuación alta
fin: Piloto con línea base medida
```

El veto importa: si el riesgo es 5 o la disponibilidad de datos es 1, no se propone piloto sin un análisis específico, por alta que sea la suma. Un proceso que toca nóminas o datos de salud puede sumar mucho por volumen y aun así exigir otro tratamiento.

## Lista de comprobación del primer candidato

- Ocurre al menos varias veces por semana.
- Dos personas describirían los pasos de forma parecida.
- La entrada llega en un formato digital legible (correo, formulario, fichero, API).
- Puedes decir en una frase cómo sabrás que ha ido bien.
- Si falla un día, se puede hacer a mano sin perder nada.
- Hay una persona responsable que revisará las excepciones.
- Sabes cuánto tarda hoy, medido y no estimado de memoria.

Si fallan dos o más, sigue buscando.

## Errores reales que vemos en este momento

**Elegir un proceso que va a cambiar.** Si en tres meses cambiáis de programa de facturación, lo construido sobre el antiguo se tira.

**Medir solo tiempo.** Una tarea de dos minutos que provoca reclamaciones cuando falla puede valer más que una de una hora mensual.

**Querer cinco a la vez.** Cinco automatizaciones a medio probar dan menos que una en producción, con alguien que la entiende.

**Ignorar a quien lo hace.** Las reglas no escritas las conoce la persona que ejecuta la tarea. Sin ella, el diseño nace incompleto.

## Qué hacer con los que no pasan

Un proceso por debajo de 50 no se archiva: se anota qué le falta. Si puntúa bajo en datos, la tarea es digitalizar la entrada (un formulario, por ejemplo). Si puntúa bajo en estabilidad, acordar reglas y dejarlas correr dos o tres meses. Si el problema es el retorno, esperar a que el volumen crezca o resolverlo con una plantilla. Pon fecha a cada uno para volver a mirarlo; así la lista deja de ser un cementerio de ideas y se convierte en un plan.

## Dudas al priorizar

### ¿Y si dos procesos empatan?

Elige el que tenga un responsable con tiempo para probarlo y el que antes dé una respuesta: un flujo que se ejecuta a diario se valida en dos semanas; uno mensual necesita varios meses para acumular casos.

## Límites de este método

La puntuación ordena, no decide. Los valores de 1 a 5 son juicios, y dos personas pueden discrepar en un punto, que en los criterios de peso 15 son 3,75 puntos. Tampoco capta motivos estratégicos: una tarea mediocre en números puede ser necesaria para cumplir una obligación o para que no dependa de una sola persona. Anota esos motivos aparte, visibles, en lugar de inflar la puntuación.

Antes de automatizar, dibuja el proceso: la guía para [mapear un proceso](/recursos/mapear-un-proceso/) explica cómo hacerlo en una hora. Y antes de aprobar gasto, pasa el candidato por la [calculadora de ROI](/herramientas/calculadora-roi/) y lee cómo [calcular el retorno sin autoengaño](/recursos/calcular-roi-automatizacion/). Los errores más caros están recogidos en [errores al automatizar](/recursos/errores-al-automatizar/).

> [!CTA]
> Si tienes la lista pero no sabes ordenarla, el [diagnóstico inicial](/diagnostico/) puntúa hasta cinco procesos y te dice cuál empezar y cuál dejar.
