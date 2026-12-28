"""Núcleo del sistema interno: esquema, validación, cálculos, CSV, copias y presupuestos.
Solo biblioteca estándar (el PDF usa WeasyPrint, opcional). Sin interfaz web aquí."""
import contextlib, csv, io, json, os, re, sqlite3, tempfile, datetime as dt
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ROOT = AQUI.parents[1]
NEGOCIO = json.loads((ROOT/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))
CRITERIOS = NEGOCIO['indice_noda']['criterios']
SI_NO = ['no', 'si']

def F(nombre, etiqueta, tipo='texto', req=False, ops=None, defecto=None):
    return dict(n=nombre, l=etiqueta, t=tipo, req=req, ops=ops, d=defecto)

# Cada entidad: título, campos y columnas de la lista. Los campos 'ref:x' apuntan a la entidad x.
ENT = {
 'clientes': ('Clientes', [F('nombre','Nombre',req=True), F('nif','NIF'), F('sector','Sector'), F('ciudad','Ciudad'),
    F('estado','Estado','lista',True,['potencial','activo','inactivo'],'potencial'), F('notas','Notas','area')], ['nombre','sector','ciudad','estado']),
 'contactos': ('Contactos (CRM)', [F('cliente_id','Cliente','ref:clientes',True), F('nombre','Nombre',req=True), F('cargo','Cargo'),
    F('email','Correo'), F('telefono','Teléfono'), F('origen','Origen del contacto'), F('notas','Notas','area')], ['nombre','cliente_id','cargo','email','telefono']),
 'oportunidades': ('Oportunidades', [F('cliente_id','Cliente','ref:clientes',True), F('titulo','Título',req=True),
    F('etapa','Etapa','lista',True,['nueva','conversacion','diagnostico','propuesta','ganada','perdida'],'nueva'),
    F('ruta','Ruta VECTA','lista',True,['A','B'],'A'), F('valor','Valor estimado (€)','num'), F('probabilidad','Probabilidad (%)','num'),
    *[F(c['id'], f"{c['nombre']} (1-5: {c['ayuda']})", 'escala') for c in CRITERIOS], F('notas','Notas','area')],
    ['titulo','cliente_id','etapa','valor']),
 'proyectos': ('Proyectos', [F('cliente_id','Cliente','ref:clientes',True), F('oportunidad_id','Oportunidad','ref:oportunidades'), F('nombre','Nombre',req=True),
    F('estado','Estado','lista',True,['pendiente','en curso','en pruebas','entregado','cerrado'],'pendiente'), F('precio','Precio sin IVA (€)','num'),
    F('horas_previstas','Horas previstas','num'), F('coste_variable','Coste de terceros a mi cargo (€)','num'), F('inicio','Inicio','fecha'), F('fin_previsto','Fin previsto','fecha')],
    ['nombre','cliente_id','estado','precio','fin_previsto']),
 'tareas': ('Tareas', [F('proyecto_id','Proyecto','ref:proyectos'), F('titulo','Título',req=True), F('estado','Estado','lista',True,['pendiente','en curso','hecha'],'pendiente'),
    F('prioridad','Prioridad','lista',True,['alta','media','baja'],'media'), F('vence','Vence','fecha')], ['titulo','proyecto_id','estado','prioridad','vence']),
 'horas': ('Horas', [F('proyecto_id','Proyecto','ref:proyectos',True), F('fecha','Fecha','fecha',True), F('horas','Horas','num',True),
    F('concepto','Concepto'), F('facturable','Facturable','lista',True,SI_NO,'si')], ['fecha','proyecto_id','horas','concepto','facturable']),
 'entregables': ('Entregables', [F('proyecto_id','Proyecto','ref:proyectos',True), F('nombre','Nombre',req=True),
    F('estado','Estado','lista',True,['pendiente','entregado','aceptado'],'pendiente'), F('fecha_prevista','Fecha prevista','fecha'), F('fecha_entrega','Fecha de entrega','fecha')],
    ['nombre','proyecto_id','estado','fecha_prevista','fecha_entrega']),
 'incidencias': ('Incidencias', [F('cliente_id','Cliente','ref:clientes',True), F('proyecto_id','Proyecto','ref:proyectos'), F('titulo','Título',req=True),
    F('severidad','Severidad','lista',True,['alta','media','baja'],'media'), F('estado','Estado','lista',True,['abierta','en curso','resuelta'],'abierta'),
    F('abierta_el','Abierta el','fecha',True), F('resuelta_el','Resuelta el','fecha'), F('descripcion','Descripción','area')],
    ['titulo','cliente_id','severidad','estado','abierta_el']),
 'mantenimientos': ('Mantenimientos', [F('cliente_id','Cliente','ref:clientes',True), F('plan','Plan','lista',True,[m['nombre'] for m in NEGOCIO['precios']['mantenimiento']]),
    F('cuota','Cuota mensual sin IVA (€)','num',True), F('horas_mes','Horas al mes','num'), F('inicio','Inicio','fecha',True), F('renovacion','Próxima renovación','fecha'),
    F('estado','Estado','lista',True,['activo','pausado','baja'],'activo'), F('baja_el','Fecha de baja','fecha')], ['cliente_id','plan','cuota','estado','renovacion']),
 'seguimientos': ('Seguimientos', [F('cliente_id','Cliente','ref:clientes',True), F('oportunidad_id','Oportunidad','ref:oportunidades'), F('asunto','Asunto',req=True),
    F('vence','Fecha','fecha',True), F('hecho','Hecho','lista',True,SI_NO,'no')], ['asunto','cliente_id','vence','hecho']),
 'automatizaciones': ('Automatizaciones', [F('cliente_id','Cliente','ref:clientes',True), F('proyecto_id','Proyecto','ref:proyectos'), F('nombre','Nombre',req=True),
    F('herramienta','Herramienta'), F('estado','Estado','lista',True,['diseño','pruebas','producción','retirada'],'diseño'), F('responsable','Persona responsable en el cliente'),
    F('descripcion','Qué hace','area')], ['nombre','cliente_id','herramienta','estado']),
 'versiones': ('Versiones', [F('automatizacion_id','Automatización','ref:automatizaciones',True), F('version','Versión',req=True), F('fecha','Fecha','fecha',True),
    F('cambios','Cambios','area',True), F('reversion','Cómo revertir','area')], ['automatizacion_id','version','fecha','cambios']),
}
PRES_COLS = ['id','numero','cliente_id','fecha','validez_dias','estado','iva','notas','instantanea','creado']
LIN_COLS = ['id','presupuesto_id','concepto','cantidad','precio','creado']
ETIQUETA = {'clientes':'nombre','oportunidades':'titulo','proyectos':'nombre','automatizaciones':'nombre'}

