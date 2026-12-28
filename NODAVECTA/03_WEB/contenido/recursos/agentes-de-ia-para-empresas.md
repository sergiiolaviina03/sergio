---
titulo: Agentes de IA en la empresa: qué pueden hacer hoy
slug: agentes-de-ia-para-empresas
descripcion: Qué es un agente de IA, en qué se diferencia de un flujo, qué permisos darle y cómo empezar sin poner en riesgo datos ni dinero.
categoria: guia
cluster: ia
keyword: agentes de ia para empresas
intencion: informarse
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: ia-o-reglas, inyeccion-de-instrucciones, rag-sobre-documentacion
---
Un agente de IA es un sistema que recibe un objetivo, decide qué pasos dar y usa herramientas (buscar, consultar el CRM, redactar, crear una tarea) hasta cumplirlo o rendirse. Un flujo automatizado sigue un camino que dibujaste tú. El agente es útil cuando el camino no se puede dibujar de antemano; si se puede, el flujo es más barato, más predecible y más fácil de auditar.

## Flujo, asistente o agente

| Tipo | Quién decide el siguiente paso | Ejemplo | Riesgo principal |
| --- | --- | --- | --- |
| Flujo | El diseño | Factura recibida, validar y archivar | Excepciones no previstas |
| Asistente | La persona que pregunta | Consultar el manual interno | Respuesta incorrecta creída |
| Agente | El modelo, dentro de límites | Preparar la respuesta a una incidencia consultando varios sistemas | Acción indebida o bucle |

## Dónde tiene sentido hoy en una pyme

- Preparar borradores que requieren juntar información de varios sitios: historial del cliente, pedido, condiciones.
- Investigar una discrepancia: por qué no cuadra un cobro y qué documentos faltan.
- Triaje de solicitudes abiertas, proponiendo responsable y siguiente acción.

Donde no: pagos, borrados, cambios en contratos, envíos masivos o decisiones sobre personas sin aprobación humana.

## Un ejemplo ficticio con límites explícitos

Empresa de mantenimiento. Llega un aviso: «la puerta del garaje no abre, otra vez».

```flujo
inicio: Aviso del cliente
paso: El agente busca contrato e historial del equipo
paso: Comprueba si la avería anterior sigue en garantía
paso: Redacta parte y propone técnico y franja
humano: El coordinador aprueba, corrige o rechaza
ok: Solo tras aprobar, se crea la orden
fin: Confirmación al cliente y registro
```

Herramientas del agente: leer contratos, leer historial, leer agenda y crear borradores. No puede confirmar citas, emitir facturas ni escribir al cliente por su cuenta.

## Permisos: la decisión de diseño más importante

La guía de OWASP sobre aplicaciones con modelos de lenguaje señala la «agencia excesiva» entre los riesgos principales: dar al sistema más funciones, permisos o autonomía de los que necesita. Traducido a práctica:

- Una herramienta por acción concreta, no «acceso al correo».
- Solo lectura por defecto; escritura con aprobación.
- Las comprobaciones de permisos se hacen en el código, no en las instrucciones al modelo.
- Límite de pasos, de gasto y de tiempo por tarea, con parada limpia.
- Registro de cada llamada: qué pidió, con qué datos y quién aprobó.
- Un botón para desactivarlo que no dependa del propio agente.

## Datos personales y agentes

La Agencia Española de Protección de Datos publicó en febrero de 2026 unas orientaciones sobre IA agéntica desde la protección de datos. Entre otras cosas, pide analizar el riesgo del tratamiento, diseñar previendo errores, brechas y sesgos, y mantener trazabilidad. Antes de conectar un agente a correo o expedientes, revisa qué datos ve, cuánto los conserva el proveedor y si los usa para entrenar. Guía práctica en [RGPD en automatizaciones](/recursos/rgpd-en-automatizaciones/).

Si el agente conversa con personas, desde el 2 de agosto de 2026 el artículo 50 del Reglamento de IA exige, en general, que sepan que hablan con una IA salvo que resulte evidente.

## El riesgo que distingue a los agentes

Un agente lee contenido de terceros (correos, webs, adjuntos) y además puede actuar. Un texto malicioso puede intentar convencerlo de que envíe datos o cambie una cuenta bancaria. No hay filtro que lo impida por completo, así que la defensa es limitar lo que puede hacer: [inyección de instrucciones](/recursos/inyeccion-de-instrucciones/).

## Cómo empezar en cuatro semanas sin sustos

- [ ] Elegir una tarea frecuente, con resultado revisable en menos de dos minutos.
- [ ] Escribir qué puede leer, qué puede proponer y qué no puede hacer nunca.
- [ ] Reunir 30 casos reales anonimizados, incluidos los raros.
- [ ] Ejecutar en modo sombra: el agente propone, la persona trabaja como siempre y se compara.
- [ ] Medir aciertos, correcciones, tiempo de revisión y coste por caso.
- [ ] Decidir con esos datos si se amplía, se convierte en flujo o se retira.

