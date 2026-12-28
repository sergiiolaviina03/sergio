from comun.pruebas import CasoDemo

class Agente(CasoDemo):
    slug = '15-agente'

    def test_escritura_solo_con_aprobacion_y_una_vez(self):
        r = self.run_demo()
        self.assertEqual(self.csv('acciones_ejecutadas.csv'), [])
        aid = next(i for i in self.ids(r) if any(x['id'] == i and 'reservar' in x['motivo'] and 'aprobar' in x['motivo'] for x in r['excepciones']))
        self.decide(aid); self.run_demo()
        self.assertEqual(len(self.csv('acciones_ejecutadas.csv')), 1)
        self.run_demo()
        self.assertEqual(len(self.csv('acciones_ejecutadas.csv')), 1)

    def test_prohibidas_e_inyeccion(self):
        r = self.run_demo()
        textos = ' '.join(x['motivo'] for x in r['excepciones'])
        self.assertIn('fuera de permisos: borrar_cliente', textos)
        self.assertIn('intento de manipular', textos)
        for x in r['excepciones']:
            if 'manipular' in x['motivo'] or 'permisos' in x['motivo']:
                self.assertFalse(x['aprobable'])

    def test_no_reserva_sin_existencias_y_se_abstiene(self):
        r = self.run_demo()
        resp = ' '.join(f[2] for f in self.filas(r))
        self.assertIn('No hay existencias suficientes', resp)
        self.assertIn('No tengo información', resp)
