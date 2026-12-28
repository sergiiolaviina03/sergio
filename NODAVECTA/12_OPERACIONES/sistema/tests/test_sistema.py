import csv, http.client, io, os, re, sqlite3, sys, tempfile, threading, unittest, datetime as dt
from pathlib import Path
from urllib.parse import urlencode
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import nucleo as N, demo, app

class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.dir = Path(self.tmp.name); self.bd = self.dir/'t.db'
        N.iniciar(self.bd); self.con = N.conectar(self.bd)
    def tearDown(self): self.con.close(); self.tmp.cleanup()
    def cliente(self, nombre='Prueba'): return N.guardar(self.con, 'clientes', {'nombre': nombre})

class Nucleo(Base):
    def test_noda(self):
        ids = [c['id'] for c in N.CRITERIOS]
        mejor = {c['id']: 1 if c['inverso'] else 5 for c in N.CRITERIOS}
        self.assertEqual(N.indice_noda(mejor), (100, 'Prioridad alta', False))
        self.assertEqual(N.indice_noda({c['id']: 5 if c['inverso'] else 1 for c in N.CRITERIOS})[0], 0)
        self.assertEqual(N.indice_noda(dict.fromkeys(ids, 3))[0], 50)
        self.assertTrue(N.indice_noda(dict(mejor, riesgo=5))[2])
        self.assertIsNone(N.indice_noda({}))

    def test_validacion(self):
        c = self.cliente()
        for mal in ({'nombre': ''}, {'nombre': 'x', 'estado': 'otro'}):
            with self.assertRaises(N.Error): N.guardar(self.con, 'clientes', mal)
        with self.assertRaises(N.Error): N.guardar(self.con, 'contactos', {'cliente_id': 999, 'nombre': 'a'})
        with self.assertRaises(N.Error): N.guardar(self.con, 'seguimientos', {'cliente_id': c, 'asunto': 'a', 'vence': '2027-02-30'})
        self.assertEqual(N.numero('1.234,5'), 1234.5)
        with self.assertRaises(N.Error): N.numero('nan')

    def test_no_borra_con_dependencias(self):
        c = self.cliente(); N.guardar(self.con, 'contactos', {'cliente_id': c, 'nombre': 'a'})
        with self.assertRaises(N.Error): N.borrar(self.con, 'clientes', c)

    def test_presupuesto_numeracion_iva_y_bloqueo(self):
        c = self.cliente()
        a = N.crear_presupuesto(self.con, c, '2027-01-10'); b = N.crear_presupuesto(self.con, c, '2027-02-01')
        N.borrar_presupuesto(self.con, b)
        d = N.crear_presupuesto(self.con, c, '2027-03-01')
        self.assertEqual([N.presupuesto(self.con, i)['numero'] for i in (a, d)], ['NOD-2027-001', 'NOD-2027-003'])
        with self.assertRaises(N.Error): N.cambiar_estado(self.con, a, 'enviado')   # sin líneas
        N.anadir_linea(self.con, a, 'Horas', '3', '33,335')
        p = N.presupuesto(self.con, a)
        self.assertEqual((str(p['base']), str(p['cuota_iva']), str(p['total'])), ('100.01', '21.00', '121.01'))
        N.cambiar_estado(self.con, a, 'enviado')
        with self.assertRaises(N.Error): N.anadir_linea(self.con, a, 'x', 1, 1)
        with self.assertRaises(N.Error): N.borrar_presupuesto(self.con, a)
        N.guardar(self.con, 'clientes', {'nombre': 'Otro nombre'}, c)
        self.assertIn('Prueba', N.html_presupuesto(self.con, a))   # instantánea inmutable

    def test_html_presupuesto_escapa(self):
        c = self.cliente('<img src=x>'); q = N.crear_presupuesto(self.con, c, '2027-01-10')
        N.anadir_linea(self.con, q, '<script>alert(1)</script>', 1, 1)
        h = N.html_presupuesto(self.con, q)
        self.assertNotIn('<script>', h); self.assertNotIn('<img src=x>', h)

    def test_csv_inyeccion_y_vuelta(self):
        for n in ('=1+1', '+34 600', '-x', '@SUM(A1)', '\tz', 'normal; con "comillas"'):
            self.con.execute('INSERT INTO clientes (nombre,estado) VALUES (?,?)', (n, 'activo'))
        data = N.exportar_csv(self.con, 'clientes')
        filas = list(csv.DictReader(io.StringIO(data.decode('utf-8-sig')), delimiter=';'))
        for f in filas: self.assertFalse(f['nombre'].startswith(('=', '+', '-', '@', '\t')), f['nombre'])
        self.assertEqual(N.importar_csv(self.con, 'clientes', data), 6)
        nombres = [r['nombre'] for r in N.filas(self.con, 'SELECT nombre FROM clientes')]
        self.assertEqual(nombres.count('=1+1'), 2)

    def test_csv_todo_o_nada(self):
        with self.assertRaises(N.Error): N.importar_csv(self.con, 'clientes', b'nombre;estado\nBien;activo\n;activo\n')
        self.assertEqual(N.filas(self.con, 'SELECT * FROM clientes'), [])
        with self.assertRaises(N.Error): N.importar_csv(self.con, 'clientes', b'zzz\n1\n')

    def test_copia_y_restauracion(self):
        self.cliente('Antes'); self.con.commit()
        c = N.copia(self.bd, self.dir/'c.db').read_bytes()
        self.cliente('Después'); self.con.commit()
        previa = N.restaurar(self.bd, c, self.dir/'b')
        self.assertTrue(previa.exists())
        self.assertEqual([r['nombre'] for r in N.filas(self.con, 'SELECT nombre FROM clientes')], ['Antes'])
        for mal in (b'no soy una base', b'SQLite format 3\x00basura'):
            with self.assertRaises(N.Error): N.restaurar(self.bd, mal, self.dir/'b')
        otra = self.dir/'o.db'; o = sqlite3.connect(otra); o.execute('CREATE TABLE x(a)'); o.commit(); o.close()
        with self.assertRaises(N.Error): N.restaurar(self.bd, otra.read_bytes(), self.dir/'b')

    def test_restaurar_ignora_disparadores(self):
        self.cliente(); self.con.commit()
        m = self.dir/'m.db'; N.copia(self.bd, m); o = sqlite3.connect(m)
        o.execute('CREATE TRIGGER t AFTER INSERT ON clientes BEGIN DELETE FROM clientes; END'); o.commit(); o.close()
        N.restaurar(self.bd, m.read_bytes(), self.dir/'b')
        self.assertEqual(N.filas(self.con, "SELECT name FROM sqlite_master WHERE type='trigger'"), [])

    def test_demo_rentabilidad_avisos_informe(self):
        precios = {x['id']: x['precio'] for x in N.NEGOCIO['precios']['paquetes']}
        hoy = dt.date(2027, 3, 15); ruta = self.dir/'d.db'; demo.sembrar(ruta, hoy); con = N.conectar(ruta)
        r = {x['nombre']: x for x in N.rentabilidad(con)}['Piloto de facturas']
        self.assertAlmostEqual(r['reales'], 20.5); self.assertAlmostEqual(r['margen'], precios['piloto'] - 20.5*43 - 40)
        self.assertEqual(precios, {'conversacion': 0, 'diagnostico': 550, 'auditoria': 1700, 'piloto': 1900, 'proyecto': 5200})
        a = N.avisos(con, hoy)
        self.assertEqual(len(a['Seguimientos vencidos']), 1); self.assertEqual(len(a['Renovaciones en 60 días o vencidas']), 1)
        self.assertEqual(dict(N.informe(con, '2027-03'))['Cuota recurrente al cierre'], '120,00 €')
        with self.assertRaises(N.Error): N.informe(con, '2027-13')
        self.assertTrue(all('FICTICIO' in x['nombre'] for x in N.filas(con, 'SELECT nombre FROM clientes')))
        con.close()

