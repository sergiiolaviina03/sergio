import hashlib, wave, os, sys
from pathlib import Path
from piper import PiperVoice, SynthesisConfig
MODEL=Path(__file__).parent/'voz'/'es_ES-carlfm-x_low.onnx'
CACHE=Path(__file__).parent/'.tts_cache'; CACHE.mkdir(exist_ok=True)
import re
PRON=[(r'AI[-/ ]Ao','atrio izquierdo aorta'),(r'\bAI\b','atrio izquierdo'),(r'\bAo\b','aorta'),(r'\bVHS\b','uve hache ese'),(r'\bLVIDDN\b','ele uve i de de ene'),
 (r'\bSRR\b','ese erre erre'),(r'\bRRR\b','erre erre erre'),(r'\bDVC\b','de uve ce'),(r'\bICC\b','i ce ce'),(r'\bTEER\b','ter'),(r'\bADH\b','a de hache'),
 (r'\bQRS\b','cu erre ese'),(r'\bECG\b','e ce ge'),(r'\bCa\b','ce a'),(r'\bCc\b','ce ce'),(r'\bDa\b','de a'),(r'\bDc\b','de ce'),(r'V-Clamp','uve clamp'),
 (r'AeroDawg','aerodog'),(r'\bACVIM\b','a ce uve i eme'),(r'\bIECA\b','ieca'),(r'\bRx\b','radiografía'),(r'µg','microgramos')]
def prep(t):
    for a,b in PRON: t=re.sub(a,b,t)
    return t
_voice=None
def voice():
    global _voice
    if _voice is None: _voice=PiperVoice.load(str(MODEL))
    return _voice
CFG=dict(length_scale=1.10, noise_scale=0.55, noise_w_scale=0.7, sentence_silence=0.28)
def synth(text):
    text=prep(text)
    h=hashlib.sha1((text+repr(CFG)).encode()).hexdigest()[:16]
    f=CACHE/f'{h}.wav'
    if not f.exists():
        with wave.open(str(f),'wb') as w:
            voice().synthesize_wav(text,w,syn_config=SynthesisConfig(**CFG))
    with wave.open(str(f)) as w: d=w.getnframes()/w.getframerate()
    return f,d
