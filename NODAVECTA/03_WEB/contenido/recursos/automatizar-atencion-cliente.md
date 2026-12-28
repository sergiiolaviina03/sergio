---
titulo: Automatizar la atención al cliente con criterio
slug: automatizar-atencion-cliente
descripcion: Qué resolver solo, cuándo pasar a una persona, cómo avisar de que habla una máquina y qué medir para no empeorar el servicio.
categoria: guia
cluster: ventas-y-clientes
keyword: automatizar atención al cliente
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: automatizar-correo,rag-sobre-documentacion,reglamento-europeo-ia-pymes
---
Automatiza lo que es repetitivo, verificable y de bajo riesgo: estado de un pedido, horarios, cambios de cita, recogida de datos para una incidencia. Todo lo demás debe llegar pronto a una persona, con el contexto ya reunido. El indicador no es cuántas conversaciones evitas, sino cuántos problemas quedan resueltos.

## Qué sí y qué no

| Consulta | Automatizable | Condición |
|---|---|---|
| Horarios, direcciones | Sí | Información actualizada |
| Estado de pedido | Sí | Consulta al sistema real |
| Cambio de cita | Sí | Reglas claras y confirmación |
| Reclamación | Recogida de datos | Persona decide |
| Baja o devolución compleja | No decidir | Derivar |
| Salud, legal, dinero | No | Persona |

## El recorrido correcto

```flujo
inicio: El cliente escribe
paso: Informar de que responde un sistema
paso: Identificar la consulta
humano: Derivar si pide una persona
paso: Resolver con datos verificados
ok: Preguntar si quedó resuelto
fin: Registrar y cerrar o escalar
```

La salida hacia una persona debe estar visible desde el primer mensaje y no escondida tras tres intentos.

## Obligaciones de transparencia

Desde el 2 de agosto de 2026 se aplica el artículo 50.1 del Reglamento europeo de IA: los sistemas destinados a interactuar directamente con personas deben informarles de que hablan con una IA, salvo que sea evidente por el contexto. El paquete de simplificación (Ómnibus) aplazó obligaciones de alto riesgo, pero no esta. Aviso sugerido: «Soy un asistente automático de [empresa]. Puedo consultar tu pedido; para otra cosa te paso con una persona».

Además, la Ley 10/2025 de servicios de atención a la clientela obliga a las empresas de servicios básicos (agua, energía, transporte, correo, comunicaciones electrónicas, financieros) y a las que venden a consumidores con al menos 250 trabajadores, más de 50 millones de euros de facturación o un balance superior a 43 millones. Dan doce meses para adaptarse, plazo que vence a finales de diciembre de 2026. Entre otras cosas, prohíbe el contestador automático como medio exclusivo, exige poder pasar a una persona y fija para las llamadas y la atención personalizada un tiempo de respuesta inferior a tres minutos en el 95 % de los casos, en promedio. La mayoría de las pymes queda fuera, salvo que presten uno de esos servicios básicos. Confírmalo con un profesional.

## Ejemplo (hipotético)

600 consultas al mes; el 40 % son estado de pedido (240). Cada una a mano: 4 minutos, 960 minutos, **16 horas**. Con consulta automática, resolución del 75 % (180) sin persona y 25 % (60) derivadas a 3 minutos con el contexto ya reunido: 180 minutos, **3 horas**. Se liberan 13 horas al mes. El 75 % es supuesto; mídelo en el piloto.

## Base de conocimiento antes del chat

Si las respuestas no están escritas y actualizadas, el asistente improvisará. Redacta 20 preguntas con su respuesta oficial, asigna un responsable y revisa las que se quedan sin respuesta cada semana. Para documentos extensos existe la técnica de [búsqueda sobre documentación](/recursos/rag-sobre-documentacion/), que reduce pero no elimina errores: pide que cite la fuente.

## Errores

- Ocultar que es un bot.
- Obligar a repetir la información al derivar.
- Prometer reembolsos o plazos que solo una persona puede autorizar.
- Medir «contenciones» y felicitarse por clientes que se rindieron.
- Guardar conversaciones con datos sensibles sin necesidad ni plazo de borrado.

## Qué medir

Porcentaje resuelto confirmado, reapertura en 7 días, tiempo hasta persona y satisfacción breve. Compara con la línea base. Revisa semanalmente 20 conversaciones reales.

## Diseñar la derivación

La derivación es donde se gana o se pierde al cliente. La persona que recibe el caso debe ver la conversación completa, la identidad verificada, lo que ya se intentó y lo que pide. Define el horario: si no hay nadie, dilo y di cuándo contestarán; no simules que «un agente se está conectando».

## Verificar identidad antes de dar datos

Consultar el estado de un pedido con solo el número permite que un tercero vea datos ajenos. Pide al menos un segundo dato y limita lo que se muestra: estado y fecha, sin direcciones ni importes completos.

## Piloto acotado

