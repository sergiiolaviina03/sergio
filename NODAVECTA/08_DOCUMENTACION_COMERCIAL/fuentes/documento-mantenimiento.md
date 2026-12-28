---
titulo: Documento de mantenimiento
subtitulo: Qué se vigila, qué se corrige, en qué plazos y qué queda fuera
tipo: Guía
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Condiciones orientativas sin IVA. No constituyen contrato. Ejemplos SIMULADOS.
---
## Por qué hace falta

Una automatización se rompe sin avisar: cambia una API, caduca una clave, alguien renombra una columna, un proveedor rediseña su factura, se agota el cupo del plan o el propio proceso cambia. El mantenimiento sirve para detectarlo pronto, corregir sin duplicar y retirar lo que ya no sirve.

## Los planes

| | Cuidado Base | Cuidado Activo | Evolución continua |
|---|---|---|---|
| Precio al mes | 120 € | 290 € | 590 € |
| Horas al mes | 1,5 h de ajustes | 4 h | 9 h |
| Respuesta | 2 días laborables | 1 día laborable | 1 día laborable (como Activo) |
| Revisión de ejecuciones | Mensual | Monitorización y alertas | Monitorización y alertas |
| Informe | No incluido | Mensual | Mensual y revisión trimestral |
| Guardia 24/7 | No | No | No |

El plazo de respuesta es el de empezar a atender, no el de resolver. Las nuevas automatizaciones se presupuestan aparte.

## Qué elegir

| Situación | Plan orientativo |
|---|---|
| Un flujo no crítico | Base |
| Varios flujos de los que depende el día | Activo |
| Se quiere seguir mejorando cada mes | Evolución continua |
| Parada intolerable de noche o en festivo | Ninguno de estos: necesita un acuerdo de guardia distinto |

## Calendario de revisión

| Frecuencia | Qué se revisa |
|---|---|
| Diaria (automática) | Alertas de error y conciliación de volumen |
| Semanal | Excepciones pendientes y ejecuciones fallidas |
| Mensual | Consumo y coste de licencias, tasa de excepciones, permisos |
| Trimestral | Si el proceso sigue igual y si merece mejoras |
| Anual | Accesos de quien se fue, copias y retirada de flujos |

La frecuencia efectiva de cada punto depende del plan: en Base la revisión es mensual.

## Cómo se atiende una incidencia

```flujo
inicio: Alerta o aviso del cliente
paso: Parar el flujo si puede duplicar datos
humano: Activar el procedimiento manual
paso: Diagnosticar con los registros
paso: Corregir y probar en entorno aparte
ok: Reprocesar solo lo pendiente
fin: Anotar causa y prevención
```

### Gravedad

| Nivel | Ejemplo | Primera medida |
|---|---|---|
| Alta | Duplica pagos o envía mensajes erróneos | Parar de inmediato |
| Media | Se acumulan excepciones | Cola manual y corrección programada |
| Baja | Aviso de clave próxima a caducar | Planificar |

## Defecto, cambio o causa externa

| Tipo | Ejemplo | Cómo se trata |
|---|---|---|
| Defecto | No hace lo aceptado | Cubierto en el periodo de garantía (30 o 60 días) y, después, con las horas del plan |
| Cambio | Nueva regla o nuevo sistema | Horas del plan o presupuesto |
| Causa externa | Un tercero retira una función | Análisis y propuesta; sin garantía de disponibilidad ajena |

## Informe mensual

Ejecuciones correctas y fallidas, excepciones abiertas y su antigüedad, cambios y motivo, horas consumidas, consumo de licencias y riesgos conocidos. «Todo correcto» no es un informe.

| Indicador | Ejemplo SIMULADO |
|---|---|
| Ejecuciones | 2.000 |
| Fallidas | 30 (1,5 %) |
| Excepción más antigua | 3 días |
| Riesgo | Clave que caduca en marzo |

Las horas no consumidas no se presentan como ahorro; su traspaso, si existe, se acuerda en el contrato.

## Lo que aportas tú

Un responsable interno y suplente, procedimiento manual probado, aviso de cambios en tus programas o procesos y accesos con permisos justos.

## Entrega, salida y retirada

Al terminar: diagrama y descripción de cada flujo, lista de cuentas y claves en un gestor de la empresa, registro de cambios y forma de probar sin datos reales. Un flujo sin uso se apaga, se revocan claves y se archiva la documentación.

## ¿Interno o externo?

Ejemplo SIMULADO: tres flujos con 2 horas al mes. Internamente a 25 €/h son 600 € al año; con Cuidado Base, 1.440 €. La diferencia compra revisión ajena y plazo de respuesta. Si hay en casa quien lo entienda y tenga suplente, puede ser la mejor opción. Ver [mantenimiento](https://nodavecta.es/recursos/mantenimiento-de-automatizaciones/) y [servicio](https://nodavecta.es/servicios/mantenimiento/).

> [!LEGAL]
> Los plazos, responsabilidades y límites deben fijarse en un contrato revisado por un profesional.

> [!CTA]
> ¿Quién recibe hoy en tu empresa el aviso si algo falla? Hablemos: [contacto](https://nodavecta.es/contacto/) · [EMAIL DE CONTACTO] · [TELÉFONO].
