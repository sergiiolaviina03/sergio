---
titulo: Catálogo detallado de automatizaciones
subtitulo: 118 fichas en 10 departamentos, con flujo, límites y estimación
tipo: Catálogo
version: 1.0
fecha: 2026-12-28
clasificacion: Cliente
aviso: Cifras de coste, plazo y ahorro orientativas (HIPÓTESIS). Los ejemplos son ficticios; no hay casos de clientes.
---


# Cómo leer este catálogo

Cada ficha describe una automatización posible, no un producto cerrado. Antes de presupuestar se comprueba el proceso real, sus excepciones y el acceso a los sistemas.

Los precios son orientativos y sin IVA. Referencias actuales: diagnóstico 550 €, auditoría desde 1.700 €, piloto desde 1.900 €, proyecto desde 5.200 € y 65 €/h. Las licencias y consumos de terceros van aparte.

El ahorro bruto se calcula con las hipótesis de cada ficha. El payback descuenta el coste mensual de terceros, pero no el mantenimiento opcional ni el tiempo interno. Una hora liberada no es dinero si no se aprovecha.

> [!AVISO]
> Si riesgo = 5 o datos = 1, no se propone piloto sin un análisis específico, sea cual sea la puntuación.

## Índice NODA

Puntuación 0–100 de una oportunidad de automatización. Cada criterio se valora de 1 a 5. En los criterios inversos (complejidad, riesgo) un 5 significa mucha complejidad o riesgo y resta.

| Criterio | Peso | Escala |
|---|---|---|
| Frecuencia | 10 | 1 = anual · 5 = varias veces al día |
| Tiempo por ejecución | 10 | 1 = menos de 2 min · 5 = más de 1 h |
| Volumen mensual | 10 | 1 = menos de 20 · 5 = más de 1.000 |
| Errores actuales | 10 | 1 = casi nunca · 5 = muy frecuentes o caros |
| Estabilidad del proceso | 15 | 1 = cambia cada semana · 5 = reglas estables |
| Disponibilidad de datos | 10 | 1 = en papel o sin acceso · 5 = digital y con API |
| Retorno económico | 15 | 1 = recuperación > 24 meses · 5 = < 4 meses |
| Complejidad técnica (resta) | 10 | 1 = simple · 5 = muy compleja |
| Riesgo si falla (resta) | 10 | 1 = molestia · 5 = daño legal, económico o a personas |

| Puntuación | Prioridad | Acción |
|---|---|---|
| desde 70 | Prioridad alta | Candidato a piloto |
| desde 50 | Con condiciones | Simplificar o resolver dependencias primero |
| desde 0 | No todavía | No automatizar ahora |

# Índice de fichas

## Administración y finanzas: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| ADM-01 | Captura de facturas de proveedor con OCR | 60 | 2.400 € | 16,4 meses |
| ADM-02 | Detección de facturas duplicadas antes del pago | 66 | 1.900 € | 20,0 meses |
| ADM-03 | Conciliación bancaria asistida | 58 | 2.200 € | 15,1 meses |
| ADM-04 | Recordatorios de cobro escalonados | 58 | 1.900 € | 18,8 meses |
| ADM-05 | Registro de gastos y tickets desde el móvil | 60 | 1.900 € | 21,7 meses |
| ADM-06 | Circuito de aprobación de compras y pagos | 55 | 1.900 € | 12,9 meses |
| ADM-07 | Traspaso de pedidos y facturas al ERP | 58 | 5.300 € | 14,1 meses |
| ADM-08 | Emisión periódica de facturas de cuotas | 53 | 1.900 € | 15,2 meses |
| ADM-09 | Generación de remesas SEPA con control previo | 51 | 1.900 € | 22,6 meses |
| ADM-10 | Previsión de tesorería a 13 semanas | 50 | 2.200 € | 8,6 meses |
| ADM-11 | Recopilación mensual de documentación contable del cliente | 56 | 2.400 € | 10,1 meses |
| ADM-12 | Control de vencimientos de contratos y suscripciones | 53 | 1.900 € | 26,0 meses |
| ADM-13 | Cierre mensual guiado con lista de control | 49 | 1.900 € | 32,0 meses |
| ADM-14 | Cruce de albaranes, pedidos y facturas de compra | 49 | 5.300 € | 17,7 meses |
| ADM-15 | Preparación de datos para modelos fiscales | 54 | 4.000 € | 6,1 meses |
| ADM-16 | Alta y verificación de proveedores | 44 | 1.900 € | 28,2 meses |
| ADM-17 | Archivo automático y localización de documentos administrativos | 66 | 1.900 € | 11,5 meses |
| ADM-18 | Liquidación de comisiones comerciales | 53 | 2.400 € | 10,9 meses |

## Correo y comunicaciones: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| COR-01 | Clasificación y reparto del buzón compartido | 64 | 2.200 € | 8,4 meses |
| COR-02 | Borradores de respuesta para consultas repetidas | 59 | 2.400 € | 10,5 meses |
| COR-03 | Archivo de correos y adjuntos en el expediente | 50 | 2.500 € | 14,3 meses |
| COR-04 | Seguimiento de correos sin respuesta | 65 | 1.900 € | 21,4 meses |
| COR-05 | Comunicaciones segmentadas de servicio a clientes | 53 | 1.900 € | 17,0 meses |
| COR-06 | Extracción de pedidos recibidos por correo | 63 | 4.000 € | 9,7 meses |
| COR-07 | Registro de notificaciones y plazos administrativos | 50 | 3.200 € | 20,6 meses |
| COR-08 | Resumen diario de mensajes pendientes para dirección | 51 | 1.900 € | 16,0 meses |
| COR-09 | Gestión de citas y reservas solicitadas por correo | 51 | 2.400 € | 13,7 meses |

## Atención al cliente: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| ATC-01 | Registro único de incidencias desde cualquier canal | 66 | 2.100 € | 11,7 meses |
| ATC-02 | Priorización y escalado por plazos de servicio | 63 | 1.900 € | 16,9 meses |
| ATC-03 | Asistente web de preguntas frecuentes con derivación | 59 | 4.000 € | 11,5 meses |
| ATC-04 | Consulta automática del estado de pedidos y envíos | 69 | 1.900 € | 7,2 meses |
| ATC-05 | Gestión de devoluciones y cambios | 59 | 2.400 € | 11,5 meses |
| ATC-06 | Encuestas de satisfacción con alerta de casos negativos | 69 | 1.900 € | 23,5 meses |
| ATC-07 | Transcripción y resumen de llamadas en la ficha | 49 | 3.200 € | 14,6 meses |
| ATC-08 | Recordatorio y confirmación de citas | 69 | 1.900 € | 15,4 meses |
| ATC-09 | Base de conocimiento alimentada por casos resueltos | 54 | 3.200 € | 12,8 meses |
| ATC-10 | Acuse de recibo y expectativas de respuesta | 69 | 1.900 € | 18,6 meses |
| ATC-11 | Gestión de reclamaciones formales con expediente | 48 | 2.400 € | 13,5 meses |

## Ventas: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| VEN-01 | Captura de contactos web al CRM sin duplicados | 69 | 1.900 € | 15,2 meses |
| VEN-02 | Deduplicación y saneado del CRM | 53 | 1.900 € | 10,7 meses |
| VEN-03 | Generación de presupuestos desde tarifa y plantilla | 61 | 2.400 € | 5,2 meses |
| VEN-04 | Seguimiento de presupuestos enviados | 63 | 1.900 € | 16,6 meses |
| VEN-05 | Puntuación de oportunidades por reglas transparentes | 54 | 1.900 € | 13,9 meses |
| VEN-06 | Actas y próximos pasos de reuniones comerciales | 55 | 1.900 € | 9,2 meses |
| VEN-07 | Avisos de renovación y venta recurrente | 61 | 1.900 € | 11,0 meses |
| VEN-08 | Fichas de cliente antes de la visita | 61 | 3.200 € | 10,1 meses |
| VEN-09 | Reactivación de clientes inactivos con revisión | 44 | 1.900 € | 17,9 meses |
| VEN-10 | Alta de cliente y expediente al ganar una venta | 58 | 1.900 € | 13,5 meses |
| VEN-11 | Respuesta a solicitudes de portales inmobiliarios | 64 | 2.400 € | 8,0 meses |
| VEN-12 | Cruce de demandas y ofertas de inmuebles o vehículos | 55 | 2.200 € | 8,3 meses |
| VEN-13 | Cuadro comercial semanal automático | 64 | 1.900 € | 10,4 meses |

## Marketing: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| MKT-01 | Calendario y programación de publicaciones | 64 | 1.900 € | 9,6 meses |
| MKT-02 | Informe de campañas con datos de varias plataformas | 66 | 2.800 € | 3,5 meses |
| MKT-03 | Secuencias de correo según interés declarado | 53 | 1.900 € | 20,4 meses |
| MKT-04 | Borradores de contenido a partir de material propio | 50 | 1.900 € | 9,2 meses |
| MKT-05 | Vigilancia y respuesta a reseñas | 48 | 1.900 € | 31,8 meses |
| MKT-06 | Sincronización de audiencias y bajas entre herramientas | 55 | 2.400 € | 22,5 meses |
| MKT-07 | Alertas de fallos en web y formularios | 71 | 1.900 € | 22,4 meses |
| MKT-08 | Inscripciones y asistencia a eventos o jornadas | 53 | 1.900 € | 13,3 meses |
| MKT-09 | Actualización de catálogo en web y marketplaces | 55 | 5.200 € | 9,8 meses |
| MKT-10 | Seguimiento de menciones y novedades del sector | 54 | 1.900 € | 12,1 meses |

## Recursos humanos: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| RRH-01 | Alta de personas empleadas con lista de acogida | 49 | 1.900 € | 29,2 meses |
| RRH-02 | Baja de empleados y retirada de accesos | 46 | 1.900 € | 44,9 meses |
| RRH-03 | Solicitud y aprobación de vacaciones y permisos | 64 | 1.900 € | 20,5 meses |
| RRH-04 | Control y consolidación del registro de jornada | 55 | 1.900 € | 12,8 meses |
| RRH-05 | Entrega de nóminas y documentos con acceso individual | 50 | 1.900 € | 43,8 meses |
| RRH-06 | Organización de candidaturas sin filtrado automático | 50 | 1.900 € | 15,9 meses |
| RRH-07 | Coordinación de entrevistas | 58 | 1.900 € | 13,9 meses |
| RRH-08 | Vencimientos de formación, certificados y reconocimientos | 55 | 1.900 € | 30,9 meses |
| RRH-09 | Consultas frecuentes de la plantilla con fuente citada | 53 | 4.000 € | 20,2 meses |
| RRH-10 | Preparación de incidencias para la nómina | 44 | 2.400 € | 15,6 meses |

## Operaciones: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| OPE-01 | Control de stock con alertas de reposición | 54 | 2.400 € | 12,9 meses |
| OPE-02 | Partes de trabajo digitales desde el móvil | 70 | 2.800 € | 6,3 meses |
| OPE-03 | Planificación asistida de rutas y visitas | 51 | 5.300 € | 18,7 meses |
| OPE-04 | Mantenimiento preventivo programado | 55 | 2.400 € | 20,8 meses |
| OPE-05 | Recepción de mercancía con comprobación contra pedido | 61 | 3.200 € | 10,9 meses |
| OPE-06 | Trazabilidad de lotes y caducidades | 46 | 3.200 € | 28,6 meses |
| OPE-07 | Seguimiento de obra con parte diario y fotos | 63 | 2.200 € | 8,1 meses |
| OPE-08 | Asignación y aviso de órdenes de servicio | 59 | 2.400 € | 8,9 meses |
| OPE-09 | Control documental de calidad y no conformidades | 55 | 2.400 € | 15,0 meses |
| OPE-10 | Reservas y sincronización de disponibilidad | 58 | 5.200 € | 19,7 meses |
| OPE-11 | Escandallos y coste de platos o productos | 53 | 1.900 € | 9,4 meses |
| OPE-12 | Seguimiento de envíos y prueba de entrega | 61 | 2.400 € | 11,3 meses |
| OPE-13 | Convocatorias, actas y acuerdos de comunidades | 45 | 2.800 € | 13,3 meses |

## Excel y datos: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| DAT-01 | Consolidación de hojas de varias sedes o personas | 66 | 1.900 € | 9,7 meses |
| DAT-02 | Limpieza y normalización de bases de datos | 56 | 1.900 € | 7,7 meses |
| DAT-03 | Informe periódico de dirección desde varias fuentes | 56 | 3.200 € | 7,0 meses |
| DAT-04 | Importación validada de ficheros de terceros | 56 | 2.200 € | 13,1 meses |
| DAT-05 | Alertas de anomalías en ventas y costes | 51 | 2.400 € | 22,1 meses |
| DAT-06 | Generación masiva de documentos personalizados | 63 | 1.900 € | 9,4 meses |
| DAT-07 | Copias de seguridad verificadas de datos operativos | 59 | 1.900 € | 21,6 meses |
| DAT-08 | Cuadre de caja y cobros por canal | 65 | 1.900 € | 16,7 meses |
| DAT-09 | Conversión de PDF tabulares a datos | 58 | 1.900 € | 8,2 meses |
| DAT-10 | Comparación de presupuestos de proveedores | 55 | 1.900 € | 7,2 meses |
| DAT-11 | Panel de rentabilidad por cliente o proyecto | 59 | 2.400 € | 7,9 meses |

## Inteligencia artificial aplicada: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| IAA-01 | Asistente sobre documentación interna con citas (RAG) | 55 | 5.300 € | 8,4 meses |
| IAA-02 | Agente acotado para preparar expedientes | 44 | 6.800 € | 14,5 meses |
| IAA-03 | Lectura de imágenes de daños o estado con revisión | 43 | 4.000 € | 15,9 meses |
| IAA-04 | Revisión asistida de contratos contra una lista propia | 40 | 4.000 € | 16,7 meses |
| IAA-05 | Extracción de datos de formularios manuscritos | 53 | 4.000 € | 18,6 meses |
| IAA-06 | Traducción de comunicaciones y fichas con glosario | 55 | 1.900 € | 7,5 meses |
| IAA-07 | Análisis de comentarios y motivos de contacto | 46 | 2.200 € | 13,9 meses |
| IAA-08 | Respuestas a pliegos y ofertas desde una biblioteca propia | 36 | 5.200 € | 10,8 meses |
| IAA-09 | Clasificación de documentos recibidos en lote | 49 | 2.800 € | 17,7 meses |
| IAA-10 | Evaluación continua y control de coste de funciones de IA | 49 | 2.400 € | 12,4 meses |
| IAA-11 | Asistente de redacción de informes técnicos por voz | 59 | 2.400 € | 5,3 meses |
| IAA-12 | Sugerencia de cuenta contable para revisión | 51 | 3.200 € | 23,2 meses |

## Integraciones y RPA: resumen

| ID | Automatización | NODA | Desde | Payback |
|---|---|---|---|---|
| INT-01 | Integración entre tienda en línea y programa de gestión | 55 | 5.300 € | 12,8 meses |
| INT-02 | Robot para una aplicación sin API (RPA) | 51 | 5.200 € | 13,5 meses |
| INT-03 | Recepción fiable de webhooks con reintentos | 58 | 2.400 € | 20,5 meses |
| INT-04 | Vigilancia y alertas de automatizaciones en marcha | 65 | 1.900 € | 8,7 meses |
| INT-05 | Sincronización de contactos entre CRM, correo y facturación | 58 | 1.900 € | 14,2 meses |
| INT-06 | Firma electrónica y archivo del documento firmado | 59 | 1.900 € | 11,3 meses |
| INT-07 | Migración de datos a un nuevo sistema con verificación | 45 | 5.300 € | 4,3 meses |
| INT-08 | Gestión centralizada de usuarios y permisos entre herramientas | 39 | 5.200 € | 38,4 meses |
| INT-09 | Publicación de datos internos mediante API propia segura | 50 | 6.000 € | 11,7 meses |
| INT-10 | Flujos de aprobación y alerta sobre Microsoft 365 o Google Workspace | 63 | 1.900 € | 13,9 meses |
| INT-11 | Recogida programada de ficheros y descargas de portales autorizados | 54 | 2.200 € | 17,6 meses |

# Administración y finanzas

Facturas, cobros, conciliación, gastos, aprobaciones y traspaso al programa de gestión.

## ADM-01 · Captura de facturas de proveedor con OCR

**Índice NODA 60** (Con condiciones) · Complejidad media · Plazo 12 a 20 días laborables

**Problema.** Las facturas llegan en PDF, foto o papel y alguien teclea proveedor, importes e IVA una a una.

**Hoy, a mano.** Se abre cada archivo, se copian CIF, número, fecha, base y cuota en el programa contable y se guarda el PDF en una carpeta.

**Automatizado.** El sistema recoge el documento, extrae los campos, comprueba la aritmética y deja el asiento propuesto para revisar.

```flujo
inicio: Factura en buzón o carpeta
paso: Extraer campos con OCR
ok: Cuadrar base, IVA, retención y total
humano: Revisar campos de baja confianza
paso: Crear borrador en el programa contable
fin: Documento archivado y enlazado
```

**Decide una persona.** Administración revisa los campos dudosos y contabiliza; nada se contabiliza en firme sin su aceptación.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Motor OCR (Tesseract o servicio de extracción); n8n; Programa contable con importación o API | Muestra de 50 facturas reales variadas; Buzón o carpeta única de entrada; Vía de importación en el programa contable |

| Entradas | Salidas |
|---|---|
| PDF nativo o escaneado; Fotografía del móvil; Maestro de proveedores | Borrador de asiento; PDF renombrado y archivado; Lista de documentos pendientes de revisión |

### Controles y límites

**Validaciones**

- CIF con dígito de control correcto
- Base más IVA menos retención igual al total con margen de 1 céntimo
- Fecha dentro del ejercicio abierto
- Proveedor existente en el maestro

**Excepciones**

- Factura con varios tipos de IVA mezclados
- Foto cortada o ilegible
- Proveedor nuevo sin ficha
- Factura rectificativa con importes negativos

**Riesgos**

- Un importe mal leído acaba en un pago erróneo
- Datos bancarios de proveedores almacenados en un servicio externo sin contrato de encargo

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 4.800 € |
| Terceros al mes | 15 a 60 € |
| Hipótesis | 220 operaciones/mes; 5,0 min a mano y 1,5 min con revisión; 20 €/h |
| Ahorro estimado | 12,8 h/mes; 257 €/mes brutos |
| Payback (con terceros) | 16,4 meses |

**Indicadores:** Porcentaje de facturas sin correcciones; Días desde recepción hasta registro; Errores detectados en el cierre.

**Ampliaciones posibles:** Cruce con albaranes y pedidos; Lectura de líneas de detalle para control de precios.

**Sectores:** Todos. **Tecnologías:** OCR, Python, n8n, API. **Demostración:** 01-facturas.

> [!EJEMPLO]
> EJEMPLO FICTICIO: Suministros Alcor envía una factura con dos tipos de IVA; el sistema lee ambos, detecta que la suma difiere en 0,30 € y la manda a revisión con la línea señalada.

## ADM-02 · Detección de facturas duplicadas antes del pago

**Índice NODA 66** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** La misma factura entra por correo y por papel, o con el número escrito de otra forma, y se paga dos veces.

**Hoy, a mano.** Alguien confía en la memoria o busca por importe en el listado antes de preparar la remesa.

**Automatizado.** Cada factura nueva se compara con el histórico por proveedor, número normalizado, importe y fecha, y se bloquea la sospechosa.

```flujo
inicio: Nueva factura registrada
paso: Normalizar número y CIF
paso: Comparar con histórico de 24 meses
humano: Decidir sobre la coincidencia
fin: Factura liberada o anulada
```

**Decide una persona.** Quien prepara los pagos confirma si es duplicado o una factura legítima y deja el motivo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Exportación del programa contable; Hoja de revisión compartida | Histórico de facturas exportable; Identificador fiscal fiable en cada proveedor |

| Entradas | Salidas |
|---|---|
| Facturas registradas; Histórico de pagos | Alertas de posible duplicado con grado de coincidencia; Registro de decisiones tomadas |

### Controles y límites

**Validaciones**

- Coincidencia exacta por CIF y número sin guiones ni ceros iniciales
- Mismo importe en ventana de 10 días
- Exclusión de cuotas periódicas declaradas

**Excepciones**

- Cuotas mensuales idénticas de alquiler o software
- Abono seguido de refacturación
- Proveedor con series reiniciadas cada año

**Riesgos**

- Retener una factura buena y devolver el recibo
- Dar por segura una revisión que no cubre pagos por tarjeta

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.900 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 300 operaciones/mes; 1,5 min a mano y 0,2 min con revisión; 20 €/h |
| Ahorro estimado | 6,5 h/mes; 130 €/mes brutos |
| Payback (con terceros) | 20,0 meses |

**Indicadores:** Duplicados evitados y su importe; Proporción de alertas que resultan falsas; Facturas revisadas antes de remesa.

**Ampliaciones posibles:** Control de cambios de IBAN; Aviso de saltos en la numeración.

**Sectores:** Todos. **Tecnologías:** Python, Excel, API. **Demostración:** 05-duplicados.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «F-2026/0042» y «2026-42» del mismo CIF y 1.210,00 € se marcan como la misma factura y la segunda queda fuera de la remesa.

## ADM-03 · Conciliación bancaria asistida

**Índice NODA 58** (Con condiciones) · Complejidad media · Plazo 10 a 18 días laborables

**Problema.** Casar movimientos del banco con facturas consume horas cada mes y los descuadres aparecen tarde.

**Hoy, a mano.** Se imprime el extracto y se va tachando línea a línea contra el listado de facturas pendientes.

**Automatizado.** Las reglas casan cargos y abonos por importe, referencia y contraparte; solo quedan los casos sin pareja clara.

```flujo
inicio: Extracto Norma 43 o CSV
paso: Aplicar reglas de emparejamiento
paso: Proponer parejas con puntuación
humano: Resolver movimientos sin pareja
ok: Comprobar saldo final
fin: Conciliación cerrada con informe
```

**Decide una persona.** Contabilidad decide las parejas dudosas y aprueba el cierre del periodo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python o Power Query; Fichero bancario Norma 43; Programa contable | Descarga periódica del extracto; Referencias de factura accesibles |

| Entradas | Salidas |
|---|---|
| Extracto bancario; Facturas pendientes de cobro y pago | Movimientos conciliados; Lista de partidas abiertas; Fichero de punteo para contabilidad |

### Controles y límites

**Validaciones**

- Saldo inicial más movimientos igual a saldo final
- Un movimiento solo puede casarse una vez
- Tolerancia de comisiones declarada por cuenta

**Excepciones**

- Un cobro que agrupa varias facturas
- Transferencias sin concepto útil
- Devoluciones de recibos con gastos

**Riesgos**

- Casar por error dos importes iguales de clientes distintos
- Perder movimientos por un fichero incompleto

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.200 € |
| Terceros al mes | 0 a 25 € |
| Hipótesis | 450 operaciones/mes; 2,0 min a mano y 0,5 min con revisión; 20 €/h |
| Ahorro estimado | 11,2 h/mes; 225 €/mes brutos |
| Payback (con terceros) | 15,1 meses |

**Indicadores:** Porcentaje casado sin intervención; Días para cerrar el mes; Partidas abiertas con más de 30 días.

**Ampliaciones posibles:** Descarga automática vía agregador bancario autorizado; Aviso de cargos no previstos.

**Sectores:** Todos. **Tecnologías:** Python, Excel, Power Query. **Demostración:** 09-conciliacion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un ingreso de 2.420 € con concepto «fras 118 y 121» se propone contra las dos facturas cuya suma coincide exactamente.

## ADM-04 · Recordatorios de cobro escalonados

**Índice NODA 58** (Con condiciones) · Complejidad baja · Plazo 7 a 14 días laborables

**Problema.** Las facturas vencidas se reclaman cuando alguien se acuerda y con tono distinto cada vez.

**Hoy, a mano.** Cada dos semanas se filtra el listado de pendientes y se escriben correos sueltos a cada cliente.

**Automatizado.** Según los días de retraso se prepara el recordatorio adecuado, con factura adjunta, y se detiene al registrar el cobro.

```flujo
inicio: Factura llega a vencimiento
ok: Confirmar que sigue sin cobrar
paso: Preparar mensaje según tramo de retraso
humano: Autorizar envíos de tramo firme
paso: Enviar y anotar en la ficha
fin: Secuencia detenida al cobrar
```

**Decide una persona.** Administración autoriza el tono firme y cualquier paso hacia reclamación formal.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| n8n o Make; Correo corporativo; Programa de facturación | Vencimientos fiables en el sistema; Cobros registrados al menos dos veces por semana; Textos de reclamación aprobados |

| Entradas | Salidas |
|---|---|
| Cartera de cobros; Plantillas por tramo; Lista de clientes excluidos | Correos enviados con copia archivada; Historial de reclamaciones por cliente; Alerta de deuda antigua |

### Controles y límites

**Validaciones**

- Saldo pendiente comprobado justo antes de enviar
- Cliente sin incidencia abierta sobre esa factura
- Máximo un aviso por cliente y semana

**Excepciones**

- Factura discutida por el cliente
- Pago aplazado acordado verbalmente
- Cliente estratégico que requiere llamada

**Riesgos**

- Reclamar algo ya pagado y dañar la relación
- Incluir deuda de un cliente en el correo de otro

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 9 a 35 € |
| Hipótesis | 80 operaciones/mes; 7,0 min a mano y 1,0 min con revisión; 20 €/h |
| Ahorro estimado | 8,0 h/mes; 160 €/mes brutos |
| Payback (con terceros) | 18,8 meses |

**Indicadores:** Plazo medio de cobro; Importe vencido a más de 60 días; Respuestas recibidas tras cada tramo.

**Ampliaciones posibles:** Enlace de pago en el recordatorio; Previsión de tesorería según comportamiento de cobro.

**Sectores:** Todos. **Tecnologías:** Make, n8n, Power Automate, API. **Demostración:** 10-tareas-admin.

> [!EJEMPLO]
> EJEMPLO FICTICIO: a los 7 días Talleres Río recibe un aviso amable; a los 30, el borrador firme queda esperando el visto bueno de Marta.

## ADM-05 · Registro de gastos y tickets desde el móvil

**Índice NODA 60** (Con condiciones) · Complejidad baja · Plazo 8 a 15 días laborables

**Problema.** Los tickets llegan arrugados a final de mes, faltan justificantes y el reembolso se retrasa.

**Hoy, a mano.** Cada empleado rellena una hoja, grapa tickets y administración vuelve a teclearlos.

**Automatizado.** Se fotografía el ticket, se proponen importe, fecha y categoría y queda la nota de gasto lista para aprobar.

```flujo
inicio: Foto del ticket
paso: Leer comercio, fecha e importe
ok: Contrastar con política de gastos
humano: Aprobación del responsable
fin: Nota lista para reembolso
```

**Decide una persona.** El responsable aprueba o rechaza con motivo; el sistema solo señala lo que se sale de la política.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Apps o formulario móvil; Power Automate; Hoja de gastos o módulo del ERP | Política de gastos escrita; Lista de proyectos o centros de coste |

| Entradas | Salidas |
|---|---|
| Foto del justificante; Motivo y proyecto indicados por el empleado | Nota de gasto mensual por persona; Justificantes archivados |

### Controles y límites

**Validaciones**

- Importe dentro del límite de su categoría
- Ticket no presentado antes
- Fecha no anterior a 60 días

**Excepciones**

- Ticket de aparcamiento sin CIF
- Gasto compartido entre varios
- Pago en moneda extranjera

**Riesgos**

- Aceptar como deducible un justificante que no lo es
- Fotografías con datos personales ajenos al gasto

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 5 a 45 € |
| Hipótesis | 120 operaciones/mes; 6,0 min a mano y 2,0 min con revisión; 19 €/h |
| Ahorro estimado | 8,0 h/mes; 152 €/mes brutos |
| Payback (con terceros) | 21,7 meses |

**Indicadores:** Días hasta el reembolso; Gastos devueltos por falta de datos; Gasto fuera de política.

**Ampliaciones posibles:** Kilometraje calculado por ruta; Importación de extractos de tarjeta de empresa.

**Sectores:** Todos. **Tecnologías:** OCR, Power Automate, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: Luis sube una comida de 48 € con límite de 30 €; la nota sigue su curso pero marcada para que su jefa decida.

## ADM-06 · Circuito de aprobación de compras y pagos

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Las aprobaciones viajan por mensajes sueltos y nadie puede demostrar quién autorizó qué.

**Hoy, a mano.** Se reenvía el presupuesto por correo o WhatsApp y se espera un «vale» que luego no aparece.

**Automatizado.** La solicitud sigue una matriz de importes, avisa al aprobador, recuerda plazos y guarda la decisión con fecha.

```flujo
inicio: Solicitud de compra
paso: Determinar aprobador por importe y área
humano: Aprobar, rechazar o pedir datos
ok: Verificar presupuesto disponible
paso: Comunicar resultado
fin: Orden registrada con rastro
```

**Decide una persona.** La aprobación es siempre de una persona autorizada; el flujo solo la enruta y la documenta.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Automate; Microsoft Teams o correo; Lista o base de datos de solicitudes | Matriz de autorizaciones acordada; Sustitutos designados para ausencias |

| Entradas | Salidas |
|---|---|
| Importe, proveedor y motivo; Presupuesto adjunto | Decisión fechada; Orden de compra; Historial consultable |

### Controles y límites

**Validaciones**

- Solicitante distinto del aprobador
- Importe coincidente con el adjunto
- No fraccionar pedidos del mismo proveedor en 7 días

**Excepciones**

- Compra urgente fuera de horario
- Aprobador de vacaciones
- Cambio de importe tras la aprobación

**Riesgos**

- Aprobar desde un enlace reenviado a quien no tiene permiso
- Que el circuito se esquive por lento

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 60 operaciones/mes; 15,0 min a mano y 4,0 min con revisión; 24 €/h |
| Ahorro estimado | 11,0 h/mes; 264 €/mes brutos |
| Payback (con terceros) | 12,9 meses |

**Indicadores:** Horas hasta decisión; Compras sin solicitud previa; Solicitudes devueltas.

**Ampliaciones posibles:** Control presupuestario por proyecto; Firma electrónica del pedido.

**Sectores:** Todos. **Tecnologías:** Power Automate, n8n, API. **Demostración:** 14-aprobaciones.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una compra de 1.850 € pasa del jefe de taller a gerencia porque supera su límite de 1.000 €.

## ADM-07 · Traspaso de pedidos y facturas al ERP

**Índice NODA 58** (Con condiciones) · Complejidad alta · Plazo 20 a 40 días laborables

**Problema.** Los mismos datos se escriben en la tienda, en el Excel y otra vez en el ERP, con diferencias entre ellos.

**Hoy, a mano.** Administración abre cada pedido y lo vuelve a dar de alta línea a línea en el programa de gestión.

**Automatizado.** Un conector valida cliente y artículos y crea el documento en el ERP, con cola de errores visible.

```flujo
inicio: Pedido confirmado en origen
ok: Validar cliente, referencias e impuestos
paso: Crear documento en ERP por API
humano: Corregir rechazos de la cola
fin: Número de ERP devuelto al origen
```

**Decide una persona.** Administración resuelve los rechazos y decide el alta de clientes o artículos nuevos.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| API del ERP; n8n; Tabla de correspondencia de referencias | ERP con API o importación soportada; Catálogo de referencias unificado; Entorno de pruebas del ERP |

| Entradas | Salidas |
|---|---|
| Pedidos de tienda o correo; Maestro de clientes y artículos | Pedido o factura en el ERP; Cola de errores con causa |

### Controles y límites

**Validaciones**

- Suma de líneas igual al total del origen
- Clave única por pedido para no duplicar en reintentos
- Régimen de IVA coherente con el país del cliente

**Excepciones**

- Artículo sin equivalencia
- Cliente con dos fichas
- Caída del ERP durante el envío

**Riesgos**

- Documentos duplicados por reintento mal diseñado
- Cambios de versión del ERP que rompan el conector

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.300 a 12.000 € |
| Terceros al mes | 20 a 90 € |
| Hipótesis | 400 operaciones/mes; 6,0 min a mano y 1,0 min con revisión; 20 €/h |
| Ahorro estimado | 33,3 h/mes; 667 €/mes brutos |
| Payback (con terceros) | 14,1 meses |

**Indicadores:** Pedidos traspasados sin intervención; Tiempo hasta disponibilidad en ERP; Errores por causa.

**Ampliaciones posibles:** Sincronización de stock de vuelta a la tienda; Facturación automática de envíos entregados.

**Sectores:** Comercio electrónico, Distribuidores y mayoristas, Industria y talleres de fabricación, Comercios y tiendas físicas, Constructoras y empresas de reformas. **Tecnologías:** API, n8n, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el pedido web 5531 trae una referencia descatalogada; queda en cola con el aviso y el resto del día entra solo.

## ADM-08 · Emisión periódica de facturas de cuotas

**Índice NODA 53** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Cada primero de mes se generan a mano las mismas cuotas y siempre se escapa un alta o una baja.

**Hoy, a mano.** Se duplica la factura del mes anterior cliente por cliente y se corrigen excepciones de memoria.

**Automatizado.** Las cuotas se emiten desde una tabla de contratos con altas, bajas y prorrateos, tras una revisión de totales.

```flujo
inicio: Fecha de facturación
paso: Leer contratos vigentes
paso: Calcular prorrateos y conceptos variables
humano: Revisar resumen antes de emitir
paso: Emitir en el programa de facturación
fin: Facturas enviadas y registradas
```

