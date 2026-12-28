---
titulo: Cómo automatizar Excel: de menor a mayor esfuerzo
slug: automatizar-excel
descripcion: Power Query, tablas, fórmulas, macros y scripts: qué usar en cada caso, con ejemplo de consolidación y señales para salir de Excel.
categoria: tutorial
cluster: datos-y-documentos
keyword: automatizar Excel
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: excel-power-query,automatizar-informes,rpa-vs-api
---
Para automatizar Excel, empieza por convertir los datos en tablas, usa Power Query para importar y limpiar, fórmulas para calcular y solo después macros u Office Scripts para repetir acciones. Si varias personas editan a la vez, hay un histórico que importa o el fichero hace de base de datos, probablemente el paso correcto es salir de Excel.

## La escalera

| Nivel | Herramienta | Sirve para | Cuidado |
|---|---|---|---|
| 1 | Tablas y validación de datos | Entradas limpias | Disciplina de columnas |
| 2 | Fórmulas y tablas dinámicas | Cálculo y resumen | Referencias frágiles |
| 3 | Power Query | Importar, unir, limpiar | Cambios de formato de origen |
| 4 | Macros (VBA) u Office Scripts | Pasos repetidos | Mantenimiento y permisos |
| 5 | Base de datos o aplicación | Multiusuario e histórico | Proyecto mayor |

## Tutorial: consolidar informes de varias sedes

Problema (hipotético): cada lunes, cuatro sedes envían un Excel y alguien copia y pega.

1. Acordad **una plantilla**: mismas columnas, mismos nombres, sin celdas combinadas ni totales dentro de la tabla.
2. Cread una carpeta dedicada donde caigan los ficheros, sin otros archivos.
3. En Excel, Datos > Obtener datos > De un archivo > De una carpeta, y **Combinar y transformar**. Power Query combina ficheros con el mismo esquema en una sola tabla.
4. En el editor, fija tipos (fecha, número), elimina filas vacías y añade la columna de origen.
5. Carga a una tabla y construye una tabla dinámica.
6. La semana siguiente, reemplaza ficheros y pulsa Actualizar.

```flujo
inicio: Ficheros en la carpeta
paso: Combinar y limpiar con Power Query
paso: Comprobar totales por sede
humano: Revisar avisos de formato
fin: Informe actualizado
```

## Ejemplo de ahorro (hipotético)

Consolidar a mano: 4 ficheros × 15 minutos + 30 minutos de informe = 90 minutos por semana. Con Power Query: 5 minutos de reemplazar y actualizar más 10 de revisar = 15 minutos. Ahorro: 75 minutos semanales, unas **65 horas al año** con 52 semanas (75 × 52 / 60 = 65). El montaje inicial, supongamos 6 horas, se paga en unas cinco semanas.

## Control que no debe faltar

Compara la suma de filas y del importe de cada fichero con el total consolidado. Una sede que añada una columna o deje un importe como texto puede quedarse fuera sin avisar. Añade una tabla de control con filas por origen.

## Errores clásicos

- Usar el color de la celda como dato.
- Fórmulas con rangos fijos que no crecen con las filas.
- Varias copias del mismo fichero por correo.
- Macros que solo su autor entiende, en su ordenador.
- Ocultar errores con SI.ERROR y dar por buenos ceros que son fallos.

## Higiene de datos que evita la mitad de los fallos

- Una fila por registro y una columna por dato.
- Cabeceras únicas y estables; no las renombres a la ligera.
- Listas desplegables para categorías, así no conviven «Madrid», «madrid» y «MAD».
- Fechas como fechas, no como texto.
- Hoja de entrada separada de la hoja de cálculo y de la de informe.
- Nota en la primera pestaña: para qué sirve, de dónde llegan los datos, quién lo mantiene.

## Macro, script o flujo

Si la acción la dispara una persona en su Excel de escritorio, una macro puede bastar. Si debe ejecutarse sola en la nube, piensa en Office Scripts llamados desde Power Automate, o en mover el dato a un sistema que exponga una API. Evita automatizaciones que dependan de simular clics en pantalla: se rompen al cambiar una ventana.

## Traspaso

Antes de darlo por terminado, pide a otra persona que actualice el informe siguiendo solo las instrucciones escritas. Si no lo logra, no está terminado.

## Dudas antes de elegir método

### ¿Power Query o una macro?

Para traer y limpiar datos, Power Query: los pasos quedan visibles y se repiten con un clic. Para acciones sobre el libro, como crear hojas o exportar, una macro o un script.

