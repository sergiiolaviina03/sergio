"""Artículos de 03_WEB/contenido/recursos/*.md."""
from comun import *
from urllib.parse import parse_qsl, urlsplit
from docgen import spans

CATS = {'guia': 'Guía', 'tutorial': 'Tutorial', 'comparativa': 'Comparativa', 'sector': 'Sector', 'seguridad': 'Seguridad', 'negocio': 'Negocio'}
CALL = {'NOTA': 'Nota', 'AVISO': 'Atención', 'EJEMPLO': 'Ejemplo', 'CTA': 'Siguiente paso', 'LEGAL': 'Requiere revisión jurídica profesional'}


def enlace_suelto(m):
    u = m.group(0)
    partes = urlsplit(html.unescape(u))
    doc = dict(parse_qsl(partes.query)).get('id') or partes.path.rstrip('/').rsplit('/', 1)[-1]
    etiqueta = partes.netloc.removeprefix('www.') + (f' · {corta(doc, 40)}' if doc else '')
    return f'<a href="{u}" rel="noopener">{html.escape(etiqueta)}</a>'


def inline(t):
    out = []
    for k, v, u in spans(t):
        if k == 'a':
            ext = ' rel="noopener"' if u.startswith('http') else ''
            out.append(f'<a href="{e(u)}"{ext}>{e(v)}</a>')
        else:
            txt = html.escape(v, quote=False)
            if k == 't':  # enlaces sueltos en texto
                txt = re.sub(r'https?://[^\s<)]+[^\s<).,;]', enlace_suelto, txt)
            out.append({'b': '<strong>{}</strong>', 'i': '<em>{}</em>', 'c': '<code>{}</code>', 't': '{}'}[k].format(txt))
    return ''.join(out)


def a_html(blocks, origen):
    out, toc, usados = [], [], set()
    for t, d in blocks:
        if t == 'h':
            lv, tx = max(2, d[0]), d[1]
            i = base = pid(tx)
            n = 2
            while i in usados:
                i, n = f'{base}-{n}', n + 1
            usados.add(i)
            if lv == 2:
                toc.append((i, re.sub(r'[*`]|\[([^\]]+)\]\([^)]+\)', r'\1', tx)))
            out.append(f'<h{lv} id="{i}">{inline(tx)}</h{lv}>')
        elif t == 'p':
            out.append(f'<p>{inline(d)}</p>')
        elif t in ('ul', 'ol'):
            s, depth = f'<{t}>', 0
            for n, (lvl, x) in enumerate(d):
                if lvl > depth and n:
                    s = s[:-5] + f'<{t}>' * (lvl - depth)
                    depth = lvl
                while depth > lvl:
                    s += f'</{t}></li>'
                    depth -= 1
                s += f'<li>{inline(x)}</li>'
            while depth:
                s += f'</{t}></li>'
                depth -= 1
            out.append(s + f'</{t}>')
        elif t == 'tabla':
            head, *rows = d
            out.append('<div class="tabla" tabindex="0"><table><thead><tr>' + ''.join(f'<th scope="col">{inline(c)}</th>' for c in head) + '</tr></thead><tbody>' +
                       ''.join('<tr>' + ''.join(f'<td>{inline(c)}</td>' for c in r) + '</tr>' for r in rows) + '</tbody></table></div>')
        elif t == 'flujo':
            pasos = [{'tipo': l.split(':', 1)[0].strip(), 'texto': l.split(':', 1)[1].strip()} for l in d if ':' in l]
            out.append(flujo_html(pasos))
        elif t == 'codigo':
            out.append('<pre tabindex="0"><code>' + html.escape('\n'.join(d)) + '</code></pre>')
        elif t == 'callout':
            k, ls = d
            out.append(f'<div class="callout {k.lower()}"><b>{CALL.get(k, "Nota")}</b>' + ''.join(f'<p>{inline(x)}</p>' for x in ls) + '</div>')
        elif t == 'img':
            raise SystemExit(f'{origen}: las imágenes en recursos no están soportadas')
    return ''.join(out), toc


