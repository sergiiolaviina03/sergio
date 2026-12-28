---
titulo: Manual de ventas
subtitulo: Proceso, reuniones, preguntas, demostración, objeciones, negociación y cierre
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: Guiones de partida, no contrastados todavía con clientes. Los ejemplos de las demos usan datos ficticios.
---
## 1. Reglas de la casa

1. Se vende un resultado comprobable, no tecnología.
2. No se inventan clientes, cifras ni plazos. «No lo sé, lo compruebo y te contesto el jueves» es una respuesta válida.
3. Se dice «no automatizar» cuando toca.
4. Ningún precio cerrado sin haber visto el proceso y sus excepciones.
5. No se envía ni se publica nada a nombre del cliente sin su aprobación.
6. Nunca se piden contraseñas por correo, mensajería ni en la reunión.
7. Todo compromiso queda por escrito el mismo día.
8. No se promete un retorno rápido: la mediana estimada del catálogo ronda los 14 meses. Se habla de control, errores y capacidad, y se empieza por lo que se recupera antes.

## 2. El proceso

| Etapa (sistema interno) | Criterio para avanzar | Entregable | Plazo de respuesta |
|---|---|---|---|
| Nueva | Ha pedido contacto o nos lo presentan | Ficha con origen | 1 día laborable |
| Conversación | Hay problema, responsable e interés en medir | Resumen por correo | Mismo día |
| Diagnóstico | Contratado o ficha de proceso completa | Informe con Índice NODA | 5 días laborables tras la sesión |
| Propuesta | Alcance, exclusiones, precio y aceptación acordados | Propuesta y presupuesto | 3 días laborables |
| Ganada o perdida | Firma o «no» explícito (o 45 días sin respuesta) | Contrato o motivo anotado | Mismo día |

Dos rutas: **A · Descubrimiento** (no sabe qué automatizar: conversación, diagnóstico o auditoría, priorización, piloto) y **B · Proceso concreto** (conversación, ficha de proceso y excepciones, viabilidad y presupuesto, piloto o proyecto).

### Cualificación

| Pregunta | Verde | Rojo |
|---|---|---|
| ¿Hay un problema concreto? | Lo describe con un ejemplo de esta semana | «Queremos modernizarnos» |
| ¿Cuánto pasa? | Semanal o diario | Una vez al año |
| ¿Quién decide? | Está o estará en la reunión | Desconocido |
| ¿Hay acceso a los datos? | Exportación, API o correo | Solo papel |
| ¿Hay presupuesto? | Acepta un rango orientativo | «Gratis o con subvención» |
| ¿Cuándo? | En 3 meses | «Algún día» |

Con 2 o más rojos: no preparar propuesta; dejar un recurso útil y, solo si lo pide, una fecha para retomar.

## 3. Primera conversación (20 minutos, sin coste)

| Minuto | Objetivo | Guion |
|---|---|---|
| 0–2 | Marco | «Soy Sergio Laviña, de Nodavecta. Son 20 minutos: quiero entender una tarea que te pese y decirte con franqueza si tiene sentido seguir. ¿Te parece?» |
| 2–12 | Problema | «Cuéntame la última vez que pasó, paso a paso». Escuchar. No proponer soluciones |
| 12–15 | Impacto | «¿Cuántas veces al mes? ¿Cuánto tarda? ¿Qué ocurre cuando sale mal?» |
| 15–17 | Encaje | «¿Quién más tendría que estar de acuerdo?» |
| 17–20 | Siguiente paso | Una sola propuesta: diagnóstico, ficha de proceso, o «no es para automatizar» |

Cierre: «Te envío hoy un resumen de lo que he entendido. Si algo está mal, corrígelo». Si hay siguiente paso, fijar fecha antes de colgar.

Antes: 10 minutos mirando su web y su sector. Después: registrar en el sistema y enviar el resumen.

### Primera reunión presencial o de diagnóstico (90 minutos)

1. **5 min.** Objetivo, agenda y permiso para tomar notas. No grabar sin informar y acordarlo.
2. **20 min.** Negocio: qué venden, cómo entra un pedido o un expediente, dónde se atasca.
3. **45 min.** Hasta 5 procesos: ver a la persona hacer el trabajo con datos de ejemplo o tapados.
4. **10 min.** Puntuar en voz alta frecuencia, errores y estabilidad del Índice NODA.
5. **10 min.** Siguientes pasos, material que enviarán y fecha de devolución (45 minutos).

