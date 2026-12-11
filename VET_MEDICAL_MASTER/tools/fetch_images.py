#!/usr/bin/env python3
"""Descarga fotos de portada de Wikimedia Commons (solo licencias libres) con su atribución.

Salida: content/img/<clave>.jpg + content/img/creditos.json
Solo acepta CC0, dominio público, CC BY y CC BY-SA. Si no encuentra imagen válida, la omite
(la plataforma usa entonces la primera figura SVG original del capítulo).
"""
import json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'content' / 'img'
API = 'https://commons.wikimedia.org/w/api.php'
UA = {'User-Agent': 'VMM-study-builder/1.0 (educational, non-commercial)'}

# clave -> búsquedas (en orden de preferencia)
QUERIES = {
    'block_D': ['veterinarian examining dog', 'dog veterinary examination'],
    'block_R': ['Holstein Friesian cattle', 'dairy cow Holstein'],
    'block_E': ['horse veterinary examination', 'horse portrait'],
    'block_P': ['dog thorax radiograph', 'canine thoracic radiograph'],
    'block_C': ['dog auscultation stethoscope', 'veterinary stethoscope dog'],
    'hero': ['veterinary students', 'veterinary clinic dog'],
    'cat': ['cat veterinary examination', 'domestic cat portrait'],
    'calf': ['Holstein calf', 'dairy calf'],
    'echo': ['echocardiography dog', 'veterinary ultrasound dog'],
    'endoscopy': ['veterinary endoscopy', 'gastroscopy dog'],
}
OK_LIC = re.compile(r'^(cc0|public domain|pd|cc by(-sa)? ?\d|cc-by(-sa)?-\d)', re.I)


def get(params):
    url = API + '?' + urllib.parse.urlencode({**params, 'format': 'json'})
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
        return json.load(r)


def strip(h):
    return re.sub(r'<[^>]+>', '', h or '').strip()


def search(q):
    time.sleep(8)
    d = get({'action': 'query', 'generator': 'search', 'gsrsearch': f'{q} filetype:bitmap', 'gsrnamespace': 6,
             'gsrlimit': 12, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime', 'iiurlwidth': 1280})
    pages = sorted((d.get('query') or {}).get('pages', {}).values(), key=lambda p: p.get('index', 99))
    for p in pages:
        ii = (p.get('imageinfo') or [{}])[0]
        md = ii.get('extmetadata', {})
        lic = strip(md.get('LicenseShortName', {}).get('value'))
        if ii.get('mime') not in ('image/jpeg', 'image/png') or not OK_LIC.match(lic or ''):
            continue
        if ii.get('width', 0) < 1000 or ii.get('width', 0) < ii.get('height', 0):  # horizontal y grande
            continue
        return dict(title=p['title'], url=ii.get('thumburl') or ii['url'], page=ii.get('descriptionurl'),
                    license=lic, license_url=md.get('LicenseUrl', {}).get('value', ''),
                    author=strip(md.get('Artist', {}).get('value'))[:120] or 'Desconocido')
    return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cred_p = OUT / 'creditos.json'
    cred = json.loads(cred_p.read_text()) if cred_p.exists() else {}
    keys = sys.argv[1:] or list(QUERIES)
    for k in keys:
        if k in cred and (OUT / f'{k}.jpg').exists():
            continue
        for q in QUERIES[k]:
            try:
                r = search(q)
            except Exception as e:  # noqa
                print(k, 'error', e)
                r = None
            if r:
                req = urllib.request.Request(r['url'], headers=UA)
                try:
                    time.sleep(3)
                    with urllib.request.urlopen(req, timeout=60) as resp:
                        (OUT / f'{k}.jpg').write_bytes(resp.read())
                except Exception as e:  # noqa
                    print(k, 'descarga fallida', e)
                    break
                cred[k] = r
                cred_p.write_text(json.dumps(cred, ensure_ascii=False, indent=1))
                print(k, '←', r['title'], '|', r['license'], '|', r['author'][:50])
                break
            time.sleep(10)
        else:
            print(k, ': sin imagen libre adecuada')
    cred_p.write_text(json.dumps(cred, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
