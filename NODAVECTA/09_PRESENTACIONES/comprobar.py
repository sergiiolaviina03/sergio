#!/usr/bin/env python3
"""Comprueba límites del generador, notas, imágenes y textos que no caben (medidos con las fuentes reales).
Uso: python3 09_PRESENTACIONES/comprobar.py"""
import json, sys
from pathlib import Path
from PIL import ImageFont
from pptx import Presentation
AQUI = Path(__file__).resolve().parent
FD = '/usr/share/fonts/opentype/inter/'
JB = '/usr/share/fonts/truetype/jetbrains-mono/'
def fuente(nombre, size, bold):
    if nombre == 'JetBrains Mono': f = JB + ('JetBrainsMono-Bold.ttf' if bold else 'JetBrainsMono-Regular.ttf')
    else: f = FD + ('InterDisplay' if nombre == 'Inter Display' else 'Inter') + ('-Bold.otf' if bold else '-Regular.otf')
    return ImageFont.truetype(f, int(size * 20))          # 20 unidades por punto

def lineas(texto, f, ancho):
    n, ancha = 0, False
    for par in texto.split('\n'):
        cur = ''; n += 1
        for w in par.split(' '):
            t = (cur + ' ' + w).strip()
            if f.getlength(t) <= ancho: cur = t; continue
            if cur: n += 1
            cur = w; ancha |= f.getlength(w) > ancho
    return n, ancha

def alto(tf, ancho_pt):
    total, ancha = 0, False
    for p in tf.paragraphs:
        if not p.runs: continue
        r = p.runs[0].font; size = r.size.pt
        n, a = lineas(p.text, fuente(r.name, size, r.bold), ancho_pt * 20)
        total += n * size * 1.21 * (p.line_spacing or 1); ancha |= a
    return total, ancha

MINIMO, PX_CAPTURA = 13, 26

def lum(c):
    v = [int(str(c)[i:i+2], 16)/255 for i in (0, 2, 4)]
    v = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in v]
    return .2126*v[0] + .7152*v[1] + .0722*v[2]
def contraste(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True); return (hi+.05)/(lo+.05)

def color(fill):
    return fill.fore_color.rgb if fill.type == 1 else None

def bajo_contraste(sl):
    """Cada texto contra el relleno que tiene debajo (propio, de la forma que lo contiene o del fondo)."""
    fondo = sl.background.fill.fore_color.rgb; formas = list(sl.shapes); malos = []
    def mira(tf, bg):
        for p in tf.paragraphs:
            for r in p.runs:
                grande = r.font.size.pt >= 18 or (r.font.size.pt >= 14 and r.font.bold)
                k = contraste(r.font.color.rgb, bg)
                if k < (3 if grande else 4.5): malos.append(f'{k:.2f}:1 «{r.text[:30]}»')
    for i, sh in enumerate(formas):
        if sh.has_table:
            for row in sh.table.rows:
                for c in row.cells: mira(c.text_frame, color(c.fill) or fondo)
        elif sh.has_text_frame and sh.text_frame.text.strip():
            bg = color(sh.fill) if sh.shape_type == 1 else None
            if bg is None:
                cx, cy = sh.left + min(sh.width, 200000)//2, sh.top + sh.height//2
                for o in formas[:i]:
                    if o.shape_type == 1 and o.left <= cx <= o.left+o.width and o.top <= cy <= o.top+o.height and color(o.fill) is not None: bg = color(o.fill)
            mira(sh.text_frame, bg if bg is not None else fondo)
    return malos

def sectores_distintos():
    """Cada sector debe tener su propio diagrama y títulos."""
    vistos, errores = {}, []
    for spec in sorted((AQUI/'fuentes').glob('sector-*.json')):
        for s in json.loads(spec.read_text(encoding='utf-8'))['slides']:
            if s['tipo'] in ('hub', 'linea', 'embudo', 'ciclo', 'calendario', 'carriles'):
                clave = json.dumps({k: v for k, v in s.items() if k not in ('notas', 'kicker')}, sort_keys=True)
                if clave in vistos: errores.append(f'{spec.stem}: diagrama idéntico al de {vistos[clave]}')
                vistos[clave] = spec.stem
    if len(vistos) < 25: errores.append(f'solo {len(vistos)} diagramas sectoriales distintos')
    return errores

