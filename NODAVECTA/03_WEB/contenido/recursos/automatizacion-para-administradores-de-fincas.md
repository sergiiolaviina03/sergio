---
titulo: Automatización para administradores de fincas
slug: automatizacion-para-administradores-de-fincas
descripcion: Incidencias, proveedores, recibos y juntas automatizados en un despacho de fincas, con el papel del RGPD y la supervisión humana.
categoria: sector
cluster: sectores
keyword: automatizacion administradores de fincas
intencion: resolver
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: rgpd-en-automatizaciones, automatizar-recordatorios-de-cobro, ocr-facturas
---
El despacho de administración de fincas vive de gestionar muchas cosas pequeñas de muchas comunidades a la vez. La automatización más rentable suele ser la de **incidencias**: un canal, un número de caso, un proveedor asignado y avisos de estado. Reduce llamadas y evita el «ya lo avisé».

## La incidencia

```flujo
inicio: Un vecino comunica una avería
ok: Identificar comunidad, ubicación y si ya está abierta
paso: Crear caso y acusar recibo
humano: Valorar urgencia y elegir proveedor
paso: Enviar orden con foto y datos mínimos
ok: Reclamar si no hay respuesta en plazo
paso: Informar a los afectados del estado
fin: Cerrar con parte y factura enlazada
```

El paso de urgencia es humano a propósito: una fuga de agua o un ascensor con alguien dentro no pueden depender de un clasificador. Pon un teléfono directo para emergencias y dilo en el primer mensaje.

## Qué más automatizar

| Proceso | Qué se automatiza | Qué queda en manos humanas |
| --- | --- | --- |
| Recibos y morosidad | Generación, conciliación, avisos | Acuerdos de pago y reclamación judicial |
| Facturas de proveedores | Captura, reparto por comunidad | Aprobación del gasto |
| Juntas | Convocatoria desde plantilla, recogida de documentos | Orden del día y acta |
| Contratos de mantenimiento | Avisos de vencimiento y revisiones | Negociación |
| Consultas repetidas | Respuesta con datos propios del vecino | Conflictos |

Para recibos, mira los [recordatorios de cobro](/recursos/automatizar-recordatorios-de-cobro/); para facturas, el [OCR](/recursos/ocr-facturas/).

## Ejemplo ficticio

Despacho con 60 comunidades y 250 incidencias al mes por teléfono, correo y mensajería. Con formulario o mensaje estructurado y número de caso, un panel muestra las abiertas, su antigüedad y el proveedor. Indicadores: incidencias sin responsable, días hasta el cierre y llamadas preguntando por el estado.

## Protección de datos

Según la AEPD, la comunidad de propietarios es la responsable del tratamiento y el administrador actúa como encargado, con contrato por escrito del artículo 28 del RGPD; al terminar la relación debe devolver los datos, sin perjuicio de conservarlos mientras puedan derivarse responsabilidades. Cada parte mantiene su registro de actividades. Consecuencias prácticas:

- El asistente o portal no puede mostrar a un vecino datos de otro.
- La morosidad no se publica ni se difunde fuera de los cauces previstos.
- Las imágenes de averías pueden contener personas: pide solo lo necesario.
- Las herramientas de IA que lean actas son subencargados.
- Al perder una comunidad, debes poder exportar y borrar sus datos sin arrastrar los de otras. Separa por comunidad desde el diseño.

La guía sectorial de la AEPD aparece marcada como en revisión; comprueba la versión vigente.

## Convocatorias y notificaciones

La Ley de Propiedad Horizontal regula cómo se convoca y notifica. Automatizar el envío no cambia los requisitos formales: mantén constancia de qué se envió, a qué dirección y cuándo, y confirma con tu criterio profesional que el canal es válido para cada propietario.

## Lista de arranque

- [ ] Ficha por comunidad y por elemento (ascensor, garaje, caldera).
- [ ] Catálogo de proveedores con plazos de respuesta acordados.
- [ ] Teléfono de urgencias separado.
- [ ] Permisos por comunidad.
- [ ] Piloto con cinco comunidades antes de ampliar.

Mira [administradores de fincas](/sectores/administradores-fincas/), la demostración de [incidencias](/demos/06-incidencias/) con datos ficticios y el departamento de [atención al cliente](/departamentos/atencion-cliente/).

## El cambio de hábitos

La parte difícil no es el formulario, es que los vecinos y proveedores lo usen. Mantén el teléfono, registra esas llamadas en el mismo sistema y devuelve al vecino algo útil: un estado que se actualiza solo. Si el portal no informa mejor que llamar, nadie lo usará.

> [!LEGAL]
> Revisa con un profesional las formalidades de la Ley de Propiedad Horizontal y la documentación de protección de datos de cada comunidad.

## Proveedores: el eslabón que se olvida

