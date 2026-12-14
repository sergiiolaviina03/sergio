#!/usr/bin/env python3
"""Motor de producción del curso. Uso: build.py <carpeta_tema> [--audio] [--frames] [--video] [--docs]
Lee <carpeta_tema>/content.py (SCENES, UNITS) y produce salida/ con mp4, srt, vtt, guion, índice, matriz."""
import sys, json, subprocess, importlib.util, wave, re, csv, html, hashlib
from pathlib import Path
import numpy as np
ENG = Path(__file__).parent
sys.path.insert(0, str(ENG))
import tts

SR = 16000
GAP = 0.40      # silencio entre frases
LEAD = 0.8      # silencio al inicio de cada escena
TRANS = 8       # fotogramas de transición
TDUR = 0.05     # s por fotograma de transición


def load(topic):
    spec = importlib.util.spec_from_file_location('content', Path(topic) / 'content.py')
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    return m


def shows_of(items):
    s = set()
    def rec(o):
        if isinstance(o, dict):
            for k, v in o.items():
                if k in ('show', 'ashow', 'hide') and isinstance(v, int): s.add(v)
                else: rec(v)
        elif isinstance(o, list):
            for x in o: rec(x)
        elif isinstance(o, str):
            for mm in re.finditer(r'data-(?:show|hide|draw)="(\d+)"', o): s.add(int(mm.group(1)))
    rec(items); return s


def timeline(M, out):
    """sintetiza cada frase, calcula tiempos y ensambla la pista de audio"""
    tl = []; t = 0.0; chunks = []
    sil = lambda d: np.zeros(int(d * SR), dtype=np.int16)
    for si, S in enumerate(M.SCENES):
        S['id'] = f's{si:02d}'
        t_scene = t
        chunks.append(sil(LEAD)); t += LEAD
        vis = shows_of(S['items'])
        for bi, B in enumerate(S['beats']):
            f, d = tts.synth(B['say'])
            with wave.open(str(f)) as w:
                assert w.getframerate() == SR, w.getframerate()
                a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16)
            pause = float(B.get('pause', 0))
            tail = GAP + pause
            chunks.append(a); chunks.append(sil(tail))
            tl.append(dict(si=si, bi=bi, t0=t, d=d, gap=GAP, pause=pause, vis=bi in vis))
            t += d + tail
        S['_t0'] = t_scene; S['_t1'] = t
    audio = np.concatenate(chunks)
    raw = out / 'audio_raw.wav'
    with wave.open(str(raw), 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(audio.tobytes())
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(raw), '-af',
                    'highpass=f=70,aresample=44100,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,'
                    'equalizer=f=3200:t=q:w=1.2:g=2,loudnorm=I=-16:TP=-1.5:LRA=9',
                    '-ar', '44100', str(out / 'audio.wav')], check=True)
    return tl, t


def plan_frames(M, tl, out):
    plan = []; seq = []  # seq: (file, duration)
    last_scene = -1
    for e in tl:
        S = M.SCENES[e['si']]; sid = S['id']; bi = e['bi']
        if e['si'] != last_scene:
            plan.append(dict(scene=sid, beat=-1, frac=1, pause=False, out=f'{sid}_lead.jpg'))
            seq.append((f'{sid}_lead.jpg', LEAD)); last_scene = e['si']
        total = e['d'] + e['gap'] + e['pause']
        speak = e['d'] + e['gap']
        used = 0.0
        if e['vis']:
            for k in range(TRANS):
                n = f'{sid}_b{bi}_t{k}.jpg'
                plan.append(dict(scene=sid, beat=bi, frac=(k + 1) / TRANS, pause=False, out=n))
                seq.append((n, TDUR)); used += TDUR
        n = f'{sid}_b{bi}_h.jpg'
        plan.append(dict(scene=sid, beat=bi, frac=1, pause=False, out=n))
        seq.append((n, max(0.05, speak - used)))
        if e['pause'] > 0:
            n = f'{sid}_b{bi}_p.jpg'
            plan.append(dict(scene=sid, beat=bi, frac=1, pause=True, out=n))
            seq.append((n, e['pause']))
    return plan, seq


def srt_time(t, sep=','):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{s:06.3f}'.replace('.', sep)


def subtitles(M, tl, out):
    cues = []
    for e in tl:
        text = M.SCENES[e['si']]['beats'][e['bi']]['say']
        parts = re.split(r'(?<=[.;:?!])\s+', text)
        pieces = []
        for p in parts:
            while len(p) > 95:
                cut = p.rfind(', ', 0, 90)
                if cut < 30: cut = p.rfind(' ', 0, 90)
                pieces.append(p[:cut + 1].strip()); p = p[cut + 1:].strip()
            pieces.append(p)
        tot = sum(len(x) for x in pieces); t = e['t0']
        for p in pieces:
            dd = e['d'] * len(p) / tot
            cues.append((t, t + dd, p)); t += dd
    with open(out / 'subtitulos.srt', 'w', encoding='utf8') as f, open(out / 'subtitulos.vtt', 'w', encoding='utf8') as g:
        g.write('WEBVTT\n\n')
        for i, (a, b, p) in enumerate(cues, 1):
            f.write(f'{i}\n{srt_time(a)} --> {srt_time(b)}\n{p}\n\n')
            g.write(f'{srt_time(a, ".")} --> {srt_time(b, ".")}\n{p}\n\n')


