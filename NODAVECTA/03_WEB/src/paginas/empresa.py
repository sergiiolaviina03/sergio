"""Nosotros, método, precios, casos, preguntas frecuentes, seguridad, tecnologías, legales y 404."""
from comun import *


def vecta_detalle():
    out = ''
    for x in MET['etapas']:
        plazo = x.get('plazo')
        plz = f'<dl class="datos"><div><dt>Plazo en un piloto</dt><dd class="dd-s">{e(plazo["piloto"])}</dd></div><div><dt>Plazo en un proyecto</dt><dd class="dd-s">{e(plazo["proyecto"])}</dd></div></dl>' if plazo else ''
        crit = f'<h3 class="h4">Se acepta cuando</h3>{lista(map(e, x["criterios_aceptacion"]))}' if x.get('criterios_aceptacion') else ''
        out += (f'<article class="split split-a sec-mini"><div><p class="vecta-l">{x["letra"]}</p><h2>{x["nombre"]}</h2></div><div class="panel borde">'
                f'<ul class="chips">{"".join(f"<li>{e(f)}</li>" for f in x["fases"])}</ul><p><strong>Entregable:</strong> {e(x["entregable"])}</p><p><strong>Decisión al final:</strong> {e(x["decision"])}</p>{plz}{crit}</div></article>')
    if MET.get('reglas_plazos'):
        out += f'<p class="hero-nota">{e(MET["reglas_plazos"])}</p>'
    return out


def anclas_html():
    filas = ''.join(f'<details><summary>{e(c["nombre"])}{" (resta)" if c["inverso"] else ""} · peso {c["peso"]}</summary><div><ol>' +
                    ''.join(f'<li>{e(t)}</li>' for _, t in sorted(c['anclas'].items())) + '</ol></div></details>' for c in NODA['criterios'] if c.get('anclas'))
    if not filas:
        return ''
    como = f'<p class="sh-intro">{e(NODA["como_puntuar"])}</p>' if NODA.get('como_puntuar') else ''
    return f'<h3>Qué significa cada nivel, del 1 al 5</h3>{como}<div class="faq anclas">{filas}</div>'


def tabla(cab, filas):
    h = ''.join(f'<th scope="col">{c}</th>' for c in cab)
    b = ''.join('<tr>' + ''.join((f'<th scope="row">{c}</th>' if i == 0 else f'<td>{c}</td>') for i, c in enumerate(f)) + '</tr>' for f in filas)
    return f'<div class="tabla" tabindex="0"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


TEC = {
    'make': ('Make', 'Editor visual de escenarios en la nube.', 'Make para automatizar tu pyme: cuándo usarlo', 'Cuándo usar Make para automatizar procesos de una pyme, qué límites tiene, cómo se cobra y qué cuidamos al diseñar escenarios.',
             'Un lienzo donde cada módulo es un paso. Se ve el recorrido de los datos y se depura ejecución a ejecución.',
             ['Flujos entre aplicaciones en la nube con ramas y transformaciones', 'Equipos que quieren ver y retocar el flujo', 'Volumen bajo o medio'],
             ['Datos que no pueden salir de tu infraestructura', 'Volúmenes muy altos: el cobro por uso crece', 'Lógica que acaba siendo código disfrazado'],
             ['Gestores de error en cada módulo con efecto externo', 'Filtros antes de consumir operaciones', 'Cuentas y conexiones a nombre del cliente'],
             'El plan se basa en consumo de créditos u operaciones: cada paso ejecutado cuenta.', 'https://www.make.com/en/pricing'),
    'n8n': ('n8n', 'Automatización con opción de alojarlo tú.', 'n8n para pymes: flujos propios y autoalojados', 'n8n permite alojar tus automatizaciones y escribir código. Cuándo conviene, qué exige mantenerlo y qué revisar de su licencia.',
            'Nodos conectados, código cuando hace falta y posibilidad de ejecutarlo en tu propio servidor.',
            ['Datos que conviene mantener en servidor propio', 'Lógica compleja, bucles y llamadas a API', 'Muchas ejecuciones con coste previsible'],
            ['Nadie puede ocuparse de actualizar y vigilar el servidor', 'Se busca lo más sencillo posible para no técnicos'],
            ['Copias de la base de datos y de la clave de cifrado', 'Actualizaciones planificadas y entorno de pruebas', 'Acceso restringido y HTTPS'],
            'Su licencia es de código disponible (Sustainable Use License), no de código abierto en sentido estricto: conviene leerla antes de ofrecerlo a terceros. Hay servicio en la nube de pago.', 'https://n8n.io/pricing/'),
    'power-automate': ('Power Automate', 'La opción natural si vivís en Microsoft 365.', 'Power Automate para pymes con Microsoft 365', 'Cuándo usar Power Automate en una pyme con Microsoft 365: flujos en la nube, escritorio para programas antiguos y licencias a revisar.',
                       'Flujos en la nube integrados con Outlook, SharePoint, Excel y Teams, y flujos de escritorio para programas sin API.',
                       ['Outlook, SharePoint, Teams y Excel ya son el centro', 'Aprobaciones internas', 'RPA de escritorio en Windows'],
                       ['Ecosistema principal fuera de Microsoft', 'No se ha revisado qué incluye tu licencia'],
                       ['Cuentas de servicio y propietarios suplentes', 'Políticas de prevención de pérdida de datos', 'Soluciones separadas para pruebas y producción'],
                       'Parte se incluye en algunas suscripciones de Microsoft 365; los conectores premium y la RPA desatendida suelen requerir licencia adicional.', 'https://www.microsoft.com/es-es/power-platform/products/power-automate/pricing'),
    'zapier': ('Zapier', 'Lo más rápido para conectar aplicaciones comunes.', 'Zapier para pequeñas empresas: ventajas y límites', 'Zapier conecta aplicaciones habituales en minutos. Cuándo basta, cuándo se queda corto y cómo controlar el coste por tareas.',
               'Disparador y acciones en lista. Muy fácil de entender y con un catálogo de conectores muy amplio.',
               ['Conexiones simples entre aplicaciones populares', 'Quien lo mantiene no es técnico', 'Se necesita probar una idea hoy'],
               ['Flujos con muchas ramas o transformaciones', 'Mucho volumen: cada tarea cuenta', 'Requisitos de alojamiento propio'],
               ['Avisos de error activados', 'Filtros tempranos', 'Propietario claro para cada automatización'],
               'El plan se basa en tareas ejecutadas al mes.', 'https://zapier.com/pricing'),
}