**Decide una persona.** Una persona revisa el resumen de variaciones y lanza la emisión.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Programa de facturación con API; Tabla de contratos; Correo corporativo | Contratos con importe, fecha de alta y de baja; Programa de facturación que cumpla la normativa de registro aplicable |

| Entradas | Salidas |
|---|---|
| Tabla de contratos; Consumos o extras del mes | Facturas numeradas; Remesa de adeudos propuesta; Resumen de variaciones respecto al mes anterior |

### Controles y límites

**Validaciones**

- Número de facturas igual a contratos activos
- Variación por cliente superior al 20 % señalada
- Numeración correlativa sin huecos

**Excepciones**

- Baja comunicada a mitad de mes
- Descuento temporal que caduca
- Cliente que cambia de sociedad

**Riesgos**

- Emitir en lote un precio equivocado
- Numeración afectada al repetir un proceso a medias

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 150 operaciones/mes; 5,0 min a mano y 0,7 min con revisión; 20 €/h |
| Ahorro estimado | 10,8 h/mes; 215 €/mes brutos |
| Payback (con terceros) | 15,2 meses |

**Indicadores:** Facturas rectificadas por mes; Horas de cierre de cuotas; Contratos sin facturar detectados.

**Ampliaciones posibles:** Actualización anual por índice pactado; Portal de descarga para clientes.

**Sectores:** Academias y centros de formación, Empresas de mantenimiento e instalaciones, Administradores de fincas, Gestorías administrativas, Agencias de marketing y comunicación, Centros educativos. **Tecnologías:** API, Python, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una academia emite 140 cuotas y el resumen destaca 6 cambios: 4 altas, 1 baja y 1 beca.

## ADM-09 · Generación de remesas SEPA con control previo

**Índice NODA 51** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** Preparar el fichero de domiciliaciones a mano provoca cargos a bajas, IBAN erróneos y devoluciones.

**Hoy, a mano.** Se copian IBAN e importes en la aplicación del banco o en una hoja que luego se convierte.

**Automatizado.** Se construye el fichero XML SEPA desde los recibos aprobados, validando IBAN y mandatos.

```flujo
inicio: Recibos del periodo
ok: Validar IBAN y mandato firmado
paso: Componer fichero XML
humano: Aprobar importe y número de adeudos
fin: Fichero listo para subir al banco
```

**Decide una persona.** Gerencia aprueba los totales y sube el fichero al banco con sus credenciales; el sistema no las guarda.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Programa de facturación; Banca electrónica | Mandatos firmados y localizables; Identificador de acreedor del banco |

| Entradas | Salidas |
|---|---|
| Recibos pendientes; Maestro de cuentas y mandatos | Fichero pain.008; Listado de recibos excluidos con motivo |

### Controles y límites

**Validaciones**

- Dígitos de control del IBAN correctos
- Fecha de cargo con la antelación exigida por el banco
- Ningún recibo incluido en remesa anterior

**Excepciones**

- Mandato caducado o inexistente
- Cuenta cerrada tras devolución
- Importe cero por compensación

**Riesgos**

- Fichero con cuentas bancarias expuesto en una carpeta compartida
- Cargar dos veces un mismo periodo

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.000 € |
| Terceros al mes | 0 a 10 € |
| Hipótesis | 200 operaciones/mes; 2,0 min a mano y 0,3 min con revisión; 20 €/h |
| Ahorro estimado | 5,7 h/mes; 113 €/mes brutos |
| Payback (con terceros) | 22,6 meses |

**Indicadores:** Tasa de devoluciones; Recibos excluidos por datos; Tiempo de preparación.

**Ampliaciones posibles:** Tratamiento de devoluciones del banco; Aviso previo de cargo al cliente.

**Sectores:** Academias y centros de formación, Centros educativos, Administradores de fincas, Empresas de mantenimiento e instalaciones, Gestorías administrativas, Clínicas dentales. **Tecnologías:** Python, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: de 212 recibos, tres quedan fuera por IBAN mal escrito antes de que el banco los rechace.

## ADM-10 · Previsión de tesorería a 13 semanas

**Índice NODA 50** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** La falta de caja se descubre la semana en que toca pagar nóminas o impuestos.

**Hoy, a mano.** Gerencia suma de cabeza saldos, cobros esperados y pagos en una hoja que envejece enseguida.

**Automatizado.** Cobros, pagos, nóminas e impuestos previstos se consolidan por semana con escenarios y alertas de saldo mínimo.

```flujo
inicio: Actualización semanal
paso: Leer saldos, facturas y compromisos
paso: Proyectar 13 semanas
humano: Ajustar fechas probables de cobro
ok: Contrastar con la semana real anterior
fin: Cuadro con alerta de saldo mínimo
```

**Decide una persona.** Dirección valida supuestos y decide aplazamientos o financiación.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Query; Excel; Exportaciones contables y bancarias | Facturas con vencimiento; Calendario de pagos recurrentes e impuestos |

| Entradas | Salidas |
|---|---|
| Saldos bancarios; Cartera de cobros y pagos; Gastos fijos | Previsión semanal; Semanas en riesgo señaladas; Desviación respecto a lo previsto |

### Controles y límites

**Validaciones**

- Saldo de partida igual al extracto del día
- Sin facturas contadas dos veces entre previsión y real
- Impuestos incluidos en su mes de liquidación

**Excepciones**

- Cliente que paga siempre con 20 días de retraso
- Inversión puntual no contabilizada
- Póliza de crédito con límite variable

**Riesgos**

- Decidir con una previsión construida sobre vencimientos irreales
- Acceso amplio a información financiera sensible

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.800 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 6 operaciones/mes; 180,0 min a mano y 30,0 min con revisión; 28 €/h |
| Ahorro estimado | 15,0 h/mes; 420 €/mes brutos |
| Payback (con terceros) | 8,6 meses |

**Indicadores:** Error medio de la previsión a 4 semanas; Semanas de anticipación ante tensión de caja.

**Ampliaciones posibles:** Escenarios de contratación o compra; Aviso automático de desviaciones.

**Sectores:** Todos. **Tecnologías:** Excel, Power Query, Python. **Demostración:** 12-informe-direccion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la semana 7 aparece por debajo de 8.000 € porque coinciden IVA trimestral y un proveedor grande.

## ADM-11 · Recopilación mensual de documentación contable del cliente

**Índice NODA 56** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** El despacho persigue a cada cliente por facturas y extractos y el trimestre se cierra con prisas.

**Hoy, a mano.** Se envían correos uno a uno, se apunta en una hoja quién ha contestado y se vuelve a insistir.

**Automatizado.** Cada cliente recibe su lista de pendientes, sube los documentos a su carpeta y el equipo ve el estado en un panel.

```flujo
inicio: Apertura del periodo
paso: Generar lista de documentos por cliente
paso: Enviar enlace de subida y recordatorios
ok: Comprobar formato y periodo de cada archivo
humano: Dar por completo el expediente
fin: Documentación lista para contabilizar
```

**Decide una persona.** El asesor confirma que el expediente está completo y contacta a quien no responde.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario con subida segura; n8n; Gestor documental o carpetas por cliente | Lista de obligaciones por cliente; Espacio de almacenamiento con permisos individuales |

| Entradas | Salidas |
|---|---|
| Ficha del cliente; Archivos subidos | Carpeta ordenada por periodo; Panel de pendientes; Historial de avisos |

### Controles y límites

**Validaciones**

- Archivo legible y no vacío
- Fecha del documento dentro del trimestre
- Extractos que cubren el periodo completo

**Excepciones**

- Cliente que envía todo por WhatsApp
- Documento de otro periodo
- Cuenta bancaria nueva no declarada

**Riesgos**

- Enlace de subida compartido que permita ver documentos ajenos
- Conservar archivos más tiempo del acordado

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 10 a 50 € |
| Hipótesis | 90 operaciones/mes; 18,0 min a mano y 5,0 min con revisión; 21 €/h |
| Ahorro estimado | 19,5 h/mes; 410 €/mes brutos |
| Payback (con terceros) | 10,1 meses |

**Indicadores:** Clientes completos antes del día 10; Recordatorios por cliente; Horas de persecución por trimestre.

**Ampliaciones posibles:** Lectura automática de lo subido; Aviso al cliente de su modelo presentado.

**Sectores:** Gestorías administrativas, Asesorías fiscales y laborales, Despachos de abogados y otros despachos. **Tecnologías:** Make, n8n, API. **Demostración:** 11-formularios.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el día 8, el panel muestra 61 de 90 expedientes completos y a quién le falta solo un extracto.

## ADM-12 · Control de vencimientos de contratos y suscripciones

**Índice NODA 53** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Renovaciones tácitas, seguros y licencias se pagan un año más porque nadie vigila el preaviso.

**Hoy, a mano.** Los contratos están en carpetas y alguien confía en una nota en su calendario.

**Automatizado.** Un registro único avisa con antelación al responsable de cada contrato para renovar, negociar o cancelar.

```flujo
inicio: Contrato registrado
paso: Calcular fecha límite de preaviso
paso: Avisar a 90, 45 y 15 días
humano: Decidir renovar o cancelar
fin: Decisión anotada y fecha siguiente
```

**Decide una persona.** El responsable toma la decisión y redacta o firma la comunicación al proveedor.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Lista de SharePoint o hoja compartida; Power Automate; Calendario | Inventario inicial de contratos; Responsable asignado a cada uno |

| Entradas | Salidas |
|---|---|
| Fechas, importes y cláusulas de preaviso | Avisos al responsable; Cuadro de compromisos anuales |

### Controles y límites

**Validaciones**

- Fecha de preaviso anterior a la de renovación
- Contrato sin responsable señalado
- Importe anual informado

**Excepciones**

- Cláusula de revisión de precio con otra fecha
- Contrato verbal sin documento
- Responsable que deja la empresa

**Riesgos**

- Fechas mal transcritas que den falsa seguridad
- Avisos ignorados por exceso de notificaciones

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.700 € |
| Terceros al mes | 0 a 15 € |
| Hipótesis | 15 operaciones/mes; 20,0 min a mano y 4,0 min con revisión; 24 €/h |
| Ahorro estimado | 4,0 h/mes; 96 €/mes brutos |
| Payback (con terceros) | 26,0 meses |

**Indicadores:** Renovaciones no deseadas; Contratos sin responsable; Ahorro negociado anotado.

**Ampliaciones posibles:** Extracción de fechas desde el PDF con revisión; Comparación con ofertas alternativas.

**Sectores:** Todos. **Tecnologías:** Power Automate, Make, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: a 45 días del preaviso del renting de la impresora, Ana pide dos ofertas antes de decidir.

## ADM-13 · Cierre mensual guiado con lista de control

**Índice NODA 49** (No todavía) · Complejidad baja · Plazo 8 a 14 días laborables

**Problema.** El cierre depende de la memoria de una persona y los pasos se repiten o se olvidan.

**Hoy, a mano.** Cada mes se improvisa la secuencia y se pregunta por chat quién ha hecho qué.

**Automatizado.** Las tareas del cierre se crean solas con responsable, dependencias y evidencia, y se ve el avance.

```flujo
inicio: Último día del periodo
paso: Crear tareas con dependencias
paso: Adjuntar comprobaciones automáticas de saldos
humano: Validar cada bloque
fin: Periodo cerrado con evidencias
```

**Decide una persona.** Cada responsable firma su bloque y dirección financiera aprueba el cierre.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Planner o gestor de tareas; Power Automate; Exportaciones contables | Lista de pasos del cierre escrita; Responsables y plazos |

| Entradas | Salidas |
|---|---|
| Calendario de cierre; Balances y extractos | Tablero de avance; Carpeta de evidencias; Duración registrada por paso |

### Controles y límites

**Validaciones**

- Ninguna tarea dependiente antes de cerrar la anterior
- Cuentas puente a cero
- Bancos conciliados antes de dar por cerrado

**Excepciones**

- Factura relevante que llega tarde
- Responsable de baja en pleno cierre
- Ajuste pedido por el asesor externo

**Riesgos**

- Marcar pasos sin haberlos hecho
- Exceso de burocracia en una empresa pequeña

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 30 operaciones/mes; 12,0 min a mano y 4,0 min con revisión; 24 €/h |
| Ahorro estimado | 4,0 h/mes; 96 €/mes brutos |
| Payback (con terceros) | 32,0 meses |

**Indicadores:** Días hábiles de cierre; Ajustes posteriores al cierre; Tareas fuera de plazo.

**Ampliaciones posibles:** Informe de gestión al cerrar; Plantilla para cierre anual.

**Sectores:** Todos. **Tecnologías:** Power Automate, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el cierre queda bloqueado en «bancos» porque una cuenta tiene 2 movimientos sin casar.

## ADM-14 · Cruce de albaranes, pedidos y facturas de compra

**Índice NODA 49** (No todavía) · Complejidad alta · Plazo 20 a 35 días laborables

**Problema.** Se pagan facturas con precios o cantidades distintos de lo pedido y recibido.

**Hoy, a mano.** Compras busca los albaranes en papel y compara línea a línea cuando hay tiempo.

**Automatizado.** Se cruzan las tres fuentes y solo se revisan las líneas con diferencia de cantidad o precio.

```flujo
inicio: Factura de compra recibida
paso: Localizar pedido y albaranes
ok: Comparar cantidades y precios por línea
humano: Reclamar o aceptar la diferencia
fin: Factura liberada para pago
```

**Decide una persona.** Compras decide si reclama al proveedor o acepta el cambio de precio.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| OCR de líneas; Python; ERP o programa de compras | Pedidos registrados con precio; Albaranes digitalizados con número |

| Entradas | Salidas |
|---|---|
| Factura; Albaranes; Pedido | Informe de diferencias; Factura validada; Reclamación preparada |

### Controles y límites

**Validaciones**

- Todo albarán facturado existe y está firmado
- Precio unitario dentro de la tolerancia pactada
- Cantidad facturada no superior a la recibida

**Excepciones**

- Entregas parciales en varios días
- Unidades distintas entre pedido y factura
- Portes añadidos no previstos

**Riesgos**

- Lectura errónea de líneas que genere reclamaciones infundadas
- Tolerancias demasiado amplias

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.300 a 11.300 € |
| Terceros al mes | 20 a 80 € |
| Hipótesis | 260 operaciones/mes; 8,0 min a mano y 2,0 min con revisión; 20 €/h |
| Ahorro estimado | 26,0 h/mes; 520 €/mes brutos |
| Payback (con terceros) | 17,7 meses |

**Indicadores:** Importe de diferencias detectadas; Facturas retenidas; Tiempo hasta validar.

**Ampliaciones posibles:** Histórico de precios por proveedor; Alerta de subidas no comunicadas.

**Sectores:** Distribuidores y mayoristas, Industria y talleres de fabricación, Constructoras y empresas de reformas, Restaurantes y hostelería, Hoteles y alojamientos, Talleres mecánicos, Comercios y tiendas físicas. **Tecnologías:** OCR, Python, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el aceite facturado a 6,10 € frente a 5,75 € pedidos aparece antes de pagar.

## ADM-15 · Preparación de datos para modelos fiscales

**Índice NODA 54** (Con condiciones) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** Antes de cada liquidación se rehacen sumas y cuadres a mano desde varios libros.

**Hoy, a mano.** Se exportan libros registro, se filtran en Excel y se buscan descuadres factura a factura.

**Automatizado.** Los libros se consolidan, se comprueban y se entrega una hoja de cuadre por cliente con las incidencias.

```flujo
inicio: Exportación de libros registro
paso: Consolidar por tipo y periodo
ok: Cuadrar con cuentas de IVA y retenciones
humano: Revisión técnica del asesor
fin: Hoja de cuadre archivada
```

**Decide una persona.** El asesor revisa, decide el criterio fiscal y presenta; la automatización no presenta modelos.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Query; Excel; Programa contable del despacho | Exportación homogénea de libros; Criterios de cuadre definidos por el despacho |

| Entradas | Salidas |
|---|---|
| Libro de emitidas y recibidas; Saldos contables | Resumen por casilla orientativo; Lista de incidencias |

### Controles y límites

**Validaciones**

- Cuota recalculada frente a la registrada
- NIF informado en cada línea
- Diferencia libro-contabilidad a cero o justificada

**Excepciones**

- Régimen especial del cliente
- Factura de periodo anterior
- Operaciones intracomunitarias

**Riesgos**

- Confiar en el resumen sin criterio profesional
- Cambios normativos no incorporados a las reglas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 7.500 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 120 operaciones/mes; 30,0 min a mano y 10,0 min con revisión; 24 €/h |
| Ahorro estimado | 40,0 h/mes; 960 €/mes brutos |
| Payback (con terceros) | 6,1 meses |

**Indicadores:** Incidencias detectadas antes de presentar; Declaraciones complementarias; Horas por cliente y trimestre.

**Ampliaciones posibles:** Detección de requerimientos en notificaciones; Comparativa con el trimestre anterior.

**Sectores:** Gestorías administrativas, Asesorías fiscales y laborales. **Tecnologías:** Python, Excel, Power Query.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un cliente muestra 84,00 € de diferencia por una factura con cuota registrada en la cuenta equivocada.

## ADM-16 · Alta y verificación de proveedores

**Índice NODA 44** (No todavía) · Complejidad baja · Plazo 7 a 15 días laborables

**Problema.** Los proveedores se dan de alta con datos incompletos y los cambios de IBAN llegan por correo sin comprobar.

**Hoy, a mano.** Alguien copia los datos de un email en la ficha y confía en que sean correctos.

**Automatizado.** El proveedor completa un formulario, se validan los datos y todo cambio bancario exige verificación por un segundo canal.

```flujo
inicio: Solicitud de alta o cambio
paso: Recoger datos y certificados
ok: Validar NIF, IBAN y documentos
humano: Confirmar cambio bancario por teléfono conocido
fin: Ficha activada con rastro
```

**Decide una persona.** Una persona distinta de quien paga confirma cada cambio de cuenta.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario seguro; Make; Maestro de proveedores | Política de doble verificación; Teléfonos de contacto ya contrastados |

| Entradas | Salidas |
|---|---|
| Datos fiscales y bancarios; Certificados | Ficha de proveedor; Recordatorio de certificados que caducan |

### Controles y límites

**Validaciones**

- NIF válido y sin ficha previa
- IBAN con control correcto y titular coincidente declarado
- Certificados en vigor

**Excepciones**

- Intento de suplantación con correo parecido
- Proveedor extranjero sin NIF español
- Autónomo que cambia a sociedad

**Riesgos**

- Fraude por cambio de IBAN aceptado sin comprobar
- Exposición de datos bancarios en el formulario

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 9 a 30 € |
| Hipótesis | 25 operaciones/mes; 20,0 min a mano y 6,0 min con revisión; 21 €/h |
| Ahorro estimado | 5,8 h/mes; 122 €/mes brutos |
| Payback (con terceros) | 28,2 meses |

**Indicadores:** Fichas incompletas; Cambios bancarios verificados; Certificados caducados en activo.

**Ampliaciones posibles:** Homologación con criterios propios; Portal de proveedor.

**Sectores:** Constructoras y empresas de reformas, Industria y talleres de fabricación, Distribuidores y mayoristas, Hoteles y alojamientos, Administradores de fincas, Consultoras y servicios profesionales. **Tecnologías:** Make, API, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: llega un «nuevo IBAN» desde un dominio con una letra cambiada; la llamada de control lo descarta.

## ADM-17 · Archivo automático y localización de documentos administrativos

**Índice NODA 66** (Con condiciones) · Complejidad baja · Plazo 7 a 15 días laborables

**Problema.** Encontrar un justificante obliga a buscar en correos, escritorios y carpetas con nombres arbitrarios.

**Hoy, a mano.** Cada persona guarda y nombra los archivos a su manera.

**Automatizado.** Los documentos se renombran con una convención, se clasifican por tipo y periodo y quedan localizables.

```flujo
inicio: Documento nuevo en buzón de archivo
paso: Identificar tipo, tercero y fecha
paso: Renombrar y mover
humano: Clasificar los no reconocidos
fin: Índice actualizado
```

**Decide una persona.** Administración clasifica lo dudoso y revisa la estructura cada trimestre.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Automate o script Python; SharePoint, Drive o servidor propio | Árbol de carpetas y convención de nombres acordados; Permisos por departamento |

| Entradas | Salidas |
|---|---|
| Archivos PDF, imagen y ofimática | Archivo renombrado en su carpeta; Índice consultable |

### Controles y límites

**Validaciones**

- Nombre sin caracteres problemáticos
- No sobrescribir un archivo existente
- Permisos heredados de la carpeta destino

**Excepciones**

- Documento que pertenece a dos expedientes
- Escaneado con varias facturas juntas
- Archivo protegido con contraseña

**Riesgos**

- Archivar un documento sensible en una carpeta visible para todos
- Borrar sin querer originales al mover

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.800 € |
| Terceros al mes | 0 a 15 € |
| Hipótesis | 500 operaciones/mes; 2,0 min a mano y 0,3 min con revisión; 18 €/h |
| Ahorro estimado | 14,2 h/mes; 255 €/mes brutos |
| Payback (con terceros) | 11,5 meses |

**Indicadores:** Documentos sin clasificar; Tiempo de búsqueda declarado por el equipo.

**Ampliaciones posibles:** Plazos de conservación y borrado; Búsqueda por texto completo.

**Sectores:** Todos. **Tecnologías:** Power Automate, Python, OCR. **Demostración:** 10-tareas-admin.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «escaneo001.pdf» pasa a «2026-11_Ferreteria-Sol_FAC-893.pdf» en la carpeta de compras de noviembre.

## ADM-18 · Liquidación de comisiones comerciales

**Índice NODA 53** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** El cálculo de comisiones en hojas heredadas genera discusiones y correcciones cada mes.

**Hoy, a mano.** Se cruzan ventas, cobros y tramos a mano y cada comercial revisa su parte con desconfianza.

**Automatizado.** Las reglas versionadas calculan la liquidación desde ventas cobradas y muestran el detalle por operación.

```flujo
inicio: Cierre de ventas y cobros
paso: Aplicar reglas de comisión vigentes
ok: Cuadrar base con facturación cobrada
humano: Aprobar ajustes y reclamaciones
fin: Liquidación por comercial
```

**Decide una persona.** Dirección comercial aprueba la liquidación y resuelve reclamaciones; no se altera ningún pago sin firma.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Excel; CRM o ERP | Reglas de comisión escritas y firmadas; Ventas y cobros identificados por comercial |

| Entradas | Salidas |
|---|---|
| Operaciones cerradas; Cobros; Tabla de tramos | Detalle por persona; Resumen para nómina |

### Controles y límites

**Validaciones**

- Ninguna operación comisionada dos veces
- Anulaciones descontadas
- Versión de regla según fecha de venta

**Excepciones**

- Venta compartida entre dos
- Cambio de tramo a mitad de mes
- Devolución posterior al pago

**Riesgos**

- Error sistemático que afecte a todas las nóminas
- Visibilidad de importes de otros comerciales

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 0 a 15 € |
| Hipótesis | 180 operaciones/mes; 6,0 min a mano y 1,0 min con revisión; 24 €/h |
| Ahorro estimado | 15,0 h/mes; 360 €/mes brutos |
| Payback (con terceros) | 10,9 meses |

**Indicadores:** Reclamaciones por liquidación; Días hasta entregar el detalle.

**Ampliaciones posibles:** Simulador para el comercial; Integración con nómina.

**Sectores:** Concesionarios y compraventa de vehículos, Corredurías y agencias de seguros, Inmobiliarias, Distribuidores y mayoristas, Consultoras y servicios profesionales, Empresas de selección de personal. **Tecnologías:** Python, Excel, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la anulación de una póliza de octubre aparece como línea negativa identificada en la liquidación de noviembre.

# Correo y comunicaciones

Clasificar, enrutar, archivar y dar seguimiento al correo sin perder el control de lo que se envía.

## COR-01 · Clasificación y reparto del buzón compartido

**Índice NODA 64** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** El buzón «info@» mezcla pedidos, quejas, facturas y publicidad, y varios responden lo mismo o nadie responde.

**Hoy, a mano.** Alguien lo revisa a ratos y reenvía cada mensaje a quien cree que corresponde.

**Automatizado.** Cada correo se etiqueta por tipo y urgencia, se asigna a un responsable y queda visible su estado.

```flujo
inicio: Correo entrante
paso: Clasificar por reglas y modelo
ok: Comprobar remitente y adjuntos
humano: Reasignar si la etiqueta es dudosa
paso: Asignar responsable y plazo
fin: Hilo con estado visible
```

**Decide una persona.** El coordinador corrige etiquetas dudosas; las respuestas las escribe o aprueba una persona.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Microsoft Graph o Gmail API; n8n; Modelo de lenguaje con política de no entrenamiento | Buzón compartido único; Categorías y responsables definidos; 200 correos históricos para calibrar |

| Entradas | Salidas |
|---|---|
| Asunto, cuerpo, remitente y adjuntos | Etiqueta y asignación; Cola de dudosos; Resumen diario de pendientes |

### Controles y límites

**Validaciones**

- Confianza mínima para asignar sin revisión
- Un hilo tiene un solo responsable
- Adjuntos ejecutables apartados

**Excepciones**

- Correo con dos asuntos a la vez
- Respuesta en un idioma no previsto
- Texto que intenta dar órdenes al modelo

**Riesgos**

- Queja urgente clasificada como publicidad
- Inyección de instrucciones desde el cuerpo del mensaje

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.500 € |
| Terceros al mes | 10 a 50 € |
| Hipótesis | 900 operaciones/mes; 2,0 min a mano y 0,5 min con revisión; 19 €/h |
| Ahorro estimado | 22,5 h/mes; 428 €/mes brutos |
| Payback (con terceros) | 8,4 meses |

**Indicadores:** Tiempo hasta primera respuesta; Correos reasignados; Mensajes sin responsable a las 24 h.

**Ampliaciones posibles:** Borradores de respuesta; Alta automática de incidencias.

**Sectores:** Todos. **Tecnologías:** IA (LLM), n8n, Power Automate, API. **Demostración:** 02-correos.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «No me ha llegado el pedido y ya lo he pagado» entra como queja urgente y va a logística, no a contabilidad.

## COR-02 · Borradores de respuesta para consultas repetidas

**Índice NODA 59** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Se redacta veinte veces la misma respuesta sobre horarios, plazos o documentación.

**Hoy, a mano.** Se busca un correo antiguo, se copia y se adapta, a veces con datos caducados.

**Automatizado.** Se prepara un borrador a partir de respuestas aprobadas, citando la fuente, para revisar y enviar.

```flujo
inicio: Consulta reconocida
paso: Buscar contenido aprobado
paso: Redactar borrador con datos del caso
humano: Revisar, ajustar y enviar
fin: Respuesta archivada en el hilo
```

**Decide una persona.** El agente revisa y envía; puede descartar el borrador y contestar a su manera.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Base de respuestas aprobadas; Cliente de correo | Respuestas modelo revisadas y fechadas; Persona propietaria de cada tema |

| Entradas | Salidas |
|---|---|
| Correo del cliente; Fichas de respuesta | Borrador en la carpeta del agente; Temas sin ficha detectados |

### Controles y límites

**Validaciones**

- Ningún borrador sale sin clic humano
- Cada dato de plazo o precio procede de una ficha vigente
- Nombre del destinatario coincide con el del hilo

**Excepciones**

- Consulta fuera de las fichas
- Cliente enfadado que requiere llamada
- Petición que implica un compromiso económico

**Riesgos**

- Enviar información desactualizada con apariencia correcta
- Aprobar borradores sin leerlos

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 4.800 € |
| Terceros al mes | 15 a 60 € |
| Hipótesis | 300 operaciones/mes; 6,0 min a mano y 2,0 min con revisión; 19 €/h |
| Ahorro estimado | 20,0 h/mes; 380 €/mes brutos |
| Payback (con terceros) | 10,5 meses |

**Indicadores:** Borradores enviados sin cambios; Minutos por respuesta; Fichas caducadas.

**Ampliaciones posibles:** Versiones en inglés o catalán con revisión; Sugerencia de fichas nuevas.

**Sectores:** Todos. **Tecnologías:** IA (LLM), RAG, Power Automate. **Demostración:** 02-correos.

> [!EJEMPLO]
> EJEMPLO FICTICIO: ante «¿qué documentos llevo a la matrícula?», el borrador cita la ficha de secretaría actualizada en septiembre.

## COR-03 · Archivo de correos y adjuntos en el expediente

**Índice NODA 50** (Con condiciones) · Complejidad media · Plazo 10 a 22 días laborables

**Problema.** La documentación de cada asunto queda dispersa en bandejas personales.

**Hoy, a mano.** Cada profesional arrastra, cuando se acuerda, correos y adjuntos a la carpeta del expediente.

**Automatizado.** El correo se vincula al expediente por referencia o remitente y se guarda con sus adjuntos.

```flujo
inicio: Correo enviado o recibido
paso: Identificar referencia de expediente
ok: Comprobar permisos del expediente
humano: Asignar los no identificados
fin: Copia y adjuntos en el expediente
```

**Decide una persona.** El responsable del expediente confirma asignaciones dudosas y qué es confidencial.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Microsoft Graph; SharePoint o gestor documental; Power Automate | Referencia única por expediente; Política sobre correo personal y confidencial |

| Entradas | Salidas |
|---|---|
| Mensajes y adjuntos; Lista de expedientes abiertos | Expediente completo y ordenado; Lista de correos sin asignar |

### Controles y límites

**Validaciones**

- Remitente relacionado con las partes del expediente
- Sin duplicar el mismo mensaje
- Asunto marcado como privado excluido

**Excepciones**

- Cliente con varios asuntos abiertos
- Adjunto cifrado
- Correo que menciona a un tercero ajeno

**Riesgos**

- Archivar información protegida en un expediente equivocado
- Acceso de personal no autorizado

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.500 a 5.300 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 600 operaciones/mes; 1,5 min a mano y 0,3 min con revisión; 24 €/h |
| Ahorro estimado | 12,0 h/mes; 288 €/mes brutos |
| Payback (con terceros) | 14,3 meses |

**Indicadores:** Correos asignados sin intervención; Incidencias de documento no encontrado.

**Ampliaciones posibles:** Cronología automática del asunto; Aviso de plazos mencionados.

**Sectores:** Despachos de abogados y otros despachos, Gestorías administrativas, Asesorías fiscales y laborales, Corredurías y agencias de seguros, Constructoras y empresas de reformas, Inmobiliarias. **Tecnologías:** Power Automate, API, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el correo con «EXP-2026-117» en el asunto se guarda con su escritura adjunta en ese expediente.

## COR-04 · Seguimiento de correos sin respuesta

**Índice NODA 65** (Con condiciones) · Complejidad baja · Plazo 4 a 8 días laborables

**Problema.** Propuestas y peticiones de documentación se quedan sin contestar y nadie insiste.

**Hoy, a mano.** Se marcan con una bandera que acaba perdiéndose entre otras.

**Automatizado.** Si no hay respuesta en el plazo fijado, se avisa al remitente interno y se le propone el recordatorio.

```flujo
inicio: Correo marcado para seguimiento
paso: Vigilar respuestas en el hilo
ok: Confirmar que no hubo contestación por otro canal
humano: Decidir insistir, llamar o cerrar
fin: Seguimiento cerrado
```

**Decide una persona.** El remitente decide si envía el recordatorio.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Automate o Zapier; Correo corporativo | Criterio de plazos por tipo de envío; Costumbre de marcar o categorizar |

| Entradas | Salidas |
|---|---|
| Correos enviados marcados | Aviso interno con borrador; Cuadro de seguimientos vivos |

### Controles y límites

**Validaciones**

- Respuestas automáticas de ausencia no cuentan como contestación
- Un solo recordatorio activo por hilo

**Excepciones**

- Respuesta desde otra dirección
- Contacto que pide no ser insistido
- Asunto resuelto por teléfono

**Riesgos**

- Insistir a quien ya respondió
- Parecer un envío masivo

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.500 € |
| Terceros al mes | 9 a 25 € |
| Hipótesis | 120 operaciones/mes; 4,0 min a mano y 1,0 min con revisión; 20 €/h |
| Ahorro estimado | 6,0 h/mes; 120 €/mes brutos |
| Payback (con terceros) | 21,4 meses |

**Indicadores:** Envíos con respuesta; Días hasta cierre del seguimiento.

**Ampliaciones posibles:** Plazos distintos por cliente; Resumen semanal por persona.

**Sectores:** Todos. **Tecnologías:** Power Automate, Make, Zapier.

> [!EJEMPLO]
> EJEMPLO FICTICIO: cinco días después de pedir el DNI a un comprador, la agente recibe el aviso con el texto preparado.

## COR-05 · Comunicaciones segmentadas de servicio a clientes

**Índice NODA 53** (Con condiciones) · Complejidad baja · Plazo 6 a 14 días laborables

**Problema.** Avisos de cambios, cortes o plazos se envían con copia oculta desde listas desactualizadas.

**Hoy, a mano.** Se juntan direcciones de varias hojas, se pegan en el correo y se cruzan los dedos.

**Automatizado.** Se envían avisos personalizados al segmento correcto desde la base única, con registro de entrega.

```flujo
inicio: Aviso redactado
paso: Seleccionar segmento por criterios
ok: Excluir bajas y direcciones erróneas
humano: Aprobar texto y destinatarios
paso: Enviar por lotes
fin: Informe de entregas y rebotes
```

