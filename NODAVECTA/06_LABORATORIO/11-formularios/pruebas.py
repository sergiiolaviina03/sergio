from comun.pruebas import CasoDemo
from comun.base import nif_valido, iban_valido, iban_ficticio, dni_ficticio, cif_ficticio

class Formularios(CasoDemo):
    slug = '11-formularios'

    def test_validadores(self):
        self.assertTrue(nif_valido('12345678Z')); self.assertFalse(nif_valido('12345678A'))
        self.assertTrue(nif_valido(cif_ficticio(1234567))); self.assertTrue(nif_valido(dni_ficticio(7)))
        self.assertTrue(iban_valido(iban_ficticio(99))); self.assertFalse(iban_valido('ES0000000000000000000000'))

    def test_resultados(self):
        r = self.run_demo()
        estados = [f[3] for f in self.filas(r)]
        self.assertEqual((estados.count('Aceptado'), estados.count('Repetido'), estados.count('Spam'), estados.count('Error')), (2, 1, 1, 1))
        self.assertIn('W-5', self.ids(r))

    def test_idempotente(self):
        self.run_demo(); n = len(self.csv('altas.csv'))
        r = self.run_demo()
        self.assertEqual(n, len(self.csv('altas.csv'))); self.assertIn('0 altas nuevas', r['mensaje'])
