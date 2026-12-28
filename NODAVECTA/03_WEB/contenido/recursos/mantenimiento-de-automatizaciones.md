---
titulo: Mantenimiento de automatizaciones: qué incluye
slug: mantenimiento-de-automatizaciones
descripcion: Qué puede romperse, qué revisar cada semana y mes, y cómo decidir entre mantenerlo tú o contratarlo.
categoria: guia
cluster: compra-y-mantenimiento
keyword: mantenimiento de automatizaciones
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: excepciones-en-automatizacion,errores-al-automatizar,contratar-consultoria-automatizacion
---
Una automatización en marcha necesita que alguien vigile que se ejecuta, que hace lo correcto y que las piezas que conecta no han cambiado. Sin eso, se degrada en silencio. El mantenimiento no es «arreglar cuando se rompa»: es detectar pronto, corregir sin duplicar datos y retirar lo que ya no sirve.

## Qué suele romperse

- Una aplicación cambia su interfaz de programación o su formulario.
- Caduca una clave, un certificado o la sesión de un usuario.
- Alguien renombra una columna de una hoja compartida.
- Un proveedor envía facturas con un diseño nuevo.
- Se supera un límite de ejecuciones del plan contratado.
- El proceso de negocio cambia y nadie avisa.

Las plataformas ofrecen herramientas para fallos puntuales. En Make, por ejemplo, el gestor de errores de reintento guarda la ejecución como incompleta para poder completarla después; requiere tener activadas las ejecuciones incompletas. Saberlo no basta: alguien tiene que mirar esa bandeja.

## Calendario de revisión

| Frecuencia | Revisar |
|---|---|
| Diaria (automática) | Alertas de error y conciliación de volumen |
| Semanal | Cola de excepciones y ejecuciones fallidas |
| Mensual | Consumo y coste de licencias, tasa de excepciones, permisos |
| Trimestral | Si el proceso sigue igual y si merece mejoras |
| Anual | Accesos de personas que se han ido, copias, retirada |

## Ejemplo de coste (hipotético)

Tres flujos en producción. Mantenerlos cuesta, a lo largo del año, unas 2 h al mes de revisión y ajustes. Si lo hace una persona interna a 25 €/h: 2 × 25 × 12 = **600 € al año**, suponiendo que sabe hacerlo y que no hay averías grandes. Contratado como Cuidado Base de Nodavecta (120 €/mes, hasta 1,5 h de ajustes, respuesta en 2 días laborables): **1.440 € al año**, sin IVA. La diferencia de 840 € compra, en ese plan, revisión ajena y un plazo de respuesta, no guardia 24/7. Si la automatización es crítica a primera hora, ese plan no basta.

## Cómo se responde a una incidencia

```flujo
inicio: Alerta o queja
paso: Parar el flujo si puede duplicar datos
humano: Activar el procedimiento manual
paso: Diagnosticar con registros
paso: Corregir y probar en entorno aparte
ok: Reprocesar solo lo pendiente
fin: Anotar causa y prevención
```

El paso de reprocesar es delicado: hay que saber qué se hizo a medias. Sin identificadores, se duplica.

## Lo mínimo que debes tener

1. Diagrama y descripción de cada flujo.
2. Lista de cuentas y claves, en un gestor de contraseñas de la empresa.
3. Procedimiento manual de respaldo.
4. Registro de cambios: qué, quién, cuándo, por qué.
5. Contacto y plazo de respuesta acordados.
6. Forma de probar sin tocar datos reales.

## ¿Interno o externo?

Hazlo dentro si hay una persona que entiende el flujo, tiene tiempo reservado y un suplente. Contrata fuera si depende de una sola persona, hay varias integraciones o nadie revisa los errores. Lo híbrido funciona: dentro, la cola de excepciones; fuera, los cambios técnicos.

## Errores

- Confiar en que la plataforma «avisará»: si nadie configura el aviso, no llega.
- Tocar producción sin copia del escenario.
- Acumular flujos sin dueño.
- No revisar el consumo y encontrarse el plan agotado a mitad de mes.
- Pagar mantenimiento sin informe de lo hecho.

## Qué pedir en un informe mensual

Si lo contratas fuera, exige una página con: ejecuciones correctas y fallidas, excepciones abiertas y su antigüedad, cambios hechos y motivo, horas consumidas del plan, consumo de licencias y riesgos conocidos (una clave que caduca en marzo, un proveedor que anuncia cambios). Un informe de una línea que dice «todo correcto» no permite decidir nada.

## Indicadores de salud

- **Tasa de fallo:** ejecuciones fallidas entre totales. Con 2.000 ejecuciones y 30 fallos, 1,5 %.
- **Tiempo de detección:** desde que falla hasta que alguien se entera.
- **Tiempo de recuperación:** hasta que se reprocesa todo.
- **Antigüedad de la cola:** la excepción más vieja sin resolver.

