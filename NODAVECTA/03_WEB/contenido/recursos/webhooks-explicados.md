---
titulo: Webhooks explicados: avisos entre programas
slug: webhooks-explicados
descripcion: Qué es un webhook, en qué se diferencia de consultar una API, cómo verificar firmas, responder a tiempo y no perder ni duplicar eventos.
categoria: tutorial
cluster: tecnologias
keyword: que es un webhook
intencion: informarse
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: idempotencia-y-reintentos, rpa-vs-api, zapier-vs-make
---
Un webhook es una llamada que un sistema hace a una dirección tuya cuando ocurre algo: se paga un pedido, se firma un documento, llega un formulario. En lugar de preguntar cada cinco minutos «¿hay novedades?», tu flujo espera a que le avisen. Es más rápido y gasta menos, pero la dirección está expuesta a internet y hay que protegerla.

## Preguntar o que le avisen

| Aspecto | Consulta periódica | Webhook |
| --- | --- | --- |
| Demora | Hasta el intervalo de consulta | Casi inmediata |
| Consumo | Peticiones aunque no haya nada | Solo cuando hay evento |
| Si tu sistema está caído | Lo recoge en la siguiente consulta | Depende de los reintentos del emisor |
| Exposición | Ninguna entrada pública | Una URL pública que asegurar |

En plataformas como Zapier o Make, el intervalo de consulta depende del plan, así que un disparador instantáneo por webhook puede cambiar bastante la experiencia.

## Qué llega

Una petición POST con un cuerpo, normalmente JSON, parecido a este ejemplo ficticio:

```
{ "id": "evt_0192", "tipo": "pedido.pagado",
  "creado": "2026-12-28T10:15:00Z",
  "datos": { "pedido": "A-4512", "importe": 89.90 } }
```

## El receptor bien hecho

```flujo
inicio: Llega la petición
ok: Verificar la firma con el cuerpo original
ok: Descartar si la marca de tiempo es antigua
paso: Guardar el evento y responder 2xx enseguida
ok: ¿Identificador ya procesado? Terminar
paso: Procesar en segundo plano
humano: Revisar los que fallan
fin: Marcar como procesado
```

## Verificar que es quien dice

Cualquiera que conozca la URL puede enviar datos falsos. Los proveedores serios firman cada envío con un secreto compartido. Stripe, por ejemplo, firma con HMAC-SHA256 sobre la marca de tiempo y el cuerpo, exige usar el cuerpo sin modificar y sus librerías toleran por defecto cinco minutos de diferencia, lo que frena repeticiones de mensajes capturados. GitHub recomienda un secreto aleatorio y largo, y no poner claves en la URL. Una dirección «secreta» sin firma es una protección débil.

## Responder a tiempo

El emisor no espera indefinidamente. GitHub da por fallida una entrega si no recibe 2xx en 10 segundos. Por eso se responde primero y se trabaja después. Si tu plataforma ejecuta todo el flujo antes de contestar, un paso lento provocará reintentos y posibles duplicados.

## Reintentos, orden y duplicados

Stripe reintenta durante un máximo de tres días en modo real, con esperas crecientes, y no garantiza el orden de entrega. Otros proveedores hacen menos o nada. Consecuencias:

- Puedes recibir «pago confirmado» antes que «pedido creado». Consulta el estado actual si el orden importa.
- El mismo evento puede llegar dos veces: guarda identificadores. Mira [idempotencia](/recursos/idempotencia-y-reintentos/).
- Si estuviste caído más que la ventana de reintentos, hay eventos perdidos.

Para el último punto, añada una **conciliación**: una vez al día, pregunta por la API qué cambió y compara con lo que tienes. El webhook da rapidez; la conciliación, seguridad.

## Lista de puesta en marcha

- [ ] HTTPS con certificado válido.
- [ ] Verificación de firma activada y probada con una firma mala.
- [ ] Solo los tipos de evento necesarios.
- [ ] Respuesta rápida y proceso asíncrono.
- [ ] Registro sin datos personales de más.
- [ ] Alerta si dejan de llegar eventos durante un tiempo anómalo.
- [ ] Forma de rotar el secreto.

## Errores frecuentes

- Usar el entorno de producción para probar.
- Dejar activa la URL de un flujo retirado.
- Procesar el cuerpo antes de verificar la firma, y romper la verificación al reformatearlo.
- No vigilar el silencio: un webhook que deja de llegar no genera ningún error en tu lado.

Ejemplo de aplicación: un formulario web que crea el contacto en el CRM al instante, como en la demostración de [formularios](/demos/11-formularios/) con datos ficticios. Si tus sistemas no emiten webhooks, mira [RPA frente a API](/recursos/rpa-vs-api/) o nuestro servicio de [integraciones](/servicios/integraciones-api/).