def main():
    errores = []; n_slides = 0; capturas = []
    for spec in sorted((AQUI/'fuentes').glob('*.json')):
        d = json.loads(spec.read_text(encoding='utf-8'))
        for i, s in enumerate(d['slides'], 1):
            w = f'{spec.stem} #{i}'
            if not s.get('notas'): errores.append(f'{w}: sin notas')
            if len(s.get('titulo', '')) > 60 and s['tipo'] != 'frase': errores.append(f"{w}: título {len(s['titulo'])} > 60")
            for p in s.get('puntos', []):
                if isinstance(p, dict) and (len(p['t']) > 28 or len(p['d']) > 130): errores.append(f"{w}: punto fuera de límite «{p['t']}» {len(p['t'])}/{len(p['d'])}")
            for k, lo, hi in (('pasos', 3, 6), ('puntos', 2, 4), ('cifras', 2, 4)):
                if (s['tipo'], k) in (('flujo', 'pasos'), ('puntos', 'puntos'), ('cifras', 'cifras')) and not lo <= len(s[k]) <= hi: errores.append(f'{w}: {k} fuera de rango')
            if s['tipo'] == 'tabla' and (len(s['filas']) > 7 or len(s['filas'][0]) > 5): errores.append(f'{w}: tabla grande')
            if s['tipo'] == 'imagen' and not (spec.parent/s['imagen']).exists(): errores.append(f'{w}: falta imagen')
        deck = AQUI/f'{spec.stem}.pptx'
        if not deck.exists() or not deck.with_suffix('.pdf').exists(): errores.append(f'{spec.stem}: falta PPTX o PDF'); continue
        for i, sl in enumerate(Presentation(deck).slides, 1):
            n_slides += 1; w = f'{spec.stem} #{i}'
            errores += [f'{w}: contraste {m}' for m in bajo_contraste(sl)]
            for sh in sl.shapes:
                if sh.has_table:
                    t = sh.table; h = 0
                    for row in t.rows:
                        hs = []
                        for j, c in enumerate(row.cells):
                            a, x = alto(c.text_frame, t.columns[j].width / 12700 - 17.3); hs.append(a + 7.2)
                            if x: errores.append(f'{w}: palabra más ancha que la celda')
                        h += max(row.height / 12700, max(hs))
                    tope = 6.45 * 72 if len(t.columns) > 1 else 6.45 * 72
                    if sh.top / 12700 + h > tope: errores.append(f'{w}: tabla baja hasta {(sh.top/12700+h)/72:.2f} in')
                if sh.has_table:
                    for row in sh.table.rows:
                        for c in row.cells:
                            for p in c.text_frame.paragraphs:
                                for r in p.runs:
                                    if r.font.size.pt < MINIMO: errores.append(f'{w}: letra de {r.font.size.pt:.0f} pt en tabla')
                if sh.shape_type == 13 and sh.width / 914400 > 3.5 and sh.image.size[0] != 1024:  # capturas: cuerpo proyectado
                    pt = PX_CAPTURA * sh.width / 12700 / sh.image.size[0]; capturas.append(pt)
                    if pt < 12: errores.append(f'{w}: captura con texto a {pt:.1f} pt')
                if sh.has_text_frame and sh.text_frame.text.strip():
                    for p in sh.text_frame.paragraphs:
                        for r in p.runs:
                            if r.font.size.pt < MINIMO: errores.append(f'{w}: letra de {r.font.size.pt:.0f} pt')
                if not sh.has_table and sh.has_text_frame and sh.text_frame.text.strip() and sh.width:
                    tf = sh.text_frame
                    a, x = alto(tf, (sh.width - tf.margin_left - tf.margin_right) / 12700 - (6 if sh.shape_type == 1 else 1))
                    if a > sh.height / 12700 * 1.04 + 2 or x: errores.append(f'{w}: no cabe ({a:.0f}>{sh.height/12700:.0f} pt{", palabra" if x else ""}) «{tf.text[:50]}»')
    errores += sectores_distintos()
    print('\n'.join(errores) or 'Sin incidencias'); print(f'Capturas: {len(capturas)}, texto proyectado entre {min(capturas):.1f} y {max(capturas):.1f} pt')
    print(n_slides, 'diapositivas;', len(errores), 'incidencias')
    return 1 if errores else 0

if __name__ == '__main__':
    sys.exit(main())
