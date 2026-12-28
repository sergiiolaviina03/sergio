"""Catálogo filtrable, fichas, departamentos y sectores (datos de 05_CATALOGO_AUTOMATIZACIONES)."""
from comun import *

CPX = {'baja': 'Baja', 'media': 'Media', 'alta': 'Alta'}


def barra_idx(v):
    return f'<span class="idx"><i><svg viewBox="0 0 54 6" preserveAspectRatio="none" aria-hidden="true"><rect width="{v * 0.54:.0f}" height="6" fill="#2440E6"/></svg></i>{v}/100</span>'


def fila_auto(a, deps, attrs=''):
    i = indice_noda(a['indice'])
    return (f'<li {attrs}><a href="/soluciones/{a["slug"]}/"><span class="c-meta">{e(deps[a["departamento"]]["nombre"])} · complejidad {a["complejidad"]}</span>'
            f'<strong>{e(a["nombre"])}</strong><span>{e(corta(a["problema"], 130))}</span><span class="c-meta">Índice NODA {barra_idx(i)}</span></a></li>')


def rango(a, b, suf=' €'):
    return f'{num(a)}{suf}' if a == b else f'{num(a)} – {num(b)}{suf}'


def ficha(a, ctx):
    deps, secs = ctx['deps'], ctx['sectores']
    i, b = indice_noda(a['indice']), banda(indice_noda(a['indice']))
    ah, h, c = ahorro_auto(a), a['hipotesis'], a['coste']
    url = f'/soluciones/{a["slug"]}/'
    sect = [s for s in a['sectores'] if s != 'todos' and s in secs]
    sect_html = ''.join(f'<li><a href="/sectores/{s}/">{e(secs[s]["nombre"])}</a></li>' for s in sect) or '<li>Aplicable a cualquier sector</li>'
    demo = ''
    if a.get('demo') and a['demo'] in ctx['demos_slug']:
        demo = f'<p>{btn("Ver la demostración", f"/demos/{a['demo']}/", "linea")}</p>'
    crit = ''.join(f'<tr><th scope="row">{e(k["nombre"])}{" (resta)" if k["inverso"] else ""}</th><td>{a["indice"][k["id"]]} de 5</td><td>{k["peso"]}</td></tr>' for k in NODA['criterios'])
    lat = f'''<dl class="datos"><div><dt>Índice NODA</dt><dd>{i}<small>{b["nombre"]}</small></dd></div><div><dt>Complejidad</dt><dd>{CPX[a["complejidad"]]}</dd></div>
<div><dt>Plazo orientativo</dt><dd>{a["plazo_dias"][0]}–{a["plazo_dias"][1]}<small>días</small></dd></div><div><dt>Implantación</dt><dd>{num(c["implantacion_desde"])} €<small>hasta {num(c["implantacion_hasta"])} € + IVA</small></dd></div></dl>'''
    intro = (f'<div class="split split-a"><h2>El problema</h2><div class="prose"><p class="lead">{e(a["problema"])}</p></div></div>')
    comp = (f'<div class="split"><div class="panel h"><h3>Cómo se hace a mano</h3><p>{e(a["manual"])}</p></div><div class="panel borde"><h3>Cómo queda automatizado</h3><p>{e(a["automatizado"])}</p></div></div>')
    flujo = f'<div class="split"><div><h2>El recorrido</h2><p class="sh-intro">Azul: se ejecuta solo. Naranja: lo decide una persona.</p><p><strong>Intervención humana.</strong> {e(a["humano"])}</p>{demo}</div>{flujo_html(a["flujo"])}</div>'
    tec = f'''<div class="cols3"><div><h3>Entradas</h3>{lista(map(e, a["entradas"]))}<h3>Salidas</h3>{lista(map(e, a["salidas"]))}</div>
<div><h3>Validaciones</h3>{lista(map(e, a["validaciones"]))}<h3>Excepciones previstas</h3>{lista(map(e, a["excepciones"]), "ticks no")}</div>
<div><h3>Requisitos</h3>{lista(map(e, a["requisitos"]))}<h3>Riesgos</h3>{lista(map(e, a["riesgos"]), "ticks no")}</div></div>
<p><strong>Herramientas habituales:</strong> {e(", ".join(a["herramientas"]))}. <strong>Tecnologías:</strong> {e(", ".join(a["tecnologias"]))}.</p>'''
    tabla = f'''<div class="split"><div><h2>La cuenta, con hipótesis a la vista</h2><div class="callout ejemplo"><b>Ejemplo calculado, no un dato de cliente</b><p>{num(h["ops_mes"])} operaciones al mes, {num(h["min_manual"], 1) if h["min_manual"] % 1 else h["min_manual"]} min a mano frente a {h["min_automatizado"]} min con el flujo, a {eur(h["coste_hora"])}/hora.</p></div>
<dl class="datos"><div><dt>Tiempo liberado</dt><dd>{num(ah["horas"], 1)} h<small>al mes</small></dd></div><div><dt>Capacidad recuperada</dt><dd>{eur(ah["capacidad"])}<small>valor de esas horas, no es caja</small></dd></div><div><dt>Terceros</dt><dd>{rango(c["mensual_terceros_desde"], c["mensual_terceros_hasta"])}<small>al mes, orientativo</small></dd></div></dl>
<p>El ahorro económico real solo existe si esas horas evitan un gasto (horas extra, un servicio externo, una contratación). <a href="/herramientas/calculadora-ahorro/">Haz la cuenta con tus cifras</a>.</p></div>
<div><h3>Cómo se puntúa: {i}/100</h3><div class="tabla"><table><thead><tr><th scope="col">Criterio</th><th scope="col">Valor</th><th scope="col">Peso</th></tr></thead><tbody>{crit}</tbody></table></div>
<p>{e(b["accion"])}.{" <strong>Atención:</strong> " + e(NODA["regla_veto"]) if veto(a["indice"]) else ""}</p></div></div>'''
    mas = (f'<div class="cols3"><div><h3>Indicadores a seguir</h3>{lista(map(e, a["indicadores"]))}</div><div><h3>Ampliaciones posibles</h3>{lista(map(e, a["ampliaciones"]))}</div>'
           f'<div><h3>Sectores</h3><ul class="chips">{sect_html}</ul><h3>Ejemplo</h3><p>{e(a["ejemplo"])}</p></div></div>')
    rel = [x for x in ctx['autos_dep'].get(a['departamento'], []) if x['slug'] != a['slug']][:3]
    body = cabecera_pagina(f'{a["id"]} · {e(deps[a["departamento"]]["nombre"])}', e(a['nombre']), 'Ficha completa: recorrido, controles, excepciones, coste y cuenta orientativa.',
                           btn('Pedir presupuesto', f'/presupuesto/?solucion={a["id"]}') + btn('Preguntar', '/contacto/', 'linea'), lat) + \
        seccion(intro + comp) + seccion(flujo, 'blanco') + seccion(tec, '', 'Qué entra, qué sale y qué puede fallar') + seccion(tabla, 'blanco') + seccion(mas) + \
        seccion('<ul class="cards">' + ''.join(fila_auto(x, deps) for x in rel) + f'</ul><p><a href="/departamentos/{a["departamento"]}/">Más de {e(deps[a["departamento"]]["nombre"].lower())}</a></p>', '', 'También en este departamento') + cta()
    return Page(url, titulo(a['nombre']), resumen(f'{a["nombre"]}: {a["problema"]}'), body,
                [('Soluciones', '/soluciones/'), (a['nombre'], url)],
                [{'@type': 'Service', 'name': a['nombre'], 'description': corta(a['problema'], 300), 'areaServed': 'ES', 'provider': {'@type': 'Organization', 'name': 'Nodavecta', 'url': '{BASE}/'}}])


