import sys; sys.path.insert(0,'/home/user/sergio/curso_vet_II/engine'); sys.path.insert(0,'/home/user/sergio/curso_vet_II/T1_Degeneracion_valvular_cronica')
from units import UNITS
TITLE='T1 · Degeneración valvular crónica'; SLUG='T1_Degeneracion_valvular_cronica'
import p1
parts=[p1]
for _n in ('p2','p3','p4'):
    try: parts.append(__import__(_n))
    except ModuleNotFoundError: pass
SCENES=[]
for p in parts:
    SCENES += [s.build() for s in p.scenes()]
try:
    from mnemo import MNEMO
except Exception: MNEMO=[]