class Error(Exception): pass

# ---------- base de datos ----------
def _sqltipo(t): return 'REAL' if t == 'num' else 'INTEGER' if t == 'escala' or t.startswith('ref:') else 'TEXT'

def esquema():
    s = []
    for tabla, (_, campos, _c) in ENT.items():
        cols = ['id INTEGER PRIMARY KEY AUTOINCREMENT']
        for c in campos:
            d = f"{c['n']} {_sqltipo(c['t'])}"
            if c['req']: d += ' NOT NULL'
            if c['t'].startswith('ref:'): d += f" REFERENCES {c['t'][4:]}(id)"
            cols.append(d)
        cols.append('creado TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP')
        s.append(f"CREATE TABLE IF NOT EXISTS {tabla} ({', '.join(cols)});")
    s.append("""CREATE TABLE IF NOT EXISTS presupuestos (id INTEGER PRIMARY KEY AUTOINCREMENT, numero TEXT NOT NULL UNIQUE,
      cliente_id INTEGER NOT NULL REFERENCES clientes(id), fecha TEXT NOT NULL, validez_dias INTEGER NOT NULL, estado TEXT NOT NULL, iva REAL NOT NULL,
      notas TEXT, instantanea TEXT, creado TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS lineas (id INTEGER PRIMARY KEY AUTOINCREMENT, presupuesto_id INTEGER NOT NULL REFERENCES presupuestos(id) ON DELETE CASCADE,
      concepto TEXT NOT NULL, cantidad REAL NOT NULL, precio REAL NOT NULL, creado TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
    CREATE TABLE IF NOT EXISTS contadores (anio INTEGER PRIMARY KEY, ultimo INTEGER NOT NULL);
    CREATE TABLE IF NOT EXISTS ajustes (clave TEXT PRIMARY KEY, valor TEXT NOT NULL);""")
    return '\n'.join(s)

