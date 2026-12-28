import pdfplumber
from comun.pruebas import CasoDemo

class Informe(CasoDemo):
    slug = '12-informe-direccion'

    def test_cifras_cuadran_con_el_origen(self):
        r = self.run_demo()
        esperado = sum(float(x['importe'].replace('.', '').replace(',', '.')) for x in __import__('comun.base').base.leer_csv(self.entrada / 'ventas.csv') if x['fecha'].endswith('/12/2026'))
        self.assertIn(f'{esperado:,.0f}'.replace(',', '.'), r['cifras'][0]['n'])
        with pdfplumber.open(self.salida / 'informe_2026-12.pdf') as p:
            texto = p.pages[0].extract_text()
        self.assertIn('Ventas del mes', texto); self.assertIn('Las ventas caen', texto)

    def test_filas_malas_excluidas_y_avisadas(self):
        self.assertEqual(self.ids(self.run_demo()), {'ventas.csv:38', 'cobros.csv:6'})
