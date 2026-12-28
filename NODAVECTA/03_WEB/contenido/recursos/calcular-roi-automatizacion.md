---
titulo: Cómo calcular el ROI de una automatización
slug: calcular-roi-automatizacion
descripcion: Fórmula, ejemplo resuelto y escenarios para calcular el retorno de una automatización sin contar ahorros que nunca llegarán.
categoria: tutorial
cluster: priorizacion-y-retorno
keyword: calcular ROI automatización
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: ahorro-tiempo-vs-ahorro-real,coste-tareas-manuales,mantenimiento-de-automatizaciones
---
El ROI de una automatización es el beneficio neto de un periodo dividido por lo que has invertido. En la práctica: **ROI = (beneficio anual − costes anuales de funcionamiento − inversión) / inversión**, para el primer año. Lo difícil no es la fórmula, sino no inflar el beneficio. Este tutorial lo calcula paso a paso con datos hipotéticos.

## Paso 1. Medir la situación actual

Cronometra la tarea durante una o dos semanas. Necesitas tres cifras: ejecuciones al mes, minutos por ejecución y coste por hora de quien la hace (salario bruto más cotizaciones de empresa, dividido entre las horas trabajadas; pide el dato a tu gestoría). Si no lo mides, anótalo como estimación y trátalo con el escepticismo que merece.

## Paso 2. Estimar lo que seguirá siendo manual

Casi ninguna automatización elimina la tarea. Queda revisar excepciones, aprobar, corregir. Ese tiempo se resta.

## Paso 3. Separar inversión y coste recurrente

La inversión es el desarrollo, las pruebas, la formación y las horas internas que tu equipo dedique. El coste recurrente incluye licencias, consumo de servicios, alojamiento y mantenimiento.

## Ejemplo resuelto (cifras hipotéticas)

Una empresa registra a mano 400 facturas de proveedor al mes, a 6 minutos cada una, con un coste de 22 €/h. Tras automatizar, quedan 1,5 minutos de revisión por factura.

| Concepto | Cálculo | Importe |
|---|---|---|
| Horas actuales al mes | 400 × 6 / 60 | 40 h |
| Horas tras automatizar | 400 × 1,5 / 60 | 10 h |
| Horas liberadas al mes | 40 − 10 | 30 h |
| Valor anual de las horas | 30 × 12 × 22 € | 7.920 € |
| Inversión (piloto 1.900 € + 8 h internas a 22 €) | 1.900 + 176 | 2.076 € |
| Coste anual recurrente (terceros 40 €/mes + mantenimiento 120 €/mes) | (40 + 120) × 12 | 1.920 € |

Con las horas valoradas al 100 %: beneficio neto del primer año = 7.920 − 1.920 − 2.076 = 3.924 €. ROI = 3.924 / 2.076 = **189 %**. La recuperación: beneficio mensual neto = 660 − 160 = 500 €, así que la inversión se recupera en 4,2 meses.

Ese resultado es el techo, no la previsión. Los precios de piloto y mantenimiento usados son los orientativos de Nodavecta sin IVA; las licencias son un supuesto.

## Paso 4. Aplicar el factor de aprovechamiento

Las horas liberadas solo son dinero si se usan. Define qué parte se convierte en menos gasto (horas extra, servicio externo) o en trabajo que genera ingresos. Calcula tres escenarios:

| Escenario | Aprovechamiento | Beneficio anual | Neto primer año | ROI |
|---|---|---|---|---|
| Prudente | 30 % | 2.376 € | −1.620 € | −78 % |
| Central | 60 % | 4.752 € | 756 € | 36 % |
| Optimista | 100 % | 7.920 € | 3.924 € | 189 % |

Cálculo del prudente: 7.920 × 30 % = 2.376; 2.376 − 1.920 − 2.076 = −1.620. El mismo proyecto pierde dinero el primer año si las horas recuperadas se diluyen. Conviene saberlo antes de firmar, no después. La diferencia entre tiempo y dinero se explica en [ahorro de tiempo frente a ahorro real](/recursos/ahorro-tiempo-vs-ahorro-real/).

## Paso 5. Añadir los beneficios que sí puedes demostrar

Menos errores, menos recargos por pagos fuera de plazo, respuesta más rápida. Súmalos solo si tienes un dato de partida: por ejemplo, «el año pasado repetimos 12 pedidos por transcripción errónea y cada uno costó 45 €» son 540 €. Sin registro, menciónalos como beneficio cualitativo y no los sumes.

## El recorrido completo

```flujo
inicio: Medir volumen y minutos actuales
paso: Restar el tiempo que seguirá siendo manual
paso: Sumar inversión y coste recurrente
humano: Decidir qué parte de las horas se aprovecha
ok: Calcular tres escenarios
fin: Decidir con el escenario prudente a la vista
```

## Errores frecuentes

- **Olvidar el mantenimiento.** Las integraciones cambian; alguien tiene que arreglarlas. Más detalle en [mantenimiento de automatizaciones](/recursos/mantenimiento-de-automatizaciones/).
- **Excluir las horas internas.** La persona que explica el proceso y prueba también cuesta.
- **Contar el 100 % de las ejecuciones.** Las excepciones (facturas en papel, proveedores nuevos) siguen a mano.
- **Proyectar cinco años.** El software y los procesos cambian antes. Dos o tres años ya es mucho.
- **Comparar contra un proceso mal hecho** que podría mejorar sin tecnología. A veces quitar un paso ahorra más que automatizarlo.

