import sqlite3
from comun.pruebas import CasoDemo

class Crm(CasoDemo):
    slug = '08-crm'

    def contar(self, tabla):
        db = sqlite3.connect(self.salida / 'crm.db')
        try:
            return db.execute(f'SELECT COUNT(*) FROM {tabla}').fetchone()[0]
        finally:
            db.close()

    def test_une_por_email(self):
        self.run_demo()
        self.assertEqual(self.contar('contacto'), 4)

    def test_idempotente(self):
        self.run_demo(); n = (self.contar('actividad'), self.contar('tarea'))
        r = self.run_demo()
        self.assertEqual(n, (self.contar('actividad'), self.contar('tarea')))
        self.assertIn('0 contactos nuevos', r['mensaje'])

    def test_lista_comprada_y_email_malo(self):
        r = self.run_demo()
        self.assertEqual(self.ids(r), {'leads_feria.csv:4', 'leads_web.csv:5'})
