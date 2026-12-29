"""Portada: tablero de proceso interactivo, antes/después y selector por departamento."""
from comun import *
from paginas.empresa import resumen_casos

NODOS = [('ENTRADA', 'Llega la factura'), ('AUTOMÁTICO', 'Leer y extraer'), ('CONTROL', 'Comprobar cifras'),
         ('PERSONA', 'Tú decides'), ('AUTOMÁTICO', 'Registrar'), ('SALIDA', 'Archivar y avisar')]
ARISTAS = ['0-1', '1-2', '2-4', '2-3', '3-4', '4-5']


def tablero_svg(cls, vb, pos, caminos, w=150, h=70):
    edges = ''.join(f'<path class="e" data-e="{k}" d="{d}"/>' for k, d in zip(ARISTAS, caminos))
    nodes = ''
    for i, ((tag, txt), (x, y)) in enumerate(zip(NODOS, pos)):
        nodes += (f'<g class="n{" humano" if i == 3 else ""}" data-n="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5"/>'
                  f'<text class="t" x="{x + w / 2}" y="{y + 24}">{tag}</text><text x="{x + w / 2}" y="{y + 49}">{txt}</text></g>')
    return f'<svg class="{cls}" viewBox="{vb}" role="img" aria-label="Recorrido de una factura: entra, se leen sus datos, se comprueban, una persona decide si hay dudas, se registra y se archiva.">{edges}{nodes}<circle class="pulso" r="8" cx="-20" cy="-20"/></svg>'


def tablero():
    horizontal = tablero_svg('h', '0 0 920 300', [(10, 180), (195, 180), (380, 180), (472, 30), (565, 180), (750, 180)],
                             ['M160 215H195', 'M345 215H380', 'M530 215H565', 'M430 180V65H472', 'M622 65H665V180', 'M715 215H750'])
    vertical = tablero_svg('v', '0 0 360 640', [(30, 10), (30, 120), (30, 230), (150, 345), (30, 460), (30, 560)],
                           ['M125 80V120', 'M125 190V230', 'M70 300V460', 'M200 300V345', 'M200 415V460', 'M125 530V560'], w=190)
    return f'''<div class="board" id="tablero"><div class="wrap">
<div class="board-top"><h2>Un proceso de verdad, paso a paso</h2><span class="sello">Simulación · datos ficticios</span></div>
<div class="board-top"><fieldset class="seg"><legend class="sr">Elige qué factura llega</legend>
<button type="button" data-esc="total" aria-pressed="true">El total no cuadra</button>
<button type="button" data-esc="ok" aria-pressed="false">Factura correcta</button>
<button type="button" data-esc="nuevo" aria-pressed="false">Proveedor desconocido</button></fieldset></div>
<div class="board-main"><div class="lienzo">{horizontal}{vertical}</div>
<div class="consola"><h3>Registro de ejecución</h3><ul class="log" aria-live="polite" tabindex="0" aria-label="Registro"><li>Pulsa «Reproducir» para ver el recorrido.</li></ul>
<div class="decide" hidden><p></p><div><button type="button" class="btn btn-s btn-naranja" data-dec="si"><span>Aprobar</span></button><button type="button" class="btn btn-s btn-linea-clara" data-dec="no"><span>Rechazar</span></button></div></div></div></div>
<div class="board-ctl"><button type="button" class="btn btn-s btn-naranja" data-accion="play"><span>Reproducir</span></button>
<button type="button" class="btn btn-s" data-accion="paso"><span>Paso a paso</span></button>
<button type="button" class="btn btn-s" data-accion="reset"><span>Reiniciar</span></button>
<p>Azul: la máquina. Naranja: se detiene y espera a una persona.</p></div>
<noscript><p>Con JavaScript desactivado no hay animación. El recorrido es: llega la factura, se extraen los datos, se comprueban; si algo no cuadra decide una persona; después se registra y se archiva.</p></noscript>
</div></div>'''


PASOS = [('Abrir el correo y descargar', 'g15', '1,5', 'auto'), ('Renombrar y guardar', 'g1', '1', 'auto'), ('Teclear los datos', 'g4', '4', 'auto'),
         ('Comprobar NIF y sumas', 'g2', '2', 'auto'), ('Buscar si ya estaba', 'g1', '1', 'auto'), ('Resolver dudas y aprobar', 'g2', '2', 'hum'),
         ('Registrar en contabilidad', 'g15', '1,5', 'auto'), ('Archivar y avisar', 'g1', '1', 'auto')]


