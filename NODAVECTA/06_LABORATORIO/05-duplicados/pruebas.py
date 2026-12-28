from comun.pruebas import CasoDemo

class Duplicados(CasoDemo):
    slug = '05-duplicados'

    def test_une_seguros_y_pregunta_dudosos(self):
        r = self.run_demo()
        self.assertIn('C007+C008', self.ids(r))
        ids = {x['id'] for x in self.csv('clientes_propuesta.csv')}
        self.assertTrue({'C001', 'C003', 'C007', 'C008'} <= ids)
        self.assertNotIn('C002', ids)
        self.decide('C007+C008'); self.run_demo()
        self.assertNotIn('C008', {x['id'] for x in self.csv('clientes_propuesta.csv')})

    def test_no_modifica_original_y_neutraliza_formulas(self):
        antes = (self.entrada / 'clientes.csv').read_bytes()
        self.run_demo()
        self.assertEqual(antes, (self.entrada / 'clientes.csv').read_bytes())
        nombres = [x['nombre'] for x in self.csv('clientes_propuesta.csv')]
        self.assertTrue(any(n.startswith("'=HYPERLINK") for n in nombres))

    def test_csv_vacio(self):
        self.escribir('clientes.csv', '')
        self.assertFalse(self.run_demo()['ok'])