**Decide una persona.** El responsable aprueba cada envío masivo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Plataforma de envío transaccional; Base de contactos; Make | Base de contactos con finalidad y base jurídica anotadas; Dominio con SPF y DKIM configurados |

| Entradas | Salidas |
|---|---|
| Texto del aviso; Criterios de segmento | Envíos individuales; Lista de rebotes a corregir |

### Controles y límites

**Validaciones**

- Ningún destinatario visible para otros
- Recuento del segmento dentro de lo esperado
- Campos de personalización sin vacíos

**Excepciones**

- Dos tutores del mismo alumno
- Vecino que pide solo correo postal
- Cuota de envío del proveedor alcanzada

**Riesgos**

- Enviar datos de un grupo a otro
- Usar contactos de servicio para publicidad sin base

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 16 operaciones/mes; 45,0 min a mano y 10,0 min con revisión; 20 €/h |
| Ahorro estimado | 9,3 h/mes; 187 €/mes brutos |
| Payback (con terceros) | 17,0 meses |

**Indicadores:** Tasa de rebote; Llamadas posteriores pidiendo la misma información.

**Ampliaciones posibles:** SMS para avisos urgentes; Confirmación de lectura voluntaria.

**Sectores:** Academias y centros de formación, Centros educativos, Administradores de fincas, Clínicas y centros sanitarios, Gestorías administrativas, Hoteles y alojamientos. **Tecnologías:** Make, API, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el corte de agua llega solo a los 34 propietarios del portal B, sin copia visible.

## COR-06 · Extracción de pedidos recibidos por correo

**Índice NODA 63** (Con condiciones) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** Los clientes piden en texto libre o con hojas adjuntas y alguien lo transcribe.

**Hoy, a mano.** Se lee el correo, se buscan las referencias y se teclea el pedido.

**Automatizado.** Se propone el pedido estructurado con referencias casadas y se confirma antes de grabarlo.

```flujo
inicio: Correo de pedido
paso: Extraer líneas, cantidades y fecha
paso: Casar con referencias del catálogo
humano: Confirmar líneas ambiguas
paso: Grabar pedido
fin: Acuse de recibo al cliente
```

**Decide una persona.** Ventas confirma cantidades atípicas y referencias no casadas antes de grabar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Catálogo de artículos; API del programa de gestión | Catálogo con sinónimos habituales; Clientes identificables por dirección |

| Entradas | Salidas |
|---|---|
| Cuerpo del correo y adjuntos; Catálogo y tarifas | Pedido en borrador; Acuse con líneas interpretadas |

### Controles y límites

**Validaciones**

- Cantidad dentro del rango habitual del cliente
- Referencia activa y con precio
- Fecha de entrega en día hábil

**Excepciones**

- «Lo de siempre» sin detalle
- Pedido modificado en una respuesta posterior
- Unidad confundida entre cajas y unidades

**Riesgos**

- Servir un pedido mal interpretado
- Aceptar pedidos de una dirección suplantada

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 9.000 € |
| Terceros al mes | 15 a 70 € |
| Hipótesis | 500 operaciones/mes; 6,0 min a mano y 1,5 min con revisión; 19 €/h |
| Ahorro estimado | 37,5 h/mes; 712 €/mes brutos |
| Payback (con terceros) | 9,7 meses |

**Indicadores:** Líneas casadas a la primera; Devoluciones por error de pedido; Minutos por pedido.

**Ampliaciones posibles:** Pedidos por mensajería; Sugerencia de reposición.

**Sectores:** Distribuidores y mayoristas, Industria y talleres de fabricación, Comercios y tiendas físicas, Restaurantes y hostelería, Transporte de mercancías y viajeros, Logística y almacenaje. **Tecnologías:** IA (LLM), OCR, API. **Demostración:** 02-correos.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «mándame 20 de la caja mediana el jueves» se propone como CAJ-M, 20 cajas, con aviso porque suele pedir 2.

## COR-07 · Registro de notificaciones y plazos administrativos

**Índice NODA 50** (Con condiciones) · VETO: requiere análisis específico antes de un piloto · Complejidad media · Plazo 12 a 25 días laborables

**Problema.** Los avisos de sedes electrónicas y juzgados llegan por varios canales y un plazo perdido es grave.

**Hoy, a mano.** Alguien entra cada día a revisar buzones y anota los plazos en una agenda.

**Automatizado.** Los avisos recibidos se registran con cliente y fecha límite propuesta, y se escalan si nadie los atiende.

```flujo
inicio: Aviso de notificación
paso: Registrar organismo, cliente y fecha de puesta a disposición
humano: Profesional confirma el plazo
paso: Avisar en escalones
fin: Plazo cerrado con justificante
```

**Decide una persona.** El profesional calcula o confirma cada plazo; la herramienta solo recuerda y escala.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Correo de avisos; Agenda compartida; Power Automate | Revisión jurídica de cómo se calculan los plazos; Responsable y sustituto por cliente |

| Entradas | Salidas |
|---|---|
| Correos de aviso; Documento descargado por persona autorizada | Registro de plazos; Alertas escaladas |

### Controles y límites

**Validaciones**

- Ningún aviso sin responsable
- Fecha límite introducida por un profesional
- Contraste diario con la sede por quien tenga acceso

**Excepciones**

- Aviso que no llega al correo
- Plazo en días hábiles con festivo local
- Cliente sin apoderamiento

**Riesgos**

- Confiar en que si no hay correo no hay notificación
- Custodia de certificados digitales

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 6.800 € |
| Terceros al mes | 5 a 30 € |
| Hipótesis | 150 operaciones/mes; 6,0 min a mano y 2,0 min con revisión; 26 €/h |
| Ahorro estimado | 10,0 h/mes; 260 €/mes brutos |
| Payback (con terceros) | 20,6 meses |

**Indicadores:** Plazos atendidos en el último día; Avisos sin responsable.

**Ampliaciones posibles:** Descarga asistida con certificado custodiado; Informe por cliente.

**Sectores:** Gestorías administrativas, Asesorías fiscales y laborales, Despachos de abogados y otros despachos, Administradores de fincas. **Tecnologías:** Python, RPA, Power Automate.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un requerimiento queda registrado el lunes; al no confirmarse en 24 h, el aviso sube al socio.

## COR-08 · Resumen diario de mensajes pendientes para dirección

**Índice NODA 51** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** Gerencia recibe decenas de hilos en copia y no distingue lo que requiere su decisión.

**Hoy, a mano.** Lee en diagonal por la noche y se le escapan peticiones.

**Automatizado.** Un resumen matinal separa lo que pide decisión, lo informativo y lo vencido, con enlace a cada hilo.

```flujo
inicio: Hora programada
paso: Reunir hilos del día anterior
paso: Resumir y marcar peticiones de decisión
humano: Revisar y actuar en el original
fin: Lista de decisiones pendientes
```

**Decide una persona.** La persona lee el original antes de decidir; el resumen no responde a nadie.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; API de correo; n8n | Acuerdo sobre buzones incluidos; Contrato de encargo con el proveedor del modelo |

| Entradas | Salidas |
|---|---|
| Hilos de correo seleccionados | Resumen con enlaces; Lista de decisiones abiertas |

### Controles y límites

**Validaciones**

- Cada punto enlaza a su mensaje
- Hilos confidenciales excluidos por etiqueta
- Recuento de hilos procesados mostrado

**Excepciones**

- Ironía o negativa mal interpretada
- Decisión pedida dentro de un adjunto
- Hilo larguísimo con cambios de tema

**Riesgos**

- Omitir un asunto crítico y dar sensación de control
- Enviar contenido sensible a un servicio externo

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 15 a 45 € |
| Hipótesis | 22 operaciones/mes; 25,0 min a mano y 10,0 min con revisión; 35 €/h |
| Ahorro estimado | 5,5 h/mes; 192 €/mes brutos |
| Payback (con terceros) | 16,0 meses |

**Indicadores:** Decisiones atrasadas; Minutos diarios de lectura.

**Ampliaciones posibles:** Inclusión de mensajería de equipo; Resumen semanal por proyecto.

**Sectores:** Todos. **Tecnologías:** IA (LLM), n8n. **Demostración:** 12-informe-direccion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: de 70 correos, el resumen muestra 4 que piden aprobación y 1 con plazo hoy.

## COR-09 · Gestión de citas y reservas solicitadas por correo

**Índice NODA 51** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Cuadrar una cita exige varios mensajes de ida y vuelta.

**Hoy, a mano.** Se consulta la agenda, se proponen huecos por correo y se apunta al confirmar.

**Automatizado.** Se detecta la petición, se ofrecen huecos reales y la cita se crea al confirmar el cliente.

```flujo
inicio: Petición de cita
paso: Identificar servicio y preferencia
paso: Ofrecer huecos libres
humano: Atender casos especiales
ok: Comprobar que el hueco sigue libre
fin: Cita creada y confirmada
```

**Decide una persona.** Recepción atiende urgencias, cambios complejos y cualquier dato sensible.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| API de la agenda; Make; Modelo de lenguaje | Agenda digital única; Duración por tipo de servicio |

| Entradas | Salidas |
|---|---|
| Correo de solicitud; Disponibilidad | Propuesta de huecos; Cita en agenda; Confirmación |

### Controles y límites

**Validaciones**

- Sin solapes de profesional o recurso
- Antelación mínima respetada
- Datos mínimos sin historial clínico en el correo

**Excepciones**

- Urgencia descrita en el mensaje
- Cita para un menor
- Cliente que propone una hora fuera de horario

**Riesgos**

- Tratar información de salud por un canal inadecuado
- Doble reserva si la agenda no se sincroniza

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 12 a 50 € |
| Hipótesis | 260 operaciones/mes; 5,0 min a mano y 1,0 min con revisión; 18 €/h |
| Ahorro estimado | 17,3 h/mes; 312 €/mes brutos |
| Payback (con terceros) | 13,7 meses |

**Indicadores:** Mensajes por cita; Ausencias; Citas creadas fuera de horario.

**Ampliaciones posibles:** Recordatorio previo; Lista de espera para huecos anulados.

**Sectores:** Clínicas y centros sanitarios, Clínicas dentales, Talleres mecánicos, Concesionarios y compraventa de vehículos, Academias y centros de formación, Restaurantes y hostelería. **Tecnologías:** IA (LLM), API, Make.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «¿hay hueco el viernes por la tarde para la revisión?» recibe dos huecos y la cita se crea al responder «el de las 17:30».

# Atención al cliente

Registrar, priorizar y responder consultas con derivación clara a una persona.

## ATC-01 · Registro único de incidencias desde cualquier canal

**Índice NODA 66** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Las incidencias llegan por teléfono, correo y mensajería y se pierden entre canales.

**Hoy, a mano.** Quien atiende apunta en un papel o responde sin dejar constancia.

**Automatizado.** Todos los canales crean un caso numerado con cliente, motivo, prioridad y responsable.

```flujo
inicio: Aviso por cualquier canal
paso: Crear caso y buscar al cliente
ok: Detectar caso abierto igual
humano: Completar y confirmar prioridad
paso: Enviar número de seguimiento
fin: Caso en cola con plazo
```

**Decide una persona.** El agente fija la prioridad final y es dueño de la respuesta.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Sistema de tickets o tabla compartida; Formulario interno; Make o n8n | Catálogo de motivos; Prioridades con plazos; Disciplina de registrar las llamadas |

| Entradas | Salidas |
|---|---|
| Correos, formularios y notas de llamada | Caso numerado; Acuse al cliente; Panel de casos abiertos |

### Controles y límites

**Validaciones**

- Cliente identificado o marcado como anónimo
- Motivo dentro del catálogo
- Un aviso repetido se une al caso existente

**Excepciones**

- Cliente que escribe desde un correo personal
- Incidencia que afecta a muchos a la vez
- Aviso que en realidad es una venta

**Riesgos**

- Dar por registrado lo que se habló sin anotar
- Acumular datos personales innecesarios en las notas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.100 a 4.500 € |
| Terceros al mes | 10 a 60 € |
| Hipótesis | 250 operaciones/mes; 6,0 min a mano y 2,0 min con revisión; 19 €/h |
| Ahorro estimado | 16,7 h/mes; 317 €/mes brutos |
| Payback (con terceros) | 11,7 meses |

**Indicadores:** Casos sin responsable; Tiempo de resolución por motivo; Reaperturas.

**Ampliaciones posibles:** Encuesta al cierre; Análisis mensual de causas.

**Sectores:** Todos. **Tecnologías:** Make, n8n, API. **Demostración:** 06-incidencias.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la llamada sobre una caldera y el correo posterior del mismo vecino quedan en el caso INC-0214.

## ATC-02 · Priorización y escalado por plazos de servicio

**Índice NODA 63** (Con condiciones) · Complejidad baja · Plazo 8 a 15 días laborables

**Problema.** Lo urgente compite con lo trivial y el incumplimiento se descubre cuando el cliente protesta.

**Hoy, a mano.** El responsable repasa la lista por la mañana y reordena a ojo.

**Automatizado.** Cada caso calcula su vencimiento según contrato y avisa antes de incumplir.

```flujo
inicio: Caso creado o actualizado
paso: Calcular plazo según contrato y horario
paso: Vigilar tiempo restante
humano: Responsable reasigna o negocia
fin: Caso cerrado dentro o fuera de plazo
```

**Decide una persona.** El responsable de servicio decide reasignaciones y excepciones de plazo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Sistema de tickets; n8n; Calendario laboral | Plazos pactados por tipo de cliente; Calendario con festivos |

| Entradas | Salidas |
|---|---|
| Casos abiertos; Condiciones de servicio | Avisos al 50 % y 80 % del plazo; Informe de cumplimiento |

### Controles y límites

**Validaciones**

- Plazo calculado en horario laborable
- Pausa solo con motivo registrado
- Prioridad alta nunca sin persona asignada

**Excepciones**

- Esperando respuesta del cliente
- Emergencia fuera de horario
- Contrato sin plazo definido

**Riesgos**

- Pausar casos para maquillar el cumplimiento
- Fatiga de alertas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 300 operaciones/mes; 2,0 min a mano y 0,3 min con revisión; 22 €/h |
| Ahorro estimado | 8,5 h/mes; 187 €/mes brutos |
| Payback (con terceros) | 16,9 meses |

**Indicadores:** Cumplimiento de plazo; Casos vencidos abiertos; Escalados por semana.

**Ampliaciones posibles:** Guardias rotativas; Informe por cliente.

**Sectores:** Empresas de mantenimiento e instalaciones, Administradores de fincas, Consultoras y servicios profesionales, Industria y talleres de fabricación, Hoteles y alojamientos, Logística y almacenaje. **Tecnologías:** n8n, Power Automate, API. **Demostración:** 06-incidencias.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una fuga en garaje vence en 4 horas; a las 2 sin técnico asignado, avisa al coordinador.

## ATC-03 · Asistente web de preguntas frecuentes con derivación

**Índice NODA 59** (Con condiciones) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** El equipo repite por teléfono información que ya está en la web y fuera de horario nadie responde.

**Hoy, a mano.** Se contesta cada llamada o mensaje, interrumpiendo otras tareas.

**Automatizado.** Un asistente responde solo con contenido aprobado, muestra la fuente y pasa a una persona cuando no sabe.

```flujo
inicio: Pregunta del visitante
paso: Buscar en contenido aprobado
ok: Comprobar que hay fuente suficiente
paso: Responder citando la fuente
humano: Atender la conversación derivada
fin: Conversación registrada
```

**Decide una persona.** Una persona atiende las derivaciones y revisa cada semana las respuestas erróneas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Índice de documentos; Widget web | Contenidos revisados; Aviso visible de que es un asistente automático; Canal humano disponible |

| Entradas | Salidas |
|---|---|
| Preguntas; Documentación pública de la empresa | Respuestas con enlace; Derivaciones con resumen; Lista de preguntas sin respuesta |

### Controles y límites

**Validaciones**

- Sin fuente no hay respuesta
- No recoger datos sensibles en el chat
- Temas excluidos declarados

**Excepciones**

- Consulta sobre un caso personal
- Intento de sacar instrucciones internas
- Pregunta fuera del negocio

**Riesgos**

- Respuesta inventada que el cliente tome como compromiso
- No informar de que habla con una máquina

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 8.300 € |
| Terceros al mes | 25 a 120 € |
| Hipótesis | 600 operaciones/mes; 4,0 min a mano y 0,8 min con revisión; 19 €/h |
| Ahorro estimado | 32,0 h/mes; 608 €/mes brutos |
| Payback (con terceros) | 11,5 meses |

**Indicadores:** Conversaciones resueltas sin derivar y confirmadas; Preguntas sin contenido; Valoración de usuarios.

**Ampliaciones posibles:** Consulta del estado de un pedido autenticado; Idiomas adicionales.

**Sectores:** Comercio electrónico, Hoteles y alojamientos, Academias y centros de formación, Clínicas y centros sanitarios, Comercios y tiendas físicas, Transporte de mercancías y viajeros. **Tecnologías:** IA (LLM), RAG, API. **Demostración:** 07-asistente-documental.

> [!EJEMPLO]
> EJEMPLO FICTICIO: a las 23:00 un huésped pregunta por la entrada tardía y recibe la política con enlace; una alergia alimentaria grave se deriva.

## ATC-04 · Consulta automática del estado de pedidos y envíos

**Índice NODA 69** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** La pregunta «¿dónde está mi pedido?» satura el teléfono en campañas.

**Hoy, a mano.** Se busca el pedido, se entra en la web del transportista y se copia el estado.

**Automatizado.** El cliente consulta con número y correo o recibe avisos en cada hito.

```flujo
inicio: Consulta o cambio de estado
ok: Verificar identidad con dos datos
paso: Leer estado del transportista
paso: Responder o notificar
humano: Gestionar envíos atascados
fin: Estado comunicado
```

**Decide una persona.** Atención al cliente actúa en retrasos y extravíos.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| API del transportista; Tienda o ERP; Make | Transportista con API o webhooks; Número de seguimiento guardado en el pedido |

| Entradas | Salidas |
|---|---|
| Número de pedido; Eventos de transporte | Mensaje de estado; Alerta de envío sin movimiento |

### Controles y límites

**Validaciones**

- Pedido asociado al correo que consulta
- Estado traducido de una tabla conocida
- Sin movimiento en 48 h genera alerta

**Excepciones**

- Envío partido en dos bultos
- Dirección incorrecta
- Estado nuevo no previsto del transportista

**Riesgos**

- Mostrar dirección de entrega a un tercero
- Informar «entregado» cuando no lo está

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 10 a 45 € |
| Hipótesis | 450 operaciones/mes; 4,0 min a mano y 0,5 min con revisión; 18 €/h |
| Ahorro estimado | 26,2 h/mes; 472 €/mes brutos |
| Payback (con terceros) | 7,2 meses |

**Indicadores:** Consultas sobre envíos; Retrasos avisados antes de la queja.

**Ampliaciones posibles:** Autogestión de cambio de entrega; Encuesta de recepción.

**Sectores:** Comercio electrónico, Distribuidores y mayoristas, Transporte de mercancías y viajeros, Comercios y tiendas físicas, Logística y almacenaje. **Tecnologías:** API, Make, Zapier.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un paquete lleva dos días en plataforma; el equipo llama al transportista antes que el cliente escriba.

## ATC-05 · Gestión de devoluciones y cambios

**Índice NODA 59** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Cada devolución requiere varios correos, comprobaciones y un reembolso que se demora.

**Hoy, a mano.** Se comprueba la compra, se envía la etiqueta por correo y se anota el reembolso aparte.

**Automatizado.** El cliente solicita en un formulario, se aplican las reglas de plazo y se sigue el paquete hasta la revisión.

```flujo
inicio: Solicitud de devolución
ok: Comprobar plazo y artículo
paso: Generar etiqueta e instrucciones
humano: Revisar estado del producto recibido
paso: Ordenar reembolso o cambio
fin: Cliente informado
```

**Decide una persona.** Almacén valida el producto y una persona autoriza el reembolso fuera de regla.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario; Plataforma de comercio; API de transporte y pagos | Política de devoluciones ajustada a la normativa de consumo; Motivos tipificados |

| Entradas | Salidas |
|---|---|
| Pedido, artículo y motivo | Etiqueta; Ficha de devolución; Reembolso solicitado |

### Controles y límites

**Validaciones**

- Plazo legal o comercial aplicable
- Importe no superior a lo pagado
- Un reembolso por línea

**Excepciones**

- Producto personalizado excluido
- Llega dañado por transporte
- Pago contra reembolso

**Riesgos**

- Negar un derecho del consumidor por una regla mal puesta
- Reembolso duplicado

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 120 operaciones/mes; 15,0 min a mano y 5,0 min con revisión; 18 €/h |
| Ahorro estimado | 20,0 h/mes; 360 €/mes brutos |
| Payback (con terceros) | 11,5 meses |

**Indicadores:** Días hasta el reembolso; Motivos principales; Devoluciones con contacto adicional.

**Ampliaciones posibles:** Cambio por otra talla en el mismo paso; Informe de defectos a proveedor.

**Sectores:** Comercio electrónico, Comercios y tiendas físicas, Distribuidores y mayoristas. **Tecnologías:** API, Make, n8n.

> [!EJEMPLO]
> EJEMPLO FICTICIO: talla incorrecta dentro de plazo: etiqueta inmediata; el reembolso sale cuando almacén marca «apto».

## ATC-06 · Encuestas de satisfacción con alerta de casos negativos

**Índice NODA 69** (Con condiciones) · Complejidad baja · Plazo 4 a 9 días laborables

**Problema.** Las quejas se conocen por una reseña pública cuando ya no hay margen.

**Hoy, a mano.** No se pregunta, o se envía una encuesta anual que nadie analiza.

**Automatizado.** Tras cada servicio se envía una pregunta breve y las valoraciones bajas avisan al responsable.

```flujo
inicio: Servicio cerrado
paso: Enviar encuesta de dos preguntas
ok: Respetar frecuencia máxima por cliente
humano: Llamar ante valoración baja
fin: Resultado agregado mensual
```

**Decide una persona.** El responsable contacta y decide la compensación.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Herramienta de formularios; Zapier o Make; Hoja de resultados | Evento claro de servicio finalizado; Responsable de recuperar clientes |

| Entradas | Salidas |
|---|---|
| Cierre de servicio; Respuesta del cliente | Alerta inmediata; Tendencia por servicio |

### Controles y límites

**Validaciones**

- Una encuesta cada 90 días como máximo
- Sin condicionar ni filtrar reseñas públicas
- Respuesta vinculada al servicio

**Excepciones**

- Cliente que responde con datos sensibles
- Valoración baja por precio
- Servicio anulado

**Riesgos**

- Muestras pequeñas tratadas como tendencia
- Usar la respuesta para señalar a un empleado sin contexto

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.600 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 100 operaciones/mes; 4,0 min a mano y 0,5 min con revisión; 19 €/h |
| Ahorro estimado | 5,8 h/mes; 111 €/mes brutos |
| Payback (con terceros) | 23,5 meses |

**Indicadores:** Tasa de respuesta; Casos recuperados; Motivos de queja.

**Ampliaciones posibles:** Análisis de comentarios abiertos con revisión; Comparación por sede.

**Sectores:** Todos. **Tecnologías:** Zapier, Make, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un 2 sobre 5 tras una reparación genera una llamada el mismo día.

## ATC-07 · Transcripción y resumen de llamadas en la ficha

**Índice NODA 49** (No todavía) · Complejidad media · Plazo 12 a 25 días laborables

**Problema.** Lo hablado no queda escrito y el compañero siguiente pregunta todo otra vez.

**Hoy, a mano.** El agente anota de memoria al colgar, si no entra otra llamada.

**Automatizado.** Con aviso previo, se transcribe y se propone un resumen con compromisos para validar.

```flujo
inicio: Llamada finalizada
ok: Verificar que se informó de la grabación
paso: Transcribir y resumir
humano: Agente corrige y aprueba
fin: Resumen y tareas en la ficha
```

**Decide una persona.** El agente aprueba el resumen antes de que forme parte del expediente.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Centralita con API; Servicio de transcripción; CRM | Información y base jurídica para grabar; Plazo de borrado del audio; Centralita exportable |

| Entradas | Salidas |
|---|---|
| Audio de la llamada | Resumen validado; Tareas con fecha |

### Controles y límites

**Validaciones**

- Audio borrado al vencer el plazo
- Importes y fechas resaltados para verificar
- Sin análisis de emociones ni evaluación del empleado

**Excepciones**

- Mala calidad de audio
- Interlocutor que se opone a la grabación
- Datos de salud dichos espontáneamente

**Riesgos**

- Grabar sin informar
- Cifras mal transcritas dadas por buenas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 6.800 € |
| Terceros al mes | 20 a 110 € |
| Hipótesis | 350 operaciones/mes; 5,0 min a mano y 1,5 min con revisión; 20 €/h |
| Ahorro estimado | 20,4 h/mes; 408 €/mes brutos |
| Payback (con terceros) | 14,6 meses |

**Indicadores:** Llamadas con nota; Minutos de documentación; Compromisos cumplidos.

**Ampliaciones posibles:** Detección de temas recurrentes; Borrador de correo de confirmación.

**Sectores:** Consultoras y servicios profesionales, Corredurías y agencias de seguros, Empresas de mantenimiento e instalaciones, Concesionarios y compraventa de vehículos, Inmobiliarias. **Tecnologías:** IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el resumen recoge «enviar presupuesto antes del jueves» y crea la tarea tras revisarlo Pablo.

## ATC-08 · Recordatorio y confirmación de citas

**Índice NODA 69** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** Las ausencias sin aviso dejan huecos vacíos que no se pueden recuperar.

**Hoy, a mano.** Recepción llama la víspera a quien le da tiempo.

**Automatizado.** Se envía recordatorio con confirmar o cambiar, y los huecos liberados quedan a la vista.

```flujo
inicio: Cita a 48 horas
paso: Enviar recordatorio con respuesta
ok: Procesar confirmación o cancelación
humano: Llamar a quien no responde en casos clave
fin: Agenda actualizada
```

**Decide una persona.** Recepción decide a quién llamar y cómo cubrir el hueco.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Agenda con API; Pasarela de SMS o mensajería autorizada; Make | Consentimiento o base para el canal; Teléfonos correctos |

| Entradas | Salidas |
|---|---|
| Citas; Preferencia de canal | Recordatorios; Estado confirmado; Huecos liberados |

### Controles y límites

**Validaciones**

- Sin detalles del tratamiento en el mensaje
- Solo en horario razonable
- No reenviar tras confirmar

**Excepciones**

- Cita creada el mismo día
- Número erróneo
- Respuesta con una pregunta libre

**Riesgos**

- Revelar el motivo de la cita en una pantalla bloqueada
- Costes de mensajería no previstos

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 10 a 60 € |
| Hipótesis | 400 operaciones/mes; 2,0 min a mano y 0,3 min con revisión; 18 €/h |
| Ahorro estimado | 11,3 h/mes; 204 €/mes brutos |
| Payback (con terceros) | 15,4 meses |

**Indicadores:** Porcentaje de ausencias; Huecos recubiertos; Confirmaciones sin llamada.

**Ampliaciones posibles:** Lista de espera automática; Instrucciones previas genéricas.

**Sectores:** Clínicas y centros sanitarios, Clínicas dentales, Talleres mecánicos, Concesionarios y compraventa de vehículos, Academias y centros de formación, Restaurantes y hostelería, Consultoras y servicios profesionales. **Tecnologías:** Make, Zapier, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «Mañana 10:15 en el centro. Responde 1 para confirmar o 2 para cambiar», sin mencionar el tratamiento.

## ATC-09 · Base de conocimiento alimentada por casos resueltos

**Índice NODA 54** (Con condiciones) · Complejidad media · Plazo 12 a 25 días laborables

**Problema.** La solución de un problema vive en la cabeza de quien lo resolvió.

**Hoy, a mano.** Se pregunta al compañero veterano o se rehace la investigación.

**Automatizado.** De los casos cerrados se proponen artículos que un revisor publica en una base consultable.

```flujo
inicio: Caso cerrado marcado como reutilizable
paso: Redactar borrador sin datos personales
humano: Experto revisa y publica
paso: Indexar para búsqueda
fin: Artículo disponible con fecha de revisión
```

**Decide una persona.** Un experto aprueba cada artículo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Sistema de tickets; Modelo de lenguaje; Wiki o gestor documental | Casos con descripción de la solución; Revisor designado |

| Entradas | Salidas |
|---|---|
| Historial de casos | Artículos revisados; Aviso de artículos caducados |

### Controles y límites

**Validaciones**

- Datos personales eliminados antes de publicar
- Cada artículo con propietario y fecha
- Sin duplicar artículos del mismo problema

**Excepciones**

- Solución provisional que no debe difundirse
- Dos soluciones contradictorias
- Producto descatalogado

**Riesgos**

- Difundir un arreglo incorrecto o peligroso
- Base que envejece sin mantenimiento

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 6.800 € |
| Terceros al mes | 15 a 60 € |
| Hipótesis | 80 operaciones/mes; 20,0 min a mano y 6,0 min con revisión; 23 €/h |
| Ahorro estimado | 18,7 h/mes; 429 €/mes brutos |
| Payback (con terceros) | 12,8 meses |

**Indicadores:** Consultas resueltas con artículo; Artículos revisados en plazo.

**Ampliaciones posibles:** Sugerencia de artículo al abrir un caso; Publicación parcial para clientes.

**Sectores:** Consultoras y servicios profesionales, Empresas de mantenimiento e instalaciones, Industria y talleres de fabricación, Comercio electrónico, Hoteles y alojamientos. **Tecnologías:** IA (LLM), RAG. **Demostración:** 07-asistente-documental.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el «error E04» de una máquina de vacío pasa a ser un artículo con tres comprobaciones.

## ATC-10 · Acuse de recibo y expectativas de respuesta

**Índice NODA 69** (Con condiciones) · Complejidad baja · Plazo 3 a 6 días laborables

**Problema.** Quien escribe no sabe si ha llegado y vuelve a llamar o reenvía.

**Hoy, a mano.** Nadie confirma la recepción hasta que se responde de verdad.

**Automatizado.** Cada solicitud recibe confirmación con referencia, plazo real y canal para urgencias.

```flujo
inicio: Formulario o correo nuevo
ok: Descartar respuestas automáticas y correo masivo
paso: Enviar acuse con referencia
humano: Responder dentro del plazo anunciado
fin: Solicitud atendida
```

**Decide una persona.** La respuesta de fondo es siempre de una persona.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Zapier o Power Automate; Formulario web; Registro de solicitudes | Plazos que la empresa pueda cumplir; Texto aprobado |

| Entradas | Salidas |
|---|---|
| Solicitud entrante | Acuse; Registro con hora de entrada |

### Controles y límites

**Validaciones**

- No responder a direcciones no-reply
- Máximo un acuse por hilo
- Plazo ajustado a festivos

**Excepciones**

- Bucle entre dos autorrespuestas
- Envío en fin de semana
- Dirección mal escrita en el formulario

**Riesgos**

- Prometer un plazo que no se cumple
- Confirmar a direcciones de spam

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.500 € |
| Terceros al mes | 0 a 15 € |
| Hipótesis | 300 operaciones/mes; 1,5 min a mano y 0,1 min con revisión; 18 €/h |
| Ahorro estimado | 7,0 h/mes; 126 €/mes brutos |
| Payback (con terceros) | 18,6 meses |

**Indicadores:** Reenvíos y llamadas de comprobación; Cumplimiento del plazo anunciado.

**Ampliaciones posibles:** Contenido útil según el motivo; Aviso de cierre de vacaciones.

**Sectores:** Todos. **Tecnologías:** Zapier, Make, Power Automate. **Demostración:** 11-formularios.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «Hemos recibido tu solicitud R-3021. Respondemos antes del martes».

## ATC-11 · Gestión de reclamaciones formales con expediente

**Índice NODA 48** (No todavía) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Las hojas de reclamaciones y quejas formales tienen plazos legales y se gestionan como un correo más.

**Hoy, a mano.** Se archiva el papel y alguien intenta recordar la fecha límite.

**Automatizado.** Cada reclamación abre expediente con plazos, documentación, responsable y respuesta aprobada.

```flujo
inicio: Reclamación recibida
paso: Abrir expediente y fechas límite
paso: Recabar documentación interna
humano: Redactar y aprobar la respuesta
fin: Respuesta enviada con justificante
```

**Decide una persona.** El responsable decide el fondo y firma; no hay respuestas automáticas a reclamaciones.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Gestor de expedientes; n8n o Power Automate; Firma y envío certificado | Plazos y procedimiento validados por asesoría jurídica; Responsable con autoridad |

| Entradas | Salidas |
|---|---|
| Escrito de reclamación; Contratos, partes y facturas | Expediente completo; Alertas de plazo; Respuesta registrada |

### Controles y límites

**Validaciones**

- Fecha de entrada acreditada
- Plazo asignado según tipo
- Respuesta firmada por persona autorizada

**Excepciones**

- Reclamación que llega a la sede equivocada
- Solicitud de ejercicio de derechos mezclada
- Posible parte al seguro

**Riesgos**

- Superar un plazo legal
- Reconocer responsabilidad sin revisión

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 25 operaciones/mes; 45,0 min a mano y 15,0 min con revisión; 24 €/h |
| Ahorro estimado | 12,5 h/mes; 300 €/mes brutos |
| Payback (con terceros) | 13,5 meses |

**Indicadores:** Expedientes respondidos en plazo; Días medios; Reclamaciones repetidas por causa.

**Ampliaciones posibles:** Plantillas revisadas por tipo; Informe anual de reclamaciones.

