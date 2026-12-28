#!/usr/bin/env python3
"""Verifica la web generada: URLs del contrato, enlaces y anclas, metadatos únicos, un H1, JSON-LD, CSP (sin estilos ni scripts en línea) y sin terceros."""
import json, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urldefrag, urlsplit

WEB = Path(__file__).resolve().parents[1]
ROOT = WEB.parent
PUB = Path(sys.argv[1]) if len(sys.argv) > 1 else WEB / 'publicar'


class P(HTMLParser):
    def __init__(s):
        super().__init__()
        s.links, s.ids, s.meta, s.h1, s.title, s.ld, s.errs, s._in = [], [], {}, 0, '', [], [], None

    def handle_starttag(s, t, a):
        a = dict(a)
        if 'id' in a: s.ids.append(a['id'])
        if t == 'h1': s.h1 += 1
        if t == 'meta' and a.get('name') == 'description': s.meta['desc'] = a['content']
        if t == 'link' and a.get('rel') == 'canonical': s.meta['canon'] = a['href']
        if t == 'title' and not s.title: s._in = 'title'
        if t == 'script':
            if a.get('type') == 'application/ld+json': s._in = 'ld'
            elif not a.get('src') and a.get('type') != 'application/json': s.errs.append('script en línea')
        if 'style' in a or t == 'style': s.errs.append(f'estilo en línea en <{t}>')
        if t == 'img' and 'alt' not in a: s.errs.append('img sin alt')
        for k in ('href', 'src', 'poster', 'action'):
            if k in a and not (t == 'link' and a.get('rel') == 'canonical'):
                if k in ('src', 'poster') or t == 'link':
                    if re.match(r'(https?:)?//', a[k]): s.errs.append(f'recurso de terceros: {a[k]}')
                s.links.append(a[k])

    def handle_data(s, d):
        if s._in == 'title': s.title += d
        if s._in == 'ld': s.ld.append(d)

    def handle_endtag(s, t):
        s._in = None


def urls_contrato():
    txt = (ROOT / '_sistema/CONTRATO.md').read_text(encoding='utf-8')
    bloque = txt.split('## URLs de la web')[1].split('## Departamentos')[0]
    urls = []
    for tok in re.findall(r'(?<![\w}])/[\w\-./]*(?:\{[^}]*\}/?)?', bloque):
        m = re.match(r'(.*/)\{([^}]*)\}/?$', tok)
        if m and ',' in m.group(2):
            urls += [f'{m.group(1)}{x}/' for x in m.group(2).split(',')]
        elif not m:
            urls.append(tok)
    deps = txt.split('## Departamentos (id)')[1].split('##')[0]
    secs = txt.split('## Sectores (slug)')[1].split('##')[0]
    demos = txt.split('## Demostraciones (NN-slug)')[1].split('##')[0]
    slugs = txt.split('Slugs (40):')[1]
    split = lambda s: [x for x in re.split(r'[,\s]+', s) if re.fullmatch(r'[a-z0-9\-]+', x) and len(x) > 1]
    urls += [f'/departamentos/{x}/' for x in split(deps)] + [f'/sectores/{x}/' for x in split(secs)] + [f'/demos/{x}/' for x in split(demos)]
    arts = [x for x in split(re.sub(r'^[AB] \([^)]*\):', '', slugs, flags=re.M)) if '-' in x]
    urls += [f'/recursos/{x}/' for x in arts]
    return sorted(set(urls))


def main():
    paginas = {}
    for f in PUB.rglob('*.html'):
        p = P(); p.feed(f.read_text(encoding='utf-8'))
        paginas[f.relative_to(PUB).as_posix()] = p
    errores, enlaces = [], 0
    for url in urls_contrato():
        rel = url.lstrip('/') + ('index.html' if url.endswith('/') else '')
        if rel not in paginas: errores.append(f'falta URL del contrato {url}')
    titulos, descs = {}, {}
    for rel, p in paginas.items():
        errores += [f'{rel}: {x}' for x in set(p.errs)]
        if p.h1 != 1: errores.append(f'{rel}: {p.h1} H1')
        t, d = p.title, p.meta.get('desc', '')
        if not 10 <= len(t) <= 60: errores.append(f'{rel}: título de {len(t)} caracteres: {t}')
        if not 40 <= len(d) <= 160: errores.append(f'{rel}: descripción de {len(d)} caracteres')
        titulos.setdefault(t, []).append(rel); descs.setdefault(d, []).append(rel)
        if 'canon' not in p.meta: errores.append(f'{rel}: sin canonical')
        dup = {i for i in p.ids if p.ids.count(i) > 1}
        if dup: errores.append(f'{rel}: ids repetidos {dup}')
        for ld in p.ld:
            try: json.loads(ld)
            except ValueError as ex: errores.append(f'{rel}: JSON-LD inválido {ex}')
        for l in p.links:
            if re.match(r'(https?:|mailto:|tel:|data:|blob:)', l): continue
            enlaces += 1
            u, frag = urldefrag(l)
            path = urlsplit(u).path
            if path:
                base = PUB if path.startswith('/') else (PUB / rel).parent
                dest = (base / path.lstrip('/')).resolve()
                if path.endswith('/'): dest /= 'index.html'
                if not dest.is_file(): errores.append(f'{rel}: enlace roto {l}'); continue
            else:
                dest = (PUB / rel).resolve()
            if frag and dest.suffix == '.html':
                otra = paginas.get(dest.relative_to(PUB.resolve()).as_posix())
                if otra and frag not in otra.ids: errores.append(f'{rel}: ancla inexistente {l}')
    for k, v in list(titulos.items()) + list(descs.items()):
        if len(v) > 1: errores.append(f'metadato repetido en {v[:4]}: {k[:70]}')
    sm = re.findall(r'<loc>https?://[^/]+([^<]*)</loc>', (PUB / 'sitemap.xml').read_text())
    for u in sm:
        if not (PUB / u.lstrip('/') / 'index.html').is_file(): errores.append(f'sitemap: {u} no existe')
    # caso que compensa, calculado a mano: 1.200×6 min = 120 h; 1.200×(0,5+10 %×6) min = 22 h; 1.260 − (290+90) = 880 €/mes; (550+5.200)/880 = 6,5 meses; 880×12 − 5.750 = 4.810 €
    casos = (PUB / 'casos/index.html').read_text(encoding='utf-8')
    errores += [f'casos: falta «{x}»' for x in ('120 → 22 h', '880 €', '5.750 €', '6,5 meses', '4.810 €', 'Simulado · caso ficticio') if x not in casos]
    resp = json.loads((ROOT / '_sistema/datos/negocio.json').read_text(encoding='utf-8'))['empresa']['responsable']
    errores += [f'{r}: no aparece la persona responsable' for r in ('index.html', 'nosotros/index.html', 'contacto/index.html') if resp not in (PUB / r).read_text(encoding='utf-8')]
    errores += [f'{r}: metadato cortado con puntos suspensivos' for r, p in paginas.items() if '…' in p.title + p.meta.get('desc', '')]
    print(f'{len(paginas)} páginas, {enlaces} enlaces internos, {len(urls_contrato())} URLs del contrato, {len(sm)} en sitemap, {len(errores)} errores')
    for x in errores[:60]: print('  -', x)
    sys.exit(1 if errores else 0)


main()
