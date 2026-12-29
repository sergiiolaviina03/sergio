"""Utilidades compartidas: datos, cálculos (réplica de estatico/js/calculo.js), plantilla y componentes."""
import hashlib, html, json, math, os, re, statistics, sys, unicodedata
from dataclasses import dataclass, field
from pathlib import Path

SRC = Path(__file__).resolve().parent
WEB = SRC.parent
ROOT = WEB.parent
sys.path.insert(0, str(ROOT / '_sistema/lib'))

NEG = json.loads((ROOT / '_sistema/datos/negocio.json').read_text(encoding='utf-8'))
MARCA = json.loads((ROOT / '_sistema/datos/marca.json').read_text(encoding='utf-8'))
EMP, PRE, MET, NODA = NEG['empresa'], NEG['precios'], NEG['metodo'], NEG['indice_noda']


def e(s):
    return html.escape(str(s), quote=True)


def eur(n, dec=0):
    s = f'{n:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    return s + ' €'


def num(n, dec=0):
    return f'{n:,.{dec}f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def corta(s, n):
    s = ' '.join(str(s).split())
    if len(s) <= n:
        return s
    return s[:n - 1].rsplit(' ', 1)[0].rstrip(' ,;:.') + '…'


def resumen(s, n=155):
    """Texto de metadatos sin cortar frases a medias: frases enteras o, si no caben, hasta la última coma."""
    s = ' '.join(str(s).split())
    if len(s) <= n:
        return s
    trozo = s[:n - 1]
    punto = max(trozo.rfind('. '), trozo.rfind('? '))
    if punto >= 70:
        return trozo[:punto + 1]
    coma = max(trozo.rfind(', '), trozo.rfind('; '))
    if coma >= 70:
        return trozo[:coma] + '.'
    return trozo_sin_cola(trozo) + '.'


def trozo_sin_cola(t):
    """Corta por palabra y quita preposiciones o artículos colgando."""
    p = t.rsplit(' ', 1)[0].split()
    while p and p[-1].lower().strip(',;:') in ('a', 'al', 'ante', 'con', 'de', 'del', 'el', 'en', 'la', 'las', 'los', 'o', 'para', 'por', 'que', 'se', 'sin', 'sobre', 'su', 'un', 'una', 'y'):
        p.pop()
    return ' '.join(p).rstrip(' ,;:.')


def titulo(s, n=60):
    """Título de página: con la marca si cabe; nunca con puntos suspensivos."""
    for t in (f'{s} | Nodavecta', s):
        if len(t) <= n:
            return t
    return trozo_sin_cola(s[:n + 1])


def pid(s):
    s = unicodedata.normalize('NFD', s.lower()).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def paquete(i):
    return next(p for p in PRE['paquetes'] if p['id'] == i)


def precio_txt(p):
    if p['precio'] == 0:
        return 'Sin coste'
    return ('Desde ' if p['unidad'] == 'desde' else '') + eur(p['precio'])


# ---------- cálculos (deben coincidir con calculo.js; lo comprueba tests/test_calculo.js) ----------
def indice_noda(v):
    total = 0
    for c in NODA['criterios']:
        x = v[c['id']]
        x = 6 - x if c['inverso'] else x
        total += c['peso'] * (x - 1) / 4
    return math.floor(total + 0.5)  # igual que Math.round y que REDONDEAR del Excel (valores no negativos)


def banda(i):
    return next(b for b in NODA['bandas'] if i >= b['desde'])


def veto(v):
    return v['riesgo'] == 5 or v['datos'] == 1


def ahorro_auto(a):
    h = a['hipotesis']
    horas = h['ops_mes'] * max(0, h['min_manual'] - h['min_automatizado']) / 60
    return {'horas': horas, 'capacidad': horas * h['coste_hora']}


def recuperacion_mediana(autos, mantenimiento=0):
    """Meses hasta recuperar la implantación (punto medio) con las hipótesis del catálogo y toda la capacidad aprovechada."""
    def meses(a):
        c = a['coste']
        neto = ahorro_auto(a)['capacidad'] - (c['mensual_terceros_desde'] + c['mensual_terceros_hasta']) / 2 - mantenimiento
        return (c['implantacion_desde'] + c['implantacion_hasta']) / 2 / neto if neto > 0 else float('inf')
    return statistics.median(map(meses, autos))


