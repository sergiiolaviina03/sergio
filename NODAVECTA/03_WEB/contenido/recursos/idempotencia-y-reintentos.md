---
titulo: Idempotencia y reintentos: evitar duplicados
slug: idempotencia-y-reintentos
descripcion: Cómo diseñar reintentos sin crear pedidos o facturas dobles: claves de idempotencia, esperas crecientes, colas de errores y avisos.
categoria: tutorial
cluster: tecnologias
keyword: idempotencia reintentos automatizacion
intencion: informarse
fecha: 2026-12-28
relacionados: webhooks-explicados, rpa-vs-api, make-vs-n8n-vs-power-automate
---
Una operación es idempotente si hacerla una vez o cinco deja el sistema igual. Importa porque las redes fallan: su flujo envía «crea este pedido», no recibe respuesta y no sabe si se creó. Si reintenta a ciegas, puede duplicarlo; si no reintenta, puede perderlo. La solución es que repetir sea seguro.

## El problema en una imagen

```flujo
inicio: Pedido confirmado en la tienda
paso: Calcular clave única a partir del pedido
ok: ¿La clave ya está procesada? Terminar
paso: Crear el pedido en el ERP enviando la clave
ok: Si no hay respuesta, consultar antes de repetir
humano: Tras varios fallos, revisar la cola de errores
fin: Marcar la clave como procesada
```

## Qué métodos son seguros de repetir

En HTTP, GET, HEAD, OPTIONS, PUT y DELETE se definen como idempotentes; POST y PATCH no lo garantizan. «Crear» suele ser POST, justo el caso peligroso. Además, la definición describe la intención: cada servidor debe cumplirla, y conviene comprobarlo.

## Cuatro técnicas

| Técnica | Cómo funciona | Cuándo usarla |
| --- | --- | --- |
| Clave de idempotencia | Se envía un identificador único; el servidor devuelve el resultado original si se repite | Si la API lo admite |
| Buscar antes de crear | Consultar por referencia externa y crear solo si no existe | La API no admite claves |
| Restricción única en destino | La base de datos rechaza el segundo registro | Sistemas propios |
| Registro de procesados | El flujo apunta cada identificador tratado | Siempre como apoyo |

Buscar antes de crear tiene una grieta: dos ejecuciones simultáneas pueden no encontrar nada y crear dos veces. Si puede haber concurrencia, necesita una restricción única o procesar en serie.

Como ejemplo real, Stripe admite la cabecera Idempotency-Key en peticiones POST; en su API v1 guarda el resultado de la primera petición, incluidos los errores 500, y puede eliminar las claves pasadas al menos 24 horas. Cada proveedor tiene sus reglas: léalas.

## Cómo elegir la clave

- Debe salir del hecho de negocio: tienda y número de pedido, proveedor y número de factura.
- No use la fecha de ejecución ni un número aleatorio nuevo en cada intento.
- No meta datos personales en la clave.

## Cómo reintentar

- Reintente errores temporales: tiempo agotado, 429, 502, 503.
- No reintente errores de datos (400, 422): fallarán igual. Van a revisión.
- Espere cada vez más: por ejemplo 1, 5, 15 y 60 minutos, con una pequeña variación aleatoria para no golpear todos a la vez.
- Respete la cabecera Retry-After si el servidor la envía.
- Fije un máximo y, al agotarlo, envíe el caso a una cola visible con dueño.

## Entradas duplicadas

El duplicado también llega desde fuera. Stripe advierte de que un mismo evento puede entregarse más de una vez y sin orden garantizado; GitHub mantiene el mismo identificador de entrega al reenviar. Guarde esos identificadores y descarte los ya vistos. Detalle en [webhooks explicados](/recursos/webhooks-explicados/).

## Ejemplo ficticio

El ERP responde lento un lunes. El flujo corta a los 30 segundos y reintenta tres veces. Sin protección, el almacén recibe cuatro pedidos iguales. Con clave «tienda-10482» y consulta previa, recibe uno y queda registrado que hubo tres reintentos.

## Acciones que no se pueden deshacer

Correos, SMS, pagos y envíos. Para ellas, marque «en envío» antes de actuar y «enviado» después. Si el proceso muere entre ambos, no lo repita solo: que alguien lo compruebe.

## Lista de comprobación

- [ ] ¿Cada creación tiene clave de negocio?
- [ ] ¿Qué errores se reintentan y cuáles no?
- [ ] ¿Qué pasa al agotar los reintentos?
- [ ] ¿Quién recibe el aviso y cómo reprocesa?
- [ ] ¿Se ha probado cortando la conexión a mitad?

La última casilla es la que casi nunca se marca y la que más revela. La demostración de [duplicados](/demos/05-duplicados/) muestra, con datos ficticios, cómo detectarlos cuando ya existen. Relacionado con [integraciones](/servicios/integraciones-api/) y [mantenimiento](/servicios/mantenimiento/).

## La cola de errores es parte del diseño

Una cola de errores no es un cajón. Cada entrada necesita qué se intentaba, con qué identificador, qué respondió el otro sistema, cuántas veces se probó y un botón o procedimiento para reprocesar. Sin eso, quien recibe el aviso tiene que reconstruir el caso a mano y acaba repitiendo la operación a ciegas.

Defina un responsable y un plazo de atención. Y vigile la antigüedad del caso más viejo: es el indicador que mejor revela que nadie está mirando.

## Conciliación: la red bajo la red

Aunque todo lo anterior esté bien, compare a diario origen y destino. Cuente pedidos confirmados en la tienda y creados en el ERP, facturas emitidas y registradas, y liste diferencias en ambos sentidos: lo que falta y lo que sobra. Es una consulta barata y detecta errores que ningún reintento puede ver, como un flujo desactivado sin querer o un cambio en el formato del origen.

## Qué probar antes de dar por bueno un flujo

1. Enviar dos veces el mismo evento.
2. Cortar la respuesta del destino después de que haya guardado.
3. Lanzar dos ejecuciones simultáneas del mismo pedido.
4. Dejar el destino caído una hora y ver qué se recupera solo.

Apunte el resultado de cada prueba y quién la hizo. Es la evidencia de que el flujo está listo.

## Cómo explicarlo al negocio

No hace falta hablar de métodos HTTP. Basta con acordar tres frases por flujo: qué no puede pasar dos veces, qué no puede perderse y en cuánto tiempo debe enterarse alguien de un fallo. De ahí salen las decisiones técnicas.

## Límites

No todos los sistemas permiten garantizar una sola ejecución. A veces solo se puede reducir la probabilidad y detectar rápido el duplicado con una conciliación periódica.

> [!CTA]
> ¿Su flujo ya ha duplicado algo? Revisamos claves, reintentos y alertas. [Contacto](/contacto/).

## Fuentes

- [MDN: idempotente](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent), consultado el 2026-12-28.
- [Stripe: peticiones idempotentes](https://docs.stripe.com/api/idempotent_requests), consultado el 2026-12-28.
- [Stripe: webhooks](https://docs.stripe.com/webhooks), consultado el 2026-12-28.
- [GitHub: buenas prácticas de webhooks](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks), consultado el 2026-12-28.
