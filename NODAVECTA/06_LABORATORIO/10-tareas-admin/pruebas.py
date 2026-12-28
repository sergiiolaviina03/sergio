import hashlib
from comun.pruebas import CasoDemo

class Archivo(CasoDemo):
    slug = '10-tareas-admin'

    def test_archiva_copias_sin_tocar_originales(self):
        antes = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in self.entrada.iterdir()}
        r = self.run_demo()
        self.assertEqual(antes, {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in self.entrada.iterdir()})
        archivados = [p for p in (self.salida / 'archivo').rglob('*') if p.is_file()]
        self.assertEqual(len(archivados), 5)
        self.assertEqual(self.ids(r), {'notas sueltas.txt', 'roto.pdf'})

    def test_idempotente(self):
        self.run_demo(); r = self.run_demo()
        self.assertIn('5 ya estaban', r['mensaje'])

    def test_vencimientos(self):
        self.run_demo()
        self.assertEqual({x['entidad'] for x in self.csv('vencimientos.csv')}, {'Comunidad Supuesta', 'Aseguradora de Muestra', 'Locales Inventados'})
