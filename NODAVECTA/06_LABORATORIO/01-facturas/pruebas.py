import json
from openpyxl import load_workbook
from comun.pruebas import CasoDemo

class Facturas(CasoDemo):
    slug = '01-facturas'

    def test_extrae_importes_reales_del_pdf(self):
        self.run_demo()
        f = {x['numero']: x for x in self.csv('registro_facturas.csv')}
        self.assertEqual(set(f), {'PS-2026-0412', 'LN/118', 'SI-77', 'AM-2201'})
        self.assertEqual(f['PS-2026-0412']['total'], '272,25')

    def test_casos_defectuosos_a_la_cola(self):
        r = self.run_demo()
        self.assertEqual(self.ids(r), {'fra_corrupta.pdf', 'fra_descuadre_90.pdf', 'fra_escaneada.pdf', 'fra_nif_erroneo_5.pdf', 'fra_papeleria_0412_copia.pdf'})
        self.assertTrue(r['ok'])

    def test_idempotente(self):
        self.run_demo(); antes = (self.salida / 'registro_facturas.csv').read_text()
        r = self.run_demo()
        self.assertEqual(antes, (self.salida / 'registro_facturas.csv').read_text())
        self.assertIn('4 ya estaban', r['mensaje'])

    def test_aprobacion_humana_y_duplicado_no_aprobable(self):
        self.run_demo()
        self.decide('fra_descuadre_90.pdf')
        r = self.run_demo()
        self.assertNotIn('fra_descuadre_90.pdf', self.ids(r))
        self.assertIn('MS-90', (self.salida / 'registro_facturas.csv').read_text(encoding='utf-8-sig'))
        with self.assertRaises(ValueError):
            self.decide('fra_papeleria_0412_copia.pdf')

    def test_excel_con_formulas_y_registro_jsonl(self):
        self.run_demo()
        ws = load_workbook(self.salida / 'registro_facturas.xlsx')['Facturas']
        self.assertTrue(str(ws.cell(ws.max_row, 8).value).startswith('=SUM('))
        for linea in (self.salida / 'registro.jsonl').read_text().splitlines():
            self.assertIn('ts', json.loads(linea))

    def test_entrada_sin_pdf(self):
        for p in self.entrada.iterdir():
            p.unlink()
        self.assertFalse(self.run_demo()['ok'])