def tablas(): return [*ENT, 'presupuestos', 'lineas', 'contadores', 'ajustes']

def privado(ruta, modo=0o600):
    """La base y las copias contienen datos personales: solo las lee su propietario (en Windows no tiene efecto)."""
    with contextlib.suppress(OSError): os.chmod(ruta, modo)

def conectar(ruta):
    Path(ruta).parent.mkdir(parents=True, exist_ok=True, mode=0o700)
    con = sqlite3.connect(ruta, timeout=10)
    con.row_factory = sqlite3.Row
    con.execute('PRAGMA foreign_keys=ON')
    return con

def iniciar(ruta):
    con = conectar(ruta); con.executescript(esquema()); con.commit(); con.close(); privado(ruta)

def filas(con, sql, p=()): return [dict(r) for r in con.execute(sql, p)]

# ---------- validación y CRUD ----------
def numero(v):
    s = str(v).strip().replace('€', '').replace(' ', '')
    if ',' in s: s = s.replace('.', '').replace(',', '.')
    try: x = float(s)
    except ValueError: raise Error(f'«{v}» no es un número')
    if x != x or abs(x) > 1e12: raise Error(f'«{v}» no es un número válido')
    return x

def validar(con, ent, datos):
    out = {}
    for c in ENT[ent][1]:
        v = str(datos.get(c['n'], '') or '').strip()
        if not v:
            if c['d'] is not None: v = c['d']
            elif c['req']: raise Error(f"Falta «{c['l']}»")
            else: out[c['n']] = None; continue
        t = c['t']
        if len(v) > 5000: raise Error(f"«{c['l']}» es demasiado largo")
        if t == 'num':
            v = numero(v)
            if v < 0: raise Error(f"«{c['l']}» no puede ser negativo")
        elif t == 'escala':
            if v not in '12345' or len(v) != 1: raise Error(f"«{c['l']}» debe ser de 1 a 5")
            v = int(v)
        elif t == 'fecha':
            try: v = dt.date.fromisoformat(v).isoformat()
            except ValueError: raise Error(f"«{c['l']}»: fecha no válida (AAAA-MM-DD)")
        elif t == 'lista':
            if v not in c['ops']: raise Error(f"«{c['l']}»: valor no admitido")
        elif t.startswith('ref:'):
            if not v.isdigit() or not con.execute(f'SELECT 1 FROM {t[4:]} WHERE id=?', (int(v),)).fetchone():
                raise Error(f"«{c['l']}»: el registro {v} no existe")
            v = int(v)
        out[c['n']] = v
    return out

def guardar(con, ent, datos, id=None):
    d = validar(con, ent, datos)
    if id is None:
        cur = con.execute(f"INSERT INTO {ent} ({','.join(d)}) VALUES ({','.join('?'*len(d))})", list(d.values()))
        return cur.lastrowid
    cur = con.execute(f"UPDATE {ent} SET {','.join(k+'=?' for k in d)} WHERE id=?", [*d.values(), id])
    if not cur.rowcount: raise Error('Registro inexistente')
    return id

def borrar(con, ent, id):
    try: con.execute(f'DELETE FROM {ent} WHERE id=?', (id,))
    except sqlite3.IntegrityError: raise Error('No se puede borrar: hay registros que dependen de este')

def nombres(con, ent):
    col = ETIQUETA.get(ent, 'id')
    return {r['id']: str(r[col]) for r in con.execute(f'SELECT id,{col} FROM {ent} ORDER BY {col}')}

# ---------- Índice NODA ----------
def indice_noda(op):
    """Devuelve (puntuación, banda, veto) o None si faltan criterios."""
    if any(op.get(c['id']) in (None, '') for c in CRITERIOS): return None
    total = Decimal(0)
    for c in CRITERIOS:
        v = int(op[c['id']])
        if c['inverso']: v = 6 - v
        total += Decimal(c['peso']) * Decimal(v - 1) / 4
    n = int(total.quantize(Decimal(1), ROUND_HALF_UP))
    banda = next(b['nombre'] for b in NEGOCIO['indice_noda']['bandas'] if n >= b['desde'])
    veto = int(op['riesgo']) == 5 or int(op['datos']) == 1
    return n, banda, veto

# ---------- ajustes ----------
def ajustes(con):
    e = NEGOCIO['empresa']
    a = {k: e[k] for k in ('titular', 'nif', 'domicilio', 'email', 'telefono')}
    a.update(coste_hora='43', iva='21')
    a.update({r['clave']: r['valor'] for r in con.execute('SELECT * FROM ajustes')})
    return a

