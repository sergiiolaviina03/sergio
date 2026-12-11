#!/usr/bin/env python3
"""Genera un vídeo horizontal (1920x1080) por tema a partir del capítulo y del JSON.

Escenas: portada → «el tema en 5 minutos» → figuras con su explicación → ideas clave
→ tabla de diferenciales → trampas de examen → post-its → cierre.
Voz: Piper TTS (es_ES-davefx-medium, local). Subtítulos quemados + .srt aparte.

Uso: python3 tools/build_videos.py [IDs...]   (sin IDs: todos los temas con capítulo)
Requiere: piper-tts, voz en $VMM_VOICE, ffmpeg, playwright (node).
"""
import html, json, os, re, subprocess, sys, wave, shutil
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
CH = ROOT / 'content' / 'chapters'
DATA = ROOT / 'content' / 'data'
OUT = ROOT / '11_VIDEOS'
CSS = ROOT / 'content' / 'design' / 'vmm.css'
VOICE = os.environ.get('VMM_VOICE', '/tmp/claude-0/s/646825454874/scratchpad/voices/es_ES-davefx-medium.onnx')
WORK = Path(os.environ.get('VMM_WORK', '/tmp/claude-0/s/646825454874/scratchpad/vid'))

BLOCK = {'D': ('#8A4B12', '#D9661F', 'Digestivo pequeños animales'),
         'R': ('#1F5E3B', '#22885A', 'Digestivo rumiantes'),
         'E': ('#4C3A1E', '#9A7B3A', 'Digestivo équidos'),
         'P': ('#0E5A6E', '#1E8FA8', 'Respiratorio'),
         'C': ('#7A1426', '#C8243A', 'Cardiovascular')}

# ---------------------------------------------------------------- texto

def clean(t):
    t = html.unescape(re.sub(r'\s+', ' ', t)).strip()
    return t


TTS_SUBS = [
    (r'→', ', y eso lleva a, '), (r'⇒', ', por tanto, '), (r'≥', ' mayor o igual que '),
    (r'≤', ' menor o igual que '), (r'>>', ' mucho más que '), (r'>', ' mayor que '),
    (r'<', ' menor que '), (r'±', ' más o menos '), (r'×', ' por '), (r'≈', ' aproximadamente '),
    (r'\bvs\.?\b', ' frente a '), (r'%', ' por ciento'), (r'°C', ' grados'),
    (r'\bmg/kg\b', ' miligramos por kilo'), (r'\bkg\b', ' kilos'), (r'\bmmol/L\b', ' milimoles por litro'),
    (r'\bg/dL\b', ' gramos por decilitro'), (r'\bg/L\b', ' gramos por litro'), (r'\bmL\b', ' mililitros'),
    (r'\bh\b', ' horas'), (r'\bVO\b', ' por vía oral'), (r'\bIV\b', ' intravenosa'),
    (r'\bLA:Ao\b', ' relación atrio izquierdo aorta'), (r'\bp\. ?ej\.', ' por ejemplo'),
    (r'\be\. ?g\.', ' por ejemplo'), (r'\bi\. ?e\.', ' es decir'), (r'[«»“”"]', ''),
    (r'\(', ', '), (r'\)', ', '), (r'\s*/\s*', ' o '), (r';', '.'), (r'\+', ' más '),
    (r'·', ', '), (r'—|–', ', '), (r'\s+,', ','), (r',\s*,', ','), (r'\s+', ' '),
]


def to_tts(t):
    for a, b in TTS_SUBS:
        t = re.sub(a, b, t)
    return t.strip(' ,')


def chunks(text, maxlen=80):
    """Divide en bloques de subtítulo (≤ 2 líneas)."""
    parts = re.split(r'(?<=[.!?;:])\s+|(?<=→)\s+', text)
    out = []
    for p in parts:
        p = p.strip()
        while len(p) > maxlen:
            cut = p.rfind(', ', 0, maxlen)
            if cut < 30:
                cut = p.rfind(' ', 0, maxlen)
            out.append(p[:cut + 1].strip())
            p = p[cut + 1:].strip()
        if p:
            out.append(p)
    return out


