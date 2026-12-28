---
titulo: Automatización en clínicas sin exponer datos de salud
slug: automatizacion-para-clinicas
descripcion: Citas, recordatorios, consentimientos y facturación en clínicas, con los límites de datos de salud, DPD y conservación de historias.
categoria: sector
cluster: sectores
keyword: automatizacion para clinicas
intencion: resolver
fecha: 2026-12-28
relacionados: rgpd-en-automatizaciones, whatsapp-business-automatizacion, reglamento-europeo-ia-pymes
---
Una clínica puede automatizar con bastante seguridad lo administrativo: confirmar citas, rellenar huecos, recoger formularios, facturar y avisar de pendientes. Lo clínico (diagnóstico, triaje, indicaciones) queda fuera salvo proyecto específico con su marco legal. La regla de oro: ningún dato de salud viaja más de lo imprescindible.

## Mapa de procesos

| Proceso | Valor habitual | Riesgo de datos |
| --- | --- | --- |
| Recordatorio y confirmación de cita | Menos huecos | Bajo si el mensaje no revela motivo |
| Lista de espera para huecos libres | Agenda mejor usada | Bajo |
| Cuestionarios previos y consentimientos | Menos papel en recepción | Alto: contienen salud |
| Facturación y remesas | Menos errores | Medio |
| Envío de informes | Menos llamadas | Alto: canal seguro obligatorio |
| Resumen de encuestas de satisfacción | Detectar problemas | Medio |

## El recordatorio bien hecho

```flujo
inicio: Cita creada en la agenda
paso: Mensaje con fecha, hora y centro, sin especialidad ni motivo
ok: Paciente confirma, cambia o anula
paso: Liberar hueco y ofrecerlo a lista de espera
humano: Recepción llama a quien no responde o necesita apoyo
fin: Agenda actualizada y registro
```

«Le recordamos su cita en la Clínica X el martes a las 10:00» basta. «Su cita de psiquiatría» en la pantalla de bloqueo de un móvil es un incidente.

## Ejemplo ficticio

Clínica de fisioterapia con 600 citas al mes y un 8 % de ausencias: 48 huecos. Si los avisos y la lista de espera recuperaran una cuarta parte serían 12 citas. Es un supuesto para probar, no un resultado: mida su tasa actual antes y compare dos o tres meses, controlando estacionalidad.

## Obligaciones que condicionan el diseño

- Los datos de salud son categoría especial del artículo 9 del RGPD y necesitan una excepción válida.
- La LOPDGDD (artículo 34.1) obliga a designar delegado de protección de datos a los centros legalmente obligados a mantener historias clínicas, salvo los profesionales que ejerzan a título individual.
- La Ley 41/2002 (artículo 17) exige conservar la historia clínica al menos cinco años desde el alta de cada proceso; la normativa autonómica puede ampliar plazos. El borrado automático debe respetarlo.
- El tratamiento masivo de datos sensibles puede requerir evaluación de impacto.

## WhatsApp y salud

La política de WhatsApp Business advierte contra usarlo para telemedicina o para pedir o enviar información de salud cuando la normativa exija protecciones reforzadas. Para recordatorios sin contenido clínico puede servir, con consentimiento y alternativa (SMS, teléfono). Los informes, por portal o canal cifrado con verificación de identidad. Vea [WhatsApp Business](/recursos/whatsapp-business-automatizacion/).

## IA en la clínica

Un asistente que conteste horarios o gestione citas debe identificarse como IA. Los sistemas de IA que son producto sanitario o parte de él siguen un régimen propio y de alto riesgo, con el calendario aplazado a agosto de 2028 para los productos del anexo I del Reglamento de IA. No improvise triaje con un chatbot general. Detalle en [Reglamento de IA](/recursos/reglamento-europeo-ia-pymes/).

## Antes de conectar

- [ ] Qué campos necesita cada paso.
- [ ] Contrato de encargo con cada proveedor y ubicación de datos.
- [ ] Accesos por rol: recepción no ve la historia.
- [ ] Registro de accesos.
- [ ] Qué pasa si el sistema cae un lunes.
- [ ] Revisión del delegado de protección de datos.

Vea [clínicas](/sectores/clinicas/) y [clínicas dentales](/sectores/clinicas-dentales/), la demostración de [formularios](/demos/11-formularios/) con datos ficticios y nuestra página de seguridad.

> [!LEGAL]
> Los tratamientos de salud requieren revisión del delegado de protección de datos o asesor. Este texto es divulgativo.

## Cuestionarios y consentimientos

Si digitaliza formularios, piense en el recorrido completo: enlace personal y caducable, identificación proporcionada, guardado directo en el sistema clínico o en un repositorio protegido y sin copias por correo. Un consentimiento informado no es una casilla: la información debe entregarse y poder preguntarse, y la firma electrónica elegida debe poder acreditarse. Revíselo con el asesor antes de sustituir el papel.

## Huecos y lista de espera

La lista de espera automática necesita reglas claras: a quién se avisa primero, cuánto tiempo tiene para contestar, qué ocurre si dos aceptan y cómo se evita avisar a quien pidió no recibir mensajes. Sin una confirmación única y atómica, dos personas acabarán citadas a la misma hora. Recepción debe poder ver y corregir la cola en cualquier momento.

## Plan de caída

Imprima o exporte cada mañana la agenda del día y deje escrito cómo se confirman citas sin el sistema. Es una medida de cinco minutos que evita una jornada caótica cuando falla la conexión o un proveedor.

## Facturación y mutuas

La facturación administrativa admite reglas claras: comprobar que cada cita realizada tiene cargo, que el importe coincide con la tarifa vigente y que no hay duplicados antes de generar la remesa. Las excepciones, como bonos, descuentos o coberturas de aseguradora, deben quedar en una lista de revisión. Evite que el concepto de la factura revele más información clínica de la necesaria.

## Cómo medir sin recoger datos de más

Trabaje con recuentos agregados: citas, ausencias, huecos recuperados, llamadas a recepción y facturas corregidas. Ninguno de esos indicadores necesita nombres ni diagnósticos. Fije la línea base de un mes normal y compare después, sin atribuir a la automatización cambios que vengan de vacaciones, campañas o nuevos profesionales.

## Quién decide

Designe a una persona de recepción y a otra responsable de datos para revisar el proyecto. La primera conoce las excepciones reales de la agenda; la segunda, los límites. Sin ambas, el diseño suele fallar en lo más cotidiano o en lo más delicado.

## Límites

Muchos programas de clínica no ofrecen API. A veces solo se puede automatizar alrededor, con exportaciones, y conviene decirlo antes de presupuestar.

> [!CTA]
> Empecemos por los huecos de agenda y la recepción, sin tocar la historia clínica. [Contacto](/contacto/).

## Fuentes

- [LOPDGDD, artículo 34 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673), consultado el 2026-12-28.
- [AEPD: tus derechos en relación con tus datos de salud](https://www.aepd.es/areas-de-actuacion/salud/tus-derechos-en-relacion-con-tus-datos-de-salud), consultado el 2026-12-28.
- [Política de mensajería de WhatsApp Business](https://whatsappbusiness.com/policy/), consultado el 2026-12-28.
- [Comisión Europea: marco normativo de la IA](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai), consultado el 2026-12-28.