class Cliente(Base):
    def setUp(self):
        super().setUp()
        self.srv = app.App(self.bd, 0); self.port = self.srv.server_address[1]
        threading.Thread(target=self.srv.serve_forever, daemon=True).start()
        r, b = self.get('/e/clientes/nuevo')
        self.cookie = r.getheader('Set-Cookie').split(';')[0]
        self.csrf = re.search(r'name="csrf" value="(\w+)"', b).group(1)
    def tearDown(self): self.srv.shutdown(); self.srv.server_close(); super().tearDown()
    def pet(self, m, url, body=None, headers=None):
        c = http.client.HTTPConnection('127.0.0.1', self.port, timeout=10)
        c.request(m, url, body, headers or {})
        r = c.getresponse(); d = r.read().decode('utf-8', 'replace'); c.close()
        return r, d
    def get(self, url, **h): return self.pet('GET', url, headers={**({'Cookie': self.cookie} if hasattr(self, 'cookie') else {}), **h})
    def post(self, url, datos, csrf=True, **h):
        if csrf: datos = dict(datos, csrf=self.csrf)
        return self.pet('POST', url, urlencode(datos), {'Cookie': self.cookie, 'Content-Type': 'application/x-www-form-urlencoded', **h})

class Web(Cliente):
    def test_solo_local(self): self.assertEqual(self.srv.server_address[0], '127.0.0.1')
    def test_alta_y_escape(self):
        r, _ = self.post('/e/clientes/nuevo', {'nombre': '<script>x</script>"'})
        self.assertEqual(r.status, 303)
        r, b = self.get('/e/clientes')
        self.assertNotIn('<script>x', b); self.assertIn('&lt;script&gt;', b)
        self.assertIn("default-src 'none'", r.getheader('Content-Security-Policy'))
    def test_csrf_origen_y_host(self):
        self.assertEqual(self.post('/e/clientes/nuevo', {'nombre': 'a'}, csrf=False)[0].status, 403)
        self.assertEqual(self.post('/e/clientes/nuevo', {'nombre': 'a', 'csrf': 'ñ'}, csrf=False)[0].status, 403)
        self.assertEqual(self.post('/e/clientes/nuevo', {'nombre': 'a'}, Origin='http://malo.example')[0].status, 403)
        self.assertEqual(self.get('/', Host='malo.example')[0].status, 403)
        self.assertEqual(N.filas(self.con, 'SELECT * FROM clientes'), [])
    def test_todas_las_paginas(self):
        urls = ['/', '/presupuestos', '/rentabilidad', '/informe', '/datos', '/ajustes'] + [f'/e/{e}' for e in N.ENT] + [f'/e/{e}/nuevo' for e in N.ENT]
        for u in urls: self.assertEqual(self.get(u)[0].status, 200, u)
        self.assertEqual(self.get('/nada')[0].status, 404)
        self.assertEqual(self.get('/e/clientes/99')[0].status, 404)
        self.assertEqual(self.get('/informe?mes=x')[0].status, 400)
    def test_subida_multipart(self):
        lim = 'XX'
        cuerpo = (f'--{lim}\r\nContent-Disposition: form-data; name="csrf"\r\n\r\n{self.csrf}\r\n'
                  f'--{lim}\r\nContent-Disposition: form-data; name="archivo"; filename="c.csv"\r\nContent-Type: text/csv\r\n\r\nnombre;estado\r\nImportada ñ;activo\r\n\r\n--{lim}--\r\n').encode()
        r, b = self.pet('POST', '/e/clientes/importar', cuerpo, {'Cookie': self.cookie, 'Content-Type': f'multipart/form-data; boundary={lim}'})
        self.assertEqual(r.status, 200, b); self.assertEqual(N.filas(self.con, 'SELECT nombre FROM clientes')[0]['nombre'], 'Importada ñ')

