#!/usr/bin/env python3
"""Descarga fotos de portada de Wikimedia Commons (solo licencias libres) con su atribución.

Salida: content/img/<clave>.jpg + content/img/creditos.json
Solo acepta CC0, dominio público, CC BY y CC BY-SA. Si no encuentra imagen válida, la omite
(la plataforma usa entonces la primera figura SVG original del capítulo).
"""
import json, re, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'content' / 'img'
API = 'https://commons.wikimedia.org/w/api.php'
UA = {'User-Agent': 'VMM-study-builder/1.0 (educational, non-commercial)'}

# clave -> búsquedas (en orden de preferencia)
TOPIC_Q = {
 'D01': ['dog oral melanoma', 'cleft palate puppy', 'canine dental calculus'],
 'D02': ['megaesophagus dog radiograph', 'esophageal foreign body dog'],
 'D03': ['gastric dilatation volvulus radiograph dog', 'gastric ulcer endoscopy'],
 'D04': ['canine parvovirus', 'Giardia trophozoite', 'Giardia cyst microscopy'],
 'D05': ['intestinal lymphangiectasia', 'Trichuris vulpis', 'Tritrichomonas'],
 'D06': ['jaundice dog', 'icterus cat', 'canine liver'],
 'D07': ['portosystemic shunt', 'hepatic lipidosis cat', 'Bedlington Terrier'],
 'D08': ['acute pancreatitis', 'German Shepherd dog', 'pancreas histology'],
 'R01': ['bloat cattle', 'cannulated cow rumen fistula', 'cow magnet hardware disease'],
 'R02': ['rumen papillae', 'rumen contents', 'dairy cow feeding concentrate'],
 'R03': ['displaced abomasum', 'abomasum cattle', 'dairy cow surgery left flank'],
 'R04': ['calf scours', 'calf drinking colostrum', 'Cryptosporidium parvum'],
 'E01': ['horse colic', 'equine colic surgery', 'horse nasogastric tube'],
 'P01': ['brachycephalic dog', 'English Bulldog', 'pug face'],
 'P02': ['tracheal collapse dog', 'kennel cough dog', 'feline asthma'],
 'P03': ['dog thoracic radiograph pneumonia', 'Dirofilaria immitis', 'Angiostrongylus vasorum'],
 'P04': ['pleural effusion radiograph', 'pneumothorax radiograph', 'chylothorax'],
 'C01': ['cardiomegaly radiograph dog', 'dog heart anatomy', 'pulmonary edema radiograph'],
 'C02': ['Cavalier King Charles Spaniel', 'mitral valve', 'infective endocarditis vegetation'],
 'C03': ['dilated cardiomyopathy heart', 'hypertrophic cardiomyopathy cat', 'Dobermann'],
 'C04': ['pericardial effusion', 'cardiac tamponade', 'traumatic reticulopericarditis'],
 'C05': ['patent ductus arteriosus', 'pulmonary valve stenosis', 'tetralogy of Fallot'],
 'C06': ['electrocardiogram dog', 'atrial fibrillation ECG', 'ventricular tachycardia ECG'],
}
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
TOPIC_MODE = False
USED = set()
OK_LIC = re.compile(r'^(cc0|public domain|pd|cc by(-sa)? ?\d|cc-by(-sa)?-\d)', re.I)


def get(params):
    url = API + '?' + urllib.parse.urlencode({**params, 'format': 'json'})
    for wait in (0, 30, 60, 120, 240):
        time.sleep(wait)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code != 429:
                raise
    raise RuntimeError('429 persistente')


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
        if ii.get('width', 0) < (500 if TOPIC_MODE else 1000) or (not TOPIC_MODE and ii.get('width', 0) < ii.get('height', 0)):
            continue
        if p['title'] in USED:
            continue
        USED.add(p['title'])
        return dict(desc=strip(md.get('ImageDescription', {}).get('value'))[:300], query=q, title=p['title'], url=ii.get('thumburl') or ii['url'], page=ii.get('descriptionurl'),
                    license=lic, license_url=md.get('LicenseUrl', {}).get('value', ''),
                    author=strip(md.get('Artist', {}).get('value'))[:120] or 'Desconocido')
    return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    cred_p = OUT / 'creditos.json'
    cred = json.loads(cred_p.read_text()) if cred_p.exists() else {}
    global TOPIC_MODE
    if sys.argv[1:2] == ['--topics']:
        TOPIC_MODE = True
        for t, qs in TOPIC_Q.items():
            for i, q in enumerate(qs):
                QUERIES[f'{t}_{i + 1}'] = [q]
        keys = [k for k in QUERIES if '_' in k and k[:3] in TOPIC_Q]
    else:
        keys = sys.argv[1:] or list(QUERIES)
    USED.update(v['title'] for v in cred.values())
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