def srt_time(s):
    ms = int(round(s * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    sec, ms = divmod(ms, 1000)
    return f'{h:02}:{m:02}:{sec:02},{ms:03}'


def wrap2(t, n=44):
    if len(t) <= n:
        return t
    mid = len(t) // 2
    cut = t.rfind(' ', 0, mid + 8)
    if cut < 10:
        cut = t.find(' ', mid)
    return t[:cut] + '\n' + t[cut + 1:] if cut > 0 else t

# ---------------------------------------------------------------- escenas

def section_after(soup, heading_text):
    h = None
    for x in soup.find_all(['h2', 'h3']):
        if heading_text.lower() in x.get_text().lower():
            h = x
            break
    if not h:
        return []
    els = []
    for sib in h.find_next_siblings():
        if sib.name in ('h2', 'h3'):
            break
        els.append(sib)
    return els


def build_scenes(tid):
    soup = BeautifulSoup((CH / f'{tid}.html').read_text(encoding='utf-8'), 'lxml')
    j = json.loads((DATA / f'topic_{tid}.json').read_text(encoding='utf-8')) if (DATA / f'topic_{tid}.json').exists() else {}
    title = j.get('title') or clean(soup.find('h1').get_text()) if soup.find('h1') else tid
    sc = []
    sc.append(dict(kind='title', title=title, say=f'Tema {tid[0]} {int(tid[1:])}. {title}. '
                   'En este vídeo vas a ver lo más importante para el examen: la idea general, '
                   'los mecanismos que lo explican, las claves que siempre caen y las trampas típicas. Vamos allá.'))
    # intro
    for el in section_after(soup, 'El tema en 5 minutos'):
        if el.name == 'p':
            txt = clean(el.get_text())
            if len(txt) > 40:
                chips = [clean(b.get_text()) for b in el.find_all(['b', 'strong'])][:6]
                sc.append(dict(kind='intro', head='La idea general', body=txt, chips=chips, say=txt))
    # figuras
    figs = soup.find_all('figure')
    for k, f in enumerate(figs[:5]):
        svg = f.find('svg')
        cap = f.find('figcaption')
        if not svg or not cap:
            continue
        captxt = clean(cap.get_text())
        captxt = re.sub(r'^(Figura|Fig\.)\s*[\w.-]+\s*[·.:—-]?\s*', '', captxt)
        head = captxt.split('.')[0][:90]
        sc.append(dict(kind='figure', head=head, svg=str(svg), body=captxt, say=captxt))
    # ideas clave
    ideas = []
    for el in section_after(soup, 'Ideas clave'):
        ideas += el.find_all('li') if el.name in ('ul', 'ol') else []
    if len(ideas) < 3:  # capítulo sin la sección exacta: usa las listas del nivel 1
        l1 = soup.find('section', class_='l1')
        ideas = [li for li in (l1.find_all('li') if l1 else []) if len(li.get_text()) > 40]
    for li in ideas[:10]:
        b = li.find(['b', 'strong'])
        txt = clean(li.get_text())
        head = clean(b.get_text()) if b else txt[:60]
        sc.append(dict(kind='idea', head=head, body=txt, say=txt, n=f'{len([x for x in sc if x["kind"]=="idea"])+1}/{min(len(ideas),10)}'))
    # tabla de diferenciales (primera tabla cmp)
    tab = soup.find('table', class_='cmp')
    if tab:
        rows = tab.find_all('tr')
        hdr = [clean(c.get_text()) for c in rows[0].find_all(['th', 'td'])]
        body = [[clean(c.get_text()) for c in r.find_all(['th', 'td'])] for r in rows[1:7]]
        say = 'Ahora, la tabla para diferenciarlas en el examen. '
        for r in body:
            if len(r) >= 2:
                say += f'{r[0]}: ' + (f'la pista es: {r[-1]}. ' if len(r) > 2 else f'{r[1]}. ')
        sc.append(dict(kind='table', head='Cómo distinguirlas en el examen', hdr=hdr, rows=body, say=say))
    # trampas
    traps = []
    for el in section_after(soup, 'Preguntas típicas'):
        traps += el.find_all('li') if el.name in ('ul', 'ol') else []
    if traps:
        items = [clean(li.get_text()) for li in traps[:6]]
        say = 'Atención a las trampas que más se repiten en el examen. ' + ' '.join(
            f'{i}. {t}' for i, t in enumerate(items, 1) if True)
        for i in range(0, len(items), 3):
            part = items[i:i + 3]
            sc.append(dict(kind='traps', head='Trampas de examen', items=part,
                           say=(('Atención a las trampas que más se repiten en el examen. ' if i == 0 else 'Más trampas. ')
                                + ' '.join(t + '.' for t in part))))
    # post-its
    pis = sorted(j.get('postits', []), key=lambda p: {'S': 0, 'A': 1, 'B': 2}.get(p.get('tier'), 3))[:6]
    if pis:
        say = 'Para terminar, los post-its que tienes que llevar en la cabeza. ' + ' '.join(
            f"{p['title']}: {p['body']}" for p in pis)
        sc.append(dict(kind='postits', head='Post-its para memorizar', items=pis, say=say))
    sc.append(dict(kind='end', title=title,
                   say='Y esto es lo esencial del tema. Repasa ahora las flashcards y haz el test del tema en la plataforma. '
                       'Cada pregunta que fallas hoy es una que aciertas el día del examen. ¡Ánimo!'))
    return title, sc

# ---------------------------------------------------------------- render HTML

SLIDE_CSS = """
*{box-sizing:border-box} html,body{margin:0;width:1920px;height:1080px;overflow:hidden}
body{font-family:Inter,'Liberation Sans',sans-serif;color:#fff;background:radial-gradient(circle at 85% 10%,var(--c2) 0,var(--c1) 55%,#0b1220 100%)}
.top{position:absolute;left:80px;right:80px;top:48px;display:flex;align-items:center;gap:18px;font-size:26px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;opacity:.92}
.badge{background:rgba(255,255,255,.18);border-radius:40px;padding:8px 22px}
.tier{background:#E9B21C;color:#1b2330;border-radius:40px;padding:8px 18px}
.prog{position:absolute;left:0;bottom:0;height:10px;background:#E9B21C;width:var(--p)}
.stage{position:absolute;left:80px;right:80px;top:130px;bottom:200px;display:flex;flex-direction:column;justify-content:center}
h1,h2{color:#fff!important;border:0!important;padding:0!important}
h1{font-size:96px;line-height:1.05;margin:0 0 24px;font-weight:850;letter-spacing:-.02em}
h2{font-size:60px;line-height:1.1;margin:0 0 28px;font-weight:800;letter-spacing:-.01em}
.sub{font-size:36px;opacity:.85}
.card{background:#fff;color:#1b2330;border-radius:28px;padding:40px 48px;box-shadow:0 30px 80px rgba(0,0,0,.35)}
.body{font-size:var(--fs,40px);line-height:1.38}
.chips{display:flex;flex-wrap:wrap;gap:14px;margin-top:28px}
.chip{background:rgba(255,255,255,.16);border:2px solid rgba(255,255,255,.35);border-radius:40px;padding:10px 24px;font-size:30px;font-weight:700}
.row{display:flex;gap:44px;align-items:center;height:100%}
.fig{flex:1.35;background:#fff;border-radius:28px;padding:24px;height:100%;display:flex;align-items:center;justify-content:center}
.fig svg{width:100%;height:100%;max-height:100%}
.side{flex:1}
.side .body{font-size:var(--fs,34px)}
table{border-collapse:collapse;width:100%;font-size:var(--fs,27px);color:#1b2330;background:#fff;border-radius:20px;overflow:hidden}
th{background:#1b2330;color:#fff;text-align:left;padding:14px 18px;font-size:1em}
td{padding:12px 18px;border-top:1px solid #e3e7ee;vertical-align:top}
td:last-child,th:last-child{background:#FFF3D6;color:#7a4a00;font-weight:700}
th:last-child{background:#E9B21C;color:#1b2330}
.trap{display:flex;gap:24px;align-items:flex-start;background:#fff;color:#1b2330;border-radius:24px;padding:26px 32px;margin-bottom:22px;font-size:var(--fs,34px);line-height:1.3;border-left:16px solid #D9661F}
.trap .n{font-weight:900;color:#D9661F;font-size:1.3em;line-height:1}
.pis{display:grid;grid-template-columns:repeat(3,1fr);gap:26px}
.pi{background:#FFE98A;color:#3a2d00;border-radius:6px 6px 26px 6px;padding:26px 28px;transform:rotate(var(--r));box-shadow:0 18px 40px rgba(0,0,0,.3)}
.pi b{display:block;font-size:32px;margin-bottom:10px} .pi span{font-size:25px;line-height:1.3}
.idea-n{font-size:30px;font-weight:800;color:#E9B21C;letter-spacing:.1em;text-transform:uppercase;margin-bottom:12px}
.big-icon{font-size:120px;margin-bottom:20px}
"""


def esc(t):
    return html.escape(t)


def slide_html(tid, title, s, idx, n, tier):
    c1, c2, bname = BLOCK.get(tid[0], ('#1b2330', '#2B7BC0', ''))
    top = f'<div class="top"><span class="badge">{tid}</span><span>{esc(bname)}</span>' + \
          (f'<span class="tier">Prioridad {tier}</span>' if tier else '') + '</div>'
    k = s['kind']
    if k == 'title':
        inner = f'<div class="big-icon">🩺</div><h1>{esc(title)}</h1><div class="sub">VET MEDICAL MASTER · Lo esencial para el examen de Clínica Médica II</div>'
    elif k == 'end':
        inner = f'<div class="big-icon">🏆</div><h1>¡Tema dominado!</h1><div class="sub">Ahora: flashcards de {tid} → test del tema → simulacro.<br>Cada fallo de hoy es un acierto el día del examen.</div>'
    elif k == 'intro':
        chips = ''.join(f'<span class="chip">{esc(c)}</span>' for c in s['chips'])
        inner = f'<h2>{esc(s["head"])}</h2><div class="card body" data-fit>{esc(s["body"])}</div><div class="chips">{chips}</div>'
    elif k == 'figure':
        inner = f'<div class="row"><div class="fig">{s["svg"]}</div><div class="side"><div class="idea-n">Míralo así</div><h2 style="font-size:46px">{esc(s["head"])}</h2><div class="body" data-fit>{esc(s["body"][len(s["head"]):].lstrip(". "))}</div></div></div>'
    elif k == 'idea':
        body = esc(s['body'])
        h = esc(s['head'])
        if h and h in body:
            body = body.replace(h, f'<b style="color:#C8243A">{h}</b>', 1)
        inner = f'<div class="idea-n">💡 Idea clave {s.get("n","")} · no puedes fallarla</div><div class="card body" data-fit style="--fs:58px;font-size:58px;padding:56px 64px;line-height:1.3">{body}</div>'
    elif k == 'table':
        th = ''.join(f'<th>{esc(h)}</th>' for h in s['hdr'])
        trs = ''.join('<tr>' + ''.join(f'<td>{esc(c)}</td>' for c in r) + '</tr>' for r in s['rows'])
        inner = f'<h2>{esc(s["head"])}</h2><table data-fit><tr>{th}</tr>{trs}</table>'
    elif k == 'traps':
        items = ''.join(f'<div class="trap"><span class="n">⚠</span><span>{esc(t)}</span></div>' for t in s['items'])
        inner = f'<h2>⚠ {esc(s["head"])}</h2><div data-fit>{items}</div>'
    elif k == 'postits':
        rots = ['-2deg', '1.5deg', '-1deg', '2deg', '-1.5deg', '1deg']
        items = ''.join(f'<div class="pi" style="--r:{rots[i % 6]}"><b>{esc(p["title"])}</b><span>{esc(p["body"])}</span></div>'
                        for i, p in enumerate(s['items']))
        inner = f'<h2>📌 {esc(s["head"])}</h2><div class="pis">{items}</div>'
    else:
        inner = ''
    fit = """<script>
for(const el of document.querySelectorAll('[data-fit]')){let fs=parseFloat(getComputedStyle(el).fontSize);
 const st=document.querySelector('.stage');let g=0;
 while(st.scrollHeight>st.clientHeight+2&&fs>18&&g++<60){fs-=1;el.style.setProperty('--fs',fs+'px');el.style.fontSize=fs+'px';}}
</script>"""
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8">
<link rel="stylesheet" href="file://{CSS}"><style>{SLIDE_CSS}</style></head>
<body style="--c1:{c1};--c2:{c2};--p:{100 * (idx + 1) / n:.1f}%">{top}<div class="stage">{inner}</div><div class="prog"></div>{fit}</body></html>"""

# ---------------------------------------------------------------- pipeline


def render_pngs(htmls, wd):
    js = WORK / 'shot.js'
    js.write_text("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1920,height:1080}});const list=JSON.parse(require('fs').readFileSync(process.argv[2]));
for(const [h,o] of list){await p.goto('file://'+h);await p.waitForTimeout(80);await p.screenshot({path:o});}
await b.close();})();""")
    lst = wd / 'list.json'
    lst.write_text(json.dumps(htmls))
    subprocess.run(['node', str(js), str(lst)], check=True)


def tts(voice, text, path):
    with wave.open(str(path), 'wb') as w:
        voice.synthesize_wav(text, w)
    with wave.open(str(path)) as w:
        return w.getnframes() / w.getframerate()


def build(tid, voice):
    title, scenes = build_scenes(tid)
    j = json.loads((DATA / f'topic_{tid}.json').read_text()) if (DATA / f'topic_{tid}.json').exists() else {}
    tier = j.get('tier', '')
    wd = WORK / tid
    shutil.rmtree(wd, ignore_errors=True)
    wd.mkdir(parents=True)
    od = OUT / tid
    od.mkdir(parents=True, exist_ok=True)
    n = len(scenes)
    htmls = []
    for i, s in enumerate(scenes):
        hp = wd / f's{i:02}.html'
        hp.write_text(slide_html(tid, title, s, i, n, tier), encoding='utf-8')
        htmls.append([str(hp), str(wd / f's{i:02}.png')])
    render_pngs(htmls, wd)
    PAD0, PAD1 = 0.5, 0.7
    t0 = 0.0
    srt_all, clips, guion = [], [], [f'# Guion del vídeo {tid} · {title}\n',
                                     '> Vídeo generado automáticamente a partir del capítulo (voz sintética Piper).\n']
    for i, s in enumerate(scenes):
        wav = wd / f's{i:02}.wav'
        dur = tts(voice, to_tts(s['say']), wav) + PAD0 + PAD1
        # subtítulos de la escena
        cs = chunks(clean(s['say']))
        tot = sum(len(c) for c in cs) or 1
        t = PAD0
        local = []
        for c in cs:
            d = (dur - PAD0 - PAD1) * len(c) / tot
            local.append((t, t + d, c))
            t += d
        ssrt = wd / f's{i:02}.srt'
        ssrt.write_text(''.join(f'{k + 1}\n{srt_time(a)} --> {srt_time(b)}\n{wrap2(c)}\n\n'
                                for k, (a, b, c) in enumerate(local)), encoding='utf-8')
        srt_all += [(t0 + a, t0 + b, c) for a, b, c in local]
        guion.append(f'\n## Escena {i + 1} · {s.get("head") or s.get("title") or s["kind"]}  ({srt_time(t0)[:8]})\n\n{clean(s["say"])}\n')
        mp4 = wd / f's{i:02}.mp4'
        vf = (f"fade=t=in:st=0:d=0.35,fade=t=out:st={dur - 0.35:.2f}:d=0.35,"
              f"subtitles={ssrt}:force_style='FontName=Inter,FontSize=13,Bold=1,PrimaryColour=&H00FFFFFF,"
              f"BackColour=&H99000000,BorderStyle=4,Outline=0,Shadow=0,MarginV=28,Alignment=2'")
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-framerate', '25', '-i', str(wd / f's{i:02}.png'),
                        '-i', str(wav), '-af', f'adelay={int(PAD0 * 1000)}|{int(PAD0 * 1000)},apad',
                        '-t', f'{dur:.2f}', '-vf', vf, '-c:v', 'libx264', '-preset', 'ultrafast', '-tune', 'stillimage',
                        '-crf', '24', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '96k', '-ar', '44100', '-ac', '1', str(mp4)],
                       check=True)
        clips.append(mp4)
        t0 += dur
    lst = wd / 'concat.txt'
    lst.write_text(''.join(f"file '{c}'\n" for c in clips))
    final = od / f'{tid}_video.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy',
                    '-movflags', '+faststart', str(final)], check=True)
    (od / f'{tid}_video.srt').write_text(''.join(f'{k + 1}\n{srt_time(a)} --> {srt_time(b)}\n{wrap2(c)}\n\n'
                                                 for k, (a, b, c) in enumerate(srt_all)), encoding='utf-8')
    (od / 'guion.md').write_text(''.join(guion), encoding='utf-8')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(wd / 's00.png'), '-vf', 'scale=1280:-1',
                    '-q:v', '3', str(od / f'{tid}_miniatura.jpg')], check=True)
    print(f'{tid}: {len(scenes)} escenas, {t0 / 60:.1f} min → {final.relative_to(ROOT)}', flush=True)
    return dict(topic=tid, title=title, file=f'11_VIDEOS/{tid}/{tid}_video.mp4',
                srt=f'11_VIDEOS/{tid}/{tid}_video.srt', thumb=f'11_VIDEOS/{tid}/{tid}_miniatura.jpg',
                minutes=round(t0 / 60, 1), scenes=len(scenes))


def main():
    from piper import PiperVoice
    voice = PiperVoice.load(VOICE)
    ids = sys.argv[1:] or sorted(p.stem for p in CH.glob('*.html'))
    WORK.mkdir(parents=True, exist_ok=True)
    idx_path = OUT / 'videos_index.json'
    for tid in ids:
        try:
            r = build(tid, voice)
        except Exception as e:  # noqa
            print(f'{tid}: ERROR {e}', flush=True)
            continue
        import fcntl
        with open(OUT / '.idx.lock', 'w') as lk:
            fcntl.flock(lk, fcntl.LOCK_EX)
            idx = json.loads(idx_path.read_text()) if idx_path.exists() else {}
            idx[tid] = r
            idx_path.write_text(json.dumps(idx, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
