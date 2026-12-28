---
titulo: Automatizar el CRM y el seguimiento comercial
slug: automatizar-crm-ventas
descripcion: Capturar contactos, evitar duplicados, asignar, recordar seguimientos y medir el embudo sin convertir el CRM en una carga.
categoria: guia
cluster: ventas-y-clientes
keyword: automatizar CRM
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: automatizar-presupuestos,automatizar-correo,automatizar-informes
---
Un CRM automatizado consigue que ningún contacto se quede sin siguiente acción, que no haya fichas duplicadas y que el equipo no teclee dos veces. Empieza por capturar bien los contactos y por una regla: **toda oportunidad abierta tiene un responsable y una fecha**. Lo demás viene después.

## Etapas que se entienden

| Etapa | Criterio de entrada | Acción automática |
|---|---|---|
| Nuevo | Llega un contacto | Asignar y avisar |
| Cualificado | Hay necesidad, presupuesto o plazo | Crear tarea de propuesta |
| Propuesta enviada | Presupuesto emitido | Seguimiento a los 5 días |
| Negociación | Respuesta del cliente | Avisar si hay 10 días sin actividad |
| Ganada / perdida | Decisión | Pedir motivo de pérdida |

Si una etapa no tiene criterio de entrada objetivo, cada comercial la usará a su manera.

## Captura sin duplicados

```flujo
inicio: Contacto desde web o correo
paso: Normalizar nombre, correo y teléfono
paso: Buscar coincidencias
humano: Decidir si son el mismo
paso: Crear o actualizar ficha
fin: Tarea con fecha para el responsable
```

La coincidencia exacta de correo se puede unir sola; un parecido de nombre no. Unir mal dos clientes es peor que tener dos fichas.

## Ejemplo de embudo (hipotético)

En un trimestre: 120 contactos, 48 cualificados (40 %), 30 propuestas (62,5 % de los cualificados), 9 ganadas (30 % de las propuestas). Conversión global: 9 / 120 = **7,5 %**. Si de las 30 propuestas, 12 no tuvieron ningún seguimiento, ahí está la primera mejora, y no en captar más. Si se recuperara una venta más por trimestre de 2.000 € de margen, serían 8.000 € al año; es una hipótesis que se confirma o descarta midiendo, no un resultado prometido.

## Qué automatizar primero

1. Alta de contactos desde formularios.
2. Asignación con reglas (zona, producto).
3. Recordatorios de tareas vencidas.
4. Registro de correos vinculados a la ficha.
5. Informe semanal de oportunidades paradas.

## Consentimiento y comunicaciones

Guarda el origen de cada contacto y la base que permite escribirle. El artículo 21 de la LSSI exige consentimiento previo para comunicaciones comerciales electrónicas, con la excepción de clientes con relación contractual previa sobre productos similares propios, y siempre con opción gratuita de oponerse. Incluye un mecanismo de baja que actualice el CRM de inmediato. Las campañas automáticas que ignoran la baja son el error más visible.

## Errores habituales

- Pedir 30 campos obligatorios: nadie los rellenará con datos ciertos.
- Automatizar secuencias de correo que siguen aunque el cliente haya contestado.
- Puntuar contactos con fórmulas que nadie entiende.
- Comprar listas y volcarlas: problemas legales y de reputación.
- No archivar lo perdido: el embudo se llena de fantasmas.

## Lo que no hará un CRM

No arregla una oferta débil ni sustituye la conversación. Tampoco sirve si dirección pide informes pero no usa los datos. Antes de cambiar de herramienta, prueba con la actual y una regla de disciplina durante un mes; si no se cumple, el problema no es el software.

## Cómo medir

Tiempo hasta la primera respuesta, porcentaje de oportunidades sin siguiente acción, conversión por etapa y motivos de pérdida. Toma la línea base antes de cambiar nada.

## Limpiar antes de automatizar

Automatizar sobre una base sucia multiplica el problema. Antes: elimina contactos sin dato de contacto utilizable, unifica empresas repetidas, cierra oportunidades sin movimiento desde hace más de seis meses (con motivo) y acuerda qué campos son obligatorios. Deja solo los que de verdad se usan para decidir: nombre, empresa, canal de origen, necesidad, responsable y siguiente fecha.

## Que el equipo lo use

Nadie rellena por obligación lo que no le devuelve nada. Cada automatismo debe ahorrar trabajo al comercial: la ficha se crea sola, el correo queda registrado, el recordatorio llega a tiempo. Revisad en la reunión semanal la lista de oportunidades sin siguiente acción, cinco minutos. Esa costumbre vale más que cualquier puntuación predictiva.

## Puesta en marcha

Primer mes, alta automática y asignación. Segundo, tareas y avisos. Tercero, informe de conversión con datos ya consistentes. Si intentas todo a la vez, no sabrás qué funciona ni qué estorba.

## Elegir CRM, puntuar y gestionar bajas

### ¿Qué CRM elegir?