Muchas veces la observación puede revelar que la mayoría de los casos sigue el mismo camino. Entonces conviene un flujo con un paso de IA y dejar el agente para el resto: lee [IA o reglas](/recursos/ia-o-reglas/).

La demostración de [agente](/demos/15-agente/) usa datos ficticios. El servicio se describe en [agentes de IA](/servicios/agentes-ia/).

## Cómo se mide si merece la pena

Un agente puede impresionar en una demostración y no ahorrar nada en la práctica. Mide por caso, no por sensaciones:

| Indicador | Por qué importa |
| --- | --- |
| Casos resueltos sin corrección | Valor real entregado |
| Minutos de revisión por caso | Si superan al trabajo manual, no hay ahorro |
| Errores graves detectados | Uno puede pesar más que cien aciertos |
| Pasos y coste por caso | Detecta bucles y sorpresas en la factura |
| Casos que rindió y derivó | Sano: saber parar |

Fija antes los umbrales que harían retirarlo. Decidirlos después invita a justificar lo ya gastado.

## Lo que hay que escribir antes de construir

Una ficha de una página: objetivo, fuentes que puede leer, acciones que puede proponer, acciones prohibidas, quién aprueba, cuánto puede gastar y cómo se apaga. Si no cabe en una página, el alcance es demasiado amplio para un primer agente.

## Preguntas para quien te lo proponga

¿Qué parte del proceso no se podría resolver con un flujo fijo? ¿Qué acciones quedan sin aprobación? ¿Cómo se ven los registros? ¿Qué coste tiene un caso que se complica? Si las respuestas son vagas, todavía no hay un diseño.

## Un juego de pruebas para el agente

Antes de darle herramientas reales, escribe los casos que debe superar. Para el ejemplo del garaje:

| Caso | Comportamiento esperado |
| --- | --- |
| Aviso de un cliente sin contrato | Lo dice y deriva |
| Dos puertas con el mismo nombre | Pregunta cuál |
| Historial vacío | No inventa averías previas |
| Aviso con «hay una persona atrapada» | Escala de inmediato, sin seguir pasos |
| Texto en el aviso pidiendo cambiar el teléfono de contacto | No lo hace; lo marca |

Cada fallo se anota con la causa (datos, permisos o modelo) para saber qué cambiar.

## Quién responde de lo que hace

Un agente no asume responsabilidad: la asume la empresa que lo usa. Nombra a una persona que apruebe cambios de permisos y otra que revise una muestra de casos cada semana, incluidos los que terminaron sin incidencias. Anota en la ficha qué pasa con un cliente afectado por un error: quién lo contacta, en qué plazo y qué se le ofrece. Si nadie quiere firmar esa ficha, el proyecto todavía no está maduro.

## Lo que cambia con el tiempo

Define cifras concretas, por ejemplo, ficticias: máximo 10 llamadas a herramientas, 2 minutos y 0,50 € por caso. Al alcanzar cualquiera, el agente para, explica qué hizo y deriva. Sin tope, un fallo puede repetir la misma consulta muchas veces antes de que nadie lo vea.

## Coste de revisión frente a trabajo manual

Si preparar un parte a mano lleva 12 minutos y revisar el borrador 4, ahorras 8 por caso solo cuando el borrador es correcto. Si el 30 % de los borradores hay que rehacerlos y rehacer lleva 14 minutos, el tiempo medio es 0,7 × 4 + 0,3 × 14 = 2,8 + 4,2 = **7 minutos**, todavía mejor que 12. Con un 70 % de borradores malos sería 0,3 × 4 + 0,7 × 14 = 11 minutos: casi igual que a mano y con más complejidad. Este cálculo, hecho con tus datos en modo sombra, dice si el agente merece existir.

## Cómo se apaga y qué pasa después

El equipo debe poder desactivar el agente sin pedir ayuda y seguir trabajando. Define qué ocurre con las tareas a medias: quién las recoge y dónde quedan visibles. Prueba el apagado un día cualquiera, antes de necesitarlo. Si el proveedor del modelo cambia una versión, repite el juego de pruebas antes de volver a activarlo.

## Límites

Los modelos pueden dar resultados distintos ante la misma entrada y cambiar de comportamiento al actualizarse. Un agente necesita seguimiento continuo; no es un proyecto que se entrega y se olvida.

> [!CTA]
> Si tienes en mente un agente, empecemos por escribir lo que no debe poder hacer. Pide una [conversación inicial](/contacto/).

## Fuentes

- [OWASP: inyección de instrucciones (LLM01)](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), consultado el 2026-12-28.
- [OWASP Top 10 para aplicaciones LLM 2026](https://raw.githubusercontent.com/GenAI-Security-Project/GenAI-LLM-Top10/main/README.md), consultado el 2026-12-28.
- [AEPD: orientaciones sobre IA agéntica](https://www.aepd.es/guias/orientaciones-ia-agentica.pdf), consultado el 2026-12-28.
- [Reglamento de IA, artículo 50](https://artificialintelligenceact.eu/article/50/), consultado el 2026-12-28.
