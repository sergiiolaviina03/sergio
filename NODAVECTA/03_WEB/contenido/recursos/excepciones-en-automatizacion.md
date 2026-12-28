---
titulo: Excepciones: lo que decide si una automatización sirve
slug: excepciones-en-automatizacion
descripcion: Cómo identificar, clasificar y enrutar las excepciones de un proceso automatizado para que nada se pierda en silencio.
categoria: guia
cluster: metodo
keyword: excepciones en automatización
intencion: informativa
fecha: 2026-12-28
relacionados: mapear-un-proceso,mantenimiento-de-automatizaciones,errores-al-automatizar
---
Una excepción es cualquier caso que no puede seguir el camino normal sin que alguien decida algo o sin que falte un dato. Una automatización buena no pretende resolverlas todas: las **detecta, las aparta, avisa a la persona adecuada y guarda el contexto**. Una mala las ignora o las procesa como si fueran normales, y el daño aparece semanas después.

## Cuatro familias de excepciones

| Familia | Ejemplo | Respuesta habitual |
|---|---|---|
| De datos | Falta el NIF, fecha ilegible, importe con formato raro | Devolver o completar a mano |
| De negocio | Pedido de un cliente con deuda, descuento fuera de rango | Aprobación humana |
| Técnica | El programa de gestión no responde, caduca la clave | Reintentar y alertar |
| De confianza | El OCR duda, dos clientes con nombre parecido | Revisión antes de registrar |

La distinción importa porque cada familia tiene un dueño distinto. Las técnicas van a quien mantiene el sistema; las de negocio, a quien tiene autoridad para decidir.

## El diseño mínimo de una ruta de excepciones

```flujo
inicio: Entra un caso
paso: Validar campos y reglas
humano: Cola de revisión si no cumple
paso: Procesar los casos correctos
ok: Conciliar entradas y salidas
fin: Cierre con todo caso en un estado
```

La última comprobación es la que casi nadie pone: cada entrada debe acabar en un estado conocido (hecha, pendiente de persona, rechazada). Si entraron 120 y la suma de estados da 118, algo se ha perdido y hay que saberlo hoy.

## Ejemplo de cálculo (hipotético)

Un flujo de facturas procesa 500 documentos al mes. En las pruebas, 60 quedan en revisión (12 %). Cada revisión lleva 4 minutos: 60 × 4 = 240 minutos, **4 horas al mes**. Si las 500 se hacían a mano a 5 minutos, eran 2.500 minutos, unas 41,7 horas. Ahora quedan 4 horas de revisión, pero solo si la proporción se mantiene. Si sube al 40 % (200 facturas), la revisión sería de 800 minutos, 13,3 horas, y además alguien debe revisar muestras de las que pasan solas.

La tasa de excepciones es, por tanto, un indicador de producto: se mide cada mes y se investiga cuando sube.

## Qué debe llevar cada excepción

- Identificador del caso y fecha de entrada.
- Motivo, en lenguaje comprensible («importe no coincide con la suma de líneas»), no un código.
- El documento o los datos originales, enlazados.
- Responsable y plazo.
- Qué se hizo con él, para aprender.

## Umbrales y confianza

En extracción de datos con IA u OCR, la confianza que da la herramienta no es una garantía de acierto. Combínala con reglas comprobables: que la base más el IVA dé el total, que el NIF tenga dígito de control válido, que la fecha no sea futura. Lo que pasa esas reglas merece más crédito que lo que solo tiene confianza alta.

## Errores reales y cómo evitarlos

**Reintentar sin límite.** Un servicio caído acaba generando duplicados o bloqueos. Pon un máximo y esperas crecientes, y asegúrate de que repetir no crea dos registros. Se trata en [idempotencia y reintentos](/recursos/idempotencia-y-reintentos/).

**Avisar a todos.** Una alerta que llega a cinco personas no la lee ninguna. Un dueño y un suplente.

**Correos que nadie abre.** Una cola visible con contador funciona mejor que cientos de avisos.

**No tratar el silencio.** Si una fuente deja de enviar datos, no hay error, solo nada. Vigila también que llegue el volumen esperado.

**Borrar el caso fallido.** Sin el original no hay forma de reprocesar.

## Cómo descubrirlas antes de construir

Reúne 50 casos reales recientes, de meses distintos, y márcalos como normal o no. Pregunta a quien los tramitó qué hizo con cada raro. Con eso salen la mayoría de las reglas y una primera tasa. Lo que no aparezca en esos 50 aparecerá en producción; por eso la primera semana conviene que una persona revise todo. El [mapa del proceso](/recursos/mapear-un-proceso/) es el lugar donde registrarlo.

## Criterio para dejar de automatizar

Si más de la mitad de los casos necesitan persona, y no hay forma de bajar la cifra con mejores datos de entrada, probablemente solo convenga automatizar la preparación (clasificar, reunir documentos, proponer) y dejar la decisión a la persona. Es un resultado válido y mucho más barato de mantener.

## La cola de revisión que se usa

Una cola útil ordena por antigüedad y por riesgo, muestra el motivo en la primera línea y permite resolver sin salir de la pantalla: corregir el dato, aprobar, rechazar o devolver al origen. Cada resolución debe guardar quién y cuándo. Fija un plazo: si un caso lleva más de dos días laborables, avisa al suplente.

Revisa cada mes los tres motivos más frecuentes. Suelen tener arreglo en el origen: un campo obligatorio en el formulario, pedir al proveedor un formato, ampliar una tabla de equivalencias. Así la tasa baja sin tocar la lógica del flujo. Si en lugar de eso se añaden reglas especiales una a una, en un año habrá un laberinto que nadie querrá modificar.

## Dudas sobre la revisión humana

### ¿No será cansado revisar?

Sí, si la cola es larga y todos los casos parecen iguales. Alterna tareas, limita el tiempo de revisión seguida y mide cuántas aprobaciones se hacen sin cambios: si casi todas, quizá la regla es demasiado estricta. Si nunca se corrige nada y el volumen es alto, hay riesgo de que se apruebe sin leer.

### ¿Quién decide cambiar una regla?

El dueño del proceso, no quien mantiene el flujo. Se registra el cambio con fecha y motivo, se prueba con los casos guardados y solo entonces se activa. Así una regla nueva no rompe lo que antes funcionaba.

## Límites

Ninguna lista de excepciones es completa: cambian los proveedores, los formatos y las reglas. Por eso el [mantenimiento](/servicios/mantenimiento/) no es opcional. Puedes ver colas de revisión en la demo de [incidencias](/demos/06-incidencias/) y en la de [aprobaciones](/demos/14-aprobaciones/), ambas con datos ficticios.

> [!CTA]
> ¿Quieres saber cuántos casos raros tiene tu proceso? Empieza con un [diagnóstico](/diagnostico/) y 50 ejemplos reales anonimizados.
