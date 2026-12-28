from comun.pruebas import CasoDemo

class Conciliacion(CasoDemo):
    slug = '09-conciliacion'

    def test_casa_referencia_nombre_y_grupo(self):
        self.run_demo()
        c = {x['factura(s)']: x['método'] for x in self.csv('conciliados.csv')}
        self.assertEqual(c['F-101'], 'referencia e importe')
        self.assertEqual(c['F-103 + F-104'], 'cobro agrupado')

    def test_dudas_requieren_persona(self):
        r = self.run_demo()
        self.assertEqual(self.ids(r), {'M005', 'M007', 'M008'})
        self.decide('M005'); self.decide('M008', 'rechazar')
        r = self.run_demo()
        self.assertEqual(self.ids(r), {'M007'})
        self.assertIn('F-105', (self.salida / 'conciliados.csv').read_text(encoding='utf-8-sig'))
        self.assertNotIn('F-108', (self.salida / 'conciliados.csv').read_text(encoding='utf-8-sig'))

    def test_columnas_ausentes(self):
        self.escribir('extracto.csv', 'a;b\n1;2\n')
        self.assertFalse(self.run_demo()['ok'])
