#!/usr/bin/env python3
"""Genera el podcast (2 voces) a partir de content/podcast/episodio_<n>.json.

A = Lucía (Piper es_ES-sharvard-medium, voz F), B = Dani (Piper es_ES-davefx-medium).
Pausas naturales variables, ligera panorámica estéreo, sintonía sintetizada, normalización de volumen.
Salida: 11_VIDEOS/podcast/episodio_<n>.mp3 + transcripcion_<n>.md + podcast_index.json
"""
import json, os, random, re, subprocess, sys, wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'content' / 'podcast'
OUT = ROOT / '11_VIDEOS' / 'podcast'
VD = Path(os.environ.get('VMM_VOICES', '/tmp/claude-0/s/646825454874/scratchpad/voices'))
WORK = Path(os.environ.get('VMM_WORK', '/tmp/claude-0/s/646825454874/scratchpad')) / 'pod'
SR = 22050


def tts_clean(t):
    t = re.sub(r'[«»"“”]', '', t)
    t = t.replace('→', ', ').replace('%', ' por ciento').replace('≥', ' mayor o igual que ').replace('/', ' o ')
    t = re.sub(r'\(([^)]*)\)', r', \1,', t)
    return re.sub(r'\s+', ' ', t).strip()


def synth(voice, cfg, text, path):
    with wave.open(str(path), 'wb') as w:
        voice.synthesize_wav(text, w, syn_config=cfg)


def jingle(path, dur=4.0):
    # acorde suave (Do mayor 9) con ataque y caída lentos
    expr = '+'.join(f'{a}*sin(2*PI*{f}*t)' for f, a in [(261.6, .16), (329.6, .12), (392.0, .12), (587.3, .07), (130.8, .14)])
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', f"aevalsrc='{expr}':s={SR}:d={dur}",
                    '-af', f'afade=t=in:d=0.6,afade=t=out:st={dur - 1.8}:d=1.8,aecho=0.8:0.6:60:0.3', '-ac', '1', str(path)], check=True)


def main():
    from piper import PiperVoice, SynthesisConfig
    vA = PiperVoice.load(str(VD / 'es_ES-sharvard-medium.onnx'))
    vB = PiperVoice.load(str(VD / 'es_ES-davefx-medium.onnx'))
    cA = SynthesisConfig(speaker_id=1, length_scale=0.93, noise_scale=0.7, noise_w_scale=0.85)
    cB = SynthesisConfig(length_scale=0.95, noise_scale=0.7, noise_w_scale=0.85)
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    jingle(WORK / 'jingle.wav')
    eps = sorted(SRC.glob('episodio_*.json')) if len(sys.argv) < 2 else [SRC / f'episodio_{n}.json' for n in sys.argv[1:]]
    idx_p = OUT / 'podcast_index.json'
    idx = json.loads(idx_p.read_text()) if idx_p.exists() else {}
    rnd = random.Random(7)
    for ep in eps:
        d = json.loads(ep.read_text(encoding='utf-8'))
        n = d['n']
        wd = WORK / f'ep{n}'
        wd.mkdir(exist_ok=True)
        parts = [str(WORK / 'jingle.wav')]
        prev = None
        md = [f"# Episodio {n} · {d['title']}\n\n> Podcast generado con voces sintéticas (Lucía y Dani) a partir de los apuntes del proyecto.\n"]
        for i, tr in enumerate(d['turns']):
            txt = tts_clean(tr['t'])
            if not txt:
                continue
            f = wd / f't{i:03}.wav'
            synth(vA if tr['s'] == 'A' else vB, cA if tr['s'] == 'A' else cB, txt, f)
            # pausa: más corta si contesta el mismo hilo, más larga tras pregunta o cambio de tema
            gap = rnd.uniform(0.18, 0.38) if prev != tr['s'] else rnd.uniform(0.35, 0.55)
            if txt.endswith('?'):
                gap += 0.15
            if re.match(r'^(Vale|Bueno|Pasamos|Siguiente|Y ahora|Cambiamos)', txt):
                gap += 0.35
            sil = wd / f's{i:03}.wav'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono', '-t', f'{gap:.2f}', str(sil)], check=True)
            # panorámica: Lucía algo a la izquierda, Dani algo a la derecha
            pan = wd / f'p{i:03}.wav'
            pf = 'pan=stereo|c0=0.62*c0|c1=0.38*c0' if tr['s'] == 'A' else 'pan=stereo|c0=0.40*c0|c1=0.60*c0'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(f), '-af', f'aresample={SR},{pf}', str(pan)], check=True)
            parts += [str(sil), str(pan)]
            prev = tr['s']
            md.append(f"\n**{'Lucía' if tr['s'] == 'A' else 'Dani'}:** {tr['t']}\n")
        parts.append(str(WORK / 'jingle.wav'))
        lst = wd / 'list.txt'
        # todo a estéreo homogéneo antes de concatenar
        norm = []
        for k, p in enumerate(parts):
            q = wd / f'n{k:04}.wav'
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', p, '-ar', str(SR), '-ac', '2', str(q)], check=True)
            norm.append(q)
        lst.write_text(''.join(f"file '{q}'\n" for q in norm))
        mp3 = OUT / f'episodio_{n}.mp3'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst),
                        '-af', 'highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:attack=15:release=200,loudnorm=I=-16:TP=-1.5:LRA=9',
                        '-ar', '44100', '-ac', '1', '-c:a', 'libmp3lame', '-b:a', '48k', str(mp3)], check=True)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', str(mp3)],
                                   capture_output=True, text=True).stdout)
        (OUT / f'transcripcion_{n}.md').write_text(''.join(md), encoding='utf-8')
        idx[str(n)] = {'n': n, 'title': d['title'], 'block': d.get('block'), 'file': f'11_VIDEOS/podcast/episodio_{n}.mp3',
                       'minutes': round(dur / 60, 1), 'transcript': f'11_VIDEOS/podcast/transcripcion_{n}.md'}
        idx_p.write_text(json.dumps(idx, ensure_ascii=False, indent=1))
        print(f'Episodio {n}: {dur / 60:.1f} min → {mp3.relative_to(ROOT)}', flush=True)


if __name__ == '__main__':
    main()