**Sectores:** Corredurías y agencias de seguros, Hoteles y alojamientos, Comercios y tiendas físicas, Transporte de mercancías y viajeros, Clínicas y centros sanitarios, Concesionarios y compraventa de vehículos. **Tecnologías:** n8n, Power Automate, API. **Demostración:** 06-incidencias.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un daño en equipaje abre expediente, pide el parte a recepción y avisa a cinco días del límite.

# Ventas

Captación de oportunidades, CRM, presupuestos y seguimiento comercial.

## VEN-01 · Captura de contactos web al CRM sin duplicados

**Índice NODA 69** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Las solicitudes de la web llegan a un correo y tardan en entrar al CRM, si entran.

**Hoy, a mano.** Se copia el formulario en una hoja y se busca a ojo si el contacto ya existía.

**Automatizado.** El formulario crea o actualiza el contacto, registra origen y consentimiento y avisa al comercial.

```flujo
inicio: Formulario enviado
ok: Validar datos y antispam
paso: Buscar por correo y teléfono
paso: Crear o actualizar oportunidad
humano: Comercial hace el primer contacto
fin: Seguimiento con fecha
```

**Decide una persona.** El comercial cualifica y llama.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario web; Zapier o Make; CRM | CRM con API; Casilla de información de protección de datos; Regla de asignación |

| Entradas | Salidas |
|---|---|
| Datos del formulario y campaña de origen | Contacto y oportunidad; Aviso al comercial |

### Controles y límites

**Validaciones**

- Correo con formato y dominio existente
- Sin crear segundo contacto con mismo email
- Consentimiento comercial separado del de la consulta

**Excepciones**

- Envío repetido por doble clic
- Proveedor que ofrece servicios por el formulario
- Teléfono de empresa compartido

**Riesgos**

- Perder solicitudes si cae el conector sin alerta
- Enviar publicidad sin consentimiento

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.000 € |
| Terceros al mes | 9 a 35 € |
| Hipótesis | 100 operaciones/mes; 6,0 min a mano y 0,5 min con revisión; 20 €/h |
| Ahorro estimado | 9,2 h/mes; 183 €/mes brutos |
| Payback (con terceros) | 15,2 meses |

**Indicadores:** Tiempo hasta primer contacto; Contactos duplicados; Conversión por origen.

**Ampliaciones posibles:** Enriquecimiento con datos públicos de empresa; Agenda de reunión autoservicio.

**Sectores:** Todos. **Tecnologías:** Zapier, Make, API. **Demostración:** 11-formularios.

> [!EJEMPLO]
> EJEMPLO FICTICIO: Elena vuelve a escribir desde otra campaña y se añade a su ficha, no se crea otra.

## VEN-02 · Deduplicación y saneado del CRM

**Índice NODA 53** (Con condiciones) · Complejidad baja · Plazo 6 a 14 días laborables

**Problema.** El mismo cliente aparece tres veces y los informes comerciales no son fiables.

**Hoy, a mano.** Se fusionan fichas una a una cuando molestan.

**Automatizado.** Se detectan grupos de duplicados, se propone la ficha maestra y se fusiona tras revisión.

```flujo
inicio: Exportación de contactos
paso: Normalizar nombres, correos y teléfonos
paso: Agrupar por similitud
humano: Confirmar fusiones
ok: Verificar recuentos y copia previa
fin: CRM saneado
```

**Decide una persona.** Un responsable comercial aprueba cada grupo dudoso.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; API del CRM; Hoja de revisión | Copia de seguridad antes de fusionar; Regla sobre qué campo prevalece |

| Entradas | Salidas |
|---|---|
| Contactos, empresas y actividades | Grupos propuestos; Registro de fusiones; Indicadores de calidad |

### Controles y límites

**Validaciones**

- No perder actividades al fusionar
- Homónimos con distinto NIF no se unen
- Consentimientos conservados con el criterio más restrictivo

**Excepciones**

- Filiales con nombre casi igual
- Persona que cambia de empresa
- Correos genéricos compartidos

**Riesgos**

- Fusión irreversible de clientes distintos
- Reactivar un contacto que se había opuesto

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 250 operaciones/mes; 4,0 min a mano y 0,8 min con revisión; 20 €/h |
| Ahorro estimado | 13,3 h/mes; 267 €/mes brutos |
| Payback (con terceros) | 10,7 meses |

**Indicadores:** Porcentaje de duplicados; Fichas sin correo ni teléfono.

**Ampliaciones posibles:** Prevención en el alta; Revisión trimestral programada.

**Sectores:** Todos. **Tecnologías:** Python, API, Excel. **Demostración:** 05-duplicados.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «Hnos. Vega SL», «Hermanos Vega» y «H. Vega» con el mismo NIF quedan en una ficha.

## VEN-03 · Generación de presupuestos desde tarifa y plantilla

**Índice NODA 61** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Cada presupuesto se monta copiando uno anterior, con precios viejos y horas de retraso.

**Hoy, a mano.** Se duplica un documento, se cambian datos y se calculan márgenes a mano.

**Automatizado.** A partir de partidas elegidas se calcula el importe con la tarifa vigente y se genera el PDF para aprobar.

```flujo
inicio: Datos de la solicitud
paso: Aplicar tarifa y descuentos vigentes
ok: Comprobar margen mínimo
humano: Revisar y aprobar
paso: Generar PDF y enviar
fin: Oportunidad con importe y caducidad
```

**Decide una persona.** El comercial revisa alcance y precio antes de enviar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Catálogo de partidas; Script Python o generador documental; CRM | Tarifa única y mantenida; Plantilla aprobada con condiciones |

| Entradas | Salidas |
|---|---|
| Cliente, partidas y cantidades | Presupuesto numerado; Registro en CRM |

### Controles y límites

**Validaciones**

- Margen por encima del mínimo
- Descuento dentro de la autorización del comercial
- Fecha de validez presente

**Excepciones**

- Partida fuera de catálogo
- Obra que requiere visita
- Cliente con tarifa especial

**Riesgos**

- Propagar un precio erróneo a muchas ofertas
- Condiciones desactualizadas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.700 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 60 operaciones/mes; 45,0 min a mano y 12,0 min con revisión; 24 €/h |
| Ahorro estimado | 33,0 h/mes; 792 €/mes brutos |
| Payback (con terceros) | 5,2 meses |

**Indicadores:** Horas hasta enviar oferta; Tasa de aceptación; Errores de precio.

**Ampliaciones posibles:** Aceptación en línea; Conversión a pedido.

**Sectores:** Constructoras y empresas de reformas, Talleres mecánicos, Empresas de mantenimiento e instalaciones, Agencias de marketing y comunicación, Consultoras y servicios profesionales, Industria y talleres de fabricación, Distribuidores y mayoristas. **Tecnologías:** Python, API, Excel. **Demostración:** 03-presupuestos.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una reforma de baño con 14 partidas sale en PDF en minutos y avisa de que el margen baja del 22 %.

## VEN-04 · Seguimiento de presupuestos enviados

**Índice NODA 63** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** Se envían ofertas y nadie vuelve a preguntar.

**Hoy, a mano.** El comercial revisa su bandeja cuando baja la actividad.

**Automatizado.** Cada oferta genera tareas de seguimiento según importe y caduca con aviso.

```flujo
inicio: Presupuesto enviado
paso: Programar hitos de seguimiento
ok: Comprobar estado en CRM
humano: Contactar y registrar respuesta
fin: Ganado, perdido o caducado con motivo
```

**Decide una persona.** El comercial decide el mensaje y el momento.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| CRM; Make o n8n; Correo | Estado de oferta actualizado; Motivos de pérdida definidos |

| Entradas | Salidas |
|---|---|
| Ofertas abiertas | Tareas con fecha; Cuadro de oportunidades vivas |

### Controles y límites

**Validaciones**

- Detener al registrar respuesta
- Ninguna oferta abierta sin próxima acción
- Motivo obligatorio al perder

**Excepciones**

- Cliente que pide esperar al próximo año
- Oferta revisada en varias versiones
- Decisor que cambia

**Riesgos**

- Seguimientos mecánicos que molesten
- Cuadro inflado con ofertas muertas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 9 a 30 € |
| Hipótesis | 80 operaciones/mes; 8,0 min a mano y 2,0 min con revisión; 22 €/h |
| Ahorro estimado | 8,0 h/mes; 176 €/mes brutos |
| Payback (con terceros) | 16,6 meses |

**Indicadores:** Ofertas con seguimiento; Días hasta decisión; Motivos de pérdida.

**Ampliaciones posibles:** Borrador de recordatorio; Previsión de ventas ponderada.

**Sectores:** Todos. **Tecnologías:** Make, n8n, API. **Demostración:** 03-presupuestos.

> [!EJEMPLO]
> EJEMPLO FICTICIO: a los 4 días se crea la tarea de llamada; la oferta de 9.400 € recibe además aviso a gerencia.

## VEN-05 · Puntuación de oportunidades por reglas transparentes

**Índice NODA 54** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Se dedica el mismo tiempo a una consulta curiosa que a un proyecto viable.

**Hoy, a mano.** Se atiende por orden de llegada o por intuición.

**Automatizado.** Reglas visibles puntúan encaje e interés de la empresa solicitante y ordenan la cola.

```flujo
inicio: Oportunidad nueva
paso: Aplicar reglas de encaje e interés
paso: Ordenar la cola y explicar la puntuación
humano: Comercial confirma o corrige
fin: Siguiente acción asignada
```

**Decide una persona.** El comercial puede saltarse el orden y anota por qué.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| CRM; Reglas en Python o en el propio CRM | Criterios acordados con ventas; Histórico mínimo para contrastar |

| Entradas | Salidas |
|---|---|
| Sector, tamaño, necesidad y actividad de la oportunidad | Puntuación con desglose; Cola priorizada |

### Controles y límites

**Validaciones**

- Sin atributos personales sensibles
- Cada punto explicable
- Revisión trimestral frente a resultados

**Excepciones**

- Datos incompletos
- Gran cliente que no encaja en las reglas
- Recomendación personal

**Riesgos**

- Descartar buenas oportunidades por reglas sesgadas
- Aplicar perfiles a personas físicas sin base

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 150 operaciones/mes; 6,0 min a mano y 2,0 min con revisión; 24 €/h |
| Ahorro estimado | 10,0 h/mes; 240 €/mes brutos |
| Payback (con terceros) | 13,9 meses |

**Indicadores:** Conversión por tramo de puntuación; Tiempo en atender las prioritarias.

**Ampliaciones posibles:** Ajuste de pesos con histórico; Alertas de reactivación.

**Sectores:** Consultoras y servicios profesionales, Industria y talleres de fabricación, Distribuidores y mayoristas, Agencias de marketing y comunicación, Corredurías y agencias de seguros. **Tecnologías:** Python, API, Excel. **Demostración:** 08-crm.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una distribuidora con proceso claro y presupuesto suma 78 y pasa delante de una consulta genérica.

## VEN-06 · Actas y próximos pasos de reuniones comerciales

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 7 a 15 días laborables

**Problema.** Tras la reunión, los acuerdos quedan en notas sueltas y el seguimiento se enfría.

**Hoy, a mano.** Cada comercial redacta el resumen por la noche, o no lo hace.

**Automatizado.** De las notas o la transcripción autorizada se propone acta, tareas y correo de confirmación.

```flujo
inicio: Notas o transcripción
paso: Extraer acuerdos, dudas y fechas
humano: Comercial corrige y aprueba
paso: Crear tareas y borrador de correo
fin: Acta en la oportunidad
```

**Decide una persona.** El comercial filtra y aprueba antes de guardar o enviar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; CRM; Correo | Consentimiento si se graba; Plantilla de acta |

| Entradas | Salidas |
|---|---|
| Notas del comercial o audio autorizado | Acta; Tareas; Borrador de seguimiento |

### Controles y límites

**Validaciones**

- Cada compromiso con responsable y fecha
- Precios citados contrastados con tarifa
- Nada se envía sin aprobación

**Excepciones**

- Varias personas hablando a la vez
- Acuerdo condicionado
- Comentario confidencial que no debe constar

**Riesgos**

- Atribuir compromisos no asumidos
- Guardar grabaciones más de lo necesario

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 15 a 50 € |
| Hipótesis | 60 operaciones/mes; 20,0 min a mano y 6,0 min con revisión; 26 €/h |
| Ahorro estimado | 14,0 h/mes; 364 €/mes brutos |
| Payback (con terceros) | 9,2 meses |

**Indicadores:** Reuniones con acta en 24 h; Tareas cumplidas.

**Ampliaciones posibles:** Actualización de fase de la oportunidad; Preguntas frecuentes detectadas.

**Sectores:** Consultoras y servicios profesionales, Agencias de marketing y comunicación, Industria y talleres de fabricación, Constructoras y empresas de reformas, Corredurías y agencias de seguros. **Tecnologías:** IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: de la nota «quiere demo, decide en marzo» salen la tarea de demo y la fecha de revisión.

## VEN-07 · Avisos de renovación y venta recurrente

**Índice NODA 61** (Con condiciones) · Complejidad baja · Plazo 8 a 15 días laborables

**Problema.** Las renovaciones se preparan tarde y los clientes se van sin que nadie lo note.

**Hoy, a mano.** Se filtra una hoja por mes cuando alguien se acuerda.

**Automatizado.** El sistema anticipa cada vencimiento, prepara el contexto del cliente y asigna la gestión.

```flujo
inicio: Vencimiento a 60 días
paso: Reunir historial e incidencias
paso: Asignar tarea y propuesta base
humano: Gestor contacta y negocia
fin: Renovado o baja con motivo
```

**Decide una persona.** El gestor decide condiciones y habla con el cliente.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| CRM; Make; Programa sectorial | Fechas de vencimiento fiables; Gestor por cliente |

| Entradas | Salidas |
|---|---|
| Contratos o pólizas; Incidencias | Tarea con ficha de contexto; Previsión de renovaciones |

### Controles y límites

**Validaciones**

- Excluir bajas ya comunicadas
- Precio propuesto con tarifa vigente
- Aviso único por contrato

**Excepciones**

- Cliente con incidencia grave abierta
- Vehículo vendido
- Renovación automática pactada

**Riesgos**

- Contactar para renovar algo ya cancelado
- Incumplir plazos de preaviso de cambios

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 9 a 30 € |
| Hipótesis | 70 operaciones/mes; 15,0 min a mano y 4,0 min con revisión; 22 €/h |
| Ahorro estimado | 12,8 h/mes; 282 €/mes brutos |
| Payback (con terceros) | 11,0 meses |

**Indicadores:** Tasa de renovación; Gestiones iniciadas en plazo; Bajas por motivo.

**Ampliaciones posibles:** Oferta de servicio complementario con criterio; Encuesta de baja.

**Sectores:** Corredurías y agencias de seguros, Empresas de mantenimiento e instalaciones, Concesionarios y compraventa de vehículos, Talleres mecánicos, Gestorías administrativas, Agencias de marketing y comunicación. **Tecnologías:** Make, Python, API. **Demostración:** 08-crm.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el mantenimiento de un ascensor vence en marzo; en enero el gestor recibe las tres averías del año.

## VEN-08 · Fichas de cliente antes de la visita

**Índice NODA 61** (Con condiciones) · Complejidad media · Plazo 12 a 22 días laborables

**Problema.** El comercial visita sin saber que hay facturas vencidas o una incidencia abierta.

**Hoy, a mano.** Llama a administración y revisa tres programas antes de salir.

**Automatizado.** La víspera recibe una ficha con ventas, pendientes, incidencias y acuerdos previos.

```flujo
inicio: Visita en calendario
paso: Reunir datos de CRM, facturación y soporte
ok: Aplicar permisos del comercial
paso: Componer ficha de una página
humano: Comercial prepara la conversación
fin: Ficha consultable en móvil
```

**Decide una persona.** El comercial interpreta y decide qué tratar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| API de CRM y ERP; Power Automate | Cliente con identificador común entre sistemas; Permisos definidos |

| Entradas | Salidas |
|---|---|
| Agenda; Ventas, cobros e incidencias | Ficha previa a la visita |

### Controles y límites

**Validaciones**

- Datos con fecha de actualización visible
- Solo clientes de su cartera
- Sin márgenes si no tiene permiso

**Excepciones**

- Cliente con varios NIF
- Visita a un posible cliente sin historial
- Sistema caído la víspera

**Riesgos**

- Información financiera en un móvil perdido
- Datos desfasados

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 6.800 € |
| Terceros al mes | 5 a 40 € |
| Hipótesis | 100 operaciones/mes; 15,0 min a mano y 2,0 min con revisión; 24 €/h |
| Ahorro estimado | 21,7 h/mes; 520 €/mes brutos |
| Payback (con terceros) | 10,1 meses |

**Indicadores:** Minutos de preparación; Visitas con incidencia detectada a tiempo.

**Ampliaciones posibles:** Sugerencia de reposición; Registro de visita por voz.

**Sectores:** Distribuidores y mayoristas, Industria y talleres de fabricación, Corredurías y agencias de seguros, Concesionarios y compraventa de vehículos, Consultoras y servicios profesionales. **Tecnologías:** API, Power Automate, IA (LLM). **Demostración:** 08-crm.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la ficha avisa de 1.300 € vencidos antes de ofrecer una ampliación de crédito.

## VEN-09 · Reactivación de clientes inactivos con revisión

**Índice NODA 44** (No todavía) · Complejidad baja · Plazo 8 a 14 días laborables

**Problema.** Clientes que compraban dejan de hacerlo y nadie lo ve.

**Hoy, a mano.** Alguna campaña genérica a toda la lista una vez al año.

**Automatizado.** Se detecta quién ha superado su frecuencia habitual y se propone una acción concreta.

```flujo
inicio: Revisión mensual
paso: Calcular frecuencia por cliente
ok: Excluir oposiciones y sin base para contactar
humano: Aprobar lista y mensaje
fin: Contacto y resultado registrados
```

**Decide una persona.** Una persona aprueba la lista y puede quitar a quien no proceda.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; CRM o programa de ventas; Plataforma de envío | Histórico de al menos 18 meses; Base jurídica para comunicaciones |

| Entradas | Salidas |
|---|---|
| Ventas por cliente; Preferencias | Lista de inactivos con motivo; Resultado de reactivación |

### Controles y límites

**Validaciones**

- Lista de exclusión aplicada antes de cada envío
- Sin usar datos de salud para segmentar
- Grupo de comparación sin contacto

**Excepciones**

- Cliente estacional
- Cliente que se fue con una queja
- Fallecimiento o cierre comunicado

**Riesgos**

- Envíos no consentidos
- Mensajes inoportunos a casos delicados

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 10 a 35 € |
| Hipótesis | 4 operaciones/mes; 150,0 min a mano y 30,0 min con revisión; 22 €/h |
| Ahorro estimado | 8,0 h/mes; 176 €/mes brutos |
| Payback (con terceros) | 17,9 meses |

**Indicadores:** Clientes recuperados frente al grupo de control; Bajas tras el envío.

**Ampliaciones posibles:** Mensajes según última compra; Aviso al comercial para grandes cuentas.

**Sectores:** Comercios y tiendas físicas, Talleres mecánicos, Clínicas dentales, Academias y centros de formación, Hoteles y alojamientos, Comercio electrónico. **Tecnologías:** Python, Make, Excel. **Demostración:** 08-crm.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un taller ve 58 coches que no vuelven desde hace 20 meses y contacta solo a quienes lo autorizaron.

## VEN-10 · Alta de cliente y expediente al ganar una venta

**Índice NODA 58** (Con condiciones) · Complejidad baja · Plazo 8 a 16 días laborables

**Problema.** Cuando se gana un cliente, carpetas, ficha contable y tareas se crean a destiempo.

**Hoy, a mano.** El comercial avisa por chat y cada departamento hace su parte cuando lo lee.

**Automatizado.** Al marcar ganada la oportunidad se crean ficha, carpeta, tareas y bienvenida para revisar.

```flujo
inicio: Oportunidad ganada
ok: Comprobar datos fiscales y contrato
paso: Crear cliente, carpeta y tareas
humano: Responsable revisa la bienvenida
fin: Equipo asignado y arranque fechado
```

**Decide una persona.** El responsable de cuenta confirma alcance y envía la bienvenida.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| CRM; n8n o Make; Gestor de proyectos y contabilidad | Datos mínimos obligatorios para cerrar; Plantilla de arranque por servicio |

| Entradas | Salidas |
|---|---|
| Oportunidad y propuesta aceptada | Cliente creado; Carpeta; Lista de tareas; Correo de bienvenida |

### Controles y límites

**Validaciones**

- NIF válido y sin ficha previa
- Contrato firmado adjunto
- Responsable asignado

**Excepciones**

- Cliente ya existente con nuevo servicio
- Facturación a sociedad distinta
- Venta anulada antes de empezar

**Riesgos**

- Crear accesos o carpetas con permisos demasiado amplios
- Arrancar sin contrato

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 10 a 30 € |
| Hipótesis | 20 operaciones/mes; 45,0 min a mano y 10,0 min con revisión; 22 €/h |
| Ahorro estimado | 11,7 h/mes; 257 €/mes brutos |
| Payback (con terceros) | 13,5 meses |

**Indicadores:** Días desde firma hasta arranque; Altas con datos incompletos.

**Ampliaciones posibles:** Solicitud de documentación al cliente; Primera factura programada.

**Sectores:** Agencias de marketing y comunicación, Consultoras y servicios profesionales, Gestorías administrativas, Constructoras y empresas de reformas, Empresas de mantenimiento e instalaciones, Despachos de abogados y otros despachos, Empresas de selección de personal. **Tecnologías:** Make, n8n, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: al ganar la cuenta de Cafés Duna se generan carpeta, 11 tareas y el borrador de bienvenida.

## VEN-11 · Respuesta a solicitudes de portales inmobiliarios

**Índice NODA 64** (Con condiciones) · Complejidad media · Plazo 8 a 16 días laborables

**Problema.** Los interesados de portales escriben a varias agencias y contesta primero quien se lleva la visita.

**Hoy, a mano.** Se leen los avisos del portal, se copia el teléfono y se llama cuando se puede.

**Automatizado.** La solicitud entra al CRM vinculada al inmueble, con respuesta inicial y huecos de visita.

```flujo
inicio: Aviso de portal
paso: Extraer interesado e inmueble
ok: Comprobar que el inmueble sigue disponible
paso: Enviar respuesta inicial aprobada
humano: Agente cualifica y visita
fin: Visita agendada o descartada
```

**Decide una persona.** El agente decide la visita y toda negociación.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Correo de portales; CRM inmobiliario; Make | Referencia del inmueble en cada anuncio; Texto de respuesta aprobado |

| Entradas | Salidas |
|---|---|
| Correos de portales; Cartera de inmuebles | Contacto en CRM; Respuesta; Tarea de llamada |

### Controles y límites

**Validaciones**

- Inmueble activo
- Sin duplicar al mismo interesado
- Sin filtrar solicitantes por características personales

**Excepciones**

- Inmueble ya reservado
- Interesado que pregunta por varios
- Posible fraude de alquiler

**Riesgos**

- Discriminación en la selección de inquilinos
- Cambios de formato del portal que rompan la lectura

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 4.500 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 250 operaciones/mes; 7,0 min a mano y 1,5 min con revisión; 20 €/h |
| Ahorro estimado | 22,9 h/mes; 458 €/mes brutos |
| Payback (con terceros) | 8,0 meses |

**Indicadores:** Minutos hasta primera respuesta; Visitas por solicitud.

**Ampliaciones posibles:** Cruce de demanda con nuevos inmuebles; Ficha de visita firmada.

**Sectores:** Inmobiliarias. **Tecnologías:** API, Make, IA (LLM).

> [!EJEMPLO]
> EJEMPLO FICTICIO: a las 21:40 entra una consulta del piso REF-207 y recibe respuesta con dos horarios.

## VEN-12 · Cruce de demandas y ofertas de inmuebles o vehículos

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 8 a 16 días laborables

**Problema.** Entra un producto que encaja con alguien que preguntó hace semanas y nadie lo relaciona.

**Hoy, a mano.** El agente recuerda, o no, lo que buscaba cada persona.

**Automatizado.** Cada alta se compara con las demandas vivas y propone avisos para que el agente los valide.

```flujo
inicio: Nuevo inmueble o vehículo
paso: Comparar criterios objetivos
humano: Agente selecciona a quién avisar
paso: Enviar ficha autorizada
fin: Interés registrado
```

**Decide una persona.** El agente decide cada envío.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| CRM; Script de cruce; Correo | Demandas registradas con criterios estructurados; Consentimiento para avisos |

| Entradas | Salidas |
|---|---|
| Demandas; Ofertas nuevas | Coincidencias ordenadas; Avisos enviados |

### Controles y límites

**Validaciones**

- Solo criterios del producto y presupuesto declarado
- Demandas caducadas excluidas
- Consentimiento vigente

**Excepciones**

- Precio ligeramente por encima con margen de negociación
- Demanda ambigua de zona
- Producto reservado el mismo día

**Riesgos**

- Saturar al cliente con avisos
- Ofrecer algo no disponible

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.200 € |
| Terceros al mes | 5 a 25 € |
| Hipótesis | 60 operaciones/mes; 25,0 min a mano y 5,0 min con revisión; 20 €/h |
| Ahorro estimado | 20,0 h/mes; 400 €/mes brutos |
| Payback (con terceros) | 8,3 meses |

**Indicadores:** Coincidencias que acaban en visita; Demandas sin actualizar.

**Ampliaciones posibles:** Portal de alertas para el interesado; Informe de demanda insatisfecha.

**Sectores:** Inmobiliarias, Concesionarios y compraventa de vehículos. **Tecnologías:** Python, API. **Demostración:** 08-crm.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un tres dormitorios a 238.000 € se propone a cuatro demandas; la agente avisa a tres.

## VEN-13 · Cuadro comercial semanal automático

**Índice NODA 64** (Con condiciones) · Complejidad baja · Plazo 7 a 14 días laborables

**Problema.** La reunión de ventas empieza reconstruyendo cifras que nadie comparte igual.

**Hoy, a mano.** Cada comercial prepara su hoja y se consolidan la víspera.

**Automatizado.** El CRM alimenta un cuadro con embudo, ofertas paradas y previsión, con definiciones fijas.

```flujo
inicio: Lunes a primera hora
paso: Extraer oportunidades y actividades
ok: Señalar registros incoherentes
paso: Componer cuadro
humano: Equipo revisa y decide acciones
fin: Acuerdos anotados
```

**Decide una persona.** Dirección interpreta y fija prioridades.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| API del CRM; Power Query; Excel o Power BI | Fases del embudo definidas; CRM usado por todo el equipo |

| Entradas | Salidas |
|---|---|
| Oportunidades, importes y fechas | Cuadro semanal; Lista de registros a corregir |

### Controles y límites

**Validaciones**

- Importe y fecha de cierre presentes
- Totales iguales al CRM
- Ofertas sin actividad en 30 días señaladas

**Excepciones**

- Oportunidad compartida
- Cambio de fases del embudo
- Venta sin pasar por el CRM

**Riesgos**

- Cifras de vanidad que oculten la falta de seguimiento
- Comparar personas sin contexto

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 0 a 25 € |
| Hipótesis | 5 operaciones/mes; 150,0 min a mano y 15,0 min con revisión; 26 €/h |
| Ahorro estimado | 11,2 h/mes; 292 €/mes brutos |
| Payback (con terceros) | 10,4 meses |

**Indicadores:** Horas de preparación; Registros incoherentes; Error de previsión.

**Ampliaciones posibles:** Objetivos por línea; Envío resumido a dirección.

**Sectores:** Todos. **Tecnologías:** Power Query, Excel, API. **Demostración:** 12-informe-direccion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el cuadro muestra 12 ofertas sin actividad por 46.000 € y es lo primero que se trata.

# Marketing

Planificación, publicación, medición y bases de contactos con consentimiento.

## MKT-01 · Calendario y programación de publicaciones

**Índice NODA 64** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Se publica a ráfagas, sin aprobación clara y entrando en cada red por separado.

**Hoy, a mano.** Se redacta el mismo día, se sube desde el móvil y se olvida qué se publicó.

**Automatizado.** Un calendario único pasa de borrador a aprobado y programa la publicación en cada canal.

```flujo
inicio: Pieza en borrador
ok: Comprobar imagen, texto y enlace
humano: Aprobar contenido
paso: Programar por canal
fin: Publicada y registrada
```

**Decide una persona.** El responsable aprueba cada pieza y puede detener la cola.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Tabla editorial; Make o herramienta de programación; APIs de redes permitidas | Cuentas profesionales con acceso delegado; Responsable de aprobación |

| Entradas | Salidas |
|---|---|
| Textos, imágenes y fechas | Publicaciones programadas; Historial |

### Controles y límites

**Validaciones**

- Longitud y formato por red
- Enlace que responde
- Derechos de imagen anotados

**Excepciones**

- Noticia que obliga a pausar la campaña
- Permiso de la red caducado
- Persona reconocible sin autorización

**Riesgos**

- Publicar algo inoportuno en automático
- Usar imágenes sin derechos

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.000 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 60 operaciones/mes; 20,0 min a mano y 6,0 min con revisión; 20 €/h |
| Ahorro estimado | 14,0 h/mes; 280 €/mes brutos |
| Payback (con terceros) | 9,6 meses |

**Indicadores:** Publicaciones en fecha; Horas semanales dedicadas.

**Ampliaciones posibles:** Recogida de métricas por pieza; Reutilización de contenidos vigentes.

**Sectores:** Agencias de marketing y comunicación, Comercios y tiendas físicas, Restaurantes y hostelería, Hoteles y alojamientos, Academias y centros de formación. **Tecnologías:** Make, Zapier, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el menú de temporada se programa el viernes para tres canales tras el visto bueno del jefe de sala.

## MKT-02 · Informe de campañas con datos de varias plataformas

**Índice NODA 66** (Con condiciones) · Complejidad media · Plazo 12 a 22 días laborables

**Problema.** Cada informe mensual exige exportar de cuatro plataformas y cuadrar nombres distintos.

**Hoy, a mano.** Se descargan CSV, se pegan en una plantilla y se rehacen los gráficos.

**Automatizado.** Los datos se extraen por API, se unifican métricas y se genera el informe para añadir conclusiones.

```flujo
inicio: Cierre del mes
paso: Extraer gasto y resultados
paso: Homogeneizar campañas y monedas
ok: Cuadrar gasto con factura de la plataforma
humano: Redactar conclusiones
fin: Informe entregado
```

**Decide una persona.** El especialista interpreta y recomienda; no se envía sin revisar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| APIs publicitarias y analíticas; Python o conector; Plantilla de informe | Accesos de solo lectura; Convención de nombres de campaña |

| Entradas | Salidas |
|---|---|
| Métricas de plataformas | Informe por cliente; Alertas de desviación de gasto |

### Controles y límites

**Validaciones**

- Gasto total igual al facturado con margen pequeño
- Periodo idéntico en todas las fuentes
- Métricas con definición escrita

**Excepciones**

- Plataforma que reatribuye datos días después
- Campaña sin convención
- Cambio de API

**Riesgos**

- Sumar conversiones duplicadas entre plataformas
- Conclusiones causales sin base

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.800 a 6.000 € |
| Terceros al mes | 10 a 60 € |
| Hipótesis | 25 operaciones/mes; 150,0 min a mano y 30,0 min con revisión; 26 €/h |
| Ahorro estimado | 50,0 h/mes; 1.300 €/mes brutos |
| Payback (con terceros) | 3,5 meses |

**Indicadores:** Horas por informe; Correcciones pedidas por el cliente.

**Ampliaciones posibles:** Panel en vivo; Aviso de presupuesto consumido.

**Sectores:** Agencias de marketing y comunicación, Comercio electrónico, Hoteles y alojamientos, Concesionarios y compraventa de vehículos. **Tecnologías:** API, Python, Power Query. **Demostración:** 04-informes-excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el informe advierte de que dos plataformas se atribuyen las mismas 9 ventas.

## MKT-03 · Secuencias de correo según interés declarado

**Índice NODA 53** (Con condiciones) · Complejidad baja · Plazo 7 a 15 días laborables

**Problema.** Quien descarga una guía o pide información no vuelve a saber nada.

**Hoy, a mano.** Se envía un boletín igual a todos cuando hay tiempo.

**Automatizado.** Según lo pedido, entra en una secuencia corta con salida inmediata si se da de baja o compra.

```flujo
inicio: Alta con consentimiento
paso: Elegir secuencia por interés
humano: Aprobar textos antes de activarla
paso: Enviar en los intervalos
ok: Retirar al comprar o darse de baja
fin: Contacto derivado a ventas si responde
```

**Decide una persona.** Marketing escribe y aprueba; ventas atiende las respuestas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Plataforma de envío; Make; CRM | Consentimiento registrado con fecha y texto; Contenido útil por interés |

| Entradas | Salidas |
|---|---|
| Formularios y preferencias | Envíos programados; Contactos interesados |

### Controles y límites

**Validaciones**

- Baja en un clic operativa
- Una sola secuencia activa por persona
- Autenticación del dominio correcta

**Excepciones**

- Alta de un competidor o robot
- Cliente actual que recibe texto de captación
- Rebote permanente

**Riesgos**

- Incumplir la normativa de comunicaciones comerciales
- Daño a la reputación del dominio

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 15 a 60 € |
| Hipótesis | 200 operaciones/mes; 3,0 min a mano y 0,3 min con revisión; 20 €/h |
| Ahorro estimado | 9,0 h/mes; 180 €/mes brutos |
| Payback (con terceros) | 20,4 meses |