De poco sirve un canal impecable para vecinos si el fontanero recibe un mensaje sin dirección exacta ni fotos. La orden debe llevar comunidad, ubicación, descripción, contacto de acceso, horario y un enlace para confirmar fecha y adjuntar el parte. Si no confirma en el plazo acordado, el sistema avisa al gestor, que decide si insiste o cambia de proveedor. Al cabo de unos meses tendrás datos de respuesta por proveedor, útiles para negociar y para explicar en la junta.

## Facturas por comunidad

Cada factura de proveedor debe asignarse a una comunidad y, si procede, a una incidencia. La captura automática propone la comunidad por dirección o referencia; los casos ambiguos se revisan. Antes del pago, comprueba duplicados, que el trabajo conste como realizado y que la cuenta bancaria coincida con la registrada.

## Lo que ve el propietario

Un resumen periódico por comunidad, con incidencias abiertas, cerradas y gasto, reduce llamadas y da argumentos en la junta. Revísalo antes de enviarlo durante los primeros meses.

## Revisiones y vencimientos

Ascensores, extintores, calderas, seguros y contratos tienen fechas. Un calendario por comunidad con aviso anticipado, responsable y documento adjunto evita olvidos caros y da respuesta inmediata cuando un presidente pregunta. El sistema avisa; la decisión de renovar, pedir ofertas o cambiar de empresa sigue siendo del administrador y de la junta.

## Cómo medir

Antes de cambiar nada, cuenta durante un mes las incidencias recibidas, las llamadas de seguimiento y los días hasta el cierre. Sin esa línea base no sabrás si el nuevo canal ha servido.

## Errores habituales

Crear un portal que nadie mira, pedir demasiados campos para avisar de una bombilla fundida o cerrar incidencias sin confirmar que se resolvieron. Pide lo mínimo y confirma el cierre con quien avisó.

## Urgencias: reglas antes que criterios

Escribe qué palabras o situaciones saltan la cola: fuga de agua, olor a gas, persona atrapada en ascensor, humo, riesgo de caída de elementos. El sistema no las clasifica: avisa al teléfono de urgencias y, si la persona escribe por formulario, le muestra ese número de forma destacada. Prueba cada frase con ejemplos ficticios y revisa los falsos negativos, que son los peligrosos.

## Estados de una incidencia

| Estado | Condición para entrar | Aviso |
|---|---|---|
| Recibida | Hay comunidad y descripción | Acuse |
| Asignada | Proveedor elegido | Orden con datos |
| Confirmada | El proveedor da fecha | Al vecino |
| Resuelta | Parte y comprobación | Preguntar si está resuelto |
| Cerrada | Sin objeción en el plazo acordado | Factura enlazada |

El paso de «resuelta» a «cerrada» evita cerrar en falso una avería que sigue.

## Cuánto puede ahorrar, con supuestos

Con 250 incidencias y dos llamadas de seguimiento de 4 minutos cada una (supuestos), son 2.000 minutos al mes, unas **33 horas**. Si el estado visible reduce las llamadas a una de cada dos incidencias (125 llamadas, 500 minutos), se liberan unas 25 horas. La cifra depende de que los vecinos consulten el estado: mide las llamadas reales antes y después, y no contrates nada por la estimación.

## Protocolo de datos al dar de baja una comunidad

Deja escrito: qué se exporta, en qué formato, a quién se entrega, qué se conserva por posibles responsabilidades y cuándo se borra el resto. Prueba la exportación con una comunidad ficticia. Si no puedes separar los datos de una comunidad sin revisar uno a uno, el diseño tiene un problema que conviene arreglar ahora.

## Un detalle práctico

Numera cada caso y ponlo en el asunto de todos los mensajes. Así las respuestas por correo se unen solas al expediente, y una llamada se resuelve pidiendo el número. Los recibos y cobros tienen su propio recorrido en [recordatorios de cobro](/recursos/automatizar-recordatorios-de-cobro/), y la captura de facturas de proveedor en [OCR de facturas](/recursos/ocr-facturas/).

## Por dónde empezar si tienes varias tareas pendientes

Antes de abrir varios frentes, puntúa incidencias, recibos y facturas con la guía de [qué automatizar primero](/recursos/que-automatizar-primero/). Las incidencias suelen puntuar alto en frecuencia, pero si cada comunidad las gestiona de forma distinta, la estabilidad baja: acuerda primero un procedimiento común y después construye.

## Integraciones limitadas

Los programas de administración de fincas varían mucho en su capacidad de integración. Sin exportación ni API, parte del proceso seguirá siendo manual.

> [!CTA]
> Empecemos por las incidencias de una sola semana y veamos dónde se atascan. [Contacto](/contacto/).

## Fuentes

- [AEPD: comunidades de propietarios, preguntas frecuentes](https://www.aepd.es/preguntas-frecuentes/9-comunidades-de-propietarios), consultado el 2026-12-28.
- [AEPD: protección de datos y administración de fincas](https://www.aepd.es/guias/guia-administradores-fincas.pdf), consultado el 2026-12-28.
- [RGPD, artículo 28](https://gdpr-info.eu/art-28-gdpr/), consultado el 2026-12-28.
