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

def main():
    errores = []; n_slides = 0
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
                elif sh.has_text_frame and sh.text_frame.text.strip() and sh.width:
                    tf = sh.text_frame
                    a, x = alto(tf, (sh.width - tf.margin_left - tf.margin_right) / 12700 - (6 if sh.shape_type == 1 else 1))
                    if a > sh.height / 12700 * 1.04 + 2 or x: errores.append(f'{w}: no cabe ({a:.0f}>{sh.height/12700:.0f} pt{", palabra" if x else ""}) «{tf.text[:50]}»')
    print('\n'.join(errores) or 'Sin incidencias'); print(n_slides, 'diapositivas;', len(errores), 'incidencias')
    return 1 if errores else 0

if __name__ == '__main__':
    sys.exit(main())
