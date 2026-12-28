---
titulo: Idempotencia y reintentos: evitar duplicados
slug: idempotencia-y-reintentos
descripcion: Cómo diseñar reintentos sin crear pedidos o facturas dobles: claves de idempotencia, esperas crecientes, colas de errores y avisos.
categoria: tutorial
cluster: tecnologias
keyword: idempotencia reintentos automatizacion
intencion: informarse
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: webhooks-explicados, rpa-vs-api, make-vs-n8n-vs-power-automate
---
Una operación es idempotente si hacerla una vez o cinco deja el sistema igual. Importa porque las redes fallan: tu flujo envía «crea este pedido», no recibe respuesta y no sabe si se creó. Si reintenta a ciegas, puede duplicarlo; si no reintenta, puede perderlo. La solución es que repetir sea seguro.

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

Como ejemplo real, Stripe admite la cabecera Idempotency-Key en peticiones POST; en su API v1 guarda el resultado de la primera petición, incluidos los errores 500, y puede eliminar las claves pasadas al menos 24 horas. Cada proveedor tiene sus reglas: léelas.

## Cómo elegir la clave

- Debe salir del hecho de negocio: tienda y número de pedido, proveedor y número de factura.
- No uses la fecha de ejecución ni un número aleatorio nuevo en cada intento.
- No metas datos personales en la clave.

## Cómo reintentar

- Reintenta errores temporales: tiempo agotado, 429, 502, 503.
- No reintentes errores de datos (400, 422): fallarán igual. Van a revisión.
- Espera cada vez más: por ejemplo 1, 5, 15 y 60 minutos, con una pequeña variación aleatoria para no golpear todos a la vez.
- Respeta la cabecera Retry-After si el servidor la envía.
- Fija un máximo y, al agotarlo, envía el caso a una cola visible con dueño.

## Entradas duplicadas

El duplicado también llega desde fuera. Stripe advierte de que un mismo evento puede entregarse más de una vez y sin orden garantizado; GitHub mantiene el mismo identificador de entrega al reenviar. Guarda esos identificadores y descarte los ya vistos. Detalle en [webhooks explicados](/recursos/webhooks-explicados/).

## Ejemplo ficticio

El ERP responde lento un lunes. El flujo corta a los 30 segundos y reintenta tres veces. Sin protección, el almacén recibe cuatro pedidos iguales. Con clave «tienda-10482» y consulta previa, recibe uno y queda registrado que hubo tres reintentos.

## Acciones que no se pueden deshacer

Correos, SMS, pagos y envíos. Para ellas, marca «en envío» antes de actuar y «enviado» después. Si el proceso muere entre ambos, no lo repitas solo: que alguien lo compruebe.

## Lista de comprobación

- [ ] ¿Cada creación tiene clave de negocio?
- [ ] ¿Qué errores se reintentan y cuáles no?
- [ ] ¿Qué pasa al agotar los reintentos?
- [ ] ¿Quién recibe el aviso y cómo reprocesa?
- [ ] ¿Se ha probado cortando la conexión a mitad?

La última casilla es la que casi nunca se marca y la que más revela. La demostración de [duplicados](/demos/05-duplicados/) muestra, con datos ficticios, cómo detectarlos cuando ya existen. Relacionado con [integraciones](/servicios/integraciones-api/) y [mantenimiento](/servicios/mantenimiento/).

## La cola de errores es parte del diseño

Una cola de errores no es un cajón. Cada entrada necesita qué se intentaba, con qué identificador, qué respondió el otro sistema, cuántas veces se probó y un botón o procedimiento para reprocesar. Sin eso, quien recibe el aviso tiene que reconstruir el caso a mano y acaba repitiendo la operación a ciegas.

Define un responsable y un plazo de atención. Y vigila la antigüedad del caso más viejo: es el indicador que mejor revela que nadie está mirando.

## Conciliación: la red bajo la red

