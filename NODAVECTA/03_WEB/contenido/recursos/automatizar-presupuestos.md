---
titulo: Cómo automatizar presupuestos sin perder control
slug: automatizar-presupuestos
descripcion: Catálogo de precios, reglas de descuento, generación de documentos, aprobación y seguimiento, con ejemplo de margen calculado.
categoria: tutorial
cluster: ventas-y-clientes
keyword: automatizar presupuestos
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: automatizar-crm-ventas,mapear-un-proceso,automatizar-informes
---
Para automatizar presupuestos necesitas antes un catálogo de precios limpio y reglas escritas sobre descuentos y condiciones. Con eso, un formulario recoge los datos, el sistema calcula y genera el documento, una persona aprueba lo que se sale de rango y el seguimiento queda programado. Sin catálogo, solo automatizas la tipografía.

## Requisito previo: el catálogo

Una tabla con código, descripción, unidad, coste, precio de venta, IVA y fecha de vigencia. Una sola fuente. Si cada comercial tiene su hoja, decide cuál manda y retira las otras. Anota quién puede cambiar precios.

## Los pasos

```flujo
inicio: Solicitud del cliente
paso: Formulario con datos obligatorios
paso: Calcular con la tarifa vigente
humano: Aprobar descuentos fuera de rango
paso: Generar PDF con plantilla
ok: Revisión del comercial antes de enviar
fin: Seguimiento a los cinco días
```

1. **Recoger:** datos del cliente y del trabajo, con campos obligatorios.
2. **Calcular:** precio por línea desde el catálogo; nunca tecleado.
3. **Controlar:** margen mínimo y descuento máximo sin aprobación.
4. **Generar:** documento con número correlativo, validez, condiciones y exclusiones.
5. **Seguir:** tarea en el CRM o el calendario.

## Ejemplo de cálculo (hipotético)

| Línea | Uds. | Coste ud. | Precio ud. | Coste | Venta |
|---|---|---|---|---|---|
| Material | 10 | 30 € | 45 € | 300 € | 450 € |
| Mano de obra (h) | 6 | 22 € | 40 € | 132 € | 240 € |
| Desplazamiento | 1 | 25 € | 35 € | 25 € | 35 € |
| **Total** | | | | **457 €** | **725 €** |

Margen: 725 − 457 = 268 €, un 36,97 % sobre venta. Si el comercial aplica un 15 % de descuento: venta 616,25 €, margen 159,25 €, un **25,84 %**. El descuento del 15 % ha reducido el margen en 108,75 €, un 40,6 % menos. Con un margen mínimo del 30 %, el sistema debe pedir aprobación. Con IVA del 21 % sobre 616,25 €, el total sería 745,66 €.

## Reglas que conviene escribir

| Situación | Regla de ejemplo |
|---|---|
| Descuento hasta 5 % | Automático |
| Más de 5 % o margen < 30 % | Aprueba dirección |
| Cliente con deuda vencida | Aviso al comercial |
| Partida no catalogada | Presupuesto manual |
| Validez | 30 días y caducidad visible |

Las cifras son ejemplos: fija las tuyas.

## Errores frecuentes

- Precios copiados en la plantilla que nadie actualiza.
- Numeración que se repite cuando dos personas generan a la vez.
- Enviar sin que nadie lea el resultado.
- Olvidar exclusiones: el cliente entiende incluido lo que no está.
- No controlar versiones y negociar sobre una oferta antigua.

## Qué no automatizar

La estimación de un trabajo atípico, la decisión de aceptar un proyecto poco rentable por razones comerciales y el precio de un cliente estratégico. El sistema puede preparar el borrador y mostrar el margen; decide una persona. Si usas IA para redactar la memoria descriptiva, revisa cifras y compromisos: puede inventar plazos o garantías.

## Cómo medir

Tiempo entre solicitud y envío, porcentaje con datos completos al primer intento, tasa de aceptación y margen medio aprobado. Sin estas cifras antes del cambio, no podrás decir si el problema era la lentitud.

## Plantilla: qué debe llevar siempre

| Elemento | Motivo |
|---|---|
| Número y fecha | Trazabilidad |
| Validez | Evita que te pidan precios antiguos |
| Alcance y exclusiones | Previene disputas |
| Base, IVA y total | Claridad |
| Forma y plazo de pago | Conecta con el cobro posterior |
| Plazo de ejecución | Gestiona expectativas |
| Versión | Saber cuál se aceptó |

## El seguimiento, la parte olvidada

Programa una tarea a los 5 días y otra a los 15. El mensaje debe aportar algo: resolver dudas o proponer una alternativa, no solo preguntar «¿lo has visto?». Al cerrar, exige el motivo (precio, plazo, sin respuesta, competidor). En tres meses sabrás si pierdes por lo que crees.

## Implantación gradual

