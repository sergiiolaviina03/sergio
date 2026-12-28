---
titulo: Manual de usuario (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Captura de facturas: uso diario
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-03-11
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Proceso | Captura de facturas de proveedor |
| Para quién | Nuria Pons y Andrés Molina |
| Versión de la automatización | 1.0 |
| Soporte | soporte@ejemplo.invalid (ficticio) |

## Qué hace y qué no

Lee las facturas en PDF que llegan al buzón de facturas, comprueba los datos y prepara el fichero de importación.

No paga, no contabiliza en firme y no lee fotos ni escaneados: esos van a revisión.

## Cada día

1. Enviar o reenviar las facturas al buzón único.
2. A las 10:00, abrir la bandeja de revisión.
3. Resolver cada excepción: corregir, aprobar o rechazar con motivo.
4. Importar el fichero en el programa de gestión y revisar el resumen.

## Excepciones

| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| Faltan campos | No se leyó algún dato | Abrir el PDF y completar |
| Posible duplicado | Mismo NIF y número | Comparar; rechazar si es la misma |
| No cuadra el total | Base más IVA distinto del total | Revisar factura o pedir una rectificada |
| PDF sin texto | Escaneado o foto | Registrar a mano |

## Si algo falla

1. Seguir registrando a mano; las facturas no se pierden.
2. Avisar a soporte con hora, ejemplo y lo que se veía; sin contraseñas.
3. No reenviar varias veces la misma factura «para probar».

## Comprobación semanal

- Bandeja sin casos de más de 2 días.
- Facturas recibidas = registradas + en revisión + rechazadas.
