---
titulo: Cómo automatizar las facturas de proveedor
slug: automatizar-facturas
descripcion: Tutorial para automatizar la entrada de facturas: captura, extracción, validaciones, aprobación y registro, con plazos de factura electrónica.
categoria: tutorial
cluster: finanzas
keyword: automatizar facturas
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: ocr-facturas,automatizar-gestion-documental,automatizar-recordatorios-de-cobro
---
Para automatizar facturas de proveedor hace falta un único punto de entrada, extracción de datos, comprobaciones que no dependan de la confianza del lector, una cola para lo dudoso y el registro en tu programa. La parte difícil no es leer el PDF, sino decidir qué hacer cuando algo no cuadra.

## Paso 1. Un solo buzón

Pide a los proveedores que envíen a una dirección dedicada (por ejemplo, facturas@tudominio). Las que llegan en papel se escanean a una carpeta que alimenta el mismo flujo. Sin entrada única, siempre habrá facturas que nadie ha visto.

## Paso 2. Extraer los datos

Campos mínimos: NIF del emisor, número y serie, fecha, base, tipo y cuota de IVA, retenciones, total, vencimiento e IBAN. Si la factura llega estructurada (XML), léela directamente; es mucho más fiable que interpretar un PDF. Para PDF e imágenes se usa OCR o un servicio de extracción.

## Paso 3. Validar con reglas

| Regla | Qué detecta |
|---|---|
| Base + IVA − retención = total | Lectura errónea |
| NIF con formato y control válidos | Proveedor mal identificado |
| Número de factura no repetido para ese NIF | Duplicados |
| Fecha no futura ni muy antigua | Errores de lectura |
| IBAN igual al de la ficha del proveedor | Posible fraude |
| Pedido o contrato asociado | Gasto no autorizado |

El control del IBAN es el más importante de todos: el cambio de cuenta por correo es un fraude conocido. Si el IBAN no coincide, se verifica por teléfono con un número que ya tengas, nunca con el del correo.

## Paso 4. Aprobar y registrar

```flujo
inicio: Factura en el buzón
paso: Extraer datos del documento
paso: Validar importes, NIF y duplicados
humano: Revisar las que no cumplen
humano: Aprobar el pago
paso: Registrar y archivar original
fin: Vencimiento en el calendario de pagos
```

## Ejemplo resuelto (hipotético)

300 facturas al mes. Manual: 5 minutos cada una, 1.500 minutos, **25 horas**. Automatizado: 85 % pasan las reglas y se aprueban en 1 minuto (255 facturas, 255 min); el 15 % requiere 6 minutos (45 facturas, 270 min). Total 525 minutos, **8,75 horas**. Diferencia: 16,25 horas al mes. A 22 €/h son 357,50 € al mes, 4.290 € al año, si esas horas se aprovechan. Los porcentajes son supuestos: mídelos en una muestra de 100 facturas reales antes de creértelos.

## Factura electrónica: lo que cambia

La factura electrónica entre empresas y profesionales está regulada por el Real Decreto 238/2026, desarrollado por la Orden HAC/1028/2026. Los plazos cuentan desde el 6 de octubre de 2026: 12 meses (6 de octubre de 2027) para empresas con volumen de operaciones superior a 8 millones de euros y 24 meses (6 de octubre de 2028) para el resto. Las facturas serán mensajes estructurados (UBL, CII, Facturae o EDIFACT, según la norma EN 16931) y habrá que informar del estado, incluido el pago. Consecuencia práctica: diseña tu flujo para leer XML además de PDF y confirma con tu proveedor de software su calendario. En paralelo, el plazo para adaptar los sistemas de facturación a Verifactu es el 6 de octubre de 2028.

## Errores comunes

- Confiar en el OCR sin reglas de cuadre.
- Automatizar el pago. La aprobación y la orden de pago deben seguir siendo humanas.
- Perder el original. Guarda el fichero tal como llegó.
- Ignorar facturas rectificativas y abonos, que necesitan su propia rama.
- Meter proveedores nuevos en el circuito sin validar su ficha.

## Indicadores para saber si funciona

- **Porcentaje sin intervención:** facturas que pasan todas las reglas. En el ejemplo, 85 %.
- **Errores posteriores:** asientos corregidos después de registrados. Es la cifra que detecta un exceso de confianza.
- **Tiempo de entrada a registro:** días desde que llega hasta que figura en el programa.
- **Antigüedad de la cola** de revisión.

Mídelos antes y durante el piloto.

## Implantación en tres etapas

1. **Sombra:** el flujo lee las facturas pero no registra; comparas con lo que hace la persona.
2. **Asistida:** propone el registro y alguien confirma todas.
3. **Selectiva:** solo pasan sin confirmación los proveedores estables que cumplen todas las reglas; el resto sigue asistido.

Pasa de etapa con criterio escrito, por ejemplo: dos semanas seguidas sin discrepancias en importes. Si aparece un proveedor con formato nuevo, vuelve a asistido para ese proveedor.

