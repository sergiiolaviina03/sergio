---
titulo: Cómo mapear un proceso antes de automatizarlo
slug: mapear-un-proceso
descripcion: Método práctico para dibujar un proceso tal como ocurre, con pasos, decisiones, excepciones y tiempos, en una sesión de una hora.
categoria: tutorial
cluster: metodo
keyword: mapear un proceso
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: excepciones-en-automatizacion,que-automatizar-primero,errores-al-automatizar
---
Mapear un proceso es escribir, paso a paso, qué lo inicia, qué se hace, quién decide, qué sistemas se usan, dónde se atasca y cómo termina. No necesitas BPMN ni un programa especial: una pizarra o una tabla bastan. Lo que importa es describir **lo que ocurre**, no lo que dice el procedimiento.

## Preparar la sesión (15 minutos)

Elige un proceso con principio y fin claros: «desde que llega una solicitud de presupuesto hasta que se envía», no «ventas». Invita a quien lo hace, a quien recibe el resultado y a quien decide en los casos raros. Lleva tres ejemplos reales recientes, con datos personales tachados. Los ejemplos evitan que se describa el caso ideal.

## Reconstruir el recorrido (30 minutos)

Sigue un caso concreto y pregunta en cada paso:

1. ¿Qué acaba de ocurrir para que hagas esto?
2. ¿Dónde miras? ¿Dónde escribes?
3. ¿Qué pasa si falta un dato?
4. ¿Cuánto tarda esto y cuánto espera?
5. ¿Quién sabe que lo has hecho?

Separa **tiempo de trabajo** (manos en la tarea) de **tiempo de espera** (bandeja de entrada, firma pendiente). Automatizar el trabajo de 10 minutos no arregla una espera de tres días.

## Ejemplo: del formulario al presupuesto (hipotético)

| Paso | Quién | Sistema | Trabajo | Espera |
|---|---|---|---|---|
| Leer solicitud | Comercial | Correo | 3 min | 0 a 1 día |
| Pedir datos que faltan | Comercial | Correo | 5 min | 1 a 2 días |
| Buscar precios | Comercial | Hoja de tarifas | 10 min | 0 |
| Redactar oferta | Comercial | Plantilla | 15 min | 0 |
| Aprobar descuento | Dirección | Correo | 2 min | hasta 2 días |
| Enviar y registrar | Comercial | Correo, CRM | 4 min | 0 |

Trabajo total: 3 + 5 + 10 + 15 + 2 + 4 = **39 minutos**. Esperas máximas: 1 + 2 + 2 = **5 días**. La conclusión cambia: el problema principal no es redactar, sino pedir datos tarde y esperar aprobaciones. Un formulario con campos obligatorios y una regla de aprobación automática para descuentos pequeños aportan más que generar el documento solo.

```flujo
inicio: Llega la solicitud
paso: Comprobar datos obligatorios
humano: Pedir lo que falte
paso: Calcular con la tarifa vigente
humano: Aprobar descuento fuera de rango
ok: Verificar importes y condiciones
fin: Enviar y registrar en el CRM
```

## Anotar decisiones y excepciones

Cada vez que alguien diga «depende», para y escribe la condición. «Depende del cliente» debe acabar en una regla: «si el cliente tiene deuda pendiente superior a 60 días, no se envía oferta sin aprobación». Si no se puede escribir, esa decisión sigue siendo humana. La lista de excepciones es el entregable más valioso; la guía sobre [excepciones en automatización](/recursos/excepciones-en-automatizacion/) cuenta cómo tratarlas.

## Cerrar con la línea base

Antes de levantaros, fijad tres cifras: volumen mensual, minutos por caso y porcentaje de casos que se desvían del camino normal. Sin línea base no podrás demostrar mejora. Comprobadlas con datos del sistema cuando existan.

## Lista de calidad del mapa

- Empieza con un disparador concreto y termina con un resultado observable.
- Cada paso tiene responsable y sistema.
- Las decisiones tienen condiciones escritas.
- Aparece lo que ocurre cuando algo falla.
- Se distinguen trabajo y espera.
- Lo ha revisado quien ejecuta la tarea.

## Errores que arruinan el mapa

**Dibujar el ideal.** Si el mapa no tiene desvíos, está incompleto.

**Hacerlo solo desde dirección.** Faltarán los atajos: la hoja personal, el mensaje por el móvil, la llamada que evita un formulario.

**Entrar en detalle excesivo.** «Abrir el navegador» no aporta. Baja hasta donde cambie una decisión o un sistema.

**Olvidar los datos.** Anota qué campos entran y cuáles salen; es lo que la integración necesitará.

**Diseñar la solución durante el mapa.** Primero se describe; las ideas van a un aparcamiento.

