---
titulo: Guía de automatización de facturas
subtitulo: De la bandeja de entrada al registro contable, con controles y excepciones
tipo: Guía
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Los ejemplos y datos son SIMULADOS. Nodavecta está en fase de lanzamiento y todavía no tiene clientes.
---
## Primero, distinga tres tipos de factura

| Tipo | Cómo llega | Tratamiento |
|---|---|---|
| Electrónica estructurada | Fichero de datos | Importar; no convertir en imagen |
| PDF con texto | Correo, portal | Extraer con reglas o modelo y validar |
| Escaneada o foto | Papel, móvil | Requiere OCR y más revisión |

## Calendario que condiciona la decisión

El Real Decreto 238/2026 desarrolla la factura electrónica obligatoria entre empresarios y profesionales: desde el **6 de octubre de 2027** para quienes superen 8 millones de euros de volumen de operaciones y desde el **6 de octubre de 2028** para el resto, con plazos propios para algunas comunicaciones de estado. Los sistemas de facturación deberán estar adaptados a Verifactu antes del 6 de octubre de 2028. Confirme con su gestoría. Seguirá habiendo tickets y facturas extranjeras, así que el control de entrada no desaparece.

## El recorrido recomendado

```flujo
inicio: Llega la factura por correo o subida
paso: Guardar el original sin modificar
paso: Extraer emisor, NIF, número, fecha e importes
ok: Cuadre, NIF, duplicados y proveedor conocido
humano: Revisar las que no pasan los controles
paso: Proponer cuenta y registrar en borrador
fin: Aprobación y registro contable
```

## Los controles que no se negocian

| Control | Qué detecta |
|---|---|
| Base + IVA = total | Errores de lectura o de emisión |
| Dígito de control del NIF | Tecleo o proveedor equivocado |
| NIF + número repetidos | Pago duplicado |
| Proveedor sin ficha o IBAN cambiado | Fraude y alta sin revisar |
| Texto ausente | Escaneado: va a revisión, no se inventa |
| Fecha fuera de periodo | Error de ejercicio o de IVA |

El cambio de cuenta bancaria merece verificación por un canal distinto del correo que la pide.

## Verlo funcionando

Demostración ejecutada con nueve PDF ficticios: cuatro registrados (990,55 €) y cinco apartados.

![Qué pasa con cada fichero](../recortes/facturas-resultado.png)

![Las excepciones llegan con el motivo y la acción](../../07_CAPTURAS_REALES/laboratorio/01-facturas_3-excepciones.png)

Límites de la demo: sin OCR, un solo tipo de IVA por factura, sin rectificativas ni recargo de equivalencia, y reglas ajustadas a etiquetas habituales en castellano. Un proyecto real define su propio conjunto de facturas de prueba. Pruébela en [la web](https://nodavecta.es/demos/01-facturas/).

## Cómo probar antes de confiar

Reúna 100 facturas de los últimos meses, incluidas las feas. Para cada campo anote si el sistema acertó, falló o dudó. Lo que más importa no es el porcentaje global sino **cuántos errores pasaron sin avisar**. Más en [OCR de facturas](https://nodavecta.es/recursos/ocr-facturas/).

## Las que se quedan fuera

| Caso | Qué hacer |
|---|---|
| Varios tipos de IVA mezclados | Extracción ampliada o revisión |
| Rectificativas y abonos | Regla propia que enlace con la original |
| Proveedor nuevo | Alta con verificación antes de registrar |
| Foto cortada o ilegible | Pedir de nuevo |

## ¿Sale la cuenta?

Ejemplo SIMULADO: 220 facturas al mes, de 5 a 1,5 minutos, 20 €/h. Unas 12,8 horas liberadas, 256 €. Con implantación orientativa de 2.400 a 4.800 € y 15 a 60 € al mes de terceros, la recuperación ronda los 16 meses sin mantenimiento y supera los 36 con Cuidado Base. Con poco volumen, mejor la función de lectura de su programa contable, si la tiene.

Medidas que vigilar: porcentaje de facturas sin correcciones, días desde recepción hasta registro y errores detectados al cierre.

## Preguntas rápidas

### ¿Se contabiliza sola?
No recomendamos el registro en firme sin aceptación. El sistema propone y administración acepta.

### ¿Y la conciliación y los pagos?
Son flujos hermanos: [conciliación](https://nodavecta.es/demos/09-conciliacion/) y aprobación de pagos. Conviene empezar por la entrada.

> [!CTA]
> Envíenos diez facturas anonimizadas y le diremos qué se puede extraer con fiabilidad. [Contacto](https://nodavecta.es/contacto/).