def guardar_ajustes(con, datos):
    for k in ('titular', 'nif', 'domicilio', 'email', 'telefono', 'coste_hora', 'iva'):
        v = str(datos.get(k, '')).strip()
        if k in ('coste_hora', 'iva'):
            x = numero(v)
            if x < 0 or (k == 'iva' and x > 100): raise Error(f'Valor de {k} fuera de rango')
            v = str(x)
        con.execute('INSERT INTO ajustes VALUES (?,?) ON CONFLICT(clave) DO UPDATE SET valor=excluded.valor', (k, v[:300]))

# ---------- presupuestos ----------
def cent(x): return Decimal(str(x)).quantize(Decimal('0.01'), ROUND_HALF_UP)

def crear_presupuesto(con, cliente_id, fecha, validez=30, notas=''):
    if not str(cliente_id).isdigit() or not con.execute('SELECT 1 FROM clientes WHERE id=?', (cliente_id,)).fetchone(): raise Error('Cliente no válido')
    try: f = dt.date.fromisoformat(fecha)
    except ValueError: raise Error('Fecha no válida')
    if not str(validez).isdigit() or not 1 <= int(validez) <= 365: raise Error('Validez entre 1 y 365 días')
    iva = numero(ajustes(con)['iva'])
    # numeración correlativa por año; nunca se reutiliza
    con.execute('INSERT INTO contadores VALUES (?,1) ON CONFLICT(anio) DO UPDATE SET ultimo=ultimo+1', (f.year,))
    n = con.execute('SELECT ultimo FROM contadores WHERE anio=?', (f.year,)).fetchone()[0]
    cur = con.execute("INSERT INTO presupuestos (numero,cliente_id,fecha,validez_dias,estado,iva,notas) VALUES (?,?,?,?,'borrador',?,?)",
                      (f'NOD-{f.year}-{n:03d}', int(cliente_id), f.isoformat(), int(validez), iva, str(notas)[:3000]))
    return cur.lastrowid

def presupuesto(con, id):
    p = con.execute('SELECT * FROM presupuestos WHERE id=?', (id,)).fetchone()
    if not p: raise Error('Presupuesto inexistente')
    p = dict(p)
    p['lineas'] = filas(con, 'SELECT * FROM lineas WHERE presupuesto_id=? ORDER BY id', (id,))
    for l in p['lineas']: l['importe'] = cent(Decimal(str(l['cantidad'])) * Decimal(str(l['precio'])))
    p['base'] = sum((l['importe'] for l in p['lineas']), Decimal('0.00'))
    p['cuota_iva'] = cent(p['base'] * Decimal(str(p['iva'])) / 100)
    p['total'] = p['base'] + p['cuota_iva']
    return p

def _editable(con, id):
    if presupuesto(con, id)['estado'] != 'borrador': raise Error('Solo se puede modificar un presupuesto en borrador')

def anadir_linea(con, id, concepto, cantidad, precio):
    _editable(con, id)
    c, q, pr = str(concepto).strip(), numero(cantidad), numero(precio)
    if not c or q <= 0: raise Error('Concepto y cantidad positiva son obligatorios')
    con.execute('INSERT INTO lineas (presupuesto_id,concepto,cantidad,precio) VALUES (?,?,?,?)', (id, c[:500], q, pr))

def quitar_linea(con, id, linea):
    _editable(con, id); con.execute('DELETE FROM lineas WHERE id=? AND presupuesto_id=?', (linea, id))

TRANSICIONES = {'borrador': ['enviado'], 'enviado': ['aceptado', 'rechazado'], 'aceptado': [], 'rechazado': []}

def cambiar_estado(con, id, nuevo):
    p = presupuesto(con, id)
    if nuevo not in TRANSICIONES[p['estado']]: raise Error(f"No se puede pasar de {p['estado']} a {nuevo}")
    if nuevo == 'enviado':
        if not p['lineas']: raise Error('Añade al menos una línea antes de marcarlo como enviado')
        cli = dict(con.execute('SELECT nombre,nif,ciudad FROM clientes WHERE id=?', (p['cliente_id'],)).fetchone())
        con.execute('UPDATE presupuestos SET instantanea=? WHERE id=?', (json.dumps({'cliente': cli, 'emisor': ajustes(con)}), id))
    # «enviado» solo anota el estado: el sistema no envía nada a nadie.
    con.execute('UPDATE presupuestos SET estado=? WHERE id=?', (nuevo, id))

