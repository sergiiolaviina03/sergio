"""Índice y fichas de los nueve servicios."""
from comun import *

P = paquete
MANT = PRE['mantenimiento']


def S(slug, nombre, corto, title, desc, h1, entra, problema, si, no, como, entregas, precio, faqs, filtro, demos):
    return dict(slug=slug, nombre=nombre, corto=corto, title=title, desc=desc, h1=h1, entra=entra, problema=problema, si=si, no=no,
                como=como, entregas=entregas, precio=precio, faqs=faqs, filtro=filtro, demos=demos)


SERVICIOS = [
    S('auditoria-de-procesos', 'Auditoría de procesos', 'Medimos cómo se trabaja de verdad y decidimos qué merece automatizarse.',
      'Auditoría de procesos para pymes | Nodavecta', 'Observamos y medimos tus procesos, los puntuamos con el Índice NODA y entregamos un plan con costes, riesgos y orden de ejecución.',
      'Antes de automatizar, mirar.',
      'La mayoría de los flujos que fracasan automatizan el proceso que alguien describió en una reunión, no el que ocurre. La auditoría va al segundo.',
      ['Pregunta a tres personas cómo se hace una tarea y oirás tres versiones. La diferencia entre ellas suele ser justo donde están los errores: la excepción que solo conoce una persona, la hoja paralela, el aviso que se manda por si acaso.',
       'Observamos ejecuciones reales, cronometramos una muestra y anotamos cada desvío. Con eso construimos el mapa actual, el propuesto y la cuenta económica por escenarios. A veces la conclusión es quitar un paso y no automatizar nada; también la entregamos.'],
      ['Hay varias tareas candidatas y no está claro cuál primero', 'Los datos pasan a mano entre dos o más programas', 'Dependéis de una persona para que algo salga', 'Se va a invertir y quieres una línea base para medir después'],
      ['Ya tienes clara una tarea concreta, pequeña y estable: ve directo a un piloto', 'El proceso va a cambiar en las próximas semanas', 'No hay nadie con autoridad para decidir cambios'],
      [('Preparación', 'Lista de procesos, responsables y sistemas. Acuerdo de confidencialidad y accesos de solo lectura.'),
       ('Observación', 'Sesiones con quien hace el trabajo. Medimos tiempos y frecuencias y recogemos excepciones reales.'),
       ('Puntuación', 'Cada oportunidad recibe su Índice NODA: nueve criterios, misma fórmula que en la web.'),
       ('Devolución', 'Informe, matriz impacto y esfuerzo y plan de implantación. La decisión es tuya.')],
      ['Mapa actual y propuesto de cada proceso', 'Línea base de tiempos y errores', 'Índice NODA por oportunidad', 'Análisis económico con escenarios', 'Plan de implantación ordenado'],
      f'{precio_txt(P("auditoria"))} + IVA, hasta 3 departamentos y 15 procesos. Para empezar más pequeño, el Diagnóstico NODA: {precio_txt(P("diagnostico"))}.',
      [('¿En qué se diferencia del diagnóstico?', f'El diagnóstico ({precio_txt(P("diagnostico"))}) puntúa hasta 5 procesos en una sesión. La auditoría incluye observación y medición de tiempos, hasta 15 procesos y plan de implantación.'),
       ('¿Qué pasa si la conclusión es no automatizar?', 'Te lo decimos por escrito, con el motivo y lo que habría que cambiar para que tuviera sentido. El informe es tuyo en cualquier caso.'),
       ('¿Necesitáis acceso a nuestros datos?', 'Para observar basta con ver el trabajo. Si hace falta una muestra de documentos, se pide anonimizada siempre que sea posible.')],
      ['administracion', 'operaciones'], ['10-tareas-admin', '12-informe-direccion']),

    S('automatizacion-a-medida', 'Automatización a medida', 'Flujos que ejecutan el trabajo repetido, con excepciones, registro y vuelta atrás.',
      'Automatización de procesos a medida | Nodavecta', 'Diseñamos y probamos flujos que conectan correo, hojas, ERP y CRM, con excepciones, registro, documentación y plan de reversión.',
      'El flujo, y todo lo que pasa cuando algo falla.',
      'Que un dato viaje solo el día bueno es fácil. Lo que separa un juguete de una herramienta de trabajo es el día en que llega mal.',
      ['Construimos sobre Make, n8n, Power Automate o código propio según dónde viven tus datos, quién lo va a mantener y cuánto cuesta cada ejecución. La herramienta se elige después de entender el proceso, no antes.',
       'Cada flujo lleva desde el primer día: validaciones de entrada, control de duplicados, reintentos sin repetir efectos, registro de cada ejecución, aviso cuando se para y una forma manual de seguir trabajando si todo falla.'],
      ['Una tarea se repite cada semana con reglas que se pueden escribir', 'La información entra en formato digital', 'Hay una persona que sabe resolver las excepciones'],
      ['Las reglas se deciden sobre la marcha cada vez', 'Ocurre tres veces al año', 'Se quiere sustituir el criterio profesional, no el tecleo'],
      [('Ficha de proceso', 'Entradas, salidas, reglas, excepciones y quién decide qué.'), ('Entorno de pruebas', 'Se construye con datos ficticios o copias, nunca sobre producción.'),
       ('Pruebas', 'Casos normales, casos límite y fallos provocados. Acta con resultados.'), ('Puesta en marcha', 'Periodo en paralelo, formación y documentación.')],
      ['Flujo en tu cuenta, a tu nombre', 'Pruebas documentadas', 'Manual de uso y de incidencias', 'Plan de reversión'],
      f'Piloto {precio_txt(P("piloto")).lower()} (1 flujo, hasta 2 sistemas). Proyecto {precio_txt(P("proyecto")).lower()} (hasta 4 sistemas). Más IVA y licencias.',
      [('¿De quién es lo que se construye?', 'Las cuentas de las plataformas se crean a tu nombre y recibes la documentación. Si dejas de trabajar con nosotros, el flujo sigue siendo tuyo.'),
       ('¿Cuánto tarda un piloto?', 'Depende del acceso a los sistemas y de las excepciones. Cada ficha del catálogo indica un rango de días; la propuesta fija el plazo.'),
       ('¿Y si cambia nuestro programa de facturación?', 'El flujo necesitará adaptarse. Por eso documentamos cada conexión y ofrecemos mantenimiento; no está incluido en la corrección de defectos.')],
      ['administracion', 'ventas', 'operaciones'], ['01-facturas', '03-presupuestos']),

    S('inteligencia-artificial', 'Inteligencia artificial aplicada', 'IA donde hay lenguaje o documentos variables; reglas donde basta con reglas.',
      'Inteligencia artificial para pymes | Nodavecta', 'Usamos IA para leer, clasificar y redactar donde las reglas no llegan, midiendo aciertos con tus ejemplos y con revisión humana.',
      'IA con un porcentaje de acierto que puedes mirar.',
      'Un modelo de lenguaje es útil para entender un correo escrito de cualquier manera. Para sumar una factura, una fórmula es mejor, más barata y no se equivoca.',
      ['Antes de poner un modelo en producción preparamos un conjunto de prueba con ejemplos tuyos ya resueltos y medimos cuántos acierta, cuántos falla y en cuáles duda. Ese número, y no una demostración bonita, decide si se usa.',
       'Fijamos qué puede hacer el modelo (proponer, extraer, resumir) y qué no (enviar, pagar, borrar). Los textos que llegan de fuera se tratan como datos, nunca como instrucciones.'],
      ['Hay que clasificar o resumir texto libre en volumen', 'Los documentos llegan con formatos distintos', 'Se redactan respuestas parecidas pero no idénticas', 'Se busca en mucha documentación interna'],
      ['Una regla sencilla resuelve el 100 %', 'Un error sin revisar tendría consecuencias graves', 'No hay ejemplos con los que comprobar la calidad', 'Los datos no pueden salir de la empresa y no hay presupuesto para alojamiento propio'],
      [('Caso y riesgo', 'Qué decide, sobre quién y qué pasa si falla. Revisamos el nivel de riesgo aplicable.'), ('Conjunto de prueba', 'Entre 50 y 200 ejemplos representativos, resueltos por tu equipo.'),
       ('Medición', 'Aciertos, errores, coste por documento y tiempo.'), ('Supervisión', 'Umbral de confianza: por debajo, decide una persona.')],
      ['Informe de evaluación con cifras', 'Flujo con revisión humana configurable', 'Control de coste por consumo', 'Ficha de uso y limitaciones'],
      f'Se presupuesta como piloto ({precio_txt(P("piloto")).lower()}) o proyecto. El consumo del proveedor del modelo se paga aparte y se estima antes.',
      [('¿Entrenáis un modelo con nuestros datos?', 'En general no hace falta. Se usan modelos existentes con tus documentos como contexto, y se revisan las condiciones del proveedor sobre retención y entrenamiento.'),
       ('¿Qué pasa si el modelo se inventa algo?', 'Puede ocurrir. Se le obliga a citar la fuente o a responder que no lo sabe, se comprueban los datos con reglas y las salidas con efecto externo pasan por una persona.'),
       ('¿Nos afecta el Reglamento Europeo de IA?', 'Depende del uso. La mayoría de tareas administrativas son de riesgo bajo, pero usos como la selección de personal figuran como alto riesgo en el anexo III, con obligaciones aplicables desde el 2 de diciembre de 2027. Lee nuestra <a href="/recursos/reglamento-europeo-ia-pymes/">guía del reglamento</a> y consulta con un profesional.')],
      ['ia', 'correo', 'atencion-cliente'], ['02-correos', '07-asistente-documental']),

    S('agentes-ia', 'Agentes de IA', 'Asistentes que encadenan pasos dentro de límites explícitos y con aprobación.',
      'Agentes de IA con control humano | Nodavecta', 'Agentes que consultan, preparan y proponen acciones con permisos mínimos, límites de gasto, registro completo y aprobación humana.',
      'Un agente es un becario muy rápido. Dale llaves con cuidado.',
      'Un agente decide qué herramienta usar y en qué orden. Eso aporta flexibilidad y también una forma nueva de equivocarse.',
      ['Tiene sentido cuando los pasos no son siempre los mismos: preparar la respuesta a una consulta mirando el pedido, el historial y la política de devoluciones. Si los pasos son fijos, un flujo normal es más previsible y más barato.',
       'Nuestros agentes tienen una lista cerrada de herramientas, permisos de solo lectura salvo excepción, un máximo de pasos y de gasto por tarea, y no ejecutan nada irreversible sin que alguien pulse un botón.'],
      ['La tarea requiere consultar varias fuentes según el caso', 'La salida es una propuesta que alguien revisa', 'Los errores se detectan antes de tener efecto'],
      ['El proceso es siempre igual', 'El agente tendría que pagar, firmar o borrar sin revisión', 'No se puede registrar lo que hace'],
      [('Límites', 'Qué puede leer, qué puede escribir y qué jamás.'), ('Herramientas', 'Funciones concretas en lugar de acceso libre a los sistemas.'),
       ('Pruebas adversas', 'Incluimos intentos de inyección de instrucciones.'), ('Supervisión', 'Registro de cada paso y botón de parada.')],
      ['Especificación de permisos', 'Pruebas de abuso documentadas', 'Panel o registro de actividad', 'Procedimiento de parada'],
      f'Proyecto {precio_txt(P("proyecto")).lower()} + IVA y consumos. Recomendamos validar antes con un piloto de {precio_txt(P("piloto")).lower()}.',
      [('¿Puede un correo malicioso dar órdenes al agente?', 'Es el riesgo principal. Se mitiga separando instrucciones de datos, limitando herramientas y exigiendo aprobación; no existe protección total. <a href="/recursos/inyeccion-de-instrucciones/">Cómo funciona el ataque</a>.'),
       ('¿Sustituye a una persona?', 'No planteamos agentes como sustitutos. Preparan el trabajo para que la persona decida más rápido.')],
      ['ia', 'atencion-cliente'], ['15-agente', '07-asistente-documental']),

    S('rpa', 'RPA', 'Un robot de software para programas sin conexión, con sus límites claros.',
      'RPA para pymes: cuándo sí y cuándo no | Nodavecta', 'Automatizamos programas sin API imitando clics y teclado, solo cuando no hay vía mejor, con vigilancia y plan para cuando cambie la pantalla.',
      'RPA: el último recurso que a veces es el único.',
      'Si el programa no tiene API, ni importación, ni base de datos accesible, queda hacer lo que hace una persona: abrir, buscar, teclear.',
      ['Funciona, pero es frágil: una ventana nueva, un botón que cambia de sitio o una actualización pueden pararlo. Antes de proponerlo comprobamos, en este orden, si hay API, exportación programada, importación de ficheros o conexión a datos.',
       'Cuando se usa, el robot verifica que está en la pantalla correcta antes de escribir, se detiene ante lo inesperado y guarda evidencia de cada paso.'],
      ['Programa antiguo o cerrado sin ninguna integración', 'Volumen suficiente para justificar el mantenimiento', 'Pantallas estables'],
      ['Existe una API o un fichero de importación', 'La web de terceros prohíbe el acceso automatizado en sus condiciones', 'Hay verificaciones tipo CAPTCHA o firma personal'],
      [('Alternativas', 'Se descartan primero las vías más robustas.'), ('Grabación y diseño', 'Pasos, comprobaciones y capturas de control.'), ('Vigilancia', 'Aviso inmediato si no reconoce una pantalla.'), ('Mantenimiento', 'Revisión tras actualizaciones del programa.')],
      ['Robot con comprobaciones de pantalla', 'Registro con evidencias', 'Procedimiento manual de respaldo'],
      'Se presupuesta como piloto o proyecto según pantallas y excepciones. Power Automate Desktop u otra licencia puede ser necesaria.',
      [('¿Es más barato que integrar por API?', 'Suele ser más barato de empezar y más caro de mantener. Comparamos ambas cosas antes de decidir: <a href="/recursos/rpa-vs-api/">RPA frente a API</a>.'),
       ('¿Necesita un ordenador encendido?', 'En general sí, o una máquina virtual. Forma parte del coste que indicamos.')],
      ['integraciones', 'administracion'], ['10-tareas-admin', '08-crm']),

    S('integraciones-api', 'Integraciones y API', 'Tus programas intercambian datos una sola vez, sin copiar y pegar.',
      'Integración de programas y API | Nodavecta', 'Conectamos ERP, CRM, tienda online, contabilidad y hojas por API o webhooks, sin duplicados y con conciliación periódica.',
      'Un dato se escribe una vez.',
      'Cada vez que alguien copia un dato de un programa a otro, crea una segunda verdad. Tarde o temprano dejan de coincidir.',
      ['Definimos qué sistema manda sobre cada dato, cómo se identifica un mismo cliente en dos sitios y qué pasa si uno de los dos no responde. Sin esas tres decisiones, una integración solo reparte errores más deprisa.',
       'Usamos webhooks cuando el origen puede avisar y consultas programadas cuando no. Los envíos son idempotentes: repetir un mensaje no crea un segundo pedido.'],
      ['Tienda online y facturación separadas', 'CRM que nadie actualiza porque obliga a repetir datos', 'Informes hechos pegando exportaciones'],
      ['Uno de los sistemas se va a cambiar pronto', 'El proveedor no permite acceso y no ofrece exportación'],
      [('Inventario de datos', 'Campos, propietario y calidad.'), ('Contrato de integración', 'Formatos, errores, reintentos.'), ('Carga inicial', 'Depuración de duplicados antes de sincronizar.'), ('Conciliación', 'Comprobación periódica de que ambos lados coinciden.')],
      ['Integración documentada', 'Mapa de campos', 'Informe de conciliación', 'Alertas de fallo'],
      f'Piloto {precio_txt(P("piloto")).lower()} para dos sistemas; proyecto {precio_txt(P("proyecto")).lower()} hasta cuatro. Más IVA.',
      [('¿Y si nuestro programa no tiene API?', 'Se valoran importación y exportación de ficheros, acceso a datos autorizado por el proveedor o, en último caso, RPA.'),
       ('¿Dónde se guardan las claves?', 'En el gestor de credenciales de la plataforma o del servidor, nunca en hojas ni en el código.')],
      ['integraciones', 'ventas', 'datos'], ['08-crm', '13-inventario', '09-conciliacion']),

    S('procesamiento-documental', 'Procesamiento documental', 'Facturas, albaranes y formularios que se leen, validan y archivan.',
      'Procesamiento de documentos y OCR | Nodavecta', 'Lectura de facturas, albaranes y contratos con OCR y validaciones: lo que cuadra avanza y lo dudoso lo revisa una persona.',
      'Leer documentos no es lo difícil. Saber cuándo se ha leído mal, sí.',
      'Ningún sistema lee el 100 %. El diseño parte de ahí: cada dato extraído se comprueba contra algo.',
      ['Si el PDF tiene texto, se lee directamente; si es una foto, se aplica OCR. Después vienen las comprobaciones: la letra del NIF, que base más impuestos dé el total, que el proveedor exista, que el número no se haya registrado ya.',
       'Lo que pasa todos los controles avanza. Lo que no, llega a una bandeja de revisión con el motivo escrito y el documento al lado. El resultado es que se revisan excepciones en lugar de teclearlo todo.'],
      ['Decenas o cientos de documentos al mes', 'Se vuelven a teclear los mismos campos', 'Se pierden facturas entre correos y carpetas'],
      ['Muy pocos documentos y todos distintos', 'Manuscritos de mala calidad como fuente principal', 'Se quiere contabilizar sin ninguna revisión'],
      [('Muestra', 'Documentos reales anonimizados, incluidos los feos.'), ('Campos y reglas', 'Qué se extrae y cómo se valida.'), ('Medición', 'Acierto por campo, no un porcentaje global.'), ('Bandeja', 'Revisión de dudas y correcciones registradas.')],
      ['Extracción con validaciones', 'Bandeja de excepciones', 'Archivo ordenado y buscable', 'Informe de acierto por campo'],
      f'Piloto {precio_txt(P("piloto")).lower()} + IVA y coste por página del servicio de lectura, si se usa.',
      [('¿Sirve para la factura electrónica?', 'Las facturas estructuradas se leen sin OCR. A 28 de diciembre de 2026, la factura electrónica entre empresas será exigible desde el 6 de octubre de 2027 para quienes superen 8 millones de euros de volumen de operaciones y desde el 6 de octubre de 2028 para el resto; Verifactu, desde el 6 de octubre de 2028 (Real Decreto-ley 43/2026). Los calendarios ya han cambiado antes: confírmalos con tu asesoría.'),
       ('¿Cuánto acierta?', 'Depende de tus documentos. Lo medimos con tu muestra antes de prometer nada. En la <a href="/demos/01-facturas/">demo de facturas</a> se ve cómo trata los fallos.')],
      ['administracion', 'datos'], ['01-facturas', '07-asistente-documental', '09-conciliacion']),

    S('formacion', 'Formación práctica', 'Tu equipo aprende con sus propias tareas y sabe qué hacer cuando algo se para.',
      'Formación en automatización e IA | Nodavecta', 'Talleres prácticos de automatización e IA para equipos de pymes, con vuestros casos, normas de uso seguro y material para repasar.',
      'Formación con el trabajo del lunes delante.',
      'Un curso genérico se olvida en una semana. Practicar con la tarea que cada persona hace de verdad, no tanto.',
      ['Preparamos ejercicios con tus formatos, anonimizados. Cubrimos qué datos no deben pegarse nunca en una herramienta de IA, cómo revisar una respuesta, cómo mantener una automatización sencilla y cuándo pedir ayuda.',
       'El artículo 4 del Reglamento Europeo de IA, aplicable desde febrero de 2025, pide a quienes usan IA que adopten medidas para la alfabetización de su personal en esta materia. No fija un nivel concreto ni exige un certificado: la formación es una de esas medidas, no una acreditación de cumplimiento.'],
      ['El equipo ya usa IA sin normas', 'Se va a implantar un flujo y habrá que convivir con él', 'Quieren resolver pequeñas automatizaciones por su cuenta'],
      ['Se busca un título oficial: no lo damos', 'No habrá tiempo después para aplicar lo aprendido'],
      [('Encuesta breve', 'Nivel, herramientas y tareas.'), ('Sesión de 3 horas', 'Demostración corta y mucha práctica.'), ('Material', 'Guía de una página por tarea.'), ('Seguimiento', 'Dudas por escrito durante dos semanas.')],
      ['Ejercicios con tus casos', 'Normas internas de uso de IA (borrador)', 'Material de repaso', 'Registro de asistencia'],
      f'{eur(PRE["otros"][0]["precio"])} + IVA por sesión de 3 horas, grupo de hasta 10 personas.',
      [('¿Online o presencial?', 'Ambos. Presencial en Madrid; desplazamientos fuera se presupuestan aparte.'), ('¿Hace falta saber programar?', 'No.')],
      ['rrhh', 'ia'], ['11-formularios']),

    S('mantenimiento', 'Mantenimiento', 'Vigilancia, ajustes y mejoras para que lo que funciona siga funcionando.',
      'Mantenimiento de automatizaciones | Nodavecta', 'Planes mensuales de vigilancia, corrección de fallos y mejora de tus automatizaciones, con horas, plazos y exclusiones por escrito.',
      'Lo que no se vigila, falla en silencio.',
      'Una automatización depende de programas que cambian sin avisar. El peor fallo no es el que salta, sino el que lleva tres semanas sin que nadie lo vea.',
      ['Revisamos ejecuciones, credenciales a punto de caducar, cambios de proveedores y consumo. Las incidencias se registran con su causa y, cuando algo se repite, se corrige el origen.',
       'Los planes no incluyen guardia las 24 horas. Si tu proceso no puede parar ni una noche, lo hablamos antes y probablemente necesite otra arquitectura y otro proveedor de guardia.'],
      ['El flujo interviene en cobros, pedidos o atención al cliente', 'No hay nadie interno que pueda arreglarlo', 'Se esperan cambios de reglas frecuentes'],
      ['Flujo simple, no crítico, y alguien de tu equipo formado para mantenerlo', 'Se necesita soporte 24/7: no lo ofrecemos'],
      [('Alta', 'Inventario de flujos, accesos y responsables.'), ('Vigilancia', 'Alertas y revisión periódica según plan.'), ('Ajustes', 'Dentro de las horas incluidas, priorizados contigo.'), ('Informe', 'Ejecuciones, fallos y coste.')],
      ['Registro de incidencias', 'Informe del plan', 'Documentación actualizada'],
      ' · '.join(f'{m["nombre"]}: {eur(m["precio_mes"])}/mes' for m in MANT) + ' (+ IVA).',
      [('¿Es obligatorio contratarlo?', 'No. Cada entrega incluye un periodo de corrección de defectos (30 días en piloto, 60 en proyecto).'),
       ('¿Se acumulan las horas?', 'Salvo pacto en contrato, las horas del mes no se acumulan. Para trabajo puntual existe la bolsa de 10 horas.')],
      ['integraciones', 'operaciones'], ['06-incidencias', '12-informe-direccion']),
]