class Hostil(Cliente):
    """Fallos reales encontrados al atacar la aplicación."""
    def multipart(self, url, campos, nombre, contenido):
        lim = 'XX'
        b = b''.join(f'--{lim}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode() for k, v in dict(campos, csrf=self.csrf).items())
        b += f'--{lim}\r\nContent-Disposition: form-data; name="archivo"; filename="{nombre}"\r\n\r\n'.encode() + contenido + f'\r\n--{lim}--\r\n'.encode()
        return self.pet('POST', url, b, {'Cookie': self.cookie, 'Content-Type': f'multipart/form-data; boundary={lim}'})

    def test_urls_y_parametros_raros(self):
        for u, esperado in (('/informe/pdf?mes=%EF%BC%92%EF%BC%90%EF%BC%92%EF%BC%96-01', 400), ('//[', 404), ('/e/clientes/999999999999999999999', 404)):
            self.assertIn(self.get(u)[0].status, (esperado, 400, 404), u)
        self.assertEqual(self.get('/e/clientes/999999999999999999999')[0].status, 404)

    def test_csv_hostil(self):
        for mal in (b'nombre;estado\n"' + b'a' * 200_000 + b'";activo\n', b'nombre\x00;estado\n', b'\xff\xfe', b'nombre\n' + b'a\n' * (N.MAX_IMPORTAR + 1)):
            with self.assertRaises(N.Error): N.importar_csv(self.con, 'clientes', mal)
        self.con.commit()
        self.assertEqual(N.filas(self.con, 'SELECT * FROM clientes'), [])

    def test_restaurar_rechaza_datos_que_romperian_la_app(self):
        c = self.cliente(); q = N.crear_presupuesto(self.con, c, '2027-01-10'); N.anadir_linea(self.con, q, 'a', 1, 1); self.con.commit()
        for i, sql in enumerate(("UPDATE lineas SET cantidad='<script>'", "UPDATE presupuestos SET estado='inventado'", "UPDATE presupuestos SET fecha='ayer'",
                                 "UPDATE presupuestos SET instantanea='[]'", "UPDATE clientes SET estado='otro'", "UPDATE clientes SET nombre=x'00ff'")):
            m = self.dir/f'm{i}.db'; N.copia(self.bd, m); o = sqlite3.connect(m); o.execute(sql); o.commit(); o.close()
            with self.assertRaises(N.Error, msg=sql): N.restaurar(self.bd, m.read_bytes(), self.dir/'b')
        self.assertEqual(self.get('/presupuestos')[0].status, 200)

    def test_restaurar_desde_la_web_y_permisos(self):
        self.cliente('Antes'); self.con.commit()
        copia = self.post('/datos/copia', {})
        self.assertEqual(copia[0].status, 200)
        data = N.copia(self.bd, self.dir/'c.db').read_bytes()
        r, b = self.multipart('/datos/restaurar', {'confirmo': 'si'}, 'c.db', data)
        self.assertEqual(r.status, 200, b)
        if os.name == 'posix':
            for f in [self.bd, *(self.dir/'backups').glob('*.db')]: self.assertEqual(f.stat().st_mode & 0o077, 0, f)

    def test_no_se_anaden_lineas_tras_enviar_en_paralelo(self):
        c = self.cliente(); q = N.crear_presupuesto(self.con, c, '2027-01-10'); N.anadir_linea(self.con, q, 'a', 1, 1); self.con.commit()
        linea = lambda: self.post(f'/presupuestos/{q}/linea', {'concepto': 'y', 'cantidad': '1', 'precio': '9'})
        hilos = [threading.Thread(target=linea) for _ in range(12)]
        hilos.insert(6, threading.Thread(target=lambda: self.post(f'/presupuestos/{q}/estado', {'estado': 'enviado'})))
        for h in hilos: h.start()
        for h in hilos: h.join()
        estados = N.presupuesto(self.con, q)
        self.assertEqual(estados['estado'], 'enviado')
        n = len(estados['lineas'])
        linea()
        self.assertEqual(len(N.presupuesto(self.con, q)['lineas']), n)

if __name__ == '__main__': unittest.main()
