---
titulo: Automatizar recordatorios de cobro sin dañar relaciones
slug: automatizar-recordatorios-de-cobro
descripcion: Secuencia de avisos antes y después del vencimiento, excepciones, textos y límites legales de la morosidad entre empresas.
categoria: tutorial
cluster: finanzas
keyword: automatizar recordatorios de cobro
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: automatizar-facturas,excepciones-en-automatizacion,automatizar-correo
---
Un buen sistema de recordatorios avisa antes del vencimiento, insiste con tono creciente después, **se detiene en cuanto consta el pago** y deja fuera a quien tiene una disputa abierta. Se puede montar con tu programa de facturación y la conciliación bancaria. Lo delicado son las excepciones, no los envíos.

## Datos necesarios

Para cada factura: cliente, contacto de administración, importe, vencimiento, estado (pendiente, pagada, en disputa, pago parcial) y si el cliente tiene condiciones especiales. Sin conciliación al día, reclamarás facturas ya cobradas, el peor resultado posible.

## La secuencia

| Momento | Canal | Tono | Quién |
|---|---|---|---|
| 7 días antes | Correo | Recordatorio amable | Automático |
| Día del vencimiento | Correo | Confirmar datos de pago | Automático |
| +7 días | Correo | Petición clara y factura adjunta | Automático |
| +15 días | Correo y llamada | Firme y concreto | Persona |
| +30 días | Carta o burofax | Formal | Dirección |

```flujo
inicio: Cada mañana, revisar vencimientos
paso: Cruzar con cobros del banco
humano: Excluir disputas y clientes especiales
paso: Enviar el aviso que corresponda
ok: Registrar envío en la ficha
fin: Escalar a persona a los 15 días
```

## Un texto que funciona

«Hola, [nombre]: la factura [número] de [importe] venció el [fecha] y no vemos el pago. Si ya has hecho el pago, envíanos el justificante y disculpa. Si hay algún problema con la factura, dínoslo y lo revisamos. Datos de pago: [IBAN].»

Incluye siempre una vía para discutir la factura. Muchos impagos esconden un error de entrega o de precio.

## Qué dice la ley entre empresas

Según la Ley 3/2004 de morosidad, a falta de pacto el plazo de pago es de 30 días naturales desde la recepción de mercancías o la prestación; las partes pueden ampliarlo, pero sin superar 60 días naturales. Al incurrir en mora, el acreedor puede cobrar 40 euros fijos por costes de cobro, además de los costes acreditados que excedan esa cantidad, y el interés de demora (el pactado o, en su defecto, el tipo del BCE más 8 puntos; en el segundo semestre de 2026, el 10,40 %). Comprueba el tipo vigente del semestre antes de calcular: se publica cada seis meses. Esta ley regula operaciones entre empresas y con Administraciones, no las ventas a consumidores.

Hay en tramitación propuestas para reformar los plazos; a la fecha de este artículo aplica lo anterior. No es asesoramiento jurídico.

## Ejemplo de interés (hipotético)

Factura de 3.000 € con 45 días de retraso, al 10,40 % anual: 3.000 × 0,104 × 45 / 365 = **38,47 €**. Más los 40 € fijos, 78,47 € reclamables. En la práctica, decide si cobrarlos: a un buen cliente con un despiste, quizá no. Que sea decisión de una persona, no del sistema.

## Errores que dañan la relación

- Enviar después de que ya hayan pagado.
- Reclamar a la persona equivocada (compras en lugar de administración).
- Usar el mismo texto para el primer olvido y el cuarto.
- Amenazar en un aviso automático.
- No registrar la respuesta: el sistema insiste aunque prometieran pagar el viernes.
- Enviar a deshora o varias veces por duplicado.

## Medir

Días medios de cobro, importe vencido por tramos y porcentaje de facturas que requieren llamada. Toma la cifra antes de activar. Si no mejora en tres meses, revisa plazos, facturas tardías o condiciones: el recordatorio no corrige una venta mal cerrada.

## Estados que el sistema debe entender

| Estado | Efecto |
|---|---|
| Pendiente | Sigue la secuencia |
| Prometido pago con fecha | Se pausa hasta esa fecha |
| Disputa | Se detiene y avisa a ventas |
| Pago parcial | Recalcula y reclama el resto |
| Acuerdo de plazos | Secuencia propia por cuotas |
| Cobrada | Cierra y no envía más |

Registrar la promesa de pago es lo que separa un recordatorio útil de uno que irrita.

## Prueba antes de enviar de verdad

