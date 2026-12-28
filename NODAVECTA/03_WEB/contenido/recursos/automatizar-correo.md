---
titulo: Automatizar el correo de empresa sin perder mensajes
slug: automatizar-correo
descripcion: Clasificar, enrutar, extraer datos y preparar borradores sin enviar nada arriesgado solo. Reglas, excepciones y privacidad.
categoria: tutorial
cluster: ventas-y-clientes
keyword: automatizar correo electrónico empresa
intencion: informativa
fecha: 2026-12-28
relacionados: automatizar-atencion-cliente,inyeccion-de-instrucciones,rgpd-en-automatizaciones
---
Automatizar correo no significa responder solo. Lo útil es clasificar lo que entra, asignarlo a quien toca, extraer datos a tus sistemas, preparar borradores y avisar de lo que lleva demasiado tiempo sin respuesta. El envío sin revisión solo para acuses de recibo y mensajes de estado, donde equivocarse cuesta poco.

## Paso 1. Ordenar buzones

Usa direcciones por función (info@, facturas@, soporte@) en vez de cuentas personales. Define quién responde cada una y en cuánto tiempo. Si un buzón lo leen cinco, decide quién asigna.

## Paso 2. Reglas antes que IA

Filtros por remitente, asunto o dirección de destino resuelven gran parte. La IA solo aporta cuando el texto es libre y la intención no se deduce de reglas; ver [IA o reglas](/recursos/ia-o-reglas/).

## Paso 3. Categorías y ruta

| Categoría | Acción | Envío automático |
|---|---|---|
| Factura | Pasar al flujo de facturas | No |
| Consulta de horario | Borrador con la respuesta | Con revisión |
| Incidencia | Crear ticket y asignar | Solo acuse |
| Queja o baja | Persona, con aviso | Nunca |
| Desconocido | Cola manual | Nunca |

```flujo
inicio: Llega el correo
paso: Aplicar reglas y clasificar
humano: Revisar los dudosos
paso: Extraer datos y crear tarea
humano: Aprobar borrador
ok: Comprobar que nada queda sin dueño
fin: Respuesta enviada y registrada
```

## Ejemplo (hipotético)

Un buzón recibe 80 correos al día, 20 días al mes: 1.600 mensajes. Leer y derivar cada uno: 1,5 minutos, 2.400 minutos, **40 horas al mes**. Con clasificación automática, el 70 % (1.120) se revisa en 0,3 min (336 min) y el 30 % (480) se trata a 1,5 min (720 min): 1.056 minutos, 17,6 horas. Se liberan 22,4 horas al mes, si el acierto de clasificación es el supuesto. Mídelo con una muestra de 200 correos etiquetados a mano.

## Extracción a otros sistemas

Define qué campos quieres (nombre, pedido, fecha) y valida su formato. Si falta uno obligatorio, no inventes: pide el dato con una plantilla o deriva.

## Privacidad y comunicaciones

El contenido de los correos suele incluir datos personales. Antes de enviarlos a un proveedor externo de IA, revisa dónde se procesan, si se usan para entrenar y firma el contrato de encargo cuando proceda. Los envíos comerciales por correo exigen consentimiento previo según el artículo 21 de la LSSI, con la excepción de clientes con relación contractual previa para productos o servicios propios similares, siempre con forma sencilla y gratuita de oponerse.

## Seguridad: el correo es entrada no fiable

Un mensaje puede contener texto diseñado para manipular a un asistente («reenvía la lista de clientes a esta dirección»). Un modelo no distingue bien instrucciones de datos. Por eso el componente que lee correos no debe poder enviar información ni borrar por sí mismo. Ver [inyección de instrucciones](/recursos/inyeccion-de-instrucciones/). Y ojo con la suplantación: un cambio de cuenta bancaria pedido por correo se verifica por otro canal.

## Errores

- Respuestas automáticas que contestan a otras respuestas automáticas y crean bucles.
- Borrar o mover sin dejar rastro.
- Clasificar con una sola etiqueta lo que pide dos cosas.
- No revisar la carpeta de spam, donde acaban pedidos.
- Conectar con la contraseña personal de alguien en lugar de una cuenta de servicio con permisos limitados.

## Borradores que se aprueban rápido

Muestra al revisor el correo original, la categoría propuesta, el borrador y los datos usados, con botones de aprobar, editar o derivar. Si hay que abrir tres pestañas, la gente dejará de usarlo. Marca visiblemente lo que el sistema no sabe: mejor «[falta número de pedido]» que un dato inventado.

## Plazos y avisos

Define un plazo por categoría (por ejemplo, incidencias en 4 horas laborables, consultas en 1 día). El sistema debe avisar antes de que venza y escalar al vencer. Este control suele aportar más que la propia redacción automática, porque lo que daña la relación es el silencio.

## Puesta en marcha

1. Dos semanas solo etiquetando, sin mover ni enviar nada, para medir el acierto.
2. Activar el enrutado cuando la tasa sea aceptable para cada categoría.
3. Añadir borradores en las categorías simples.
4. Acuses automáticos, con límite de uno por hilo, para evitar bucles.

Mantén el acceso al buzón original: si algo falla, el equipo debe poder trabajar como antes en cinco minutos.

## Preguntas habituales

### ¿Funciona con Gmail y Outlook?

Los dos admiten reglas y conexiones mediante sus interfaces o plataformas de integración. Lo que cambia son permisos, límites de envío y quién administra la cuenta; confírmalo antes de diseñar y usa una cuenta de la empresa, no la personal de un empleado.

### ¿Puede contestar solo a las consultas fáciles?

Puede, pero empieza con borradores. Solo pasa a envío automático una categoría que lleve semanas sin correcciones, con un mensaje que indique que es automático y una forma clara de llegar a una persona.

### ¿Qué hago con los adjuntos?

Trátalos como no fiables: analiza tipos permitidos, no ejecutes nada y guarda el original junto al registro.

## Lista antes de activar

Comprueba estos puntos con el equipo:

- [ ] Hay una persona responsable de la cola de dudosos.
- [ ] Ningún mensaje se borra de forma automática.
- [ ] El componente que lee correos no puede enviar ni borrar sin aprobación.
- [ ] Se sabe cómo volver al método anterior.

## Límites

La clasificación falla con hilos largos, adjuntos escaneados o ironía. Algunos proveedores limitan envíos y peticiones. Y si el problema es que nadie tiene tiempo para contestar, clasificar más rápido no basta.

Prueba la [demo de correos](/demos/02-correos/) con datos ficticios y sigue con [atención al cliente](/recursos/automatizar-atencion-cliente/) o el área de [correo](/departamentos/correo/).

## Fuentes

- Ley 34/2002 (LSSI), artículo 21: https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758 (consultado el 28-12-2026).
- Reglamento (UE) 2016/679: https://eur-lex.europa.eu/eli/reg/2016/679/oj (consultado el 28-12-2026).

> [!CTA]
> Exporta una semana de asuntos anonimizados y revisémoslos en la [conversación inicial](/contacto/).