Empieza con dos tipos de consulta, en un único canal, con revisión diaria durante las dos primeras semanas. Fija criterios de parada antes de lanzar: por ejemplo, una respuesta falsa sobre precios o plazos, o la tasa de reapertura por encima de la línea base. Si se cumple, se apaga y se corrige. Tener ese criterio escrito evita discutirlo en mitad de una crisis.

## Canal, horario y daño

### ¿Teléfono, web o mensajería?

Empieza por el canal con más consultas repetidas y menor riesgo. El chat web permite mostrar opciones y avisos con claridad; la voz añade errores de reconocimiento y pide pruebas propias.

### ¿Qué hago fuera de horario?

El asistente puede resolver lo verificable y recoger el resto con un compromiso de respuesta que se cumpla. Un formulario honesto es mejor que un chat que no entiende.

### ¿Se puede medir el daño?

En parte: reaperturas, quejas sobre el asistente, abandonos a mitad y conversaciones en las que se pide una persona varias veces. Lee una muestra cada semana; las cifras solas no muestran el tono.

## Antes de abrirlo al público

Repasa esta lista con quien atiende hoy:

- [ ] El aviso de que se habla con un sistema aparece al principio.
- [ ] La salida hacia una persona funciona y se ha probado fuera de horario.
- [ ] Cada respuesta frecuente tiene un responsable de mantenerla.
- [ ] Hay un interruptor para desactivarlo y el equipo sabe usarlo.

## Las frases que marcan cuándo derivar

No basta con un botón. Escribe las señales que envían el caso a una persona sin más preguntas: el cliente pide hablar con alguien, repite la misma duda dos veces, menciona un problema de salud, seguridad o dinero, amenaza con darse de baja o usa insultos. La lista se revisa con las conversaciones reales. Cuando se derive, el asistente debe decir qué pasará y en qué plazo, no solo «un momento».

## Guion de una buena derivación

Ejemplo ficticio:

- Asistente: «Para cambiar la dirección de un pedido ya enviado necesito pasarte con una persona. Te paso el número de pedido y lo que me has contado, para que no tengas que repetirlo. Responden de lunes a viernes de 9 a 18 h; si escribes ahora, te contestan mañana antes de las 11».

Incluye motivo, contexto transferido, horario y compromiso. Si no puedes cumplir el compromiso, no lo pongas.

## Calcular el coste de una respuesta errónea

El cálculo de ahorro de tiempo debe restar los errores. Con el ejemplo de 180 consultas resueltas sin persona, si un 3 % (supuesto) recibe una respuesta incorrecta son unas 5 al mes. Si arreglar cada una cuesta 15 minutos y una disculpa, son 75 minutos, que se restan de las 13 horas liberadas. Más importante que ese tiempo es la confianza: una sola respuesta falsa sobre una devolución puede pesar más que muchas correctas. Por eso las respuestas sobre dinero y plazos deben salir de datos verificados y no de texto generado libremente.

## Accesibilidad y alternativas

No todos los clientes pueden o quieren usar un chat. Mantén un teléfono o un correo visibles, letra legible y opciones que funcionen con teclado y lectores de pantalla si ofreces un chat web. Pide solo los datos necesarios para la consulta: para informar de un horario no hace falta el nombre.

## Quién mantiene las respuestas

Cada respuesta frecuente necesita dueño y fecha de revisión. Cuando cambian precios, horarios o políticas, el cambio se hace en la fuente antes de anunciarlo. Un asistente que repite una tarifa antigua crea más trabajo que el que ahorra. Para consultas sobre documentos largos, la [búsqueda sobre documentación](/recursos/rag-sobre-documentacion/) exige el mismo cuidado con las versiones.

## Qué no debe hacer el asistente

Los asistentes de IA pueden afirmar cosas falsas con seguridad. No deben modificar pedidos, devolver dinero ni acceder a datos de otro cliente sin verificación de identidad. Con poco volumen, una buena plantilla y un horario claro suelen bastar.

Prueba la [demo de asistente documental](/demos/07-asistente-documental/) con datos ficticios y lee sobre el [Reglamento de IA para pymes](/recursos/reglamento-europeo-ia-pymes/). Ver también [atención al cliente](/departamentos/atencion-cliente/).

## Fuentes

- Reglamento (UE) 2024/1689, artículo 50: https://eur-lex.europa.eu/eli/reg/2024/1689/oj (consultado el 28-12-2026).
- Análisis de la aplicación de las obligaciones de transparencia: https://www.goodwinlaw.com/en/insights/publications/2026/08/alerts-technology-dpc-eu-ai-act-transparency-obligations-now-in-force (consultado el 28-12-2026).
- Ley 10/2025, de 26 de diciembre: https://www.boe.es/eli/es/l/2025/12/26/10 (consultado el 28-12-2026).

> [!CTA]
> Apunta las 20 preguntas que más recibes y [envíanoslas](/contacto/): te diremos cuáles pueden resolverse solas.