def paginas(ctx):
    out = []
    demos = ctx['demos_slug']
    for s in SERVICIOS:
        url = f'/servicios/{s["slug"]}/'
        rel = [a for d in s['filtro'] for a in ctx['autos_dep'].get(d, [])[:2]]
        items = [(a['nombre'], f'/soluciones/{a["slug"]}/', corta(a['problema'], 110), f'Índice NODA {indice_noda(a["indice"])}') for a in rel[:6]]
        ds = ''.join(f'<li><a href="/demos/{d}/">{e(demos[d]["nombre"])}</a></li>' for d in s['demos'] if d in demos)
        pasos = '<ol class="vecta">' + ''.join(f'<li><span class="l">{i + 1}</span><h3>{t}</h3><p>{x}</p></li>' for i, (t, x) in enumerate(s['como'])) + '</ol>'
        body = cabecera_pagina('Servicio · ' + s['nombre'], s['h1'], s['entra'], btn('Hablar de mi caso', '/contacto/') + btn('Pedir presupuesto', '/presupuesto/', 'linea'),
                               f'<div class="panel borde"><h2 class="h4">Precio orientativo</h2><p>{s["precio"]}</p><p><a href="/precios/">Qué incluye y qué no</a></p></div>') + \
            seccion(f'<div class="split split-a"><h2>{e(s["nombre"])}: el enfoque</h2><div class="prose">' + ''.join(f'<p>{p}</p>' for p in s['problema']) + '</div></div>') + \
            seccion(f'<div class="split"><div class="panel borde"><h2>Tiene sentido si…</h2>{lista(s["si"])}</div><div class="panel h"><h2>No lo recomendamos si…</h2>{lista(s["no"], "ticks no")}</div></div>') + \
            seccion(pasos, 'blanco', 'Cómo lo hacemos') + \
            seccion(f'<div class="split"><div><h2>Qué te llevas</h2>{lista(s["entregas"])}</div><div><h2>Míralo funcionando</h2><p>Demostraciones con datos ficticios:</p><ul class="ticks">{ds}</ul></div></div>') + \
            (seccion(tarjetas_enlace(items), 'blanco', 'Automatizaciones relacionadas') if items else '') + \
            seccion(f'<div class="narrow">{faq_html(s["faqs"])}</div>', '', 'Preguntas habituales') + cta()
        ld = [{'@type': 'Service', 'name': s['nombre'], 'description': s['desc'], 'areaServed': 'ES', 'provider': {'@type': 'Organization', 'name': 'Nodavecta', 'url': '{BASE}/'}, 'url': '{BASE}' + url}, faq_ld(s['faqs'])]
        out.append(Page(url, s['title'], s['desc'], body, [('Servicios', '/servicios/'), (s['nombre'], url)], ld))

    filas = '<ul class="filas">' + ''.join(f'<li><a href="/servicios/{s["slug"]}/"><strong>{e(s["nombre"])}</strong><span>{e(s["corto"])}</span>{ARROW}</a></li>' for s in SERVICIOS) + '</ul>'
    body = cabecera_pagina('Servicios', 'Nueve maneras de quitar trabajo repetido.', 'No son paquetes cerrados: se combinan según el proceso. Si no sabes cuál necesitas, es normal; para eso está el diagnóstico.',
                           btn('Pedir diagnóstico', '/diagnostico/') + btn('Ver precios', '/precios/', 'linea')) + seccion(filas) + \
        seccion(f'''<div class="split"><div><h2>Por necesidad</h2><p class="lead">Elige la frase que más se parece a lo que te pasa.</p></div><ul class="ticks">
<li>«No sé por dónde empezar» → <a href="/servicios/auditoria-de-procesos/">auditoría</a></li><li>«Copiamos datos entre programas» → <a href="/servicios/integraciones-api/">integraciones</a></li>
<li>«Me ahogo en facturas y papeles» → <a href="/servicios/procesamiento-documental/">procesamiento documental</a></li><li>«Siempre contestamos lo mismo» → <a href="/servicios/inteligencia-artificial/">IA aplicada</a></li>
<li>«El programa no conecta con nada» → <a href="/servicios/rpa/">RPA</a></li><li>«Ya tenemos flujos y se rompen» → <a href="/servicios/mantenimiento/">mantenimiento</a></li></ul></div>''', 'blanco') + cta()
    out.append(Page('/servicios/', 'Servicios de automatización para pymes | Nodavecta', 'Auditoría, automatización a medida, IA, agentes, RPA, integraciones, documentos, formación y mantenimiento para pymes.', body, [('Servicios', '/servicios/')]))
    return out
