---
titulo: Manual de usuario
subtitulo: Captura de facturas: uso diario
subtitulo_plantilla: Uso diario
fecha_ejemplo: 2027-03-11
---
| Campo | Valor |
|---|---|
| Proceso | {{Proceso::Captura de facturas de proveedor}} |
| Para quién | {{Usuarios::Nuria Pons y Andrés Molina}} |
| Versión de la automatización | {{Versión::1.0}} |
| Soporte | {{Canal de soporte::soporte@ejemplo.invalid (ficticio)}} |

## Qué hace y qué no

{{Qué hace::Lee las facturas en PDF que llegan al buzón de facturas, comprueba los datos y prepara el fichero de importación.}}

{{Qué no hace::No paga, no contabiliza en firme y no lee fotos ni escaneados: esos van a revisión.}}

## Cada día

1. {{Paso 1::Enviar o reenviar las facturas al buzón único.}}
2. {{Paso 2::A las 10:00, abrir la bandeja de revisión.}}
3. {{Paso 3::Resolver cada excepción: corregir, aprobar o rechazar con motivo.}}
4. {{Paso 4::Importar el fichero en el programa de gestión y revisar el resumen.}}

## Excepciones

| Mensaje | Qué significa | Qué hacer |
|---|---|---|
| {{Mensaje 1::Faltan campos}} | {{Significado 1::No se leyó algún dato}} | {{Acción 1::Abrir el PDF y completar}} |
| {{Mensaje 2::Posible duplicado}} | {{Significado 2::Mismo NIF y número}} | {{Acción 2::Comparar; rechazar si es la misma}} |
| {{Mensaje 3::No cuadra el total}} | {{Significado 3::Base más IVA distinto del total}} | {{Acción 3::Revisar factura o pedir una rectificada}} |
| {{Mensaje 4::PDF sin texto}} | {{Significado 4::Escaneado o foto}} | {{Acción 4::Registrar a mano}} |

## Si algo falla

1. {{Si falla 1::Seguir registrando a mano; las facturas no se pierden.}}
2. {{Si falla 2::Avisar a soporte con hora, ejemplo y lo que se veía; sin contraseñas.}}
3. {{Si falla 3::No reenviar varias veces la misma factura «para probar».}}

## Comprobación semanal

- {{Comprobación 1::Bandeja sin casos de más de 2 días.}}
- {{Comprobación 2::Facturas recibidas = registradas + en revisión + rechazadas.}}