## Del mapa actual al mapa propuesto

Dibujado el proceso tal como es, haz una segunda versión y clasifica cada paso en cuatro grupos: **eliminar** (nadie usa el resultado), **simplificar** (se pide dos veces el mismo dato), **automatizar** (regla clara y dato disponible) y **mantener humano** (juicio, relación, responsabilidad). Hazlo en ese orden: automatizar un paso que se podía quitar es el desperdicio más fácil de evitar.

En el ejemplo, se elimina la petición posterior de datos con campos obligatorios en el formulario, se automatizan el cálculo y el registro y se mantiene humana la aprobación de descuentos fuera de rango. El tiempo de trabajo hipotético bajaría de 39 a unos 16 minutos (leer 3, revisar cálculo 8, aprobar 2, revisar y enviar 3), y las esperas dependerían sobre todo de cuánto tarde la aprobación. Comprueba la cifra con el piloto; el mapa propuesto es una apuesta.

## Cuánto dura todo

Una sesión de una hora basta para un proceso acotado, más media hora de revisión un día después, cuando quienes participaron recuerdan las excepciones que no se dijeron.

## Preguntas que surgen en la sala

### ¿Qué hacemos si dos personas lo hacen distinto?

Anota las dos versiones sin decidir cuál es la correcta. Después, con datos, se elige una o se documenta en qué caso se aplica cada una. Forzar el acuerdo durante la sesión hace que la gente calle lo que de verdad hace.

### ¿Y si nadie sabe por qué existe un paso?

Márcalo con un interrogante y busca a quien lo pidió. Puede venir de una obligación, de un cliente concreto o de un problema que ya no existe. Solo se elimina cuando alguien con autoridad confirma que no hace falta.

## Plantilla de una fila por paso

Para no depender de la memoria, lleva a la sesión una tabla con estas columnas y rellénala en voz alta: número, disparador, quién, sistema, dato de entrada, dato de salida, condición de desvío, minutos de trabajo y espera. Si una celda queda vacía, anota «no lo sabemos». Es un resultado válido y se resuelve después mirando registros del sistema o preguntando a otra persona.

## El caso raro que descubre reglas

Cuando ya tengas el camino normal, somételo a casos incómodos. Para el ejemplo del presupuesto, pregunta:

- ¿Qué pasa si el cliente pide algo que no está en la tarifa?
- ¿Y si llega un domingo?
- ¿Y si el mismo cliente escribe dos veces?
- ¿Y si el comercial está de baja?
- ¿Y si la dirección no contesta en dos días?

Cada respuesta que empiece por «depende» o «ya lo vemos» es una regla pendiente. Anótala con un responsable de decidirla. No hace falta cerrarlas en la sesión, pero sí antes de construir.

## Medir sin vigilar a nadie

Los minutos del mapa suelen ser estimaciones. Para comprobar los dos o tres pasos que pesan, basta con que quien los ejecuta anote hora de inicio y fin de diez casos. Explica para qué sirve y deja que vea la tabla. Si la media medida es muy distinta de la estimada, usa la medida y anota la diferencia: suele señalar esperas internas que nadie contaba como parte de la tarea.

## Calcular la ganancia del mapa propuesto

Con las dos versiones, calcula el ahorro antes de elegir herramienta. En el ejemplo, pasar de 39 a 16 minutos por solicitud ahorra 23 minutos. Con 40 solicitudes al mes (supuesto) son 920 minutos, **15,3 horas**. Fíjate en que parte del ahorro viene de un formulario con campos obligatorios, que no necesita desarrollo. Separa en la tabla lo que se consigue organizando de lo que requiere construir: a veces lo primero ya justifica parar ahí.

## Cómo guardar el resultado

Guarda el mapa donde se vea y ponle fecha y versión. Cuando cambie un paso, se cambia el mapa antes que el flujo automatizado. Si nadie lo actualiza, en un año describirá una empresa que ya no existe y la próxima automatización partirá de supuestos falsos.

## Lo que un mapa no cuenta

Un mapa es una foto de un momento con pocos casos. Los procesos estacionales (cierre fiscal, matrículas) piden volver en otra época. Tampoco revela por sí solo por qué existe un paso; a veces hay una obligación detrás que conviene confirmar antes de eliminarlo.

Con el mapa hecho, puntúa el proceso en la [herramienta del Índice NODA](/herramientas/indice-noda/) o lee [qué automatizar primero](/recursos/que-automatizar-primero/). Nuestro [método de trabajo](/metodologia/) produce este mapa como primer entregable, y la [auditoría de procesos](/servicios/auditoria-de-procesos/) lo acompaña de medición en el puesto.

> [!CTA]
> Si prefieres que lo levantemos contigo, pide una [propuesta de diagnóstico](/diagnostico/).