def preguntas(MEDIANA):
    return [
        ('Empezar', [('No sé qué automatizar. ¿Por dónde empiezo?', 'Por medir. Apunta durante una semana las tareas que se repiten y cuánto duran. Con eso, el <a href="/herramientas/diagnostico-inicial/">diagnóstico inicial</a> o una conversación ya son útiles.'),
                     ('¿Mi empresa es demasiado pequeña?', 'El tamaño importa menos que la repetición. Un autónomo con 80 facturas al mes puede tener más que ganar que una empresa de treinta sin tareas repetidas.'),
                     ('¿Hay clientes o casos de éxito?', 'Todavía no. Nodavecta está en fase de lanzamiento, así que no publicamos testimonios ni resultados. Lo que hay son <a href="/demos/">demostraciones con datos ficticios</a> y <a href="/casos/">casos simulados</a> rotulados como tales.')]),
        ('Precio y plazos', [('¿Cuánto cuesta?', 'El diagnóstico cuesta ' + eur(paquete('diagnostico')['precio']) + ', un piloto desde ' + eur(paquete('piloto')['precio']) + ' y un proyecto desde ' + eur(paquete('proyecto')['precio']) + ', sin IVA. <a href="/precios/">Detalle</a>.'),
                            ('¿Hay costes mensuales?', 'Casi siempre: licencias de plataformas, consumo de IA o lectura de documentos y, si lo quieres, mantenimiento. Se estiman antes de firmar.'),
                            ('¿En cuánto se recupera la inversión?', f'Depende de tu volumen. Con las hipótesis de ejemplo de nuestro catálogo, {frase_recuperacion(MEDIANA)}. Conviene saberlo antes de encargar nada.'),
                        ('¿Se garantiza un ahorro?', 'No. Damos una estimación con hipótesis visibles y medimos después. Prometer una cifra sin haber medido sería inventarla.')]),
        ('Técnica y datos', [('¿Tenemos que cambiar de programas?', 'Normalmente no. Primero se intenta conectar lo que ya usas. Si un programa no lo permite, se explica y se valora.'),
                             ('¿Dónde quedan nuestros datos?', 'En tus sistemas y en los proveedores que se acuerden por escrito. Antes de usar datos personales se firma el encargo de tratamiento que corresponda. <a href="/seguridad/">Seguridad</a>.'),
                             ('¿Qué pasa si algo falla?', 'El flujo se detiene, avisa y deja constancia. Cada entrega incluye cómo seguir a mano.'),
                             ('¿La IA puede equivocarse?', 'Sí. Por eso las salidas se validan y lo dudoso lo revisa una persona.')]),
    ]