def borrar_presupuesto(con, id):
    _editable(con, id); con.execute('DELETE FROM presupuestos WHERE id=?', (id,))

def eur(x): return f'{cent(x or 0):,.2f}'.replace(',', ' ').replace('.', ',').replace(' ', '.') + ' €'
def fecha_es(s): return dt.date.fromisoformat(s).strftime('%d/%m/%Y') if s else ''

def html_presupuesto(con, id, demo=False):
    from html import escape as e
    p = presupuesto(con, id)
    if p['instantanea']: snap = json.loads(p['instantanea']); cli, em = snap['cliente'], snap['emisor']
    else:
        cli = dict(con.execute('SELECT nombre,nif,ciudad FROM clientes WHERE id=?', (p['cliente_id'],)).fetchone()); em = ajustes(con)
    vence = (dt.date.fromisoformat(p['fecha']) + dt.timedelta(days=p['validez_dias'])).isoformat()
    marcas = ([f'BORRADOR'] if p['estado'] == 'borrador' else []) + (['EJEMPLO FICTICIO (datos de demostración)'] if demo else [])
    fuentes = (ROOT/'_sistema/fuentes').as_uri()
    lineas = ''.join(f"<tr><td>{e(l['concepto'])}</td><td class=n>{l['cantidad']:g}</td><td class=n>{eur(l['precio'])}</td><td class=n>{eur(l['importe'])}</td></tr>" for l in p['lineas'])
    return f"""<!doctype html><meta charset=utf-8><style>
@font-face{{font-family:NV;src:url({fuentes}/Inter-Regular.otf)}} @font-face{{font-family:NV;font-weight:700;src:url({fuentes}/Inter-Bold.otf)}}
@page{{size:A4;margin:18mm}} body{{font:9.5pt/1.5 NV,sans-serif;color:#0E1726}} h1{{font-size:20pt;margin:0 0 2mm}}
.top{{display:flex;justify-content:space-between;border-bottom:2pt solid #2440E6;padding-bottom:5mm;margin-bottom:8mm}} .marca{{font-weight:700;font-size:18pt}}
table{{width:100%;border-collapse:collapse;margin:6mm 0}} th{{background:#0E1726;color:#fff;text-align:left;padding:2mm}} td{{padding:2mm;border-bottom:.5pt solid #DCD7CB;vertical-align:top}}
.n{{text-align:right;white-space:nowrap}} .tot{{width:45%;margin-left:55%}} .m{{color:#B8420F;font-weight:700;border:1pt solid #FF6A2B;padding:2mm 3mm;margin-bottom:5mm}} small{{color:#4A5468}}</style>
<div class=top><div><div class=marca>nodavecta</div>{e(em['titular'])}<br>NIF: {e(em['nif'])}<br>{e(em['domicilio'])}<br>{e(em['email'])} · {e(em['telefono'])}</div>
<div class=n><h1>Presupuesto</h1><b>{e(p['numero'])}</b><br>Fecha: {fecha_es(p['fecha'])}<br>Válido hasta: {fecha_es(vence)}</div></div>
{''.join(f'<div class=m>{e(m)}</div>' for m in marcas)}
<b>Para:</b> {e(cli['nombre'])}<br>{'NIF: '+e(cli['nif'])+'<br>' if cli.get('nif') else ''}{e(cli.get('ciudad') or '')}
<table><thead><tr><th>Concepto</th><th class=n>Cantidad</th><th class=n>Precio</th><th class=n>Importe</th></tr></thead><tbody>{lineas}</tbody></table>
<table class=tot><tr><td>Base imponible</td><td class=n>{eur(p['base'])}</td></tr><tr><td>IVA {p['iva']:g} %</td><td class=n>{eur(p['cuota_iva'])}</td></tr><tr><td><b>Total</b></td><td class=n><b>{eur(p['total'])}</b></td></tr></table>
<p style="white-space:pre-wrap">{e(p['notas'] or '')}</p>
<small>Licencias y consumos de terceros no incluidos salvo que figuren como línea. Este presupuesto no es una factura. Condiciones generales pendientes de revisión jurídica.</small>"""

