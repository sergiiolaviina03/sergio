---
titulo: RGPD en automatizaciones: lista antes de conectar
slug: rgpd-en-automatizaciones
descripcion: Qué revisar en RGPD y LOPDGDD antes de automatizar: base jurídica, encargados, transferencias, minimización, decisiones y brechas.
categoria: seguridad
cluster: seguridad
keyword: rgpd automatizacion
intencion: informarse
fecha: 2026-12-28
relacionados: reglamento-europeo-ia-pymes, inyeccion-de-instrucciones, automatizacion-para-clinicas
---
Automatizar no cambia sus obligaciones de protección de datos, pero sí multiplica su efecto: un flujo mal pensado copia datos personales a cinco servicios, los guarda en registros de ejecución y envía mensajes a quien no debía, mil veces al día. Antes de conectar nada, conviene responder a estas preguntas y dejarlo por escrito.

## La lista de comprobación

- [ ] **Finalidad**: ¿para qué se tratan estos datos en este flujo?
- [ ] **Base jurídica** del artículo 6: contrato, obligación legal, consentimiento, interés legítimo u otra. Debe identificarse para cada finalidad.
- [ ] **Datos especiales** del artículo 9 (salud, afiliación sindical, biometría y demás): ¿hay una excepción que lo permita?
- [ ] **Minimización** (artículo 5.1.c): ¿viajan solo los campos necesarios?
- [ ] **Encargados**: contrato del artículo 28 con cada proveedor que trate datos por su cuenta, y lista de subencargados.
- [ ] **Ubicación y transferencias** fuera del Espacio Económico Europeo.
- [ ] **Conservación**: cuánto duran en el destino y en los registros de la plataforma.
- [ ] **Registro de actividades** (artículo 30) actualizado.
- [ ] **Derechos**: ¿sabe dónde están todas las copias para acceder, rectificar o suprimir?
- [ ] **Seguridad**: cuentas individuales, doble factor, claves fuera del flujo, permisos mínimos.
- [ ] **Evaluación de impacto** (artículo 35) si el tratamiento probablemente entraña un alto riesgo.
- [ ] **Brechas**: quién decide y en qué plazo.

Sobre el registro: la exención del artículo 30.5 para organizaciones de menos de 250 personas tiene condiciones que muchas pymes no cumplen, por ejemplo cuando el tratamiento no es ocasional. No la dé por hecha.

## Qué debe decir el contrato de encargo

El artículo 28.3 exige, entre otros puntos: objeto, duración, naturaleza y finalidad; tipos de datos e interesados; tratar solo con instrucciones documentadas, también en transferencias; confidencialidad del personal; medidas de seguridad; condiciones para subcontratar; ayuda con derechos y obligaciones; supresión o devolución al terminar; y posibilidad de auditoría. Los contratos estándar de los grandes proveedores suelen existir, pero hay que aceptarlos y archivarlos, y comprobar que el plan contratado los incluye.

## Transferencias a Estados Unidos

A finales de 2026, el Marco de Privacidad de Datos UE-EE. UU. sigue vigente. El Tribunal General desestimó en septiembre de 2025 el recurso de anulación (asunto Latombe), pero hay un recurso de casación pendiente (C-703/25 P) y debate sobre la independencia de la autoridad estadounidense que lo supervisa. Recomendación práctica: compruebe que su proveedor está adherido o usa cláusulas contractuales tipo, y sepa qué haría si el marco cayera.

## Decisiones automatizadas

El artículo 22 reconoce el derecho a no ser objeto de decisiones basadas únicamente en tratamiento automatizado con efectos jurídicos o significativos, con excepciones (contrato, autorización legal, consentimiento explícito) y garantías como obtener intervención humana e impugnar. Una aprobación que alguien pulsa sin mirar no es intervención real.

## Correos y mensajes comerciales

Esto no es solo RGPD: el artículo 21 de la LSSI prohíbe las comunicaciones comerciales electrónicas no solicitadas o autorizadas, con una excepción para clientes con relación contractual previa y productos similares propios, siempre con forma sencilla y gratuita de oponerse. Un flujo de seguimiento de presupuestos o de reactivación debe respetarlo.

