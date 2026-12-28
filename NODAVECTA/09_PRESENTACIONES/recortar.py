#!/usr/bin/env python3
"""Recorta las capturas reales del laboratorio para que se lean proyectadas (img/).
Solo recorta, selecciona y junta columnas o filas: no modifica el contenido de las celdas. Uso: python3 09_PRESENTACIONES/recortar.py"""
from pathlib import Path
from PIL import Image, ImageChops
AQUI = Path(__file__).resolve().parent
ORIGEN = AQUI.parent / '07_CAPTURAS_REALES/laboratorio'
# demo: (tramos verticales, tramos horizontales) de la captura «2-resultado»
RES = {
 '01-facturas': ([(495,1180)], [(45,450),(650,820),(900,1760)]),
 '02-correos': ([(500,1110)], [(680,1140),(1150,1430),(1470,1600),(1940,2180)]),
 '03-presupuestos': ([(500,925)], [(45,330),(510,880),(1130,1380),(1565,1920)]),
 '04-informes-excel': ([(500,860)], [(45,420),(815,1170),(1270,1870)]),
 '05-duplicados': ([(495,705)], [(40,145),(225,345),(400,560),(710,1400),(1900,2090)]),
 '06-incidencias': ([(500,1035)], [(40,180),(505,1300),(1345,1565),(1920,2210)]),
 '07-asistente-documental': ([(505,600),(605,727),(1255,1550)], [(45,400),(415,1400),(1405,1800)]),
 '08-crm': ([(500,830)], [(45,330),(400,720),(1480,1600),(1660,1850),(1920,2110)]),
 '09-conciliacion': ([(515,850)], [(45,150),(420,1160),(1170,1340),(1370,1560),(1640,1910)]),
 '10-tareas-admin': ([(500,1040)], [(45,420),(480,650),(660,1730)]),
 '11-formularios': ([(500,1240)], [(45,130),(395,660),(870,1050),(1180,1750)]),
 '12-informe-direccion': ([(500,925)], [(45,530),(1080,1260),(1470,1650),(1860,2030)]),
 '13-inventario': ([(870,1410)], [(45,175),(225,520),(610,715),(1040,1300),(1740,1840),(1870,2140)]),
 '14-aprobaciones': ([(500,1010)], [(50,200),(750,900),(975,1350),(1445,1620),(1675,2100)]),
 '15-agente': ([(1425,1490),(1622,1754),(1820,1886),(2018,2150)], [(45,220),(490,760),(980,1110),(1240,1800)]),
}
# captura «3-excepciones»: (y0, y1, x1)
EXC = {'01-facturas':(325,1030,1390),'02-correos':(140,860,1390),'03-presupuestos':(150,880,1390),
 '04-informes-excel':(150,9999,1390),'05-duplicados':(145,495,1390),'06-incidencias':(145,495,1390),
 '07-asistente-documental':(145,690,1600),'08-crm':(145,495,1390),'09-conciliacion':(150,690,1390),
 '10-tareas-admin':(150,490,1390),'11-formularios':(150,680,1390),'12-informe-direccion':(145,500,1700),
 '13-inventario':(145,825,1390),'14-aprobaciones':(145,690,1390),'15-agente':(510,1065,1390)}

def componer(im, ys, xs):
    xs = [(a, min(b, im.width)) for a, b in xs]; hueco = 24
    w = sum(b - a for a, b in xs) + hueco * (len(xs) + 1); h = sum(b - a for a, b in ys) + 24
    out = Image.new('RGB', (w, h), 'white'); y = 12
    for y0, y1 in ys:
        x = hueco
        for x0, x1 in xs:
            out.paste(im.crop((x0, y0, x1, y1)), (x, y)); x += x1 - x0 + hueco
        y += y1 - y0
    return out

# Filas de datos que se conservan (0 = primera) para que el texto se proyecte a 12 pt o más.
FILAS = {'01-facturas':[1,2,3,6,7,8], '02-correos':[0,1,2,3,7], '06-incidencias':[0,1,3,5,6],
         '10-tareas-admin':[0,1,3,5,6], '11-formularios':[0,2,3,4,5],
         '13-inventario':[0,1,2,3,6]}

def separadores(im):
    """Alturas de las líneas horizontales de la tabla o la lista capturada."""
    g = im.convert('L'); w, h = g.size; px = g.load()
    ys = [y for y in range(h) if sum(px[x, y] < 250 for x in range(0, w, 4)) > .6 * len(range(0, w, 4))]
    grupos = []
    for y in ys:
        if grupos and y - grupos[-1][1] <= 2: grupos[-1][1] = y
        else: grupos.append([y, y])
    return grupos

def filas(im, sel):
    s = separadores(im)
    if s and im.height - s[-1][1] > 30: s.append([im.height - 1, im.height - 1])  # última fila sin línea
    # la primera línea cierra la cabecera; cada fila termina en la línea siguiente
    bandas = [(0, s[0][1] + 1)] + [(s[i][1] + 1, s[i + 1][1] + 1) for i in sel if i + 1 < len(s)]
    out = Image.new('RGB', (im.width, sum(b - a for a, b in bandas) + 8), 'white'); y = 0
    for a, b in bandas:
        out.paste(im.crop((0, a, im.width, b)), (0, y)); y += b - a
    return out

def ajustar_exc(im, n=3):
    """Deja como mucho n excepciones y quita el blanco sobrante a la derecha."""
    s = separadores(im)
    if isinstance(n, list):  # excepciones concretas (1 = segunda)
        bandas = [(s[i - 1][1] + 1 if i else 0, s[i][1] + 1) for i in n if i < len(s)]
        out = Image.new('RGB', (im.width, sum(b - a for a, b in bandas)), 'white'); y = 0
        for a, b in bandas: out.paste(im.crop((0, a, im.width, b)), (0, y)); y += b - a
        im = out
    elif len(s) >= n: im = im.crop((0, 0, im.width, s[n - 1][0]))
    caja = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 8 else 0)
    # las líneas separadoras ocupan todo el ancho: se ignoran al medir el texto
    px = caja.load(); w, h = im.size; der = 0
    for y in range(h):
        xs = [x for x in range(w) if px[x, y]]
        if xs and len(xs) < .9 * (xs[-1] - xs[0] + 1): der = max(der, xs[-1])
    return im.crop((0, 0, min(w, der + 30), h))

def main():
    (AQUI/'img').mkdir(exist_ok=True)
    for slug, (ys, xs) in RES.items():
        im = componer(Image.open(ORIGEN/f'{slug}_2-resultado.png').convert('RGB'), ys, xs)
        if slug in FILAS: im = filas(im, FILAS[slug])
        im.save(AQUI/'img'/f'{slug}-res.png', optimize=True)
    for slug, (y0, y1, x1) in EXC.items():
        cap = Image.open(ORIGEN/f'{slug}_3-excepciones.png').convert('RGB')
        im = componer(cap, [(y0, min(y1, cap.height))], [(30, x1)])
        ajustar_exc(im, {'07-asistente-documental': 2, '04-informes-excel': [2, 3]}.get(slug, 3)).save(AQUI/'img'/f'{slug}-exc.png', optimize=True)

if __name__ == '__main__':
    main()