def pdf_de_html(doc):
    try: from weasyprint import HTML
    except ImportError: raise Error('Para generar PDF instala WeasyPrint: pip install weasyprint')
    return HTML(string=doc, base_url=str(ROOT)).write_pdf()

# ---------- CSV ----------
MAX_IMPORTAR = 20000
PELIGRO = ('=', '+', '-', '@', '\t', '\r', '\n', '＝', '＋', '－', '＠')

def celda_segura(v):
    """Evita inyección de fórmulas al abrir el CSV en una hoja de cálculo."""
    if isinstance(v, str) and v.startswith(PELIGRO): return "'" + v
    return '' if v is None else v

def exportar_csv(con, ent):
    cols = ['id'] + ([c['n'] for c in ENT[ent][1]] if ent in ENT else ['numero', 'cliente_id', 'fecha', 'validez_dias', 'estado', 'iva', 'notas'])
    s = io.StringIO(); w = csv.writer(s, delimiter=';'); w.writerow(cols)
    for r in con.execute(f"SELECT {','.join(cols)} FROM {ent} ORDER BY id"):
        w.writerow([celda_segura(r[c]) for c in cols])
    return s.getvalue().encode('utf-8-sig')

def importar_csv(con, ent, data):
    """Añade filas nuevas (ignora la columna id). Todo o nada."""
    try: texto = data.decode('utf-8-sig')
    except UnicodeDecodeError: raise Error('El archivo debe estar en UTF-8')
    if '\0' in texto: raise Error('El archivo contiene bytes nulos: no es un CSV')
    cab = texto.split('\n', 1)[0]
    r = csv.DictReader(io.StringIO(texto), delimiter=';' if cab.count(';') >= cab.count(',') else ',')
    conocidas = {c['n'] for c in ENT[ent][1]}
    if not r.fieldnames or not conocidas & set(r.fieldnames): raise Error('La cabecera no contiene columnas conocidas')
    n = 0
    con.execute('SAVEPOINT imp')
    try:
        for i, fila in enumerate(r, start=2):
            if i > MAX_IMPORTAR + 1: raise Error(f'Demasiadas filas (máximo {MAX_IMPORTAR} por archivo)')
            d = {k: (v[1:] if v and v.startswith("'") and v[1:].startswith(PELIGRO) else v) for k, v in fila.items() if k in conocidas}
            try: guardar(con, ent, d)
            except Error as x: raise Error(f'Fila {i}: {x}')
            n += 1
    except csv.Error as x:
        con.execute('ROLLBACK TO imp'); con.execute('RELEASE imp'); raise Error(f'CSV mal formado: {x}')
    except Exception:
        con.execute('ROLLBACK TO imp'); con.execute('RELEASE imp'); raise
    con.execute('RELEASE imp')
    return n

# ---------- copias de seguridad ----------
def copia(ruta_bd, destino):
    with contextlib.closing(sqlite3.connect(ruta_bd)) as o, contextlib.closing(sqlite3.connect(destino)) as d:
        with d: o.backup(d)
    privado(destino)
    return Path(destino)

def _volcar(o, d):
    o.execute('PRAGMA trusted_schema=OFF')
    if o.execute('PRAGMA integrity_check').fetchone()[0] != 'ok': raise Error('La copia está dañada')
    presentes = {r[0] for r in o.execute("SELECT name FROM sqlite_master WHERE type='table' AND sql NOT LIKE 'CREATE VIRTUAL%'")}
    if set(tablas()) - presentes: raise Error('No parece una copia de este sistema (faltan tablas)')
    d.execute('PRAGMA foreign_keys=OFF')
    for t in tablas():
        cols = [r[1] for r in d.execute(f'PRAGMA table_info({t})')]
        if not set(cols) <= {r[1] for r in o.execute(f'PRAGMA table_info({t})')}: raise Error(f'Copia incompatible (tabla {t})')
        sel = ','.join(cols)
        d.executemany(f"INSERT INTO {t} ({sel}) VALUES ({','.join('?'*len(cols))})", o.execute(f'SELECT {sel} FROM {t}'))
    if d.execute('PRAGMA foreign_key_check').fetchone(): raise Error('La copia tiene referencias rotas')
    _validar_datos(d)
    d.commit()