def antes_despues():
    cinta = ''.join(f'<span class="{g} {t}"><b>{m}′</b></span>' for _, g, m, t in PASOS) + '<span class="libre g12"><b>12′ libres</b></span>'
    lis = ''.join(f'<li class="{t}"><span>{n}</span><i>{m} min</i></li>' for n, _, m, t in PASOS)
    return f'''<div id="comparador-ad" class="antes">
<fieldset class="seg light"><legend class="sr">Ver el proceso antes o después</legend><button type="button" data-ad="antes" aria-pressed="true">Hoy, a mano</button><button type="button" data-ad="despues" aria-pressed="false">Con el flujo automatizado</button></fieldset>
<div class="cinta" aria-hidden="true">{cinta}</div>
<ul class="pasos-ad">{lis}</ul>
<div class="row2"><div class="campo"><div><label for="ad-n">Facturas al mes:</label> <output id="ad-n-out">150</output></div><input type="range" id="ad-n" min="20" max="600" step="10" value="150"></div></div>
<div class="marcador" aria-live="polite"><div><strong id="ad-min">14 min</strong><span>DE PERSONA POR FACTURA</span></div><div><strong id="ad-h">35 h</strong><span>DE PERSONA AL MES</span></div></div>
<p class="hero-nota">EJEMPLO FICTICIO con tiempos supuestos. Las horas que se liberan no son dinero ahorrado hasta que dejas de pagarlas o las usas en otra cosa. <a href="/herramientas/calculadora-ahorro/">Calcula el tuyo</a>.</p>
</div>'''


def selector(cat, autos_por_dep):
    tabs, panels = '', ''
    for i, d in enumerate(cat['departamentos']):
        sel = 'true' if i == 0 else 'false'
        tabs += f'<button type="button" role="tab" id="t-{d["id"]}" aria-controls="p-{d["id"]}" aria-selected="{sel}" tabindex="{0 if i == 0 else -1}">{e(d["nombre"])}</button>'
        items = [(a['nombre'], f'/soluciones/{a["slug"]}/', corta(a['problema'], 120), f'Índice NODA {indice_noda(a["indice"])}') for a in autos_por_dep.get(d['id'], [])[:4]]
        panels += (f'<div role="tabpanel" id="p-{d["id"]}" aria-labelledby="t-{d["id"]}"{"" if i == 0 else " hidden"}>'
                   f'<p class="sh-intro">{e(d["resumen"])}</p>{tarjetas_enlace(items)}<p><a href="/departamentos/{d["id"]}/">Ver todo lo de {e(d["nombre"].lower())}</a></p></div>')
    return f'<div class="dep"><div role="tablist" aria-label="Departamentos" aria-orientation="vertical">{tabs}</div><div>{panels}</div></div>'


