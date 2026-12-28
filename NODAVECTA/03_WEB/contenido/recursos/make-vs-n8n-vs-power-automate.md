---
titulo: Make, n8n o Power Automate: cuál elegir en una pyme
slug: make-vs-n8n-vs-power-automate
descripcion: Comparativa práctica de Make, n8n y Power Automate: modelo de cobro, licencia, mantenimiento y en qué caso elegir cada uno.
categoria: comparativa
cluster: tecnologias
keyword: make vs n8n vs power automate
intencion: comparar
fecha: 2026-12-28
relacionados: zapier-vs-make, rpa-vs-api, idempotencia-y-reintentos, webhooks-explicados
---
Respuesta corta: elija **Power Automate** si su empresa ya vive en Microsoft 365 y sus sistemas tienen conector; **Make** si necesita integrar aplicaciones en la nube con un editor visual y quiere que lo mantenga alguien no programador; **n8n** si tiene a alguien técnico, necesita alojar los datos en su propia infraestructura o el volumen de pasos hace caro cobrar por operación. Ninguna es mejor en general. Lo que decide es dónde están sus datos, cuánto se va a ejecutar y quién lo va a cuidar dentro de un año.

## Cómo cobra cada una (y por qué importa más que el precio de entrada)

La unidad de facturación cambia el diseño del flujo. Un proceso de ocho pasos que se ejecuta 1.000 veces al mes no cuesta lo mismo si se paga por paso, por ejecución completa o por usuario.

| Plataforma | Unidad de cobro | Precio publicado consultado | Efecto en el diseño |
| --- | --- | --- | --- |
| Make | Créditos: cada acción de módulo consume uno | Core desde 12 USD al mes (la página no aclara si es pago mensual o anual). Plan gratuito: 1.000 créditos y 2 escenarios activos | Conviene filtrar pronto y agrupar |
| n8n Cloud | Ejecución completa del flujo, tenga los pasos que tenga | Starter 20 € al mes (2.500 ejecuciones) y Pro 50 € (10.000), facturación anual | Los flujos largos no encarecen |
| Power Automate | Licencia por usuario o por bot | Premium 13 € por usuario y mes, Process 130 € por bot y mes (sin IVA, anual) | El coste depende de quién y cuántos procesos desatendidos |

Son precios de las páginas oficiales en la fecha de consulta, sin impuestos cuando así lo indican, y cambian con frecuencia. La propia página de Microsoft avisa de variaciones según país y configuración, y distintas versiones regionales muestran importes diferentes. Compruébelos antes de presupuestar.

n8n tiene además una edición Community que se puede alojar sin coste de licencia. «Sin coste de licencia» no es gratis: hay que pagar el servidor, las copias, las actualizaciones y las horas de quien responde cuando se cae.

## La licencia de n8n, explicada sin atajos

n8n no es software libre en el sentido habitual: se distribuye con la Sustainable Use License. Según sus preguntas frecuentes, sí permite el uso interno en su empresa y que un consultor construya, ejecute y mantenga flujos para clientes, e incluso cobre por instalarlo en la infraestructura del cliente. No permite ofrecer n8n como servicio en el que terceros creen sus propios flujos, ni meterlo dentro de un producto en el que el usuario final los configure. Si su caso es intermedio, hay que preguntar a n8n antes de construir.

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

Puntúe cada respuesta afirmativa hacia la plataforma indicada.

- ¿Casi todo su trabajo está en Outlook, Teams, SharePoint y Excel? Power Automate.
- ¿Tiene que automatizar un programa de escritorio sin API? Power Automate con flujos de escritorio, o revise antes [RPA frente a API](/recursos/rpa-vs-api/).
- ¿Conecta varias aplicaciones web y quiere que un perfil administrativo entienda el diagrama? Make.
- ¿Los datos no pueden salir de su servidor, o necesita código dentro del flujo? n8n autoalojado.
- ¿No tiene a nadie que actualice y vigile un servidor? Descarte el autoalojamiento.
- ¿Ya paga Zapier y funciona? No migre por moda; lea [Zapier frente a Make](/recursos/zapier-vs-make/).

## Lo que ninguna resuelve sola

Las tres permiten reintentos y gestión de errores, pero no los diseñan por usted. Hay que decidir qué pasa cuando el ERP no responde, cómo se evita crear dos veces el mismo pedido y quién recibe el aviso. Está explicado en [idempotencia y reintentos](/recursos/idempotencia-y-reintentos/).

Tampoco resuelven la protección de datos por el hecho de elegirlas. Si el flujo trata datos personales, hay que revisar contrato de encargo, ubicación del tratamiento y subencargados: vea [RGPD en automatizaciones](/recursos/rgpd-en-automatizaciones/).

## Coste total: lo que falta en la tabla de precios

- Horas de construcción y de pruebas con casos raros.
- Licencias o consumos de los sistemas conectados (un ERP puede cobrar el acceso por API).
- Mantenimiento: las API cambian, las credenciales caducan, los formularios se rediseñan.
- Coste de salida: ninguna plataforma exporta a otra. Migrar es reconstruir, así que documente la lógica fuera de la herramienta.

En Nodavecta partimos del proceso, no de la herramienta. Puede ver el enfoque por plataforma en Make, n8n y Power Automate, y el detalle de integraciones en integraciones y API.

## Cómo hacer una prueba de dos semanas que sirva

No decida con la demo del fabricante. Elija un proceso pequeño pero real y constrúyalo, como mínimo, en la candidata principal:

1. Escriba antes el resultado esperado y diez casos raros: adjunto vacío, referencia inexistente, pedido repetido.
2. Construya el flujo y anote las horas, incluidas las de entender errores.
3. Ejecute los diez casos y mire qué ve una persona no técnica cuando algo falla.
4. Calcule el consumo con el volumen mensual real y con el doble.
5. Entregue el flujo a otra persona y pídale que explique qué hace.

El quinto punto es el que más predice el coste a un año. Un flujo que solo entiende su autor es una dependencia, sea cual sea la marca.

## Preguntas de gobierno antes de firmar

Quién es el titular de la cuenta, cómo se dan y quitan accesos, dónde se guardan las credenciales, quién recibe los avisos de fallo y qué ocurre si la tarjeta de pago caduca. Son preguntas aburridas que evitan la mayoría de los paros que no tienen que ver con la tecnología.

## Límites de esta comparativa

No hemos medido rendimiento ni disponibilidad de las tres plataformas, y no incluimos planes Enterprise, que se negocian. Los catálogos de conectores cambian cada mes: antes de decidir, compruebe que el conector concreto de su programa tiene la acción que necesita, no solo su logotipo en la lista.

> [!CTA]
> Traiga un proceso real y le decimos qué plataforma encaja y cuánto cuesta mantenerla. Use el [comparador](/herramientas/comparador/) o pida una [conversación inicial](/contacto/).

## Fuentes

- [Precios de Make](https://www.make.com/en/pricing), consultado el 2026-12-28.
- [Precios de n8n](https://n8n.io/pricing/), consultado el 2026-12-28.
- [n8n: preguntas sobre la licencia Community](https://docs.n8n.io/n8n-community-license/community-license/license-faq.md), consultado el 2026-12-28.
- [Precios de Power Automate, Microsoft España](https://www.microsoft.com/es-es/power-platform/products/power-automate/pricing), consultado el 2026-12-28.