def _validar_datos(d):
    """SQLite admite texto en columnas numéricas: se rechaza la copia antes de que rompa la aplicación."""
    malo = Error('La copia contiene datos no válidos')
    for t in tablas():
        for c in d.execute(f'PRAGMA table_info({t})').fetchall():
            admitidos = {'INTEGER': "'integer'", 'REAL': "'real','integer'", 'TEXT': "'text'"}[c[2]] + ",'null'"
            if d.execute(f'SELECT 1 FROM {t} WHERE typeof({c[1]}) NOT IN ({admitidos})').fetchone(): raise malo
    try:
        for ent, (_, campos, _c) in ENT.items():
            for c in campos:
                if c['t'] == 'fecha':
                    for r in d.execute(f"SELECT {c['n']} FROM {ent} WHERE {c['n']} IS NOT NULL"): dt.date.fromisoformat(r[0])
                elif c['t'] == 'lista' and d.execute(f"SELECT 1 FROM {ent} WHERE {c['n']} NOT IN ({','.join('?'*len(c['ops']))})", c['ops']).fetchone(): raise malo
        for r in d.execute('SELECT fecha, estado, instantanea FROM presupuestos'):
            dt.date.fromisoformat(r[0])
            if r[1] not in TRANSICIONES: raise malo
            if r[2] and not all(isinstance(json.loads(r[2])[k], dict) for k in ('cliente', 'emisor')): raise malo
    except (ValueError, KeyError, TypeError): raise malo

def _limitar(con):
    """Un archivo ajeno puede traer columnas calculadas que consuman memoria o tiempo sin fin."""
    if hasattr(con, 'setlimit'): con.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 2_000_000)   # Python 3.11+
    pasos = [0]
    def tope():
        pasos[0] += 1
        return pasos[0] > 100_000
    con.set_progress_handler(tope, 1000)

def restaurar(ruta_bd, data, dir_copias):
    """Restaura copiando solo DATOS a un esquema propio (no se confía en el esquema del archivo).
    Antes guarda una copia del estado actual y devuelve su ruta."""
    if not data.startswith(b'SQLite format 3\x00'): raise Error('El archivo no es una base de datos SQLite')
    with tempfile.TemporaryDirectory() as tmp:
        sub, nueva = Path(tmp)/'subida.db', Path(tmp)/'nueva.db'
        sub.write_bytes(data)
        iniciar(nueva)
        try:
            with contextlib.closing(sqlite3.connect(sub)) as o, contextlib.closing(conectar(nueva)) as d:
                _limitar(o)
                _volcar(o, d)
        except sqlite3.DatabaseError: raise Error('La copia no se puede leer o sus datos no son válidos')
        Path(dir_copias).mkdir(parents=True, exist_ok=True, mode=0o700)
        previa = copia(ruta_bd, Path(dir_copias)/f"antes-de-restaurar-{dt.datetime.now():%Y%m%d-%H%M%S-%f}.db")
        copia(nueva, ruta_bd)
    return previa

# ---------- indicadores ----------
def avisos(con, hoy):
    h, lim = hoy.isoformat(), (hoy + dt.timedelta(days=60)).isoformat()
    return {
      'Seguimientos vencidos': filas(con, "SELECT s.id, s.asunto AS texto, s.vence AS fecha, c.nombre AS cliente FROM seguimientos s JOIN clientes c ON c.id=s.cliente_id WHERE s.hecho='no' AND s.vence<? ORDER BY s.vence", (h,)),
      'Tareas vencidas': filas(con, "SELECT id, titulo AS texto, vence AS fecha, '' AS cliente FROM tareas WHERE estado!='hecha' AND vence IS NOT NULL AND vence<? ORDER BY vence", (h,)),
      'Entregables con retraso': filas(con, "SELECT id, nombre AS texto, fecha_prevista AS fecha, '' AS cliente FROM entregables WHERE estado='pendiente' AND fecha_prevista<? ORDER BY fecha_prevista", (h,)),
      'Renovaciones en 60 días o vencidas': filas(con, "SELECT m.id, m.plan AS texto, m.renovacion AS fecha, c.nombre AS cliente FROM mantenimientos m JOIN clientes c ON c.id=m.cliente_id WHERE m.estado='activo' AND m.renovacion<=? ORDER BY m.renovacion", (lim,)),
    }