def paginas(ctx):
    cat = ctx['cat']
    reparto = ('<div class="reparto" role="group" aria-label="Qué hace el sistema y qué decides tú"><div><p class="r-t"><span class="k k-c"></span>Avanza solo</p><ul>' +
               ''.join(f'<li>{x}</li>' for x in ['Leer la factura', 'Comprobar las sumas', 'Archivar el documento', 'Recordar un cobro', 'Montar el informe']) +
               '</ul></div><div class="r-h"><p class="r-t"><span class="k k-h"></span>Decides tú</p><ul>' +
               ''.join(f'<li>{x}</li>' for x in ['Aprobar un pago', 'Dar de alta un proveedor', 'Contestar una queja', 'Cambiar una condición']) + '</ul></div></div>')
    palabras = ['facturas', 'correos', 'presupuestos', 'informes', 'hojas de cálculo']
    rot = ''.join(f'<span class="rot-w">{w}</span>' for w in palabras)
    cinta_t = ''.join(f'<li>{w}</li>' for w in ['Facturas de proveedor', 'Correo de clientes', 'Presupuestos sin seguimiento', 'Cobros pendientes', 'Informes del lunes',
                                                'Stock en varias hojas', 'Citas y recordatorios', 'Altas de cliente', 'Aprobaciones', 'Documentos sin archivar'])
    hero = f'''<div class="x-hero">
<canvas class="x-red" aria-hidden="true"></canvas><div class="x-aura" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="wrap x-in">
<p class="x-kicker">Automatización, integración e IA para pymes · España</p>
<h1 class="x-h1"><span class="x-l"><span>Que el trabajo</span></span> <span class="x-l"><span>avance solo.</span></span> <span class="x-l"><span><em>Y que decidas tú.</em></span></span></h1>
<p class="x-rot" aria-hidden="true"><span class="x-rot-f">Menos horas en</span> <span class="x-rot-v">{rot}</span></p>
<p class="x-lead">Convertimos las tareas que tu equipo repite cada semana (facturas, correos, presupuestos, hojas de cálculo) en procesos que se ejecutan solos, con controles, registro y una persona al mando de lo que importa.</p>
<div class="actions">{btn("Pedir diagnóstico", "/diagnostico/", "naranja")}{btn("Ver demostraciones", "/demos/", "linea-clara")}</div>
<p class="x-precio">Primera conversación de 20 minutos sin coste · Diagnóstico NODA {precio_txt(paquete("diagnostico"))} + IVA · <a href="/precios/">Precios publicados</a></p>
<p class="x-nota">{e(EMP["estado"].split(":")[0])}. No te enseñaremos logotipos de clientes que no tenemos: te enseñamos cómo funciona, para que lo compruebes.</p>
</div><button type="button" class="x-pausa" aria-pressed="false" hidden><span>Pausar movimiento</span></button></div>
<div class="x-cinta" aria-hidden="true"><ul>{cinta_t}{cinta_t}</ul></div>
<section class="x-man"><div class="wrap"><p class="x-frase">Una máquina puede <em>leer, comparar y archivar.</em> Lo que no debe hacer es decidir por ti.</p>{reparto}</div></section>
{tablero()}'''

    servicios = [(s['nombre'], f'/servicios/{s["slug"]}/', s['corto']) for s in ctx['servicios']]
    filas = '<ul class="filas">' + ''.join(f'<li><a href="{u}"><strong>{e(n)}</strong><span>{e(x)}</span>{ARROW}</a></li>' for n, u, x in servicios) + '</ul>'
    vecta = '<ol class="vecta">' + ''.join(
        f'<li><span class="l">{x["letra"]}</span><h3>{x["nombre"]}</h3><p>Entregable: {e(x["entregable"][:1].lower() + x["entregable"][1:])}.</p><p class="dec">{e(x["decision"])}</p></li>' for x in MET['etapas']) + '</ol>'
    rutas = ''.join(f'<div class="panel borde"><h3>{e(r["nombre"])}</h3><p>{e(r["para"])}</p>{lista(r["pasos"])}</div>' for r in MET['rutas'])
    d = paquete('diagnostico')

    body = hero + \
        seccion(antes_despues(), '', 'El mismo trabajo, antes y después', 'Comparador', 'Una factura de proveedor, desde que llega hasta que está registrada.') + \
        seccion(selector(cat, ctx['autos_dep']), 'blanco', '¿Dónde se te va el tiempo?', 'Por departamento',
                f'{len(cat["automatizaciones"])} automatizaciones descritas con sus entradas, excepciones, riesgos y coste orientativo.') + \
        seccion(filas + f'<div class="actions">{btn("Todos los servicios", "/servicios/", "linea")}</div>', '', 'Qué hacemos', 'Servicios') + \
        seccion('<div class="split split-a"><div>' + ficha_persona('<p>La cara visible de Nodavecta y tu persona de referencia.</p>', btn('Quiénes somos', '/nosotros/', 'linea'), 'h3') +
                f'</div><div>{resumen_casos()}<p class="hero-nota">Casos SIMULADOS con supuestos a la vista y mantenimiento incluido. <a href="/casos/">Ver la cuenta completa</a>.</p></div></div>', '', 'Cuándo compensa y cuándo no', 'Con nombre y con cuentas') + \
        seccion(vecta + f'<div class="actions">{btn("Cómo trabajamos", "/metodologia/", "linea")}</div>', 'blanco', 'Cinco etapas. Cada una termina en una decisión.', 'Método VECTA', MET['resumen']) + \
        seccion(f'<div class="grid-2">{rutas}</div><p class="hero-nota">Diagnóstico NODA: {precio_txt(d)} + IVA. {e(d["descuento"])}.</p><div class="actions">{btn("Ver precios", "/precios/", "linea")}</div>',
                '', 'Dos puertas de entrada', 'Por dónde empezar') + \
        seccion(f'''<div class="split"><div><p class="lead">Antes de hablar con nadie puedes medir tu situación con las mismas fórmulas que usamos nosotros. Sin correo, sin registro: los cálculos se hacen en tu navegador.</p><div class="actions">{btn("Abrir las herramientas", "/herramientas/", "naranja")}</div></div>
<ul class="ticks"><li><a href="/herramientas/calculadora-ahorro/">Calculadora de ahorro</a>: separa tiempo, capacidad y dinero real</li><li><a href="/herramientas/indice-noda/">Índice NODA</a>: puntúa si una tarea merece automatizarse</li><li><a href="/herramientas/estimador/">Estimador de presupuesto</a>: un rango antes de pedir nada</li><li><a href="/herramientas/diagnostico-inicial/">Diagnóstico inicial</a>: informe preliminar imprimible</li></ul></div>''',
                'dark', 'Comprueba antes de creer', 'Herramientas abiertas') + cta()

    ld = [organizacion_ld(ctx['cfg']), persona_ld(), {'@type': 'WebSite', 'name': EMP['nombre'], 'url': '{BASE}/', 'inLanguage': 'es-ES', 'publisher': {'@id': '{BASE}/#org'}}]
    return [Page('/', 'Automatización e IA para pymes en España | Nodavecta',
                 'Automatizamos las tareas repetitivas de tu pyme: facturas, correos, presupuestos e informes, con controles y decisiones en manos de tu equipo.',
                 body, ld=ld, scripts=['inicio'], clase='home')]
