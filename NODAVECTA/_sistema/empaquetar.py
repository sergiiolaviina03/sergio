"""Crea los ZIP en _paquetes/ (no se versionan). Nunca incluye bases de datos reales."""
import zipfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]; OUT = R/'_paquetes'; OUT.mkdir(exist_ok=True)
NO = ('_paquetes', '__pycache__', 'node_modules', 'publicar.tmp')
def ok(p):
    r = p.relative_to(R).as_posix()
    return p.is_file() and not any(x in p.parts for x in NO) and not r.startswith('12_OPERACIONES/sistema/datos/') and p.suffix != '.pyc'
def pack(name, roots, base=R):
    with zipfile.ZipFile(OUT/f'{name}.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for root in roots:
            for p in sorted((R/root).rglob('*') if (R/root).is_dir() else [R/root]):
                if ok(p): z.write(p, ('Nodavecta/' if base == R else '') + p.relative_to(base).as_posix())
    print(f'{name}.zip  {(OUT/f"{name}.zip").stat().st_size/1e6:.1f} MB')
pack('Nodavecta-empresa-completa', ['.'])
pack('Nodavecta-web', ['03_WEB/publicar'], R/'03_WEB/publicar')
pack('Nodavecta-comercial', ['08_DOCUMENTACION_COMERCIAL','09_PRESENTACIONES','13_VENTAS','05_CATALOGO_AUTOMATIZACIONES'])
pack('Nodavecta-tecnica', ['10_DOCUMENTACION_TECNICA','11_PLANTILLAS_CLIENTES','12_OPERACIONES','15_LEGAL_Y_SEGURIDAD'])
pack('Nodavecta-laboratorio', ['06_LABORATORIO','07_CAPTURAS_REALES/laboratorio','_sistema/fuentes','_sistema/datos','02_IDENTIDAD_CORPORATIVA/logo'])
pack('Nodavecta-identidad', ['02_IDENTIDAD_CORPORATIVA'])
pack('Nodavecta-kit-lanzamiento', ['16_LANZAMIENTO','00_EMPIEZA_AQUI','PENDING_EXTERNAL_ACTIONS.md','13_VENTAS/plan-de-accion-comercial.pdf','04_SEO','03_WEB/configurar.py'])
