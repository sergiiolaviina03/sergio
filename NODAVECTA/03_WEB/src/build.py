#!/usr/bin/env python3
"""Generador estático de la web de Nodavecta.

  python3 03_WEB/src/build.py                      -> 03_WEB/publicar (versión local: formularios sin envío, con marcadores)
  python3 03_WEB/src/build.py --config X --salida Y -> lo usa 03_WEB/configurar.py

Falla si faltan catalogo.json, sectores.json o resumen.json, o si los datos no son coherentes.
--borrador permite construir sin resumen.json (demos sin capturas).
"""
import argparse, hashlib, json, os, shutil, sys
from pathlib import Path

SRC = Path(__file__).resolve().parent
sys.path.insert(0, str(SRC))
from comun import *
from docgen import parse
from paginas import inicio, servicios, catalogo, demos, herramientas, formularios, empresa, recursos

CFG_LOCAL = {
    'base_url': 'https://' + EMP['dominio_provisional'], 'titular': EMP['titular'], 'nif': EMP['nif'], 'domicilio': EMP['domicilio'],
    'email': EMP['email'], 'telefono': EMP['telefono'], 'registro': '', 'encargados': '', 'revisado': False, 'produccion': False,
    'formularios': {'modo': 'local', 'endpoint': ''}, 'estado': EMP['estado'],
}


def leer_json(p, quien):
    if not p.is_file():
        raise SystemExit(f'ERROR: falta {p.relative_to(ROOT) if p.is_relative_to(ROOT) else p} ({quien}). No se construye la web incompleta.')
    return json.loads(p.read_text(encoding='utf-8'))


def cargar(borrador):
    datos = Path(os.environ.get('NV_DATOS', ROOT / '05_CATALOGO_AUTOMATIZACIONES/datos'))
    cat = leer_json(datos / 'catalogo.json', 'catálogo')
    sectores = {s['slug']: s for s in leer_json(datos / 'sectores.json', 'sectores')['sectores']}
    autos = cat['automatizaciones']
    ids = {a['id'] for a in autos}
    errores = []
    if len({a['slug'] for a in autos}) != len(autos):
        errores.append('slugs de automatización repetidos')
    for a in autos:
        errores += [f'{a["id"]}: sector desconocido {s}' for s in a['sectores'] if s != 'todos' and s not in sectores]
    for s in sectores.values():
        errores += [f'sector {s["slug"]}: automatización desconocida {i}' for i in s['automatizaciones'] if i not in ids]
    if errores:
        raise SystemExit('ERROR en los datos:\n  ' + '\n  '.join(errores[:30]))

    res = Path(os.environ.get('NV_RESUMEN', ROOT / '06_LABORATORIO/resumen.json'))
    if res.is_file():
        lab = {d['slug']: d for d in json.loads(res.read_text(encoding='utf-8'))['demos']}
        faltan = [s for s in demos.FALLBACK if s not in lab]
        if faltan and not borrador:
            raise SystemExit('ERROR: resumen.json no incluye: ' + ', '.join(faltan))
    elif borrador:
        print('AVISO: sin resumen.json; demos sin capturas (--borrador)')
        lab = {}
    else:
        leer_json(res, 'laboratorio')
    demos_slug = {s: lab.get(s, {'slug': s, 'nombre': n}) for s, n in demos.FALLBACK.items()}

    arts = {}
    for f in sorted((ROOT / '03_WEB/contenido/recursos').glob('*.md')):
        m, b = parse(f)
        faltan = [k for k in ('titulo', 'slug', 'descripcion', 'categoria', 'fecha') if not m.get(k)]
        if faltan or m['slug'] != f.stem:
            raise SystemExit(f'ERROR: cabecera incorrecta en {f.name}: {faltan or "slug distinto del nombre"}')
        arts[m['slug']] = (m, b)
    if not arts:
        raise SystemExit('ERROR: no hay artículos en 03_WEB/contenido/recursos/')

    autos_dep = {}
    for a in sorted(autos, key=lambda a: -indice_noda(a['indice'])):
        autos_dep.setdefault(a['departamento'], []).append(a)
    return {'cat': cat, 'sectores': sectores, 'demos_slug': demos_slug, 'articulos': arts, 'autos_dep': autos_dep,
            'deps': {d['id']: d for d in cat['departamentos']}, 'servicios': servicios.SERVICIOS}


