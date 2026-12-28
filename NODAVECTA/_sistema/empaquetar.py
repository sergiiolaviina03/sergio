"""Crea los ZIP en _paquetes/ (no se versionan). Nunca incluye bases de datos, cargas de usuarios ni secretos.
Uso: python3 _sistema/empaquetar.py"""
import os, zipfile
from pathlib import Path
R = Path(__file__).resolve().parents[1]; OUT = R/'_paquetes'
NO_CARPETAS = {'_paquetes', '__pycache__', 'node_modules', 'publicar.tmp', '.trabajo', '.git', '.venv', 'venv', 'backups'}
NO_SUFIJOS = {'.pyc', '.db', '.db-journal', '.db-wal', '.db-shm', '.sqlite', '.sqlite3', '.tmp', '.pem', '.key', '.p12', '.pfx'}

def ok(p):
    rel = p.relative_to(R)
    if not p.is_file() or p.is_symlink() or NO_CARPETAS & set(rel.parts) or p.suffix.lower() in NO_SUFIJOS: return False
    if rel.name == '.env' or (rel.name.startswith('.env.') and rel.name != '.env.example'): return False
    return not rel.as_posix().startswith('12_OPERACIONES/sistema/datos/')

def pack(name, roots, base=R):
    destino = OUT/f'{name}.zip'; parcial = OUT/f'{name}.zip.tmp'; ficheros = {}
    for root in roots:
        origen = R/root
        if not origen.exists(): raise SystemExit(f'{name}: no existe {root}')
        for p in (origen.rglob('*') if origen.is_dir() else [origen]):
            if ok(p): ficheros[('Nodavecta/' if base == R else '') + p.relative_to(base).as_posix()] = p
    with zipfile.ZipFile(parcial, 'w', zipfile.ZIP_DEFLATED) as z:
        for arcname in sorted(ficheros): z.write(ficheros[arcname], arcname)
    with zipfile.ZipFile(parcial) as z:
        if z.testzip(): raise SystemExit(f'{name}: ZIP dañado')
    os.replace(parcial, destino)   # nunca queda un ZIP a medias
    print(f'{name}.zip  {destino.stat().st_size/1e6:.1f} MB  {len(ficheros)} ficheros')

def main():
    OUT.mkdir(exist_ok=True)
    comun = ['_sistema/datos', '_sistema/fuentes']
    pack('Nodavecta-empresa-completa', ['.'])
    pack('Nodavecta-web', ['03_WEB/publicar'], R/'03_WEB/publicar')
    pack('Nodavecta-comercial', ['08_DOCUMENTACION_COMERCIAL','09_PRESENTACIONES','13_VENTAS','05_CATALOGO_AUTOMATIZACIONES'])
    pack('Nodavecta-tecnica', ['10_DOCUMENTACION_TECNICA','11_PLANTILLAS_CLIENTES','12_OPERACIONES','15_LEGAL_Y_SEGURIDAD', *comun])
    pack('Nodavecta-laboratorio', ['06_LABORATORIO','07_CAPTURAS_REALES/laboratorio', *comun, '02_IDENTIDAD_CORPORATIVA/logo', '02_IDENTIDAD_CORPORATIVA/favicon'])
    pack('Nodavecta-identidad', ['02_IDENTIDAD_CORPORATIVA'])
    pack('Nodavecta-kit-lanzamiento', ['16_LANZAMIENTO','00_EMPIEZA_AQUI','PENDING_EXTERNAL_ACTIONS.md','13_VENTAS/plan-de-accion-comercial.pdf','04_SEO','03_WEB/configurar.py'])

if __name__ == '__main__': main()
