import shutil, subprocess, tempfile, unittest
from pathlib import Path
from openpyxl import load_workbook
from comun.pruebas import CasoDemo

class Excel(CasoDemo):
    slug = '04-informes-excel'

    def test_consolida_y_aparta(self):
        r = self.run_demo()
        self.assertEqual(r['cifras'][0]['n'], '62')
        self.assertIn('tienda_sur_danado.xlsx', self.ids(r))
        self.assertIn('tienda_norte.xlsx!23', self.ids(r))

    def test_detalle_sin_celdas_de_relleno(self):
        r = self.run_demo()
        detalle = next(x['detalle'] for x in r['excepciones'] if x['id'] == 'tienda_norte.xlsx!23')
        self.assertEqual(detalle, 'Contenido: 32/11/2026 | Mochila | 1 | 32,00 € | Sergio P.')
        self.assertNotIn('None', str(r['excepciones']))

    def test_informe_con_formulas(self):
        self.run_demo()
        ws = load_workbook(self.salida / 'informe_ventas.xlsx')['Resumen']
        self.assertTrue(ws['B2'].value.startswith('=SUMIFS('))

    @unittest.skipUnless(shutil.which('soffice'), 'LibreOffice no instalado: fórmulas no recalculadas')
    def test_formulas_recalculadas_cuadran(self):
        self.run_demo()
        with tempfile.TemporaryDirectory() as d:
            subprocess.run(['soffice', f'-env:UserInstallation=file://{d}/perfil', '--headless', '--convert-to', 'xlsx', '--outdir', d,
                            str(self.salida / 'informe_ventas.xlsx')], check=True, capture_output=True, timeout=120)
            ws = load_workbook(Path(d) / 'informe_ventas.xlsx', data_only=True)['Resumen']
            control = [ws.cell(i, 2).value for i in range(1, ws.max_row + 1) if str(ws.cell(i, 1).value).startswith('Control')]
            self.assertEqual(control, [0])
            total = sum(float(x['importe'].replace(',', '.')) for x in self.csv('ventas_consolidadas.csv'))
            primero = next(ws.cell(i, 2).value for i in range(2, 20) if ws.cell(i, 1).value == 'Total')
            self.assertAlmostEqual(primero, total, 2)