**Indicadores:** Bajas por envío; Respuestas; Oportunidades generadas.

**Ampliaciones posibles:** Segmentos por comportamiento consentido; Pruebas de asunto.

**Sectores:** Academias y centros de formación, Comercio electrónico, Consultoras y servicios profesionales, Hoteles y alojamientos, Concesionarios y compraventa de vehículos, Empresas de selección de personal. **Tecnologías:** API, Make, Zapier.

> [!EJEMPLO]
> EJEMPLO FICTICIO: quien pide el dossier de inglés B2 recibe tres correos y se detiene al matricularse.

## MKT-04 · Borradores de contenido a partir de material propio

**Índice NODA 50** (Con condiciones) · Complejidad baja · Plazo 7 a 15 días laborables

**Problema.** Hay conocimiento en propuestas y charlas, pero nadie tiene tiempo de convertirlo en artículos.

**Hoy, a mano.** Se empieza de cero ante una página en blanco.

**Automatizado.** Desde documentos propios seleccionados se generan esquema y borradores que un experto reescribe y verifica.

```flujo
inicio: Material propio elegido
paso: Extraer ideas y proponer esquema
paso: Redactar borrador con referencias
humano: Experto verifica y reescribe
humano: Aprobación editorial
fin: Pieza publicada
```

**Decide una persona.** Un experto firma el contenido final.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Gestor de contenidos | Material con derechos de uso; Guía de estilo; Revisor experto |

| Entradas | Salidas |
|---|---|
| Documentos, notas y entrevistas | Borrador anotado; Lista de afirmaciones a comprobar |

### Controles y límites

**Validaciones**

- Cifras con fuente localizable
- Sin datos de clientes identificables
- Revisión de originalidad

**Excepciones**

- Fuentes contradictorias
- Tema con implicaciones legales o sanitarias
- Material confidencial mezclado

**Riesgos**

- Publicar datos inventados
- Contenido genérico que no aporte

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 15 a 50 € |
| Hipótesis | 8 operaciones/mes; 180,0 min a mano y 75,0 min con revisión; 26 €/h |
| Ahorro estimado | 14,0 h/mes; 364 €/mes brutos |
| Payback (con terceros) | 9,2 meses |

**Indicadores:** Piezas publicadas; Correcciones factuales tras publicar.

**Ampliaciones posibles:** Adaptación a redes; Traducción revisada.

**Sectores:** Agencias de marketing y comunicación, Consultoras y servicios profesionales, Industria y talleres de fabricación, Hoteles y alojamientos, Academias y centros de formación. **Tecnologías:** IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: de una charla interna sobre mantenimiento preventivo salen un artículo y cinco publicaciones revisadas.

## MKT-05 · Vigilancia y respuesta a reseñas

**Índice NODA 48** (No todavía) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Las reseñas negativas quedan sin respuesta durante semanas.

**Hoy, a mano.** Alguien mira las fichas de vez en cuando y contesta en caliente.

**Automatizado.** Cada reseña avisa al responsable con un borrador respetuoso para revisar.

```flujo
inicio: Reseña nueva
paso: Clasificar tema y tono
paso: Proponer borrador
humano: Revisar y publicar
ok: Registrar el problema de origen
fin: Reseña atendida
```

**Decide una persona.** Una persona publica todas las respuestas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| API de fichas de negocio o avisos; Make; Modelo de lenguaje | Administración de las fichas; Criterio de tono y de qué no decir |

| Entradas | Salidas |
|---|---|
| Reseñas públicas | Alerta y borrador; Temas recurrentes |

### Controles y límites

**Validaciones**

- Sin confirmar que el autor es paciente o cliente en sectores sensibles
- Sin ofrecer contrapartidas por cambiar la nota
- Plazo de respuesta

**Excepciones**

- Reseña falsa o de competidor
- Acusación grave
- Reseña que menciona a un empleado

**Riesgos**

- Revelar datos al contestar
- Respuestas clónicas que empeoren la imagen

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 40 operaciones/mes; 12,0 min a mano y 4,0 min con revisión; 20 €/h |
| Ahorro estimado | 5,3 h/mes; 107 €/mes brutos |
| Payback (con terceros) | 31,8 meses |

**Indicadores:** Reseñas respondidas en 48 h; Temas repetidos.

**Ampliaciones posibles:** Informe por sede; Procedimiento de denuncia de reseñas falsas.

**Sectores:** Restaurantes y hostelería, Hoteles y alojamientos, Clínicas y centros sanitarios, Clínicas dentales, Talleres mecánicos, Comercios y tiendas físicas. **Tecnologías:** API, Make, IA (LLM).

> [!EJEMPLO]
> EJEMPLO FICTICIO: ante «tardaron una hora», el borrador pide disculpas, sin discutir, y propone hablar en privado.

## MKT-06 · Sincronización de audiencias y bajas entre herramientas

**Índice NODA 55** (Con condiciones) · Complejidad media · Plazo 10 a 18 días laborables

**Problema.** Alguien se da de baja en una herramienta y sigue recibiendo desde otra.

**Hoy, a mano.** Se exportan listas y se cruzan a mano antes de cada campaña.

**Automatizado.** Las preferencias se mantienen en una fuente única y las bajas se propagan a todos los canales.

```flujo
inicio: Cambio de preferencia
paso: Actualizar registro maestro
paso: Propagar a las plataformas
ok: Verificar que se aplicó
humano: Resolver conflictos
fin: Preferencias coherentes
```

**Decide una persona.** El responsable de datos revisa conflictos y peticiones de derechos.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| n8n; CRM y plataforma de envíos; Registro de consentimientos | Identificador común de contacto; Inventario de herramientas que envían |

| Entradas | Salidas |
|---|---|
| Altas, bajas y oposiciones | Listas sincronizadas; Registro de auditoría |

### Controles y límites

**Validaciones**

- La baja siempre gana sobre un alta antigua
- Reintento hasta confirmar
- Recuento periódico entre sistemas

**Excepciones**

- Persona con dos direcciones
- Importación antigua que reactiva bajas
- API con límite de peticiones

**Riesgos**

- Enviar a quien se opuso
- Propagar un borrado masivo por error

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 4.800 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 150 operaciones/mes; 4,0 min a mano y 0,3 min con revisión; 20 €/h |
| Ahorro estimado | 9,2 h/mes; 185 €/mes brutos |
| Payback (con terceros) | 22,5 meses |

**Indicadores:** Quejas por envíos no deseados; Discrepancias entre listas.

**Ampliaciones posibles:** Centro de preferencias; Atención de derechos de protección de datos.

**Sectores:** Comercio electrónico, Agencias de marketing y comunicación, Academias y centros de formación, Concesionarios y compraventa de vehículos. **Tecnologías:** n8n, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una baja desde el boletín se refleja en el CRM y en anuncios personalizados en minutos.

## MKT-07 · Alertas de fallos en web y formularios

**Índice NODA 71** (Prioridad alta) · Complejidad baja · Plazo 3 a 7 días laborables

**Problema.** El formulario de contacto deja de funcionar y se descubre semanas después.

**Hoy, a mano.** Alguien prueba la web cuando nota que no entran solicitudes.

**Automatizado.** Comprobaciones periódicas prueban páginas clave y formularios y avisan si fallan.

```flujo
inicio: Comprobación programada
paso: Cargar páginas y enviar formulario de prueba
ok: Verificar certificado, enlaces y entrega
humano: Técnico corrige el fallo
fin: Incidencia cerrada y registrada
```

**Decide una persona.** Un técnico diagnostica y corrige.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Monitor de disponibilidad; n8n; Buzón de pruebas | Autorización para automatizar pruebas sobre la web; Persona que reciba avisos |

| Entradas | Salidas |
|---|---|
| Lista de páginas y formularios | Alertas; Historial de disponibilidad |

### Controles y límites

**Validaciones**

- Dos fallos consecutivos antes de avisar
- Caducidad del certificado a 21 días
- Entradas de prueba marcadas y excluidas de métricas

**Excepciones**

- Mantenimiento programado
- Captcha que impide la prueba
- Fallo solo en móvil

**Riesgos**

- Contaminar el CRM con pruebas
- Confiar en un monitor que también ha caído

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.500 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 30 operaciones/mes; 10,0 min a mano y 1,0 min con revisión; 24 €/h |
| Ahorro estimado | 4,5 h/mes; 108 €/mes brutos |
| Payback (con terceros) | 22,4 meses |

**Indicadores:** Horas de caída antes de detectarla; Incidencias por mes.

**Ampliaciones posibles:** Revisión de enlaces rotos; Comprobación de velocidad.

**Sectores:** Todos. **Tecnologías:** n8n, API, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un cambio de plugin rompe el envío un sábado y el aviso llega a los 20 minutos.

## MKT-08 · Inscripciones y asistencia a eventos o jornadas

**Índice NODA 53** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Las inscripciones se gestionan por correo y el día del evento no hay lista fiable.

**Hoy, a mano.** Se anota cada inscrito, se envían confirmaciones y se pasa lista en papel.

**Automatizado.** El formulario controla el aforo, confirma, recuerda y registra la asistencia.

```flujo
inicio: Inscripción
ok: Comprobar aforo y duplicado
paso: Confirmar con código
paso: Recordar la víspera
humano: Acreditar en la entrada
fin: Lista de asistencia cerrada
```

**Decide una persona.** El organizador admite excepciones y acredita.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario; Zapier o Make; Hoja o CRM | Aforo y condiciones definidos; Información de protección de datos |

| Entradas | Salidas |
|---|---|
| Datos de inscripción | Confirmaciones; Lista y asistencia real |

### Controles y límites

**Validaciones**

- Aforo no superado
- Menores con autorización del tutor
- Correo verificado

**Excepciones**

- Cambio de sala o fecha
- Acompañante no inscrito
- Lista de espera

**Riesgos**

- Publicar la lista de asistentes
- Usar inscripciones para publicidad sin permiso

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.000 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 150 operaciones/mes; 5,0 min a mano y 0,8 min con revisión; 19 €/h |
| Ahorro estimado | 10,5 h/mes; 200 €/mes brutos |
| Payback (con terceros) | 13,3 meses |

**Indicadores:** Asistencia sobre inscritos; Tiempo de gestión por evento.

**Ampliaciones posibles:** Certificados de asistencia; Encuesta posterior.

**Sectores:** Academias y centros de formación, Centros educativos, Hoteles y alojamientos, Agencias de marketing y comunicación, Industria y talleres de fabricación. **Tecnologías:** Zapier, Make, API. **Demostración:** 11-formularios.

> [!EJEMPLO]
> EJEMPLO FICTICIO: jornada de puertas abiertas con 80 plazas; la inscrita 81 pasa a espera.

## MKT-09 · Actualización de catálogo en web y marketplaces

**Índice NODA 55** (Con condiciones) · Complejidad alta · Plazo 15 a 30 días laborables

**Problema.** Precios y disponibilidad difieren entre la web, el marketplace y la tienda.

**Hoy, a mano.** Se editan las fichas en cada plataforma por separado.

**Automatizado.** Una fuente maestra publica cambios validados en todos los canales.

```flujo
inicio: Cambio en el maestro
ok: Validar precio, stock y campos obligatorios
humano: Aprobar cambios masivos o atípicos
paso: Publicar en canales
ok: Leer de vuelta y comparar
fin: Catálogo coherente
```

**Decide una persona.** El responsable de producto aprueba cambios sensibles.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| APIs de plataformas; n8n; Maestro de productos | Referencia única por producto; Acceso API a cada canal |

| Entradas | Salidas |
|---|---|
| Fichas, precios, stock e imágenes | Publicaciones actualizadas; Informe de rechazos |

### Controles y límites

**Validaciones**

- Variación de precio superior al 15 % requiere aprobación
- Precio nunca cero
- Precio anterior mostrado conforme a normativa de rebajas

**Excepciones**

- Atributos obligatorios distintos por canal
- Imagen rechazada
- Producto exclusivo de un canal

**Riesgos**

- Vender a precio erróneo en todos los canales
- Sobreventa por retraso de sincronización

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.200 a 9.000 € |
| Terceros al mes | 20 a 90 € |
| Hipótesis | 700 operaciones/mes; 4,0 min a mano y 0,5 min con revisión; 19 €/h |
| Ahorro estimado | 40,8 h/mes; 776 €/mes brutos |
| Payback (con terceros) | 9,8 meses |

**Indicadores:** Discrepancias detectadas; Pedidos anulados por falta de stock.

**Ampliaciones posibles:** Descripciones asistidas con revisión; Reglas de precio por canal.

**Sectores:** Comercio electrónico, Comercios y tiendas físicas, Distribuidores y mayoristas, Concesionarios y compraventa de vehículos, Inmobiliarias. **Tecnologías:** API, Python, n8n. **Demostración:** 13-inventario.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un cero de menos en una bicicleta queda retenido para aprobación antes de publicarse.

## MKT-10 · Seguimiento de menciones y novedades del sector

**Índice NODA 54** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** Se llega tarde a cambios normativos, licitaciones o menciones de la marca.

**Hoy, a mano.** Cada uno consulta sus webs cuando puede.

**Automatizado.** Se recogen fuentes autorizadas, se filtran por temas y se envía un boletín interno con enlaces.

```flujo
inicio: Rastreo programado de fuentes
paso: Filtrar y quitar repetidos
paso: Resumir con enlace original
humano: Responsable selecciona lo relevante
fin: Boletín interno
```

**Decide una persona.** Un profesional decide qué importa y verifica antes de actuar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Fuentes RSS y APIs; n8n; Modelo de lenguaje | Lista de fuentes y temas; Respeto a las condiciones de uso de cada fuente |

| Entradas | Salidas |
|---|---|
| Publicaciones de fuentes oficiales y medios | Boletín con enlaces; Histórico consultable |

### Controles y límites

**Validaciones**

- Cada entrada con fuente y fecha
- Fuentes oficiales identificadas como tales
- Sin reproducir textos completos protegidos

**Excepciones**

- Fuente que cambia de formato
- Noticia falsa replicada
- Término ambiguo que trae ruido

**Riesgos**

- Tomar un resumen como texto normativo
- Perder una publicación fuera de las fuentes

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 10 a 30 € |
| Hipótesis | 22 operaciones/mes; 40,0 min a mano y 12,0 min con revisión; 24 €/h |
| Ahorro estimado | 10,3 h/mes; 246 €/mes brutos |
| Payback (con terceros) | 12,1 meses |

**Indicadores:** Alertas útiles sobre enviadas; Tiempo de vigilancia.

**Ampliaciones posibles:** Alertas por cliente afectado; Licitaciones por criterios.

**Sectores:** Agencias de marketing y comunicación, Asesorías fiscales y laborales, Corredurías y agencias de seguros, Industria y talleres de fabricación, Constructoras y empresas de reformas. **Tecnologías:** n8n, IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el boletín destaca una convocatoria de ayudas con enlace al diario oficial para revisarla.

# Recursos humanos

Trámites y documentación de personal. Ninguna decisión sobre personas se toma de forma automática.

## RRH-01 · Alta de personas empleadas con lista de acogida

**Índice NODA 49** (No todavía) · Complejidad baja · Plazo 8 a 16 días laborables

**Problema.** El primer día falta el ordenador, el acceso o un documento firmado.

**Hoy, a mano.** Cada área se entera por un mensaje y actúa a su ritmo.

**Automatizado.** La incorporación dispara tareas con fecha para documentación, equipo, accesos y formación.

```flujo
inicio: Incorporación confirmada
paso: Crear tareas por puesto
paso: Solicitar documentación por canal seguro
humano: Responsable valida accesos
ok: Verificar firmas y formación obligatoria
fin: Primer día preparado
```

**Decide una persona.** RR. HH. y el responsable directo autorizan accesos y resuelven incidencias.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Automate; Formulario seguro; Directorio de usuarios | Plantilla de acogida por puesto; Principio de mínimo privilegio definido |

| Entradas | Salidas |
|---|---|
| Datos de la incorporación | Tareas asignadas; Expediente completo; Estado visible |

### Controles y límites

**Validaciones**

- Accesos solo los del perfil
- Documentación recibida antes del alta
- Formación preventiva programada

**Excepciones**

- Fecha que se adelanta
- Puesto nuevo sin plantilla
- Persona sin correo personal

**Riesgos**

- Conceder permisos de más
- Documentos de identidad en carpetas abiertas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 4 operaciones/mes; 120,0 min a mano y 35,0 min con revisión; 22 €/h |
| Ahorro estimado | 5,7 h/mes; 125 €/mes brutos |
| Payback (con terceros) | 29,2 meses |

**Indicadores:** Tareas completadas antes del primer día; Accesos corregidos.

**Ampliaciones posibles:** Acogida de temporada en lote; Encuesta a los 30 días.

**Sectores:** Todos. **Tecnologías:** Power Automate, API, n8n. **Demostración:** 10-tareas-admin.

> [!EJEMPLO]
> EJEMPLO FICTICIO: para una recepcionista nueva se crean 14 tareas y a tres días del inicio falta solo el uniforme.

## RRH-02 · Baja de empleados y retirada de accesos

**Índice NODA 46** (No todavía) · Complejidad baja · Plazo 7 a 15 días laborables

**Problema.** Cuentas de antiguos empleados siguen activas meses después.

**Hoy, a mano.** Se avisa a informática cuando alguien cae en ello.

**Automatizado.** Al comunicar la baja se listan todos los accesos, se programan las retiradas y se exige evidencia.

```flujo
inicio: Baja comunicada con fecha
paso: Consultar inventario de accesos
paso: Programar revocaciones y traspasos
humano: Responsable confirma qué se conserva
ok: Comprobar cuentas desactivadas
fin: Acta de cierre
```

**Decide una persona.** Una persona autorizada ejecuta o aprueba cada revocación crítica.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Directorio de usuarios; Power Automate; Inventario de accesos | Inventario de sistemas y cuentas; Responsable de cada sistema |

| Entradas | Salidas |
|---|---|
| Fecha de baja y persona | Accesos retirados; Traspaso de archivos y buzón; Acta |

### Controles y límites

**Validaciones**

- Ninguna cuenta activa tras la fecha
- Equipos devueltos registrados
- Contraseñas compartidas rotadas

**Excepciones**

- Salida inmediata no prevista
- Cuenta personal usada para el trabajo
- Sistema sin gestión de usuarios

**Riesgos**

- Borrar datos que deban conservarse
- Acceso residual a información de clientes

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 3 operaciones/mes; 90,0 min a mano y 25,0 min con revisión; 24 €/h |
| Ahorro estimado | 3,2 h/mes; 78 €/mes brutos |
| Payback (con terceros) | 44,9 meses |

**Indicadores:** Cuentas huérfanas; Horas hasta revocar.

**Ampliaciones posibles:** Revisión semestral de permisos; Gestor de contraseñas corporativo.

**Sectores:** Todos. **Tecnologías:** Power Automate, API, Python. **Demostración:** 14-aprobaciones.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el acta muestra que el CRM, el banco de imágenes y el wifi de oficina quedan revocados el mismo día.

## RRH-03 · Solicitud y aprobación de vacaciones y permisos

**Índice NODA 64** (Con condiciones) · Complejidad baja · Plazo 6 a 14 días laborables

**Problema.** Las vacaciones se piden de palabra y los solapes se descubren tarde.

**Hoy, a mano.** Hoja compartida que cada uno edita y el responsable revisa cuando puede.

**Automatizado.** La persona solicita, ve su saldo, el responsable aprueba y el calendario se actualiza.

```flujo
inicio: Solicitud
ok: Comprobar saldo y cobertura mínima
humano: Responsable aprueba o propone otra fecha
paso: Actualizar calendario y saldo
fin: Confirmación a la persona
```

**Decide una persona.** El responsable decide siempre; el sistema informa de saldo y solapes.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario; Power Automate; Calendario compartido | Convenio aplicable y política escrita; Calendario laboral |

| Entradas | Salidas |
|---|---|
| Fechas y tipo de permiso | Calendario de ausencias; Saldos; Registro de decisiones |

### Controles y límites

**Validaciones**

- Saldo suficiente
- Aviso de solape con cobertura mínima
- Festivos locales descontados

**Excepciones**

- Permiso retribuido urgente
- Cambio por baja médica
- Contrato a tiempo parcial

**Riesgos**

- Exponer el motivo de un permiso a compañeros
- Saldos mal calculados según convenio

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 0 a 40 € |
| Hipótesis | 50 operaciones/mes; 10,0 min a mano y 2,0 min con revisión; 22 €/h |
| Ahorro estimado | 6,7 h/mes; 147 €/mes brutos |
| Payback (con terceros) | 20,5 meses |

**Indicadores:** Días hasta respuesta; Solapes no previstos.

**Ampliaciones posibles:** Exportación a nómina; Planificación anual.

**Sectores:** Todos. **Tecnologías:** Power Automate, Make, API. **Demostración:** 14-aprobaciones.

> [!EJEMPLO]
> EJEMPLO FICTICIO: dos cocineros piden la misma semana; el jefe ve el solape y propone alternativa.

## RRH-04 · Control y consolidación del registro de jornada

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 8 a 16 días laborables

**Problema.** Los fichajes incompletos se corrigen a fin de mes sin rastro.

**Hoy, a mano.** Se recogen hojas firmadas y se pasan a Excel.

**Automatizado.** Se consolidan fichajes, se señalan omisiones y cada corrección queda justificada y aceptada.

```flujo
inicio: Fichajes del día
paso: Consolidar y calcular horas
ok: Detectar omisiones y excesos
humano: Persona y responsable confirman correcciones
fin: Registro mensual disponible
```

**Decide una persona.** Ninguna consecuencia se aplica automáticamente; las incidencias se hablan y se corrigen.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Aplicación de fichaje con API; Python; Informe mensual | Sistema de registro conforme a la normativa vigente; Información a la plantilla y representantes |

| Entradas | Salidas |
|---|---|
| Entradas y salidas | Resumen por persona; Incidencias de fichaje |

### Controles y límites

**Validaciones**

- Cada jornada con entrada y salida
- Descanso mínimo entre jornadas
- Correcciones con autor y motivo

**Excepciones**

- Turno que cruza medianoche
- Trabajo fuera del centro
- Olvido reiterado

**Riesgos**

- Vigilancia desproporcionada o geolocalización sin base
- Alterar registros sin trazabilidad

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 0 a 45 € |
| Hipótesis | 600 operaciones/mes; 1,5 min a mano y 0,2 min con revisión; 21 €/h |
| Ahorro estimado | 13,0 h/mes; 273 €/mes brutos |
| Payback (con terceros) | 12,8 meses |

**Indicadores:** Jornadas incompletas; Horas de preparación mensual.

**Ampliaciones posibles:** Envío del resumen a la persona; Alerta preventiva de exceso de horas.

**Sectores:** Todos. **Tecnologías:** API, Python, Excel. **Demostración:** 04-informes-excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un turno sin salida el día 12 aparece al día siguiente, no el 30.

## RRH-05 · Entrega de nóminas y documentos con acceso individual

**Índice NODA 50** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Las nóminas se envían una a una y un adjunto equivocado es una brecha de datos.

**Hoy, a mano.** Se separa el PDF de la gestoría y se adjunta a cada correo.

**Automatizado.** El PDF se divide por persona, se verifica la identidad y se publica en un espacio individual.

```flujo
inicio: PDF conjunto de nóminas
paso: Separar y asociar por identificador
ok: Verificar que cada archivo corresponde a una sola persona
humano: RR. HH. aprueba la publicación
paso: Publicar y avisar
fin: Acuse de descarga registrado
```

**Decide una persona.** RR. HH. revisa el emparejamiento antes de publicar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Script Python; Portal o carpetas individuales; Correo de aviso sin adjunto | Identificador presente en cada nómina; Acceso individual con autenticación |

| Entradas | Salidas |
|---|---|
| PDF de nóminas; Maestro de empleados | Documento por persona; Registro de entrega |

### Controles y límites

**Validaciones**

- Número de documentos igual a plantilla activa
- Identificador coincidente en todas las páginas
- Aviso sin datos salariales

**Excepciones**

- Nómina de dos páginas
- Persona dada de baja con finiquito
- Identificador ilegible

**Riesgos**

- Entregar una nómina a otra persona
- Archivos temporales sin borrar

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.000 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 40 operaciones/mes; 5,0 min a mano y 0,5 min con revisión; 22 €/h |
| Ahorro estimado | 3,0 h/mes; 66 €/mes brutos |
| Payback (con terceros) | 43,8 meses |

**Indicadores:** Errores de entrega; Tiempo mensual.

**Ampliaciones posibles:** Certificados de retenciones; Firma de recibí.

**Sectores:** Todos. **Tecnologías:** Python, API, Power Automate.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 38 nóminas separadas; una sin DNI legible queda apartada para revisión.

## RRH-06 · Organización de candidaturas sin filtrado automático

**Índice NODA 50** (Con condiciones) · Complejidad baja · Plazo 7 a 14 días laborables

**Problema.** Los currículos llegan por portales y correo, se pierden y no se cumple el plazo de borrado.

**Hoy, a mano.** Se guardan en carpetas y se responde a algunos.

**Automatizado.** Cada candidatura se registra, se acusa recibo, se ordena por oferta y se borra al vencer el plazo; la valoración es humana.

```flujo
inicio: Candidatura recibida
paso: Registrar y vincular a la oferta
paso: Enviar acuse e información de datos
humano: Personas revisan y deciden
paso: Aplicar plazo de conservación
fin: Candidatura cerrada o borrada
```

**Decide una persona.** La preselección, entrevista y decisión son íntegramente de personas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Portal o formulario; n8n; Base de candidaturas | Cláusula informativa; Plazo de conservación definido |

| Entradas | Salidas |
|---|---|
| Currículo y datos de contacto | Registro por oferta; Acuses; Borrados documentados |

### Controles y límites

**Validaciones**

- Ninguna puntuación ni descarte automático
- Acceso limitado al equipo de selección
- Fecha de borrado asignada

**Excepciones**

- Candidatura espontánea
- Currículo con datos especialmente protegidos
- Misma persona en dos ofertas

**Riesgos**

- Usar la herramienta para ordenar personas por criterios opacos
- Conservar datos indefinidamente

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 0 a 35 € |
| Hipótesis | 200 operaciones/mes; 4,0 min a mano y 1,0 min con revisión; 20 €/h |
| Ahorro estimado | 10,0 h/mes; 200 €/mes brutos |
| Payback (con terceros) | 15,9 meses |

**Indicadores:** Candidaturas respondidas; Registros fuera de plazo de conservación.

**Ampliaciones posibles:** Agenda de entrevistas; Comunicación de cierre a no seleccionados.

**Sectores:** Empresas de selección de personal, Hoteles y alojamientos, Restaurantes y hostelería, Comercios y tiendas físicas, Logística y almacenaje. **Tecnologías:** API, Make, n8n.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 70 currículos para camarero quedan en una lista por fecha de llegada, sin ranking, y todos reciben acuse.

## RRH-07 · Coordinación de entrevistas

**Índice NODA 58** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Encajar agendas de candidato y entrevistadores cuesta varios mensajes.

**Hoy, a mano.** Se proponen horas por teléfono y se apuntan en calendarios separados.

**Automatizado.** La persona candidata elige entre huecos reales y ambas partes reciben la información.

```flujo
inicio: Persona convocada por decisión humana
paso: Ofrecer huecos comunes
paso: Crear evento y videollamada
ok: Confirmar asistencia
humano: Entrevistar y anotar
fin: Siguiente paso decidido por el equipo
```

**Decide una persona.** Quién se convoca y qué ocurre después lo decide el equipo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Calendario corporativo; Make; Videollamada | Calendarios actualizados; Duración por tipo de entrevista |

| Entradas | Salidas |
|---|---|
| Disponibilidad; Datos de contacto | Citas confirmadas; Recordatorios |

### Controles y límites

**Validaciones**

- Sin solapes
- Invitación sin copiar a otros candidatos
- Accesibilidad preguntada

**Excepciones**

- Reprogramación de última hora
- Candidato sin correo
- Entrevistador ausente

**Riesgos**

- Cruzar datos entre candidatos en invitaciones
- Trato desigual por la herramienta

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 2.700 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 40 operaciones/mes; 15,0 min a mano y 3,0 min con revisión; 22 €/h |
| Ahorro estimado | 8,0 h/mes; 176 €/mes brutos |
| Payback (con terceros) | 13,9 meses |

**Indicadores:** Mensajes por entrevista; Ausencias.

**Ampliaciones posibles:** Guion y ficha para el entrevistador; Encuesta de experiencia.

**Sectores:** Empresas de selección de personal, Consultoras y servicios profesionales, Hoteles y alojamientos, Logística y almacenaje, Industria y talleres de fabricación. **Tecnologías:** API, Make, Zapier.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el candidato elige jueves 11:00 y la sala queda reservada a la vez.

## RRH-08 · Vencimientos de formación, certificados y reconocimientos

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 6 a 14 días laborables

**Problema.** Un carné o curso obligatorio caduca y se detecta en una inspección.

**Hoy, a mano.** Se revisan carpetas cuando hay auditoría.

**Automatizado.** Un registro avisa con antelación y señala quién no puede asignarse a una tarea que lo exige.

```flujo
inicio: Revisión diaria
paso: Calcular vencimientos
paso: Avisar a la persona y responsable
humano: Programar renovación y decidir asignaciones
ok: Adjuntar nuevo justificante
fin: Registro al día
```

**Decide una persona.** El responsable decide la asignación; la herramienta solo advierte.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Lista compartida; Power Automate; Gestor documental | Requisitos por puesto; Fechas de emisión y caducidad |

| Entradas | Salidas |
|---|---|
| Certificados y puestos | Avisos; Informe de cumplimiento |

### Controles y límites

**Validaciones**

- Justificante adjunto para dar por renovado
- Solo aptitud, sin datos médicos
- Aviso a 60 y 15 días

**Excepciones**

- Curso sin fecha de caducidad explícita
- Personal de subcontrata
- Renovación en trámite

**Riesgos**

- Guardar información de salud innecesaria
- Dar por válido un documento no verificado

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.600 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 30 operaciones/mes; 12,0 min a mano y 3,0 min con revisión; 22 €/h |
| Ahorro estimado | 4,5 h/mes; 99 €/mes brutos |
| Payback (con terceros) | 30,9 meses |

**Indicadores:** Personas asignadas con la acreditación vencida; Renovaciones antes de plazo.

**Ampliaciones posibles:** Control de documentación de subcontratas; Bloqueo consultivo en planificación.

**Sectores:** Industria y talleres de fabricación, Constructoras y empresas de reformas, Logística y almacenaje, Transporte de mercancías y viajeros, Empresas de mantenimiento e instalaciones, Talleres mecánicos, Clínicas y centros sanitarios. **Tecnologías:** Excel, Power Automate, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el carné de carretillero de Iván vence en 45 días y se le reserva curso.

## RRH-09 · Consultas frecuentes de la plantilla con fuente citada

**Índice NODA 53** (Con condiciones) · Complejidad media · Plazo 14 a 25 días laborables

**Problema.** RR. HH. responde a diario sobre convenio, turnos y procedimientos.

**Hoy, a mano.** Se busca en PDF largos o se pregunta a quien lo sabe.

**Automatizado.** Un asistente interno responde citando el apartado del documento vigente y deriva lo personal.

```flujo
inicio: Pregunta interna
paso: Buscar en documentos vigentes
ok: Exigir cita localizable
paso: Responder con apartado
humano: RR. HH. atiende casos personales
fin: Consulta cerrada
```

**Decide una persona.** RR. HH. resuelve todo lo que afecte a un caso concreto.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Índice documental; Chat corporativo | Documentos actualizados y sin datos personales; Control de acceso |

| Entradas | Salidas |
|---|---|
| Preguntas; Convenio, manuales y políticas | Respuesta citada; Temas sin documentar |

### Controles y límites

**Validaciones**

- Sin cita no hay respuesta
- No responde sobre otras personas
- Versión del documento visible

**Excepciones**

- Pregunta sobre una situación disciplinaria
- Convenio recién cambiado
- Interpretación jurídica discutible

**Riesgos**

- Dar como definitiva una interpretación errónea
- Registrar consultas sensibles identificadas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 7.500 € |
| Terceros al mes | 15 a 60 € |
| Hipótesis | 120 operaciones/mes; 10,0 min a mano y 3,0 min con revisión; 23 €/h |
| Ahorro estimado | 14,0 h/mes; 322 €/mes brutos |
| Payback (con terceros) | 20,2 meses |

**Indicadores:** Consultas resueltas con fuente; Temas sin documento.

**Ampliaciones posibles:** Formularios enlazados; Versión multilingüe.

**Sectores:** Hoteles y alojamientos, Industria y talleres de fabricación, Logística y almacenaje, Centros educativos, Comercios y tiendas físicas. **Tecnologías:** IA (LLM), RAG. **Demostración:** 07-asistente-documental.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «¿cuántos días por mudanza?» responde con el artículo del convenio y su página.

## RRH-10 · Preparación de incidencias para la nómina

**Índice NODA 44** (No todavía) · Complejidad media · Plazo 10 a 18 días laborables

**Problema.** Horas extra, ausencias y variables llegan en formatos distintos y la nómina se rehace.

**Hoy, a mano.** Cada responsable envía su lista y alguien la transcribe para la gestoría.

**Automatizado.** Las incidencias se recogen en una plantilla validada, se cruzan con el registro y se entregan consolidadas.

