---
titulo: Power Query en Excel: informes sin copiar y pegar
slug: excel-power-query
descripcion: Cómo usar Power Query para unir y limpiar ficheros en Excel, con un ejemplo paso a paso, límites en Mac y web y cuándo dar el salto.
categoria: tutorial
cluster: datos
keyword: power query excel
intencion: aprender
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: ia-o-reglas, automatizar-excel, automatizar-informes
---
Power Query es el motor de Excel para traer datos de ficheros y sistemas, limpiarlos y guardar los pasos para repetirlos con un botón. Si cada lunes pegas exportaciones en una pestaña y arrastras fórmulas, es la primera herramienta que deberías probar: ya está incluida en Excel y no exige programar.

## Qué hace y qué no

Guarda cada transformación como un paso: quitar columnas, cambiar tipos, filtrar, combinar tablas, anexar ficheros. Al actualizar, los vuelve a ejecutar. No modifica los datos de origen y no es un sistema de almacenamiento: el resultado se carga donde decida Excel. Por debajo genera código en lenguaje M, que solo hace falta tocar en casos avanzados.

## Tutorial: unir las ventas de tres tiendas

Ejemplo ficticio. Cada tienda deja un fichero mensual en una carpeta, con las columnas fecha, referencia, unidades e importe.

1. En **Datos**, elige obtener datos desde una carpeta y selecciónala.
2. Elige combinar y transformar. Power Query usa un fichero de muestra para definir los pasos.
3. Fija los tipos: fecha como fecha, unidades como número entero, importe como decimal con la configuración regional española. Este paso evita que 1.250,50 se lea mal.
4. Elimina filas de totales y cabeceras repetidas.
5. Añade la tienda a partir del nombre del fichero.
6. Combina con la tabla de productos por referencia, con una combinación externa izquierda.
7. Filtra aparte las referencias sin coincidencia: esa es tu lista de errores.
8. Carga en una tabla y construye la tabla dinámica encima.

El mes siguiente: dejar los nuevos ficheros y pulsar actualizar.

```flujo
inicio: Ficheros nuevos en la carpeta
paso: Actualizar consultas
ok: Revisar la lista de referencias sin coincidencia
ok: Comparar el total con el de cada tienda
humano: Explicar diferencias antes de enviar
fin: Informe publicado
```

## Controles que ahorran disgustos

- Una celda con el número de filas cargadas y la suma, comparadas con el origen.
- Nunca combinar por nombre de cliente si hay un código.
- Nombres de columna acordados con quien genera los ficheros: si cambia «Importe» por «Total», la consulta falla. Es bueno que falle; peor sería que sumara mal en silencio.
- Rutas en un parámetro, no escritas dentro de cada consulta.

## Dónde funciona

Microsoft documenta Power Query de escritorio en Excel para Windows y para Mac, y la experiencia en línea en Excel para la web. Según comunidades y publicaciones técnicas, Mac y web tienen menos conectores y opciones de actualización que Windows, y el modelo de datos no está en Mac. Antes de compartir un libro, comprueba la actualización en el equipo de cada usuario.

## Cuándo quedarse y cuándo pasar a otra cosa

| Situación | Recomendación |
| --- | --- |
| Informe semanal de una persona | Power Query |
| Varios usuarios editando y consultando a la vez | Base de datos o aplicación |
| Debe ejecutarse solo, sin que nadie abra Excel | Flujo programado o herramienta de informes con actualización en servicio |
| Cientos de miles de filas y lentitud | Base de datos |
| Hace falta historial de quién cambió qué | Sistema con registro |
| Cuadros compartidos con permisos | Power BI u otra herramienta de informes |

Power Query actualiza cuando se le pide; no vigila la carpeta ni envía el informe. Para eso se añade un flujo: mira [Make, n8n o Power Automate](/recursos/make-vs-n8n-vs-power-automate/).

## Privacidad

Un libro con datos de clientes enviado por correo se multiplica sin control. Comparte en un espacio con permisos, carga solo las columnas necesarias y no guardes credenciales en el libro. Más en [RGPD](/recursos/rgpd-en-automatizaciones/).

## Errores de principiante

- Editar a mano la tabla cargada: se pierde al actualizar.
- Dejar que Power Query adivine tipos y no revisarlos.
- Encadenar diez consultas sin nombres ni descripción.
- Que solo una persona sepa cómo funciona. Escribe una hoja «léame».

Mira la demostración de [informes en Excel](/demos/04-informes-excel/) con datos ficticios, el departamento de [datos](/departamentos/datos/) o nuestra [formación práctica](/servicios/formacion/) para que tu equipo lo haga solo, que muchas veces es la mejor inversión.

## Cómo detectar que la actualización se ha roto

