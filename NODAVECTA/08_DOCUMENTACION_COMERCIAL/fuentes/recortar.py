"""Genera los recortes de capturas reales del laboratorio usados en las publicaciones.
Uso: python3 fuentes/recortar.py   (desde 08_DOCUMENTACION_COMERCIAL)"""
from pathlib import Path
from PIL import Image
base = Path(__file__).resolve().parents[2] / '07_CAPTURAS_REALES/laboratorio'
dest = Path(__file__).resolve().parents[1] / 'recortes'
dest.mkdir(exist_ok=True)
# nombre de salida: (captura, altura en píxeles que se conserva)
R = {
 'facturas-resultado': ('01-facturas_2-resultado', 1185),
 'correos-resultado': ('02-correos_2-resultado', 1150),
 'presupuestos-resultado': ('03-presupuestos_2-resultado', 950),
 'informes-resultado': ('04-informes-excel_2-resultado', 1335),
 'duplicados-resultado': ('05-duplicados_2-resultado', 1130),
 'incidencias-resultado': ('06-incidencias_2-resultado', 1040),
 'asistente-resultado': ('07-asistente-documental_2-resultado', 1550),
 'crm-resultado': ('08-crm_2-resultado', 1295),
 'conciliacion-resultado': ('09-conciliacion_2-resultado', 1280),
 'formularios-resultado': ('11-formularios_2-resultado', 1300),
 'inventario-resultado': ('13-inventario_2-resultado', 1460),
 'aprobaciones-resultado': ('14-aprobaciones_2-resultado', 995),
 'agente-resultado': ('15-agente_2-resultado', 1310),
 'agente-traza': ('15-agente_2-resultado', 2270),
}
for n, (src, h) in R.items():
    im = Image.open(base / f'{src}.png').convert('RGB')
    top = {'agente-traza': 1310, 'asistente-resultado': 440}.get(n, 0)
    im.crop((0, top, im.width, min(h, im.height))).save(dest / f'{n}.png', optimize=True)