def frase_recuperacion(autos):
    mant = PRE['mantenimiento'][0]['precio_mes']
    sin = sum(1 for a in autos if recuperacion_mediana([a], mant) == float('inf'))
    return (f'la recuperación mediana es de unos {num(recuperacion_mediana(autos))} meses sin mantenimiento y de unos {num(recuperacion_mediana(autos, mant))} meses '
            f'si se añaden {eur(mant)} al mes de mantenimiento por automatización; con mantenimiento, {sin} de {len(autos)} no llegan a recuperarse. '
            'Todo ello contando como beneficio toda la capacidad liberada, que no es lo mismo que dinero en caja')


# ---------- persona responsable y contacto ----------
RESP, CARGO = EMP['responsable'], EMP['cargo']
INICIALES = ''.join(x[0] for x in RESP.split()[:2])
PERSONA_ID = '{BASE}/nosotros/#responsable'


def persona_ld():
    """Persona y organización para JSON-LD. Solo datos comprobables: nombre y cargo."""
    return {'@type': 'Person', '@id': PERSONA_ID, 'name': RESP, 'jobTitle': CARGO, 'url': '{BASE}/nosotros/', 'worksFor': {'@id': '{BASE}/#org'}}


def organizacion_ld(cfg=None):
    o = {'@type': 'Organization', '@id': '{BASE}/#org', 'name': EMP['nombre'], 'url': '{BASE}/', 'logo': '{BASE}/assets/img/favicon-512.png',
         'description': EMP['descripcion'], 'slogan': EMP['lema'], 'areaServed': 'ES', 'member': {'@id': PERSONA_ID}}
    if cfg and configurado(cfg, 'email'):
        o['email'] = cfg['email']
    if cfg and configurado(cfg, 'telefono'):
        o['telephone'] = cfg['telefono']
    return o


def configurado(cfg, k):
    return bool(cfg.get(k)) and not str(cfg[k]).startswith('[')


def contacto_directo(cfg):
    """Correo y teléfono solo cuando existen; hasta entonces no se muestra ningún marcador."""
    out = []
    if configurado(cfg, 'email'):
        out.append(f'<a href="mailto:{e(cfg["email"])}">{e(cfg["email"])}</a>')
    if configurado(cfg, 'telefono'):
        out.append(f'<a href="tel:{e(cfg["telefono"].replace(" ", ""))}">{e(cfg["telefono"])}</a>')
    return ' · '.join(out)


def ficha_persona(texto, acciones='', nivel='h2'):
    return (f'<div class="persona"><span class="persona-nodo" aria-hidden="true">{INICIALES}</span><div><{nivel} class="persona-nombre">{e(RESP)}</{nivel}>'
            f'<p class="persona-cargo">{e(CARGO)}</p>{texto}{f"<div class=\"actions\">{acciones}</div>" if acciones else ""}</div></div>')


# ---------- páginas ----------
@dataclass
class Page:
    url: str
    title: str
    desc: str
    body: str
    crumbs: list = field(default_factory=list)   # [(nombre, url)] sin Inicio
    ld: list = field(default_factory=list)
    scripts: list = field(default_factory=list)
    clase: str = ''
    sitemap: bool = True
    noindex: bool = False
    og_type: str = 'website'


NAV = [('Servicios', '/servicios/'), ('Soluciones', '/soluciones/'), ('Sectores', '/sectores/'),
       ('Herramientas', '/herramientas/'), ('Demos', '/demos/'), ('Precios', '/precios/'), ('Recursos', '/recursos/')]