Los errores más peligrosos no detienen la consulta. Un fichero que no llegó produce un informe perfectamente formado con una tienda menos. Añade una pestaña de control con:

- Número de ficheros esperados y encontrados.
- Fecha más reciente de cada origen.
- Total de importes por tienda y comparación con el periodo anterior.
- Lista de referencias sin coincidencia.

Si algo se sale de lo normal, que se vea en rojo antes de abrir el informe.

## Hacerlo transferible

Pon un nombre claro a cada consulta y a cada paso relevante, escribe una pestaña «léame» con la carpeta de entrada, el orden de actualización y a quién preguntar, y pide a un compañero que lo actualice sin ayuda. Si no puede, el informe sigue dependiendo de una persona, igual que antes, solo que de otra manera.

## Tres casos en los que rinde especialmente

- Unir extractos bancarios de varias cuentas con una columna de origen.
- Comparar la exportación del programa de gestión con un listado del proveedor y ver diferencias.
- Convertir una hoja con los meses en columnas a una tabla con una fila por mes, anulando la dinamización.

En los tres, la tarea manual es siempre la misma y propensa a errores, justo el perfil que Power Query resuelve bien. Si además alguien tiene que decidir qué hacer con las diferencias, deja esa decisión a la persona y entrégale la lista ya filtrada.

## Ejemplo de fórmula de control

Tras cargar la consulta en una tabla llamada Ventas, una celda con =SUMA(Ventas[importe]) y otra con la suma de los totales de cada fichero permiten comparar. Si la diferencia es distinta de cero, una tercera celda muestra «REVISAR» en rojo. Con importes ficticios de 4.210,50 €, 3.980,00 € y 5.105,25 €, el total de origen es 13.295,75 €. Si la consolidada muestra 12.100,00 €, faltan 1.195,75 €: probablemente un fichero con un importe como texto.

## Errores de tipos y regionales

El mismo fichero puede abrirse de forma distinta según la configuración regional. «03/04/2026» es 3 de abril en España y 4 de marzo en otros países. Fija el tipo indicando la configuración regional en lugar de dejar que se adivine, y comprueba con una fecha inequívoca, como el día 25. Lo mismo con los decimales: un punto puede ser separador de miles o de decimales.

## Anexar o combinar

Anexar apila filas con las mismas columnas, por ejemplo tres tiendas. Combinar une columnas por una clave, por ejemplo ventas con productos. Si la clave no es única en la tabla de productos, la combinación multiplica filas y el total sale mayor. Comprueba la unicidad antes: una referencia repetida en el catálogo duplica sus ventas.

## Ficheros que se van acumulando

Si la carpeta crece sin límite, cada actualización tarda más. Define cuándo se archivan los ficheros antiguos y cómo se conserva el histórico, por ejemplo, anexando cada trimestre cerrado a una tabla fija. Cambia la ruta en un solo parámetro y documenta el procedimiento.

## Cuándo pedir ayuda

Si la consulta supera los diez pasos con condiciones especiales, usa funciones personalizadas en lenguaje M o mezcla fuentes con distintos permisos, merece una revisión de quien lo vaya a mantener. No porque sea difícil hoy, sino porque dentro de seis meses alguien tendrá que cambiarla. La [guía general de Excel](/recursos/automatizar-excel/) ayuda a decidir si es la herramienta adecuada o ya toca otra.

## Ejemplo de ahorro

Si unir tres ficheros a mano lleva 40 minutos a la semana y con la consulta son 8 (actualizar y revisar), se ahorran 32 minutos, unas 27,7 horas al año con 52 semanas. Si montarlo cuesta 5 horas, se recupera en unas 10 semanas. Las cifras son ficticias: mide la tuya con un cronómetro antes de decidir.

## Antes de compartirlo

Guarda una copia de la versión que funciona antes de modificar la consulta. Anota la fecha, el cambio y quién lo hizo.

## Qué no arregla Power Query

No sustituye a un modelo de datos bien diseñado ni corrige datos de origen mal registrados. La interfaz varía entre versiones de Excel.

> [!CTA]
> Enséñanos el informe que más tarda y te decimos si basta con Power Query. [Contacto](/contacto/).

## Fuentes

- [Microsoft Learn: qué es Power Query](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), consultado el 2026-12-28.
- [Microsoft: orígenes de datos según versión de Excel](https://support.microsoft.com/en-us/excel/power-query-data-sources-in-excel-versions), consultado el 2026-12-28.
- [Microsoft Tech Community: actualización en Excel para la web](https://techcommunity.microsoft.com/blog/excelblog/new-in-excel-for-the-web-power-query-refresh--data-source-settings-for-authentic/4422757), consultado el 2026-12-28.