Empieza por un tipo de trabajo frecuente y estandarizado. Genera durante dos semanas presupuestos en paralelo con los manuales y compara importes línea a línea. Cualquier diferencia revela un precio desactualizado o una regla que vivía en la cabeza de alguien. Solo cuando coincidan, retira el método antiguo para ese tipo de trabajo, y pasa al siguiente.

## Dudas sobre precios, IA y firma

### ¿Puede la IA calcular el precio?

No conviene. Que calculen reglas sobre el catálogo, con resultados reproducibles. La IA puede ayudar a extraer de un correo qué pide el cliente o a redactar el texto descriptivo, siempre con revisión de cifras y compromisos.

### ¿Cómo gestiono cambios de tarifa?

Cada línea del catálogo lleva fecha de inicio y fin. El presupuesto enviado guarda los precios con los que se emitió; si caduca, se genera uno nuevo en lugar de editar el antiguo.

### ¿Firma electrónica?

Ayuda a cerrar y dejar constancia, sobre todo en importes altos. Comprueba qué nivel de firma necesitas y pide consejo si el contrato es relevante.

### ¿Cuánto cuesta implantarlo?

Depende del estado del catálogo. Ordenar tarifas suele llevar más tiempo que programar, y ese trabajo es tuyo.

## Lista antes de enviar el primero

Verifica con un comercial y con administración:

- [ ] Los precios coinciden con la tarifa vigente.
- [ ] El IVA es el que corresponde a cada línea.
- [ ] La numeración no se repite con dos usuarios a la vez.
- [ ] El descuento fuera de rango queda bloqueado hasta aprobarse.
- [ ] Las condiciones y exclusiones son las actuales.
- [ ] El documento se ve bien en el móvil del cliente.
- [ ] Queda copia enviada asociada a la ficha del cliente.

## Casos que la regla no cubre

Antes de dar el flujo por terminado, prueba estos:

| Caso | Riesgo | Respuesta |
|---|---|---|
| Cantidad cero o negativa | Total absurdo | Bloquear en el formulario |
| Partida descatalogada | Precio antiguo | Avisar y exigir sustituta |
| Dos tarifas con fechas solapadas | Precio imprevisible | Regla de prioridad escrita |
| Descuento por línea y global | Descuento doble | Fijar cuál se aplica primero |
| IVA distinto en la misma oferta | Total mal calculado | Cálculo por línea |
| Cliente con condiciones especiales | Precio incorrecto | Ficha de condiciones con vigencia |

El descuento doble es el más frecuente y el menos visible. Si aplicas un 10 % por línea y un 5 % global, el efecto conjunto es 1 − 0,90 × 0,95 = 14,5 %, no 15 %; con un margen ajustado esa diferencia importa.

## Cómo comprobar el margen mínimo

El precio mínimo de una oferta que respete un margen M sobre venta es coste / (1 − M). Con el coste del ejemplo, 457 €, y un margen del 30 %, el mínimo es 457 / 0,70 = **652,86 €**. Si el comercial intenta vender por debajo, el sistema no calcula más: pide aprobación y muestra cuánto falta. Es más útil que mostrar un porcentaje, porque dice qué número hay que cambiar.

## La versión que se acepta

Cuando hay negociación aparecen versiones. Numera cada una y guarda qué cambió. Al aceptar, el sistema marca la versión aceptada y bloquea las anteriores. El pedido, la factura y el cobro deben salir de esa versión, no de la última editada. Si hay discrepancia al facturar, se revisa la versión aceptada y la conversación asociada.

## Qué entregar al cliente

El documento debe poder leerse en un móvil: total visible arriba, qué incluye y qué no en lenguaje llano, plazo de validez y cómo aceptar. Los clientes que no entienden qué compran preguntan más o no contestan. Prueba el documento con una persona ajena al sector: si no puede decir en un minuto cuánto cuesta y qué recibe, revisa la plantilla.

## Seguimiento con motivo de pérdida

Usa una lista cerrada de motivos y un campo libre opcional. Al cabo de tres meses, cuenta. Si de 20 ofertas perdidas (ejemplo) 11 son «sin respuesta», el problema es el seguimiento o la claridad, no el precio. Cambia una cosa cada vez y mide otros tres meses: así sabes qué la provocó.

## Cuándo la regla no alcanza

Los sectores con precios que varían a diario (materias primas, combustible) necesitan actualización frecuente o revisión manual. Y si vendes servicios muy a medida, la automatización útil es la plantilla y el seguimiento, no el cálculo.

Prueba la [demo de presupuestos](/demos/03-presupuestos/) con datos ficticios. Lee [CRM y ventas](/recursos/automatizar-crm-ventas/) y, antes de nada, [mapea el proceso](/recursos/mapear-un-proceso/). Si tu flujo es más complejo, mira [automatización a medida](/servicios/automatizacion-a-medida/).

> [!CTA]
> Envíanos tres presupuestos reales anonimizados en [presupuesto](/presupuesto/) y te mostramos qué reglas faltan.