FOOT = [
    ('Servicios', [('Auditoría de procesos', '/servicios/auditoria-de-procesos/'), ('Automatización a medida', '/servicios/automatizacion-a-medida/'),
                   ('Inteligencia artificial', '/servicios/inteligencia-artificial/'), ('Agentes de IA', '/servicios/agentes-ia/'),
                   ('RPA', '/servicios/rpa/'), ('Integraciones y API', '/servicios/integraciones-api/'),
                   ('Procesamiento documental', '/servicios/procesamiento-documental/'), ('Formación', '/servicios/formacion/'),
                   ('Mantenimiento', '/servicios/mantenimiento/')]),
    ('Explorar', [('Catálogo de soluciones', '/soluciones/'), ('Por departamento', '/departamentos/'), ('Por sector', '/sectores/'),
                  ('Tecnologías', '/tecnologias/'), ('Demostraciones', '/demos/'), ('Casos prácticos', '/casos/'),
                  ('Herramientas', '/herramientas/'), ('Recursos', '/recursos/')]),
    ('Nodavecta', [('Quiénes somos', '/nosotros/'), ('Método VECTA', '/metodologia/'), ('Precios', '/precios/'), ('Seguridad', '/seguridad/'),
                   ('Preguntas frecuentes', '/preguntas-frecuentes/'), ('Contacto', '/contacto/'), ('Pedir diagnóstico', '/diagnostico/'),
                   ('Pedir presupuesto', '/presupuesto/')]),
]

ARROW = '<svg class="fl" viewBox="0 0 20 12" width="20" height="12" aria-hidden="true"><path d="M0 6h17M12 1l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'


def mark_svg(cls='mark'):
    return (f'<svg class="{cls}" viewBox="0 0 64 64" width="32" height="32" aria-hidden="true">'
            '<path class="m-l" d="M12 50V14L52 50V16" fill="none" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>'
            '<circle class="m-s" cx="12" cy="52" r="8"/><rect class="m-e" x="44" y="4" width="16" height="16" rx="3"/></svg>')


def btn(texto, url, tipo='pri'):
    return f'<a class="btn btn-{tipo}" href="{url}"><span>{texto}</span>{ARROW}</a>'


def crumbs_html(c):
    if not c:
        return ''
    items = [('Inicio', '/')] + c
    lis = ''.join(f'<li><a href="{u}">{e(n)}</a></li>' if i < len(items) - 1 else f'<li aria-current="page">{e(n)}</li>'
                  for i, (n, u) in enumerate(items))
    return f'<nav class="crumbs" aria-label="Migas de pan"><div class="wrap"><ol>{lis}</ol></div></nav>'


def acento(t):
    """Pone en cursiva de acento las últimas palabras de un titular (el texto no cambia)."""
    w = str(t).split(' ')
    if '<' in str(t) or len(w) < 3:
        return t
    n = 2 if len(w) >= 4 else 1
    return ' '.join(w[:-n]) + ' <em>' + ' '.join(w[-n:]) + '</em>'


def arte_cabecera(semilla):
    """Recorrido de nodos, distinto en cada página y siempre igual entre compilaciones: cobalto avanza, naranja decide."""
    h = hashlib.sha1(semilla.encode('utf-8')).digest()
    xs = [30 + i * 108 for i in range(6)]
    ys = [50 + h[i] % 220 for i in range(6)]
    camino = f'M{xs[0]} {ys[0]}' + ''.join(f'C{xs[i] - 54} {ys[i - 1]} {xs[i] - 54} {ys[i]} {xs[i]} {ys[i]}' for i in range(1, 6))
    humano = 2 + h[7] % 3
    nodos = ''.join(f'<rect class="a-h" x="{x - 13}" y="{y - 13}" width="26" height="26" rx="5"/>' if i == humano
                    else f'<circle class="a-n" cx="{x}" cy="{y}" r="{7 + h[8 + i] % 6}"/>' for i, (x, y) in enumerate(zip(xs, ys)))
    ecos = ''.join(f'<path class="a-e" d="M{xs[i]} {ys[i]}L{xs[i + 2]} {ys[i + 2]}"/>' for i in range(0, 4, 1 + h[15] % 2))
    return (f'<svg class="ph-art" viewBox="0 0 600 320" aria-hidden="true" focusable="false">{ecos}<path class="a-c" d="{camino}"/>'
            f'<path class="a-p" pathLength="100" d="{camino}"/>{nodos}</svg>')


