---
titulo: IA o reglas: qué usar en cada paso del proceso
slug: ia-o-reglas
descripcion: Las reglas son baratas y predecibles; la IA interpreta lo desordenado. Cómo repartir el trabajo entre ambas y dónde poner a una persona.
categoria: guia
cluster: ia
keyword: cuando usar inteligencia artificial o reglas
intencion: informarse
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: agentes-de-ia-para-empresas, ocr-facturas, inyeccion-de-instrucciones
---
Usa reglas siempre que puedas escribir la condición en una frase sin ambigüedad: «si el importe supera 3.000 €, pide aprobación». Usa IA cuando la entrada sea lenguaje libre o documentos variables: «este correo, ¿es una queja, un pedido o una duda de facturación?». La mayoría de procesos necesitan las dos cosas, y el error caro es usar un modelo para decidir algo que una comparación resolvía.

## Tres preguntas para decidir

1. ¿Dos personas competentes darían siempre la misma respuesta con los mismos datos? Si es así, es una regla.
2. ¿La entrada tiene formato fijo? Si no, la IA puede convertirla en datos estructurados.
3. ¿Qué cuesta equivocarse? Si mucho, el resultado de la IA es una propuesta, no una acción.

## Comparativa honesta

| Aspecto | Reglas | Modelo de IA |
| --- | --- | --- |
| Mismo dato, mismo resultado | Sí | No garantizado |
| Entrada libre | Mal | Bien |
| Coste por ejecución | Casi nulo | Por consumo |
| Explicar una decisión | Directo | Aproximado |
| Mantenimiento | Actualizar condiciones | Vigilar calidad, cambios de modelo y de instrucciones |
| Forma de fallar | Se detiene o no entra en ninguna condición | Responde con seguridad algo incorrecto |

La última fila es la importante. Una regla que no sabe qué hacer lo dice; un modelo puede inventar.

## El patrón que mejor funciona: IA para leer, reglas para decidir

```flujo
inicio: Correo de un cliente
paso: La IA extrae motivo, pedido y urgencia en campos fijos
ok: Regla: el número de pedido existe en el sistema
ok: Regla: importe y plazo dentro de la política
humano: Caso dudoso, sensible o fuera de política
paso: Regla: asignar y responder con plantilla
fin: Registro de la decisión y de quién la tomó
```

La IA no decide la devolución: identifica que se pide una devolución del pedido 4512. La política la aplica una condición que cualquiera puede leer y cambiar. Así se prueba cada parte por separado y se sabe dónde falló.

## Ejemplo ficticio con números

Un comercio recibe 600 correos al mes. Con reglas por palabras clave, «no me ha llegado el pedido» y «me llegó roto» se confunden con facilidad. Con un clasificador de IA y una lista cerrada de cinco categorías más «no lo sé», la clasificación mejora, pero hay que medirlo, no suponerlo:

- Reúne 100 correos reales anonimizados y etiquétalos a mano.
- Pasa el clasificador y cuenta aciertos por categoría, no solo el total.
- Decide qué categorías pueden tratarse solas y cuáles siempre revisa alguien.
- Repite la medición cuando cambie el modelo o las instrucciones.

Si la categoría «reclamación legal» aparece dos veces en cien, el acierto global no dice nada sobre ella. Trátala siempre a mano.

## Señales de que no hace falta IA

- El dato ya viene en un campo de un formulario o una API.
- Se puede exigir el formato en origen: un desplegable en vez de texto libre.
- Lo que se busca es un código con estructura fija, como un número de pedido.
- El volumen es tan bajo que una persona tarda menos en hacerlo que en revisar.

## Señales de que las reglas se han quedado cortas

- La lista de excepciones crece cada semana.
- El texto del cliente decide el camino.
- Cada proveedor manda el documento con un diseño distinto.

## Condiciones que no conviene olvidar

Si la decisión afecta de forma significativa a una persona y se toma solo por medios automatizados, el artículo 22 del RGPD reconoce derechos específicos, con excepciones y garantías como la intervención humana. Y el Reglamento europeo de IA clasifica como de alto riesgo, entre otros, ciertos usos en empleo y en acceso a servicios esenciales. Lee [Reglamento de IA para pymes](/recursos/reglamento-europeo-ia-pymes/) antes de automatizar selección de personal o puntuaciones de clientes.

Además, todo texto que entra a un modelo puede contener instrucciones maliciosas: mira [inyección de instrucciones](/recursos/inyeccion-de-instrucciones/).

## Cómo presupuestar la parte de IA

Suma consumo del modelo, tiempo de revisión humana y tiempo de medición. La revisión suele ser la partida mayor y la que se olvida. Si la persona tiene que rehacer la mitad de las propuestas, no hay ahorro.