```flujo
inicio: Fecha de corte
paso: Recoger variables por responsable
ok: Cruzar con jornada y ausencias aprobadas
humano: RR. HH. valida diferencias
fin: Fichero para la gestoría
```

**Decide una persona.** Una persona valida el fichero completo antes de enviarlo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario; Python; Programa de nómina de la gestoría | Conceptos y códigos acordados con la gestoría; Fecha de corte fija |

| Entradas | Salidas |
|---|---|
| Partes de horas, ausencias y comisiones | Fichero de incidencias; Lista de diferencias |

### Controles y límites

**Validaciones**

- Persona activa en el periodo
- Importe variable dentro de rango habitual
- Sin conceptos sin código

**Excepciones**

- Alta a mitad de mes
- Incidencia del mes anterior
- Embargo comunicado

**Riesgos**

- Pagar de menos o de más
- Datos salariales por correo sin protección

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 4.800 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 90 operaciones/mes; 10,0 min a mano y 3,0 min con revisión; 23 €/h |
| Ahorro estimado | 10,5 h/mes; 242 €/mes brutos |
| Payback (con terceros) | 15,6 meses |

**Indicadores:** Nóminas rectificadas; Días entre corte y envío.

**Ampliaciones posibles:** Importación directa al programa de nómina; Devolución de dudas al responsable.

**Sectores:** Asesorías fiscales y laborales, Gestorías administrativas, Hoteles y alojamientos, Restaurantes y hostelería, Constructoras y empresas de reformas. **Tecnologías:** Excel, Python, API. **Demostración:** 09-conciliacion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 12 horas extra declaradas sin fichaje que las respalde se devuelven al jefe de sala.

# Operaciones

Pedidos, almacén, partes de trabajo, rutas, mantenimiento y calidad.

## OPE-01 · Control de stock con alertas de reposición

**Índice NODA 54** (Con condiciones) · Complejidad media · Plazo 10 a 22 días laborables

**Problema.** Las roturas se descubren al ir a servir y sobra de lo que no rota.

**Hoy, a mano.** Se revisan estanterías y se pide por intuición.

**Automatizado.** Con existencias, consumo y plazo de proveedor se calcula el punto de pedido y se propone la compra.

```flujo
inicio: Movimiento de stock
paso: Actualizar existencias y consumo medio
paso: Calcular punto de reposición
humano: Compras ajusta y confirma pedido
fin: Pedido propuesto enviado
```

**Decide una persona.** Compras aprueba cada pedido y corrige por contexto.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Programa de almacén; Python o Excel; Correo a proveedor | Movimientos registrados en el momento; Inventario inicial contado; Plazos de proveedor |

| Entradas | Salidas |
|---|---|
| Entradas, salidas y recuentos | Alertas; Propuesta de pedido; Artículos sin rotación |

### Controles y límites

**Validaciones**

- Stock nunca negativo sin incidencia
- Recuento cíclico de referencias críticas
- Unidad de compra frente a venta

**Excepciones**

- Estacionalidad o promoción
- Proveedor sin existencias
- Merma no registrada

**Riesgos**

- Pedir de más por datos sucios
- Confiar en existencias teóricas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 6.000 € |
| Terceros al mes | 0 a 35 € |
| Hipótesis | 120 operaciones/mes; 12,0 min a mano y 3,0 min con revisión; 19 €/h |
| Ahorro estimado | 18,0 h/mes; 342 €/mes brutos |
| Payback (con terceros) | 12,9 meses |

**Indicadores:** Roturas por mes; Valor de stock sin rotación; Exactitud del inventario.

**Ampliaciones posibles:** Pedido por API al proveedor; Lectura con código de barras.

**Sectores:** Comercios y tiendas físicas, Distribuidores y mayoristas, Industria y talleres de fabricación, Restaurantes y hostelería, Talleres mecánicos, Comercio electrónico, Logística y almacenaje. **Tecnologías:** Python, Excel, API. **Demostración:** 13-inventario.

> [!EJEMPLO]
> EJEMPLO FICTICIO: quedan 18 filtros con consumo de 4 al día y plazo de 5 días: se propone pedir.

## OPE-02 · Partes de trabajo digitales desde el móvil

**Índice NODA 70** (Prioridad alta) · Complejidad media · Plazo 12 a 25 días laborables

**Problema.** Los partes en papel llegan tarde, ilegibles y la factura se retrasa.

**Hoy, a mano.** El técnico entrega el parte el viernes y oficina lo transcribe.

**Automatizado.** El parte se rellena en el móvil con fotos y firma, y alimenta facturación al cerrarse.

```flujo
inicio: Orden asignada
paso: Registrar tiempos, materiales y fotos
ok: Exigir campos y firma
humano: Oficina revisa antes de facturar
paso: Generar PDF y prefactura
fin: Parte archivado
```

**Decide una persona.** El técnico redacta y oficina valida lo facturable.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario móvil con modo sin conexión; Make o Power Automate; Programa de facturación | Móviles para el equipo; Catálogo de materiales y tarifas |

| Entradas | Salidas |
|---|---|
| Datos del parte, fotos y firma | PDF firmado; Prefactura; Consumo de material |

### Controles y límites

**Validaciones**

- Hora fin posterior a inicio
- Material existente en catálogo
- Firma o motivo de ausencia

**Excepciones**

- Sin cobertura en un sótano
- Cliente que no quiere firmar
- Trabajo en garantía no facturable

**Riesgos**

- Fotografías con personas o datos ajenos
- Pérdida de partes sin sincronizar

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.800 a 6.800 € |
| Terceros al mes | 10 a 70 € |
| Hipótesis | 300 operaciones/mes; 12,0 min a mano y 4,0 min con revisión; 20 €/h |
| Ahorro estimado | 40,0 h/mes; 800 €/mes brutos |
| Payback (con terceros) | 6,3 meses |

**Indicadores:** Días de parte a factura; Partes incompletos; Horas no facturadas.

**Ampliaciones posibles:** Dictado de observaciones; Historial por equipo instalado.

**Sectores:** Empresas de mantenimiento e instalaciones, Constructoras y empresas de reformas, Talleres mecánicos, Transporte de mercancías y viajeros, Consultoras y servicios profesionales. **Tecnologías:** API, Make, Power Automate. **Demostración:** 11-formularios.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el cambio de una bomba queda firmado a las 12:10 y facturable esa misma tarde.

## OPE-03 · Planificación asistida de rutas y visitas

**Índice NODA 51** (Con condiciones) · Complejidad alta · Plazo 20 a 40 días laborables

**Problema.** Las rutas se arman de memoria, con kilómetros de más y franjas incumplidas.

**Hoy, a mano.** El jefe de tráfico ordena las paradas en un mapa cada mañana.

**Automatizado.** Se propone un orden según franjas, capacidad y ubicación que el responsable ajusta.

```flujo
inicio: Pedidos o avisos del día siguiente
paso: Geocodificar y agrupar
paso: Proponer rutas con restricciones
humano: Jefe de tráfico ajusta
paso: Enviar hoja al móvil
fin: Entregas confirmadas
```

**Decide una persona.** El jefe de tráfico decide la ruta final.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Servicio de optimización de rutas; Python; Mapas | Direcciones limpias; Capacidad de vehículos y franjas |

| Entradas | Salidas |
|---|---|
| Paradas, vehículos y turnos | Hojas de ruta; Estimación de llegada |

### Controles y límites

**Validaciones**

- Capacidad no superada
- Tiempos de conducción y descanso respetados
- Direcciones sin geolocalizar señaladas

**Excepciones**

- Calle cortada
- Cliente fuera de franja
- Vehículo averiado

**Riesgos**

- Rutas incompatibles con la normativa de conducción
- Seguimiento excesivo del conductor

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.300 a 12.000 € |
| Terceros al mes | 30 a 150 € |
| Hipótesis | 24 operaciones/mes; 90,0 min a mano y 30,0 min con revisión; 23 €/h |
| Ahorro estimado | 24,0 h/mes; 552 €/mes brutos |
| Payback (con terceros) | 18,7 meses |

**Indicadores:** Kilómetros por entrega; Franjas cumplidas; Minutos de planificación.

**Ampliaciones posibles:** Avisos de llegada al cliente; Prueba de entrega digital.

**Sectores:** Transporte de mercancías y viajeros, Logística y almacenaje, Empresas de mantenimiento e instalaciones, Distribuidores y mayoristas. **Tecnologías:** API, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 42 entregas en 3 furgonetas; el responsable mueve dos porque conoce una zona de carga imposible.

## OPE-04 · Mantenimiento preventivo programado

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 10 a 20 días laborables

**Problema.** Las revisiones se aplazan sin querer y acaban en avería o incumplimiento.

**Hoy, a mano.** Calendario de pared o memoria del encargado.

**Automatizado.** Cada equipo genera órdenes por fecha o uso, con lista de comprobación e historial.

```flujo
inicio: Fecha o contador alcanzado
paso: Crear orden con lista de comprobación
humano: Técnico ejecuta y registra
ok: Verificar puntos obligatorios
fin: Historial actualizado y próxima fecha
```

**Decide una persona.** El técnico certifica el trabajo y el encargado reprograma.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Programa de mantenimiento o lista; Power Automate | Inventario de equipos; Periodicidades del fabricante y normativa aplicable |

| Entradas | Salidas |
|---|---|
| Equipos, horas de uso y calendario | Órdenes; Historial; Cumplimiento del plan |

### Controles y límites

**Validaciones**

- Puntos críticos obligatorios
- Revisión reglamentaria con entidad autorizada cuando proceda
- Sin orden duplicada

**Excepciones**

- Equipo parado o retirado
- Repuesto no disponible
- Contador sin lectura

**Riesgos**

- Dar por hecha una inspección no realizada
- Periodicidades mal cargadas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 0 a 40 € |
| Hipótesis | 80 operaciones/mes; 10,0 min a mano y 3,0 min con revisión; 22 €/h |
| Ahorro estimado | 9,3 h/mes; 205 €/mes brutos |
| Payback (con terceros) | 20,8 meses |

**Indicadores:** Órdenes en plazo; Averías no programadas.

**Ampliaciones posibles:** Lecturas automáticas de sensores; Coste por equipo.

**Sectores:** Industria y talleres de fabricación, Empresas de mantenimiento e instalaciones, Hoteles y alojamientos, Transporte de mercancías y viajeros, Logística y almacenaje, Administradores de fincas. **Tecnologías:** Power Automate, API, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el compresor alcanza 500 horas y se abre la orden de cambio de aceite con repuesto reservado.

## OPE-05 · Recepción de mercancía con comprobación contra pedido

**Índice NODA 61** (Con condiciones) · Complejidad media · Plazo 14 a 28 días laborables

**Problema.** Se firma sin contar y las faltas se descubren semanas después.

**Hoy, a mano.** Se coteja el albarán en papel con el recuerdo del pedido.

**Automatizado.** Se escanea o registra lo recibido y se compara al momento con lo pedido.

```flujo
inicio: Llegada de mercancía
paso: Leer albarán o códigos
ok: Comparar con pedido abierto
humano: Responsable anota faltas y daños
paso: Actualizar stock
fin: Recepción cerrada y reclamación preparada
```

**Decide una persona.** El mozo o responsable acepta, rechaza o acepta con reserva.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Lector de códigos o móvil; Programa de gestión; Python | Pedidos abiertos consultables; Códigos en los artículos o tabla de equivalencias |

| Entradas | Salidas |
|---|---|
| Albarán; Pedido; Lecturas | Stock actualizado; Incidencia al proveedor |

### Controles y límites

**Validaciones**

- Cantidad recibida frente a pedida
- Caducidad mínima en perecederos
- Albarán no registrado antes

**Excepciones**

- Sustitución de referencia por el proveedor
- Palé mixto sin etiqueta
- Entrega sin pedido

**Riesgos**

- Aceptar mercancía por escanear solo el albarán
- Parar la descarga si falla el sistema

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 7.500 € |
| Terceros al mes | 5 a 45 € |
| Hipótesis | 250 operaciones/mes; 10,0 min a mano y 3,5 min con revisión; 19 €/h |
| Ahorro estimado | 27,1 h/mes; 515 €/mes brutos |
| Payback (con terceros) | 10,9 meses |

**Indicadores:** Diferencias detectadas en recepción; Minutos por descarga.

**Ampliaciones posibles:** Ubicación sugerida; Fotografías de daños.

**Sectores:** Distribuidores y mayoristas, Logística y almacenaje, Industria y talleres de fabricación, Comercios y tiendas físicas, Restaurantes y hostelería. **Tecnologías:** OCR, API, Python. **Demostración:** 13-inventario.

> [!EJEMPLO]
> EJEMPLO FICTICIO: llegan 46 cajas de 48; la reclamación sale antes de que el camión abandone el muelle.

## OPE-06 · Trazabilidad de lotes y caducidades

**Índice NODA 46** (No todavía) · VETO: requiere análisis específico antes de un piloto · Complejidad media · Plazo 12 a 25 días laborables

**Problema.** Ante una retirada de producto no se sabe qué lotes entraron ni dónde acabaron.

**Hoy, a mano.** Se guardan etiquetas y se anotan fechas en libretas.

**Automatizado.** Cada lote queda registrado desde la entrada y se avisa de caducidades próximas.

```flujo
inicio: Entrada de lote
paso: Registrar lote y caducidad
paso: Asociar consumos y salidas
ok: Priorizar lo que caduca antes
humano: Responsable decide retirada o uso
fin: Trazabilidad consultable
```

**Decide una persona.** El responsable de calidad decide retiradas y firma registros.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Lectura de etiquetas; Base de lotes; Avisos | Plan de autocontrol vigente; Etiquetado legible |

| Entradas | Salidas |
|---|---|
| Lotes, fechas y movimientos | Alertas de caducidad; Informe de trazabilidad |

### Controles y límites

**Validaciones**

- Lote obligatorio en entradas trazables
- Fecha de caducidad posterior a la entrada
- Salida asignada a un lote existente

**Excepciones**

- Etiqueta dañada
- Elaboración con varios lotes
- Retirada urgente del proveedor

**Riesgos**

- Registros incompletos que no sirvan en una inspección
- Consumir producto caducado por un dato erróneo

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 6.800 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 200 operaciones/mes; 5,0 min a mano y 2,0 min con revisión; 19 €/h |
| Ahorro estimado | 10,0 h/mes; 190 €/mes brutos |
| Payback (con terceros) | 28,6 meses |

**Indicadores:** Merma por caducidad; Tiempo para reconstruir un lote.

**Ampliaciones posibles:** Etiquetas internas impresas; Simulacro de retirada periódico.

**Sectores:** Restaurantes y hostelería, Industria y talleres de fabricación, Distribuidores y mayoristas, Comercios y tiendas físicas, Clínicas y centros sanitarios. **Tecnologías:** Excel, API, Python. **Demostración:** 13-inventario.

> [!EJEMPLO]
> EJEMPLO FICTICIO: ante un aviso del proveedor, en 3 minutos se sabe que el lote L-2291 se usó en dos elaboraciones.

## OPE-07 · Seguimiento de obra con parte diario y fotos

**Índice NODA 63** (Con condiciones) · Complejidad baja · Plazo 10 a 18 días laborables

**Problema.** La oficina conoce el avance y los imprevistos con días de retraso.

**Hoy, a mano.** El encargado manda fotos sueltas por mensajería y llama.

**Automatizado.** Un parte diario estructurado reúne avance, personal, material e incidencias por obra.

```flujo
inicio: Fin de jornada
paso: Rellenar parte y adjuntar fotos
paso: Ordenar por obra y partida
humano: Jefe de obra revisa desviaciones
fin: Diario de obra consultable
```

**Decide una persona.** El jefe de obra valida y decide los extras con el cliente.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Formulario móvil; Gestor documental; Make | Partidas codificadas; Persona que rellene cada día |

| Entradas | Salidas |
|---|---|
| Parte, fotos y albaranes | Diario de obra; Alertas de desviación; Resumen semanal para el cliente |

### Controles y límites

**Validaciones**

- Obra y fecha únicas por parte
- Personal identificado en la contrata
- Fotos con obra asignada

**Excepciones**

- Día sin actividad por lluvia
- Trabajo no presupuestado
- Subcontrata que no informa

**Riesgos**

- Imágenes de trabajadores sin información previa
- Tomar el diario como certificación oficial

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.800 € |
| Terceros al mes | 10 a 50 € |
| Hipótesis | 100 operaciones/mes; 20,0 min a mano y 8,0 min con revisión; 23 €/h |
| Ahorro estimado | 20,0 h/mes; 460 €/mes brutos |
| Payback (con terceros) | 8,1 meses |

**Indicadores:** Obras con parte al día; Extras documentados antes de ejecutarse.

**Ampliaciones posibles:** Comparación con planificación; Dictado por voz.

**Sectores:** Constructoras y empresas de reformas, Empresas de mantenimiento e instalaciones. **Tecnologías:** API, Make, IA (LLM).

> [!EJEMPLO]
> EJEMPLO FICTICIO: una tubería no prevista queda fotografiada y aprobada como extra antes de tapar la zanja.

## OPE-08 · Asignación y aviso de órdenes de servicio

**Índice NODA 59** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Se llama a varios técnicos para saber quién puede ir.

**Hoy, a mano.** El coordinador mira una pizarra y telefonea.

**Automatizado.** Se proponen técnicos por zona, especialidad y carga, y el aviso llega con toda la información.

```flujo
inicio: Aviso validado
paso: Proponer técnico según criterios
humano: Coordinador confirma asignación
paso: Enviar orden al móvil
ok: Verificar aceptación
fin: Cliente informado de la franja
```

**Decide una persona.** El coordinador asigna y puede ignorar la propuesta.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Sistema de órdenes; n8n; Mensajería de empresa | Especialidades y zonas definidas; Agenda del equipo |

| Entradas | Salidas |
|---|---|
| Aviso, ubicación y disponibilidad | Orden asignada; Aviso al cliente |

### Controles y límites

**Validaciones**

- Habilitación del técnico para la especialidad
- Sin solape de franjas
- Sin aceptación en 30 minutos se reasigna

**Excepciones**

- Urgencia que desplaza otra visita
- Técnico incomunicado
- Acceso al inmueble no posible

**Riesgos**

- Reparto injusto por criterios mal definidos
- Enviar datos de acceso al domicilio a quien no va

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 10 a 45 € |
| Hipótesis | 220 operaciones/mes; 8,0 min a mano y 2,0 min con revisión; 21 €/h |
| Ahorro estimado | 22,0 h/mes; 462 €/mes brutos |
| Payback (con terceros) | 8,9 meses |

**Indicadores:** Tiempo de asignación; Segundas visitas; Puntualidad.

**Ampliaciones posibles:** Geolocalización voluntaria durante el servicio; Valoración del cliente.

**Sectores:** Empresas de mantenimiento e instalaciones, Talleres mecánicos, Administradores de fincas, Consultoras y servicios profesionales. **Tecnologías:** n8n, API. **Demostración:** 06-incidencias.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un aviso de calefacción se propone a la técnica de la zona norte con hueco a las 16:00.

## OPE-09 · Control documental de calidad y no conformidades

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 10 a 22 días laborables

**Problema.** Las no conformidades se apuntan y no se cierran; conviven versiones antiguas de procedimientos.

**Hoy, a mano.** Carpetas con «versión final definitiva» y una hoja de incidencias sin dueño.

**Automatizado.** Cada no conformidad tiene responsable, acción y verificación; los documentos se publican con versión única.

```flujo
inicio: No conformidad detectada
paso: Registrar y asignar
humano: Analizar causa y definir acción
paso: Seguir plazos
ok: Verificar eficacia
fin: Cierre documentado
```

**Decide una persona.** Calidad analiza cada desviación, fija la acción correctora y da el cierre.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Lista o base de datos; Power Automate; Gestor documental con versiones | Procedimiento de calidad; Responsables con tiempo asignado |

| Entradas | Salidas |
|---|---|
| Incidencias, auditorías y reclamaciones | Registro de acciones; Indicadores; Documentos vigentes |

### Controles y límites

**Validaciones**

- No se cierra sin verificación por otra persona
- Acción con fecha
- Solo una versión publicada

**Excepciones**

- Causa fuera de la empresa
- No conformidad repetida
- Auditor que pide histórico

**Riesgos**

- Burocracia que desincentive registrar
- Presentar el registro como certificación que no se tiene

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 40 operaciones/mes; 25,0 min a mano y 8,0 min con revisión; 24 €/h |
| Ahorro estimado | 11,3 h/mes; 272 €/mes brutos |
| Payback (con terceros) | 15,0 meses |

**Indicadores:** No conformidades cerradas en plazo; Reincidencias.

**Ampliaciones posibles:** Lecturas obligatorias de procedimientos; Panel para auditoría.

**Sectores:** Industria y talleres de fabricación, Distribuidores y mayoristas, Clínicas y centros sanitarios, Hoteles y alojamientos. **Tecnologías:** Power Automate, API, Excel. **Demostración:** 14-aprobaciones.

> [!EJEMPLO]
> EJEMPLO FICTICIO: tres piezas fuera de cota abren una acción sobre el calibre, verificada dos semanas después.

## OPE-10 · Reservas y sincronización de disponibilidad

**Índice NODA 58** (Con condiciones) · Complejidad alta · Plazo 15 a 30 días laborables

**Problema.** Reservas de varios canales provocan sobreventa o huecos fantasma.

**Hoy, a mano.** Se copian las reservas de cada plataforma a un libro central.

**Automatizado.** Todos los canales actualizan una disponibilidad única y los conflictos se señalan al instante.

```flujo
inicio: Reserva o anulación
paso: Actualizar disponibilidad central
paso: Propagar a canales
ok: Detectar solapes
humano: Recepción resuelve conflictos
fin: Confirmación al cliente
```

**Decide una persona.** Recepción reubica y compensa cuando haya conflicto.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Gestor de canales o API; n8n; Programa de reservas | Canales con API o calendario compartible; Inventario de recursos definido |

| Entradas | Salidas |
|---|---|
| Reservas de canales y teléfono | Calendario único; Confirmaciones |

### Controles y límites

**Validaciones**

- Capacidad no superada
- Identificador externo para no duplicar
- Comprobación periódica contra cada canal

**Excepciones**

- Sincronización con retraso
- Modificación parcial de una reserva
- Grupo que ocupa varios recursos

**Riesgos**

- Sobreventa en picos
- Dependencia de un intermediario

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.200 a 9.000 € |
| Terceros al mes | 20 a 100 € |
| Hipótesis | 400 operaciones/mes; 4,0 min a mano y 0,5 min con revisión; 18 €/h |
| Ahorro estimado | 23,3 h/mes; 420 €/mes brutos |
| Payback (con terceros) | 19,7 meses |

**Indicadores:** Sobreventas; Minutos por reserva; Ocupación.

**Ampliaciones posibles:** Depósito o prepago; Mensaje previo a la llegada.

**Sectores:** Hoteles y alojamientos, Restaurantes y hostelería, Academias y centros de formación, Clínicas y centros sanitarios. **Tecnologías:** API, n8n.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una mesa reservada por teléfono deja de ofrecerse en la plataforma en menos de un minuto.

## OPE-11 · Escandallos y coste de platos o productos

**Índice NODA 53** (Con condiciones) · Complejidad media · Plazo 8 a 18 días laborables

**Problema.** Se venden platos o productos sin saber cuánto margen dejan tras las subidas.

**Hoy, a mano.** Escandallos en hojas que nadie actualiza.

**Automatizado.** Los precios de compra recientes recalculan el coste de cada receta y avisan de márgenes bajos.

```flujo
inicio: Nuevo precio de compra
paso: Actualizar coste de ingredientes
paso: Recalcular recetas y márgenes
ok: Señalar desviaciones
humano: Decidir precio o receta
fin: Carta o tarifa revisada
```

**Decide una persona.** Gerencia decide precios y recetas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Excel o base de datos; Python; Facturas de compra | Recetas con cantidades y mermas; Unidades normalizadas |

| Entradas | Salidas |
|---|---|
| Precios de compra; Recetas; Ventas | Coste y margen por producto; Alertas |

### Controles y límites

**Validaciones**

- Conversión de unidades correcta
- Merma informada
- Ingredientes sin precio reciente señalados

**Excepciones**

- Producto de temporada
- Ingrediente sustituido
- Precio puntual anómalo

**Riesgos**

- Decidir sobre escandallos incompletos
- Alérgenos no sincronizados si cambia la receta

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.500 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 60 operaciones/mes; 20,0 min a mano y 4,0 min con revisión; 22 €/h |
| Ahorro estimado | 16,0 h/mes; 352 €/mes brutos |
| Payback (con terceros) | 9,4 meses |

**Indicadores:** Margen medio; Platos bajo objetivo.

**Ampliaciones posibles:** Matriz de popularidad y margen; Ficha de alérgenos revisada.

**Sectores:** Restaurantes y hostelería, Industria y talleres de fabricación, Comercios y tiendas físicas. **Tecnologías:** Excel, Python. **Demostración:** 04-informes-excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la subida del aguacate deja la tostada por debajo del 65 % de margen bruto objetivo.

## OPE-12 · Seguimiento de envíos y prueba de entrega

**Índice NODA 61** (Con condiciones) · Complejidad media · Plazo 10 a 22 días laborables

**Problema.** Para facturar hay que reunir albaranes firmados que llegan tarde o se pierden.

**Hoy, a mano.** El conductor entrega los papeles al volver y oficina los escanea.

**Automatizado.** La entrega se confirma en el móvil con firma o foto y se vincula al servicio para facturar.

```flujo
inicio: Entrega realizada
paso: Capturar firma, foto y hora
ok: Asociar con el servicio
humano: Revisar entregas con incidencia
paso: Marcar como facturable
fin: Cliente con justificante
```

**Decide una persona.** Tráfico resuelve rechazos y reclamaciones.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Aplicación móvil de reparto; Make; ERP | Servicios identificados con código; Aceptación del cliente de la prueba digital |

| Entradas | Salidas |
|---|---|
| Confirmación del conductor | Prueba de entrega; Lista facturable |

### Controles y límites

**Validaciones**

- Un justificante por servicio
- Hora dentro de la jornada de la ruta
- Incidencia obligatoria si no se entrega

**Excepciones**

- Entrega parcial
- Receptor que no firma
- Móvil sin batería

**Riesgos**

- Recoger DNI o datos de más
- Prueba no admitida en una disputa

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 6.000 € |
| Terceros al mes | 15 a 80 € |
| Hipótesis | 600 operaciones/mes; 3,0 min a mano y 0,8 min con revisión; 19 €/h |
| Ahorro estimado | 22,0 h/mes; 418 €/mes brutos |
| Payback (con terceros) | 11,3 meses |

**Indicadores:** Días de entrega a factura; Entregas sin justificante.

**Ampliaciones posibles:** Portal de consulta para el cliente; Firma con código.

**Sectores:** Transporte de mercancías y viajeros, Logística y almacenaje, Distribuidores y mayoristas. **Tecnologías:** API, Make, OCR.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un palé con golpe se entrega con reserva y foto, visible en oficina al instante.

## OPE-13 · Convocatorias, actas y acuerdos de comunidades

**Índice NODA 45** (No todavía) · Complejidad media · Plazo 12 a 24 días laborables

**Problema.** Preparar juntas, certificar envíos y seguir acuerdos consume semanas al año.

**Hoy, a mano.** Se rehace la convocatoria en un procesador y los acuerdos quedan en el acta sin seguimiento.

**Automatizado.** Se generan convocatoria y documentos desde los datos de la comunidad y cada acuerdo se convierte en tarea.

```flujo
inicio: Fecha de junta fijada
paso: Componer convocatoria y adjuntos
ok: Verificar propietarios, coeficientes y antelación
humano: Administrador revisa y envía
humano: Celebrar junta y validar acta
fin: Acuerdos con responsable y plazo
```

**Decide una persona.** El administrador redacta acuerdos definitivos y firma junto al presidente.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Programa de fincas; Generador documental; Envío con acreditación | Censo y coeficientes al día; Canal de notificación consentido |

| Entradas | Salidas |
|---|---|
| Orden del día, propietarios y cuentas | Convocatorias; Borrador de acta; Tareas de acuerdos |

### Controles y límites

**Validaciones**

- Plazo legal de convocatoria
- Suma de coeficientes igual a 100
- Morosidad tratada según la ley aplicable

**Excepciones**

- Propietario que exige correo postal
- Cambio de titularidad reciente
- Junta extraordinaria urgente

**Riesgos**

- Defecto de convocatoria que permita impugnar
- Difusión de datos de morosos fuera de lo permitido

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.800 a 6.000 € |
| Terceros al mes | 5 a 35 € |
| Hipótesis | 12 operaciones/mes; 120,0 min a mano y 40,0 min con revisión; 22 €/h |
| Ahorro estimado | 16,0 h/mes; 352 €/mes brutos |
| Payback (con terceros) | 13,3 meses |

**Indicadores:** Horas por junta; Acuerdos ejecutados en plazo.

**Ampliaciones posibles:** Voto delegado en línea; Portal del propietario.

**Sectores:** Administradores de fincas. **Tecnologías:** Python, API, IA (LLM).

> [!EJEMPLO]
> EJEMPLO FICTICIO: el acuerdo de reparar la cubierta genera tarea de pedir tres ofertas antes del 30 de abril.

# Excel y datos

Consolidar, limpiar, cruzar e informar sin copiar y pegar.

## DAT-01 · Consolidación de hojas de varias sedes o personas

**Índice NODA 66** (Con condiciones) · Complejidad baja · Plazo 5 a 12 días laborables

**Problema.** Cada sede envía su Excel con columnas distintas y juntar el dato lleva medio día.

**Hoy, a mano.** Copiar y pegar pestaña a pestaña y arreglar formatos.

**Automatizado.** Se leen todos los archivos de una carpeta, se homogeneizan columnas y se genera el consolidado con control de totales.

```flujo
inicio: Archivos en la carpeta del periodo
paso: Leer y mapear columnas
ok: Cuadrar totales por archivo
humano: Corregir filas rechazadas
fin: Consolidado publicado
```

**Decide una persona.** Quien consolida revisa rechazos y pide correcciones al origen.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Query o Python; Carpeta compartida | Plantilla mínima acordada; Carpeta con nombre por periodo |

| Entradas | Salidas |
|---|---|
| Libros Excel o CSV | Tabla consolidada; Informe de filas rechazadas |

### Controles y límites

**Validaciones**

- Suma del consolidado igual a la suma de orígenes
- Todos los archivos esperados presentes
- Tipos de dato por columna

**Excepciones**

- Columna renombrada por una sede
- Celdas combinadas
- Archivo abierto y bloqueado

**Riesgos**

- Perder filas en silencio
- Fórmulas locales convertidas en valores erróneos

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.300 € |
| Terceros al mes | 0 a 10 € |
| Hipótesis | 30 operaciones/mes; 30,0 min a mano y 4,0 min con revisión; 21 €/h |
| Ahorro estimado | 13,0 h/mes; 273 €/mes brutos |
| Payback (con terceros) | 9,7 meses |

**Indicadores:** Horas por consolidación; Filas rechazadas por origen.

**Ampliaciones posibles:** Validación en la plantilla de entrada; Histórico comparativo.

**Sectores:** Todos. **Tecnologías:** Power Query, Python, Excel. **Demostración:** 04-informes-excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: cinco tiendas, una con la fecha como texto; se señalan 8 filas y el resto cuadra al céntimo.

## DAT-02 · Limpieza y normalización de bases de datos

**Índice NODA 56** (Con condiciones) · Complejidad baja · Plazo 6 a 15 días laborables

**Problema.** Teléfonos, provincias y nombres escritos de diez formas impiden filtrar o migrar.

**Hoy, a mano.** Buscar y reemplazar a mano sin saber qué se ha cambiado.

**Automatizado.** Un proceso repetible aplica reglas de limpieza, deja registro y aparta lo que no puede resolver.

```flujo
inicio: Extracción de la base
paso: Perfilar calidad
paso: Aplicar reglas de normalización
humano: Decidir casos apartados
ok: Comparar antes y después
fin: Base limpia con registro de cambios
```

**Decide una persona.** El propietario del dato decide lo ambiguo.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Diccionarios de equivalencias | Copia de la base original; Propietario del dato |

| Entradas | Salidas |
|---|---|
| Tablas de clientes, artículos o proveedores | Datos normalizados; Informe de calidad; Registro de cambios |

### Controles y límites

**Validaciones**

- Mismo número de registros salvo fusiones aprobadas
- Códigos postales coherentes con provincia
- Ningún valor inventado para rellenar

**Excepciones**

- Nombres extranjeros
- Direcciones incompletas
- Códigos con ceros iniciales

**Riesgos**

- Sobrescribir datos correctos
- Trabajar sobre producción sin copia

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 0 a 0 € |
| Hipótesis | 2 operaciones/mes; 600,0 min a mano y 60,0 min con revisión; 22 €/h |
| Ahorro estimado | 18,0 h/mes; 396 €/mes brutos |
| Payback (con terceros) | 7,7 meses |

**Indicadores:** Registros completos y válidos; Errores en envíos o importaciones.

**Ampliaciones posibles:** Validación en el alta; Revisión programada.

**Sectores:** Todos. **Tecnologías:** Python, Power Query. **Demostración:** 05-duplicados.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «MADRID», «Madrid » y «Madird» pasan a un único valor tras confirmar el diccionario.

## DAT-03 · Informe periódico de dirección desde varias fuentes

**Índice NODA 56** (Con condiciones) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** Dirección decide con cifras de hace seis semanas y cada departamento da la suya.

**Hoy, a mano.** Alguien pide datos a todos y monta una presentación.

