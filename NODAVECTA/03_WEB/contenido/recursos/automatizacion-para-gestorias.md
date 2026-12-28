---
titulo: Automatización para gestorías: por dónde empezar
slug: automatizacion-para-gestorias
descripcion: Qué automatizar en una gestoría: recogida de documentos, facturas, plazos y avisos, con controles de datos y el calendario de Verifactu.
categoria: sector
cluster: sectores
keyword: automatizacion para gestorias
intencion: resolver
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: ocr-facturas, rgpd-en-automatizaciones, reglamento-europeo-ia-pymes
---
En una gestoría, el primer sitio donde mirar no es la contabilidad sino la **recogida de documentación**: perseguir a clientes, renombrar adjuntos y comprobar qué falta consume horas cada trimestre y es fácil de automatizar sin tocar criterios fiscales. Después vienen la captura de facturas y el control de plazos.

## Un trimestre típico, con el cuello de botella a la vista

Despacho ficticio con 150 clientes. A principios de mes, cada uno envía facturas por correo, WhatsApp o en una bolsa. Alguien las descarga, las renombra, las clasifica, reclama lo que falta y vuelve a reclamar. El problema no es teclear: es no saber quién ha entregado qué.

```flujo
inicio: Se abre el periodo
paso: Lista de documentos esperados por cliente
paso: Recordatorio con enlace de subida
ok: Comprobar legibilidad, duplicados y periodo
humano: El gestor revisa dudas y clasificación
paso: Capturar datos y proponer contabilización
fin: Estado por cliente visible para todo el equipo
```

## Prioridades razonables

| Proceso | Complejidad | Qué vigilar |
| --- | --- | --- |
| Recordatorios y portal de entrega | Baja | Tono y frecuencia; no perseguir a quien ya envió |
| Renombrado y archivo por expediente | Baja | Nomenclatura acordada |
| Captura de facturas | Media | Validaciones de NIF, sumas y duplicados |
| Calendario de obligaciones con responsable | Media | Mantenerlo al día; no presentar nada en automático |
| Alta de clientes nuevos | Media | Documentación y contrato de encargo |
| Respuestas a preguntas frecuentes | Media | Nunca criterio fiscal sin revisión |

La captura se explica en [OCR de facturas](/recursos/ocr-facturas/).

## El calendario que cambió en 2026

El Real Decreto-ley 43/2026, convalidado por la Diputación Permanente del Congreso el 22 de diciembre de 2026, prorrogó el plazo de adaptación a Verifactu para hacerlo coincidir con el último plazo de la factura electrónica. Según la Agencia Tributaria, los sistemas de facturación deberán estar adaptados antes del 6 de octubre de 2028. La factura electrónica entre empresarios, por el Real Decreto 238/2026, será exigible desde el 6 de octubre de 2027 para quienes superen 8 millones de euros de volumen de operaciones y desde el 6 de octubre de 2028 para el resto.

Para una gestoría hay dos consecuencias: habrá más facturas en formato estructurado (menos OCR a medio plazo) y los clientes preguntarán. Un inventario de qué programa de facturación usa cada cliente es trabajo útil que puede empezar hoy.

## Lo que no se automatiza

- Calificar fiscalmente una operación dudosa.
- Presentar declaraciones sin revisión profesional.
- Cambiar un IBAN de pago a partir de un correo.
- Enviar al cliente un resultado económico sin que alguien lo valide.

## Protección de datos en un despacho

La gestoría suele actuar como encargada del tratamiento respecto a los datos de los empleados y clientes de sus clientes, con su contrato del artículo 28 del RGPD; hay que revisar cada relación. Nóminas y datos de salud en bajas exigen control de acceso por expediente. Las herramientas de IA que lean documentos son subencargados: deben estar autorizadas en el contrato. Guía en [RGPD](/recursos/rgpd-en-automatizaciones/).

## Cómo medir un piloto

- Horas de reclamación por cierre.
- Porcentaje de clientes completos a día 10.
- Facturas que entran sin tocar.
- Errores detectados antes de contabilizar.

Mide dos cierres antes y dos después. Sin línea base no hay forma de saber si funcionó.

## Cómo empezar sin parar el despacho

- [ ] Elegir 15 clientes de perfil variado.
- [ ] Acordar nomenclatura y lista de documentos.
- [ ] Probar en paralelo un periodo, sin retirar el método actual.
- [ ] Recoger quejas de clientes y equipo.
- [ ] Ampliar solo si las cifras mejoran.

Un fracaso frecuente es pedir a todos los clientes que cambien de golpe. Ofrece el portal y mantén el correo como alternativa, con el mismo registro de estado.

Mira el sector [gestorías](/sectores/gestorias/), las demostraciones de [facturas](/demos/01-facturas/) y [conciliación](/demos/09-conciliacion/) con datos ficticios, y el departamento de [administración](/departamentos/administracion/).

> [!LEGAL]
> Las obligaciones fiscales y sus plazos pueden cambiar por norma posterior. Verifica el texto vigente en el BOE y en la sede de la Agencia Tributaria.