# Todas las cifras son supuestos. «sistema» incluye mantenimiento (Cuidado Base o Activo) y licencias o consumos.
CASOS = [
    dict(titulo='Distribuidora: pedidos que llegan por correo', corto='Distribuidora: pedidos por correo',
         antes=['Los pedidos llegan por correo y en PDF, cada cliente a su manera.', 'Un servicio externo graba parte de ellos y se paga por horas.', 'Los errores de referencia se descubren al entregar.'],
         despues=['Lectura de cada pedido y comprobación de referencias y precios', 'Alta en el programa de gestión solo si todo cuadra', 'Bandeja de excepciones con motivo para una persona'],
         ops=1200, min_manual=6, min_auto=0.5, pct=10, min_exc=6, coste_hora=20, gasto=1260, mantenimiento=290, licencias=90,
         inversion=paquete('diagnostico')['precio'] + paquete('proyecto')['precio'], demo='02-correos',
         gasto_txt='Se deja de contratar el servicio externo de grabación: 70 horas al mes a 18 €.',
         lectura='Compensa porque hay un gasto que desaparece de verdad. Si solo desapareciera la mitad, la recuperación pasaría a 23 meses; si no desapareciera ninguno, no se recuperaría nunca. Esa es la primera pregunta que haríamos.'),
    dict(titulo='Asesoría de 6 personas: facturas de clientes', corto='Asesoría: facturas de clientes',
         antes=['Cada cliente envía facturas por correo en formatos distintos.', 'Dos personas las teclean a fin de mes.', 'Los duplicados aparecen al conciliar.'],
         despues=['Buzón único de entrada', 'Lectura y validación de cada factura', 'Bandeja de excepciones con motivo', 'Exportación al programa contable'],
         ops=900, min_manual=4, min_auto=0.5, pct=15, min_exc=5, coste_hora=20, gasto=0, mantenimiento=120, licencias=40,
         inversion=paquete('proyecto')['precio'], demo='01-facturas', gasto_txt='',
         lectura='Los picos de fin de mes se suavizan, pero no hay ahorro en caja salvo que se eviten horas extra. Solo tiene sentido si esas horas se van a dedicar a algo que hoy se queda sin hacer.'),
    dict(titulo='Clínica dental: recordatorios y huecos', corto='Clínica dental: recordatorios',
         antes=['Se llama una a una para confirmar citas.', 'Los huecos libres se cubren tarde.'],
         despues=['Recordatorio 48 h antes con confirmación', 'Aviso a recepción de cancelaciones', 'Lista de espera propuesta a una persona'],
         ops=500, min_manual=2.5, min_auto=0.2, pct=12, min_exc=4, coste_hora=16, gasto=0, mantenimiento=120, licencias=30,
         inversion=paquete('piloto')['precio'], demo='02-correos', gasto_txt='',
         lectura='Se liberan horas de recepción. El efecto sobre las ausencias habría que medirlo: aquí no se asume ninguno.'),
    dict(titulo='Tienda online: stock y pedidos', corto='Tienda online: stock',
         antes=['El stock se actualiza a mano al final del día.', 'Se venden unidades que ya no existen.'],
         despues=['Sincronización tras cada pedido', 'Alerta de rotura de stock', 'Conciliación nocturna'],
         ops=600, min_manual=2, min_auto=0.1, pct=5, min_exc=6, coste_hora=15, gasto=150, mantenimiento=120, licencias=30,
         inversion=paquete('proyecto')['precio'], demo='13-inventario', gasto_txt='Anulaciones y envíos repetidos que dejan de pagarse.',
         lectura='El gasto evitado apenas cubre el sistema. Con estas cifras el proyecto no se paga: propondríamos antes una alerta sencilla de stock.'),
]


def cuenta(c):
    antes = c['ops'] * c['min_manual'] / 60
    despues = c['ops'] * (c['min_auto'] + c['pct'] / 100 * c['min_exc']) / 60
    sistema = c['mantenimiento'] + c['licencias']
    neto = c['gasto'] - sistema
    meses = c['inversion'] / neto if neto > 0 else None
    return dict(antes=antes, despues=despues, capacidad=max(0, antes - despues) * c['coste_hora'], sistema=sistema, neto=neto, meses=meses,
                anio1=neto * 12 - c['inversion'], compensa=meses is not None and meses <= 24)


def resumen_casos():
    filas = []
    for i, c in enumerate(CASOS):
        r = cuenta(c)
        plazo = f'{num(r["meses"], 1)} meses' if r['meses'] else 'No se recupera'
        filas.append(f'<li class="{"si" if r["compensa"] else "no"}"><a href="/casos/#caso-{i + 1}"><span class="v-tag">{"Sí compensa" if r["compensa"] else "No compensa en caja"}</span>'
                     f'<strong>{e(c["corto"])}</strong><span>Recuperación: {plazo}</span></a></li>')
    return f'<ul class="veredictos">{"".join(filas)}</ul>'


