#!/usr/bin/env python3
"""Regenera todo desde las fuentes, en orden de dependencias, y lo comprueba.
Uso: python3 _sistema/construir.py [--solo-comprobar] [--sin-capturas]
  --solo-comprobar  no genera nada: pasa las comprobaciones
  --sin-capturas    omite capturas y vídeos (no hacen falta Node, Chromium ni ffmpeg para ellas)
Necesita: Python 3.10+, las bibliotecas de 06_LABORATORIO/requirements.txt, WeasyPrint, python-pptx,
LibreOffice (modelo financiero y presentaciones), Node con Playwright y ffmpeg."""
import contextlib, shutil, socket, subprocess, sys, time
from pathlib import Path
R = Path(__file__).resolve().parents[1]
LAB, OPS = R/'06_LABORATORIO', R/'12_OPERACIONES/sistema'

def run(*a, cwd=R):
    print('·', ' '.join(map(str, a))[:110], flush=True)
    subprocess.run([sys.executable if a[0] == 'py' else a[0], *map(str, a[1:])], cwd=cwd, check=True)

def puerto_libre():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]

@contextlib.contextmanager
def servidor(cwd, *args):
    """Arranca una aplicación local en un puerto libre y la cierra al terminar (solo la que arranca)."""
    puerto = puerto_libre()
    p = subprocess.Popen([sys.executable, *map(str, args), '--puerto', str(puerto)], cwd=cwd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(100):
            if p.poll() is not None: raise SystemExit(f'El servidor de {cwd.name} no ha arrancado')
            with contextlib.suppress(OSError), socket.create_connection(('127.0.0.1', puerto), timeout=1): break
            time.sleep(0.1)
        else: raise SystemExit(f'El servidor de {cwd.name} no responde')
        yield f'http://127.0.0.1:{puerto}'
    finally:
        p.terminate(); p.wait(timeout=10)

def generar(capturas):
    run('py','_sistema/lib/brand.py'); run('py','_sistema/lib/identidad_extra.py')
    # laboratorio: datos ficticios, ejecución, flujos n8n
    shutil.rmtree(LAB/'.trabajo', ignore_errors=True)
    run('py','generar_datos.py', cwd=LAB); run('py','run_all.py', cwd=LAB); run('py','n8n/generar.py', cwd=LAB)
    if capturas:
        with servidor(LAB, 'app.py') as url: run('node','herramientas/capturar.js', url, cwd=LAB)
        shutil.rmtree(LAB/'.trabajo', ignore_errors=True)
        run('py','demo.py', cwd=OPS)   # solo recrea datos/demo.db; la base real no se toca
        with servidor(OPS, 'app.py', '--demo') as url: run('node','capturar.js', url, cwd=OPS)
    run('py','generar_docs.py', cwd=LAB)   # README de cada demo y resumen.json (usa resultados y capturas)
    run('py','05_CATALOGO_AUTOMATIZACIONES/datos/origen/construir_catalogo.py')
    run('py','05_CATALOGO_AUTOMATIZACIONES/generar.py')
    run('py','11_PLANTILLAS_CLIENTES/generar.py')
    run('py','14_FINANZAS/generar_modelo.py')   # el recálculo lo hace verificar_modelo.py sobre una copia
    for extra in ('08_DOCUMENTACION_COMERCIAL/fuentes/recortar.py','09_PRESENTACIONES/recortar.py','09_PRESENTACIONES/construir_specs.py'):
        run('py', extra)
    for f in sorted(R.glob('*/**/fuentes/*.md')):
        if 'node_modules' in f.parts or R/'18_ARCHIVO_VERSION_ANTERIOR' in f.parents or R/'02_IDENTIDAD_CORPORATIVA' in f.parents: continue
        run('py','_sistema/lib/docgen.py', f)
    for f in sorted(R.glob('09_PRESENTACIONES/fuentes/*.json')):
        run('py','_sistema/lib/deckgen.py', f, '--pdf')
    run('py','04_SEO/datos/generar_seo.py')
    run('py','03_WEB/src/build.py')
    if capturas:
        with servidor(R/'03_WEB', 'servir.py') as url:
            print('· node 03_WEB/tests/capturas.js', flush=True)
            subprocess.run(['node', '03_WEB/tests/capturas.js'], cwd=R, env={**__import__('os').environ, 'BASE': url}, check=True)

PRUEBAS = [(LAB, ['py','-m','unittest']),
           (OPS, ['py','-m','unittest','discover','-s','tests']),
           (R/'05_CATALOGO_AUTOMATIZACIONES', ['py','validar.py']),
           (R/'11_PLANTILLAS_CLIENTES', ['py','comprobar.py']),
           (R/'09_PRESENTACIONES', ['py','comprobar.py']),
           (R, ['py','14_FINANZAS/verificar_modelo.py']),
           (R, ['py','03_WEB/tests/verificar.py']),
           (R, ['node','03_WEB/tests/test_calculo.js'])]

def main(args):
    desconocidos = set(args) - {'--solo-comprobar', '--sin-capturas'}
    if desconocidos: raise SystemExit(__doc__)
    if '--solo-comprobar' not in args: generar('--sin-capturas' not in args)
    for d, cmd in PRUEBAS: run(*cmd, cwd=d)
    if '--solo-comprobar' not in args and (R/'00_EMPIEZA_AQUI/generar_centro.py').exists():
        run('py','00_EMPIEZA_AQUI/generar_centro.py')
    print('Comprobación informativa del tratamiento de tú (no detiene la construcción):')
    subprocess.run([sys.executable, str(R/'_sistema/comprobar_tratamiento.py')], cwd=R)
    print('Terminado.')

if __name__ == '__main__': main(sys.argv[1:])