Aunque todo lo anterior esté bien, compara a diario origen y destino. Cuenta pedidos confirmados en la tienda y creados en el ERP, facturas emitidas y registradas, y lista las diferencias en ambos sentidos: lo que falta y lo que sobra. Es una consulta barata y detecta errores que ningún reintento puede ver, como un flujo desactivado sin querer o un cambio en el formato del origen.

## Qué probar antes de dar por bueno un flujo

1. Enviar dos veces el mismo evento.
2. Cortar la respuesta del destino después de que haya guardado.
3. Lanzar dos ejecuciones simultáneas del mismo pedido.
4. Dejar el destino caído una hora y ver qué se recupera solo.

Apunte el resultado de cada prueba y quién la hizo. Es la evidencia de que el flujo está listo.

## Cómo explicarlo al negocio

No hace falta hablar de métodos HTTP. Basta con acordar tres frases por flujo: qué no puede pasar dos veces, qué no puede perderse y en cuánto tiempo debe enterarse alguien de un fallo. De ahí salen las decisiones técnicas.

## Ejemplo de reintentos con tiempos

Un flujo ficticio reintenta a 1, 5, 15 y 60 minutos. Suma acumulada: 1, 6, 21 y 81 minutos desde el primer fallo. Si el sistema de destino estuvo caído 30 minutos, el caso se resuelve en el cuarto intento, a los 81 minutos. Si cayó 3 horas, se agotan los intentos y va a la cola. Con esas cifras puedes decir al negocio cuánto tarda en recuperarse solo un corte corto y a partir de cuándo hace falta una persona.

## Qué hacer con la respuesta ambigua

El caso más delicado no es el error claro, sino no saber si se hizo. La secuencia segura es: consultar por la referencia del negocio; si existe, dar por hecho el paso y guardar el identificador; si no existe, reintentar con la misma clave; si la consulta también falla, esperar y no crear. Nunca generar una clave nueva porque «la anterior no funcionó»: eso crea el duplicado que se quería evitar.

## Cómo probar la concurrencia

Lanza el mismo evento dos veces con menos de un segundo de diferencia. Si aparecen dos registros, buscar antes de crear no basta y necesitas una restricción en destino o una cola que procese de uno en uno. Repite con diez envíos a la vez. Es una prueba de cinco minutos que descubre un fallo que solo aparece en días de mucho volumen.

## Caducidad de las claves

Las claves no duran siempre. Si un proveedor las elimina pasado un tiempo, como hace Stripe en su API v1 a partir de las 24 horas, un reintento tardío puede tratarse como una operación nueva. Guarda en tu propio sistema qué se procesó, durante el plazo que necesites para reprocesar, que puede ser de semanas si hay devoluciones o auditorías.

## Ficha de un flujo

Anota para cada flujo: clave de negocio, errores que se reintentan, máximo de intentos, destino de los agotados, responsable, forma de reprocesar y conciliación que lo vigila. Con esas siete líneas, quien atienda la incidencia no tendrá que abrir el flujo para saber qué hacer. Si vienen de avisos externos, completa con [la recepción de webhooks](/recursos/webhooks-explicados/).

## Qué registrar de cada intento

Anota la clave, la hora, el número de intento y la respuesta, sin guardar datos personales innecesarios. Con ese registro se distingue en minutos un duplicado real de un reintento controlado.

## Cuando no se puede garantizar

No todos los sistemas permiten garantizar una sola ejecución. A veces solo se puede reducir la probabilidad y detectar rápido el duplicado con una conciliación periódica.

> [!CTA]
> ¿Tu flujo ya ha duplicado algo? Revisamos claves, reintentos y alertas. [Contacto](/contacto/).

## Fuentes

- [MDN: idempotente](https://developer.mozilla.org/en-US/docs/Glossary/Idempotent), consultado el 2026-12-28.
- [Stripe: peticiones idempotentes](https://docs.stripe.com/api/idempotent_requests), consultado el 2026-12-28.
- [Stripe: webhooks](https://docs.stripe.com/webhooks), consultado el 2026-12-28.
- [GitHub: buenas prácticas de webhooks](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks), consultado el 2026-12-28.
