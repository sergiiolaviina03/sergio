---
titulo: Automatización en ecommerce: pedidos y posventa
slug: automatizacion-para-ecommerce
descripcion: Pedidos, stock, devoluciones y atención en una tienda online pequeña: qué automatizar primero, riesgos y el botón de desistimiento.
categoria: sector
cluster: sectores
keyword: automatizacion para ecommerce
intencion: resolver
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: webhooks-explicados, idempotencia-y-reintentos, whatsapp-business-automatizacion
---
En una tienda online pequeña, el orden suele ser este: primero que el pedido llegue a facturación y almacén sin copiarlo; después que el stock sea fiable; luego devoluciones y preguntas de «¿dónde está mi pedido?». Automatizar marketing antes de que la operativa sea fiable solo acelera las reclamaciones.

## El pedido, de extremo a extremo

```flujo
inicio: Pago confirmado por la pasarela
ok: Verificar firma y que no esté ya procesado
paso: Crear pedido, reservar stock y emitir factura
paso: Enviar al almacén o transportista
ok: Conciliar cobros, pedidos y envíos cada día
humano: Resolver direcciones, fraude o roturas de stock
fin: Seguimiento enviado al cliente
```

Los eventos de una pasarela pueden llegar repetidos o desordenados, así que el diseño necesita [webhooks verificados](/recursos/webhooks-explicados/) e [idempotencia](/recursos/idempotencia-y-reintentos/).

## Priorización

| Automatización | Cuándo compensa | Riesgo |
| --- | --- | --- |
| Pedido a facturación | Desde pocas decenas al día | Duplicados e IVA mal aplicado |
| Sincronización de stock | Si vende en varios canales | Sobreventa por desfase |
| Estado del envío | Muchas consultas repetidas | Datos de transportista atrasados |
| Devoluciones con formulario | Devoluciones frecuentes | Rechazar mal un derecho del cliente |
| Carritos abandonados | Volumen suficiente y consentimiento | Molestar y sanciones |
| Fichas de producto con IA | Catálogo grande | Atributos inventados |

## Ejemplo ficticio

Tienda con 900 pedidos al mes en web propia y un marketplace. Hoy alguien copia los del marketplace y ajusta stock por la tarde. La sincronización cada pocos minutos reduce la sobreventa, pero no la elimina: dos compras del último artículo pueden cruzarse. Mantén un colchón en referencias de alta rotación y un procedimiento de disculpa y reembolso.

## Devoluciones: lo legal primero

En la venta a distancia a consumidores de la UE existe un derecho de desistimiento, habitualmente de 14 días, con excepciones. Además, la Directiva (UE) 2023/2673 añade la obligación de una función de desistimiento en línea, con aplicación prevista desde el 19 de junio de 2026. Las fuentes consultadas indican que España no la había transpuesto a mediados de 2026 y que la Comisión abrió procedimiento de infracción. Comprueba el estado en el BOE y, en cualquier caso, facilita que desistir sea tan sencillo como comprar.

Automatiza el acuse con fecha y la etiqueta de envío. No automatices denegaciones: que las revise una persona.

## Marketing y comunicaciones

El artículo 21 de la LSSI exige autorización para comunicaciones comerciales, con la excepción de clientes para productos similares y siempre con baja sencilla. Un carrito abandonado de alguien que nunca compró no entra en esa excepción. Revisa cookies y consentimiento de seguimiento.

## Atención con IA

Sí a estado de pedido y preguntas de política, con datos del sistema. Que se identifique como IA y ofrezca una persona. No dejes que ofrezca descuentos o reembolsos por su cuenta: un cliente puede escribir instrucciones para forzarlo, el caso de la [inyección de instrucciones](/recursos/inyeccion-de-instrucciones/).

## Indicadores

- Pedidos sin intervención manual.
- Incidencias de sobreventa.
- Consultas de estado por cada 100 pedidos.
- Días medios hasta reembolso.
- Diferencias en la conciliación diaria.

## Antes de la campaña

Los picos rompen lo que funciona en marzo. Revisa los límites de las API, plan contratado en la plataforma de automatización, qué se hace si se llena la cola y quién está de guardia. Prueba con el doble de tu pico esperado en un entorno de pruebas.

Mira [ecommerce](/sectores/ecommerce/) y [comercios](/sectores/comercios/), la [demostración de inventario](/demos/13-inventario/) con datos ficticios y el departamento de [operaciones](/departamentos/operaciones/).

> [!LEGAL]
> Condiciones de venta, desistimiento, IVA entre países y cookies requieren revisión jurídica y fiscal.

## Fichas de producto con IA: con fuente

Si usas IA para redactar fichas, aliméntala solo con atributos de tu catálogo (material, medidas, compatibilidades) y prohíba añadir otros. Revisa una muestra y nunca publiques sin control afirmaciones sobre seguridad, salud o certificaciones: una característica inventada acaba en devoluciones y reclamaciones. Guarda qué texto se generó y quién lo aprobó.

## Fraude y direcciones

