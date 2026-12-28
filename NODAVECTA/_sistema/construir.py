#!/usr/bin/env python3
"""Regenera todo desde las fuentes, en orden de dependencias. Uso: python3 _sistema/construir.py [--solo-comprobar]"""
import subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
def run(*a, cwd=R):
    print('·', ' '.join(map(str, a))[:110], flush=True)
    subprocess.run([sys.executable if a[0] == 'py' else a[0], *map(str, a[1:])], cwd=cwd, check=True)

PRUEBAS = [(R/'06_LABORATORIO', ['py','-m','unittest']),
           (R/'12_OPERACIONES/sistema', ['py','-m','unittest','discover','-s','tests']),
           (R/'05_CATALOGO_AUTOMATIZACIONES', ['py','validar.py']),
           (R/'11_PLANTILLAS_CLIENTES', ['py','comprobar.py']),
           (R/'09_PRESENTACIONES', ['py','comprobar.py'])]

if '--solo-comprobar' not in sys.argv:
    run('py','_sistema/lib/brand.py'); run('py','_sistema/lib/identidad_extra.py')
    run('py','05_CATALOGO_AUTOMATIZACIONES/datos/origen/construir_catalogo.py')
    run('py','05_CATALOGO_AUTOMATIZACIONES/generar.py')
    run('py','11_PLANTILLAS_CLIENTES/generar.py')
    for extra in ('08_DOCUMENTACION_COMERCIAL/fuentes/recortar.py','09_PRESENTACIONES/recortar.py','09_PRESENTACIONES/construir_specs.py'):
        run('py', extra)
    hechos = {R/'02_IDENTIDAD_CORPORATIVA'}
    for f in sorted(R.glob('*/**/fuentes/*.md')):
        if 'node_modules' in f.parts or R/'18_ARCHIVO_VERSION_ANTERIOR' in f.parents or R/'02_IDENTIDAD_CORPORATIVA' in f.parents: continue
        run('py','_sistema/lib/docgen.py', f)
    for f in sorted(R.glob('09_PRESENTACIONES/fuentes/*.json')):
        run('py','_sistema/lib/deckgen.py', f, '--pdf')
    run('py','03_WEB/src/build.py')
for d, cmd in PRUEBAS: run(*cmd, cwd=d)
if (R/'00_EMPIEZA_AQUI/generar_centro.py').exists():
    run('py','00_EMPIEZA_AQUI/generar_centro.py')
print('Terminado.')