def cabecera_pagina(etiqueta, h1, entradilla, acciones='', lateral='', cls=''):
    lat = f'<div class="ph-side">{lateral}</div>' if lateral else ''
    acc = f'<div class="actions">{acciones}</div>' if acciones else ''
    if len(re.sub(r'<[^>]+>', '', h1)) > 38:
        cls += ' ph-largo'
    return (f'<header class="ph {cls}">{arte_cabecera(h1)}<div class="wrap ph-grid{" ph-two" if lateral else ""}"><div>'
            f'<p class="kicker">{etiqueta}</p><h1>{acento(h1)}</h1><p class="lead">{entradilla}</p>{acc}</div>{lat}</div></header>')


def seccion(contenido, cls='', titulo='', etiqueta='', intro='', ident=''):
    head = ''
    if titulo:
        head = (f'<div class="sh">' + (f'<p class="kicker">{etiqueta}</p>' if etiqueta else '') +
                f'<h2>{acento(titulo)}</h2>' + (f'<p class="sh-intro">{intro}</p>' if intro else '') + '</div>')
    i = f' id="{ident}"' if ident else ''
    return f'<section class="sec {cls}"{i}><div class="wrap">{head}{contenido}</div></section>'


def flujo_html(pasos, compacto=False):
    """Flujo como lista ordenada: cobalto automático, naranja persona."""
    nombres = {'inicio': 'Entrada', 'paso': 'Automático', 'humano': 'Persona', 'ok': 'Control', 'fin': 'Salida'}
    lis = ''.join(f'<li class="f-{e(p["tipo"])}"><span class="f-tag">{nombres.get(p["tipo"], "Paso")}</span><span class="f-txt">{e(p["texto"])}</span></li>'
                  for p in pasos)
    return f'<ol class="flow{" flow-c" if compacto else ""}">{lis}</ol>'


def faq_html(faqs):
    return '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><div><p>{a}</p></div></details>' for q, a in faqs) + '</div>'


def faq_ld(faqs):
    strip = lambda s: re.sub(r'<[^>]+>', '', s)
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(a)}} for q, a in faqs]}