### ¿Y si el informe lo consultan diez personas?

Publica una versión de solo lectura o un panel conectado, y que solo una persona edite la fuente. Enviar copias por correo garantiza versiones distintas en una semana.

### ¿Cómo sé si ha fallado la actualización?

Muestra en la portada la fecha y hora de la última carga y el número de filas leídas por origen. Si una cifra cae a cero, debe verse antes de que alguien la use.

## Lista antes de confiar en el fichero

Antes de que alguien decida con él:

- [ ] Los totales cuadran con los ficheros de origen.
- [ ] Se ha probado con un fichero vacío y con uno mal formado.
- [ ] Existe copia y se sabe restaurarla.
- [ ] Las instrucciones de actualización están en la primera pestaña.

## Ejemplo de control de totales

Supón cuatro sedes con 120, 95, 0 y 140 filas esta semana, frente a 118, 97, 101 y 138 la anterior (datos ficticios). El total baja de 454 a 355. Un control sencillo detecta el problema: si una sede cae más del 50 % o da cero, el informe muestra un aviso y no se envía. La regla se escribe con dos columnas, filas por origen y filas esperadas, y una fórmula que compara. No hace falta código.

## Decisiones que conviene escribir

- ¿Quién puede añadir una columna a la plantilla y cómo avisa?
- ¿Qué pasa si un fichero llega el martes y el informe salió el lunes?
- ¿Se sobrescriben los datos de la semana anterior o se guarda histórico?
- ¿Cómo se corrige un dato mal registrado: en el origen o en la consolidación?

La última es la más importante: si se corrige en el informe, la semana siguiente volverá el error. Corrige siempre en el origen.

## Macros con cabeza

Si necesitas una macro, pide que cumpla cuatro cosas: nombres claros, un comentario que diga qué hace, comprobación de que las hojas y columnas existen antes de actuar y un mensaje comprensible cuando falla. No la ejecutes sobre la única copia del fichero. Y conserva el archivo original sin macros, para poder volver atrás.

## Cuando hay varias personas

El coautor en la nube reduce el problema de las copias, pero no sustituye un sistema con permisos. Si tres personas editan la misma hoja y una ordena mientras otra escribe, pueden aparecer datos cruzados. Separa una hoja de entrada por persona y una de consolidación protegida, o mueve el registro a un formulario que añade filas. Si aun así hay choques, es señal de que toca una base de datos.

## Plan de salida progresivo

Salir de Excel no tiene que ser un proyecto grande. Primero mueve a un formulario la entrada que más errores produce. Después deja Excel como informe, leyendo de ese registro. Solo si el volumen o los permisos lo exigen, sustituye el almacenamiento. Cada paso se puede medir y deshacer, y el equipo no pierde la herramienta que conoce de un día para otro. Para los ficheros que entran por lotes, la [guía de Power Query](/recursos/excel-power-query/) es el siguiente paso natural.

## Límites de Excel

Una hoja admite como máximo 1.048.576 filas y 16.384 columnas, pero mucho antes de ahí un libro grande con fórmulas puede volverse lento. No hay control de acceso por fila ni auditoría fina de cambios comparable a una base de datos. Las macros VBA no se ejecutan en Excel para la web; para flujos en la nube existen los Office Scripts, con sus propios límites. Comprueba qué incluye tu licencia antes de diseñar.

## Cuándo salir de Excel

Cuando dos o más personas pisan datos, cuando necesitas saber quién cambió qué, cuando otros sistemas deben leer el dato en tiempo real o cuando el fichero es crítico y nadie puede sustituir a su autor. Migrar no es obligatorio si el volumen es bajo y hay un responsable.

Sigue con la [guía de Power Query](/recursos/excel-power-query/), los [informes automáticos](/recursos/automatizar-informes/) y la [demo de informes](/demos/04-informes-excel/) (datos ficticios). Para dudas sobre herramientas, [RPA o API](/recursos/rpa-vs-api/).

## Fuentes

- Especificaciones y límites de Excel: https://support.microsoft.com/es-ES/Excel/excel-specifications-and-limits (consultado el 28-12-2026).
- Power Query, combinar archivos: https://learn.microsoft.com/power-query/combine-files-overview (consultado el 28-12-2026).
- Límites de Office Scripts: https://learn.microsoft.com/office/dev/scripts/testing/platform-limits (consultado el 28-12-2026).

> [!CTA]
> ¿Tu informe de los lunes tarda más de media hora? Explícanoslo en [contacto](/contacto/).
