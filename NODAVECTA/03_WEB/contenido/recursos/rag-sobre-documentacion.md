---
titulo: RAG: un asistente que responde con sus documentos
slug: rag-sobre-documentacion
descripcion: Cómo funciona un asistente RAG sobre manuales y procedimientos, qué documentos preparar, cómo evaluarlo y cuándo no merece la pena.
categoria: tutorial
cluster: ia
keyword: rag sobre documentacion de empresa
intencion: informarse
fecha: 2026-12-28
relacionados: inyeccion-de-instrucciones, agentes-de-ia-para-empresas, rgpd-en-automatizaciones
---
RAG (generación aumentada con recuperación) significa que, antes de contestar, el sistema busca en sus documentos los fragmentos relevantes y se los entrega al modelo para que responda a partir de ellos, citando de dónde sale cada afirmación. No «aprende» su empresa: consulta. Por eso la calidad depende más de los documentos y de la búsqueda que del modelo.

## Cómo funciona, por dentro

```flujo
inicio: Documentos aprobados y vigentes
paso: Trocear por apartados e indexar con metadatos
paso: Una persona pregunta
ok: Buscar fragmentos permitidos para ese usuario
paso: El modelo redacta solo con esos fragmentos
ok: Mostrar respuesta con fuente y fecha
humano: Sin evidencia suficiente, derivar a una persona
fin: Registrar pregunta y valoración
```

Las dos piezas que más se descuidan son los permisos en la búsqueda y la salida «no lo encuentro».

## Antes de programar: la limpieza

- Un solo documento vigente por tema. Si conviven tres versiones de la tarifa, el asistente citará cualquiera.
- Propietario y fecha de revisión en cada documento.
- PDF escaneados: pasarlos por [OCR](/recursos/ocr-facturas/) y revisar tablas.
- Separar lo público, lo interno y lo restringido.
- Retirar datos personales que no sean necesarios.
- Títulos descriptivos: «Devoluciones de productos a medida» ayuda más que «Anexo 4».

## Cuándo no hace falta RAG

| Situación | Mejor opción |
| --- | --- |
| Diez preguntas que se repiten | Una página de [preguntas frecuentes](/preguntas-frecuentes/) bien escrita |
| Datos que cambian a cada momento, como stock | Consulta directa por API |
| Cálculos exactos o liquidaciones | Programa con reglas |
| Documentación desordenada y contradictoria | Ordenarla primero |
| Muchos documentos largos, preguntas variadas | RAG tiene sentido |

## Cómo se evalúa (antes de enseñárselo a nadie)

Prepare una hoja con 50 preguntas y la respuesta correcta, escritas por quien conoce el tema. Incluya:

- Preguntas fáciles y literales.
- Preguntas que exigen juntar dos documentos.
- Preguntas cuya respuesta **no** está: debe decirlo.
- Preguntas con premisa falsa: «¿cuál es el descuento del 40 %?».
- Preguntas sobre información a la que ese perfil no debe acceder.

Para cada una, anote si recuperó el fragmento correcto, si la respuesta es fiel a él y si la cita es real. Así se distingue un fallo de búsqueda de un fallo de redacción, que se arreglan de forma distinta.

## Ejemplo ficticio

Una empresa de instalaciones con 120 documentos entre manuales, procedimientos y garantías. Un técnico pregunta desde el móvil: «¿Cubre la garantía una placa dañada por sobretensión?». Respuesta deseable: la cláusula citada literalmente, con nombre del documento y fecha, y una línea que aclare que la decisión final es del responsable de garantías. Respuesta indeseable: un párrafo convincente sin fuente.

## Seguridad

Un documento puede contener instrucciones destinadas al modelo, puestas a propósito o copiadas de un correo. OWASP advierte de que el RAG no elimina el riesgo de [inyección de instrucciones](/recursos/inyeccion-de-instrucciones/). Controle quién puede añadir documentos al índice y aplique los permisos al recuperar, nunca pidiendo al modelo que «no lo cuente».

## Datos personales

Si el índice contiene datos de clientes o empleados, es un tratamiento con sus obligaciones: base jurídica, encargado del tratamiento con contrato, plazo de conservación y posibilidad de borrar. Borrar un documento del origen debe borrarlo también del índice y de las copias. Más en [RGPD en automatizaciones](/recursos/rgpd-en-automatizaciones/).

## Mantenimiento

- Sincronización automática desde la carpeta de documentos aprobados.
- Revisión mensual de preguntas sin respuesta: son lagunas de documentación.
- Repetir la batería de 50 preguntas al cambiar de modelo, de troceado o de documentos clave.

El coste recurrente suma consumo del modelo, almacenamiento del índice y esas horas de revisión. Calcúlelo con el [estimador](/herramientas/estimador/) antes de decidir.

La demostración de asistente documental funciona con documentos ficticios. El servicio está en procesamiento documental e inteligencia artificial.

## Decisiones de diseño que cambian el resultado

**Tamaño de los fragmentos.** Trocear por apartados con su título funciona mejor que cortar cada cierto número de caracteres: una cláusula partida por la mitad pierde su condición. Cada fragmento debería llevar documento, apartado, versión, fecha y nivel de acceso.

**Búsqueda combinada.** La búsqueda por significado encuentra sinónimos, pero puede fallar con códigos de pieza, números de norma o nombres propios. Combinarla con búsqueda por palabras exactas suele ayudar; compruébelo con su batería de preguntas.

**Umbral de «no lo sé».** Si los fragmentos recuperados son poco pertinentes, el sistema debe decirlo y ofrecer a quién preguntar. Es preferible a una respuesta fluida y falsa.

## Qué enseñar al equipo

- Comprobar la fuente antes de actuar en algo importante.
- Formular preguntas concretas, con el producto o el cliente.
- Marcar respuestas erróneas con un clic.
- No pegar datos personales en la pregunta si no hacen falta.

## Indicadores a seguir

Porcentaje de preguntas con respuesta valorada como útil, preguntas sin evidencia, documentos más citados y documentos que nunca se citan. Los últimos a menudo sobran o están mal titulados. Revisar estos cuatro datos una vez al mes dice dónde invertir: en la documentación, en la búsqueda o en la formación de quien pregunta.

## Un piloto pequeño

Empiece con un solo dominio, por ejemplo garantías, con veinte documentos revisados y cinco usuarios. En dos semanas sabrá qué preguntan de verdad, qué documentos faltan y si las respuestas ahorran tiempo. Amplíe por dominios, repitiendo la evaluación en cada uno, en lugar de volcar todo el servidor de una vez.

## Límites

Citar la fuente no garantiza que la interpretación sea correcta. No use un asistente así como único criterio en cuestiones legales, sanitarias o de seguridad. Tablas complejas y planos se recuperan peor que el texto corrido.

> [!CTA]
> Envíenos el índice de sus documentos, no su contenido, y le decimos si un asistente tiene sentido o si basta con ordenarlos. [Contacto](/contacto/).

## Fuentes

- [OWASP: inyección de instrucciones (LLM01)](https://genai.owasp.org/llmrisk/llm01-prompt-injection/), consultado el 2026-12-28.
- [RGPD, artículo 28](https://gdpr-info.eu/art-28-gdpr/), consultado el 2026-12-28.