def paginas(ctx):
    out = []
    d = ctx['demos_slug']
    # nosotros
    cfg = ctx['cfg']
    persona = ficha_persona(f'<p>Es la cara visible de {e(EMP["nombre"])} y la persona de referencia para tu consulta, la propuesta y el trabajo que se acuerde.</p>'
                            '<p>La empresa está empezando: aquí no vas a encontrar clientes, certificaciones ni una trayectoria adornada. Lo que puedes comprobar hoy son las demostraciones, el método y los precios.</p>'
                            + (f'<p>{contacto_directo(cfg)}</p>' if contacto_directo(cfg) else ''), btn('Escribir a Nodavecta', '/contacto/') + btn('Ver demostraciones', '/demos/', 'linea'))
    body = cabecera_pagina('Quiénes somos', 'Una consultora pequeña, con nombre y apellidos.', EMP['descripcion'] + ' En fase de lanzamiento: sin clientes todavía y sin fingir lo contrario.') + \
        seccion(persona, 'blanco', 'Quién está al frente') + \
        seccion('<div class="cols3 c3f"><div><h3>Medir antes de construir</h3><p>Sin línea base no hay forma de saber si algo mejoró. La tomamos al principio y volvemos a medir.</p></div><div><h3>La persona manda</h3><p>Pagos, altas, envíos delicados y decisiones sobre personas pasan por alguien con nombre.</p></div><div><h3>Todo es tuyo</h3><p>Cuentas a nombre del cliente, documentación y forma de desconectarnos sin romper nada.</p></div><div><h3>Decir que no</h3><p>Si una regla simple, un cambio de formulario o nada resuelve el problema, eso es lo que recomendamos.</p></div><div><h3>Sin cifras inventadas</h3><p>No publicamos porcentajes de ahorro medio porque todavía no tenemos proyectos que los respalden.</p></div><div><h3>Sin ataduras ocultas</h3><p>No somos distribuidores de ninguna plataforma ni cobramos comisiones por recomendarla.</p></div></div>', 'blanco', 'Cómo pensamos') + \
        seccion(f'<div class="split split-a"><h2>El nombre</h2><div class="prose"><p>Nodavecta une <em>nodo</em> y <em>vector</em>: un proceso es un recorrido entre puntos con una dirección. En nuestros diagramas el azul es lo que fluye solo y el naranja lo que decide una persona. No es un adorno: es el criterio de diseño.</p><p>{e(EMP["estado"])}</p></div></div>', 'blanco') + cta()
    out.append(Page('/nosotros/', 'Quiénes somos | Nodavecta', f'{RESP}, al frente de Nodavecta: consultoría de automatización e IA para pymes en España, en fase de lanzamiento. Cómo pensamos.', body, [('Quiénes somos', '/nosotros/')],
                    [{'@type': 'AboutPage', 'url': '{BASE}/nosotros/', 'about': {'@id': '{BASE}/#org'}}, organizacion_ld(cfg), persona_ld()]))

    # metodología
    rutas = ''.join(f'<div class="panel borde"><h3>{e(r["nombre"])}</h3><p>{e(r["para"])}</p><ol class="ruta">{"".join(f"<li>{e(p)}</li>" for p in r["pasos"])}</ol></div>' for r in MET['rutas'])
    crit = tabla(['Criterio', 'Peso', 'Escala'], [[c['nombre'] + (' (resta)' if c['inverso'] else ''), c['peso'], e(c['ayuda'])] for c in NODA['criterios']])
    body = cabecera_pagina('Método VECTA', 'Ver, Evaluar, Construir, Testar, Acompañar.', MET['resumen'] + ' Puedes parar en cualquiera sin perder lo entregado hasta ese punto.', btn('Pedir diagnóstico', '/diagnostico/') + btn('Probar el Índice NODA', '/herramientas/indice-noda/', 'linea')) + \
        seccion(f'<div class="grid-2">{rutas}</div>', '', 'Dos rutas de entrada') + seccion(vecta_detalle(), 'blanco', 'Las cinco etapas') + \
        seccion(f'<p class="sh-intro">{e(NODA["descripcion"])}</p>{crit}' + tabla(['Puntuación', 'Lectura', 'Qué hacemos'], [[f'{b["desde"]} o más', b['nombre'], b['accion']] for b in NODA['bandas']]) + f'<div class="callout aviso"><b>Regla de veto</b><p>{e(NODA["regla_veto"])}</p></div>{anclas_html()}', '', 'Índice NODA', 'Cómo priorizamos') + \
        seccion('<div class="split"><div><h2>Lo que necesitamos de ti</h2>' + lista(['Una persona responsable del proceso, con tiempo reservado.', 'Ejemplos reales, incluidos los raros, anonimizados cuando se pueda.', 'Accesos con los permisos mínimos y revocables.', 'Decisiones sobre reglas y excepciones en plazo.']) + '</div><div><h2>Lo que recibes</h2>' + lista(['Un entregable al final de cada etapa.', 'Cambios de alcance por escrito antes de ejecutarse.', 'Documentación suficiente para que otra persona lo mantenga.']) + '</div></div>', 'blanco') + cta()
    out.append(Page('/metodologia/', 'Método VECTA e Índice NODA | Nodavecta', 'Nuestra metodología en cinco etapas con entregable y decisión en cada una, dos rutas de entrada y una fórmula pública para priorizar.', body, [('Método', '/metodologia/')]))

    # precios
    cards = ''
    for p in PRE['paquetes']:
        dest = ' borde' if p['id'] in ('diagnostico', 'piloto') else ''
        desc = f'<p><strong>{e(p["descuento"])}.</strong></p>' if p.get('descuento') else ''
        cards += (f'<li class="precio"><div><h2 class="h3">{e(p["nombre"])}</h2><p class="pr">{precio_txt(p)}</p><p class="kicker">{"Unos 20 minutos" if p["id"] == "conversacion" else "Referencia: " + num(p["horas"]) + " horas"}</p></div>'
                  f'<div><h2 class="h4">Incluye</h2>{lista(p["incluye"])}</div><div><h2 class="h4">No incluye</h2>{lista(p["excluye"], "ticks no")}{desc}</div></li>')
    mant = ''.join(f'<div class="panel borde"><h3>{e(m["nombre"])}</h3><p class="pr">{eur(m["precio_mes"])}<small>/mes</small></p>{lista(m["incluye"])}{lista(m["excluye"], "ticks no")}</div>' for m in PRE['mantenimiento'])
    otros = tabla(['Servicio', 'Precio sin IVA', 'Condición'], [[o['nombre'], eur(o['precio']), o['unidad']] for o in PRE['otros']])
    faqs = [('¿Por qué «desde»?', 'Porque el esfuerzo depende de excepciones, accesos y calidad de datos. La propuesta cierra un precio para un alcance escrito.'),
            ('¿Cómo se paga?', 'Las condiciones se fijan en la propuesta y el contrato. No se cobra nada por enviar un formulario.'),
            ('¿Qué son las horas de referencia?', f'La dedicación de trabajo que prevé cada paquete, para que puedas comparar. El precio cubre además la responsabilidad sobre la entrega y su periodo de corrección; el compromiso es el alcance, no las horas. La consultoría suelta se factura a {PRE["tarifa_hora_referencia"]} €/h.')]
    body = cabecera_pagina('Precios', 'Publicados, con lo que entra y lo que no.', PRE['nota'], btn('Estimar mi caso', '/herramientas/estimador/') + btn('Pedir presupuesto', '/presupuesto/', 'linea')) + \
        seccion(f'<ul class="precios">{cards}</ul>') + seccion(f'<div class="grid-2">{mant}</div>', 'blanco', 'Mantenimiento mensual', '', 'Opcional. Sin guardia 24/7 en ningún plan.') + \
        seccion(otros, '', 'Otros') + seccion(f'<div class="narrow">{faq_html(faqs)}</div>', 'blanco', 'Sobre los precios') + cta()
    out.append(Page('/precios/', 'Precios de automatización para pymes | Nodavecta', f'Diagnóstico {eur(paquete("diagnostico")["precio"])}, piloto desde {eur(paquete("piloto")["precio"])} y proyecto desde {eur(paquete("proyecto")["precio"])}, sin IVA. Qué incluye cada uno, qué no y planes de mantenimiento.', body, [('Precios', '/precios/')], [faq_ld(faqs)]))

    # casos simulados
    bloques = ''
    for i, c in enumerate(CASOS):
        r = cuenta(c)
        plazo = f'{num(r["meses"], 1)} meses' if r['meses'] else 'Nunca'
        celdas = [('Tiempo', f'{num(r["antes"])} → {num(r["despues"])} h', 'al mes'), ('Capacidad liberada', eur(r['capacidad']), 'al mes, no es caja'),
                  ('Gasto que desaparece', eur(c['gasto']), 'al mes'), ('Sistema', eur(r['sistema']), 'al mes: mantenimiento y licencias'),
                  ('Ahorro neto en caja', eur(r['neto']), 'al mes'), ('Inversión supuesta', eur(c['inversion']), 'una vez, sin IVA'),
                  ('Recuperación', plazo, 'inversión ÷ ahorro neto'), ('Primer año', eur(r['anio1']), 'ahorro neto de 12 meses menos inversión')]
        dl = '<dl class="datos cuenta4">' + ''.join(f'<div><dt>{a_}</dt><dd>{b_}<small>{c_}</small></dd></div>' for a_, b_, c_ in celdas) + '</dl>'
        dm = f'<p><a href="/demos/{c["demo"]}/">Demostración relacionada: {e(d[c["demo"]]["nombre"])}</a></p>' if c['demo'] in d else ''
        sup = (f'<p class="hero-nota">Supuestos: {num(c["ops"])} operaciones/mes, {num(c["min_manual"], 1)} min a mano, {num(c["min_auto"], 1)} min automatizado, {c["pct"]} % de excepciones de {c["min_exc"]} min, '
               f'{c["coste_hora"]} €/h, mantenimiento {c["mantenimiento"]} €/mes, licencias y consumos {c["licencias"]} €/mes. {c["gasto_txt"]} No incluye las semanas de puesta en marcha.</p>')
        sello = f'<span class="v-tag {"si" if r["compensa"] else "no"}">{"Sí compensa" if r["compensa"] else "No compensa en caja"}</span>'
        bloques += seccion(f'<p class="sellos"><span class="sello">Simulado · caso ficticio</span> {sello}</p><h2>{e(c["titulo"])}</h2><div class="split"><div><h3>Situación</h3>{lista(c["antes"], "ticks no")}<h3>Propuesta</h3>{lista(c["despues"])}{dm}</div>'
                           f'<div>{dl}<p>{c["lectura"]}</p>{sup}</div></div>', 'blanco' if i % 2 else '', ident=f'caso-{i + 1}')
    body = cabecera_pagina('Casos prácticos', 'Cuándo compensa y cuándo no.', 'Cuatro casos simulados, no clientes: todavía no los tenemos. La cuenta completa, con mantenimiento incluido y todos los supuestos a la vista para que los discutas.', btn('Calcular mi caso', '/herramientas/calculadora-ahorro/') + btn('Comentar el mío', '/contacto/', 'linea')) + \
        seccion(resumen_casos(), 'blanco') + bloques + cta()
    out.append(Page('/casos/', 'Casos simulados: cuándo compensa automatizar | Nodavecta', 'Cuatro casos ficticios rotulados como simulados: cuándo una automatización se paga y cuándo no, con mantenimiento y supuestos a la vista.', body, [('Casos prácticos', '/casos/')]))

    # FAQ
    FAQS = preguntas(ctx['cat']['automatizaciones'])
    todas = [q for _, qs in FAQS for q in qs]
    body = cabecera_pagina('Preguntas frecuentes', 'Lo que conviene preguntar antes.', 'Respuestas directas, incluidas las incómodas.') + \
        ''.join(seccion(f'<div class="split split-a"><h2>{g}</h2>{faq_html(qs)}</div>') for g, qs in FAQS) + cta()
    out.append(Page('/preguntas-frecuentes/', 'Preguntas frecuentes | Nodavecta', 'Precio, plazos, datos, IA, mantenimiento y por dónde empezar: respuestas claras sobre automatizar procesos en una pyme.', body, [('Preguntas frecuentes', '/preguntas-frecuentes/')], [faq_ld(todas)]))

    # seguridad
    body = cabecera_pagina('Seguridad y datos', 'Menos acceso, más registro.', 'Lo que aplicamos por defecto en un proyecto. Son prácticas de trabajo, no una certificación: no tenemos ISO 27001 ni otra acreditación.') + \
        seccion('<div class="cols3"><div><h2 class="h3">Accesos</h2>' + lista(['Permisos mínimos y cuentas propias, nunca compartidas.', 'Doble factor donde exista.', 'Credenciales en gestores, no en hojas ni código.', 'Revocación documentada al terminar.']) + '</div><div><h2 class="h3">Datos</h2>' + lista(['Datos ficticios o anonimizados para construir.', 'Solo los campos necesarios.', 'Plazos de conservación acordados.', 'Encargo de tratamiento cuando haya datos personales.']) + '</div><div><h2 class="h3">Operación</h2>' + lista(['Registro de ejecuciones sin contenido sensible.', 'Validación de entradas y control de duplicados.', 'Alertas y forma manual de continuar.', 'Copias y prueba de restauración.']) + '</div></div>') + \
        seccion('<div class="split"><div><h2>Cuando hay IA</h2>' + lista(['El texto externo se trata como dato, no como orden.', 'Herramientas cerradas y sin acciones irreversibles sin aprobación.', 'Revisión de las condiciones del proveedor sobre retención y entrenamiento.', 'Aviso a las personas cuando interactúan con un sistema.']) + '<p><a href="/recursos/inyeccion-de-instrucciones/">Inyección de instrucciones</a> · <a href="/recursos/rgpd-en-automatizaciones/">RGPD en automatizaciones</a></p></div><div><h2>Esta web</h2>' + lista(['Sin cookies, sin analítica y sin recursos de terceros.', 'Fuentes y archivos alojados en el propio dominio.', 'Política de seguridad de contenido estricta.', 'Las herramientas calculan en tu navegador.']) + '<p><a href="/legal/privacidad/">Política de privacidad</a></p></div></div>', 'blanco') + \
        seccion('<div class="narrow callout legal"><b>Límites</b><p>Ningún sistema es infalible. La responsabilidad sobre el cumplimiento normativo de cada tratamiento requiere revisión profesional en cada caso.</p></div>') + cta()
    out.append(Page('/seguridad/', 'Seguridad y protección de datos | Nodavecta', 'Permisos mínimos, datos ficticios para construir, registro, control humano y límites claros de la IA. Cómo tratamos la seguridad.', body, [('Seguridad', '/seguridad/')]))

    # tecnologías
    for slug, (nom, corto, t, desc, que, si, no, cuidado, coste, fuente) in TEC.items():
        url = f'/tecnologias/{slug}/'
        rel = [a for a in ctx['cat']['automatizaciones'] if any(nom.lower() in x.lower() for x in a['tecnologias'] + a['herramientas'])][:6]
        rel_html = seccion(tarjetas_enlace([(a['nombre'], f'/soluciones/{a["slug"]}/', corta(a['problema'], 100), f'Índice NODA {indice_noda(a["indice"])}') for a in rel]), '', f'Soluciones donde {nom} puede encajar') if rel else ''
        body = cabecera_pagina('Tecnología', nom, que, btn('Comparar plataformas', '/herramientas/comparador/') + btn('Preguntar', '/contacto/', 'linea'),
                               f'<div class="panel borde"><h2 class="h4">Cómo se cobra</h2><p>{coste}</p><p><a href="{fuente}" rel="noopener">Precios oficiales</a> (consultar: cambian)</p></div>') + \
            seccion(f'<div class="split"><div class="panel borde"><h2>Buena elección si…</h2>{lista(si)}</div><div class="panel h"><h2>Mejor otra cosa si…</h2>{lista(no, "ticks no")}</div></div>') + \
            seccion(f'<div class="split"><h2>Lo que cuidamos</h2><div>{lista(cuidado)}<p><a href="/recursos/make-vs-n8n-vs-power-automate/">Comparativa razonada</a> · <a href="/recursos/idempotencia-y-reintentos/">Reintentos sin duplicar</a></p><p class="hero-nota">{nom} es una marca de su titular. Nodavecta no es partner certificado ni distribuidor.</p></div></div>', 'blanco') + rel_html + cta()
        out.append(Page(url, titulo(t), desc, body, [('Tecnologías', '/tecnologias/'), (nom, url)]))
    filas = '<ul class="filas">' + ''.join(f'<li><a href="/tecnologias/{s}/"><strong>{v[0]}</strong><span>{v[1]}</span>{ARROW}</a></li>' for s, v in TEC.items()) + '</ul>'
    out.append(Page('/tecnologias/', 'Tecnologías: Make, n8n, Power Automate, Zapier | Nodavecta', 'Cómo elegimos plataforma de automatización: dónde viven los datos, quién la mantiene y cuánto cuesta cada ejecución.',
                    cabecera_pagina('Tecnologías', 'La herramienta se elige la última.', 'Primero el proceso y sus excepciones. Luego dónde pueden estar los datos, quién lo va a mantener y qué cuesta ejecutarlo.', btn('Comparador interactivo', '/herramientas/comparador/')) + seccion(filas) +
                    seccion('<p class="sh-intro">También trabajamos con código propio en Python o JavaScript, API y webhooks, bases de datos, OCR y modelos de lenguaje de distintos proveedores, según lo que pida el caso.</p>', 'blanco') + cta(), [('Tecnologías', '/tecnologias/')]))

    out += legales(ctx)
    body404 = cabecera_pagina('Error 404', 'Este nodo no lleva a ninguna parte.', 'La página no existe o ha cambiado de dirección.', btn('Ir al inicio', '/') + btn('Ver soluciones', '/soluciones/', 'linea'))
    out.append(Page('/404.html', 'Página no encontrada | Nodavecta', 'La página que buscas no existe en la web de Nodavecta.', body404, sitemap=False, noindex=True))
    return out


