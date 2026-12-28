---
titulo: Automatizar WhatsApp Business sin líos en 2026
slug: whatsapp-business-automatizacion
descripcion: Reglas de WhatsApp Business en 2026: consentimiento, ventana de 24 horas, plantillas, IA, nuevos costes por mensaje y traspaso a persona.
categoria: guia
cluster: atencion
keyword: automatizar whatsapp business
intencion: informarse
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: rgpd-en-automatizaciones, inyeccion-de-instrucciones, automatizacion-para-clinicas
---
Se puede automatizar WhatsApp en una pyme, con la plataforma oficial y cuatro condiciones: tener consentimiento del destinatario, usar plantillas aprobadas para iniciar conversaciones, responder libremente solo dentro de las 24 horas desde el último mensaje del cliente y ofrecer siempre una vía clara hacia una persona. Desde octubre de 2026, además, muchas respuestas que eran gratis pueden tener coste.

## App o plataforma

La aplicación WhatsApp Business sirve para atender a mano con respuestas rápidas y mensajes de ausencia. Para integrar con un CRM, varios agentes o flujos, hace falta la WhatsApp Business Platform (API), directamente o a través de un proveedor. Automatizar la app con herramientas no oficiales arriesga el bloqueo del número.

## Las reglas de la política

La política de mensajería de WhatsApp, con fecha de última actualización 1 de enero de 2026, establece:

- Solo se puede contactar a quien te dio su número y te ha dado permiso.
- Las conversaciones iniciadas por la empresa requieren plantilla aprobada; WhatsApp puede revisarlas, pausarlas o rechazarlas.
- Fuera de la ventana de 24 horas desde el último mensaje del usuario, solo plantillas.
- La automatización es admisible si hay vías de escalado claras, rápidas y directas: traspaso a un agente, teléfono, correo, soporte web u otras.
- No usarla para telemedicina ni para pedir o enviar información de salud cuando la normativa exija protecciones reforzadas; tampoco pedir números completos de tarjeta, cuentas o documentos de identidad.

## La IA en WhatsApp

Desde enero de 2026, las condiciones de Meta restringen a los proveedores de IA cuyo servicio principal sea un asistente de propósito general. Un bot acotado a tu negocio (pedidos, citas, incidencias) es otra cosa, según el análisis de proveedores consultados. En la Unión Europea hay además un litigio abierto: la Comisión Europea ordenó el 9 de junio de 2026 medidas cautelares para que Meta restableciera el acceso gratuito a asistentes de IA rivales. No hemos podido confirmar cómo se ha cumplido. Si tu solución depende de un tercero de IA, pide por escrito su situación.

## Lo que cuesta desde octubre de 2026

Meta cobra por mensaje de empresa entregado según categoría y país del destinatario. Desde el 1 de octubre de 2026:

| Mensaje | Cobro |
| --- | --- |
| Del cliente a la empresa | Gratis |
| Plantillas de marketing, utilidad y autenticación | De pago según tarifa |
| Respuestas libres dentro de la ventana (servicio) | 1.000 gratis al mes por número; a partir de ahí, de pago |
| Plantillas de utilidad dentro de la ventana | De pago |
| Ventana iniciada desde un anuncio de clic a WhatsApp | Gratis hasta 7 días, salvo el agente de Meta |

Las entidades sin ánimo de lucro y gobiernos que cumplan requisitos tienen excepción temporal. Consulta la tarifa de España en Meta y añade lo que cobre tu proveedor. Si el método de pago no está configurado, Meta advierte que los mensajes de servicio dejan de entregarse al agotar la franja gratuita.

## Además, la ley española

El artículo 21 de la LSSI exige consentimiento previo para comunicaciones comerciales electrónicas, con la excepción de clientes para productos similares y siempre con posibilidad de oposición. La política de WhatsApp no sustituye a la ley: cumple ambas. Guarda cuándo, cómo y para qué consintió cada persona.

## Un diseño razonable

```flujo
inicio: El cliente escribe
paso: Identificar motivo entre opciones cerradas
ok: Avisar de que responde un asistente automático
paso: Resolver cita, estado de pedido u horario
humano: Queja, salud, pago o petición de persona
paso: Traspaso con historial al agente
fin: Cierre registrado y baja si la pide
```

El aviso de IA es, además, exigencia de transparencia del artículo 50 del Reglamento de IA cuando no resulte evidente: mira [Reglamento de IA](/recursos/reglamento-europeo-ia-pymes/).

## Ejemplo ficticio

Una academia recibe consultas de horarios y matrículas. El asistente responde horarios, da plazas disponibles desde el sistema y propone una visita; becas y bajas pasan a secretaría. Con 800 respuestas automáticas al mes quedaría dentro de la franja gratuita de un número; con 2.000, hay que presupuestar 1.000 de pago.

