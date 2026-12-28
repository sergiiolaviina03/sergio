---
titulo: Mantenimiento
subtitulo: Planes, revisión mensual y salida ordenada
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Planes

| Plan | Cuota sin IVA | Horas/mes | Qué se hace |
|---|---|---|---|
| Cuidado Base | 120 € | 1,5 | Revisión mensual de ejecuciones, ajustes, respuesta en 2 días laborables |
| Cuidado Activo | 290 € | 4 | Monitorización y alertas, informe mensual, respuesta en 1 día |
| Evolución continua | 590 € | 9 | Activo, mejoras y revisión trimestral |

Condiciones contractuales: `15_LEGAL_Y_SEGURIDAD/condiciones-de-mantenimiento.pdf`. Exceso: 65 €/h presupuestado antes, o bolsa de 10 horas por 600 €.

## 2. Revisión mensual

- ☐ Ejecuciones correctas, fallidas y enviadas a revisión.
- ☐ Errores repetidos y casos parados más de 2 días.
- ☐ Caducidad de claves, certificados, licencias y espacio.
- ☐ Avisos de cambios de API o condiciones de proveedores.
- ☐ Coste de terceros comparado con lo previsto.
- ☐ Horas consumidas y saldo.
- ☐ Informe o nota de revisión enviada antes del día 10.

En Cuidado Base se envía la nota de la revisión con la misma plantilla, reducida.

## 3. Cambios

Todo cambio en producción: copia previa, prueba con casos conocidos, versión registrada (qué cambia y cómo revertir) y comprobación 24 horas después.

## 4. Alertas en los planes

| Señal | Umbral inicial | Acción |
|---|---|---|
| Ejecución fallida | 1 en proceso crítico | Incidencia P1 o P2 |
| Excepciones | El doble de la media de 3 meses | Revisar entradas |
| Sin ejecuciones | 1 día laborable sin actividad esperada | Comprobar disparador |

## 5. Retirada

Se propone retirar una automatización cuando su volumen cae, el sistema origen ya lo hace o cuesta más mantenerla que hacerlo a mano. Al terminar: documentación y exportaciones entregadas y accesos revocados en 5 días laborables.
