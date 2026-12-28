"""Ejecuta las 15 demos desde cero. Uso: python3 run_all.py [NN-slug ...] [--conservar]"""
import shutil, sys
from comun.base import LAB, demos, ejecutar

def main(args):
    conservar = '--conservar' in args
    elegidas = [a for a in args if not a.startswith('--')] or demos()
    fallos = 0
    for slug in elegidas:
        if not conservar:
            shutil.rmtree(LAB / slug / 'salidas', ignore_errors=True)
        r = ejecutar(slug)
        fallos += not r['ok']
        print(f"{'OK ' if r['ok'] else 'MAL'} {slug:26} {r['ms']:5} ms  pendientes={r['pendientes']:2} errores={r['errores']}  {r['mensaje']}")
    return 1 if fallos else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