Los números del ejemplo son hipotéticos; el objetivo aceptable depende de lo que dependa de ese flujo. Acuérdalo por escrito antes de que haya una incidencia.

## Cuándo retirar

Si el volumen se ha desplomado, el programa de destino ya incluye la función o nadie usa la salida, apágala con orden: avisa, desactiva, revoca claves y archiva la documentación. Un flujo olvidado con permisos activos es un riesgo sin beneficio.

## Preguntas sobre el coste

### ¿Cuántas horas reservar?

Depende del número de integraciones y de cuánto cambien los sistemas ajenos, no solo del número de flujos. Empieza reservando un par de horas al mes para un proyecto pequeño, anota lo consumido y ajusta a los tres meses con datos propios en lugar de porcentajes genéricos.

### ¿El mantenimiento incluye mejoras?

No necesariamente. Corregir lo que dejó de funcionar y añadir funciones nuevas son cosas distintas. Que el contrato lo separe y diga cómo se presupuesta un cambio.

### ¿Qué pasa en vacaciones?

Que alguien más reciba las alertas y sepa activar el procedimiento manual. Pruébalo antes de la ausencia, no durante.

## Antes de dar un flujo por entregado

Pide o prepara:

- [ ] Una prueba de fallo provocado que haga saltar el aviso.
- [ ] El procedimiento manual probado por quien lo usaría.
- [ ] El acceso de un segundo responsable verificado.
- [ ] La fecha de la próxima revisión en el calendario.

## Una ficha por flujo

Antes de decidir quién mantiene, escribe lo que hay que mantener. Ejemplo ficticio:

| Campo | Contenido |
|---|---|
| Flujo | Pedidos de la web al programa de gestión |
| Disparador | Cada pedido pagado |
| Cuentas | Tienda, plataforma, programa (cuentas de empresa) |
| Caducidades | Clave de la tienda, renovar cada año |
| Aviso de fallo | Correo de operaciones y canal interno |
| Plan manual | Exportar pedidos y cargarlos a mano |
| Dueño y suplente | Dos personas con nombre |

Con esta tabla, una incidencia se atiende sin tener que descubrir nada. Sin ella, el primer cuarto de hora se va en averiguar quién tiene acceso.

## Cómo priorizar el mantenimiento

No todos los flujos merecen la misma atención. Clasifícalos por dos preguntas: qué pasa si se para un día y cuánto tardarías en darte cuenta.

- **Crítico** (afecta a cobros, entregas o plazos): aviso inmediato, conciliación diaria y plan manual ensayado.
- **Importante** (retrasa trabajo interno): aviso en el día y revisión semanal.
- **Accesorio** (un resumen que si no llega no pasa nada): revisión mensual, y valorar si sigue haciendo falta.

Dedicar el mismo cuidado a todos gasta presupuesto donde no aporta y deja cortos los que importan.

## Cambios sin sustos

Trata cada cambio como un mini proyecto: anota qué se quiere cambiar y por qué, duplica el escenario o exporta la configuración, prueba con los casos guardados, activa en un momento de poco volumen y revisa la primera ejecución real. Después apunta la fecha en el registro. Si algo va mal, podrás volver a la versión anterior sin reconstruir de memoria.

## Qué hacer cuando cambia un sistema ajeno

Los avisos de cambio de una aplicación suelen llegar a un correo que nadie lee. Suscribe el buzón de operaciones a los avisos de tus proveedores y revisa una vez al trimestre las fechas de retirada anunciadas. Cuando te enteres, calcula cuánto queda y reserva las horas antes. Un flujo que se rompe el día de la retirada era una incidencia evitable.

## Cuánto presupuestar

Para estimar el coste anual de mantenimiento interno, suma la revisión periódica y un margen para imprevistos. Ejemplo hipotético: 2 horas al mes de revisión más 8 horas al año para cambios no previstos, 32 horas; a 25 €/h, **800 €**. Los primeros meses de un flujo nuevo suelen consumir más; ajusta la cifra con tu propio registro y no con porcentajes de otra empresa.

## Qué no resuelve el mantenimiento

El mantenimiento no evita que un tercero retire una función ni garantiza disponibilidad de servicios ajenos. Y una automatización mal diseñada seguirá siendo cara de mantener: a veces conviene rehacerla o eliminarla.

Ver el servicio de [mantenimiento](/servicios/mantenimiento/), los [precios](/precios/) y las pautas de [excepciones](/recursos/excepciones-en-automatizacion/) y [reintentos](/recursos/idempotencia-y-reintentos/).

## Fuentes

- Make Help Center, gestor de errores de reintento: https://help.make.com/retry-error-handler (consultado el 28-12-2026).
- Make Help Center, resumen de gestión de errores: https://help.make.com/Overview-of-error-handling (consultado el 28-12-2026).

> [!CTA]
> ¿Quién recibe hoy el aviso si tu flujo falla? Si no hay respuesta, [hablemos](/contacto/).