**Automatizado.** Las fuentes se actualizan solas y el informe se genera con indicadores definidos y comentarios humanos.

```flujo
inicio: Fecha de informe
paso: Extraer ventas, cobros, costes y operación
ok: Cuadrar contra contabilidad
paso: Generar cuadro e incidencias de datos
humano: Responsables comentan desviaciones
fin: Informe enviado
```

**Decide una persona.** Las personas explican causas y deciden; no hay conclusiones automáticas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Conectores o exportaciones; Power Query; Excel o Power BI | Diccionario de indicadores aprobado; Accesos de lectura |

| Entradas | Salidas |
|---|---|
| CRM, facturación, contabilidad y operaciones | Informe PDF o panel; Histórico |

### Controles y límites

**Validaciones**

- Fecha de cada dato visible
- Ventas cuadradas con contabilidad
- Indicadores con fórmula documentada

**Excepciones**

- Cierre contable pendiente
- Cambio de plan de cuentas
- Fuente caída

**Riesgos**

- Demasiados indicadores sin decisión asociada
- Acceso a datos salariales por error

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 7.500 € |
| Terceros al mes | 0 a 40 € |
| Hipótesis | 4 operaciones/mes; 480,0 min a mano y 90,0 min con revisión; 30 €/h |
| Ahorro estimado | 26,0 h/mes; 780 €/mes brutos |
| Payback (con terceros) | 7,0 meses |

**Indicadores:** Horas de preparación; Días desde cierre hasta informe.

**Ampliaciones posibles:** Alertas entre informes; Comparación con presupuesto.

**Sectores:** Todos. **Tecnologías:** Power Query, Python, API, Excel. **Demostración:** 12-informe-direccion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el día 8 llega el cuadro con margen por línea y la nota de que faltan dos facturas de subcontrata.

## DAT-04 · Importación validada de ficheros de terceros

**Índice NODA 56** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Cada proveedor o compañía manda su fichero y las importaciones fallan o meten basura.

**Hoy, a mano.** Se abre, se reordena en Excel y se prueba a importar.

**Automatizado.** Un importador por origen valida, transforma y carga, con informe de rechazos.

```flujo
inicio: Fichero recibido
paso: Detectar origen y versión
ok: Validar estructura y reglas
humano: Revisar rechazos
paso: Cargar en destino
fin: Acuse con recuentos
```

**Decide una persona.** El responsable decide sobre rechazos y altas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Importación o API del destino | Ejemplos de cada formato; Entorno de pruebas |

| Entradas | Salidas |
|---|---|
| CSV, XML, Excel o texto fijo | Registros cargados; Informe de errores |

### Controles y límites

**Validaciones**

- Recuento y suma de control
- Fichero no procesado antes
- Codificación y separador correctos

**Excepciones**

- Proveedor que cambia el formato sin avisar
- Fichero vacío o truncado
- Referencias nuevas

**Riesgos**

- Carga parcial sin posibilidad de revertir
- Sobrescribir datos maestros

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 5.300 € |
| Terceros al mes | 0 a 15 € |
| Hipótesis | 40 operaciones/mes; 25,0 min a mano y 4,0 min con revisión; 21 €/h |
| Ahorro estimado | 14,0 h/mes; 294 €/mes brutos |
| Payback (con terceros) | 13,1 meses |

**Indicadores:** Importaciones correctas a la primera; Tiempo por fichero.

**Ampliaciones posibles:** Recogida automática por SFTP; Aviso si no llega el fichero.

**Sectores:** Distribuidores y mayoristas, Corredurías y agencias de seguros, Comercio electrónico, Logística y almacenaje, Gestorías administrativas, Asesorías fiscales y laborales. **Tecnologías:** Python, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la tarifa llega con el precio en otra columna; se rechaza entera en vez de cargar 3.000 precios mal.

## DAT-05 · Alertas de anomalías en ventas y costes

**Índice NODA 51** (Con condiciones) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Una caja mal cuadrada o un coste disparado se ve al cerrar el mes.

**Hoy, a mano.** Alguien mira el total diario si se acuerda.

**Automatizado.** Se comparan cifras diarias con su patrón y se avisa de desviaciones con el detalle.

```flujo
inicio: Cierre diario
paso: Comparar con histórico por día de la semana
ok: Descartar festivos y promociones conocidas
paso: Avisar con desglose
humano: Responsable investiga
fin: Causa anotada
```

**Decide una persona.** La persona determina la causa; la alerta no acusa a nadie.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Exportación del punto de venta | Un año de histórico; Calendario de promociones y festivos |

| Entradas | Salidas |
|---|---|
| Ventas, devoluciones, descuentos y costes diarios | Alertas explicadas; Registro de causas |

### Controles y límites

**Validaciones**

- Datos completos antes de comparar
- Umbral por tienda o línea
- Máximo de alertas al día

**Excepciones**

- Obras en la calle
- Apertura reciente sin histórico
- Cambio de horario

**Riesgos**

- Falsos positivos que se ignoren
- Interpretarlo como sospecha sobre un empleado

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 60 operaciones/mes; 10,0 min a mano y 2,0 min con revisión; 23 €/h |
| Ahorro estimado | 8,0 h/mes; 184 €/mes brutos |
| Payback (con terceros) | 22,1 meses |

**Indicadores:** Alertas útiles; Días hasta detectar un problema.

**Ampliaciones posibles:** Previsión de demanda simple; Comparativa entre sedes.

**Sectores:** Comercios y tiendas físicas, Restaurantes y hostelería, Hoteles y alojamientos, Comercio electrónico, Distribuidores y mayoristas. **Tecnologías:** Python, API. **Demostración:** 12-informe-direccion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: las anulaciones del martes triplican lo habitual y resultan ser un fallo del datáfono.

## DAT-06 · Generación masiva de documentos personalizados

**Índice NODA 63** (Con condiciones) · Complejidad baja · Plazo 5 a 10 días laborables

**Problema.** Certificados, cartas o anexos se rellenan uno a uno copiando de una hoja.

**Hoy, a mano.** Combinar correspondencia a medias y revisar nombres en cada archivo.

**Automatizado.** Desde la tabla se generan PDF nombrados, se verifican y se entregan individualmente.

```flujo
inicio: Tabla aprobada
ok: Comprobar campos obligatorios
paso: Generar un documento por fila
humano: Revisar muestra y aprobar lote
paso: Entregar o archivar
fin: Registro de emisión
```

**Decide una persona.** Quien firma revisa la muestra y autoriza el lote.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Plantilla documental; Python o Power Automate | Plantilla revisada; Datos en formato tabular |

| Entradas | Salidas |
|---|---|
| Tabla de datos; Plantilla | PDF individuales; Registro de emisión |

### Controles y límites

**Validaciones**

- Ningún marcador sin sustituir
- Número de documentos igual a filas válidas
- Nombre de archivo sin datos sensibles

**Excepciones**

- Nombres muy largos que descuadran
- Dato ausente
- Reemisión de un documento corregido

**Riesgos**

- Datos de una persona en el documento de otra
- Certificar información no verificada

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.000 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 150 operaciones/mes; 6,0 min a mano y 0,6 min con revisión; 20 €/h |
| Ahorro estimado | 13,5 h/mes; 270 €/mes brutos |
| Payback (con terceros) | 9,4 meses |

**Indicadores:** Documentos rehechos; Tiempo por lote.

**Ampliaciones posibles:** Firma electrónica; Envío con acceso individual.

**Sectores:** Centros educativos, Academias y centros de formación, Gestorías administrativas, Administradores de fincas, Corredurías y agencias de seguros, Empresas de selección de personal. **Tecnologías:** Python, Power Automate, Excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 95 certificados de asistencia generados; dos sin DNI quedan fuera y listados.

## DAT-07 · Copias de seguridad verificadas de datos operativos

**Índice NODA 59** (Con condiciones) · Complejidad baja · Plazo 5 a 12 días laborables

**Problema.** Se confía en la nube y nunca se ha probado a recuperar un archivo o una base.

**Hoy, a mano.** Copias ocasionales a un disco sin revisar.

**Automatizado.** Se programan copias cifradas fuera del sistema, se comprueban y se ensaya la restauración.

```flujo
inicio: Horario programado
paso: Exportar datos de cada sistema
paso: Cifrar y copiar a destino separado
ok: Verificar integridad y tamaño
humano: Probar restauración periódica
fin: Informe de copias
```

**Decide una persona.** Un responsable ensaya la recuperación y conserva las claves.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python o herramienta de copia; Almacenamiento cifrado; n8n para avisos | Inventario de sistemas y plazos de retención; Custodia de la clave de cifrado |

| Entradas | Salidas |
|---|---|
| Bases, documentos y configuraciones de flujos | Copias versionadas; Informe; Alertas de fallo |

### Controles y límites

**Validaciones**

- Suma de comprobación
- Tamaño anómalo alerta
- Restauración de prueba trimestral documentada

**Excepciones**

- Cuota de almacenamiento llena
- API de exportación limitada
- Clave perdida

**Riesgos**

- Copias ilegibles cuando se necesitan
- Copia sin cifrar con datos personales

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.800 € |
| Terceros al mes | 5 a 30 € |
| Hipótesis | 30 operaciones/mes; 15,0 min a mano y 2,0 min con revisión; 23 €/h |
| Ahorro estimado | 6,5 h/mes; 150 €/mes brutos |
| Payback (con terceros) | 21,6 meses |

**Indicadores:** Copias correctas; Tiempo real de restauración.

**Ampliaciones posibles:** Copia inmutable frente a secuestro de datos; Plan de recuperación escrito.

**Sectores:** Todos. **Tecnologías:** n8n, Python, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el ensayo descubre que la base de citas no incluía los adjuntos y se corrige.

## DAT-08 · Cuadre de caja y cobros por canal

**Índice NODA 65** (Con condiciones) · Complejidad baja · Plazo 7 a 14 días laborables

**Problema.** Efectivo, tarjeta y plataformas no cuadran con las ventas y se revisa de noche.

**Hoy, a mano.** Se suman tiques y liquidaciones con calculadora.

**Automatizado.** Se cruzan ventas del punto de venta con liquidaciones y arqueo, y solo se revisan diferencias.

```flujo
inicio: Cierre de turno o día
paso: Leer ventas, datáfono y plataformas
ok: Comparar por medio de pago
humano: Justificar diferencias
fin: Cierre firmado
```

**Decide una persona.** El encargado justifica y firma el cierre.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Punto de venta; Ficheros de liquidación; Excel o Python | Exportación del punto de venta; Liquidaciones descargables |

| Entradas | Salidas |
|---|---|
| Ventas, arqueo y liquidaciones | Hoja de cierre; Diferencias acumuladas |

### Controles y límites

**Validaciones**

- Comisiones separadas del importe bruto
- Fondo de caja constante
- Liquidación identificada por fecha de venta

**Excepciones**

- Propinas con tarjeta
- Liquidación que llega dos días después
- Devolución en otro medio

**Riesgos**

- Atribuir descuadres a una persona sin evidencia
- Errores de fecha entre venta y abono

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.800 € |
| Terceros al mes | 0 a 20 € |
| Hipótesis | 30 operaciones/mes; 25,0 min a mano y 6,0 min con revisión; 19 €/h |
| Ahorro estimado | 9,5 h/mes; 180 €/mes brutos |
| Payback (con terceros) | 16,7 meses |

**Indicadores:** Días con diferencia; Minutos de cierre.

**Ampliaciones posibles:** Asiento diario propuesto; Comisiones por plataforma.

**Sectores:** Restaurantes y hostelería, Comercios y tiendas físicas, Hoteles y alojamientos, Clínicas dentales, Talleres mecánicos. **Tecnologías:** Excel, Python, API. **Demostración:** 09-conciliacion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: faltan 23,50 € que corresponden a un abono de reparto pendiente de liquidar.

## DAT-09 · Conversión de PDF tabulares a datos

**Índice NODA 58** (Con condiciones) · Complejidad media · Plazo 6 a 14 días laborables

**Problema.** Tarifas, listados y mediciones llegan en PDF y se transcriben.

**Hoy, a mano.** Se teclean tablas completas o se pega y se arregla columna a columna.

**Automatizado.** Se extraen las tablas, se comprueban sumas y se entrega una hoja editable.

```flujo
inicio: PDF recibido
paso: Extraer tablas
ok: Comprobar totales y número de filas
humano: Revisar celdas dudosas
fin: Hoja lista para usar
```

**Decide una persona.** Una persona revisa marcas y valida antes de usar precios.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python (extracción de tablas); OCR para escaneados | Ejemplos representativos; Totales impresos para contrastar |

| Entradas | Salidas |
|---|---|
| PDF nativo o escaneado | Excel o CSV; Marcas de celdas a revisar |

### Controles y límites

**Validaciones**

- Sumas iguales a las del documento
- Columnas numéricas sin texto
- Cabeceras repetidas eliminadas

**Excepciones**

- Tablas partidas entre páginas
- Celdas combinadas
- Sellos sobre cifras

**Riesgos**

- Desplazamiento de columnas inadvertido
- Decimales mal interpretados

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 40 operaciones/mes; 35,0 min a mano y 6,0 min con revisión; 20 €/h |
| Ahorro estimado | 19,3 h/mes; 387 €/mes brutos |
| Payback (con terceros) | 8,2 meses |

**Indicadores:** Celdas corregidas; Minutos por documento.

**Ampliaciones posibles:** Comparación entre versiones de tarifa; Carga directa al sistema.

**Sectores:** Corredurías y agencias de seguros, Distribuidores y mayoristas, Administradores de fincas, Gestorías administrativas, Constructoras y empresas de reformas. **Tecnologías:** Python, OCR.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una medición de 14 páginas se convierte y se detecta que la página 9 no suma.

## DAT-10 · Comparación de presupuestos de proveedores

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 8 a 15 días laborables

**Problema.** Las ofertas tienen partidas y unidades distintas y comparar lleva horas.

**Hoy, a mano.** Se rehace un cuadro comparativo a mano.

**Automatizado.** Las ofertas se normalizan a las mismas partidas y se señalan exclusiones y diferencias.

```flujo
inicio: Ofertas recibidas
paso: Extraer partidas y condiciones
paso: Alinear a partidas comunes
humano: Técnico confirma equivalencias
fin: Cuadro comparativo con exclusiones
```

**Decide una persona.** La adjudicación la decide el comprador o la comunidad.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Excel; Extracción asistida; Plantilla de petición de oferta | Petición de oferta con partidas definidas; Persona con criterio técnico |

| Entradas | Salidas |
|---|---|
| Presupuestos en PDF o Excel | Comparativa; Preguntas pendientes a cada proveedor |

### Controles y límites

**Validaciones**

- Unidades homogéneas
- Impuestos comparados en la misma base
- Partidas sin ofertar visibles

**Excepciones**

- Oferta a tanto alzado
- Alternativa de material
- Condiciones de pago distintas

**Riesgos**

- Elegir por precio ignorando exclusiones
- Equivalencias mal asignadas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 5 a 30 € |
| Hipótesis | 12 operaciones/mes; 120,0 min a mano y 35,0 min con revisión; 26 €/h |
| Ahorro estimado | 17,0 h/mes; 442 €/mes brutos |
| Payback (con terceros) | 7,2 meses |

**Indicadores:** Horas por comparativa; Extras no previstos tras adjudicar.

**Ampliaciones posibles:** Histórico de precios por partida; Evaluación de proveedores.

**Sectores:** Constructoras y empresas de reformas, Hoteles y alojamientos, Administradores de fincas, Industria y talleres de fabricación, Restaurantes y hostelería. **Tecnologías:** Excel, Python, IA (LLM).

> [!EJEMPLO]
> EJEMPLO FICTICIO: la oferta más barata no incluye andamios y deja de serlo al añadirlos.

## DAT-11 · Panel de rentabilidad por cliente o proyecto

**Índice NODA 59** (Con condiciones) · Complejidad baja · Plazo 10 a 22 días laborables

**Problema.** Hay clientes que consumen más horas de las que pagan y no se sabe cuáles.

**Hoy, a mano.** Se estima a ojo al renovar.

**Automatizado.** Horas imputadas, gastos y facturación se cruzan para mostrar margen por cliente.

```flujo
inicio: Cierre semanal o mensual
paso: Reunir horas, gastos y facturas
ok: Señalar horas sin proyecto
paso: Calcular margen
humano: Dirección decide renegociar o ajustar
fin: Acciones anotadas
```

**Decide una persona.** Dirección interpreta antes de actuar con el cliente.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Control de horas; Facturación; Power Query | Imputación de horas constante; Coste hora interno por perfil |

| Entradas | Salidas |
|---|---|
| Partes de horas, gastos y facturas | Margen por cliente y proyecto; Alertas de presupuesto de horas |

### Controles y límites

**Validaciones**

- Total de horas frente a jornada
- Facturas asignadas a un proyecto
- Coste hora revisado anualmente

**Excepciones**

- Cuota fija con picos estacionales
- Trabajo interno
- Proyecto a éxito

**Riesgos**

- Usarlo para vigilar personas
- Conclusiones con imputación incompleta

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 0 a 40 € |
| Hipótesis | 4 operaciones/mes; 300,0 min a mano y 45,0 min con revisión; 30 €/h |
| Ahorro estimado | 17,0 h/mes; 510 €/mes brutos |
| Payback (con terceros) | 7,9 meses |

**Indicadores:** Clientes bajo margen objetivo; Horas sin imputar.

**Ampliaciones posibles:** Alerta al 80 % de la bolsa; Base para nuevos presupuestos.

**Sectores:** Agencias de marketing y comunicación, Consultoras y servicios profesionales, Despachos de abogados y otros despachos, Constructoras y empresas de reformas, Empresas de mantenimiento e instalaciones. **Tecnologías:** Power Query, API, Excel. **Demostración:** 04-informes-excel.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una cuenta de 900 € al mes consume 31 horas y queda por debajo del coste.

# Inteligencia artificial aplicada

Lectura de documentos, búsqueda con fuentes, borradores y agentes acotados, siempre con revisión humana.

## IAA-01 · Asistente sobre documentación interna con citas (RAG)

**Índice NODA 55** (Con condiciones) · Complejidad alta · Plazo 20 a 40 días laborables

**Problema.** La información existe en manuales y contratos, pero encontrarla cuesta más que preguntar a un compañero.

**Hoy, a mano.** Búsqueda por nombre de archivo y lectura de documentos largos.

**Automatizado.** Se pregunta en lenguaje natural y se obtiene la respuesta con documento y apartado.

```flujo
inicio: Pregunta del usuario
ok: Aplicar permisos sobre documentos
paso: Recuperar fragmentos
paso: Redactar respuesta citada
humano: Usuario verifica en la fuente
fin: Respuesta valorada
```

**Decide una persona.** El usuario contrasta la cita; las decisiones no se delegan al asistente.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Índice vectorial; Gestor documental | Documentos vigentes y ordenados; Permisos por colección; Preguntas de prueba con respuesta conocida |

| Entradas | Salidas |
|---|---|
| Documentos internos; Preguntas | Respuestas con citas; Registro de preguntas sin respuesta |

### Controles y límites

**Validaciones**

- Cada afirmación respaldada por un fragmento
- Permisos comprobados antes de recuperar
- Batería de preguntas de control tras cada cambio

**Excepciones**

- Documentos contradictorios
- Escaneado sin texto
- Instrucciones ocultas dentro de un documento

**Riesgos**

- Filtrar información a quien no tiene acceso
- Respuesta verosímil pero falsa

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.300 a 12.000 € |
| Terceros al mes | 25 a 150 € |
| Hipótesis | 400 operaciones/mes; 10,0 min a mano y 3,0 min con revisión; 24 €/h |
| Ahorro estimado | 46,7 h/mes; 1.120 €/mes brutos |
| Payback (con terceros) | 8,4 meses |

**Indicadores:** Aciertos en la batería de control; Preguntas sin fuente; Uso semanal.

**Ampliaciones posibles:** Sincronización automática de cambios; Acceso desde el chat de empresa.

**Sectores:** Todos. **Tecnologías:** RAG, IA (LLM), Python. **Demostración:** 07-asistente-documental.

> [!EJEMPLO]
> EJEMPLO FICTICIO: «¿qué garantía tiene la instalación?» devuelve «24 meses», contrato tipo, cláusula 7.

## IAA-02 · Agente acotado para preparar expedientes

**Índice NODA 44** (No todavía) · Complejidad alta · Plazo 25 a 50 días laborables

**Problema.** Reunir datos de cinco sitios para abrir un expediente ocupa la mayor parte del trabajo previo.

**Hoy, a mano.** Se abren programas, se copian datos y se redacta un resumen.

**Automatizado.** Un agente con herramientas limitadas reúne información, prepara el borrador y se detiene antes de cualquier acción.

```flujo
inicio: Encargo nuevo
paso: Planificar pasos permitidos
paso: Consultar sistemas en modo lectura
ok: Registrar cada llamada y su resultado
humano: Aprobar el borrador y las acciones
fin: Expediente preparado
```

**Decide una persona.** Una persona revisa la traza y ejecuta o aprueba cualquier envío o cambio.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje con llamada a herramientas; APIs de solo lectura; Registro de auditoría | Lista cerrada de herramientas; Límite de pasos y de coste; Casos de prueba |

| Entradas | Salidas |
|---|---|
| Solicitud y referencias | Expediente borrador; Traza de acciones; Dudas para la persona |

### Controles y límites

**Validaciones**

- Sin permisos de escritura sin aprobación
- Máximo de pasos por ejecución
- Datos del borrador enlazados a su origen

**Excepciones**

- Sistema que no responde
- Encargo fuera del alcance
- Texto adjunto que intenta dar órdenes

**Riesgos**

- Actuar más allá del encargo
- Coste de consumo descontrolado
- Fuga de datos entre expedientes

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 6.800 a 14.300 € |
| Terceros al mes | 30 a 180 € |
| Hipótesis | 80 operaciones/mes; 35,0 min a mano y 10,0 min con revisión; 25 €/h |
| Ahorro estimado | 33,3 h/mes; 833 €/mes brutos |
| Payback (con terceros) | 14,5 meses |

**Indicadores:** Expedientes aceptados sin correcciones; Intervenciones; Coste por ejecución.

**Ampliaciones posibles:** Más herramientas tras evaluar; Aprobación desde el móvil.

**Sectores:** Gestorías administrativas, Corredurías y agencias de seguros, Despachos de abogados y otros despachos, Administradores de fincas. **Tecnologías:** IA (LLM), API, n8n. **Demostración:** 15-agente.

> [!EJEMPLO]
> EJEMPLO FICTICIO: ante un siniestro, el agente reúne póliza, recibos y fotos y señala que el último recibo figura devuelto.

## IAA-03 · Lectura de imágenes de daños o estado con revisión

**Índice NODA 43** (No todavía) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** Describir fotos para partes e informes es lento y desigual.

**Hoy, a mano.** El perito o técnico mira cada foto y redacta la descripción.

**Automatizado.** Un modelo multimodal propone descripción y elementos visibles que el profesional corrige.

```flujo
inicio: Fotos del caso
ok: Comprobar nitidez y encuadre
paso: Proponer descripción y zonas
humano: Profesional valida y valora
fin: Informe con fotos anotadas
```

**Decide una persona.** El profesional determina daño, causa e importe.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo multimodal; Formulario de captura | Protocolo de fotografías; Base jurídica y contrato con el proveedor |

| Entradas | Salidas |
|---|---|
| Fotografías; Datos del caso | Descripción propuesta; Informe validado |

### Controles y límites

**Validaciones**

- Número mínimo de vistas
- Matrículas y caras difuminadas si no son necesarias
- Ninguna valoración económica automática

**Excepciones**

- Daño interno no visible
- Foto de otro objeto
- Imagen manipulada o reutilizada

**Riesgos**

- Que se tome la propuesta como peritaje
- Sesgo hacia daños superficiales

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 9.000 € |
| Terceros al mes | 20 a 120 € |
| Hipótesis | 150 operaciones/mes; 14,0 min a mano y 6,0 min con revisión; 24 €/h |
| Ahorro estimado | 20,0 h/mes; 480 €/mes brutos |
| Payback (con terceros) | 15,9 meses |

**Indicadores:** Correcciones por informe; Minutos de redacción.

**Ampliaciones posibles:** Comparación entre entrada y salida de vehículo; Dictado de observaciones.

**Sectores:** Corredurías y agencias de seguros, Talleres mecánicos, Concesionarios y compraventa de vehículos, Logística y almacenaje, Constructoras y empresas de reformas. **Tecnologías:** IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: propone «arañazo en aleta delantera derecha»; el jefe de taller añade el faro fisurado.

## IAA-04 · Revisión asistida de contratos contra una lista propia

**Índice NODA 40** (No todavía) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** Se firma sin advertir cláusulas de renovación, penalización o responsabilidad.

**Hoy, a mano.** Lectura completa cuando hay tiempo; a veces solo el precio.

**Automatizado.** El documento se contrasta con una lista de puntos y se señalan cláusulas presentes, ausentes o distintas.

```flujo
inicio: Contrato recibido
paso: Extraer cláusulas clave
paso: Comparar con la lista de referencia
humano: Profesional revisa y decide
fin: Nota de revisión archivada
```

**Decide una persona.** La valoración jurídica y la negociación son del profesional.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Lista de control versionada | Lista de puntos definida por un profesional del Derecho; Confidencialidad contractual con el proveedor |

| Entradas | Salidas |
|---|---|
| Contrato en PDF o Word | Cuadro de cláusulas con cita; Puntos ausentes |

### Controles y límites

**Validaciones**

- Cada hallazgo con texto literal y página
- Declarar lo no encontrado
- Sin redacción final automática

**Excepciones**

- Contrato escaneado torcido
- Anexos que modifican el cuerpo
- Idioma distinto

**Riesgos**

- Falsa sensación de revisión completa
- Secreto profesional comprometido

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 9.000 € |
| Terceros al mes | 20 a 100 € |
| Hipótesis | 30 operaciones/mes; 45,0 min a mano y 15,0 min con revisión; 30 €/h |
| Ahorro estimado | 15,0 h/mes; 450 €/mes brutos |
| Payback (con terceros) | 16,7 meses |

**Indicadores:** Puntos detectados frente a revisión manual; Minutos por contrato.

**Ampliaciones posibles:** Comparación entre versiones; Registro de plazos extraídos.

**Sectores:** Despachos de abogados y otros despachos, Inmobiliarias, Constructoras y empresas de reformas, Consultoras y servicios profesionales, Administradores de fincas. **Tecnologías:** IA (LLM), RAG. **Demostración:** 07-asistente-documental.

> [!EJEMPLO]
> EJEMPLO FICTICIO: se señala una renovación tácita anual con preaviso de 90 días en la página 11.

## IAA-05 · Extracción de datos de formularios manuscritos

**Índice NODA 53** (Con condiciones) · Complejidad media · Plazo 15 a 30 días laborables

**Problema.** Hojas rellenadas a mano se transcriben semanas después.

**Hoy, a mano.** Una persona teclea cada campo descifrando la letra.

**Automatizado.** Se digitaliza, se extraen campos con nivel de confianza y se verifican los dudosos junto a la imagen.

```flujo
inicio: Hoja escaneada
paso: Reconocer campos
ok: Aplicar formatos y listas válidas
humano: Verificar dudosos viendo el recorte
fin: Datos cargados con imagen asociada
```

**Decide una persona.** Toda cifra o dato crítico dudoso lo confirma una persona.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Servicio de reconocimiento de escritura; Pantalla de verificación | Formulario con casillas estables; Valoración de protección de datos si hay salud o menores |

| Entradas | Salidas |
|---|---|
| Imágenes de formularios | Registros estructurados; Imagen vinculada |

### Controles y límites

**Validaciones**

- Fechas posibles
- Valores dentro de listas cerradas
- Doble comprobación en campos críticos

**Excepciones**

- Tachaduras
- Anotaciones fuera de casilla
- Modelo antiguo de impreso

**Riesgos**

- Error de lectura en un dato sensible
- Imágenes retenidas sin necesidad

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 4.000 a 8.300 € |
| Terceros al mes | 20 a 110 € |
| Hipótesis | 500 operaciones/mes; 4,0 min a mano y 1,5 min con revisión; 19 €/h |
| Ahorro estimado | 20,8 h/mes; 396 €/mes brutos |
| Payback (con terceros) | 18,6 meses |

**Indicadores:** Campos corregidos; Días de retraso en la carga.

**Ampliaciones posibles:** Sustituir el papel por formulario digital; Controles de calidad por lote.

**Sectores:** Clínicas y centros sanitarios, Centros educativos, Logística y almacenaje, Industria y talleres de fabricación. **Tecnologías:** OCR, IA (LLM). **Demostración:** 01-facturas.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un «7» leído con baja confianza se muestra recortado y resulta ser un «1».

## IAA-06 · Traducción de comunicaciones y fichas con glosario

**Índice NODA 55** (Con condiciones) · Complejidad baja · Plazo 6 a 12 días laborables

**Problema.** Traducir cartas, fichas y avisos se retrasa o sale con términos inconsistentes.

**Hoy, a mano.** Se usa un traductor gratuito frase a frase.

**Automatizado.** Traducción en lote respetando glosario y formato, con revisión según la criticidad.

```flujo
inicio: Texto origen aprobado
paso: Traducir con glosario
ok: Conservar cifras, unidades y variables
humano: Revisar textos críticos
fin: Versiones publicadas
```

**Decide una persona.** Una persona competente revisa lo legal, sanitario y de seguridad.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Servicio de traducción o modelo; Glosario; Gestor de contenidos | Glosario inicial; Clasificación de textos por criticidad |

| Entradas | Salidas |
|---|---|
| Textos y glosario | Traducciones versionadas |

### Controles y límites

**Validaciones**

- Cifras idénticas al original
- Términos del glosario aplicados
- Alérgenos y seguridad siempre revisados por persona

**Excepciones**

- Juegos de palabras comerciales
- Texto legal
- Idioma sin revisor disponible

**Riesgos**

- Error en un alérgeno o instrucción peligrosa
- Publicar sin revisar un idioma que nadie entiende

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.800 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 100 operaciones/mes; 15,0 min a mano y 4,0 min con revisión; 22 €/h |
| Ahorro estimado | 18,3 h/mes; 403 €/mes brutos |
| Payback (con terceros) | 7,5 meses |

**Indicadores:** Horas por lote; Correcciones de revisores.

**Ampliaciones posibles:** Memoria de traducción; Publicación multicanal.

**Sectores:** Hoteles y alojamientos, Comercio electrónico, Industria y talleres de fabricación, Transporte de mercancías y viajeros, Restaurantes y hostelería. **Tecnologías:** IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la carta se traduce a tres idiomas y «contiene frutos secos» se marca para verificación.

## IAA-07 · Análisis de comentarios y motivos de contacto

**Índice NODA 46** (No todavía) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Cientos de comentarios abiertos quedan sin leer y los problemas se repiten.

**Hoy, a mano.** Lectura de una muestra y conclusiones por impresión.

**Automatizado.** Los textos se agrupan por tema con ejemplos literales y evolución mensual.

```flujo
inicio: Exportación de comentarios
paso: Anonimizar
paso: Clasificar por temas
humano: Validar temas y muestra
fin: Informe con citas y tendencia
```

**Decide una persona.** El equipo valida la clasificación y decide acciones.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Modelo de lenguaje; Informe | Volumen suficiente de textos; Taxonomía inicial |

| Entradas | Salidas |
|---|---|
| Encuestas, reseñas y tickets | Temas frecuentes; Ejemplos; Variaciones |

### Controles y límites

**Validaciones**

- Datos identificativos retirados
- Muestra revisada a mano para medir aciertos
- Categoría «otros» vigilada

**Excepciones**

- Sarcasmo
- Comentario con varios temas
- Mezcla de idiomas

**Riesgos**

- Priorizar por volumen e ignorar un caso grave
- Exponer comentarios identificables

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.800 € |
| Terceros al mes | 10 a 50 € |
| Hipótesis | 500 operaciones/mes; 1,5 min a mano y 0,2 min con revisión; 26 €/h |
| Ahorro estimado | 10,8 h/mes; 282 €/mes brutos |
| Payback (con terceros) | 13,9 meses |

**Indicadores:** Aciertos en muestra; Problemas corregidos.

**Ampliaciones posibles:** Alerta de tema nuevo; Comparación por sede.

**Sectores:** Hoteles y alojamientos, Comercio electrónico, Corredurías y agencias de seguros, Concesionarios y compraventa de vehículos, Transporte de mercancías y viajeros. **Tecnologías:** IA (LLM), Python. **Demostración:** 06-incidencias.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el 18 % de los comentarios de octubre menciona la espera en el check-in.

## IAA-08 · Respuestas a pliegos y ofertas desde una biblioteca propia

**Índice NODA 36** (No todavía) · Complejidad alta · Plazo 18 a 35 días laborables

**Problema.** Cada licitación obliga a rebuscar memorias y certificados antiguos.

**Hoy, a mano.** Copiar de ofertas anteriores arrastrando nombres de otros clientes.

**Automatizado.** Se extraen requisitos del pliego y se proponen apartados desde contenido aprobado.

```flujo
inicio: Pliego recibido
paso: Extraer requisitos, plazos y criterios
paso: Proponer contenido por requisito
ok: Detectar nombres de otros clientes
humano: Equipo técnico redacta y valida
fin: Oferta montada con lista de control
```

**Decide una persona.** El equipo decide si se presenta y firma cada afirmación.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Modelo de lenguaje; Biblioteca documental; Plantilla de oferta | Biblioteca revisada de memorias y certificados; Responsable de la oferta |

