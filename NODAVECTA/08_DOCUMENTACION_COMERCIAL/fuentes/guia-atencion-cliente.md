---
titulo: Guía de automatización de la atención al cliente
subtitulo: Responder antes sin atrapar al cliente en un bucle
tipo: Guía
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Los ejemplos y datos son SIMULADOS. Nodavecta está en fase de lanzamiento y todavía no tiene clientes.
---
## Principio: que siempre haya salida

Automatizar la atención sirve para registrar, informar y ordenar. Sirve mal para discutir. La regla: en cualquier momento, el cliente puede llegar a una persona, y la persona recibe todo el contexto.

| Automatizar | Con revisión | Siempre persona |
|---|---|---|
| Acuse de recibo y plazo | Borradores de respuesta | Reclamaciones formales |
| Estado de un pedido | Sugerencia de solución | Cliente enfadado o vulnerable |
| Preguntas de horario, garantía, envíos | Propuesta de prioridad | Devoluciones de dinero excepcionales |
| Recordatorio de citas | Resumen de la conversación | Salud, derecho, seguridad |

## El recorrido

```flujo
inicio: Contacto por web, correo, teléfono o mensajería
paso: Registrar un único caso y acusar recibo
paso: Clasificar y fijar plazo en horario laborable
ok: ¿Hay respuesta fiable en la base?
humano: Si no, o si es sensible, atiende una persona
fin: Cerrar, medir y alimentar la base
```

## Avisa de que es una máquina

Desde el 2 de agosto de 2026 el artículo 50 del Reglamento de IA exige, en general, informar de que se habla con una IA salvo que resulte evidente. Texto de ejemplo: «Soy un asistente automático de [empresa]. Puedo consultar tu pedido; para otra cosa te paso con una persona».

## Plazos que vencen solos

La demostración de incidencias calcula la fecha límite en horario laborable, agrupa las repetidas y marca las vencidas. A fecha simulada del 22/12/2026, con ocho avisos ficticios, hay tres vencidas y dos para triaje humano.

![Panel por prioridad con vencidas escaladas](../recortes/incidencias-resultado.png)

La demo prepara los avisos; no los envía. Calendario de ejemplo: lunes a viernes de 9:00 a 18:00. [Probarla](https://nodavecta.es/demos/06-incidencias/).

## Responder solo con fuente

Un asistente de preguntas frecuentes debe citar de dónde saca la respuesta y callar cuando no hay evidencia.

![Demostración 07: cita el apartado o dice que no lo sabe](../recortes/asistente-resultado.png)

Para llegar ahí: documentos revisados, un responsable por documento y una revisión semanal de las preguntas sin respuesta. Más en [asistentes sobre documentación](https://nodavecta.es/recursos/rag-sobre-documentacion/).

## WhatsApp y mensajería

La API de WhatsApp Business tiene reglas propias (plantillas, ventanas de conversación y consentimiento) y coste por mensaje o conversación según las tarifas vigentes. Revisa las condiciones de tu proveedor antes de diseñar el flujo y lee [WhatsApp Business](https://nodavecta.es/recursos/whatsapp-business-automatizacion/).

## Qué medir para no empeorar

| Indicador | Trampa que evita |
|---|---|
| Casos resueltos y confirmados por el cliente | Contar como resuelto lo abandonado |
| Reaperturas | Respuestas que no resuelven |
| Derivaciones a persona y su tiempo de espera | El bucle sin salida |
| Valoración y comentarios negativos | Métricas que se ven bien y clientes que no |

## Números orientativos

SIMULADO: 250 casos al mes, de 6 a 2 minutos de registro, a 19 €/h: unas 17 horas, 316 €. Implantación orientativa de 2.100 a 4.500 € y 10 a 60 € al mes de terceros. La mejora en plazos y en casos que no se pierden suele pesar más que las horas.

> [!CTA]
> Dibujemos juntos tu recorrido actual y dónde se pierden casos. [Conversación inicial](https://nodavecta.es/contacto/).