INTRO_DEP = {
    'administracion': ('Administración es donde más se nota el trabajo repetido: documentos que entran, datos que se teclean y plazos que no esperan.', 'Empieza por lo que tiene reglas claras y deja la aprobación de pagos en manos de una persona.'),
    'correo': ('El correo es la puerta de entrada de casi todo. Clasificar, enrutar y preparar borradores ahorra interrupciones sin que nadie pierda el control de lo que se envía.', 'Ningún flujo debería responder solo a un asunto delicado.'),
    'atencion-cliente': ('Responder rápido importa; responder mal, más. Automatizamos lo previsible y pasamos a una persona lo que no lo es, con el historial delante.', 'Las personas deben saber cuándo hablan con un sistema.'),
    'ventas': ('Los presupuestos que tardan y los contactos que nadie sigue son ventas que se enfrían. El objetivo es que no dependa de la memoria de nadie.', 'Las condiciones y descuentos los aprueba quien tiene autoridad.'),
    'marketing': ('Publicar, segmentar y medir sin saltar entre cinco herramientas. Con consentimiento comprobado antes de cada envío.', 'Las comunicaciones comerciales exigen base legal: se comprueba en el flujo, no después.'),
    'rrhh': ('Altas, ausencias y documentación tienen pasos repetidos y datos muy sensibles.', 'En selección y evaluación de personas la decisión no se delega en un sistema.'),
    'operaciones': ('Pedidos, stock, partes de trabajo e incidencias: cuando la información llega tarde, se trabaja a ciegas.', 'Un aviso sin responsable asignado no sirve de nada.'),
    'datos': ('Informes que se montan copiando exportaciones, cada lunes. Se pueden generar solos y con las mismas reglas cada vez.', 'Antes de automatizar un informe conviene preguntar quién toma decisiones con él.'),
    'ia': ('Búsqueda en documentación, resúmenes y asistentes internos, con fuentes citadas y límites claros.', 'Se mide con ejemplos propios antes de usarlo.'),
    'integraciones': ('Que los programas hablen entre sí para que las personas no hagan de cable.', 'Se decide qué sistema manda en cada dato antes de conectar nada.'),
}


