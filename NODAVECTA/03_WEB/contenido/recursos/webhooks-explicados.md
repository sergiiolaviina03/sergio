---
titulo: Webhooks explicados: avisos entre programas
slug: webhooks-explicados
descripcion: Qué es un webhook, en qué se diferencia de consultar una API, cómo verificar firmas, responder a tiempo y no perder ni duplicar eventos.
categoria: tutorial
cluster: tecnologias
keyword: que es un webhook
intencion: informarse
fecha: 2026-12-28
relacionados: idempotencia-y-reintentos, rpa-vs-api, zapier-vs-make
---
Un webhook es una llamada que un sistema hace a una dirección suya cuando ocurre algo: se paga un pedido, se firma un documento, llega un formulario. En lugar de preguntar cada cinco minutos «¿hay novedades?», su flujo espera a que le avisen. Es más rápido y gasta menos, pero la dirección está expuesta a internet y hay que protegerla.

## Preguntar o que le avisen

| Aspecto | Consulta periódica | Webhook |
| --- | --- | --- |
| Demora | Hasta el intervalo de consulta | Casi inmediata |
| Consumo | Peticiones aunque no haya nada | Solo cuando hay evento |
| Si su sistema está caído | Lo recoge en la siguiente consulta | Depende de los reintentos del emisor |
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

El emisor no espera indefinidamente. GitHub da por fallida una entrega si no recibe 2xx en 10 segundos. Por eso se responde primero y se trabaja después. Si su plataforma ejecuta todo el flujo antes de contestar, un paso lento provocará reintentos y posibles duplicados.

## Reintentos, orden y duplicados

Stripe reintenta durante un máximo de tres días en modo real, con esperas crecientes, y no garantiza el orden de entrega. Otros proveedores hacen menos o nada. Consecuencias:

- Puede recibir «pago confirmado» antes que «pedido creado». Consulte el estado actual si el orden importa.
- El mismo evento puede llegar dos veces: guarde identificadores. Vea [idempotencia](/recursos/idempotencia-y-reintentos/).
- Si estuvo caído más que la ventana de reintentos, hay eventos perdidos.

Para el último punto, añada una **conciliación**: una vez al día, pregunte por la API qué cambió y compare con lo que tiene. El webhook da rapidez; la conciliación, seguridad.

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
- No vigilar el silencio: un webhook que deja de llegar no genera ningún error en su lado.

Ejemplo de aplicación: un formulario web que crea el contacto en el CRM al instante, como en la demostración de [formularios](/demos/11-formularios/) con datos ficticios. Si sus sistemas no emiten webhooks, mire [RPA frente a API](/recursos/rpa-vs-api/) o nuestro servicio de [integraciones](/servicios/integraciones-api/).

## Cuando algo no llega: cómo diagnosticar

Siga el camino en orden, sin saltos:

1. ¿El evento ocurrió en el sistema de origen?
2. ¿Aparece el intento de entrega en su panel, y con qué código?
3. ¿Su servidor recibió la petición? Mire los registros de acceso.
4. ¿La firma se verificó o se rechazó?
5. ¿Se guardó y se procesó?

Un 401 o 403 suele indicar que la protección de su lado bloquea al emisor; un tiempo agotado, que procesa antes de responder; un 404, que la dirección cambió. Muchos paneles permiten reenviar a mano el evento, lo que ayuda a probar la corrección sin esperar a que se repita.

## Seguridad adicional

Acepte solo POST, limite el tamaño del cuerpo y no muestre detalles internos en la respuesta de error. Use un secreto distinto por entorno y por emisor. Si el proveedor publica sus direcciones de origen, puede filtrar por IP como capa extra, sin que sustituya a la firma.

## Datos de ejemplo y pruebas

Guarde algunos eventos ficticios de cada tipo, incluidos uno repetido y uno con un campo ausente, y úselos cada vez que cambie el receptor. Cuesta poco y evita descubrir en producción que un campo opcional llega vacío.

## Cuánto cuesta mantenerlos

Un webhook no es gratis una vez conectado. Alguien debe vigilar entregas fallidas, renovar certificados y secretos, y adaptar el receptor cuando el emisor cambia la versión de sus eventos. Anote en la ficha del flujo la versión que consume, dónde está el panel de entregas, quién tiene acceso y cuál es el plan si el emisor deja de enviar. Si el volumen es pequeño y la inmediatez no aporta nada, una consulta programada puede ser la opción más sencilla y más fácil de mantener: no elija el webhook solo porque sea más elegante.

## Límites

Cada proveedor implementa firmas, reintentos y formatos a su manera. Esta guía da los principios; la documentación del emisor manda.

> [!CTA]
> Conectamos sus sistemas con firma verificada, registro y conciliación. [Cuéntenos el caso](/presupuesto/).

## Fuentes

- [Stripe: recibir eventos en un webhook](https://docs.stripe.com/webhooks), consultado el 2026-12-28.
- [GitHub: buenas prácticas de webhooks](https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks), consultado el 2026-12-28.
- [Zapier: intervalos de consulta por plan](https://zapier.com/pricing), consultado el 2026-12-28.