El que se integre con tu correo, permita exportar todo, tenga un coste que asumas a dos años y que el equipo vaya a usar. Prueba con datos reales anonimizados durante dos semanas antes de decidir.

### ¿Sirve puntuar contactos automáticamente?

Con poco volumen, una regla sencilla (encaja con el perfil, ha pedido presupuesto) es más transparente que un modelo. Si usas puntuación, que se pueda explicar y que no descarte contactos sin que alguien los vea.

### ¿Cómo tratar las bajas y las supresiones?

Un solo lugar donde se registren y que todos los envíos consulten. Si hay varias herramientas, la sincronización de bajas es lo primero que se prueba.

## Revisión semanal en cinco puntos

Una reunión corta basta si se mira siempre lo mismo:

- [ ] Oportunidades abiertas sin siguiente fecha.
- [ ] Propuestas con más de diez días sin respuesta.
- [ ] Contactos nuevos sin responsable asignado.
- [ ] Fichas posiblemente duplicadas pendientes de decisión.
- [ ] Motivos de las oportunidades perdidas esta semana y qué se cambia por ellos.

Si una semana la lista no muestra nada, comprueba también que las altas siguen entrando: un formulario roto produce el mismo silencio que un equipo al día.

## Reglas de fusión de duplicados

Escribe qué campos mandan cuando dos fichas son la misma empresa o persona. Una propuesta:

| Campo | Se conserva |
|---|---|
| Correo y teléfono | El verificado más reciente |
| Historial de actividades | Todos, sin borrar |
| Responsable | El de la oportunidad abierta |
| Consentimiento | El más restrictivo (si hay baja, baja) |
| Origen | El primero, para no alterar estadísticas |

La fila de consentimiento es la delicada: al unir fichas, una baja nunca debe perderse.

## Sin siguiente acción no hay oportunidad

Ejemplo ficticio: 45 oportunidades abiertas. 12 no tienen fecha siguiente y 7 la tienen vencida hace más de dos semanas. Son 19 de 45, el 42 %, que dependen de que alguien se acuerde. Antes de comprar una herramienta nueva, resuelve esos 19 en una reunión: cerrar con motivo o poner fecha. Si al mes siguiente vuelve a haber un porcentaje parecido, el problema es de hábitos y la automatización útil es el aviso diario de oportunidades sin fecha, enviado a quien las tiene.

## Casos que rompen la captura

- El mismo formulario enviado dos veces con un minuto de diferencia.
- Una persona que escribe desde un correo personal y otro de empresa.
- Spam que llena las fichas de datos falsos: filtra antes de crear.
- Un contacto que es a la vez proveedor y cliente.
- Un nombre con mayúsculas, tildes o espacios distintos.

Pruébalos con datos inventados y comprueba qué ficha queda.

## Qué no medir

Evita premiar el número de llamadas o de correos registrados: se optimiza lo que se cuenta, y aparecen actividades vacías. Mide resultado y calidad de seguimiento. Un comercial con pocas actividades y muchas ventas no está haciendo nada mal; uno con muchas actividades y ninguna fecha siguiente, sí.

## Exportar antes de necesitarlo

Haz una prueba de exportación completa (contactos, oportunidades, actividades y notas) el primer mes. Guarda el resultado. Si el proveedor cambia de condiciones, sabrás qué puedes llevarte y en qué formato. Lo que no se puede exportar no es tuyo en la práctica. Si trabajas con presupuestos, conecta el final de este proceso con [la automatización de presupuestos](/recursos/automatizar-presupuestos/).

## Señales de que el CRM ayuda

A los tres meses, mira si bajaron las oportunidades sin fecha y el tiempo de primera respuesta. Pregunta también al equipo qué tareas dejaron de hacer a mano. Si la respuesta es ninguna, el sistema está pidiendo datos sin devolver nada y conviene simplificarlo antes de añadir reglas. La [calculadora de ROI](/herramientas/calculadora-roi/) sirve para decidir si ampliar.

En agencias con contactos de portales inmobiliarios, el reparto y los duplicados tienen matices propios que recoge la guía para [inmobiliarias](/recursos/automatizacion-para-inmobiliarias/).

## Cuándo basta una hoja

Con menos de una docena de oportunidades al mes, una hoja bien mantenida puede bastar. La predicción de ventas con pocos datos no es fiable.

Prueba la [demo de CRM](/demos/08-crm/) con datos ficticios. Sigue con [presupuestos](/recursos/automatizar-presupuestos/) y el área de [ventas](/departamentos/ventas/). Si hay que conectar varios sistemas, [integraciones y API](/servicios/integraciones-api/).

## Fuentes

- Ley 34/2002 (LSSI), artículo 21: https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758 (consultado el 28-12-2026).
- AEPD, resolución con interpretación del artículo 21: https://www.aepd.es/es/documento/2018-0164.pdf (consultado el 28-12-2026).

> [!CTA]
> ¿Cuántas propuestas abiertas no tienen fecha de seguimiento? Si no lo sabes, [empecemos ahí](/contacto/).