def docs(M, tl, out, topic, total):
    topic = Path(topic)
    # chapters
    with open(out / 'chapters.ffmeta', 'w', encoding='utf8') as f:
        f.write(';FFMETADATA1\n')
        for S in M.SCENES:
            f.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={int(S['_t0']*1000)}\nEND={int(S['_t1']*1000)}\ntitle={S.get('chapter_title', S['title'])}\n")
    def fmt(t): return f'{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d}'
    with open(out / 'indice_marcas_temporales.md', 'w', encoding='utf8') as f:
        f.write(f'# {M.TITLE} — Índice con marcas temporales\n\nDuración total: {fmt(total)}\n\n| Tiempo | Sección |\n|---|---|\n')
        for S in M.SCENES: f.write(f"| {fmt(S['_t0'])} | {S.get('chapter_title', S['title'])} |\n")
    # guion
    with open(out / 'guion_narracion.md', 'w', encoding='utf8') as f:
        f.write(f'# {M.TITLE} — Guion íntegro de la narración\n\n')
        for S in M.SCENES:
            f.write(f"\n## [{fmt(S['_t0'])}] {S.get('chapter_title', S['title'])}\n\n")
            for B in S['beats']:
                tag = f" `[{', '.join(B['src'])}]`" if B.get('src') else ''
                f.write(f"- {B['say']}{tag}" + (f"  *(pausa {B['pause']:g} s para apuntar)*" if B.get('pause') else '') + '\n')
    # matriz de cobertura
    ref = {}
    for S in M.SCENES:
        for bi, B in enumerate(S['beats']):
            for u in B.get('src', []):
                ref.setdefault(u, []).append((S, bi, B))
    rows = []; missing = []
    for u in M.UNITS:
        uid, page, concept, info, visual = u
        hits = ref.get(uid, [])
        if hits:
            S, bi, B = hits[0]
            rows.append([uid, page, concept, info, f"{S['id']} · {S.get('chapter_title', S['title'])} @ {fmt(S['_t0'])}",
                         B['say'][:160] + ('…' if len(B['say']) > 160 else ''), visual, 'INCORPORADO'])
        else:
            missing.append(uid); rows.append([uid, page, concept, info, '', '', visual, 'PENDIENTE'])
    with open(out / 'matriz_cobertura.csv', 'w', encoding='utf8', newline='') as f:
        w = csv.writer(f); w.writerow(['ID', 'Página', 'Concepto', 'Información que debe explicarse', 'Escena', 'Fragmento de narración', 'Recurso visual', 'Estado']); w.writerows(rows)
    with open(out / 'matriz_cobertura.md', 'w', encoding='utf8') as f:
        f.write(f'# {M.TITLE} — Matriz de cobertura\n\nUnidades: {len(M.UNITS)} · Incorporadas: {len(M.UNITS)-len(missing)} · Pendientes: {len(missing)}\n\n')
        f.write('| ID | Pág. | Concepto | Escena | Recurso visual | Estado |\n|---|---|---|---|---|---|\n')
        for r in rows: f.write(f'| {r[0]} | {r[1]} | {r[2]} | {r[4]} | {r[6]} | {r[7]} |\n')
    # mnemotecnias
    if hasattr(M, 'MNEMO'):
        with open(out / 'reglas_mnemotecnicas.md', 'w', encoding='utf8') as f:
            f.write(f'# {M.TITLE} — Reglas mnemotécnicas\n\n')
            for m in M.MNEMO: f.write(f'## {m[0]}\n\n{m[1]}\n\n')
    json.dump(missing, open(out / 'missing.json', 'w'))
    print('PENDIENTES:', missing if missing else 'ninguno')


def main():
    topic = sys.argv[1]; flags = set(sys.argv[2:]) or {'--audio', '--frames', '--video', '--docs'}
    M = load(topic); out = Path(topic) / 'salida'; out.mkdir(exist_ok=True)
    tl, total = timeline(M, out)
    print(f'duración total {total/60:.1f} min · {len(tl)} frases · {len(M.SCENES)} escenas')
    plan, seq = plan_frames(M, tl, out)
    json.dump(M.SCENES, open(out / 'scenes.json', 'w'), ensure_ascii=False)
    json.dump(plan, open(out / 'plan.json', 'w'))
    subtitles(M, tl, out)
    if '--docs' in flags: docs(M, tl, out, topic, total)
    fr = out / 'frames'
    if '--frames' in flags:
        import shutil; shutil.rmtree(fr, ignore_errors=True)
        subprocess.run(['node', str(ENG / 'capture.js'), str(out / 'scenes.json'), str(out / 'plan.json'), str(fr), '3'], check=True, cwd=ENG)
    if '--video' in flags:
        with open(out / 'frames.txt', 'w') as f:
            for n, d in seq: f.write(f"file '{(fr / n).resolve()}'\nduration {d:.4f}\n")
            f.write(f"file '{(fr / seq[-1][0]).resolve()}'\n")
        mp4 = out / f'{M.SLUG}.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(out / 'frames.txt'),
                        '-i', str(out / 'audio.wav'), '-i', str(out / 'subtitulos.srt'), '-i', str(out / 'chapters.ffmeta'),
                        '-map', '0:v', '-map', '1:a', '-map', '2:s', '-map_metadata', '3',
                        '-vf', 'fps=30,format=yuv420p', '-c:v', 'libx264', '-preset', 'medium', '-crf', '20', '-tune', 'stillimage',
                        '-c:a', 'aac', '-b:a', '160k', '-c:s', 'mov_text', '-metadata:s:s:0', 'language=spa',
                        '-movflags', '+faststart', '-shortest', str(mp4)], check=True)
        print('MP4:', mp4)


if __name__ == '__main__':
    main()
