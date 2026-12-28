---
titulo: Guía de automatización del correo
subtitulo: Que el buzón compartido deje de ser un montón: reparto, prioridad y borradores
tipo: Guía
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Los ejemplos y datos son SIMULADOS. Nodavecta está en fase de lanzamiento y todavía no tiene clientes.
---
## El problema no es el volumen, es la propiedad

Un buzón compartido falla cuando cada mensaje es de todos y por tanto de nadie. Antes de pensar en IA, fije tres cosas: categorías (pocas), responsable de cada una y plazo de respuesta.

| Categoría (ejemplo) | Responsable | Plazo | Tratamiento |
|---|---|---|---|
| Incidencia urgente | Atención al cliente | 2 h laborables | Aviso inmediato |
| Factura o pago | Administración | 2 días | Registrar y archivar |
| Presupuesto | Ventas | 1 día | Crear oportunidad |
| Cita | Recepción | 1 día | Proponer huecos |
| Protección de datos | Dirección | Antes del plazo legal | Siempre persona |
| Publicidad | — | — | Archivar |

## El recorrido

```flujo
inicio: Entra un mensaje
paso: Clasificar y puntuar prioridad
ok: ¿Sensible o dudoso? Sí: a una persona
paso: Asignar responsable y preparar borrador
humano: Revisar, corregir y enviar
fin: Registrar y seguir si no hay respuesta
```

**El sistema no envía.** Deja borradores. Es la decisión más barata para evitar el error más visible.

## Lo que se ve en la demostración

Nueve mensajes ficticios: cuatro borradores, cuatro a revisión humana, cero envíos. Un cambio de cuenta urgente se marca como posible fraude y una solicitud de protección de datos no se responde sola.

![Bandeja ordenada por prioridad y responsable](../recortes/correos-resultado.png)

![Motivos por los que un mensaje espera a una persona](../../07_CAPTURAS_REALES/laboratorio/02-correos_3-excepciones.png)

La demo clasifica por palabras clave ponderadas, lee ficheros .eml y no entiende ironías ni contexto. En su empresa, la conexión con Microsoft 365, Google Workspace o IMAP y, si conviene, un modelo de lenguaje se deciden en el proyecto. [Verla](https://nodavecta.es/demos/02-correos/).

## Reglas, IA o ambas

| Si | Use |
|---|---|
| Remitentes y asuntos previsibles | Reglas del propio correo |
| Muchos temas con palabras claras | Clasificación por reglas con revisión |
| Redacción libre, idiomas, matices | Modelo de lenguaje y evaluación con casos |

## Riesgos específicos

- **Fraude del cambio de cuenta:** verificar por otro canal, siempre.
- **Instrucciones ocultas** en el texto para manipular un modelo: el sistema que lee correo no debe tener permiso para ejecutar acciones irreversibles.
- **Datos personales:** registros sin contenido innecesario y plazos de borrado.
- **Comunicaciones comerciales:** el artículo 21 de la LSSI prohíbe las no solicitadas o autorizadas, con excepción para clientes previos y productos similares, y siempre con baja sencilla.

## Cómo medir

| Indicador | Qué revela |
|---|---|
| Mensajes sin responsable a las 24 h | El problema original |
| Reasignaciones | Categorías mal definidas |
| Borradores enviados sin cambios | Calidad real |
| Tiempo hasta primera respuesta | Experiencia del cliente |

Ejemplo SIMULADO: 900 mensajes al mes, de 2 minutos a 30 segundos de reparto, a 19 €/h: unas 22 horas liberadas, 428 €. Implantación orientativa de 2.200 a 4.500 € y 10 a 50 € al mes de terceros.

## Plan en tres semanas

1. Semana 1: exportar 200 mensajes reales y etiquetarlos a mano.
2. Semana 2: reglas en modo silencioso; comparar con lo etiquetado.
3. Semana 3: activar reparto y borradores, con revisión total.

> [!CTA]
> ¿Cuántos mensajes se quedan sin contestar cada semana? Empecemos por contarlos. [Conversación inicial](https://nodavecta.es/contacto/).