def aplicar_seo(pags):
    """Títulos y descripciones objetivo de 04_SEO/datos/keywords.json (la palabra de mayor prioridad por URL)."""
    f = ROOT / '04_SEO/datos/keywords.json'
    if not f.is_file():
        return
    mejor = {}
    for k in json.loads(f.read_text(encoding='utf-8'))['palabras_clave']:
        if k['url'] not in mejor or k['prioridad'] < mejor[k['url']]['prioridad']:
            mejor[k['url']] = k
    titulos = {p.title for p in pags}
    descs = {p.desc for p in pags}
    for p in pags:
        k = mejor.get(p.url)
        if not k or p.url.startswith('/recursos/'):
            continue
        t = k.get('titulo_seo', '')
        if t:
            largo = t if 'Nodavecta' in t else f'{t} | Nodavecta'
            t = largo if len(largo) <= 60 else t
            if len(t) <= 60 and t not in titulos:
                p.title = t
                titulos.add(t)
        d = k.get('metadescripcion', '')
        if 50 <= len(d) <= 160 and d not in descs:
            p.desc = d
            descs.add(d)


def fuentes(dest):
    """Subconjunto latino en WOFF2 a partir de las fuentes OFL del proyecto."""
    from fontTools.ttLib import TTFont
    from fontTools.subset import Subsetter, Options
    cache = SRC / '.cache-fuentes'
    cache.mkdir(exist_ok=True)
    rangos = [(0x20, 0x7E), (0xA0, 0xFF), (0x131, 0x131), (0x152, 0x153), (0x2013, 0x2014), (0x2018, 0x201E), (0x2022, 0x2026), (0x2032, 0x2033),
              (0x2039, 0x203A), (0x20AC, 0x20AC), (0x2122, 0x2122), (0x2190, 0x2194), (0x2212, 0x2212), (0x2264, 0x2265)]
    uni = [c for a, b in rangos for c in range(a, b + 1)]
    for origen, nombre in [('Inter-Regular.otf', 'inter-400'), ('Inter-SemiBold.otf', 'inter-600'), ('InterDisplay-Bold.otf', 'interdisplay-700'), ('JetBrainsMono-Regular.ttf', 'jbm-400')]:
        c = cache / f'{nombre}.woff2'
        if not c.exists():
            f = TTFont(ROOT / '_sistema/fuentes' / origen)
            o = Options()
            o.flavor = 'woff2'
            o.layout_features = ['kern', 'liga', 'calt', 'tnum', 'case', 'ccmp', 'locl', 'mark', 'mkmk']
            o.desubroutinize = True
            s = Subsetter(o)
            s.populate(unicodes=uni)
            s.subset(f)
            f.flavor = 'woff2'
            f.save(c)
        shutil.copy(c, dest / c.name)
    shutil.copy(ROOT / '02_IDENTIDAD_CORPORATIVA/fuentes/LICENCIA-Inter.txt', dest / 'LICENCIA-Inter.txt')
    for f in (SRC / 'estatico/fuentes-web').iterdir():  # tipografías de la web (OFL)
        shutil.copy(f, dest / f.name)


