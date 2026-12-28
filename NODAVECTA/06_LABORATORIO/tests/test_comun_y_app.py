import http.client, io, re, shutil, sys, threading, unittest, uuid
from pathlib import Path
from urllib.parse import urlencode
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from comun.base import celda_segura, numero, fecha, demos
import app

class Utilidades(unittest.TestCase):
    def test_formulas_neutralizadas(self):
        for mal in ('=1+1', '+cmd', '-2+3', '@SUM(A1)', '\t=1'):
            self.assertTrue(celda_segura(mal).startswith("'"), mal)
        self.assertEqual(celda_segura('-32,00'), '-32,00')

    def test_numeros_y_fechas(self):
        self.assertEqual(numero('1.234,56 €'), 1234.56); self.assertEqual(numero('1.200'), 1200)
        for mal in ('gratis', '', 'nan', '1e9'):
            self.assertRaises(ValueError, numero, mal)
        self.assertEqual(fecha('3 de diciembre de 2026').isoformat(), '2026-12-03')
        self.assertRaises(ValueError, fecha, '32/11/2026')

    def test_quince_demos(self):
        self.assertEqual(len(demos()), 15)

class Web(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = app.TRABAJO
        app.TRABAJO = Path(__file__).resolve().parents[1] / '.trabajo' / f'pruebas-{uuid.uuid4().hex[:6]}'
        cls.srv = app.crear_servidor(0); cls.puerto = cls.srv.server_address[1]
        cls.srv.RequestHandlerClass.log_message = lambda *a: None
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown(); cls.srv.server_close()
        shutil.rmtree(app.TRABAJO, ignore_errors=True); app.TRABAJO = cls.tmp

    def pedir(self, metodo, ruta, cuerpo=None, cab=None):
        c = http.client.HTTPConnection('127.0.0.1', self.puerto, timeout=30)
        c.request(metodo, ruta, cuerpo, cab or {})
        r = c.getresponse(); datos = r.read(); c.close()
        return r.status, datos.decode('utf-8', 'replace'), dict(r.getheaders())

    def post(self, ruta, campos, ficheros=(), token=None):
        limite = 'x' + uuid.uuid4().hex
        b = io.BytesIO()
        for k, v in {'token': token or app.TOKEN, **campos}.items():
            b.write(f'--{limite}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n'.encode() + v.encode() + b'\r\n')
        for nombre, datos in ficheros:
            b.write(f'--{limite}\r\nContent-Disposition: form-data; name="subida"; filename="{nombre}"\r\nContent-Type: application/octet-stream\r\n\r\n'.encode() + datos + b'\r\n')
        b.write(f'--{limite}--\r\n'.encode())
        return self.pedir('POST', ruta, b.getvalue(), {'Content-Type': f'multipart/form-data; boundary={limite}'})

    def test_paginas(self):
        self.assertEqual(self.pedir('GET', '/')[0], 200)
        for s in demos():
            estado, html, cab = self.pedir('GET', f'/demo/{s}')
            self.assertEqual(estado, 200, s)
            self.assertIn("default-src 'none'", cab['Content-Security-Policy'])

    def test_editar_ejecutar_y_escapar(self):
        s = '11-formularios'
        self.pedir('GET', f'/demo/{s}')
        linea = '{"id_envio":"X","nombre":"<script>alert(1)</script>","email":"a@example.com","nif":"12345678Z","cp":"28001","consentimiento":true}\n'
        self.assertEqual(self.post(f'/demo/{s}/ejecutar', {'f:envios.jsonl': linea})[0], 303)
        html = self.pedir('GET', f'/demo/{s}')[1]
        self.assertNotIn('<script>alert', html)
        self.assertIn('&lt;script&gt;alert', html)

    def test_subida_binaria_intacta_y_extension_rechazada(self):
        s = '01-facturas'
        self.pedir('GET', f'/demo/{s}')
        datos = (Path(app.LAB) / s / 'datos' / 'fra_hosting_77.pdf').read_bytes()
        self.assertEqual(self.post(f'/demo/{s}/ejecutar', {}, [('../../nueva.pdf', datos)])[0], 303)
        self.assertEqual((app.TRABAJO / s / 'entrada' / 'nueva.pdf').read_bytes(), datos)
        self.assertEqual(self.post(f'/demo/{s}/ejecutar', {}, [('x.exe', b'MZ')])[0], 400)
        self.assertEqual(self.post(f'/demo/{s}/ejecutar', {}, [('g.pdf', b'0' * (2 * 1024 * 1024 + 1))])[0], 400)
        self.assertFalse((app.TRABAJO / s / 'entrada' / 'g.pdf').exists())

    def test_protecciones(self):
        self.assertEqual(self.post('/demo/02-correos/ejecutar', {}, token='mal')[0], 403)
        self.assertEqual(self.pedir('GET', '/', cab={'Host': 'malo.example'})[0], 400)
        for ruta in ('/salida/02-correos/..%2F..%2F..%2Fapp.py', '/fuente/..%2Fdatos%2Fmarca.json', '/entrada/02-correos/../../motor.py'):
            self.assertEqual(self.pedir('GET', ruta)[0], 404, ruta)
        self.assertEqual(self.pedir('POST', '/demo/02-correos/ejecutar', b'', {'Content-Length': str(10**9)})[0], 413)

    def test_decidir_desde_la_web(self):
        s = '14-aprobaciones'
        self.pedir('GET', f'/demo/{s}')
        self.post(f'/demo/{s}/ejecutar', {})
        self.assertEqual(self.post(f'/demo/{s}/decidir', {'id': 'S-002', 'accion': 'aprobar'})[0], 303)
        self.assertIn('decisión de Iván', self.pedir('GET', f'/demo/{s}')[1])
        self.assertEqual(self.post(f'/demo/{s}/decidir', {'id': 'no-existe', 'accion': 'aprobar'})[0], 400)
