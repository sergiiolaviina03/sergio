---
titulo: Power Query en Excel: informes sin copiar y pegar
slug: excel-power-query
descripcion: Cómo usar Power Query para unir y limpiar ficheros en Excel, con un ejemplo paso a paso, límites en Mac y web y cuándo dar el salto.
categoria: tutorial
cluster: datos
keyword: power query excel
intencion: aprender
fecha: 2026-12-28
relacionados: ia-o-reglas, automatizar-excel, automatizar-informes
---
Power Query es el motor de Excel para traer datos de ficheros y sistemas, limpiarlos y guardar los pasos para repetirlos con un botón. Si cada lunes pega exportaciones en una pestaña y arrastra fórmulas, es la primera herramienta que debería probar: ya está incluida en Excel y no exige programar.

## Qué hace y qué no

Guarda cada transformación como un paso: quitar columnas, cambiar tipos, filtrar, combinar tablas, anexar ficheros. Al actualizar, los vuelve a ejecutar. No modifica los datos de origen y no es un sistema de almacenamiento: el resultado se carga donde decida Excel. Por debajo genera código en lenguaje M, que solo hace falta tocar en casos avanzados.

## Tutorial: unir las ventas de tres tiendas

Ejemplo ficticio. Cada tienda deja un fichero mensual en una carpeta, con las columnas fecha, referencia, unidades e importe.

1. En **Datos**, elija obtener datos desde una carpeta y selecciónela.
2. Elija combinar y transformar. Power Query usa un fichero de muestra para definir los pasos.
3. Fije los tipos: fecha como fecha, unidades como número entero, importe como decimal con la configuración regional española. Este paso evita que 1.250,50 se lea mal.
4. Elimine filas de totales y cabeceras repetidas.
5. Añada la tienda a partir del nombre del fichero.
6. Combine con la tabla de productos por referencia, con una combinación externa izquierda.
7. Filtre aparte las referencias sin coincidencia: esa es su lista de errores.
8. Cargue en una tabla y construya la tabla dinámica encima.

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

Microsoft documenta Power Query de escritorio en Excel para Windows y para Mac, y la experiencia en línea en Excel para la web. Según comunidades y publicaciones técnicas, Mac y web tienen menos conectores y opciones de actualización que Windows, y el modelo de datos no está en Mac. Antes de compartir un libro, compruebe la actualización en el equipo de cada usuario.

## Cuándo quedarse y cuándo pasar a otra cosa

| Situación | Recomendación |
| --- | --- |
| Informe semanal de una persona | Power Query |
| Varios usuarios editando y consultando a la vez | Base de datos o aplicación |
| Debe ejecutarse solo, sin que nadie abra Excel | Flujo programado o herramienta de informes con actualización en servicio |
| Cientos de miles de filas y lentitud | Base de datos |
| Hace falta historial de quién cambió qué | Sistema con registro |
| Cuadros compartidos con permisos | Power BI u otra herramienta de informes |

Power Query actualiza cuando se le pide; no vigila la carpeta ni envía el informe. Para eso se añade un flujo: vea [Make, n8n o Power Automate](/recursos/make-vs-n8n-vs-power-automate/).

## Privacidad

Un libro con datos de clientes enviado por correo se multiplica sin control. Comparta por un espacio con permisos, cargue solo las columnas necesarias y no guarde credenciales en el libro. Más en [RGPD](/recursos/rgpd-en-automatizaciones/).

## Errores de principiante

- Editar a mano la tabla cargada: se pierde al actualizar.
- Dejar que Power Query adivine tipos y no revisarlos.
- Encadenar diez consultas sin nombres ni descripción.
- Que solo una persona sepa cómo funciona. Escriba una hoja «léame».

Vea la demostración de [informes en Excel](/demos/04-informes-excel/) con datos ficticios, el departamento de [datos](/departamentos/datos/) o nuestra [formación práctica](/servicios/formacion/) para que su equipo lo haga solo, que muchas veces es la mejor inversión.

## Cómo detectar que la actualización se ha roto

Los errores más peligrosos no detienen la consulta. Un fichero que no llegó produce un informe perfectamente formado con una tienda menos. Añada una pestaña de control con:

- Número de ficheros esperados y encontrados.
- Fecha más reciente de cada origen.
- Total de importes por tienda y comparación con el periodo anterior.
- Lista de referencias sin coincidencia.

Si algo se sale de lo normal, que se vea en rojo antes de abrir el informe.

## Hacerlo transferible

Ponga nombre claro a cada consulta y a cada paso relevante, escriba una pestaña «léame» con la carpeta de entrada, el orden de actualización y a quién preguntar, y pida a un compañero que lo actualice sin ayuda. Si no puede, el informe sigue dependiendo de una persona, igual que antes, solo que de otra manera.

## Tres casos en los que rinde especialmente

- Unir extractos bancarios de varias cuentas con una columna de origen.
- Comparar la exportación del programa de gestión con un listado del proveedor y ver diferencias.
- Convertir una hoja con los meses en columnas a una tabla con una fila por mes, anulando la dinamización.

En los tres, la tarea manual es siempre la misma y propensa a errores, justo el perfil que Power Query resuelve bien. Si además alguien tiene que decidir qué hacer con las diferencias, deje esa decisión a la persona y entréguele la lista ya filtrada.

## Límites

No sustituye a un modelo de datos bien diseñado ni corrige datos de origen mal registrados. La interfaz varía entre versiones de Excel.

> [!CTA]
> Enséñenos el informe que más tarda y le decimos si basta con Power Query. [Contacto](/contacto/).

## Fuentes

- [Microsoft Learn: qué es Power Query](https://learn.microsoft.com/en-us/power-query/power-query-what-is-power-query), consultado el 2026-12-28.
- [Microsoft: orígenes de datos según versión de Excel](https://support.microsoft.com/en-us/excel/power-query-data-sources-in-excel-versions), consultado el 2026-12-28.
- [Microsoft Tech Community: actualización en Excel para la web](https://techcommunity.microsoft.com/blog/excelblog/new-in-excel-for-the-web-power-query-refresh--data-source-settings-for-authentic/4422757), consultado el 2026-12-28.