def construir(cfg, salida, borrador=False):
    ctx = cargar(borrador)
    ctx['cfg'] = cfg
    tmp = salida.with_name(salida.name + '.tmp')
    shutil.rmtree(tmp, ignore_errors=True)
    for d in ('assets/css', 'assets/js', 'assets/fonts', 'assets/img', 'assets/media'):
        (tmp / d).mkdir(parents=True)
    ctx['salida'] = tmp

    def copiar_media(p):
        h = hashlib.sha1(p.read_bytes()).hexdigest()[:8]
        if p.suffix.lower() == '.png':
            from PIL import Image
            destino = tmp / 'assets/media' / f'{p.stem}-{h}.webp'
            if not destino.exists():
                im = Image.open(p).convert('RGB')
                if im.width > 1600:
                    im = im.resize((1600, round(im.height * 1600 / im.width)), Image.LANCZOS)
                if im.height > 16000:
                    im = im.crop((0, 0, im.width, 16000))
                im.save(destino, 'WEBP', quality=84, method=4)
        else:
            destino = tmp / 'assets/media' / f'{p.stem}-{h}{p.suffix.lower()}'
            shutil.copy(p, destino)
        return '/assets/media/' + destino.name
    ctx['copiar_media'] = copiar_media

    shutil.copy(SRC / 'estatico/estilos.css', tmp / 'assets/css/estilos.css')
    for js in (SRC / 'estatico').glob('*.js'):
        shutil.copy(js, tmp / 'assets/js' / js.name)
    fuentes(tmp / 'assets/fonts')
    ident = ROOT / '02_IDENTIDAD_CORPORATIVA'
    for origen, destino in [('favicon/favicon.svg', 'assets/img/favicon.svg'), ('favicon/favicon-180.png', 'assets/img/favicon-180.png'),
                            ('favicon/favicon-512.png', 'assets/img/favicon-512.png'), ('favicon/favicon.ico', 'favicon.ico'), ('redes/social-og.png', 'assets/img/social-og.png')]:
        shutil.copy(ident / origen, tmp / destino)

    pags = []
    for mod in (inicio, servicios, catalogo, demos, herramientas, formularios, empresa, recursos):
        pags += mod.paginas(ctx)
    aplicar_seo(pags)
    vistos = {p.title for p in pags if p.url.startswith('/recursos/')}
    for p in pags:
        if p.url.startswith('/sectores/') and p.title in vistos:
            p.title = titulo(p.crumbs[-1][0] + ': qué automatizar')
    urls = [p.url for p in pags]
    if len(set(urls)) != len(urls):
        raise SystemExit('ERROR: URL repetidas: ' + ', '.join(sorted({u for u in urls if urls.count(u) > 1})))
    for p in pags:
        f = tmp / (p.url.lstrip('/') + ('index.html' if p.url.endswith('/') else ''))
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(render(p, cfg), encoding='utf-8')

    base = cfg['base_url'].rstrip('/')
    hoy = '2026-12-28'
    (tmp / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                     ''.join(f'<url><loc>{base}{p.url}</loc><lastmod>{hoy}</lastmod></url>\n' for p in pags if p.sitemap) + '</urlset>\n', encoding='utf-8')
    (tmp / 'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {base}/sitemap.xml\n', encoding='utf-8')
    extra = ''
    if cfg['formularios']['modo'] == 'endpoint':
        from urllib.parse import urlsplit
        u = urlsplit(cfg['formularios']['endpoint'])
        extra = f' {u.scheme}://{u.netloc}'
    noindex = '' if cfg.get('produccion') else '  X-Robots-Tag: noindex\n'
    (tmp / '_headers').write_text(
        '/*\n  Content-Security-Policy: default-src \'none\'; script-src \'self\'; style-src \'self\'; img-src \'self\' data:; font-src \'self\'; media-src \'self\'; '
        f'connect-src \'self\'{extra}; form-action \'self\'{extra}; base-uri \'none\'; frame-ancestors \'none\'; manifest-src \'self\'\n'
        '  X-Content-Type-Options: nosniff\n  Referrer-Policy: strict-origin-when-cross-origin\n  X-Frame-Options: DENY\n'
        '  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=()\n  Cross-Origin-Opener-Policy: same-origin\n'
        '  Strict-Transport-Security: max-age=31536000\n' + noindex +
        '/assets/fonts/*\n  Cache-Control: public, max-age=31536000, immutable\n/assets/media/*\n  Cache-Control: public, max-age=31536000, immutable\n'
        '/assets/css/*\n  Cache-Control: public, max-age=3600\n/assets/js/*\n  Cache-Control: public, max-age=3600\n', encoding='utf-8')
    viejas = [('/demo.html', '/demos/'), ('/precios.html', '/precios/'), ('/contacto.html', '/contacto/'), ('/servicios.html', '/servicios/'),
              ('/metodo.html', '/metodologia/'), ('/recursos.html', '/recursos/'), ('/aviso-legal.html', '/legal/aviso-legal/'), ('/privacidad.html', '/legal/privacidad/'),
              ('/guia-calcular-roi.html', '/recursos/calcular-roi-automatizacion/'), ('/guia-que-automatizar.html', '/recursos/que-automatizar-primero/'),
              ('/automatizacion-rpa.html', '/servicios/rpa/'), ('/automatizacion-informes-excel.html', '/recursos/automatizar-excel/')]
    (tmp / '_redirects').write_text(''.join(f'{a} {b} 301\n' for a, b in viejas), encoding='utf-8')

    shutil.rmtree(salida, ignore_errors=True)
    tmp.rename(salida)
    print(f'{len(pags)} páginas -> {salida}')
    return pags


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--config')
    ap.add_argument('--salida', default=str(SRC.parent / 'publicar'))
    ap.add_argument('--borrador', action='store_true')
    a = ap.parse_args()
    cfg = dict(CFG_LOCAL)
    if a.config:
        cfg.update(json.loads(Path(a.config).read_text(encoding='utf-8')))
    construir(cfg, Path(a.salida).resolve(), a.borrador)
