---
titulo: OCR de facturas: de PDF a datos sin teclear
slug: ocr-facturas
descripcion: Qué extrae un OCR de facturas, qué validar antes de contabilizar, cómo afecta la factura electrónica y cuándo no compensa.
categoria: tutorial
cluster: documentos
keyword: ocr facturas
intencion: informarse
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: ia-o-reglas, automatizar-facturas, idempotencia-y-reintentos
---
Un OCR de facturas moderno no solo reconoce letras: identifica proveedor, número, fecha, bases, cuotas y líneas. No acierta siempre, así que el proyecto de verdad no es la lectura sino la validación: qué comprobaciones deben pasar antes de que un dato llegue a contabilidad y quién mira lo que no pasa.

## Primero: ¿de verdad hace falta OCR?

- **Factura electrónica estructurada**: ya es datos. No la conviertas en imagen para leerla.
- **PDF generado por un programa**: tiene texto; se puede extraer sin OCR, con más fiabilidad.
- **Escaneo o foto**: aquí sí.

En España, el Real Decreto 238/2026 desarrolla la factura electrónica obligatoria entre empresarios y profesionales. Según la Agencia Tributaria, los plazos computan desde el 6 de octubre de 2026: las empresas con volumen de operaciones superior a 8 millones de euros, desde el 6 de octubre de 2027, y el resto, desde el 6 de octubre de 2028, con fechas propias para ciertas comunicaciones de estado. Seguirá habiendo tickets, facturas extranjeras y documentos fuera de ese sistema, pero conviene no invertir como si el papel fuera a durar siempre.

## El proceso completo

```flujo
inicio: Factura por correo, escáner o foto
paso: Extraer campos y líneas
ok: Comprobar NIF, sumas, IVA y duplicados
ok: Cruzar con pedido o albarán si existe
humano: Revisar campos dudosos o descuadres
paso: Proponer cuenta y registrar en contabilidad
fin: Archivar el original enlazado al asiento
```

## Validaciones que no se negocian

El artículo 6 del Reglamento de facturación (RD 1619/2012) detalla el contenido de una factura completa: número y serie, fecha, identificación y NIF del emisor y, cuando corresponde, del destinatario, domicilios, descripción, base, tipo y cuota, entre otros. A partir de ahí:

| Comprobación | Si falla |
| --- | --- |
| NIF del emisor con formato válido y coincidente con la ficha | Revisión: posible proveedor nuevo o fraude |
| Base por tipo igual a cuota, con tolerancia de redondeo | Revisión |
| Suma de líneas igual a la base | Revisión |
| Mismo proveedor, número e importe ya registrado | Bloquear como duplicado |
| NIF del destinatario es el tuyo | Devolver o revisar |
| IBAN distinto del habitual | Verificar por otro canal antes de pagar |

El último control previene una estafa conocida: un correo suplantado con una factura correcta y la cuenta cambiada. Nunca actualices un IBAN automáticamente a partir de un documento recibido.

## Herramientas

Hay servicios en la nube con modelos preentrenados de facturas. El de Azure Document Intelligence, por ejemplo, declara soporte para español y devuelve campos con una puntuación de confianza. Otras opciones van integradas en programas de contabilidad. Para elegir, no compares demos del fabricante: prueba con 100 facturas tuyas, mide el acierto campo a campo y anota cuántas pasan sin tocar.

## Medir de verdad

- **Acierto por campo**: el total y el NIF importan más que la dirección.
- **Porcentaje sin intervención**: facturas que pasan todas las validaciones.
- **Minutos de revisión por factura dudosa**.
- **Errores que se colaron**: muestreo mensual de las automáticas.

La confianza que da el modelo es una pista, no una garantía: un campo leído mal puede venir con puntuación alta. Por eso las reglas aritméticas pesan más.

## Ejemplo ficticio

400 facturas al mes, 6 minutos cada una a mano: 40 horas. Supuesto a comprobar en piloto: el 70 % pasa las validaciones y se revisa en 30 segundos; el resto, 4 minutos. Salen unas 10 horas. El ahorro teórico de 30 horas solo es real si ese tiempo se dedica a algo útil: mira la [calculadora de ahorro](/herramientas/calculadora-ahorro/).

## Conservación y privacidad

El artículo 19 del mismo reglamento obliga a conservar las facturas recibidas y las copias de las emitidas durante el plazo previsto en la Ley General Tributaria; el artículo 20 admite la conservación electrónica si garantiza autenticidad, integridad y legibilidad. Borrar el original porque ya hay datos extraídos es un error. Si las facturas contienen datos de personas físicas, el servicio de OCR es un encargado del tratamiento y necesita contrato.

## Cuándo no merece la pena

Con 30 facturas al mes de cinco proveedores, pedir a esos proveedores un formato estructurado o usar la captura de tu programa contable suele bastar.