def rentabilidad(con):
    ch = numero(ajustes(con)['coste_hora'])
    out = []
    for p in filas(con, """SELECT p.*, c.nombre AS cliente, COALESCE((SELECT SUM(horas) FROM horas h WHERE h.proyecto_id=p.id),0) AS reales
                           FROM proyectos p JOIN clientes c ON c.id=p.cliente_id ORDER BY p.id"""):
        precio, var = p['precio'] or 0, p['coste_variable'] or 0
        coste = p['reales']*ch + var
        out.append(dict(p, coste=coste, margen=precio-coste, margen_pct=(precio-coste)/precio*100 if precio else None,
                        por_hora=(precio-var)/p['reales'] if p['reales'] else None,
                        desviacion=(p['reales']/p['horas_previstas']-1)*100 if p['horas_previstas'] else None))
    return out

def kpis(con, hoy):
    uno = lambda s, p=(): con.execute(s, p).fetchone()[0] or 0
    mes = hoy.strftime('%Y-%m')
    abiertas = "etapa NOT IN ('ganada','perdida')"
    ganadas, cerradas = uno("SELECT COUNT(*) FROM oportunidades WHERE etapa='ganada'"), uno("SELECT COUNT(*) FROM oportunidades WHERE etapa IN ('ganada','perdida')")
    horas, fact = uno("SELECT SUM(horas) FROM horas WHERE substr(fecha,1,7)=?", (mes,)), uno("SELECT SUM(horas) FROM horas WHERE substr(fecha,1,7)=? AND facturable='si'", (mes,))
    return [('Oportunidades abiertas', str(uno(f'SELECT COUNT(*) FROM oportunidades WHERE {abiertas}'))),
            ('Valor abierto', eur(uno(f'SELECT SUM(valor) FROM oportunidades WHERE {abiertas}'))),
            ('Valor ponderado', eur(uno(f'SELECT SUM(valor*probabilidad/100.0) FROM oportunidades WHERE {abiertas}'))),
            ('Tasa de cierre', f'{ganadas/cerradas*100:.0f} %' if cerradas else 'sin datos'),
            ('Recurrente mensual', eur(uno("SELECT SUM(cuota) FROM mantenimientos WHERE estado='activo'"))),
            ('Horas este mes', f'{horas:g}'.replace('.', ',')), ('% facturable del mes', f'{fact/horas*100:.0f} %' if horas else 'sin datos'),
            ('Incidencias abiertas', str(uno("SELECT COUNT(*) FROM incidencias WHERE estado!='resuelta'")))]

def informe(con, mes):
    if not re.fullmatch(r'[0-9]{4}-(0[1-9]|1[0-2])', mes): raise Error('Mes en formato AAAA-MM')
    uno = lambda s: con.execute(s, (mes,)).fetchone()[0] or 0
    acept = [presupuesto(con, r['id']) for r in filas(con, "SELECT id FROM presupuestos WHERE estado='aceptado' AND substr(fecha,1,7)=?", (mes,))]
    fin = mes + '-31'
    mrr = con.execute("SELECT COALESCE(SUM(cuota),0) FROM mantenimientos WHERE inicio<=? AND (estado='activo' OR (baja_el IS NOT NULL AND baja_el>?))", (fin, fin)).fetchone()[0]
    return [('Clientes dados de alta', str(uno("SELECT COUNT(*) FROM clientes WHERE substr(creado,1,7)=?"))),
            ('Presupuestos emitidos (fecha del mes)', str(uno("SELECT COUNT(*) FROM presupuestos WHERE estado!='borrador' AND substr(fecha,1,7)=?"))),
            ('Presupuestos aceptados', str(len(acept))), ('Importe aceptado sin IVA', eur(sum((p['base'] for p in acept), Decimal(0)))),
            ('Horas registradas', f"{uno('SELECT SUM(horas) FROM horas WHERE substr(fecha,1,7)=?'):g}".replace('.', ',')),
            ('Entregables entregados', str(uno("SELECT COUNT(*) FROM entregables WHERE substr(fecha_entrega,1,7)=?"))),
            ('Incidencias abiertas en el mes', str(uno("SELECT COUNT(*) FROM incidencias WHERE substr(abierta_el,1,7)=?"))),
            ('Incidencias resueltas en el mes', str(uno("SELECT COUNT(*) FROM incidencias WHERE substr(resuelta_el,1,7)=?"))),
            ('Cuota recurrente al cierre', eur(mrr))]