Las reglas sencillas ayudan: varios pedidos con la misma tarjeta y direcciones distintas, importes anómalos en un cliente nuevo o país de envío diferente al de facturación. Envía esos casos a revisión en lugar de anularlos solos, porque un falso positivo también es un cliente perdido.

## Por dónde empezar

Haz durante una semana la cuenta de cuántas veces se copia un dato a mano, cuántas consultas preguntan por el estado y cuántas devoluciones se gestionan por correo. La cifra más alta señala el primer flujo.

## La conciliación diaria

Es la automatización menos vistosa y una de las más valiosas. Cada mañana, compara cobros de la pasarela, pedidos de la tienda, facturas y envíos. La lista de diferencias muestra pedidos cobrados sin facturar, facturas sin cobro, envíos sin seguimiento y devoluciones sin reembolso. Asigna a una persona revisar esa lista, aunque algunos días esté vacía.

## Plataforma propia y marketplaces

Cada canal tiene su formato, sus plazos y sus condiciones. Define una sola fuente de verdad para el stock y los precios, y haz que los canales lean de ella, no unos de otros. Cuando dos sistemas pueden escribir el mismo dato, tarde o temprano se contradicen y nadie sabe cuál manda.

## Qué documentar

Deja escrito qué sistema manda en precio, stock y estado del pedido, qué se hace si la pasarela o el almacén no responden y cómo se reprocesa un pedido atascado. El día de la incidencia no habrá tiempo para averiguarlo.

## Ejemplo de conciliación diaria

Datos ficticios de un día: 42 cobros en la pasarela, 41 pedidos en la tienda y 40 facturas. Las diferencias son dos: un cobro sin pedido y un pedido sin factura. La primera suele ser un pago duplicado o un evento que no llegó; la segunda, un fallo en la facturación. Cada una va a una lista con responsable. En una semana con 2 diferencias diarias y 10 minutos cada una, son 100 minutos en cinco días laborables: poco frente a descubrirlas cuando el cliente reclama.

## Devoluciones con estados claros

| Estado | Qué significa | Quién actúa |
| --- | --- | --- |
| Solicitada | Consta la petición con fecha | Automático: acuse |
| En camino | El cliente ha enviado el paquete | Automático: seguimiento |
| Recibida e inspeccionada | Se revisa el estado | Persona |
| Reembolsada o rechazada | Decisión con motivo | Persona |

No dejes que el sistema cierre una devolución sin que alguien confirme la inspección. Mide los días desde la recepción hasta el reembolso.

## Errores que salen caros en campaña

- Sincronizar stock cada hora con muchas ventas por minuto.
- No tener un límite de ejecuciones suficiente y quedarse sin servicio a mitad.
- Enviar avisos de envío antes de que el transportista confirme.
- Aplicar descuentos que se suman por error.

Haz un simulacro una semana antes: pedidos de prueba en volumen, cortando a propósito una integración.

## Qué automatizar primero con poco volumen

Con 10 pedidos al día, el paso de pedido a factura y el seguimiento del envío suelen bastar, muchas veces con extensiones de tu plataforma. La sincronización entre canales aparece cuando hay más de uno. El asistente de atención llega cuando las preguntas repetidas pesan. Si algo ya lo hace tu plataforma, no lo reconstruyas. Para calcular si compensa, usa el método de [cálculo de ROI](/recursos/calcular-roi-automatizacion/), incluyendo el mantenimiento.

## Ficha de decisión para tu primer flujo

Escribe cuatro líneas antes de construir: qué dato se copia hoy, cuántas veces al día, qué pasa si se copia mal y quién lo revisará. Si la respuesta a la segunda es «cinco», quizá no compense; si es «ochenta» y los errores acaban en devoluciones, sí. Para ordenar varios candidatos, usa la guía de [qué automatizar primero](/recursos/que-automatizar-primero/), y para el inventario, la de [pedidos y stock](/recursos/automatizar-pedidos-e-inventario/). Un autónomo que vende solo puede encontrar un punto de partida en la [guía para micropymes](/recursos/automatizacion-para-autonomos-y-micropymes/).

## Antes de desarrollar nada

Cada plataforma de tienda tiene sus límites de API y sus aplicaciones. A menudo una extensión nativa resuelve más barato que un desarrollo.

> [!CTA]
> Dibujamos el recorrido de un pedido y señalamos dónde se copia a mano. [Pide presupuesto](/presupuesto/).

## Fuentes

- [OCU: botón de desistimiento](https://www.ocu.org/organizacion/prensa/notas-de-prensa/2026/normabotondesistimiento190626), consultado el 2026-12-28.
- [El Derecho: desistimiento online obligatorio](https://elderecho.com/contratar-en-un-clic-desistir-tambien-las-nuevas-reglas-del-derecho-de-desistimiento-online), consultado el 2026-12-28.
- [LSSI, Ley 34/2002 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758), consultado el 2026-12-28.
- [Stripe: webhooks, duplicados y orden](https://docs.stripe.com/webhooks), consultado el 2026-12-28.