| Entradas | Salidas |
|---|---|
| Pliego; Documentos propios | Matriz de requisitos; Borrador por apartados |

### Controles y límites

**Validaciones**

- Cada requisito con respuesta o marcado pendiente
- Certificados en vigor
- Sin afirmar capacidades no acreditadas

**Excepciones**

- Pliego escaneado
- Aclaraciones posteriores
- Requisito excluyente no cumplible

**Riesgos**

- Declarar algo falso en una oferta
- Omitir un requisito excluyente

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.200 a 10.500 € |
| Terceros al mes | 20 a 90 € |
| Hipótesis | 4 operaciones/mes; 720,0 min a mano y 300,0 min con revisión; 28 €/h |
| Ahorro estimado | 28,0 h/mes; 784 €/mes brutos |
| Payback (con terceros) | 10,8 meses |

**Indicadores:** Horas por oferta; Ofertas excluidas por forma.

**Ampliaciones posibles:** Alertas de licitaciones; Actualización de la biblioteca al cerrar.

**Sectores:** Constructoras y empresas de reformas, Consultoras y servicios profesionales, Empresas de mantenimiento e instalaciones, Industria y talleres de fabricación. **Tecnologías:** IA (LLM), RAG. **Demostración:** 03-presupuestos.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la matriz muestra que falta un certificado exigido y se decide antes de invertir más horas.

## IAA-09 · Clasificación de documentos recibidos en lote

**Índice NODA 49** (No todavía) · Complejidad media · Plazo 12 a 24 días laborables

**Problema.** Un escaneado de cien páginas mezcla contratos, DNI y facturas.

**Hoy, a mano.** Se separa y nombra documento por documento.

**Automatizado.** Se divide el lote, se identifica cada tipo y se enruta, apartando lo dudoso.

```flujo
inicio: PDF de lote
paso: Separar documentos
paso: Identificar tipo y titular
ok: Comprobar que no quedan páginas sin asignar
humano: Revisar dudosos
fin: Archivo y enrutado
```

**Decide una persona.** Una persona revisa la cola y muestrea lo aceptado.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| OCR; Modelo de clasificación; Python | Tipos documentales definidos; Ejemplos de cada tipo |

| Entradas | Salidas |
|---|---|
| Lotes escaneados | Documentos separados y nombrados; Cola de revisión |

### Controles y límites

**Validaciones**

- Páginas de salida iguales a las de entrada
- Confianza mínima por documento
- Documentos de identidad en carpeta restringida

**Excepciones**

- Páginas desordenadas
- Dos documentos en una hoja
- Tipo no contemplado

**Riesgos**

- Documento de un cliente en la carpeta de otro
- Pérdida de una página

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.800 a 6.300 € |
| Terceros al mes | 15 a 80 € |
| Hipótesis | 600 operaciones/mes; 2,0 min a mano y 0,4 min con revisión; 19 €/h |
| Ahorro estimado | 16,0 h/mes; 304 €/mes brutos |
| Payback (con terceros) | 17,7 meses |

**Indicadores:** Documentos reclasificados; Minutos por lote.

**Ampliaciones posibles:** Extracción de campos por tipo; Separadores con código.

**Sectores:** Gestorías administrativas, Corredurías y agencias de seguros, Logística y almacenaje, Administradores de fincas, Centros educativos. **Tecnologías:** IA (LLM), OCR, Python. **Demostración:** 01-facturas.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 112 páginas se convierten en 37 documentos y 3 quedan para revisar.

## IAA-10 · Evaluación continua y control de coste de funciones de IA

**Índice NODA 49** (No todavía) · Complejidad media · Plazo 10 a 20 días laborables

**Problema.** Un cambio de modelo o de instrucciones empeora resultados y nadie lo mide.

**Hoy, a mano.** Pruebas sueltas cuando alguien se queja.

**Automatizado.** Un conjunto de casos se ejecuta tras cada cambio y se vigilan aciertos, latencia y gasto.

```flujo
inicio: Cambio o calendario
paso: Ejecutar casos de referencia
ok: Comparar con umbrales
humano: Responsable autoriza la versión
fin: Informe de calidad y coste
```

**Decide una persona.** Una persona revisa fallos y decide si se despliega.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; API del modelo; Registro de versiones | Casos reales anonimizados con resultado esperado; Umbrales acordados |

| Entradas | Salidas |
|---|---|
| Casos, instrucciones y versión de modelo | Informe comparativo; Alerta de gasto |

### Controles y límites

**Validaciones**

- Versión de modelo e instrucciones registrada
- Casos de ataque incluidos
- Tope de gasto mensual

**Excepciones**

- Modelo retirado por el proveedor
- Respuestas correctas con otra redacción
- Casos que quedan obsoletos

**Riesgos**

- Conjunto de pruebas poco representativo
- Datos reales sin anonimizar en las pruebas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 10 a 40 € |
| Hipótesis | 6 operaciones/mes; 120,0 min a mano y 15,0 min con revisión; 32 €/h |
| Ahorro estimado | 10,5 h/mes; 336 €/mes brutos |
| Payback (con terceros) | 12,4 meses |

**Indicadores:** Aciertos por versión; Coste por operación; Incidencias en producción.

**Ampliaciones posibles:** Muestreo en producción con revisión; Modelo alternativo de respaldo.

**Sectores:** Consultoras y servicios profesionales, Comercio electrónico, Corredurías y agencias de seguros, Industria y talleres de fabricación. **Tecnologías:** Python, API, IA (LLM). **Demostración:** 15-agente.

> [!EJEMPLO]
> EJEMPLO FICTICIO: al cambiar de modelo, los aciertos bajan del 94 % al 88 % y no se despliega.

## IAA-11 · Asistente de redacción de informes técnicos por voz

**Índice NODA 59** (Con condiciones) · Complejidad baja · Plazo 8 a 18 días laborables

**Problema.** Los técnicos escriben poco y los informes salen pobres o tarde.

**Hoy, a mano.** Se redacta al final del día desde notas y memoria.

**Automatizado.** El técnico dicta, se estructura en el formato de la empresa y él lo corrige antes de firmar.

```flujo
inicio: Dictado al terminar
paso: Transcribir y ordenar por apartados
ok: Marcar cifras y referencias
humano: Técnico corrige y firma
fin: Informe archivado
```

**Decide una persona.** El autor es el profesional, que revisa y firma.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Transcripción; Modelo de lenguaje; Plantilla de informe | Plantilla por tipo de informe; Acuerdo sobre tratamiento del audio |

| Entradas | Salidas |
|---|---|
| Audio del profesional | Informe estructurado |

### Controles y límites

**Validaciones**

- Apartados obligatorios completos
- Referencias de pieza contrastadas con catálogo
- Audio borrado tras validar

**Excepciones**

- Ruido de taller
- Jerga o siglas propias
- Dictado incompleto

**Riesgos**

- El modelo añade cosas no dichas
- Datos de salud o terceros en el audio

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 15 a 70 € |
| Hipótesis | 200 operaciones/mes; 15,0 min a mano y 5,0 min con revisión; 23 €/h |
| Ahorro estimado | 33,3 h/mes; 767 €/mes brutos |
| Payback (con terceros) | 5,3 meses |

**Indicadores:** Informes entregados en el día; Correcciones por informe.

**Ampliaciones posibles:** Traducción para el cliente; Historial por equipo.

**Sectores:** Empresas de mantenimiento e instalaciones, Talleres mecánicos, Constructoras y empresas de reformas, Clínicas y centros sanitarios, Industria y talleres de fabricación. **Tecnologías:** IA (LLM), API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: dos minutos de dictado generan el informe de una reparación con las piezas sustituidas.

## IAA-12 · Sugerencia de cuenta contable para revisión

**Índice NODA 51** (Con condiciones) · Complejidad media · Plazo 15 a 28 días laborables

**Problema.** Codificar cada apunte según el criterio de cada cliente es lento y desigual.

**Hoy, a mano.** El contable recuerda o busca cómo se contabilizó antes.

**Automatizado.** Se propone cuenta y tipo según el histórico del cliente, con explicación, para aceptar o cambiar.

```flujo
inicio: Documento ya extraído
paso: Buscar precedentes del mismo cliente
paso: Proponer cuenta y justificación
humano: Contable acepta o cambia
fin: Asiento registrado y corrección aprendida
```

**Decide una persona.** El contable decide el criterio y responde de él.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Histórico contable; Python; Modelo de lenguaje solo si no hay regla | Histórico limpio de un ejercicio; Plan de cuentas por cliente |

| Entradas | Salidas |
|---|---|
| Datos de factura; Histórico | Propuesta con precedentes |

### Controles y límites

**Validaciones**

- Cuenta existente en el plan del cliente
- Regla explícita antes que modelo
- Importes altos con revisión obligatoria

**Excepciones**

- Proveedor nuevo
- Bien de inversión frente a gasto
- Histórico con criterios contradictorios

**Riesgos**

- Perpetuar errores del histórico
- Aceptación en bloque sin revisar

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 3.200 a 6.800 € |
| Terceros al mes | 10 a 50 € |
| Hipótesis | 800 operaciones/mes; 1,2 min a mano y 0,4 min con revisión; 23 €/h |
| Ahorro estimado | 10,7 h/mes; 245 €/mes brutos |
| Payback (con terceros) | 23,2 meses |

**Indicadores:** Propuestas aceptadas sin cambios; Reclasificaciones en el cierre.

**Ampliaciones posibles:** Reglas sugeridas a partir de correcciones; Detección de gastos no deducibles para revisar.

**Sectores:** Gestorías administrativas, Asesorías fiscales y laborales. **Tecnologías:** Python, IA (LLM). **Demostración:** 01-facturas.

> [!EJEMPLO]
> EJEMPLO FICTICIO: para la gasolinera habitual se propone la cuenta usada en las 23 facturas anteriores.

# Integraciones y RPA

Conectar sistemas por API, webhooks o, si no hay otra vía, robots de interfaz.

## INT-01 · Integración entre tienda en línea y programa de gestión

**Índice NODA 55** (Con condiciones) · Complejidad alta · Plazo 20 a 40 días laborables

**Problema.** Stock, pedidos y clientes se mantienen dos veces y se vende lo que no hay.

**Hoy, a mano.** Exportar e importar ficheros cada tarde.

**Automatizado.** Sincronización por API con reglas sobre qué sistema manda en cada dato.

```flujo
inicio: Cambio en tienda o gestión
paso: Transformar y enviar por API
ok: Comprobar respuesta y clave única
humano: Resolver conflictos
fin: Sistemas alineados y registrados
```

**Decide una persona.** Un responsable resuelve la cola y aprueba cambios de correspondencias.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| APIs de tienda y gestión; n8n; Registro de sincronización | Ambos sistemas con API; Sistema maestro por dato; Entorno de pruebas |

| Entradas | Salidas |
|---|---|
| Pedidos, stock, precios y clientes | Datos sincronizados; Cola de errores |

### Controles y límites

**Validaciones**

- Idempotencia por identificador de pedido
- Recuento diario entre sistemas
- Stock publicado con reserva de seguridad

**Excepciones**

- Límite de peticiones alcanzado
- Producto con variantes no mapeadas
- Pedido modificado tras enviarse

**Riesgos**

- Bucle de actualizaciones entre sistemas
- Caída silenciosa durante campañas

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.300 a 12.800 € |
| Terceros al mes | 20 a 100 € |
| Hipótesis | 900 operaciones/mes; 3,0 min a mano y 0,3 min con revisión; 19 €/h |
| Ahorro estimado | 40,5 h/mes; 770 €/mes brutos |
| Payback (con terceros) | 12,8 meses |

**Indicadores:** Discrepancias de stock; Pedidos con intervención; Latencia.

**Ampliaciones posibles:** Devoluciones y abonos; Varios almacenes.

**Sectores:** Comercio electrónico, Comercios y tiendas físicas, Distribuidores y mayoristas. **Tecnologías:** API, n8n, Make. **Demostración:** 13-inventario.

> [!EJEMPLO]
> EJEMPLO FICTICIO: se vende la última unidad en tienda física y la web la retira en dos minutos.

## INT-02 · Robot para una aplicación sin API (RPA)

**Índice NODA 51** (Con condiciones) · Complejidad alta · Plazo 15 a 30 días laborables

**Problema.** Un programa antiguo o un portal externo obliga a repetir clics y teclear los mismos datos.

**Hoy, a mano.** Una persona copia registro a registro entre ventanas.

**Automatizado.** Un robot reproduce los pasos permitidos, verifica cada alta y se detiene ante lo inesperado.

```flujo
inicio: Lote de registros
paso: Abrir sesión con cuenta propia del robot
paso: Introducir y guardar
ok: Releer lo guardado
humano: Atender excepciones con captura de pantalla
fin: Informe del lote
```

**Decide una persona.** Una persona resuelve excepciones y decide cuándo relanzar.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Automate Desktop o Python con Playwright; Equipo o máquina virtual dedicada | Comprobación de que las condiciones de uso lo permiten; Cuenta específica con permisos mínimos; Pantallas estables |

| Entradas | Salidas |
|---|---|
| Fichero o cola de registros | Registros introducidos; Capturas de fallos |

### Controles y límites

**Validaciones**

- Lectura posterior igual al dato enviado
- Parada tras tres errores seguidos
- Ningún registro procesado dos veces

**Excepciones**

- Cambio de pantalla en una actualización
- Ventana emergente nueva
- Doble factor de autenticación

**Riesgos**

- Fragilidad ante cambios de interfaz
- Credenciales mal custodiadas
- Vulnerar condiciones del portal

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.200 a 9.000 € |
| Terceros al mes | 0 a 60 € |
| Hipótesis | 500 operaciones/mes; 4,0 min a mano y 0,5 min con revisión; 19 €/h |
| Ahorro estimado | 29,2 h/mes; 554 €/mes brutos |
| Payback (con terceros) | 13,5 meses |

**Indicadores:** Registros completados; Paradas por cambio de interfaz; Horas de mantenimiento.

**Ampliaciones posibles:** Sustituir por API cuando exista; Planificación nocturna.

**Sectores:** Corredurías y agencias de seguros, Gestorías administrativas, Transporte de mercancías y viajeros, Clínicas y centros sanitarios, Concesionarios y compraventa de vehículos. **Tecnologías:** RPA, Python, Power Automate. **Demostración:** 10-tareas-admin.

> [!EJEMPLO]
> EJEMPLO FICTICIO: 40 altas diarias en un portal de compañía, con parada y captura cuando aparece un aviso nuevo.

## INT-03 · Recepción fiable de webhooks con reintentos

**Índice NODA 58** (Con condiciones) · Complejidad media · Plazo 7 a 15 días laborables

**Problema.** Eventos de pagos o formularios se pierden cuando el destino está caído.

**Hoy, a mano.** Se descubre por la queja del cliente y se reconstruye a mano.

**Automatizado.** Un punto de entrada verifica la firma, guarda el evento, reintenta y avisa de fallos definitivos.

```flujo
inicio: Evento entrante
ok: Verificar firma y descartar repetidos
paso: Guardar en cola
paso: Entregar al destino con reintentos
humano: Revisar cola de fallidos
fin: Evento procesado una vez
```

**Decide una persona.** Un técnico revisa los fallidos y los relanza.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| n8n o servicio propio; Base de datos de eventos; Alertas | Emisor que firme o autentique; Alojamiento con disponibilidad adecuada |

| Entradas | Salidas |
|---|---|
| Eventos HTTP | Eventos entregados; Cola de fallidos; Métricas |

### Controles y límites

**Validaciones**

- Firma válida y marca de tiempo reciente
- Identificador único del evento
- Espera creciente entre reintentos

**Excepciones**

- Eventos fuera de orden
- Cambio de esquema
- Avalancha tras una caída

**Riesgos**

- Endpoint abierto sin verificación
- Retención de datos personales en la cola

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.400 a 5.300 € |
| Terceros al mes | 5 a 40 € |
| Hipótesis | 1.500 operaciones/mes; 0,3 min a mano y 0,0 min con revisión; 30 €/h |
| Ahorro estimado | 7,0 h/mes; 210 €/mes brutos |
| Payback (con terceros) | 20,5 meses |

**Indicadores:** Eventos perdidos; Fallidos sin atender; Tiempo de entrega.

**Ampliaciones posibles:** Panel de reenvío; Esquemas versionados.

**Sectores:** Comercio electrónico, Hoteles y alojamientos, Logística y almacenaje, Consultoras y servicios profesionales. **Tecnologías:** API, n8n, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el programa de gestión está caído 20 minutos y 31 pagos entran después sin duplicarse.

## INT-04 · Vigilancia y alertas de automatizaciones en marcha

**Índice NODA 65** (Con condiciones) · Complejidad baja · Plazo 7 a 14 días laborables

**Problema.** Un flujo deja de ejecutarse y nadie lo sabe hasta que falta el resultado.

**Hoy, a mano.** Alguien abre el historial de cada herramienta de vez en cuando.

**Automatizado.** Todas las ejecuciones informan a un panel que avisa de errores y de silencios anómalos.

```flujo
inicio: Ejecución o ausencia de ella
paso: Registrar estado y volumen
ok: Detectar error, retraso o cero registros
humano: Responsable diagnostica
fin: Incidencia cerrada con causa
```

**Decide una persona.** Un responsable atiende cada alerta y documenta la causa.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| n8n u orquestador; Registro central; Canal de alertas | Inventario de flujos con responsable; Acceso a los registros de ejecución |

| Entradas | Salidas |
|---|---|
| Estados de ejecución | Panel; Alertas; Informe mensual |

### Controles y límites

**Validaciones**

- Latido esperado por flujo
- Volumen fuera de rango
- Alerta sin datos personales

**Excepciones**

- Mantenimiento programado
- Plataforma que no expone registros
- Fallo del propio monitor

**Riesgos**

- Exceso de alertas ignoradas
- Falsa tranquilidad si el monitor cae

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 4.200 € |
| Terceros al mes | 0 a 25 € |
| Hipótesis | 60 operaciones/mes; 15,0 min a mano y 2,0 min con revisión; 28 €/h |
| Ahorro estimado | 13,0 h/mes; 364 €/mes brutos |
| Payback (con terceros) | 8,7 meses |

**Indicadores:** Tiempo hasta detectar un fallo; Fallos repetidos.

**Ampliaciones posibles:** Vigilancia externa del monitor; Informe de ahorro medido.

**Sectores:** Todos. **Tecnologías:** n8n, Python, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el flujo de facturas lleva 26 horas sin ejecutarse y el responsable recibe el aviso.

## INT-05 · Sincronización de contactos entre CRM, correo y facturación

**Índice NODA 58** (Con condiciones) · Complejidad baja · Plazo 6 a 14 días laborables

**Problema.** Cambiar un teléfono obliga a actualizarlo en tres sitios y nunca se hace en todos.

**Hoy, a mano.** Cada herramienta tiene su propia lista.

**Automatizado.** Los cambios se propagan según reglas, con un sistema maestro definido.

```flujo
inicio: Contacto creado o editado
paso: Buscar equivalente en destinos
ok: Aplicar regla de prevalencia
humano: Resolver coincidencias dudosas
fin: Fichas coherentes
```

**Decide una persona.** Una persona decide conflictos y borrados.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Zapier o Make; APIs de las herramientas | Identificador común; Decisión sobre el sistema maestro |

| Entradas | Salidas |
|---|---|
| Cambios de contactos | Fichas actualizadas; Registro de cambios |

### Controles y límites

**Validaciones**

- No propagar campos vacíos sobre datos existentes
- Evitar eco entre sistemas
- Borrados con confirmación

**Excepciones**

- Varias personas con el mismo correo genérico
- Contacto particular y de empresa
- Cuota de operaciones agotada

**Riesgos**

- Sobrescribir datos buenos con antiguos
- Replicar datos a herramientas que no deberían tenerlos

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.800 € |
| Terceros al mes | 15 a 50 € |
| Hipótesis | 250 operaciones/mes; 3,0 min a mano y 0,2 min con revisión; 20 €/h |
| Ahorro estimado | 11,7 h/mes; 233 €/mes brutos |
| Payback (con terceros) | 14,2 meses |

**Indicadores:** Fichas divergentes; Correcciones manuales.

**Ampliaciones posibles:** Sincronización de consentimientos; Agenda del móvil corporativo.

**Sectores:** Todos. **Tecnologías:** Zapier, Make, API. **Demostración:** 08-crm.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el nuevo correo de facturación de un cliente llega a las tres herramientas en un minuto.

## INT-06 · Firma electrónica y archivo del documento firmado

**Índice NODA 59** (Con condiciones) · Complejidad baja · Plazo 6 a 14 días laborables

**Problema.** Los contratos se imprimen, se firman, se escanean y el ejemplar final se pierde.

**Hoy, a mano.** Enviar por correo, perseguir la copia firmada y guardarla a mano.

**Automatizado.** El documento generado se envía a firma, se recuerdan pendientes y el firmado se archiva solo.

```flujo
inicio: Documento aprobado
humano: Revisar firmantes y contenido
paso: Enviar a firma
paso: Recordar pendientes
ok: Verificar firmas completas
fin: Ejemplar y evidencias archivados
```

**Decide una persona.** Una persona autorizada revisa antes de enviar y decide la validez del procedimiento.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Proveedor de firma electrónica; Make o Zapier; Gestor documental | Tipo de firma adecuado validado jurídicamente; Plantillas revisadas |

| Entradas | Salidas |
|---|---|
| Contrato y datos de firmantes | Documento firmado; Certificado de evidencias |

### Controles y límites

**Validaciones**

- Orden y número de firmantes
- Correo y teléfono correctos
- Versión firmada igual a la aprobada

**Excepciones**

- Firmante sin móvil
- Representante sin poderes acreditados
- Documento que exige firma cualificada o notario

**Riesgos**

- Usar un nivel de firma insuficiente
- Enviar a un destinatario equivocado

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.900 € |
| Terceros al mes | 15 a 60 € |
| Hipótesis | 40 operaciones/mes; 25,0 min a mano y 5,0 min con revisión; 22 €/h |
| Ahorro estimado | 13,3 h/mes; 293 €/mes brutos |
| Payback (con terceros) | 11,3 meses |

**Indicadores:** Días hasta firma completa; Documentos sin ejemplar final.

**Ampliaciones posibles:** Verificación de identidad; Activación del servicio al firmar.

**Sectores:** Inmobiliarias, Consultoras y servicios profesionales, Corredurías y agencias de seguros, Academias y centros de formación, Empresas de selección de personal, Concesionarios y compraventa de vehículos. **Tecnologías:** API, Make, Zapier. **Demostración:** 14-aprobaciones.

> [!EJEMPLO]
> EJEMPLO FICTICIO: una hoja de visita se firma en el móvil y aparece en el expediente del inmueble.

## INT-07 · Migración de datos a un nuevo sistema con verificación

**Índice NODA 45** (No todavía) · Complejidad alta · Plazo 25 a 50 días laborables

**Problema.** El cambio de programa se frena porque nadie se atreve a mover los datos.

**Hoy, a mano.** Exportaciones improvisadas y alta manual de lo que no entra.

**Automatizado.** Extracción, mapeo y carga repetibles, ensayados y cuadrados antes del corte.

```flujo
inicio: Extracción del origen
paso: Mapear y transformar
paso: Cargar en pruebas
ok: Cuadrar recuentos y saldos
humano: Usuarios clave aceptan
fin: Carga final con plan de reversión
```

**Decide una persona.** Los responsables de cada área firman la aceptación.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Python; Importadores del nuevo sistema | Acceso a los datos de origen; Entorno de pruebas; Fecha de corte y responsable |

| Entradas | Salidas |
|---|---|
| Base o exportaciones antiguas | Datos en el nuevo sistema; Acta de conciliación |

### Controles y límites

**Validaciones**

- Recuento por entidad
- Saldos y existencias iguales
- Muestreo de registros completos

**Excepciones**

- Campos sin equivalente
- Históricos corruptos
- Codificación de caracteres antigua

**Riesgos**

- Pérdida o alteración de datos
- Parada de actividad en el corte

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.300 a 18.000 € |
| Terceros al mes | 0 a 0 € |
| Hipótesis | 3.000 operaciones/mes; 3,0 min a mano y 0,3 min con revisión; 20 €/h |
| Ahorro estimado | 135,0 h/mes; 2.700 €/mes brutos |
| Payback (con terceros) | 4,3 meses |

**Indicadores:** Incidencias tras el arranque; Diferencias en conciliación.

**Ampliaciones posibles:** Archivo consultable del sistema antiguo; Limpieza previa.

**Sectores:** Industria y talleres de fabricación, Distribuidores y mayoristas, Clínicas y centros sanitarios, Centros educativos, Talleres mecánicos. **Tecnologías:** Python, API.

> [!EJEMPLO]
> EJEMPLO FICTICIO: el tercer ensayo cuadra clientes y saldos; se programa el corte un sábado.

## INT-08 · Gestión centralizada de usuarios y permisos entre herramientas

**Índice NODA 39** (No todavía) · Complejidad alta · Plazo 15 a 28 días laborables

**Problema.** Cada herramienta tiene sus usuarios y nadie sabe quién accede a qué.

**Hoy, a mano.** Altas y permisos hechos a mano sin inventario.

**Automatizado.** Un inventario único aplica perfiles y revisa periódicamente las diferencias.

```flujo
inicio: Cambio de puesto o revisión
paso: Leer usuarios de cada sistema
ok: Comparar con el perfil autorizado
humano: Responsable aprueba cambios
paso: Aplicar altas y bajas
fin: Informe de accesos
```

**Decide una persona.** El responsable de seguridad aprueba cada cambio de privilegios.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Directorio corporativo; APIs de administración; Power Automate | Perfiles por puesto; Autenticación multifactor; Cuentas nominativas |

| Entradas | Salidas |
|---|---|
| Usuarios y roles de cada sistema | Diferencias; Cambios aplicados; Evidencia de revisión |

### Controles y límites

**Validaciones**

- Ningún administrador sin justificación
- Cuentas inactivas 90 días señaladas
- Cambios con aprobador

**Excepciones**

- Cuentas compartidas heredadas
- Colaboradores externos
- Herramienta sin API de usuarios

**Riesgos**

- Automatizar con una cuenta demasiado poderosa
- Dejar sin acceso a alguien en mitad del trabajo

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 5.200 a 8.300 € |
| Terceros al mes | 0 a 40 € |
| Hipótesis | 12 operaciones/mes; 45,0 min a mano y 10,0 min con revisión; 28 €/h |
| Ahorro estimado | 7,0 h/mes; 196 €/mes brutos |
| Payback (con terceros) | 38,4 meses |

**Indicadores:** Cuentas sin propietario; Permisos excesivos corregidos.

**Ampliaciones posibles:** Inicio de sesión único; Accesos temporales con caducidad.

**Sectores:** Consultoras y servicios profesionales, Agencias de marketing y comunicación, Centros educativos, Despachos de abogados y otros despachos. **Tecnologías:** API, Power Automate.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la revisión descubre dos cuentas de becarios con permiso de administración.

## INT-09 · Publicación de datos internos mediante API propia segura

**Índice NODA 50** (Con condiciones) · Complejidad alta · Plazo 25 a 45 días laborables

**Problema.** Clientes y colaboradores piden datos que se envían a mano cada vez.

**Hoy, a mano.** Preparar un Excel por correo ante cada petición.

**Automatizado.** Una API limitada y documentada expone solo lo acordado, con claves por cliente.

```flujo
inicio: Petición autenticada
ok: Comprobar clave, alcance y límite
paso: Consultar datos permitidos
paso: Devolver respuesta y registrar
humano: Revisar accesos y altas
fin: Cliente servido sin intermediarios
```

**Decide una persona.** Una persona autoriza cada alta y revoca claves.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Servicio en Python; Pasarela con claves; Documentación OpenAPI | Contrato de datos con cada consumidor; Alojamiento con HTTPS y copias |

| Entradas | Salidas |
|---|---|
| Peticiones con clave | Datos en JSON; Registro de acceso |

### Controles y límites

**Validaciones**

- Cada cliente solo ve sus registros
- Límite de peticiones
- Parámetros validados

**Excepciones**

- Cliente que no puede consumir API
- Clave filtrada
- Cambio de versión

**Riesgos**

- Exposición de datos de otros clientes
- Mantenimiento permanente de un servicio público

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 6.000 a 15.000 € |
| Terceros al mes | 10 a 60 € |
| Hipótesis | 300 operaciones/mes; 8,0 min a mano y 0,2 min con revisión; 24 €/h |
| Ahorro estimado | 39,0 h/mes; 936 €/mes brutos |
| Payback (con terceros) | 11,7 meses |

**Indicadores:** Peticiones manuales restantes; Errores de acceso; Disponibilidad.

**Ampliaciones posibles:** Webhooks de cambios; Portal de autoservicio.

**Sectores:** Industria y talleres de fabricación, Distribuidores y mayoristas, Logística y almacenaje, Transporte de mercancías y viajeros. **Tecnologías:** API, Python.

> [!EJEMPLO]
> EJEMPLO FICTICIO: un cliente consulta su stock en depósito sin pedir el Excel cada lunes.

## INT-10 · Flujos de aprobación y alerta sobre Microsoft 365 o Google Workspace

**Índice NODA 63** (Con condiciones) · Complejidad baja · Plazo 5 a 12 días laborables

**Problema.** Se paga la suite de oficina pero todo sigue yendo por adjuntos.

**Hoy, a mano.** Reenviar archivos y preguntar en qué versión se está.

**Automatizado.** Formularios, listas y aprobaciones nativas sustituyen cadenas de correos sin licencias extra innecesarias.

```flujo
inicio: Formulario o archivo nuevo
paso: Registrar en lista compartida
humano: Aprobar en el propio chat o correo
paso: Actualizar estado y mover archivo
fin: Historial consultable
```

**Decide una persona.** Las aprobaciones son personales y quedan firmadas por la cuenta.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| Power Automate o Apps Script; Formularios y listas de la suite | Licencias actuales revisadas; Espacio compartido ordenado |

| Entradas | Salidas |
|---|---|
| Solicitudes y documentos | Lista con estados; Avisos |

### Controles y límites

**Validaciones**

- Permisos del sitio revisados
- Conector dentro del plan contratado
- Propietario del flujo no personal

**Excepciones**

- Conector premium no incluido
- Usuario externo
- Autor del flujo que deja la empresa

**Riesgos**

- Flujos ligados a una cuenta que se dará de baja
- Límites del plan no previstos

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 1.900 a 3.800 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 100 operaciones/mes; 8,0 min a mano y 2,0 min con revisión; 22 €/h |
| Ahorro estimado | 10,0 h/mes; 220 €/mes brutos |
| Payback (con terceros) | 13,9 meses |

**Indicadores:** Solicitudes por correo restantes; Tiempo de ciclo.

**Ampliaciones posibles:** Panel de estados; Plantillas para otros departamentos.

**Sectores:** Todos. **Tecnologías:** Power Automate, Zapier, API. **Demostración:** 14-aprobaciones.

> [!EJEMPLO]
> EJEMPLO FICTICIO: la petición de material pasa de un hilo de ocho correos a un botón de aprobar.

## INT-11 · Recogida programada de ficheros y descargas de portales autorizados

**Índice NODA 54** (Con condiciones) · Complejidad media · Plazo 8 a 18 días laborables

**Problema.** Cada mañana se entra en varios portales a descargar liquidaciones y extractos.

**Hoy, a mano.** Usuario, contraseña, filtro, descargar y guardar, portal por portal.

**Automatizado.** Se descargan por API o robot autorizado, se nombran y se avisa si falta alguno.

```flujo
inicio: Hora programada
paso: Conectar con cada fuente autorizada
paso: Descargar y nombrar
ok: Comprobar que no falta periodo
humano: Atender accesos fallidos
fin: Archivos disponibles para procesar
```

**Decide una persona.** Una persona resuelve autenticaciones y renueva contraseñas.

### Qué hace falta

| Herramientas | Requisitos previos |
|---|---|
| APIs o SFTP; Playwright como último recurso; Gestor de secretos | Permiso de la fuente para automatizar; Credenciales en gestor de secretos |

| Entradas | Salidas |
|---|---|
| Portales y servidores autorizados | Ficheros ordenados; Aviso de faltantes |

### Controles y límites

**Validaciones**

- Archivo no vacío y del periodo correcto
- Sin sobrescribir descargas previas
- Bloqueo tras fallo de contraseña para no inhabilitar la cuenta

**Excepciones**

- Captcha o doble factor
- Portal en mantenimiento
- Cambio de diseño

**Riesgos**

- Custodia deficiente de credenciales
- Incumplir condiciones del portal

### Estimación orientativa

| Concepto | Valor |
|---|---|
| Implantación | 2.200 a 4.800 € |
| Terceros al mes | 0 a 30 € |
| Hipótesis | 150 operaciones/mes; 5,0 min a mano y 0,5 min con revisión; 19 €/h |
| Ahorro estimado | 11,2 h/mes; 214 €/mes brutos |
| Payback (con terceros) | 17,6 meses |

**Indicadores:** Descargas completas; Minutos diarios.

**Ampliaciones posibles:** Encadenar la conciliación; Sustituir robot por API.

**Sectores:** Gestorías administrativas, Distribuidores y mayoristas, Corredurías y agencias de seguros, Administradores de fincas. **Tecnologías:** RPA, Python, API. **Demostración:** 09-conciliacion.

> [!EJEMPLO]
> EJEMPLO FICTICIO: a las 7:00 están las cinco liquidaciones y un aviso de que una compañía pide cambiar la clave.
