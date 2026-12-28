"""Recuperación BM25 en castellano, sin dependencias. La usan las demos 07 y 15."""
import math, re
from collections import Counter
from comun.base import norm

VACIAS = set('a al algo ante antes como con contra cual cuando de del desde donde dos el ella ellas ellos en entre era es esa ese eso esta estan estar este esto estos fue ha han hasta hay la las le les lo los mas me mi muy no nos o os para pero por porque puede pueden puedo que quien se ser si sin sobre son su sus tambien te tiene tienen tu un una uno unos y ya yo cuanto cuanta cuantos cuantas cuales hace hacer debo debe tengo hola gracias favor'.split())

def raiz(p):
    """Recorte ligero de plurales y terminaciones frecuentes."""
    if len(p) > 6:
        for suf in ('aciones', 'acion', 'amiento', 'imiento', 'ando', 'iendo', 'ados', 'idas', 'idos', 'adas', 'ado', 'ada', 'ido', 'ida', 'ar', 'er', 'ir'):
            if p.endswith(suf) and len(p) - len(suf) >= 4:
                return p[:-len(suf)]
    if len(p) > 4 and p.endswith('es'):
        p = p[:-2]
    elif len(p) > 3 and p.endswith('s'):
        p = p[:-1]
    if len(p) > 4 and p[-1] in 'aoe':
        p = p[:-1]
    return p

def tokens(texto):
    return [raiz(t) for t in re.findall(r'[a-zñ0-9]+', norm(texto)) if t not in VACIAS and len(t) > 1]

class BM25:
    def __init__(self, textos, k1=1.4, b=0.75):
        self.docs = [Counter(tokens(t)) for t in textos]
        self.largos = [sum(d.values()) for d in self.docs]
        self.media = (sum(self.largos) / len(self.largos)) if self.largos else 1
        df = Counter(t for d in self.docs for t in d)
        n = len(self.docs)
        self.idf = {t: math.log(1 + (n - f + .5) / (f + .5)) for t, f in df.items()}
        self.k1, self.b = k1, b

    def buscar(self, consulta, k=3):
        """[(índice, puntuación, cobertura)]; cobertura = fracción de términos informativos presentes (ponderada por idf)."""
        q = list(dict.fromkeys(tokens(consulta)))
        if not q or not self.docs:
            return []
        maximo = max(self.idf.values())
        peso = sum(self.idf.get(t, maximo) for t in q)
        res = []
        for i, d in enumerate(self.docs):
            s = sum(self.idf[t] * d[t] * (self.k1 + 1) / (d[t] + self.k1 * (1 - self.b + self.b * self.largos[i] / self.media)) for t in q if t in d)
            if s > 0:
                res.append((i, round(s, 3), round(sum(self.idf[t] for t in q if t in d) / peso, 3)))
        return sorted(res, key=lambda x: (-x[1], x[0]))[:k]
