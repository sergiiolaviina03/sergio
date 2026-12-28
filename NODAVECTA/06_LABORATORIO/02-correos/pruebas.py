from comun.pruebas import CasoDemo
from comun.base import cargar_motor

class Correos(CasoDemo):
    slug = '02-correos'

    def test_clasificacion(self):
        m = cargar_motor(self.slug)
        self.assertEqual(m.clasificar('Presupuesto', '¿cuánto cuesta?')[0], 'Presupuesto')
        self.assertEqual(m.clasificar('Hola', 'qué tal')[0], 'Sin clasificar')

    def test_fraude_y_rgpd_siempre_a_persona_y_sin_borrador(self):
        r = self.run_demo()
        self.assertTrue({'05.eml', '07.eml', '08.eml', '09_danado.eml'} <= self.ids(r))
        borradores = ''.join(p.read_text(errors='replace') for p in (self.salida / 'borradores').glob('*.eml'))
        self.assertNotIn('direccion.falsa', borradores)
        with self.assertRaises(ValueError):
            self.decide('07.eml')

    def test_idempotente(self):
        self.run_demo(); n = len(list((self.salida / 'borradores').glob('*.eml')))
        r = self.run_demo()
        self.assertEqual(n, len(list((self.salida / 'borradores').glob('*.eml'))))
        self.assertIn('0 borradores nuevos', r['mensaje'])
