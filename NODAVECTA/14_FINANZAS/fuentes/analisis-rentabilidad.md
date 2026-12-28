---
titulo: Análisis de rentabilidad y revisión de precios
subtitulo: Márgenes, punto de equilibrio, capacidad y escenarios a 36 meses
tipo: Informe
version: 1.2
fecha: 2026-12-28
clasificacion: Interno
aviso: ESTIMACIONES sobre hipótesis propias. No hay clientes ni histórico; nada de esto es un ingreso garantizado.
---
## Precios vigentes

Desde el 28/12/2026 los precios son **diagnóstico 550 €, auditoría desde 1.700 €, piloto desde 1.900 € y proyecto desde 5.200 €**. Sustituyen a 450, 1.400, 1.200 y 3.500 €. Mantenimiento, formación, bolsa de horas y hora suelta no cambian.

> [!AVISO] No son precios de mercado
> Salen de cubrir costes y horas reales estimadas. Ningún cliente los ha aceptado todavía. Tienes que contrastarlos en las primeras 10 a 15 conversaciones.

La investigación de mercado (`01_ESTRATEGIA`, informe de mercado y competencia, escrita sobre los precios anteriores) recomendaba **no cambiarlos todavía**. Este análisis de costes llega a otra conclusión, y la diferencia hay que tenerla presente:

- Piloto desde 1.900 €: por encima de las referencias publicadas que recoge el informe (250–900 € un flujo básico; 990–1.500 € de entrada).
- Proyecto desde 5.200 €: por encima de su referencia de 3.000–5.000 € por un sistema completo y de un paquete superior de 3.490 €.
- Mantenimiento (120, 290 y 590 €/mes): el informe pide **vigilarlo**, porque hay ofertas publicadas de 49 a 180 € al mes (y planes de hasta 399 €). Por eso no se sube. Explica qué se entrega y anota cada rechazo por precio.

## Conclusiones

1. Con los precios vigentes **todos los paquetes principales cubren su coste**: márgenes del 27 % al 32 %. Con los anteriores, piloto (-8 %) y proyecto (-3 %) perdían dinero.
2. El mantenimiento es lo más rentable (34–36 %) y el que más presión de mercado tiene.
3. La bolsa de 10 horas apenas da margen (7 %).
4. Trabajando solo llegas al límite en el segundo año del escenario intermedio (97 %) y lo superas en el tercero (127 %): necesitas un colaborador a media jornada o rechazar ventas.
5. El ambicioso se ha reescalado a lo que puedes dirigir: como máximo un colaborador en el año 2 y dos en el año 3. Vende un 51 % más que el intermedio en el año 3, pero deja solo un 17 % más de resultado, porque los colaboradores cuestan 41.820 € ese año.
6. El riesgo principal es vender menos por cobrar más. Con un 40 % menos de ventas, el intermedio cierra el año 3 con 20.378 € en caja en lugar de 65.498 €.

## Cómo se calcula

El modelo está en `modelo-financiero.xlsx` (fórmulas vivas y celdas de entrada con validación). Los precios salen de `negocio.json`. `verificar_modelo.py` lo recalcula aparte y compara los resultados.

| Supuesto | Valor | Naturaleza |
|---|---|---|
| Horas de trabajo al mes | 140 | Estimación |
| Dedicadas a entrega | 60 % (84 h) | Estimación |
| Desviación sobre horas previstas | 25 % | Estimación |
| Costes fijos sin cuota | 365 € al mes | Estimación, pedir presupuestos |
| Tu retiro desde el mes 7 | 1.500 € al mes | Objetivo personal |
| Provisión de IRPF | 20 % | Simplificación |
| Capital inicial | 6.000 € | Estimación |
| Colaborador externo | 38 €/h, 80 h al mes, 400 € de incorporación | Estimación, pedir presupuestos |
| Tu coordinación | 15 % de las horas subcontratadas | Estimación |
| Cuota reducida de autónomo, meses 1–12 | 89,61 € al mes (80 € más MEI) | Norma; la base del MEI es estimación |
| Cuota desde el mes 13 | Por tramo, base mínima, tipo 31,6 % | Norma |

