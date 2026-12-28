---
titulo: Guía de automatización con Excel
subtitulo: Del copiar y pegar a un proceso repetible, sin abandonar la hoja de cálculo por moda
tipo: Guía
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Los ejemplos y datos son SIMULADOS. Nodavecta está en fase de lanzamiento y todavía no tiene clientes.
---
## Excel no es el problema

El problema es usar la hoja como base de datos, como formulario y como informe a la vez. Separe las tres cosas y la mayoría de los disgustos desaparecen.

| Capa | Regla |
|---|---|
| Entrada | Una fila por hecho, una columna por dato, sin celdas combinadas |
| Transformación | Automática y repetible; no editar a mano el resultado |
| Informe | Solo fórmulas y tablas dinámicas sobre los datos |

## Elegir la herramienta adecuada

| Herramienta | Ideal para | Cuidado con |
|---|---|---|
| Fórmulas y tablas | Cálculos dentro de un libro | Fórmulas largas que nadie entiende |
| Power Query | Unir, limpiar y repetir importaciones | Cambios de columnas en origen |
| Macros VBA | Tareas locales heredadas | Seguridad y mantenimiento |
| Script (Python u otro) | Muchos ficheros heterogéneos y controles | Necesita quien lo mantenga |
| Base de datos o programa | Varias personas editando a la vez | Coste y cambio de hábitos |

Power Query suele ser el primer paso: está incluido en Excel y documenta cada transformación. Ver [Excel y Power Query](https://nodavecta.es/recursos/excel-power-query/).

## Ejemplo: consolidar las ventas de varias tiendas

```flujo
inicio: Cada tienda deja su libro en una carpeta
paso: Detectar cabecera y columnas
paso: Normalizar fechas e importes
ok: Apartar filas dudosas con su motivo
humano: Corregir en origen lo apartado
fin: Informe con fórmulas y gráfico
```

La demostración procesa cuatro libros ficticios con cabeceras en filas distintas y uno dañado: 62 filas consolidadas, 1.960,10 € y 5 filas apartadas. No se caen en silencio: se enumeran.

![Lectura de cada fichero y ventas por mes](../recortes/informes-resultado.png)

![Las filas apartadas esperan corrección](../../07_CAPTURAS_REALES/laboratorio/04-informes-excel_3-excepciones.png)

Límites: solo .xlsx, sin macros; los nombres de columna se reconocen por una lista de sinónimos. [Probarla](https://nodavecta.es/demos/04-informes-excel/).

## Limpiar duplicados sin destruir datos

Nunca borre filas sobre el original. Genere una propuesta: uniones seguras (mismo NIF), parejas dudosas para decidir y una tabla de correspondencias.

![Demostración 05: uniones automáticas con motivo y fichero maestro propuesto](../recortes/duplicados-resultado.png)

## Ocho reglas de higiene

1. Fechas como fecha e importes como número, no como texto.
2. Sin colores como único significado.
3. Un solo sitio donde se edita cada dato.
4. Identificador único por fila.
5. Listas desplegables para categorías.
6. Copia antes de cambios masivos.
7. Cuidado al abrir ficheros ajenos: celdas que empiezan por =, +, - o @ pueden ejecutar fórmulas.
8. Una hoja «léame» con origen, responsable y frecuencia.

## ¿Cuándo dejar Excel?

Si varias personas editan a la vez y se pisan, si hay que saber quién cambió qué, si el fichero pasa de ser lento a romperse o si contiene datos personales sensibles sin control de acceso. Entonces conviene un programa con permisos y registro, y Excel queda para el análisis.

## Números orientativos

Ejemplo SIMULADO: 30 consolidaciones al mes, de 30 a 4 minutos, a 21 €/h: 13 horas, unos 273 €. Implantación orientativa de 1.900 a 3.300 € y hasta 10 € al mes de terceros.

> [!CTA]
> Enséñenos el informe que más tarda y le diremos si basta con Power Query. [Contacto](https://nodavecta.es/contacto/).
