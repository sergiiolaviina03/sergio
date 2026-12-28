---
titulo: Make, n8n o Power Automate: cuál elegir en una pyme
slug: make-vs-n8n-vs-power-automate
descripcion: Comparativa práctica de Make, n8n y Power Automate: modelo de cobro, licencia, mantenimiento y en qué caso elegir cada uno.
categoria: comparativa
cluster: tecnologias
keyword: make vs n8n vs power automate
intencion: comparar
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: zapier-vs-make, rpa-vs-api, idempotencia-y-reintentos, webhooks-explicados
---
Respuesta corta: elige **Power Automate** si tu empresa ya vive en Microsoft 365 y tus sistemas tienen conector; **Make** si necesitas integrar aplicaciones en la nube con un editor visual y quieres que lo mantenga alguien no programador; **n8n** si tienes a alguien técnico, necesitas alojar los datos en tu propia infraestructura o el volumen de pasos hace caro cobrar por operación. Ninguna es mejor en general. Lo que decide es dónde están tus datos, cuánto se va a ejecutar y quién lo va a cuidar dentro de un año.

## Cómo cobra cada una (y por qué importa más que el precio de entrada)

La unidad de facturación cambia el diseño del flujo. Un proceso de ocho pasos que se ejecuta 1.000 veces al mes no cuesta lo mismo si se paga por paso, por ejecución completa o por usuario.

| Plataforma | Unidad de cobro | Precio publicado consultado | Efecto en el diseño |
| --- | --- | --- | --- |
| Make | Créditos: cada acción de módulo consume uno | Core desde 12 USD al mes (la página no aclara si es pago mensual o anual). Plan gratuito: 1.000 créditos y 2 escenarios activos | Conviene filtrar pronto y agrupar |
| n8n Cloud | Ejecución completa del flujo, tenga los pasos que tenga | Starter 20 € al mes (2.500 ejecuciones) y Pro 50 € (10.000), facturación anual | Los flujos largos no encarecen |
| Power Automate | Licencia por usuario o por bot | Premium 13 € por usuario y mes, Process 130 € por bot y mes (sin IVA, anual) | El coste depende de quién y cuántos procesos desatendidos |

Son precios de las páginas oficiales en la fecha de consulta, sin impuestos cuando así lo indican, y cambian con frecuencia. La propia página de Microsoft avisa de variaciones según país y configuración, y distintas versiones regionales muestran importes diferentes. Compruébalos antes de presupuestar.

n8n tiene además una edición Community que se puede alojar sin coste de licencia. «Sin coste de licencia» no es gratis: hay que pagar el servidor, las copias, las actualizaciones y las horas de quien responde cuando se cae.

## La licencia de n8n, explicada sin atajos

n8n no es software libre en el sentido habitual: se distribuye con la Sustainable Use License. Según sus preguntas frecuentes, sí permite el uso interno en tu empresa y que un consultor construya, ejecute y mantenga flujos para clientes, e incluso cobre por instalarlo en la infraestructura del cliente. No permite ofrecer n8n como servicio en el que terceros creen sus propios flujos, ni meterlo dentro de un producto en el que el usuario final los configure. Si tu caso es intermedio, hay que preguntar a n8n antes de construir.

## Un ejemplo concreto

Situación ficticia: una distribuidora recibe pedidos por correo con un Excel adjunto, unos 300 al mes. Hay que leer el adjunto, validar referencias contra el catálogo, crear el pedido en el ERP y avisar al comercial.

```flujo
inicio: Llega un correo con pedido adjunto
paso: Leer el Excel y normalizar columnas
ok: Validar referencias, cantidades y cliente
humano: Revisar líneas que no cuadran
paso: Crear pedido en el ERP por API
fin: Aviso al comercial y registro
```

- Con **Power Automate** tiene sentido si el buzón es de Outlook, el catálogo está en SharePoint o Dataverse y el ERP ofrece conector o API. Si el ERP solo se maneja por pantalla, habría que añadir un flujo de escritorio, con su licencia.
- Con **Make** el escenario se monta rápido. Con 300 pedidos y muchas líneas, hay que contar créditos: recorrer cada línea multiplica las acciones.
- Con **n8n** cada pedido es una ejecución, sean cuantas sean las líneas. A cambio, alguien tiene que saber leer un error de JSON.

## Lista de decisión

Puntúa cada respuesta afirmativa hacia la plataforma indicada.

- ¿Casi todo tu trabajo está en Outlook, Teams, SharePoint y Excel? Power Automate.
- ¿Tienes que automatizar un programa de escritorio sin API? Power Automate con flujos de escritorio, o revisa antes [RPA frente a API](/recursos/rpa-vs-api/).
- ¿Conectas varias aplicaciones web y quieres que un perfil administrativo entienda el diagrama? Make.
- ¿Los datos no pueden salir de tu servidor, o necesitas código dentro del flujo? n8n autoalojado.
- ¿No tienes a nadie que actualice y vigile un servidor? Descarta el autoalojamiento.
- ¿Ya pagas Zapier y funciona? No migres por moda; lee [Zapier frente a Make](/recursos/zapier-vs-make/).

## Lo que ninguna resuelve sola