Fuentes de la cuota, consultadas el 28/12/2026: [Orden PJC/297/2026](https://www.boe.es/buscar/act.php?id=BOE-A-2026-7296), [RDL 46/2026](https://www.boe.es/eli/es/rdl/2026/12/15/46) y [tabla de la Seguridad Social](https://www.seg-social.es/wps/portal/wss/internet/Trabajadores/CotizacionRecaudacionTrabajadores/36537). La orden de cotización de 2027 debe confirmarse cuando se publique.

## Margen por paquete

Coste mínimo de la hora propia: **42,76 €**. Es lo que hay que ingresar, con un 75 % de ocupación, para cubrir retiro, IRPF, cuota, fijos y marketing. Las horas reales suman desviación, preventa y garantía.

| Paquete | Precio vigente | Horas reales | Ingreso por hora | Margen | Precio anterior | Margen anterior |
|---|---|---|---|---|---|---|
| Diagnóstico NODA | 550 € | 8,5 | 64 € | 32 % | 450 € | 17 % |
| Auditoría | 1.700 € | 28 | 59 € | 27 % | 1.400 € | 12 % |
| Piloto | 1.900 € | 29,5 | 63 € | 32 % | 1.200 € | -8 % |
| Proyecto | 5.200 € | 81 | 62 € | 31 % | 3.500 € | -3 % |
| Formación | 450 € | 7,25 | 59 € | 27 % | sin cambio | 27 % |
| Bolsa de 10 horas | 600 € | 13 | 46 € | 7 % | sin cambio | 7 % |
| Cuidado Base | 120 €/mes | 1,7 | 68 € | 36 % | sin cambio | 36 % |
| Cuidado Activo | 290 €/mes | 4,2 | 67 € | 35 % | sin cambio | 35 % |
| Evolución continua | 590 €/mes | 8,7 | 66 € | 34 % | sin cambio | 34 % |

## Puntos a vigilar en los precios

- **Hora de referencia:** los paquetes rinden 59–64 € por hora real, algo por debajo de los 65 € de tarifa.
- **Piloto y proyecto:** son los que más se alejan del mercado observado. Si no se venden, antes de bajar precio recorta alcance (un sistema, menos garantía, formación aparte) y comprueba que el margen se mantiene.
- **Descuento del diagnóstico:** con 550 € se descuentan 275 € y quedan 275 € por 8,5 horas, por debajo del coste (unos 373 €). Se compensa con el piloto, pero solo si el piloto se vende.
- **Bolsa de 10 horas:** 60 €/h sin margen para gestión; valora subirla o retirarla.

## Punto de equilibrio

Necesitas unos **2.694 € al mes**. Equivale a cualquiera de estas opciones (contando las horas reales):

| Si solo vendieras | Unidades al mes | Horas al mes |
|---|---|---|
| Diagnósticos | 5,2 | 44 |
| Auditorías | 1,7 | 47 |
| Pilotos | 1,5 | 44 |
| Proyectos | 0,6 | 45 |
| Clientes de mantenimiento | 11,5 | 42 |

Todas caben en tus 84 horas de entrega.

## Escenarios a 36 meses

Las ventas por escenario son hipótesis, no previsiones.

| Escenario | Ingresos año 1 | Ingresos año 2 | Ingresos año 3 | Caja al cierre año 3 | Capacidad año 3 | Colaboradores (pico) |
|---|---|---|---|---|---|---|
| Conservador | 19.123 € | 40.087 € | 50.529 € | 18.029 € | 73 % | 0 |
| Intermedio | 36.942 € | 67.344 € | 88.373 € | 65.498 € | 127 % | 1 |
| Ambicioso | 41.234 € | 95.509 € | 133.794 € | 78.861 € | 192 % | 2 |

- «Capacidad» es la demanda de horas entre tus horas de entrega. Lo que pasa del 100 % lo hacen colaboradores, con su coste incluido.
- Los tres salen «viables» en el modelo: hacen falta como máximo los colaboradores previstos, la venta cabe en tus horas no facturables y la caja no baja de cero. No significa que las ventas vayan a ocurrir.
- No tienes ningún colaborador comprometido. Antes de contar con uno: contrato, encargo de tratamiento, prueba pagada y consulta a la gestoría sobre falso autónomo o TRADE.
- Capital mínimo para que la caja no baje de cero: entre 2.700 y 3.200 € según el escenario.
- Con los precios anteriores y las mismas ventas, el intermedio ingresaría 71.373 € en el año 3 (en vez de 88.373 €) y cerraría con 35.889 € en caja (en vez de 65.498 €). Que se venda lo mismo con ambos precios no está demostrado.

## Sensibilidad (escenario intermedio)

Cada fila cambia una sola hipótesis. Está calculada en la hoja `Sensibilidad` y sus valores se pueden editar.

| Cambio | Caja mínima | Caja al cierre año 3 |
|---|---|---|
| Base | 3.312 € | 65.498 € |
| Vendes un 20 % menos | 3.258 € | 46.671 € |
| Vendes un 40 % menos | 3.156 € | 20.378 € |
| Vendes un 20 % más | 3.352 € | 79.263 € |
| Bajas precios un 15 % | 3.272 € | 44.235 € |
| Las horas se desvían un 50 % | 3.312 € | 56.281 € |
| Bajas de mantenimiento del 6 % mensual | 3.312 € | 61.786 € |
| Colaborador a 50 €/h | 3.312 € | 62.344 € |
| Todo se cobra al mes siguiente | 2.911 € | 62.980 € |
| Costes fijos un 30 % mayores | 3.106 € | 62.313 € |

Lo que más pesa es vender y sostener el precio. Por paquete, con un 75 % de desviación de horas el piloto queda en un 11 % de margen y el proyecto en un 9 %; si además bajas el precio un 20 %, ambos pierden dinero.

## Qué hacer

1. Registra las horas reales de cada entrega desde el primer día y sustituye el 25 % de desviación por tu dato.
2. Contrasta los precios en 10 a 15 conversaciones y anota la reacción, sobre todo a piloto, proyecto y mantenimiento.
3. Revisa este análisis tras los tres primeros proyectos.
4. Fija un umbral: si en el mes 6 has vendido menos de 2 pilotos, reduce tu retiro y revisa alcance y oferta.
5. Antes de subcontratar, pide precio real y comprueba que el margen se sostiene.
6. Confirma con una gestoría cuota, IRPF, IVA y forma jurídica.

> [!LEGAL]
> Este informe no es asesoramiento fiscal ni laboral.