## Lista antes de activar

- [ ] Consentimiento registrado y baja sencilla.
- [ ] Plantillas aprobadas y en la categoría correcta.
- [ ] Traspaso humano con horario publicado.
- [ ] Estimación mensual de mensajes por categoría.
- [ ] Contrato de encargo con el proveedor: [RGPD](/recursos/rgpd-en-automatizaciones/).

Mira [atención al cliente](/departamentos/atencion-cliente/) y [academias](/sectores/academias/).

## Errores que acaban en bloqueo o queja

- Importar una lista de teléfonos antigua sin consentimiento para WhatsApp.
- Usar plantillas de utilidad para hacer promoción.
- Contestar «no le he entendido» en bucle sin ofrecer a una persona.
- Enviar recordatorios a horas intempestivas.
- No registrar las bajas y volver a escribir a quien pidió que no.

La calidad de la conversación afecta a la reputación del número. Empieza con pocos casos de uso, revisa las conversaciones de la primera semana una a una y amplía cuando las derivaciones a humano sean las esperadas.

## Indicadores

Mensajes por categoría y coste mensual, porcentaje resuelto sin persona, tiempo hasta que un humano responde tras el traspaso, bajas y quejas. El coste por conversación resuelta es el dato que permite decidir si el canal compensa frente al teléfono o el correo.

## Antes de elegir proveedor

Pregunta cuánto cobra además de Meta, quién es titular del número y de las plantillas, cómo se exporta el historial y qué ocurre si cambias de proveedor.

## Cuándo no usar WhatsApp

Si el asunto exige adjuntar documentación sensible, firmar o dejar constancia formal, lleva al cliente a un portal o al correo y usa WhatsApp solo para avisar.

## Ejemplo de coste con varias categorías

Caso ficticio: un taller envía 600 recordatorios de cita (plantillas de utilidad fuera de ventana), 1.200 respuestas libres dentro de la ventana y ninguna campaña de marketing. Según las reglas consultadas, las 600 plantillas son de pago y, de las 1.200 respuestas de servicio, 1.000 entran en la franja gratuita del número y 200 se cobran. El importe depende de la tarifa vigente para España y de lo que añada el proveedor: calcula con la cifra oficial de ese día, no con una de un blog.

Con esta cuenta se ve dónde actuar: confirmar la cita con una respuesta libre en la misma conversación en la que se reservó consume la franja de servicio y no una plantilla. Las plantillas de utilidad se cobran también dentro de la ventana desde octubre de 2026. Revisa el efecto de cada diseño antes de construirlo.

## Guion de respuesta para una queja

- Asistente: «Lo siento. Soy un asistente automático. Te paso con una persona ahora; en horario de atención responde en menos de una hora. Si prefieres, llámanos al teléfono que verás a continuación».

No intentes resolver la queja con respuestas generadas. Registra la conversación y avisa al responsable.

## Gestión de bajas

Acepta la baja con las palabras que la gente usa de verdad («no quiero más mensajes», «basta», «baja»), no solo con un comando. Marca el número en el sistema que envía, no solo en una hoja. Comprueba cada mes que no hay envíos posteriores a una baja: una sola es un problema de cumplimiento y de reputación del número.

## Qué probar antes de abrir

Envíate mensajes como cliente: fuera de horario, con audio, con una foto, con dos preguntas a la vez y con una petición de persona. Comprueba que el historial llega completo a quien atiende y que el asistente no inventa horarios ni disponibilidad. Repite tras cada cambio de plantilla o de modelo. Si manejas citas en una clínica, revisa además los límites de [la guía para clínicas](/recursos/automatizacion-para-clinicas/).

## Cuándo no abrir el canal

Si nadie puede atender el traspaso en un plazo razonable, el canal generará más frustración que un formulario.

## Políticas que cambian

Las políticas y tarifas de Meta cambian; las tarifas pueden actualizarse hasta trimestralmente. Verifica antes de cada campaña.

> [!CTA]
> Calculamos volumen, coste y puntos de traspaso antes de conectar tu número. [Contacto](/contacto/).

## Fuentes

- [Política de mensajería de WhatsApp Business](https://whatsappbusiness.com/policy/), consultado el 2026-12-28.
- [Meta: precios de WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), consultado el 2026-12-28.
- [Comisión Europea: medidas cautelares a Meta](https://ec.europa.eu/commission/presscorner/detail/en/ip_26_1276), consultado el 2026-12-28.
- [Análisis de la política de IA de WhatsApp](https://respond.io/blog/whatsapp-general-purpose-chatbots-ban), fuente secundaria, consultada el 2026-12-28.
- [LSSI, Ley 34/2002 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758), consultado el 2026-12-28.