## 4. Preguntas de descubrimiento

**Proceso**

1. ¿Qué dispara la tarea y cómo sabes que ha terminado?
2. Enséñame el último caso real, de principio a fin.
3. ¿Quién la hace? ¿Qué pasa cuando no está?
4. ¿Qué pasos existen solo «por si acaso»?

**Volumen y tiempo**

5. ¿Cuántas veces ocurrió el mes pasado? ¿Hay meses punta?
6. ¿Cuántos minutos lleva un caso normal y uno complicado?
7. ¿Lo ha cronometrado alguien o es una impresión?

**Errores y excepciones**

8. ¿Cuál fue el último error y cuánto costó arreglarlo?
9. De cada 10 casos, ¿cuántos se salen de lo normal y por qué?
10. ¿Qué decisión nunca dejarías a un programa?

**Datos y sistemas**

11. ¿Qué programas intervienen y quién los administra?
12. ¿Se puede exportar o hay API? ¿Qué plan tienes contratado?
13. ¿Hay datos personales, y de qué tipo (salud, menores, financieros)?

**Decisión**

14. Si dentro de tres meses esto va bien, ¿qué habrá cambiado?
15. ¿Qué has probado ya y por qué se abandonó?
16. ¿Quién decide, con qué presupuesto aproximado y para cuándo?
17. ¿Qué te haría decir que no?

> [!NOTA] Reducir hipótesis
> Si no hay dato de tiempo o volumen, proponer medirlo dos semanas con una hoja sencilla antes de calcular ningún retorno.

## 5. Guion de demostración (15 minutos)

### Preparación

- En una terminal: `cd 06_LABORATORIO` y `python3 app.py`; abrir `http://127.0.0.1:8765`. Solo escucha en el propio equipo. Si el sistema interno ya usa ese puerto, arrancar con `--puerto 8766`.
- Pulsar «Restablecer datos de ejemplo» en las demos que se vayan a enseñar.
- Plan B sin ordenador: las capturas de 07_CAPTURAS_REALES/laboratorio/.
- No subir ficheros reales del cliente durante una demostración comercial.

### Secuencia base

| Min | Pantalla | Qué hacer y decir |
|---|---|---|
| 0–1 | Portada | «Datos inventados. Los programas sí se ejecutan. Fíjate en lo que no hacen solos» |
| 1–5 | 01 Facturas | Ejecutar. De 9 PDF, 4 se registran y 5 van a revisión. Enseñar el descuadre, el NIF erróneo, el posible duplicado y el escaneado sin texto |
| 5–7 | 01, cola | Aprobar o rechazar un caso y enseñar el registro: «decide una persona y queda escrito» |
| 7–10 | La demo de su sector | Ver tabla siguiente |
| 10–12 | 14 Aprobaciones | Solo se aprueba sin intervención lo de hasta 50 €; el resto tiene responsable; la cadena de registro delata cambios |
| 12–15 | Preguntas | «¿Qué caso tuyo rompería esto?» y anotarlo como excepción |

### Demo según sector

| Sector | Demo | Momento que convence | Límite que se dice en voz alta |
|---|---|---|---|
| Gestoría | 09 Conciliación | Concilia 4 de 8 cobros; comisión, cobro parcial e importe sin referencia quedan para decidir | Sin conexión bancaria: se parte de un CSV |
| Fincas | 06 Incidencias | Plazo en horario laborable, vencidas y dos avisos para triaje humano | No envía avisos, los prepara |
| Distribuidor o comercio en línea | 13 Inventario | Roturas previstas y pedidos en borrador | Consumo medio de 30 días, sin estacionalidad |
| Inmobiliaria | 08 CRM | Une contactos, puntúa y pone la siguiente tarea con fecha | Reglas fijas, no predice |
| Atención por correo | 02 Correos | Protección de datos y posible fraude van a una persona; envía 0 correos | Clasifica por palabras clave |
| Interés en IA o agentes | 15 Agente y 07 Asistente | Rechaza borrar un cliente y una instrucción maliciosa; se abstiene sin evidencia | Ninguna de las dos usa un modelo de lenguaje |

Otras disponibles: 03 presupuestos, 04 informes de Excel, 05 duplicados, 10 archivo y vencimientos, 11 formularios, 12 informe de dirección.

