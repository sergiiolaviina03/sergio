"""PDF sencillos con reportlab (documentos sintéticos y salidas de las demos)."""
from pathlib import Path
from xml.sax.saxutils import escape
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

rl_config.invariant = 1  # PDF reproducibles: mismo contenido, mismos bytes
TINTA, COBALTO, LINEA = colors.HexColor('#0E1726'), colors.HexColor('#2440E6'), colors.HexColor('#DCD7CB')
_B = getSampleStyleSheet()
NORMAL = ParagraphStyle('n', parent=_B['Normal'], fontSize=9.5, leading=13, textColor=TINTA)
TITULO = ParagraphStyle('t', parent=_B['Title'], fontSize=17, leading=21, alignment=0, textColor=TINTA)
AVISO = ParagraphStyle('a', parent=NORMAL, fontSize=8, textColor=colors.HexColor('#B8420F'))

def p(t, estilo=NORMAL):
    return Paragraph(escape(str(t)).replace('\n', '<br/>'), estilo)

def tabla(filas, anchos=None):
    t = Table([[p(c) for c in f] for f in filas], colWidths=anchos, repeatRows=1)
    t.setStyle(TableStyle([('LINEBELOW', (0, 0), (-1, -1), .5, LINEA), ('LINEBELOW', (0, 0), (-1, 0), 1.2, COBALTO),
                           ('VALIGN', (0, 0), (-1, -1), 'TOP'), ('TOPPADDING', (0, 0), (-1, -1), 4)]))
    return t

def documento(ruta, elementos, aviso='EJEMPLO FICTICIO · datos sintéticos generados para la demostración'):
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(str(ruta), pagesize=A4, leftMargin=18*mm, rightMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm,
                            title=Path(ruta).stem, author='Laboratorio Nodavecta')
    doc.build(([p(aviso, AVISO), Spacer(1, 4*mm)] if aviso else []) + elementos)
    return ruta

def espacio(h=4):
    return Spacer(1, h*mm)
