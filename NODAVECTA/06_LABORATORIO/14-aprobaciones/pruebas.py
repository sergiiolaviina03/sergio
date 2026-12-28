import json
from comun.pruebas import CasoDemo
from comun.base import cargar_motor

class Aprobaciones(CasoDemo):
    slug = '14-aprobaciones'

    def estado(self, r, sid):
        return next(f[5] for f in self.filas(r) if f[0] == sid)

    def test_reglas_y_separacion_de_funciones(self):
        r = self.run_demo()
        self.assertEqual((self.estado(r, 'S-001'), self.estado(r, 'S-005'), self.estado(r, 'S-006')), ('Aprobada', 'Devuelta', 'Rechazada'))
        motivo = next(f[6] for f in self.filas(r) if f[0] == 'S-004')  # Rosa no puede aprobarse a sí misma
        self.assertIn('Carmen', motivo)

    def test_decision_y_cadena(self):
        self.run_demo(); self.decide('S-002', 'aprobar', 'ok'); r = self.run_demo()
        self.assertEqual(self.estado(r, 'S-002'), 'Aprobada')
        cadena = [json.loads(l) for l in (self.salida / 'auditoria.jsonl').read_text().splitlines()]
        m = cargar_motor(self.slug)
        self.assertTrue(m.verificar(cadena))
        cadena[1]['importe'] = 1
        self.assertFalse(m.verificar(cadena))

    def test_manipulacion_del_estado_detiene(self):
        self.run_demo()
        p = self.salida / 'estado.json'; d = json.loads(p.read_text())
        d['auditoria'][0]['importe'] = 9999; p.write_text(json.dumps(d))
        self.assertFalse(self.run_demo()['ok'])

    def test_cambiar_importe_invalida_la_decision(self):
        self.run_demo(); self.decide('S-002'); self.run_demo()
        t = (self.entrada / 'solicitudes.csv').read_text().replace('186,00', '586,00')
        self.escribir('solicitudes.csv', t)
        self.assertEqual(self.estado(self.run_demo(), 'S-002'), 'Pendiente')
