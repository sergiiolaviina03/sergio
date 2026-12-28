---
titulo: Análisis de rentabilidad y revisión de precios
subtitulo: Márgenes, punto de equilibrio, capacidad y escenarios a 36 meses
tipo: Informe
version: 1.1
fecha: 2026-12-28
clasificacion: Interno
aviso: ESTIMACIONES sobre hipótesis propias. No hay clientes ni histórico; nada de esto es un ingreso garantizado.
---
## Precios vigentes

Desde el 28/12/2026 los precios son **diagnóstico 550 €, auditoría desde 1.700 €, piloto desde 1.900 € y proyecto desde 5.200 €**. Sustituyen a 450, 1.400, 1.200 y 3.500 €. Mantenimiento, formación, bolsa de horas y hora suelta no cambian.

> [!AVISO] No son precios de mercado
> Salen de cubrir costes y horas reales estimadas. Ningún cliente los ha aceptado todavía. Hay que contrastarlos en las primeras 10 a 15 conversaciones.

La investigación de mercado (`01_ESTRATEGIA`, informe de mercado y competencia, escrita sobre los precios anteriores) recomendaba **no cambiarlos todavía**. Este análisis de costes llega a otra conclusión, y la diferencia hay que tenerla presente:

- Piloto desde 1.900 €: por encima de las referencias publicadas que recoge el informe (250–900 € un flujo básico; 990–1.500 € de entrada).
- Proyecto desde 5.200 €: por encima de su referencia de 3.000–5.000 € por un sistema completo y de un paquete superior de 3.490 €.
- Mantenimiento (120, 290 y 590 €/mes): el informe pide **vigilarlo**, porque hay ofertas publicadas de 49 a 180 € al mes (y planes de hasta 399 €). Por eso no se sube. Explicar qué se entrega y anotar cada rechazo por precio.

## Conclusiones

1. Con los precios vigentes **todos los paquetes principales cubren su coste**: márgenes del 27 % al 32 %. Con los anteriores, piloto (-8 %) y proyecto (-3 %) perdían dinero.
2. El mantenimiento sigue siendo lo más rentable (34–36 %) y el que más presión de mercado tiene.
3. La bolsa de 10 horas apenas da margen (7 %).
4. En el escenario intermedio una persona llega al límite de su capacidad en el segundo año (97 %) y la supera en el tercero (127 %).
5. El ambicioso **no es posible en solitario**: exige el equivalente a 3 colaboradores de media jornada en el año 3.
6. El riesgo principal pasa a ser vender menos por cobrar más. Con un 40 % menos de ventas, el intermedio cierra el año 3 con 20.378 € en caja, frente a 36.209 € con los precios anteriores y todas las ventas.

## Cómo se calcula

El modelo está en `modelo-financiero.xlsx` (fórmulas editables). Los precios salen de la tarifa vigente de Nodavecta.

| Supuesto | Valor | Naturaleza |
|---|---|---|
| Horas de trabajo al mes | 140 | Estimación |
| Dedicadas a entrega | 60 % (84 h) | Estimación |
| Desviación sobre horas previstas | 25 % | Estimación |
| Costes fijos sin cuota | 365 € al mes | Estimación, pedir presupuestos |
| Retiro del titular desde el mes 7 | 1.500 € al mes | Objetivo personal |
| Provisión de IRPF | 20 % | Simplificación |
| Capital inicial | 6.000 € | Estimación |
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
- **Piloto y proyecto:** son los que más se alejan del mercado observado. Si no se venden, antes de bajar precio recortar alcance (un sistema, menos garantía, formación aparte) y comprobar que el margen se mantiene.
- **Descuento del diagnóstico:** con 550 € se descuentan 275 € y quedan 275 € por 8,5 horas, por debajo del coste (unos 373 €). Se compensa con el piloto, pero solo si el piloto se vende.
- **Bolsa de 10 horas:** 60 €/h sin margen para gestión; valorar subirla o retirarla.

## Punto de equilibrio

Hacen falta unos **2.694 € al mes**. Equivale a cualquiera de estas opciones (contando las horas reales):

| Si solo se vendiera | Unidades al mes | Horas al mes |
|---|---|---|
| Diagnósticos | 5,2 | 44 |
| Auditorías | 1,7 | 47 |
| Pilotos | 1,5 | 44 |
| Proyectos | 0,6 | 45 |
| Clientes de mantenimiento | 11,5 | 42 |

Todas caben en las 84 horas de entrega.

## Escenarios a 36 meses

Las ventas por escenario son hipótesis, no previsiones.

| Escenario | Ingresos año 1 | Ingresos año 2 | Ingresos año 3 | Caja al cierre año 3 | Capacidad año 3 |
|---|---|---|---|---|---|
| Conservador | 19.123 € | 40.087 € | 50.529 € | 18.029 € | 73 % |
| Intermedio | 36.942 € | 67.344 € | 88.373 € | 65.818 € | 127 % |
| Ambicioso | 67.389 € | 170.144 € | 240.456 € | 127.654 € | 345 % |
| Intermedio con precios anteriores | 27.722 € | 53.214 € | 71.373 € | 36.209 € | 127 % |

- «Capacidad» es demanda de horas entre horas del titular; lo que excede del 100 % se subcontrata a 38 €/h más coordinación.
- La comparación supone **las mismas ventas** con ambos precios, lo que no está demostrado.
- Conservador: la caja baja en el año 1 (-2.671 €) pero no llega a ser negativa; el capital mínimo necesario es de unos 2.800 €. Con los precios anteriores se necesitaban unos 8.900 €.

## Sensibilidad (escenario intermedio)

| Cambio | Caja mínima | Caja al cierre año 3 |
|---|---|---|
| Base | 3.312 € | 65.818 € |
| Ventas un 40 % menores | 3.156 € | 20.378 € |
| Desviación de horas del 50 % en vez del 25 % | 3.312 € | 56.204 € |
| Bajas de mantenimiento del 6 % mensual | 3.312 € | 62.106 € |

Lo que más pesa es vender. Con un 50 % de desviación, los márgenes de los cuatro paquetes principales bajan al 15–21 % y la bolsa entra en pérdidas.

## Qué hacer

1. Registrar las horas reales de cada entrega desde el primer día (sistema interno) y sustituir el 25 % de desviación por el dato.
2. Contrastar los precios en 10 a 15 conversaciones y anotar la reacción, en especial a piloto, proyecto y mantenimiento.
3. Revisar este análisis tras los tres primeros proyectos.
4. Fijar un umbral: si en el mes 6 hay menos de 2 pilotos vendidos, reducir el retiro y revisar alcance y oferta.
5. Antes de subcontratar, pedir precio real y comprobar que el margen se sostiene.
6. Confirmar con una gestoría cuota, IRPF, IVA y la forma jurídica.

> [!LEGAL]
> Este informe no es asesoramiento fiscal ni laboral.