Las tres permiten reintentos y gestión de errores, pero no los diseñan por ti. Hay que decidir qué pasa cuando el ERP no responde, cómo se evita crear dos veces el mismo pedido y quién recibe el aviso. Está explicado en [idempotencia y reintentos](/recursos/idempotencia-y-reintentos/).

Tampoco resuelven la protección de datos por el hecho de elegirlas. Si el flujo trata datos personales, hay que revisar contrato de encargo, ubicación del tratamiento y subencargados: mira [RGPD en automatizaciones](/recursos/rgpd-en-automatizaciones/).

## Coste total: lo que falta en la tabla de precios

- Horas de construcción y de pruebas con casos raros.
- Licencias o consumos de los sistemas conectados (un ERP puede cobrar el acceso por API).
- Mantenimiento: las API cambian, las credenciales caducan, los formularios se rediseñan.
- Coste de salida: ninguna plataforma exporta a otra. Migrar es reconstruir, así que documenta la lógica fuera de la herramienta.

En Nodavecta partimos del proceso, no de la herramienta. Puedes ver el enfoque por plataforma en [Make](/tecnologias/make/), [n8n](/tecnologias/n8n/) y [Power Automate](/tecnologias/power-automate/), y el detalle en [integraciones y API](/servicios/integraciones-api/).

## Cómo hacer una prueba de dos semanas que sirva

No decidas con la demo del fabricante. Elige un proceso pequeño pero real y constrúyelo, como mínimo, en la candidata principal:

1. Escribe antes el resultado esperado y diez casos raros: adjunto vacío, referencia inexistente, pedido repetido.
2. Construye el flujo y anota las horas, incluidas las de entender errores.
3. Ejecuta los diez casos y mira qué ve una persona no técnica cuando algo falla.
4. Calcula el consumo con el volumen mensual real y con el doble.
5. Entrega el flujo a otra persona y pídele que explique qué hace.

El quinto punto es el que más predice el coste a un año. Un flujo que solo entiende su autor es una dependencia, sea cual sea la marca.

## Preguntas de gobierno antes de firmar

Quién es el titular de la cuenta, cómo se dan y quitan accesos, dónde se guardan las credenciales, quién recibe los avisos de fallo y qué ocurre si la tarjeta de pago caduca. Son preguntas aburridas que evitan la mayoría de los paros que no tienen que ver con la tecnología.

## Cómo contar el consumo antes de elegir

Toma tu proceso y lista sus pasos. Ejemplo ficticio con 300 pedidos al mes y 5 líneas de media: leer correo, leer adjunto, validar cada línea, crear el pedido y avisar. En Make, si validar una línea es un módulo, cada pedido usa unos 3 + 5 + 1 = 9 créditos, unos 2.700 al mes, a los que hay que sumar las ejecuciones que solo comprueban si hay correo. En n8n, los mismos 300 pedidos son 300 ejecuciones, con independencia de las líneas. En Power Automate, el coste lo marca la licencia y no el número de pedidos, salvo los límites de cada plan. Repite la cuenta con el doble de volumen: las tres respuestas divergen y es ahí donde se decide.

## Errores de elección que se repiten

- Elegir por el número de conectores sin comprobar la acción concreta.
- Contratar el plan según el mes medio y quedarse sin consumo en campaña.
- Autoalojar para ahorrar licencia sin nadie que actualice el servidor.
- Construir en la cuenta personal de un empleado.
- Ignorar que la licencia de n8n limita revenderlo como servicio.

## Si ya tienes una plataforma

Cambiar de herramienta cuesta horas de reconstrucción y pruebas. Antes de migrar, comprueba si el problema es de la plataforma o del diseño: un escenario que gasta créditos en exceso suele arreglarse filtrando antes o agrupando líneas. Si el problema es de propiedad o de conocimiento, se resuelve documentando y cambiando cuentas, sin migrar.

## Decisión por escrito

Deja en una página la herramienta elegida, los dos motivos principales, lo que se descartó y por qué, el coste estimado a doce meses y el día en que se revisará. Dentro de un año nadie recordará los motivos, y esa página evita volver a discutirlos desde cero. Para tareas de escritorio sin API, contrasta antes [RPA frente a API](/recursos/rpa-vs-api/).

## Límites de esta comparativa

No hemos medido rendimiento ni disponibilidad de las tres plataformas, y no incluimos planes Enterprise, que se negocian. Los catálogos de conectores cambian cada mes: antes de decidir, comprueba que el conector concreto de tu programa tiene la acción que necesita, no solo su logotipo en la lista.

> [!CTA]
> Trae un proceso real y te decimos qué plataforma encaja y cuánto cuesta mantenerla. Usa el [comparador](/herramientas/comparador/) o pide una [conversación inicial](/contacto/).

## Fuentes

- [Precios de Make](https://www.make.com/en/pricing), consultado el 2026-12-28.
- [Precios de n8n](https://n8n.io/pricing/), consultado el 2026-12-28.
- [n8n: preguntas sobre la licencia Community](https://docs.n8n.io/n8n-community-license/community-license/license-faq.md), consultado el 2026-12-28.
- [Precios de Power Automate, Microsoft España](https://www.microsoft.com/es-es/power-platform/products/power-automate/pricing), consultado el 2026-12-28.
