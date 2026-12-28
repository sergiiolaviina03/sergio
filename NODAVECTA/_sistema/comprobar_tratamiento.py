"""Detecta usted/vosotros en las fuentes visibles (el proyecto trata de tú). Uso: python3 _sistema/comprobar_tratamiento.py [carpetas]"""
import re, sys
from pathlib import Path
R = Path(__file__).resolve().parents[1]
PAT = re.compile(r'\b(usted(es)?|vosotr[oa]s|vuestr[oa]s?|os (lo|la|los|las|ayud\w+|enseñ\w+|pid\w+|entreg\w+|propon\w+|interesa|pasa|damos|dejamos)|\w{2,}(áis|éis)|(?!seis\b|veis\b)\w+asteis|\w+isteis|(trae|cuenta|manda|envia|elegi|deci|hace|pone|veni|mira|prueba)(d|dnos|dme)|puede (calcular|pedir|solicitar|ver|consultar|descargar|escribir|contactar|comprobar)\w*)\b', re.I)
SKIP = {'18_ARCHIVO_VERSION_ANTERIOR','publicar','_paquetes','node_modules','17_CONTROL_DE_CALIDAD','__pycache__','_sistema'}
roots = [R/a for a in sys.argv[1:]] or [R]
n = 0
for root in roots:
    for p in sorted(root.rglob('*') if root.is_dir() else [root]):
        if p.suffix not in ('.md','.json','.txt','.py','.js','.html') or SKIP & set(p.relative_to(R).parts): continue
        for i, line in enumerate(p.read_text(encoding='utf-8', errors='ignore').splitlines(), 1):
            for m in PAT.finditer(line):
                n += 1; print(f'{p.relative_to(R)}:{i}: {m.group(0)}')
print(f'{n} posibles casos (revisar a mano: puede haber falsos positivos)')