## Ejemplo ficticio: de cinco copias a dos

```flujo
inicio: Formulario de solicitud de presupuesto
ok: Pedir solo nombre, contacto y necesidad
paso: Guardar en el CRM
paso: Avisar al equipo con enlace a la ficha, sin datos
humano: Responder desde el CRM
fin: Borrado programado si no hay relación
```

La versión anterior reenviaba todo por correo, lo copiaba a una hoja compartida y a un chat. Cada copia es un sitio que borrar y que proteger.

## Trampas habituales

- Registros de ejecución con DNI, diagnósticos o nóminas visibles para todo el equipo.
- Probar con datos reales en un entorno de pruebas sin protección.
- Cuentas de automatización a nombre de un empleado que se va.
- Enviar documentos a un servicio de IA gratuito sin contrato.

La AEPD ha publicado orientaciones específicas sobre [IA agéntica](/recursos/agentes-de-ia-para-empresas/) si su automatización toma decisiones. Lea también [Reglamento de IA](/recursos/reglamento-europeo-ia-pymes/) y nuestra política de [seguridad](/seguridad/).

> [!LEGAL]
> Este artículo es divulgativo. La base jurídica, la evaluación de impacto y los contratos deben revisarlos un asesor o delegado de protección de datos que conozca su caso.

## El mapa de datos en media hora

Antes de construir, dibuje una tabla con una fila por cada sistema que toca el flujo:

| Sistema | Datos | Rol | Dónde se almacenan | Cuánto |
| --- | --- | --- | --- | --- |
| Formulario web | Nombre y contacto | Encargado | Según proveedor | Hasta copiar al CRM |
| Plataforma de flujos | Todo lo que pasa | Encargado | Según región contratada | Plazo del registro |
| CRM | Ficha y notas | Encargado | Según proveedor | Mientras haya relación |
| Correo interno | Avisos | Según servicio | Buzones | Política de correo |

La fila de la plataforma de automatización es la que más se olvida: muchas guardan el contenido de cada ejecución para depurar. Reduzca su plazo, oculte campos sensibles si la herramienta lo permite y restrinja quién puede verlo.

## Cuándo parar y preguntar

Antes de seguir, consulte a su delegado o asesor si el flujo trata salud, biometría o datos de menores, si puntúa o clasifica personas, si combina fuentes para perfilar o si vigila a empleados. Diseñar primero y preguntar después sale caro, porque lo habitual es tener que rehacer el flujo.

## Revisión periódica

Una vez al año, o cuando cambie un proveedor, repase la lista: flujos que ya no se usan, accesos de personas que se fueron, datos que siguen en registros antiguos. Apagar un flujo obsoleto es la medida de protección de datos más barata que existe.

## Límites

No cubre normativa sectorial (sanidad, finanzas, laboral) ni criterios concretos de cada autoridad autonómica.

> [!CTA]
> Al diseñar un flujo incluimos el mapa de datos y de copias. Vea la [auditoría de procesos](/servicios/auditoria-de-procesos/) o [escríbanos](/contacto/).

## Fuentes

- [Reglamento (UE) 2016/679 en EUR-Lex](https://eur-lex.europa.eu/legal-content/ES/TXT/HTML/?uri=CELEX:32016R0679), consultado el 2026-12-28.
- [RGPD, artículo 28](https://gdpr-info.eu/art-28-gdpr/), [artículo 22](https://gdpr-info.eu/art-22-gdpr/), [artículo 33](https://gdpr-info.eu/art-33-gdpr/) y [artículo 35](https://gdpr-info.eu/art-35-gdpr/), consultados el 2026-12-28.
- [LOPDGDD, Ley Orgánica 3/2018 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2018-16673), consultado el 2026-12-28.
- [LSSI, Ley 34/2002 (BOE)](https://www.boe.es/buscar/act.php?id=BOE-A-2002-13758), consultado el 2026-12-28.
- [Estado del Marco de Privacidad de Datos tras Latombe](https://privycdp.org/regulation/gdpr-transfers-after-latombe-schrems-iii), fuente secundaria, consultada el 2026-12-28.
