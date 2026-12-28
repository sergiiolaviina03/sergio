---
titulo: Automatización en ecommerce: pedidos y posventa
slug: automatizacion-para-ecommerce
descripcion: Pedidos, stock, devoluciones y atención en una tienda online pequeña: qué automatizar primero, riesgos y el botón de desistimiento.
categoria: sector
cluster: sectores
keyword: automatizacion para ecommerce
intencion: resolver
fecha: 2026-12-28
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

Tienda con 900 pedidos al mes en web propia y un marketplace. Hoy alguien copia los del marketplace y ajusta stock por la tarde. La sincronización cada pocos minutos reduce la sobreventa, pero no la elimina: dos compras del último artículo pueden cruzarse. Mantenga un colchón en referencias de alta rotación y un procedimiento de disculpa y reembolso.

## Devoluciones: lo legal primero

En la venta a distancia a consumidores de la UE existe un derecho de desistimiento, habitualmente de 14 días, con excepciones. Además, la Directiva (UE) 2023/2673 añade la obligación de una función de desistimiento en línea, con aplicación prevista desde el 19 de junio de 2026. Las fuentes consultadas indican que España no la había transpuesto a mediados de 2026 y que la Comisión abrió procedimiento de infracción. Compruebe el estado en el BOE y, en cualquier caso, facilite que desistir sea tan sencillo como comprar.

Automatice el acuse con fecha y la etiqueta de envío. No automatice denegaciones: que las revise una persona.

## Marketing y comunicaciones

El artículo 21 de la LSSI exige autorización para comunicaciones comerciales, con la excepción de clientes para productos similares y siempre con baja sencilla. Un carrito abandonado de alguien que nunca compró no entra en esa excepción. Revise cookies y consentimiento de seguimiento.

## Atención con IA

Sí a estado de pedido y preguntas de política, con datos del sistema. Que se identifique como IA y ofrezca persona. No deje que ofrezca descuentos o reembolsos por su cuenta: un cliente puede escribir instrucciones para forzarlo, el caso de la [inyección de instrucciones](/recursos/inyeccion-de-instrucciones/).

## Indicadores

- Pedidos sin intervención manual.
- Incidencias de sobreventa.
- Consultas de estado por cada 100 pedidos.
- Días medios hasta reembolso.
- Diferencias en la conciliación diaria.

## Antes de la campaña

Los picos rompen lo que funciona en marzo. Revise límites de las API, plan contratado en la plataforma de automatización, qué se hace si se llena la cola y quién está de guardia. Pruebe con el doble de su pico esperado en un entorno de pruebas.

Vea [ecommerce](/sectores/ecommerce/) y [comercios](/sectores/comercios/), la demostración de inventario con datos ficticios y el departamento de operaciones.

> [!LEGAL]
> Condiciones de venta, desistimiento, IVA entre países y cookies requieren revisión jurídica y fiscal.

## Fichas de producto con IA: con fuente

Si usa IA para redactar fichas, aliméntela solo con atributos de su catálogo (material, medidas, compatibilidades) y prohíba añadir otros. Revise una muestra y nunca publique sin control afirmaciones sobre seguridad, salud o certificaciones: una característica inventada acaba en devoluciones y reclamaciones. Guarde qué texto se generó y quién lo aprobó.

## Fraude y direcciones

Las reglas sencillas ayudan: varios pedidos con la misma tarjeta y direcciones distintas, importes anómalos en un cliente nuevo o país de envío diferente al de facturación. Envíe esos casos a revisión en lugar de anularlos solos, porque un falso positivo también es un cliente perdido.

## Por dónde empezar

Haga durante una semana la cuenta de cuántas veces se copia un dato a mano, cuántas consultas preguntan por el estado y cuántas devoluciones se gestionan por correo. La cifra más alta señala el primer flujo.

## La conciliación diaria

Es la automatización menos vistosa y una de las más valiosas. Cada mañana, compare cobros de la pasarela, pedidos de la tienda, facturas y envíos. La lista de diferencias muestra pedidos cobrados sin facturar, facturas sin cobro, envíos sin seguimiento y devoluciones sin reembolso. Asigne a una persona revisar esa lista, aunque algunos días esté vacía.

## Plataforma propia y marketplaces

Cada canal tiene su formato, sus plazos y sus condiciones. Defina una sola fuente de verdad para el stock y los precios, y haga que los canales lean de ella, no unos de otros. Cuando dos sistemas pueden escribir el mismo dato, tarde o temprano se contradicen y nadie sabe cuál manda.

## Qué documentar

Deje escrito qué sistema manda en precio, stock y estado del pedido, qué se hace si la pasarela o el almacén no responden y cómo se reprocesa un pedido atascado. El día de la incidencia no habrá tiempo para averiguarlo.

## Límites

Cada plataforma de tienda tiene sus límites de API y sus aplicaciones. A menudo una extensión nativa resuelve más barato que un desarrollo.

> [!CTA]
> Dibujamos el recorrido de un pedido y señalamos dónde se copia a mano. [Pida presupuesto](/presupuesto/).

## Fuentes

- [OCU: botón de desistimiento](https://www.ocu.org/organizacion/prensa/notas-de-prensa/2026/normabotondesistimiento190626), consultado el 2026-12-28.
- [El Derecho: desistimiento online obligatorio](https://elderecho.com/contratar-en-un-clic-desistir-tambien-las-nuevas-reglas-del-derecho-de-desistimiento-online), consultado el 2026-12-28.
- [LSSI, Ley 34/2002 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758), consultado el 2026-12-28.
- [Stripe: webhooks, duplicados y orden](https://docs.stripe.com/webhooks), consultado el 2026-12-28.