### Si algo falla

Decirlo, enseñar el registro y pasar a las capturas. Es una buena ocasión para explicar cómo se atiende un error.

## 6. Objeciones

Fórmula: escuchar entera, preguntar qué hay detrás, responder con un hecho y comprobar si ha quedado resuelta.

| N.º | Objeción | Pregunta | Respuesta |
|---|---|---|---|
| 1 | «Es caro» | ¿Comparado con qué? | Calculemos con tus tiempos. Muchas tareas tardan un año o más en recuperarse; si ni el plazo ni el control que ganas te sirven, no se hace |
| 2 | «No tengo presupuesto» | ¿Es de este trimestre o no habrá? | Se puede empezar por el diagnóstico o esperar; te dejo la calculadora |
| 3 | «Lo hago yo con Zapier o Make» | ¿Qué pasa si falla un viernes? | Para un flujo simple, adelante. Se paga por excepciones, pruebas y mantenimiento |
| 4 | «Mi sobrino sabe de esto» | ¿Quién lo mantendrá en un año? | Puede ser suficiente. Pide al menos documentación y cuentas a nombre de la empresa |
| 5 | «He visto que lo hacen por 300 €» | ¿Qué incluye? | Para un flujo básico puede valer. Compara pruebas, excepciones, garantía y manual |
| 6 | «Mi programa ya lo hace» | ¿Cuál y qué módulo? | Lo comprobamos primero; si es así, se configura y no se desarrolla |
| 7 | «No sé qué automatizar» | ¿Qué tarea te da más pereza? | Para eso está el diagnóstico: hasta 5 procesos puntuados |
| 8 | «No tienes referencias» | ¿Qué te daría seguridad? | Cierto, estamos empezando. Demo ejecutable, piloto acotado y aceptación por escrito |
| 9 | «Eres muy pequeño; ¿y si desapareces?» | ¿Qué sistema no podría parar? | Cuentas a tu nombre, documentación, exportación de flujos y plan de reversión |
| 10 | «La IA se equivoca» | ¿En qué decisión te preocupa? | Sí. Por eso reglas donde bastan, validaciones y revisión humana |
| 11 | «Me preocupan los datos» | ¿Qué datos? | Mínimos necesarios, contrato de encargo de tratamiento, cuentas tuyas y lista de proveedores |
| 12 | «Vais a quitar puestos de trabajo» | ¿Qué haría esa persona con esas horas? | Automatizamos la tarea repetida; la decisión sobre el equipo es tuya. Conviene explicarlo al equipo |
| 13 | «El equipo no lo va a usar» | ¿Qué pasó la última vez? | Quien hace la tarea participa en el diseño y en las pruebas |
| 14 | «No tenemos tiempo para esto» | ¿Cuánto te quita hoy la tarea? | Pedimos 90 minutos y ejemplos; el resto lo asumimos |
| 15 | «Cada caso nuestro es distinto» | ¿Podemos ver los 10 últimos? | Si de verdad lo es, te lo diremos. A menudo hay una parte común |
| 16 | «Quiero garantía de ahorro» | ¿Qué medirían? | Medimos antes y después; no garantizamos una cifra que depende del uso |
| 17 | «¿Hay subvención o Kit Digital?» | ¿Condiciona la decisión? | A diciembre de 2026 no vimos convocatoria abierta. Comprueba la fuente oficial; no contamos con ella |
| 18 | «Envíeme información» | ¿Sobre qué proceso, para que sea útil? | Te la envío porque me la pides; ¿te llamo el martes para resolver dudas? |
| 19 | «Me lo pienso» | ¿Qué te falta para decidir? | Acordemos una fecha; si es no, también me sirve saberlo |
| 20 | «Tengo que consultarlo» | ¿Con quién y qué preguntará? | Te preparo una página para esa persona o la vemos juntos |
| 21 | «Esperaremos a la factura electrónica» | ¿Tu volumen supera los 8 M€? | Si no, el plazo es octubre de 2028; prepararse no obliga a correr ni a esperar |
| 22 | «Probamos otra automatización y fue mal» | ¿Qué falló exactamente? | Revisemos eso antes. Si la causa es el proceso, primero se simplifica |
| 23 | «No quiero cuota mensual» | ¿Quién revisará los errores? | No es obligatoria. Te entregamos manual y el plazo de corrección incluido |
| 24 | «¿Puede hacerlo más rápido?» | ¿Qué ocurre si no está esa fecha? | Se puede recortar alcance; no las pruebas |