def paginas(ctx):
    cat, deps, secs = ctx['cat'], ctx['deps'], ctx['sectores']
    autos = cat['automatizaciones']
    out = [ficha(a, ctx) for a in autos]

    # catálogo
    orden = sorted(autos, key=lambda a: -indice_noda(a['indice']))
    lis = ''.join(fila_auto(a, deps, f'data-dep="{a["departamento"]}" data-cpx="{a["complejidad"]}" data-sec="{e(" ".join(a["sectores"]))}" data-idx="{indice_noda(a["indice"])}" data-nom="{e(a["nombre"])}" data-txt="{e((a["id"] + " " + a["nombre"] + " " + a["problema"] + " " + " ".join(a["herramientas"] + a["tecnologias"])).lower())}"') for a in orden)
    opt = lambda pares: ''.join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in pares)
    filtros_html = f'''<form class="filtros no-print" id="filtros" role="search" aria-label="Filtrar el catálogo">
<div class="campo"><label for="q">Buscar</label><input type="search" id="q" name="q" placeholder="factura, stock, CRM…" autocomplete="off"></div>
<div class="campo"><label for="f-dep">Departamento</label><select id="f-dep" name="dep"><option value="">Todos</option>{opt((d["id"], d["nombre"]) for d in cat["departamentos"])}</select></div>
<div class="campo"><label for="f-sec">Sector</label><select id="f-sec" name="sec"><option value="">Todos</option>{opt((s["slug"], s["nombre"]) for s in secs.values())}</select></div>
<div class="campo"><label for="f-cpx">Complejidad</label><select id="f-cpx" name="cpx"><option value="">Todas</option>{opt(CPX.items())}</select></div></form>
<div class="split"><p class="cuenta" id="cuenta" aria-live="polite">{len(autos)} de {len(autos)} automatizaciones, ordenadas por Índice NODA</p><div class="campo"><label for="f-ord">Orden</label><select id="f-ord"><option value="idx">Mayor Índice NODA</option><option value="nom">Nombre</option></select></div></div>
<ul class="cards catalogo" id="catalogo">{lis}</ul><p id="vacio" hidden>Nada coincide. Prueba con otra palabra o <a href="/contacto/">cuéntanos la tarea</a>.</p>'''
    body = cabecera_pagina('Catálogo de soluciones', f'{len(autos)} procesos que se pueden quitar de encima.', 'Cada ficha dice qué entra, qué sale, dónde se atasca, quién decide y cuánto puede costar. Las cifras son hipótesis para que las cambies por las tuyas, y no todas salen a cuenta.', btn('Ver cuándo compensa', '/casos/', 'linea')) + \
        seccion(filtros_html + f'<div class="callout aviso"><b>Antes de elegir: el retorno</b><p>Con las hipótesis de ejemplo, {frase_recuperacion(autos)}.</p></div>') + cta('¿Tu tarea no está en la lista?', 'El catálogo son puntos de partida. Cuéntanos la tuya y te decimos si encaja.')
    out.append(Page('/soluciones/', 'Catálogo de automatizaciones para pymes | Nodavecta', f'{len(autos)} automatizaciones descritas con flujo, excepciones, riesgos, coste orientativo e Índice NODA. Filtra por departamento y sector.', body, [('Soluciones', '/soluciones/')], scripts=['catalogo']))

    # departamentos
    for d in cat['departamentos']:
        lst = ctx['autos_dep'].get(d['id'], [])
        p1, p2 = INTRO_DEP[d['id']]
        horas = sum(ahorro_auto(a)['horas'] for a in lst[:3])
        url = f'/departamentos/{d["id"]}/'
        body = cabecera_pagina('Departamento', e(d['nombre']), p1, btn('Pedir diagnóstico', '/diagnostico/') + btn('Ver el catálogo completo', f'/soluciones/?dep={d["id"]}', 'linea'),
                               f'<div class="panel h"><h2 class="h4">Nuestro criterio</h2><p>{p2}</p></div>') + \
            seccion(f'<p class="sh-intro">{e(d["resumen"])}</p><ul class="cards">' + ''.join(fila_auto(a, deps) for a in lst) + '</ul>', '', f'{len(lst)} automatizaciones') + \
            (seccion(f'<div class="split"><div><h2>Por dónde empezaríamos</h2><p>Las tres con mayor Índice NODA suman, con sus hipótesis de ejemplo, unas <strong>{num(horas)} horas al mes</strong> de trabajo manual. Es una estimación sobre supuestos, no una promesa.</p></div>{flujo_html(lst[0]["flujo"], True)}</div>', 'blanco') if lst else '') + cta()
        out.append(Page(url, titulo(f'Automatizar {d["nombre"].lower()} en tu pyme'), resumen(f'{d["nombre"]}: {p1}'), body, [('Departamentos', '/departamentos/'), (d['nombre'], url)]))
    filas = '<ul class="filas">' + ''.join(f'<li><a href="/departamentos/{d["id"]}/"><strong>{e(d["nombre"])}</strong><span>{e(d["resumen"])}</span>{ARROW}</a></li>' for d in cat['departamentos']) + '</ul>'
    out.append(Page('/departamentos/', 'Automatización por departamento | Nodavecta', 'Administración, correo, atención, ventas, marketing, RR. HH., operaciones, datos, IA e integraciones: qué automatizar en cada área.',
                    cabecera_pagina('Departamentos', '¿En qué mesa se acumula el trabajo?', 'Diez áreas, cada una con sus tareas repetidas y sus límites.') + seccion(filas) + cta(), [('Departamentos', '/departamentos/')]))

    # sectores
    por_id = {a['id']: a for a in autos}
    for s in secs.values():
        url = f'/sectores/{s["slug"]}/'
        lst = [por_id[i] for i in s['automatizaciones'] if i in por_id]
        ds = [x for x in s['demos'] if x in ctx['demos_slug']]
        reg = '<div class="callout legal"><b>Actividad regulada</b><p>Este sector trata datos o decisiones con requisitos propios. Cualquier diseño debe revisarlo quien asuma la protección de datos y el cumplimiento sectorial.</p></div>' if s.get('regulado') else ''
        demos_html = ''.join(f'<li><a href="/demos/{x}/">{e(ctx["demos_slug"][x]["nombre"])}</a></li>' for x in ds)
        body = cabecera_pagina('Sector', e(s['nombre']), e(s['resumen']), btn('Pedir diagnóstico', f'/diagnostico/?sector={s["slug"]}') + btn('Hablar', '/contacto/', 'linea'),
                               f'<div class="panel borde"><h2 class="h4">Qué proponemos</h2><p>{e(s["propuesta_valor"])}</p></div>') + \
            seccion(f'<div class="split"><div class="panel h"><h2>Donde se atasca</h2>{lista(map(e, s["problemas"]), "ticks no")}</div><div class="panel borde"><h2>Lo que se puede mejorar</h2>{lista(map(e, s["oportunidades"]))}</div></div>{reg}') + \
            seccion('<ul class="cards">' + ''.join(fila_auto(a, deps) for a in lst) + '</ul>', 'blanco', 'Automatizaciones que suelen encajar') + \
            seccion(f'<div class="split"><div><h2>La cuenta</h2><p>{e(s["argumento_economico"])}</p><p><a href="/herramientas/calculadora-roi/">Calcula el retorno con tus datos</a>.</p></div><div><h2>Límites</h2>{lista(map(e, s["limitaciones"]), "ticks no")}</div></div>') + \
            (seccion(f'<ul class="ticks">{demos_html}</ul>', 'blanco', 'Demostraciones relacionadas') if ds else '') + cta(e(s['mensaje_comercial']))
        t = f'Automatización para {s["nombre"].lower()} | Nodavecta'
        out.append(Page(url, t if len(t) <= 60 else titulo(f'Automatización: {s["nombre"]}'), resumen(f'{s["nombre"]}: {s["resumen"]}'), body, [('Sectores', '/sectores/'), (s['nombre'], url)]))
    filas = '<ul class="filas">' + ''.join(f'<li><a href="/sectores/{s["slug"]}/"><strong>{e(s["nombre"])}</strong><span>{e(corta(s["resumen"], 140))}</span>{ARROW}</a></li>' for s in secs.values()) + '</ul>'
    out.append(Page('/sectores/', 'Automatización por sector para pymes | Nodavecta', 'Qué se puede automatizar en gestorías, clínicas, inmobiliarias, ecommerce, logística, hostelería, industria y otros sectores.',
                    cabecera_pagina('Sectores', 'Cada oficio repite cosas distintas.', f'{len(secs)} sectores con sus problemas típicos, lo que se puede mejorar y lo que conviene no tocar. Son puntos de partida, no experiencia con clientes del sector.') + seccion(filas) + cta(), [('Sectores', '/sectores/')]))
    return out