## Dudas frecuentes

### ¿Qué pasa con las facturas que ya llegan en XML?

Léelas directamente y valida la estructura; no tiene sentido convertirlas a imagen. Guarda también la representación legible si la envían, para que la persona que aprueba la entienda.

### ¿Se puede contabilizar solo?

Se puede proponer la cuenta por proveedor y concepto, pero conviene confirmar al principio y cuando cambie el tipo de gasto. Un asiento mal clasificado se descubre tarde, normalmente en el cierre.

### ¿Y los proveedores que no cooperan?

Sigue aceptando su formato y escanéalo. El flujo debe admitir entradas malas y enviarlas a revisión, no exigir que el mundo se adapte.

## Lista para el piloto

Antes de usarlo con facturas reales:

- [ ] La muestra de prueba incluye abonos, retenciones y proveedores nuevos.
- [ ] Un cambio de IBAN detiene la factura.
- [ ] Los originales se guardan y se pueden encontrar.

## Qué hacer con las facturas que no cuadran

Define una respuesta para cada motivo, no una cola genérica:

| Motivo | Primera comprobación | Salida |
|---|---|---|
| Descuadre de importes | ¿Hay redondeo por línea o suplidos? | Corregir lectura o pedir rectificativa |
| NIF no reconocido | ¿Proveedor nuevo? | Alta con validación previa |
| Número repetido | ¿Es la misma o una copia? | Descartar copia con constancia |
| IBAN distinto | Verificar por otro canal | No pagar hasta confirmar |
| Sin pedido asociado | ¿Gasto autorizado? | Aprobación del responsable |

Cada salida debe dejar rastro de quién decidió. Sin ese rastro no se puede saber después por qué una factura se pagó.

## Casos que rompen los flujos

- Un PDF con varias facturas seguidas: hay que separarlo antes de extraer.
- Una factura repartida en dos archivos, con los totales solo en la última página.
- Abonos con importes negativos que el sistema lee como positivos.
- Retenciones de IRPF: el total a pagar no es la base más el IVA.
- Facturas en otra moneda o con inversión del sujeto pasivo.
- El mismo documento enviado por dos personas al buzón.

Mete un ejemplo de cada uno, ficticio, en tu juego de pruebas. Si el proveedor de la herramienta solo te enseña facturas limpias, pide estas.

## Ejemplo de sensibilidad

El cálculo anterior daba 16,25 horas de diferencia al mes con un 85 % de facturas sin incidencias. Si en la prueba solo pasa el 60 % (180 facturas a 1 minuto, 180 minutos) y el 40 % requiere 6 minutos (120 facturas, 720 minutos), el total son 900 minutos, **15 horas**, y la diferencia cae a 10 horas. A 22 €/h, 220 € al mes. Todavía puede compensar, pero la inversión tarda bastante más en recuperarse. Por eso la cifra que hay que medir primero es el porcentaje que pasa las reglas con **tus** facturas.

## Antes del primer día real

Acuerda con administración quién atiende la cola, en qué plazo, qué pasa en agosto y cómo se vuelve a registrar a mano si el flujo se detiene. Guarda los originales en una carpeta que no dependa de la herramienta: si cambias de proveedor, los documentos deben seguir contigo. Y conserva durante el primer cierre la comparación entre lo que propuso el sistema y lo que contabilizó la persona; es la mejor prueba de que se puede confiar o de dónde no.

Si las facturas llegan a un despacho en nombre de muchos clientes, el reto es además saber quién ha entregado qué; lo trata la guía para [gestorías](/recursos/automatizacion-para-gestorias/).

## Documentos que seguirán dando trabajo

Las facturas manuscritas, fotos torcidas o multipágina con varias facturas en un PDF elevan mucho las excepciones. La contabilización (cuenta y centro de coste) requiere reglas propias y revisión. Y la conservación de documentos tiene plazos legales que conviene revisar con tu asesor: ver [gestión documental](/recursos/automatizar-gestion-documental/).

Puedes probar la [demo de facturas](/demos/01-facturas/) (datos ficticios), leer sobre [OCR de facturas](/recursos/ocr-facturas/) y ver el servicio de [procesamiento documental](/servicios/procesamiento-documental/).

## Fuentes

- Real Decreto 238/2026: https://www.boe.es/buscar/act.php?id=BOE-A-2026-7295 (consultado el 28-12-2026).
- Orden HAC/1028/2026: https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-20587 (consultado el 28-12-2026).
- AEAT, plazo de sistemas de facturación: https://sede.agenciatributaria.gob.es/Sede/iva/sistemas-informaticos-facturacion-verifactu/nota-informativa-ampliacion-plazo-adaptacion-facturacion.html (consultado el 28-12-2026).

> [!CTA]
> Mándanos 20 facturas anonimizadas a través de [presupuesto](/presupuesto/) y te diremos qué parte puede ir sola.