Puedes probar el reparto en la demostración de [clasificación de correos](/demos/02-correos/), con datos ficticios, o ver el servicio de [inteligencia artificial](/servicios/inteligencia-artificial/). El [selector](/herramientas/selector/) ayuda a situar un proceso concreto.

## Cómo se escribe una buena regla

Antes de recurrir a la IA, intenta formalizar. Una regla útil tiene condición, acción y salida para lo que no encaje:

- **Condición**: importe mayor de 3.000 € y proveedor con menos de seis meses de antigüedad.
- **Acción**: enviar a aprobación del responsable.
- **Si falta un dato**: detener y avisar, nunca asumir.

Guárdalas en una tabla que el negocio pueda leer, con fecha y autor de cada cambio. Las reglas escondidas dentro de un flujo que nadie abre envejecen mal.

## El coste de equivocarse, por tipo de tarea

| Tarea | Error posible | Control recomendado |
| --- | --- | --- |
| Etiquetar correos | Llega a la persona equivocada | Reasignación fácil y muestreo |
| Extraer datos de documentos | Importe mal leído | Validaciones aritméticas |
| Redactar una respuesta | Promesa que no puede cumplir | Revisión antes de enviar |
| Decidir un reembolso | Dinero o trato injusto | Regla más aprobación |
| Puntuar a una persona | Daño y riesgo legal | No automatizar sin análisis específico |

Cuanto más abajo en la tabla, menos autonomía. Este criterio es más útil que preguntar qué modelo es mejor, porque el mejor modelo también se equivoca y la diferencia está en qué ocurre después.

## Coste que crece con el volumen

El consumo de un modelo depende del tamaño del texto que lee y escribe. Recortar el historial innecesario, usar reglas para descartar lo trivial antes de llamar al modelo y reservar los modelos grandes para los casos difíciles reduce la factura sin perder calidad.

## Un ejemplo resuelto paso a paso

Un comercio ficticio recibe solicitudes de devolución por correo. La política es: se acepta en los 14 días siguientes a la entrega, con el producto sin usar, y los pedidos superiores a 200 € los revisa una persona.

1. **IA:** lee el correo y devuelve un número de pedido, el motivo entre cuatro opciones y si el cliente dice que no lo ha usado.
2. **Regla:** comprueba que el pedido existe y que la entrega fue hace 14 días o menos.
3. **Regla:** si el importe es de 200 € o más, o falta el número, va a una persona.
4. **Acción:** la regla genera la respuesta desde una plantilla. No hay texto libre generado sobre dinero.

El modelo puede equivocarse al leer, pero no puede conceder una devolución fuera de política: eso lo decide la condición. La prueba se hace con correos inventados que incluyen dos pedidos en un mismo mensaje, fechas relativas («la semana pasada») y números mal escritos.

## Cómo se mide la parte de IA

Para cada campo extraído, anota aciertos sobre 100 casos. Ejemplo ficticio: número de pedido, 97 de 100; motivo, 88; «sin usar», 74. Con esos datos, la decisión sobre «sin usar» no se toma sola: se pregunta al cliente con un formulario. El objetivo no es un porcentaje alto, sino saber en qué campo se puede confiar.

## Errores típicos al repartir

- Pedir al modelo que aplique la política completa en una sola instrucción.
- Guardar reglas dentro del texto de las instrucciones, donde nadie las revisa.
- No dar una salida «no lo sé», lo que fuerza respuestas inventadas.
- Medir en ejemplos limpios y desplegar con correos reales.

## Cuándo volver a las reglas

Si, al cabo de unos meses, casi todos los casos se agrupan en tres patrones, escríbelos como reglas y reserva el modelo para el resto. Es más barato, más rápido y más fácil de explicar. El camino inverso también ocurre: si las reglas crecen sin parar, un paso de lectura con IA puede sustituir veinte condiciones frágiles. Revísalo cada trimestre, igual que revisas [las excepciones](/recursos/excepciones-en-automatizacion/).

## Sin cifras genéricas

No damos porcentajes de acierto genéricos porque dependen de tus textos, tu idioma y tus categorías. Cualquier cifra sin medición sobre tus datos es publicidad.

> [!CTA]
> Trae diez ejemplos reales, sin datos personales, y marcamos qué se resuelve con reglas y qué necesita IA. [Hablemos](/contacto/).

## Fuentes

- [RGPD, artículo 22](https://gdpr-info.eu/art-22-gdpr/), consultado el 2026-12-28.
- [Reglamento (UE) 2016/679 en EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:32016R0679), consultado el 2026-12-28.
- [Comisión Europea: marco normativo de la IA](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai), consultado el 2026-12-28.
