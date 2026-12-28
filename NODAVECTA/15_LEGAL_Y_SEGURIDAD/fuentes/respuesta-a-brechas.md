---
titulo: Respuesta a incidentes y brechas de datos
subtitulo: Qué hacer en las primeras horas
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR. La empresa aún no está constituida: nada de esto describe una operación en marcha.
---

> [!LEGAL]
> Documento de trabajo, no asesoramiento jurídico. Revisarlo con un profesional y actualizarlo con los datos y proveedores reales antes de aplicarlo.

> [!AVISO]
> El plazo de notificación a la autoridad es de 72 horas desde que se tiene constancia, incluidos fines de semana y festivos. Como encargado, avisa al cliente sin dilación y dentro del plazo pactado en el encargo.

## Contactos

| Quién | Contacto |
|---|---|
| Responsable de incidentes | [NOMBRE, TELÉFONO] |
| Suplente | [NOMBRE, TELÉFONO] |
| Asesoría jurídica | [CONTACTO] |
| AEPD, notificación de brechas | [Sede electrónica](https://sedeaepd.gob.es/sede-electronica-web/vistas/infoSede/nbs/guiadoBrechasInicio.jsf) |
| INCIBE, ayuda en ciberseguridad | 017 |
| Policía o Guardia Civil | Denuncia si hay delito |

## Flujo

```flujo
inicio: Aviso o sospecha de incidente
paso: Anotar fecha y hora de conocimiento
humano: Contener y conservar pruebas
humano: ¿Hay datos personales afectados?
humano: Evaluar riesgo para las personas
paso: Notificar a quien corresponda
ok: Registrar, corregir y revisar
fin: Cierre documentado
```

## Primera hora

1. Anotar qué se ha visto, cuándo y quién.
2. Contener: revocar claves, desactivar el flujo, aislar el equipo. No borrar registros.
3. Activar el procedimiento manual de respaldo.
4. Avisar al responsable de incidentes.

## Evaluación

| Pregunta | Respuesta |
|---|---|
| ¿Confidencialidad, integridad o disponibilidad afectadas? | [ ] |
| ¿Cuántas personas y qué datos? | [ ] |
| ¿Datos especiales, económicos o credenciales? | [ ] |
| ¿Estaban cifrados? ¿Se han recuperado? | [ ] |
| Consecuencias probables | [ ] |

## Decisiones de notificación

| Situación | Acción |
|---|---|
| Somos encargado | Avisar al responsable (cliente); él decide si notifica |
| Somos responsable y es probable un riesgo | Notificar a la AEPD en 72 horas (art. 33 RGPD) |
| Riesgo alto | Además, comunicar a las personas sin dilación indebida (art. 34) |
| Riesgo improbable | No notificar, pero documentar el razonamiento (art. 33.5) |

La AEPD ofrece las herramientas [Asesora Brecha](https://www.aepd.es/en/guides-and-tools/tools/asesora-brecha) y [Comunica-Brecha RGPD](https://www.aepd.es/en/guides-and-tools/tools/comunica-brecha-rgpd) para apoyar la decisión.

## Contenido del aviso (art. 33.3)

Naturaleza de la violación, categorías y número aproximado de personas y registros, contacto, consecuencias probables y medidas adoptadas o propuestas. Si falta información se envía en fases.

## Modelo de aviso al cliente

Asunto: Incidente de seguridad [REFERENCIA]

El [FECHA Y HORA] detectamos [HECHO]. Afecta a [SISTEMA Y DATOS CONOCIDOS]. Hemos [MEDIDAS]. No sabemos todavía [INCÓGNITAS]. Próxima actualización: [FECHA Y HORA]. Contacto: [PERSONA].

## Registro de incidentes

| Ref. | Fecha de conocimiento | Hechos | Efectos | Medidas | Notificado a | Cierre |
|---|---|---|---|---|---|---|
| [INC-001] | | | | | | |

## Fuente

AEPD, [notificación de brechas a la autoridad de control](https://www.aepd.es/en/rights-and-duties/fulfill-your-duties/measures-compliance/notification-of-personal-data-breach-to-the-supervisory-authority) (consultada el 28-12-2026).