## Cuando algo no llega: cómo diagnosticar

Sigue el camino en orden, sin saltos:

1. ¿El evento ocurrió en el sistema de origen?
2. ¿Aparece el intento de entrega en su panel, y con qué código?
3. ¿Tu servidor recibió la petición? Mira los registros de acceso.
4. ¿La firma se verificó o se rechazó?
5. ¿Se guardó y se procesó?

Un 401 o 403 suele indicar que la protección de tu lado bloquea al emisor; un tiempo agotado, que procesa antes de responder; un 404, que la dirección cambió. Muchos paneles permiten reenviar a mano el evento, lo que ayuda a probar la corrección sin esperar a que se repita.

## Seguridad adicional

Acepta solo POST, limita el tamaño del cuerpo y no muestres detalles internos en la respuesta de error. Usa un secreto distinto por entorno y por emisor. Si el proveedor publica sus direcciones de origen, puedes filtrar por IP como capa extra, sin que sustituya a la firma.

## Datos de ejemplo y pruebas

Guarda algunos eventos ficticios de cada tipo, incluidos uno repetido y uno con un campo ausente, y úsalos cada vez que cambie el receptor. Cuesta poco y evita descubrir en producción que un campo opcional llega vacío.

## Cuánto cuesta mantenerlos

Un webhook no es gratis una vez conectado. Alguien debe vigilar entregas fallidas, renovar certificados y secretos, y adaptar el receptor cuando el emisor cambia la versión de sus eventos. Anota en la ficha del flujo la versión que consume, dónde está el panel de entregas, quién tiene acceso y cuál es el plan si el emisor deja de enviar. Si el volumen es pequeño y la inmediatez no aporta nada, una consulta programada puede ser la opción más sencilla y más fácil de mantener: no elijas el webhook solo porque sea más elegante.

## Cómo funciona la firma, sin fórmulas

El emisor y tú compartís un secreto. Al enviar, el emisor calcula una huella con ese secreto a partir del contenido y la incluye en la cabecera. Tú calculas la misma huella sobre lo que recibes y comparas. Si alguien cambia una letra del contenido o no conoce el secreto, la huella no coincide. Por eso la comparación se hace sobre el cuerpo original: un programa que lo reordene o reescriba antes de verificar romperá la coincidencia aunque el mensaje sea auténtico.

## Ejemplo de tabla de eventos procesados

| Identificador | Recibido | Estado | Intentos |
|---|---|---|---|
| evt_0192 | 10:15:00 | Procesado | 1 |
| evt_0193 | 10:16:12 | Error de datos | 1 |
| evt_0192 | 10:20:00 | Repetido, descartado | 2 |

Los datos son ficticios. La tabla permite responder a «¿llegó?» y «¿se hizo?» sin mirar registros técnicos. Define cuánto se conservan los identificadores: al menos tanto como la ventana de reintentos del emisor.

## Eventos fuera de orden, resuelto

Llega «pago confirmado» de un pedido que todavía no existe en tu sistema. No lo descartes: déjalo pendiente, consulta al emisor el estado actual del pedido y vuelve a intentarlo unos minutos después. Si tras varios intentos sigue sin existir, pasa a una persona con el identificador.

## Volumen y picos

Si el emisor puede enviar miles de eventos seguidos, el receptor debe aceptar y encolar rápido y procesar después a un ritmo controlado. Comprueba los límites de tu plataforma y de la API que vas a llamar. Un pico que satura el receptor produce reintentos, y los reintentos más carga todavía. Prueba con una ráfaga de datos ficticios antes de la campaña.

## Retirar un webhook

Cuando dejes de usar un flujo, elimina el destino en el panel del emisor, revoca el secreto y borra la URL de tu lado. Un extremo olvidado con permisos sigue aceptando datos, y alguien que conozca la dirección podría enviar cosas que nadie revisa. Anota la retirada en el registro de cambios.

## Un resumen para quien no programa

Pregunta a tu proveedor tres cosas: cómo sé que un aviso es auténtico, qué pasa si mi sistema está apagado y cómo me entero de que dejaron de llegar. Si las tres tienen respuesta clara, el diseño parte bien.

## La documentación del emisor manda

Cada proveedor implementa firmas, reintentos y formatos a su manera. Esta guía da los principios; la documentación del emisor manda.

> [!CTA]
> Conectamos tus sistemas con firma verificada, registro y conciliación. [Cuéntanos el caso](/presupuesto/).

## Fuentes

- [Stripe: recibir eventos en un webhook](https://docs.stripe.com/webhooks), consultado el 2026-12-28.
- [GitHub: buenas prácticas de webhooks](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks), consultado el 2026-12-28.
- [Zapier: intervalos de consulta por plan](https://zapier.com/pricing), consultado el 2026-12-28.