## Comprobar el cálculo a los tres meses

El ROI previsto es una hipótesis. Fija desde el principio cómo se contrastará: a los 90 días, mide otra vez minutos por caso, porcentaje que pasa sin tocar, horas de revisión y coste real de las licencias. En el ejemplo, si las revisiones fueran de 2,5 minutos en lugar de 1,5, las horas posteriores serían 400 × 2,5 / 60 = 16,7 h, las liberadas 23,3 h y el valor anual al 60 % unos 3.696 €. El neto del primer año sería 3.696 − 1.920 − 2.076 = −300 €. Un solo minuto de diferencia en la revisión convierte el escenario central de beneficio en pérdida, y por eso conviene medirlo en el piloto antes de ampliar.

Guarda la hoja con las hipótesis. Cuando la cifra real difiera, sabrás cuál falló.

## Dos preguntas habituales

### ¿Cuento las horas de mi equipo en las pruebas?

Sí. Son horas que no dedican a otra cosa. En un piloto pequeño pueden ser pocas, pero en proyectos con varios sistemas pueden acercarse al precio del desarrollo. Pide a tu proveedor una estimación de horas internas junto con su presupuesto.

## Plazo de recuperación y punto de equilibrio

El ROI de un año esconde cuándo sale a flote el proyecto. Calcula dos cifras más. La primera es el **plazo de recuperación**: inversión dividida entre el beneficio mensual neto. Con aprovechamiento del 60 %, el ahorro mensual son 4.752 / 12 = 396 €, menos 160 € de coste recurrente, 236 €: los 2.076 € de inversión se recuperan en 8,8 meses.

La segunda es el **aprovechamiento mínimo** para no perder el primer año: (inversión + coste anual recurrente) / valor de las horas. En el ejemplo, (2.076 + 1.920) / 7.920 = **50,5 %**. Es la frase que conviene llevar a quien decide: «si no conseguimos usar algo más de la mitad de las horas liberadas, este año perdemos». Se entiende mejor que un porcentaje de retorno y lleva directamente a la pregunta de qué se hará con esas horas.

## El segundo año, sin engañarse

El primer año carga con toda la inversión. En el segundo, si nada cambia, el neto al 60 % sería 4.752 − 1.920 = 2.832 €. Antes de sumarlo, comprueba tres supuestos: que el volumen se mantiene, que las licencias no han subido y que nadie ha tenido que rehacer el flujo porque cambió el programa de origen. Por eso conviene presentar el segundo año como condicionado y no como parte asegurada del retorno.

## Plantilla de hipótesis

El cálculo vale lo que valen sus supuestos. Guárdalos junto a la cifra:

| Supuesto | Valor del ejemplo | Cómo se comprueba | Quién |
|---|---|---|---|
| Facturas al mes | 400 | Recuento en el programa | Administración |
| Minutos hoy | 6 | Cronómetro en 30 casos | Persona que las registra |
| Minutos tras automatizar | 1,5 | Piloto de dos semanas | Persona que revisa |
| Coste por hora | 22 € | Dato de la gestoría | Dirección |
| Aprovechamiento | 60 % | Plan escrito de uso de horas | Dirección |
| Licencias | 40 € al mes | Presupuesto del proveedor | Proveedor |

Si dentro de tres meses una fila falla, sabrás cuál y podrás decidir sin discutir el resto.

## Cuándo no calcular ROI

Hay proyectos en los que la cifra engaña más que ayuda: una mejora para cumplir un plazo legal, sustituir un proceso que depende de una sola persona o evitar errores con consecuencias graves. En esos casos escribe el motivo y el coste total a dos años, y decide como decides un seguro: cuánto pagas por reducir un riesgo concreto. Inventar un ahorro para que el número salga positivo es peor que no tenerlo.

## Lo que el ROI no ve

El ROI no mide riesgo ni dependencia del proveedor, ni el coste de una automatización que falla en silencio. Tampoco distingue entre un beneficio que llega el primer mes y otro que llega en el duodécimo. Acompáñalo del plazo de recuperación y de una pregunta: ¿qué pasa si el volumen cae a la mitad? Aquí, con 200 facturas, las horas liberadas serían 15 al mes, el valor anual 3.960 € y, con aprovechamiento del 60 % (2.376 €), el primer año acaba en negativo.

Para reproducirlo con tus cifras, usa la [calculadora de ROI](/herramientas/calculadora-roi/) o la [calculadora de ahorro](/herramientas/calculadora-ahorro/). Si quieres ver el coste de partida con más detalle, consulta [el coste de las tareas manuales](/recursos/coste-tareas-manuales/) y los [precios orientativos](/precios/).

> [!CTA]
> ¿Las cifras salen dudosas? En el [diagnóstico](/diagnostico/) medimos el proceso y te damos escenarios, también el que aconseja no hacerlo.
