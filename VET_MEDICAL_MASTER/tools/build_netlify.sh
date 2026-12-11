#!/bin/bash
# Empaqueta la plataforma web para Netlify en 13_PLATAFORMA_WEB/netlify_deploy.zip
set -e
cd "$(dirname "$0")/.."
OUT=13_PLATAFORMA_WEB/.netlify_build
rm -rf "$OUT" && mkdir -p "$OUT"
cp -r 13_PLATAFORMA_WEB/codigo_fuente "$OUT/codigo_fuente"
cp -r 13_PLATAFORMA_WEB/datos "$OUT/datos"
if [ -n "$NOVIDEO" ]; then rm -rf "$OUT/datos/videos"; python3 - "$OUT/datos/data.js" <<'PY'
import json,sys
p=sys.argv[1]; s=open(p).read(); pre='window.VMM_DATA = '
d=json.loads(s[len(pre):].rstrip().rstrip(';')); d['videos']=[]
open(p,'w').write(pre+json.dumps(d,ensure_ascii=False)+';\n')
PY
fi
if [ -n "$SMALLVIDEO" ] && [ -d "$OUT/datos/videos" ]; then
  for f in "$OUT"/datos/videos/*.mp4; do
    ffmpeg -loglevel error -y -i "$f" -vf scale=1280:-2,fps=12 -c:v libx264 -preset veryfast -crf 31 -tune stillimage -c:a aac -b:a 32k -ac 1 -movflags +faststart "$f.s.mp4" && mv "$f.s.mp4" "$f"
  done
fi
cat > "$OUT/index.html" <<'H'
<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=codigo_fuente/index.html"><title>VET MEDICAL MASTER</title></head><body><a href="codigo_fuente/index.html">Abrir VET MEDICAL MASTER</a></body></html>
H
printf '/*\n  X-Robots-Tag: noindex\n' > "$OUT/_headers"
ZIP=${ZIPNAME:-netlify_deploy.zip}
rm -f 13_PLATAFORMA_WEB/$ZIP
(cd "$OUT" && zip -qr ../$ZIP .)
echo "OK: 13_PLATAFORMA_WEB/$ZIP"
