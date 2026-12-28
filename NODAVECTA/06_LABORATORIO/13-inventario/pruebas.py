from comun.pruebas import CasoDemo

class Inventario(CasoDemo):
    slug = '13-inventario'

    def test_pedido_grande_requiere_aprobacion(self):
        r = self.run_demo()
        pid = next(f[0] for f in self.filas(r) if f[4] == 'Pendiente de aprobación')
        self.assertFalse((self.salida / f'{pid}.pdf').exists())
        self.decide(pid); self.run_demo()
        self.assertTrue((self.salida / f'{pid}.pdf').exists())

    def test_stock_negativo_no_genera_pedido(self):
        r = self.run_demo()
        self.assertIn('CAN-70', self.ids(r))
        self.assertEqual(next(f[6] for f in self.filas(r, 1) if f[0] == 'CAN-70'), '0')

    def test_stock_calculado(self):
        self.escribir('movimientos.csv', 'fecha;sku;tipo;cantidad\n01/11/2026;BIS-10;salida;100\n02/11/2026;BIS-10;entrada;50\n')
        r = self.run_demo()
        self.assertEqual(next(f[2] for f in self.filas(r, 1) if f[0] == 'BIS-10'), '350')