def lista(items, cls='ticks'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ul>'


def cta(titulo='Trae un proceso concreto. O solo la sospecha de que se pierde tiempo.',
        texto='Veinte minutos, sin coste. Saldrás sabiendo si tiene sentido seguir, y por qué vía.'):
    return (f'<section class="cta"><div class="wrap cta-grid"><div><h2>{titulo}</h2><p>{texto}</p></div>'
            f'<div class="actions">{btn("Reservar conversación", "/contacto/", "naranja")}{btn("Hacer el autodiagnóstico", "/herramientas/diagnostico-inicial/", "linea-clara")}</div></div></section>')


def tarjetas_enlace(items, cls='cards'):
    """items: (titulo, url, texto, meta)"""
    out = ''.join(f'<li><a href="{u}"><span class="c-meta">{m}</span><strong>{e(t)}</strong><span>{e(x)}</span>{ARROW}</a></li>' for t, u, x, m in items)
    return f'<ul class="{cls}">{out}</ul>'


def datos_json(ident, obj):
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    return f'<script type="application/json" id="{ident}">{s}</script>'


def relativizar(doc, url):
    """Convierte href/src absolutos del sitio en relativos, para funcionar servido o abierto desde disco."""
    profundidad = url.strip('/').count('/') + 1 if url.strip('/') else 0
    pref = '../' * profundidad or './'

    def f(m):
        attr, path = m.group(1), m.group(2)
        return f'{attr}="{pref}{path}"'
    return re.sub(r'\b(href|src|action|poster|data-src)="/(?!/)([^"]*)"', f, doc), pref


def render(p, cfg):
    base = cfg['base_url'].rstrip('/')
    canon = base + p.url
    ld = list(p.ld)
    if p.crumbs:
        items = [('Inicio', '/')] + p.crumbs
        ld.append({'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': base + u} for i, (n, u) in enumerate(items)]})
    ldh = ''
    if ld:
        ld = json.loads(json.dumps(ld).replace('{BASE}', base))
        ldh = '<script type="application/ld+json">' + json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False).replace('<', '\\u003c') + '</script>'
    nav = ''.join(f'<li><a href="{u}"{" aria-current=\"page\"" if p.url == u else (" data-activo" if p.url.startswith(u) else "")}>{n}</a></li>' for n, u in NAV)
    foot = ''.join(f'<div class="ft-col"><h2>{t}</h2><ul>' + ''.join(f'<li><a href="{u}">{n}</a></li>' for n, u in ls) + '</ul></div>' for t, ls in FOOT)
    scripts = ''.join(f'<script defer src="/assets/js/{s}.js"></script>' for s in ['nucleo'] + p.scripts)
    robots = '\n<meta name="robots" content="noindex">' if p.noindex else ''
    with open(ROOT / '02_IDENTIDAD_CORPORATIVA/redes/social-og.png', 'rb') as img:
        cab = img.read(24)
    OG = (int.from_bytes(cab[16:20], 'big'), int.from_bytes(cab[20:24], 'big'))
    doc = f'''<!DOCTYPE html>
<html lang="es" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(p.title)}</title>
<meta name="description" content="{e(p.desc)}">
<link rel="canonical" href="{canon}">{robots}
<meta property="og:type" content="{p.og_type}">
<meta property="og:locale" content="es_ES">
<meta property="og:site_name" content="Nodavecta">
<meta property="og:title" content="{e(p.title)}">
<meta property="og:description" content="{e(p.desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{base}/assets/img/social-og.png">
<meta property="og:image:width" content="{OG[0]}">
<meta property="og:image:height" content="{OG[1]}">
<meta property="og:image:alt" content="Nodavecta: {e(EMP["lema"])}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0E1726">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/assets/img/favicon-180.png">
<link rel="preload" href="/assets/fonts/bricolage.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/inter-600.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/instrument-italic.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/css/estilos.css">
{scripts}{ldh}
</head>
<body class="{p.clase}">
<a class="skip" href="#contenido">Saltar al contenido</a>
<header class="top">
<div class="wrap top-row">
<a class="logo" href="/" aria-label="Nodavecta, inicio">{mark_svg()}<span>nodavecta</span></a>
<a class="btn btn-pri btn-s cta-m" href="/diagnostico/"><span>Diagnóstico</span></a>
<button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span></span><span class="sr">Menú</span></button>
<nav id="menu" class="menu" aria-label="Principal"><ul>{nav}<li class="only-m"><a href="/metodologia/">Método</a></li><li class="only-m"><a href="/contacto/">Contacto</a></li></ul>
<a class="btn btn-pri btn-s" href="/diagnostico/"><span>Pedir diagnóstico</span></a></nav>
</div>
</header>
<main id="contenido">
{crumbs_html(p.crumbs)}
{p.body}
</main>
<footer class="ft">
<div class="wrap">
<div class="ft-grid">
<div class="ft-brand"><a class="logo" href="/" aria-label="Nodavecta, inicio">{mark_svg()}<span>nodavecta</span></a>
<p>{e(EMP["lema"])}</p>
<p class="ft-resp">{e(CARGO)}: <a href="/nosotros/">{e(RESP)}</a>{("<br>" + contacto_directo(cfg)) if contacto_directo(cfg) else ""}</p>
<p class="ft-key"><span class="k k-a"></span>Azul: lo que fluye solo<br><span class="k k-h"></span>Naranja: lo que decide una persona</p>
<p class="ft-estado">{e(cfg["estado"])}</p></div>
{foot}
</div>
<div class="ft-base"><ul><li><a href="/legal/aviso-legal/">Aviso legal</a></li><li><a href="/legal/privacidad/">Privacidad</a></li><li><a href="/legal/cookies/">Cookies</a></li></ul>
<p>Sin cookies ni rastreadores de terceros. Precios sin IVA.</p></div>
</div>
</footer>
</body>
</html>
'''
    if p.url != '/404.html':
        doc, pref = relativizar(doc, p.url)
    else:
        pref = '/'
    return doc.replace('<body class="', f'<body data-root="{pref}" class="', 1)
