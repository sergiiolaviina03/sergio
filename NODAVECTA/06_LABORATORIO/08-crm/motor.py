"""Demo 08 · Alta y seguimiento de contactos comerciales en un CRM SQLite local, sin duplicados."""
import sqlite3
from datetime import timedelta, date
from comun.base import (EntradaInvalida, norm, email_valido, fecha, numero, leer_csv, escribir_csv, sha, euros, tabla, cifra)

META = {
    'slug': '08-crm', 'nombre': 'Contactos y seguimiento comercial (CRM)',
    'problema': 'Los contactos de la web, ferias y teléfono se apuntan en sitios distintos y se olvida llamar.',
    'que_hace': 'Importa los contactos, los une por email, puntúa, asigna etapa y crea la siguiente tarea con fecha.',
    'entrada': 'Uno o varios CSV: nombre;empresa;email;telefono;origen;interes;presupuesto;fecha.',
    'extensiones': ['.csv'],
    'limitaciones': ['CRM de demostración en SQLite; en un cliente se conecta a su CRM por API.',
                     'Puntuación de ejemplo con reglas fijas, no predictiva.'],
}
ORIGEN = {'referido': 30, 'web': 20, 'telefono': 15, 'feria': 10, 'lista comprada': 0}

def puntuar(c):
    p = ORIGEN.get(norm(c.get('origen')), 5)
    try:
        pres = numero(c.get('presupuesto') or 0)
    except ValueError:
        pres = 0
    p += 40 if pres >= 5000 else 25 if pres >= 1500 else 10 if pres > 0 else 0
    p += 20 if len(c.get('interes') or '') > 20 else 5
    p += 10 if c.get('telefono') else 0
    return min(p, 100), pres

def conectar(ruta):
    db = sqlite3.connect(ruta)
    db.executescript('''CREATE TABLE IF NOT EXISTS contacto(email TEXT PRIMARY KEY, nombre TEXT, empresa TEXT, telefono TEXT, origen TEXT,
        interes TEXT, presupuesto REAL, puntos INTEGER, etapa TEXT, alta TEXT);
      CREATE TABLE IF NOT EXISTS actividad(id TEXT PRIMARY KEY, email TEXT, fecha TEXT, origen TEXT, interes TEXT);
      CREATE TABLE IF NOT EXISTS tarea(email TEXT, tipo TEXT, vence TEXT, PRIMARY KEY(email, tipo));''')
    return db

def motor(ctx):
    ficheros = sorted(ctx.entrada.glob('*.csv'))
    if not ficheros:
        raise EntradaInvalida('no hay ficheros CSV de contactos')
    db = conectar(ctx.salida / 'crm.db')
    nuevos = actualizados = repetidos = 0
    try:
        for f in ficheros:
            try:
                filas = leer_csv(f)
                if filas and 'email' not in filas[0]:
                    raise EntradaInvalida('falta la columna email')
            except EntradaInvalida as e:
                ctx.error(f.name, str(e), e); continue
            for i, c in enumerate(filas, 2):
                ident = f'{f.name}:{i}'
                email = (c.get('email') or '').lower()
                if not email_valido(email) or not c.get('nombre'):
                    ctx.excepcion(ident, 'email no válido o falta el nombre', f"{c.get('nombre')} · {email or 'sin email'}", aprobable=False); continue
                try:
                    alta = fecha(c.get('fecha')) if c.get('fecha') else date.today()
                except ValueError as e:
                    ctx.excepcion(ident, str(e), c['nombre'], aprobable=False); continue
                if norm(c.get('origen')) == 'lista comprada':
                    d = ctx.excepcion(ident, 'origen sin consentimiento acreditado (lista comprada)', f"{c['nombre']} · revisar base jurídica antes de contactar", aprobable=False, email=email)
                    continue
                huella = sha('|'.join([email, alta.isoformat(), norm(c.get('interes'))]))[:16]
                if db.execute('SELECT 1 FROM actividad WHERE id=?', (huella,)).fetchone():
                    repetidos += 1; continue
                puntos, pres = puntuar(c)
                prev = db.execute('SELECT puntos, etapa FROM contacto WHERE email=?', (email,)).fetchone()
                etapa = 'Cualificado' if puntos >= 60 else 'Nuevo'
                if prev:
                    db.execute('UPDATE contacto SET puntos=MAX(puntos,?), telefono=COALESCE(NULLIF(telefono,""),?), interes=?, etapa=CASE WHEN ?>=60 THEN "Cualificado" ELSE etapa END WHERE email=?',
                               (puntos, c.get('telefono', ''), c.get('interes', ''), puntos, email))
                    actualizados += 1; ctx.log('actualizacion', f'{email}: contacto existente actualizado')
                else:
                    db.execute('INSERT INTO contacto VALUES(?,?,?,?,?,?,?,?,?,?)', (email, c['nombre'], c.get('empresa', ''), c.get('telefono', ''), c.get('origen', ''), c.get('interes', ''), pres, puntos, etapa, alta.isoformat()))
                    nuevos += 1; ctx.log('alta', f'{email}: {etapa} ({puntos} puntos)')
                db.execute('INSERT INTO actividad VALUES(?,?,?,?,?)', (huella, email, alta.isoformat(), c.get('origen', ''), c.get('interes', '')))
                dias = 1 if puntos >= 60 else 5
                vence = alta + timedelta(dias)
                while vence.weekday() >= 5:
                    vence += timedelta(1)
                db.execute('INSERT OR IGNORE INTO tarea VALUES(?,?,?)', (email, 'Llamar' if puntos >= 60 else 'Enviar información', vence.isoformat()))
        db.commit()
        contactos = db.execute('SELECT nombre, empresa, email, origen, puntos, etapa, presupuesto FROM contacto ORDER BY puntos DESC, email').fetchall()
        tareas = db.execute('SELECT t.vence, t.tipo, c.nombre, c.empresa FROM tarea t JOIN contacto c USING(email) ORDER BY t.vence, c.nombre').fetchall()
    finally:
        db.close()
    cols = ['Nombre', 'Empresa', 'Email', 'Origen', 'Puntos', 'Etapa', 'Presupuesto']
    filas = [list(c[:6]) + [euros(c[6]) if c[6] else '—'] for c in contactos]
    escribir_csv(ctx.salida / 'embudo.csv', cols, filas)
    escribir_csv(ctx.salida / 'tareas.csv', ['Vence', 'Tarea', 'Contacto', 'Empresa'], tareas)
    return {'mensaje': f'{nuevos} contactos nuevos, {actualizados} actualizados, {repetidos} entradas ya importadas.',
            'cifras': [cifra(len(contactos), 'contactos'), cifra(sum(1 for c in contactos if c[5] == 'Cualificado'), 'cualificados'), cifra(len(tareas), 'tareas con fecha'), cifra(len(ctx.cola), 'a revisar')],
            'tablas': [tabla('Embudo ordenado por puntuación', cols, filas), tabla('Próximas tareas', ['Vence', 'Tarea', 'Contacto', 'Empresa'], tareas)]}