def legales(ctx):
    cfg = ctx['cfg']
    T, N, D, M, TEL = cfg['titular'], cfg['nif'], cfg['domicilio'], cfg['email'], cfg['telefono']
    aviso = '' if cfg.get('revisado') else '<div class="callout legal"><b>Pendiente de revisión jurídica</b><p>Texto modelo, no asesoramiento. Debe revisarlo un profesional y completarse con los datos del titular antes de publicar.</p></div>'
    modo = cfg['formularios']['modo']
    proveedor = {'netlify': 'Netlify, Inc. (alojamiento y recepción de formularios), con posibles transferencias internacionales amparadas en las garantías que publica el proveedor',
                 'endpoint': '[PROVEEDOR DE RECEPCIÓN DE FORMULARIOS]' if not cfg.get('encargados') else e(cfg['encargados']),
                 'local': '[PROVEEDOR DE ALOJAMIENTO Y FORMULARIOS]'}[modo]
    if cfg.get('encargados'):
        proveedor = e(cfg['encargados'])
    textos = {
        'aviso-legal': ('Aviso legal', f'''<h2>Titular</h2><p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información (LSSI-CE):</p><ul><li>Titular: {e(T)}</li><li>NIF: {e(N)}</li><li>Domicilio: {e(D)}</li><li>Correo: {e(M)}</li><li>Teléfono: {e(TEL)}</li>{f"<li>Datos registrales: {e(cfg['registro'])}</li>" if cfg.get('registro') else ''}</ul>
<h2>Objeto</h2><p>Esta web informa sobre los servicios de consultoría de automatización de Nodavecta y ofrece herramientas de cálculo orientativas. No es una oferta contractual: las condiciones de cada encargo figuran en su propuesta y contrato.</p>
<h2>Uso</h2><p>Puedes navegar y usar las herramientas libremente para fines lícitos. Los resultados dependen de los datos que introduzcas y no constituyen asesoramiento.</p>
<h2>Propiedad intelectual</h2><p>Textos, diseño y código son del titular o se usan con licencia. Las tipografías Inter y JetBrains Mono se distribuyen bajo SIL Open Font License. Los nombres de productos de terceros pertenecen a sus titulares.</p>
<h2>Responsabilidad</h2><p>Procuramos que la información sea correcta y esté actualizada, sin poder garantizarlo en todo momento. Los enlaces externos son responsabilidad de sus editores.</p><h2>Ley aplicable</h2><p>Legislación española.</p>'''),
        'privacidad': ('Política de privacidad', f'''<h2>Responsable</h2><p>{e(T)}, NIF {e(N)}, {e(D)}. Contacto: {e(M)}.</p>
<h2>Qué datos y para qué</h2><ul><li><strong>Formularios</strong> (nombre, correo, teléfono, empresa y lo que escribas): atender tu solicitud y preparar una propuesta. Base: medidas precontractuales que pides y tu consentimiento.</li><li><strong>Registros técnicos del alojamiento</strong> (IP, fecha, página): seguridad del servicio. Base: interés legítimo.</li><li><strong>Herramientas</strong>: los cálculos se hacen en tu navegador y no se envían.</li></ul>
<h2>Conservación</h2><p>Las solicitudes sin relación posterior se suprimen como máximo a los 12 meses. Si hay contrato, se conservan los plazos legales aplicables.</p>
<h2>Destinatarios</h2><p>No se venden ni ceden datos. Acceden como encargados: {proveedor}. Se comunicarán a administraciones cuando la ley obligue.</p>
<h2>Tus derechos</h2><p>Acceso, rectificación, supresión, oposición, limitación y portabilidad, y retirar el consentimiento en cualquier momento, escribiendo a {e(M)}. También puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es/" rel="noopener">aepd.es</a>).</p>
<h2>Comunicaciones comerciales</h2><p>No enviamos publicidad por rellenar un formulario.</p><p>No incluyas en los formularios datos de salud ni datos de terceros.</p>'''),
        'cookies': ('Política de cookies', '''<h2>Esta web no usa cookies</h2><p>No instalamos cookies propias ni de terceros, no usamos almacenamiento local para rastrearte y no hay analítica, píxeles publicitarios ni contenido incrustado de otros dominios. Por eso no verás un banner.</p>
<h2>Si esto cambia</h2><p>Antes de añadir cualquier tecnología que requiera consentimiento se actualizará esta página y se pedirá permiso previo.</p><h2>Alojamiento</h2><p>El proveedor de alojamiento puede registrar datos técnicos de acceso por seguridad; se explica en la <a href="/legal/privacidad/">política de privacidad</a>.</p>'''),
    }
    out = []
    for slug, (t, cuerpo) in textos.items():
        url = f'/legal/{slug}/'
        body = cabecera_pagina('Legal', t, 'Última revisión del texto: diciembre de 2026.') + seccion(f'<div class="prose">{aviso}{cuerpo}</div>')
        out.append(Page(url, f'{t} | Nodavecta', {'aviso-legal': 'Datos identificativos del titular, objeto, condiciones de uso y propiedad intelectual de la web de Nodavecta.',
                                                  'privacidad': 'Qué datos recoge Nodavecta a través de sus formularios, para qué, cuánto tiempo los conserva y cómo ejercer tus derechos.',
                                                  'cookies': 'La web de Nodavecta no usa cookies ni rastreadores de terceros. Qué significa y qué haríamos si cambiara.'}[slug], body, [(t, url)]))
    return out
