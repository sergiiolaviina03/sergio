from datetime import datetime
from comun.pruebas import CasoDemo
from comun.base import cargar_motor

class Incidencias(CasoDemo):
    slug = '06-incidencias'

    def test_plazo_en_horas_laborables(self):
        m = cargar_motor(self.slug)
        # viernes 18/12/2026 17:00 + 4 h => lunes 21 a las 12:00
        self.assertEqual(m.sumar_horas_laborables(datetime(2026, 12, 18, 17), 4), datetime(2026, 12, 21, 12))
        # el 25/12 es festivo
        self.assertEqual(m.sumar_horas_laborables(datetime(2026, 12, 24, 17), 2), datetime(2026, 12, 28, 10))

    def test_escalado_una_sola_vez(self):
        r = self.run_demo()
        self.assertEqual(r['cifras'][2]['n'], '3')
        self.assertEqual(self.run_demo()['cifras'][2]['n'], '0')

    def test_sin_equipo_a_triaje_y_json_roto(self):
        self.assertIn('INC-106', self.ids(self.run_demo()))
        self.escribir('incidencias.json', '{roto')
        self.assertFalse(self.run_demo()['ok'])
