#!/bin/bash
# Empaqueta la plataforma web para Netlify en 13_PLATAFORMA_WEB/netlify_deploy.zip
set -e
cd "$(dirname "$0")/.."
OUT=13_PLATAFORMA_WEB/.netlify_build
rm -rf "$OUT" && mkdir -p "$OUT"
cp -r 13_PLATAFORMA_WEB/codigo_fuente "$OUT/codigo_fuente"
cp -r 13_PLATAFORMA_WEB/datos "$OUT/datos"
cat > "$OUT/index.html" <<'H'
<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=codigo_fuente/index.html"><title>VET MEDICAL MASTER</title></head><body><a href="codigo_fuente/index.html">Abrir VET MEDICAL MASTER</a></body></html>
H
printf '/*\n  X-Robots-Tag: noindex\n' > "$OUT/_headers"
rm -f 13_PLATAFORMA_WEB/netlify_deploy.zip
(cd "$OUT" && zip -qr ../netlify_deploy.zip .)
echo "OK: 13_PLATAFORMA_WEB/netlify_deploy.zip"