Prueba la demostración de [facturas](/demos/01-facturas/), con documentos ficticios, o revisa [procesamiento documental](/servicios/procesamiento-documental/) y el departamento de [administración](/departamentos/administracion/).

## Cómo organizar las excepciones

El éxito se decide en la pantalla de revisión. Debe mostrar la imagen de la factura junto a los campos, resaltar solo lo dudoso y permitir corregir sin teclear todo de nuevo. Cada corrección debería quedar registrada: si el mismo proveedor falla siempre en el mismo campo, se arregla una vez y no cada mes.

Define también qué hacer con estos casos habituales:

- Factura rectificativa o abono: importes negativos y referencia a la original.
- Varios tipos de IVA en el mismo documento.
- Retenciones de IRPF, que cambian el total a pagar.
- Importes en divisa distinta del euro, que piden tipo de cambio y fecha.
- Un PDF con dos facturas dentro, o una factura en dos archivos.

Prueba cada uno antes de poner el proceso en marcha; son los que más horas cuestan cuando aparecen sin aviso.

## Implantación en paralelo

Durante el primer mes, el sistema propone y la persona contabiliza como siempre. Se comparan resultados a diario. Solo cuando el acierto en los campos críticos sea el acordado se deja de teclear, y aun así se mantiene un muestreo.

## Qué prueba hacer antes de elegir

Toma 100 facturas anonimizadas que representen tu mezcla real: proveedores habituales, fotos, escaneos torcidos, abonos y alguna en otro idioma. Para cada una, anota los valores correctos a mano (lo que se llama verdad de referencia). Pasa las herramientas candidatas por el mismo lote y compara campo a campo. Cuenta por separado total, NIF, fecha, número e IBAN.

Ejemplo ficticio: la herramienta A acierta 98 totales y 91 NIF de 100; la B, 95 y 97. Si tu problema es atribuir proveedores, B interesa más aunque acierte menos totales. Sin esa tabla, se elige por la demostración.

## Tolerancia de redondeo

Las reglas de cuadre fallan si exigen igualdad exacta. Define una tolerancia, por ejemplo 0,02 € por factura, y aplica el redondeo que use tu programa. Si muchas facturas quedan fuera por céntimos, revisa si se redondea por línea o sobre el total: es un fallo de la regla, no del OCR.

## Cuando el total no basta

Una factura puede cuadrar y estar mal. El importe puede ser correcto pero de otro proveedor, o repetido en una copia con distinto número. Por eso conviene cruzar con el pedido o albarán cuando existe, y vigilar la coincidencia de importe y fecha aunque el número difiera. Los pagos duplicados suelen entrar así.

## Corrección y aprendizaje

Cada corrección humana es un dato. Agrupa por proveedor y campo cada mes. Si un proveedor concentra la mitad de las correcciones, pregunta si puede enviar el PDF generado desde su programa en lugar de una foto. Reduce más errores que cambiar de herramienta. Para el resto del recorrido, hasta el registro y el pago, mira [automatizar facturas de proveedor](/recursos/automatizar-facturas/).

## Coste por documento

Además del precio del servicio, suma el almacenamiento, las horas de revisión y el mantenimiento. Con 400 facturas y 10 horas de revisión a 22 €, son 220 € de personal, más lo que cobre el servicio por documento. Compáralo con las 40 horas manuales del ejemplo, 880 €, antes de firmar un compromiso anual.

## Preguntas para el proveedor de la herramienta

Pregunta dónde procesa los documentos, cuánto los conserva, si los usa para entrenar, qué formatos de salida ofrece y cómo se exportan las correcciones. Si no puedes llevarte tus datos, el ahorro de hoy será un problema cuando cambies de proveedor. Confirma también si cobra por página o por documento, porque una factura de cuatro páginas puede contar como cuatro.

## Documentos que bajan el acierto

Manuscritos, sellos encima del importe, fotos torcidas y facturas de varias páginas con arrastres reducen el acierto. Ningún porcentaje publicado por un fabricante sustituye a la prueba con tus documentos.

> [!CTA]
> Trae una muestra anonimizada y medimos cuántas facturas pasarían sin tocar antes de construir nada. [Solicita un diagnóstico](/diagnostico/).

## Fuentes

- [RD 1619/2012, obligaciones de facturación (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2012-14696), consultado el 2026-12-28.
- [AEAT: calendario de la factura electrónica](https://sede.agenciatributaria.gob.es/Sede/iva/factura-electronica/calendario-implantacion.html), consultado el 2026-12-28.
- [Real Decreto 238/2026 (BOE)](https://www.boe.es/boe/dias/2026/03/31/pdfs/BOE-A-2026-7295.pdf), consultado el 2026-12-28.
- [Azure: idiomas de los modelos preentrenados](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/language-support/prebuilt), consultado el 2026-12-28.
- [Azure: modelo de facturas](https://learn.microsoft.com/en-us/azure/ai-services/document-intelligence/prebuilt/invoice), consultado el 2026-12-28.