def fecha_es(f):
    meses = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
    y, m, d = f.split('-')
    return f'{int(d)} de {meses[int(m) - 1]} de {y}'


def autor_html(m):
    a = m.get('autor', '')
    if not a:
        return 'Publicado por Nodavecta<br>'
    return f'Por <a href="/nosotros/">{e(a)}</a><br>' if a == RESP else f'Por {e(a)}<br>'


def autor_ld(m):
    a = m.get('autor', '')
    if not a:
        return {'@type': 'Organization', 'name': 'Nodavecta', 'url': '{BASE}/'}
    return {'@type': 'Person', '@id': PERSONA_ID, 'name': a, 'url': '{BASE}/nosotros/'} if a == RESP else {'@type': 'Person', 'name': a}


def paginas(ctx):
    arts = ctx['articulos']
    out = []
    for slug, (m, blocks) in arts.items():
        url = f'/recursos/{slug}/'
        cuerpo, toc = a_html(blocks, slug)
        cat = CATS.get(m['categoria'], 'Artículo')
        rel = [r.strip() for r in m.get('relacionados', '').split(',') if r.strip() in arts]
        palabras = sum(len(json.dumps(d, ensure_ascii=False, default=str).split()) for _, d in blocks)
        toc_html = '<nav class="toc" aria-label="En este artículo"><details open><summary>En este artículo</summary><ol>' + ''.join(f'<li><a href="#{i}">{e(t)}</a></li>' for i, t in toc) + '</ol></details></nav>' if len(toc) > 2 else ''
        body = f'<article>{cabecera_pagina(cat + " · " + str(max(1, round(palabras / 220))) + " min de lectura", e(m["titulo"]), e(m["descripcion"]))}' + \
            seccion(f'<div class="art"><div class="art-side">{toc_html}<p class="art-meta">{autor_html(m)}Publicado el {fecha_es(m["fecha"])}</p></div><div class="prose">{cuerpo}</div></div>') + '</article>'
        if rel:
            body += seccion(tarjetas_enlace([(arts[r][0]['titulo'], f'/recursos/{r}/', arts[r][0]['descripcion'], CATS.get(arts[r][0]['categoria'], '')) for r in rel]), 'blanco', 'Sigue leyendo')
        body += cta()
        ld = [{'@type': 'Article', 'headline': m['titulo'], 'description': m['descripcion'], 'datePublished': m['fecha'], 'dateModified': m['fecha'], 'inLanguage': 'es-ES',
               'author': autor_ld(m), 'publisher': {'@type': 'Organization', 'name': 'Nodavecta', 'logo': {'@type': 'ImageObject', 'url': '{BASE}/assets/img/favicon-512.png'}},
               'image': '{BASE}/assets/img/social-og.png', 'mainEntityOfPage': '{BASE}' + url}]
        out.append(Page(url, titulo(m['titulo']), m['descripcion'], body, [('Recursos', '/recursos/'), (m['titulo'], url)], ld, og_type='article'))
    body = cabecera_pagina('Recursos', 'Para entenderlo antes de encargarlo.', f'{len(arts)} guías, tutoriales y comparativas escritas para decidir, no para rellenar.')
    for k, nombre in [('guia', 'Guías'), ('tutorial', 'Tutoriales'), ('comparativa', 'Comparativas'), ('seguridad', 'Seguridad y normativa'), ('negocio', 'Negocio'), ('sector', 'Por sector')]:
        items = [(m['titulo'], f'/recursos/{s}/', m['descripcion'], nombre) for s, (m, _) in arts.items() if m['categoria'] == k]
        if items:
            body += seccion(tarjetas_enlace(items), 'blanco' if k in ('tutorial', 'seguridad') else '', nombre, ident=k)
    out.append(Page('/recursos/', 'Recursos sobre automatización para pymes | Nodavecta', 'Guías, tutoriales y comparativas sobre automatización, IA, integraciones, RGPD y por dónde empezar en una pyme.', body + cta(), [('Recursos', '/recursos/')]))
    return out
