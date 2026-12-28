---
titulo: Gestión de incidencias
subtitulo: Desde el aviso hasta la causa corregida
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Prioridades

Las mismas del acuerdo de nivel de servicio. En el sistema interno: P1 = severidad alta, P2 = media, P3 = baja.

| Prioridad | Definición | Primera respuesta: Base | Activo y Evolución |
|---|---|---|---|
| P1 | Proceso detenido o riesgo de datos sin alternativa manual | 2 días laborables | 1 día laborable |
| P2 | Funciona mal, hay alternativa manual | 2 días laborables | 1 día laborable |
| P3 | Duda, ajuste o mejora | 2 días laborables | 1 día laborable |

Son plazos de primera respuesta, no de resolución. No hay guardia ni 24/7. En garantía sin mantenimiento se aplican los plazos pactados en la propuesta.

## 2. Flujo

```flujo
inicio: Llega el aviso por el canal acordado
paso: Registrar en el sistema con hora y severidad
humano: ¿Hay datos personales o dinero en riesgo?
paso: Contener: parar el flujo y activar el modo manual
paso: Diagnosticar con el registro de ejecuciones
ok: Corregir, probar y desplegar con versión nueva
fin: Cerrar, informar y anotar la causa
```

## 3. Procedimiento

1. Registrar incidencia (cliente, proyecto, título, severidad, fecha, descripción).
2. Responder dentro de plazo: qué se ha entendido, qué hará el cliente mientras tanto y cuándo habrá noticias.
3. Si hay sospecha de brecha, seguir `15_LEGAL_Y_SEGURIDAD/respuesta-a-brechas.pdf`; su plazo prevalece.
4. Contener antes de arreglar. No borrar registros.
5. Reproducir con datos ficticios, corregir y añadir el caso a las pruebas.
6. Registrar la versión con cambios y reversión; marcar como resuelta.
7. Para P1 y P2, resumen escrito en 5 días laborables.

## 4. Plantilla de respuesta

Hemos recibido la incidencia sobre [PROCESO] a las [HORA]. Prioridad [P1/P2/P3]. Mientras la revisamos, [QUÉ HACER A MANO]. Próxima actualización: [FECHA Y HORA].

> [!EJEMPLO]
> EJEMPLO FICTICIO. Un proveedor cambia el diseño de sus facturas y todas van a revisión. Es P2: hay alternativa manual. Se añade la regla de lectura, se prueba con 5 facturas y se publica la versión 1.1.
