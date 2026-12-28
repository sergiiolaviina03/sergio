"""Base de las pruebas: cada prueba trabaja sobre una copia temporal de los datos."""
import shutil, tempfile, unittest
from pathlib import Path
from comun.base import LAB, ejecutar, decidir, leer_csv

class CasoDemo(unittest.TestCase):
    slug = None

    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.entrada = Path(self._tmp.name) / 'entrada'
        self.salida = Path(self._tmp.name) / 'salidas'
        shutil.copytree(LAB / self.slug / 'datos', self.entrada)

    def run_demo(self):
        return ejecutar(self.slug, self.entrada, self.salida)

    def decide(self, id_, accion='aprobar', nota=''):
        decidir(self.salida, id_, accion, nota)

    def csv(self, nombre):
        return leer_csv(self.salida / nombre)

    def ids(self, r):
        return {x['id'] for x in r['excepciones']}

    def filas(self, r, i=0):
        return r['tablas'][i]['filas']

    def escribir(self, nombre, contenido):
        p = self.entrada / nombre
        p.write_bytes(contenido) if isinstance(contenido, bytes) else p.write_text(contenido, encoding='utf-8')
