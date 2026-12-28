import pdfplumber
from comun.pruebas import CasoDemo

class Presupuestos(CasoDemo):
    slug = '03-presupuestos'

    def test_calculo_en_el_pdf(self):
        self.run_demo()
        pdf = next(self.salida.glob('P-*.pdf'))
        with pdfplumber.open(pdf) as p:
            t = p.pages[0].extract_text()
        base = 6 * 129 + 3 * 210 + 6 * 35
        self.assertIn(f'{base * 1.21:,.2f}'.replace(',', 'x').replace('.', ',').replace('x', '.'), t)

    def test_margen_bajo_requiere_aprobacion_y_se_emite_tras_aprobar(self):
        r = self.run_demo()
        self.assertIn('sol_002.txt', self.ids(r))
        self.assertEqual(len(list(self.salida.glob('P-*.pdf'))), 1)
        self.decide('sol_002.txt'); self.run_demo()
        self.assertEqual(len(list(self.salida.glob('P-*.pdf'))), 2)

    def test_idempotente_y_versiona_si_cambia(self):
        self.run_demo(); self.run_demo()
        self.assertEqual(len(list(self.salida.glob('P-*.pdf'))), 1)
        t = (self.entrada / 'sol_001.txt').read_text().replace('6 x Silla', '7 x Silla')
        self.escribir('sol_001.txt', t); self.run_demo()
        self.assertEqual(sorted(p.name[-6:] for p in self.salida.glob('P-*.pdf')), ['v1.pdf', 'v2.pdf'])

    def test_tarifa_corrupta(self):
        self.escribir('tarifa.csv', 'codigo;concepto;precio;coste\nA;B;abc;1\n')
        r = self.run_demo()
        self.assertFalse(r['ok']); self.assertIn('línea 2', r['mensaje'])
