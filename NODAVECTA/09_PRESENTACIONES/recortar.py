#!/usr/bin/env python3
"""Recorta las capturas reales del laboratorio para que se lean proyectadas (img/).
Solo recorta y junta columnas o filas: no modifica el contenido. Uso: python3 09_PRESENTACIONES/recortar.py"""
from pathlib import Path
from PIL import Image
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
 '04-informes-excel':(150,880,1390),'05-duplicados':(145,495,1390),'06-incidencias':(145,495,1390),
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

def main():
    (AQUI/'img').mkdir(exist_ok=True)
    for slug, (ys, xs) in RES.items():
        componer(Image.open(ORIGEN/f'{slug}_2-resultado.png').convert('RGB'), ys, xs).save(AQUI/'img'/f'{slug}-res.png', optimize=True)
    for slug, (y0, y1, x1) in EXC.items():
        componer(Image.open(ORIGEN/f'{slug}_3-excepciones.png').convert('RGB'), [(y0, y1)], [(30, x1)]).save(AQUI/'img'/f'{slug}-exc.png', optimize=True)

if __name__ == '__main__':
    main()
