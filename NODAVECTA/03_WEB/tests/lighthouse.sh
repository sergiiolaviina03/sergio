#!/usr/bin/env bash
# Lighthouse (móvil simulado y escritorio). Requiere:  python3 03_WEB/servir.py --puerto 8932 --gzip
# LH=/ruta/node_modules/.bin/lighthouse bash 03_WEB/tests/lighthouse.sh SALIDA
set -e
LH=${LH:-lighthouse}; OUT=${1:-/tmp/lh}; BASE=${BASE:-http://127.0.0.1:8932}; mkdir -p "$OUT"
export CHROME_PATH=${CHROME_PATH:-/opt/pw-browsers/chromium}
for url in / /precios/ /soluciones/ /herramientas/calculadora-ahorro/ /contacto/ /recursos/automatizar-facturas/ /demos/01-facturas/ /sectores/gestorias/; do
  for modo in movil escritorio; do
    n=$(echo "$url" | tr / _)-$modo; extra=""; [ $modo = escritorio ] && extra="--preset=desktop"
    "$LH" "$BASE$url" $extra --quiet --output=json --output-path="$OUT/$n.json" --chrome-flags="--headless --no-sandbox" >/dev/null 2>&1 || echo "fallo $url $modo"
  done
done
python3 - "$OUT" <<'PY'
import json, sys, glob, os
for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
    d = json.load(open(f)); c = d['categories']; a = d['audits']
    fallos = [k for k, v in a.items() if v.get('score') == 0 and v.get('scoreDisplayMode') == 'binary']
    print(f"| {d['requestedUrl'].split(os.environ.get('BASE','8932')[-4:])[-1]} | {os.path.basename(f).split('-')[-1][:-5]} | " + ' | '.join('s/d' if c[k]['score'] is None else str(round(c[k]['score'] * 100)) for k in ('performance', 'accessibility', 'best-practices', 'seo'))
          + f" | {a['largest-contentful-paint'].get('displayValue','s/d')} | {a['cumulative-layout-shift'].get('displayValue','s/d')} | {a['total-blocking-time'].get('displayValue','s/d')} | {', '.join(fallos) or '—'} |")
PY
