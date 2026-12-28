#!/usr/bin/env python3
"""Crea una copia web-publicar desde web; nunca modifica originales. Python 3, sin dependencias."""
from pathlib import Path
import json,shutil,html,re,sys
base=Path(__file__).resolve().parents[1]
config=Path(sys.argv[1]) if len(sys.argv)>1 else base/'lanzamiento/configuracion.json'
keys=['TITULAR_LEGAL','NIF','DOMICILIO','EMAIL','REGISTRO','PROVEEDOR','OTROS_PROVEEDORES','TRANSFERENCIAS','RETENCION']
data=json.loads(config.read_text(encoding='utf-8-sig'))
for k in keys:
 if not isinstance(data.get(k),str) or not data[k].strip() or data[k].startswith('['):raise SystemExit('Completa '+k)
domain=data.get('DOMINIO','').strip().lower().removeprefix('https://').rstrip('/')
if not re.fullmatch(r'[a-z0-9-]+(?:\.[a-z0-9-]+)+',domain):raise SystemExit('Dominio inválido; ej. tudominio.es')
if not re.fullmatch(r'[^\s@<>]+@[^\s@<>]+\.[^\s@<>]+',data['EMAIL']):raise SystemExit('Email inválido')
if data.get('CONFIRMACION')!='REVISADO':raise SystemExit('Confirma revisión jurídica y proveedores con CONFIRMACION=REVISADO')
out=base/'web-publicar'
if out.exists():raise SystemExit('web-publicar ya existe. Renómbrala o elimínala antes de generar otra copia.')
shutil.copytree(base/'web',out)
for p in out.iterdir():
 if p.suffix in ('.html','.xml','.txt'):
  s=p.read_text(encoding='utf-8').replace('https://nodavecta.es','https://'+domain)
  for k in keys:s=s.replace('['+k+']',html.escape(data[k].strip(),quote=True))
  p.write_text(s,encoding='utf-8')
print('Copia creada:',out,'\nSube solo esta carpeta después de revisar textos legales, DNS y formulario.')