## El mensaje al cliente marca la diferencia

El recordatorio automático funciona si es concreto: qué falta, de qué periodo, hasta cuándo y cómo enviarlo. «Faltan tus facturas recibidas de noviembre; súbelas aquí antes del día 5» consigue más que un recordatorio genérico. Limita la frecuencia, deja que el gestor pause un cliente concreto y registre quién contestó qué.

## Excepciones que hay que prever

- Clientes que envían todo en un único PDF de decenas de páginas.
- Fotos ilegibles o recortadas.
- Gastos personales mezclados con los de la actividad.
- Documentos de otro periodo.
- Clientes sin actividad ese mes, que deben poder declararlo con un clic.

Cada una necesita una salida definida y visible, no un error silencioso. Si la mitad del volumen cae en excepciones, el problema está en cómo se pide la documentación y conviene rediseñar eso antes de automatizar la captura.

## Quién hace qué

Nombra un responsable interno del sistema, aunque sea a tiempo parcial: mantiene las listas de documentos, revisa las colas y recoge las quejas. Sin esa persona, la herramienta se degrada en dos cierres.

## Seguridad del portal

El enlace de subida debe ser personal, caducar y no dejar ver documentos de otros clientes. Usa doble factor para el personal y registra quién descargó cada archivo.

## Cuándo no automatizar todavía

Si cada gestor archiva a su manera y no hay acuerdo sobre nombres ni carpetas, primero unifica el criterio. Automatizar cinco métodos distintos produce cinco problemas.

## Lista de documentos esperados por tipo de cliente

El recordatorio solo sirve si sabe qué pedir. Define perfiles en lugar de listas sueltas. Ejemplo ficticio:

| Perfil | Documentos mensuales | Documentos trimestrales |
| --- | --- | --- |
| Autónomo de servicios | Facturas emitidas y recibidas, extracto | Justificantes de gastos |
| Comercio con empleados | Facturas, extracto, incidencias de nómina | Inventario si procede |
| Sociedad pequeña | Facturas, extracto, contratos nuevos | Cuadros de préstamos |

Cada cliente hereda un perfil y se anota lo particular. Cuando cambia algo (un empleado nuevo, un local), se cambia la lista, no el mensaje.

## Cuánto pesa la reclamación

Con 150 clientes, supón que 75 necesitan dos recordatorios al mes y que preparar y enviar cada uno lleva 4 minutos. Son 75 × 2 = 150 mensajes y 600 minutos, **10 horas** al mes. Con envío automático y 1 minuto de revisión por mensaje serían 150 minutos, 2,5 horas: se liberan 7,5 horas, sin contar el tiempo de averiguar qué falta. Son supuestos: cuenta una semana real antes de creerlos.

## Plazos sin sorpresas

Un calendario de obligaciones compartido debe mostrar cliente, obligación, fecha, responsable y estado. El aviso llega con margen para pedir documentos, no la víspera. Si una fecha cambia por norma, se actualiza una vez y se refleja en todos los clientes afectados. No automatices la presentación: el sistema avisa y prepara, la persona revisa y presenta.

## Clientes difíciles

Algunos no usarán el portal. Acepta su correo o su bolsa y registra la entrada en el mismo sistema, para que el estado sea único. Si un cliente entrega tarde sistemáticamente, ese dato sirve para hablar de plazos u honorarios, no para que el equipo se quede hasta las diez.

## Un caso que no conviene automatizar

Un cliente mezcla gastos personales y de la actividad y explica cada uno por teléfono. Ningún clasificador resolverá la duda. La automatización útil es marcar el movimiento como pendiente, con un campo para que el cliente diga qué es, y que el gestor decida. Para la captura de facturas, la guía de [OCR](/recursos/ocr-facturas/) detalla las comprobaciones; para los recibos impagados, la de [recordatorios de cobro](/recursos/automatizar-recordatorios-de-cobro/).

## Programas sin API

No integramos a ciegas: algunos programas de despacho no permiten importar ni tienen API, y entonces la automatización se queda en la fase anterior a la contabilidad.

> [!CTA]
> Trae tu último cierre y marcamos dónde se van las horas. [Diagnóstico inicial](/herramientas/diagnostico-inicial/) o [contacto](/contacto/).

## Fuentes

- [Real Decreto-ley 43/2026 (BOE)](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24701), consultado el 2026-12-28.
- [Convalidación del RDL 43/2026 (BOE)](https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-27040), consultado el 2026-12-28.
- [AEAT: preguntas frecuentes sobre sistemas de facturación](https://sede.agenciatributaria.gob.es/Sede/iva/sistemas-informaticos-facturacion-verifactu/preguntas-frecuentes.html), consultado el 2026-12-28.
- [AEAT: calendario de factura electrónica](https://sede.agenciatributaria.gob.es/Sede/iva/factura-electronica/calendario-implantacion.html), consultado el 2026-12-28.
- [RGPD, artículo 28](https://gdpr-info.eu/art-28-gdpr/), consultado el 2026-12-28.
