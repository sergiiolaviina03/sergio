"""Carga las pruebas de cada demo (NN-slug/pruebas.py; los guiones impiden importarlas como paquete)."""
import importlib.util, sys, unittest
from pathlib import Path
LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

def load_tests(loader, suite, pattern):
    total = unittest.TestSuite()
    for p in sorted(LAB.glob('[0-9][0-9]-*/pruebas.py')):
        nombre = 'pruebas_' + p.parent.name.replace('-', '_')
        spec = importlib.util.spec_from_file_location(nombre, p)
        mod = importlib.util.module_from_spec(spec); sys.modules[nombre] = mod
        spec.loader.exec_module(mod)
        total.addTests(loader.loadTestsFromModule(mod))
    return total