Ejecuta el proceso un mes generando los mensajes sin enviarlos y revísalos uno a uno. Comprueba que ningún cliente con disputa aparece, que los importes coinciden y que los nombres son correctos. Cuando lo actives, hazlo primero con los avisos previos al vencimiento, que son los de menor riesgo, y añade los siguientes tramos cuando el primero funcione. Deja un interruptor para detener todos los envíos a la vez si la conciliación falla.

## Decisiones que te tocará tomar

### ¿Cobrar siempre los 40 euros?

Es un derecho en operaciones entre empresas cuando hay mora, pero ejercerlo es una decisión comercial. Define una política: por ejemplo, reclamarlo a partir del segundo retraso o de cierto importe, y déjala por escrito para aplicarla igual a todos.

### ¿Puedo usar mensajería instantánea?

Solo con datos de contacto facilitados para ese fin y con un tono prudente. El correo deja un rastro más claro. No envíes importes ni datos a un número sin confirmar.

### ¿Qué hago si el cliente no responde nunca?

La automatización termina en el aviso a una persona con el expediente completo: facturas, envíos y respuestas. De ahí en adelante decide dirección, con asesoramiento si procede.

## Lista antes de activar

Con administración delante:

- [ ] La conciliación está al día antes de cada envío.
- [ ] Las disputas y promesas de pago pausan la secuencia.
- [ ] Los textos han sido leídos por alguien que trata con los clientes.
- [ ] Cada envío queda registrado en la ficha.

## Pago parcial y otros casos límite

Los problemas no vienen de la factura sencilla. Decide antes qué ocurre en estos casos:

- **Pago parcial:** se descuenta lo cobrado y el aviso menciona solo el resto, con la referencia de la factura.
- **Varias facturas vencidas del mismo cliente:** un solo mensaje con la lista, no cinco correos el mismo día.
- **Abono pendiente de aplicar:** resta antes de reclamar; si no, reclamarás un importe que ya no existe.
- **Cliente que responde «ya está pagado» sin justificante:** pausa de unos días y comprobación en el banco.
- **Factura con fecha de vencimiento mal registrada:** corrige el origen, no el mensaje.

Cada caso se prueba con datos ficticios antes de activar el envío.

## Cuánto pesa la mora, con números

Ejemplo hipotético de una empresa con 20.000 € vencidos de media y un retraso medio de 30 días. Si la financiación de ese dinero cuesta un 8 % anual (supuesto), son 20.000 × 0,08 × 30 / 365 = **131,51 €** al mes. No es mucho comparado con el riesgo de que una factura no se cobre nunca: el motivo para avisar pronto es detectar antes la disputa o la insolvencia, no el interés. Si además el recordatorio consigue reducir el retraso medio a 20 días, el dinero vencido baja en proporción solo si las ventas y las condiciones se mantienen.

## Qué medir en las primeras semanas

| Indicador | Cómo se calcula |
|---|---|
| Vencido a más de 30 días | Suma de importes pendientes con esa antigüedad |
| Respuestas al aviso | Mensajes contestados entre enviados |
| Avisos a facturas ya cobradas | Debe ser cero |
| Disputas detectadas | Facturas pausadas por desacuerdo |

El tercero es el que más confianza destruye. Si ocurre una vez, detén los envíos, revisa la conciliación y escribe al cliente a mano.

## Quién firma el mensaje

Un correo de «sistema» se ignora más que uno con nombre y teléfono de una persona de administración. Que la automatización prepare y envíe, pero que la respuesta llegue a alguien. Y cuando el cliente pregunta, la persona debe ver en un solo sitio qué avisos ha recibido, cuándo y con qué texto. Para las facturas que alimentan el proceso, mira [cómo automatizar su entrada](/recursos/automatizar-facturas/).

## Dónde acaba la automatización

No sustituye a la reclamación judicial ni decide a quién dejar de servir. Para particulares hay normas de consumo y protección de datos específicas. La automatización tampoco debe compartir la situación de impago con terceros sin base legal.

Lee [automatizar correo](/recursos/automatizar-correo/), mira la demo de [conciliación](/demos/09-conciliacion/) (datos ficticios) y nuestros [departamentos de administración](/departamentos/administracion/).

## Fuentes

- Ley 3/2004, texto consolidado: https://www.boe.es/buscar/act.php?id=BOE-A-2004-21830 (consultado el 28-12-2026).
- Resolución sobre el tipo de interés de demora, segundo semestre 2026: https://boe.es/boe/dias/2026/07/01/pdfs/BOE-A-2026-14327.pdf (consultado el 28-12-2026).

> [!CTA]
> ¿Cuánto tienes vencido hoy? Trae ese dato a la [conversación inicial](/contacto/).