## 7. Seguimiento

Solo sobre lo que la persona ha pedido (véase el documento de plantillas y cumplimiento).

| Cuándo | Acción |
|---|---|
| Mismo día | Resumen y siguiente paso con fecha |
| Día 3 tras la propuesta | Llamada acordada para dudas |
| Día 10 | Un dato o aclaración útil sobre su caso |
| Día 21 | «¿Sigue en pie o lo cierro?» |
| Día 45 | Marcar como perdida y anotar motivo. No insistir más |

Acordar en la reunión cuándo y por dónde se hará el seguimiento. Si pide que no se le contacte, se anota y se respeta de inmediato.

## 8. Negociación

- Antes de hablar de precio, confirmar alcance, exclusiones y criterio de aceptación.
- **No se rebaja el precio sin reducir alcance.** Se puede quitar un sistema, una sesión presencial o el informe mensual.
- Mínimos: diagnóstico 550 €, piloto 1.900 €, proyecto 5.200 €. Presupuestar horas estimadas más un 25 %.
- Calendario de pago propuesto: 50 % al aceptar y 50 % a la entrega. En proyectos largos, 40/30/30.
- Sin exclusividades ni trabajo gratis «a modo de prueba». La prueba es el piloto.
- Precio de lanzamiento a cambio de testimonio: no. El testimonio no se compra ni se condiciona.
- Si piden cambios de alcance: nota de cambio con horas, precio y plazo, firmada antes de hacerlo.
- Autoridad del titular: aplazar pagos o ampliar la garantía solo por escrito y tras calcular el coste.

| Piden | Respuesta | Contrapartida posible |
|---|---|---|
| 15 % de descuento | «Puedo ajustar el alcance» | Menos integraciones o formación |
| Pagar todo al final | «Necesito una señal para reservar horas» | Hitos más pequeños |
| Garantía de un año | «Eso es mantenimiento» | Cuidado Base |
| Incluir migración de datos | «No está en el piloto» | Presupuesto aparte |

**Cuándo retirarse:** regateo sin alcance, exigencia de resultados garantizados, petición de saltarse consentimientos o de acceder a datos sin base, impagos anteriores conocidos o trato abusivo.

### Cómo hablar del retorno

1. Calcular delante del cliente, con sus tiempos y volúmenes, incluido el mantenimiento y las licencias.
2. Decir el plazo tal cual sale: «Con estos datos, la inversión se recupera en unos N meses».
3. Si pasa de 12 meses, decidir por control, errores o capacidad, o buscar otra tarea de recuperación más corta. Si pasa de 24, desaconsejarlo salvo una razón no económica clara.

## 9. Cierre

1. Resumir: «El problema es X, se mide así, haremos Y, no haremos Z, cuesta N más IVA y se acepta cuando...».
2. Preguntar sin rodeos: «¿Quieres que lo hagamos?» o «¿Reservo el inicio para la semana del...?».
3. Callar y esperar.
4. Si hay duda, identificar cuál. Si es no, pedir el motivo y agradecer.

### Lista antes de empezar

- [ ] Presupuesto aceptado por escrito y contrato firmado (15_LEGAL_Y_SEGURIDAD, revisado por un profesional)
- [ ] Encargo de tratamiento si hay datos personales
- [ ] Primer pago recibido
- [ ] Responsable del cliente y quién atiende excepciones
- [ ] Accesos con mínimos permisos, entregados por canal seguro
- [ ] Línea base medida y criterio de aceptación
- [ ] Fecha de inicio y de revisión

> [!AVISO] Antes de cobrar
> Para vender y facturar hay que tener resuelta el alta de la actividad y los datos legales del titular. Confirmar con una gestoría. Las facturas deben salir de un programa de facturación, no del sistema interno.

## 10. Revisión mensual de ventas (60 minutos)

1. Actividad frente a la meta del plan.
2. Oportunidades sin siguiente paso: ninguna debe quedar así.
3. Motivos de los «no» y objeciones nuevas: actualizar este manual.
4. Horas reales frente a presupuestadas; si superan el 25 % de desviación, subir precio o recortar alcance.
5. Un solo cambio para el mes siguiente.
