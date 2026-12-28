#!/usr/bin/env python3
"""Genera la versión de producción de la web con los datos reales del titular.

  1. Copia 16_LANZAMIENTO/config/config.ejemplo.json a config.json y rellénalo (config.json no se versiona).
  2. python3 03_WEB/configurar.py
  3. Publica el contenido de 03_WEB/produccion/ (no se publica nada automáticamente).

Se niega a generar si falta un dato, quedan marcadores [ASÍ] o el texto legal no está marcado como revisado.
"""
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path

WEB = Path(__file__).resolve().parent
ROOT = WEB.parent
OBLIGATORIOS = ['base_url', 'titular', 'nif', 'domicilio', 'email', 'telefono', 'estado']
MARCADOR = re.compile(r'\[(?:TITULAR[^\]]*|NIF|DOMICILIO|EMAIL[^\]]*|TEL[ÉE]FONO|PROVEEDOR[^\]]*|REGISTRO[^\]]*|DOMINIO[^\]]*|RELLENAR[^\]]*)\]')


def validar(c):
    errores = [f'falta «{k}»' for k in OBLIGATORIOS if not str(c.get(k, '')).strip()]
    errores += [f'«{k}» sigue con un marcador: {v}' for k, v in c.items() if isinstance(v, str) and re.search(r'\[.*\]', v)]
    if not re.fullmatch(r'https://[a-z0-9.-]+\.[a-z]{2,}/?', str(c.get('base_url', ''))):
        errores.append('«base_url» debe ser https://tu-dominio')
    if not re.fullmatch(r'[^\s@]+@[^\s@]+\.[^\s@]{2,}', str(c.get('email', ''))):
        errores.append('«email» no válido')
    if re.search(r'\.(example|test|invalid)\b', str(c.get('email', '')) + str(c.get('base_url', ''))):
        errores.append('el correo o el dominio son de ejemplo')
    f = c.get('formularios', {})
    if f.get('modo') not in ('netlify', 'endpoint'):
        errores.append('«formularios.modo» debe ser netlify o endpoint')
    if f.get('modo') == 'endpoint':
        if not str(f.get('endpoint', '')).startswith('https://'):
            errores.append('«formularios.endpoint» debe empezar por https://')
        if not c.get('encargados'):
            errores.append('indica en «encargados» quién recibe los formularios (política de privacidad)')
    if c.get('revisado') is not True:
        errores.append('«revisado» debe ser true: confirma que un profesional ha revisado los textos legales')
    return errores


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--config', default=str(ROOT / '16_LANZAMIENTO/config/config.json'))
    ap.add_argument('--salida', default=str(WEB / 'produccion'))
    a = ap.parse_args()
    p = Path(a.config)
    if not p.is_file():
        sys.exit(f'No existe {p}. Copia config.ejemplo.json a config.json y rellénalo.')
    c = json.loads(p.read_text(encoding='utf-8'))
    errores = validar(c)
    if errores:
        sys.exit('NO se genera la versión de producción:\n  - ' + '\n  - '.join(errores))
    c['produccion'] = True
    salida = Path(a.salida).resolve()
    tmp = salida.with_name(salida.name + '.cfg.json')
    tmp.write_text(json.dumps(c, ensure_ascii=False), encoding='utf-8')
    try:
        r = subprocess.run([sys.executable, str(WEB / 'src/build.py'), '--config', str(tmp), '--salida', str(salida)])
    finally:
        tmp.unlink()
    if r.returncode:
        sys.exit('La construcción ha fallado.')
    restos = sorted({f'{f.relative_to(salida)}: {m.group(0)}' for f in salida.rglob('*.html') for m in MARCADOR.finditer(f.read_text(encoding='utf-8'))})
    if restos:
        shutil.rmtree(salida)
        sys.exit('NO se genera: quedan marcadores\n  - ' + '\n  - '.join(restos[:20]))
    print(f'Listo: {salida}. Revísala con: python3 03_WEB/servir.py --dir {salida}')


if __name__ == '__main__':
    main()
