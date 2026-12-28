#!/usr/bin/env python3
"""Sistema interno de Nodavecta. Uso:  python3 app.py [--demo] [--puerto 8765]
Escucha SOLO en 127.0.0.1. No tiene usuarios ni contraseña: es para un equipo personal."""
import argparse, hashlib, hmac, secrets, sys, tempfile, datetime as dt
from email import policy
from email.parser import BytesParser
from html import escape
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
import nucleo as N

MAX = 20 * 1024 * 1024
MAX_RESTAURAR = 200 * 1024 * 1024   # una base real puede crecer más que un CSV
CSS = """*{box-sizing:border-box}body{margin:0;font:14px/1.5 Inter,system-ui,Arial,sans-serif;background:#F5F2EB;color:#0E1726;display:flex;min-height:100vh}
nav{width:200px;background:#0E1726;padding:18px 0;flex:none}nav b{display:block;color:#fff;font-size:18px;padding:0 18px 12px}nav a{display:block;color:#c9cfdd;padding:5px 18px;text-decoration:none}
nav a.on{background:#2440E6;color:#fff}main{flex:1;padding:24px 30px;min-width:0}h1{margin:0 0 14px;font-size:22px}h2{font-size:15px;margin:22px 0 8px}
table{border-collapse:collapse;width:100%;background:#fff}th,td{text-align:left;padding:7px 10px;border-bottom:1px solid #DCD7CB;vertical-align:top}th{font-size:12px;color:#4A5468}
a{color:#2440E6}.btn,button{background:#2440E6;color:#fff;border:0;border-radius:6px;padding:7px 13px;font:inherit;cursor:pointer;text-decoration:none;display:inline-block}
.sec{background:#fff;color:#0E1726;border:1px solid #DCD7CB}.peligro{background:#B8420F}
form.f{background:#fff;padding:18px;border:1px solid #DCD7CB;border-radius:8px;max-width:720px}label{display:block;margin-bottom:10px;font-weight:600;font-size:12px}
input,select,textarea{display:block;width:100%;padding:7px;border:1px solid #c9c4b8;border-radius:5px;font:inherit;font-weight:400;margin-top:3px}textarea{min-height:70px}
input[type=checkbox]{display:inline;width:auto}.acc{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 14px;align-items:center}.acc input,.acc select{width:auto;margin:0}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(180px,1fr));gap:10px}.card{background:#fff;border:1px solid #DCD7CB;border-radius:8px;padding:12px}.card span{display:block;font-size:12px;color:#4A5468}.card b{font-size:20px}
.demo{background:#FF6A2B;color:#0E1726;font-weight:700;padding:7px 12px;margin:-24px -30px 18px}.err{background:#FFF1EA;border-left:4px solid #FF6A2B;padding:10px 14px;margin-bottom:14px}
.ok{background:#EAF5F1;border-left:4px solid #12805C;padding:10px 14px;margin-bottom:14px}.mal{color:#B8420F;font-weight:700}"""
MENU = [('/', 'Inicio')] + [(f'/e/{k}', v[0]) for k, v in N.ENT.items()]
MENU[4:4] = [('/presupuestos', 'Presupuestos')]
MENU += [('/rentabilidad', 'Rentabilidad'), ('/informe', 'Informe mensual'), ('/datos', 'Datos y copias'), ('/ajustes', 'Ajustes')]
h = lambda v: escape('' if v is None else str(v), quote=True)

class App(ThreadingHTTPServer):
    daemon_threads = True
    def __init__(self, ruta_bd, puerto=8765, demo=False):
        self.bd, self.demo, self.secreto = Path(ruta_bd), demo, secrets.token_bytes(32)
        self.copias = self.bd.parent/'backups'
        N.iniciar(self.bd)
        super().__init__(('127.0.0.1', puerto), H)   # nunca 0.0.0.0

class H(BaseHTTPRequestHandler):
    server_version, sys_version, con = 'Nodavecta', '', None
    timeout = 30   # corta conexiones que no terminan de enviar
    def log_message(self, *a): pass

    # ----- utilidades -----
    def token(self, sid): return hmac.new(self.server.secreto, sid.encode(), hashlib.sha256).hexdigest()
    def csrf(self): return f'<input type="hidden" name="csrf" value="{self.token(self.sid)}">'
    def cabeceras(self, code, ctype, largo, extra=()):
        if self.con: self.con.commit()   # confirmar antes de responder
        self.send_response(code)
        for k, v in [('Content-Type', ctype), ('Content-Length', str(largo)), ('X-Content-Type-Options', 'nosniff'), ('X-Frame-Options', 'DENY'),
                     ('Referrer-Policy', 'same-origin'), ('Cache-Control', 'no-store'), ('Cross-Origin-Resource-Policy', 'same-origin'),
                     ('Content-Security-Policy', "default-src 'none'; style-src 'unsafe-inline'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'"), *extra]:
            self.send_header(k, v)
        if self.nueva_cookie: self.send_header('Set-Cookie', f'sid={self.sid}; HttpOnly; SameSite=Strict; Path=/')
        self.end_headers()
    def enviar(self, cuerpo, code=200, ctype='text/html; charset=utf-8', extra=()):
        b = cuerpo.encode() if isinstance(cuerpo, str) else cuerpo
        self.cabeceras(code, ctype, len(b), extra); self.wfile.write(b)
    def descarga(self, data, nombre, ctype): self.enviar(data, ctype=ctype, extra=[('Content-Disposition', f'attachment; filename="{nombre}"')])
    def ir(self, url): self.cabeceras(303, 'text/plain', 0, [('Location', url)])
    def pagina(self, titulo, cuerpo, code=200):
        ruta = urlparse(self.path).path
        nav = ''.join(f'<a href="{u}" class="{"on" if ruta == u or (u != "/" and ruta.startswith(u+"/")) else ""}">{h(t)}</a>' for u, t in MENU)
        demo = '<div class="demo">MODO DEMOSTRACIÓN · Todos los datos son FICTICIOS</div>' if self.server.demo else ''
        ok = parse_qs(urlparse(self.path).query).get('ok')
        aviso = '<div class="ok">Guardado.</div>' if ok else ''
        self.enviar(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>{h(titulo)} · Nodavecta</title><style>{CSS}</style></head>'
                    f'<body><nav><b>nodavecta</b>{nav}</nav><main>{demo}<h1>{h(titulo)}</h1>{aviso}{cuerpo}</main></body></html>', code)

    def preparar(self):
        c = SimpleCookie(self.headers.get('Cookie', '')).get('sid')
        self.sid = c.value if c and len(c.value) == 32 and c.value.isalnum() else None
        self.nueva_cookie = not self.sid
        if not self.sid: self.sid = secrets.token_hex(16)
        p = self.server.server_address[1]
        # contra ataques de «DNS rebinding»
        return self.headers.get('Host') in (f'127.0.0.1:{p}', f'localhost:{p}')

    def do_GET(self):
        if not self.preparar(): return self.enviar('Host no permitido', 403, 'text/plain; charset=utf-8')
        self.despachar('GET', {}, {})

    def do_POST(self):
        try: self.post()
        except (BrokenPipeError, ConnectionResetError, TimeoutError): self.close_connection = True
        except Exception as e:   # multipart malformado, URL imposible…
            print(f'ERROR {type(e).__name__}: {e}', file=sys.stderr); self.close_connection = True
            self.enviar('Petición no válida', 400, 'text/plain; charset=utf-8')

    def post(self):
        if not self.preparar(): return self.enviar('Host no permitido', 403, 'text/plain; charset=utf-8')
        try: n = int(self.headers.get('Content-Length', '0'))
        except ValueError: n = -1
        tope = MAX_RESTAURAR if self.path == '/datos/restaurar' else MAX
        if not 0 <= n <= tope:
            self.close_connection = True
            return self.enviar('Petición demasiado grande', 413, 'text/plain; charset=utf-8')
        body = self.rfile.read(n); ctype = self.headers.get('Content-Type', ''); datos, ficheros = {}, {}
        if ctype.startswith('multipart/form-data'):
            msg = BytesParser(policy=policy.HTTP).parsebytes(b'Content-Type: ' + ctype.encode() + b'\r\n\r\n' + body)
            for part in msg.iter_parts():
                nombre = part.get_param('name', header='content-disposition')
                contenido = part.get_payload(decode=True) or b''
                if part.get_filename() is not None: ficheros[nombre] = contenido
                else: datos[nombre] = contenido.decode('utf-8', 'replace')
        else:
            datos = {k: v[0] for k, v in parse_qs(body.decode('utf-8', 'replace'), keep_blank_values=True).items()}
        origen = self.headers.get('Origin')
        if (origen and origen != f"http://{self.headers.get('Host')}") or not hmac.compare_digest(datos.get('csrf', '').encode(), self.token(self.sid).encode()):
            return self.enviar('Solicitud rechazada (CSRF). Vuelve a cargar la página.', 403, 'text/plain; charset=utf-8')
        self.despachar('POST', datos, ficheros)

    def despachar(self, metodo, datos, ficheros):
        try: url = urlparse(self.path)
        except ValueError: return self.enviar('Dirección no válida', 400, 'text/plain; charset=utf-8')
        partes = [x for x in url.path.split('/') if x]
        q = {k: v[0] for k, v in parse_qs(url.query).items()}
        con = self.con = N.conectar(self.server.bd)
        try:
            with con:   # transacción: confirma o deshace
                # cada escritura toma el bloqueo antes de comprobar el estado (evita añadir líneas a un presupuesto ya enviado)
                if metodo == 'POST' and partes[:1] != ['datos']: con.execute('BEGIN IMMEDIATE')
                self.ruta(con, metodo, partes, q, datos, ficheros)
        except N.Error as e:
            con.rollback(); self.pagina('No se pudo completar', f'<div class="err">{h(e)}</div><p>Usa «atrás» en el navegador para corregirlo.</p>', 400)
        except (BrokenPipeError, ConnectionResetError): pass
        except OverflowError:   # identificador desmesurado en la dirección
            con.rollback(); self.pagina('No encontrado', '', 404)
        except Exception as e:
            con.rollback()
            print(f'ERROR {type(e).__name__}: {e}', file=sys.stderr)
            self.pagina('Error interno', '<div class="err">Algo ha fallado. Mira la consola.</div>', 500)
        finally: con.close(); self.con = None

    def ruta(self, con, m, p, q, d, f):
        hoy = dt.date.today()
        if not p: return self.inicio(con, hoy)
        sec = p[0]
        if sec == 'e' and len(p) >= 2 and p[1] in N.ENT: return self.entidad(con, m, p[1], p[2:], q, d, f)
        if sec == 'presupuestos': return self.presupuestos(con, m, p[1:], d, hoy)
        if sec == 'rentabilidad': return self.rentab(con)
        if sec == 'informe': return self.informe(con, q.get('mes') or hoy.strftime('%Y-%m'), len(p) > 1 and p[1] == 'pdf')
        if sec == 'datos': return self.datos(con, m, p[1:], d, f)
        if sec == 'ajustes':
            if m == 'POST':
                N.guardar_ajustes(con, d); return self.ir('/ajustes?ok=1')
            a = N.ajustes(con)
            campos = ''.join(f'<label>{t}<input name="{k}" value="{h(a[k])}"></label>' for k, t in
                             [('titular','Titular'),('nif','NIF'),('domicilio','Domicilio'),('email','Correo'),('telefono','Teléfono'),('coste_hora','Coste de la hora propia (€), ver 14_FINANZAS'),('iva','IVA (%)')])
            return self.pagina('Ajustes', f'<form class="f" method="post">{self.csrf()}{campos}<button>Guardar</button></form>')
        self.pagina('No encontrado', '', 404)

    def tabla(self, cab, filas):
        if not filas: return '<p>No hay registros.</p>'
        return '<table><tr>' + ''.join(f'<th>{h(c)}</th>' for c in cab) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in filas) + '</table>'

    def inicio(self, con, hoy):
        cards = ''.join(f'<div class="card"><span>{h(k)}</span><b>{h(v)}</b></div>' for k, v in N.kpis(con, hoy))
        cuerpo = f'<div class="cards">{cards}</div>'
        for titulo, fs in N.avisos(con, hoy).items():
            cuerpo += f'<h2>{h(titulo)} ({len(fs)})</h2>' + self.tabla(['Asunto', 'Cliente', 'Fecha'], [[h(x['texto']), h(x['cliente']), f'<span class="{"mal" if x["fecha"] < hoy.isoformat() else ""}">{h(N.fecha_es(x["fecha"]))}</span>'] for x in fs])
        self.pagina('Inicio', cuerpo)

    def valor(self, campo, v, refs):
        if v is None: return ''
        if campo['t'].startswith('ref:'): return h(refs[campo['n']].get(v, v))
        if campo['t'] == 'fecha': return h(N.fecha_es(v))
        if campo['t'] == 'num': return h(N.eur(v)) if campo['n'] in ('valor', 'precio', 'cuota', 'coste_variable') else dec(v)
        return h(v)

    def entidad(self, con, m, ent, resto, q, d, f):
        titulo, campos, cols = N.ENT[ent]
        por_nombre = {c['n']: c for c in campos}
        base = f'/e/{ent}'
        if resto == ['csv']:
            return self.descarga(N.exportar_csv(con, ent), f'{ent}.csv', 'text/csv; charset=utf-8')
        if m == 'POST':
            if resto == ['importar']:
                n = N.importar_csv(con, ent, f.get('archivo', b''))
                return self.pagina(titulo, f'<div class="ok">Importadas {n} filas.</div><a class="btn" href="{base}">Volver</a>')
            if len(resto) == 2 and resto[1] == 'borrar' and resto[0].isdigit():
                N.borrar(con, ent, int(resto[0])); return self.ir(base)
            if resto == ['nuevo']: N.guardar(con, ent, d); return self.ir(base + '?ok=1')
            if len(resto) == 1 and resto[0].isdigit(): N.guardar(con, ent, d, int(resto[0])); return self.ir(base + '?ok=1')
            return self.pagina('No encontrado', '', 404)
        refs = {c['n']: N.nombres(con, c['t'][4:]) for c in campos if c['t'].startswith('ref:')}
        if not resto:
            buscar = q.get('q', '').lower()
            noda = ent == 'oportunidades'
            filas = []
            for r in N.filas(con, f'SELECT * FROM {ent} ORDER BY id DESC'):
                celdas = [self.valor(por_nombre[c], r[c], refs) for c in cols]
                if buscar and buscar not in ' '.join(celdas).lower(): continue
                if noda:
                    n = N.indice_noda(r)
                    celdas.append('sin puntuar' if not n else f'<b>{n[0]}</b> · {h(n[1])}' + (' <span class="mal">VETO: análisis previo</span>' if n[2] else ''))
                filas.append([f'<a href="{base}/{r["id"]}">{celdas[0] or "(sin texto)"}</a>', *celdas[1:]])
            barra = (f'<div class="acc"><a class="btn" href="{base}/nuevo">Nuevo</a><a class="btn sec" href="{base}/csv">Exportar CSV</a>'
                     f'<form method="get" class="acc" style="margin:0"><input name="q" placeholder="Buscar" value="{h(q.get("q",""))}"><button class="sec">Buscar</button></form>'
                     f'<form method="post" action="{base}/importar" enctype="multipart/form-data" class="acc" style="margin:0">{self.csrf()}<input type="file" name="archivo" accept=".csv" required><button class="sec">Importar CSV</button></form></div>')
            return self.pagina(titulo, barra + self.tabla([por_nombre[c]['l'] for c in cols] + (['Índice NODA'] if noda else []), filas))
        if resto[0] == 'nuevo': reg, rid = {}, None
        elif resto[0].isdigit():
            fs = N.filas(con, f'SELECT * FROM {ent} WHERE id=?', (int(resto[0]),))
            if not fs: return self.pagina('No encontrado', '', 404)
            reg, rid = fs[0], fs[0]['id']
        else: return self.pagina('No encontrado', '', 404)
        campos_html = ''
        for c in campos:
            v = reg.get(c['n'])
            if v is None: v = c['d'] if rid is None and c['d'] else (hoy_iso() if rid is None and c['t'] == 'fecha' and c['req'] else '')
            req = 'required' if c['req'] else ''
            if c['t'] == 'area': ctl = f'<textarea name="{c["n"]}" {req}>{h(v)}</textarea>'
            elif c['t'] in ('lista', 'escala') or c['t'].startswith('ref:'):
                if c['t'] == 'lista': ops = [(o, o) for o in c['ops']]
                elif c['t'] == 'escala': ops = [(i, i) for i in range(1, 6)]
                else: ops = list(refs[c['n']].items())
                ctl = f'<select name="{c["n"]}" {req}><option value=""></option>' + ''.join(f'<option value="{h(k)}" {"selected" if str(k) == str(v) else ""}>{h(t)}</option>' for k, t in ops) + '</select>'
            else:
                if c['t'] == 'num' and v != '': v = f'{v:.10g}'.replace('.', ',')
                ctl = f'<input name="{c["n"]}" type="{"date" if c["t"] == "fecha" else "text"}" value="{h(v)}" {req}>'
            campos_html += f'<label>{h(c["l"])}{" *" if c["req"] else ""}{ctl}</label>'
        extra = ''
        if ent == 'oportunidades' and rid:
            n = N.indice_noda(reg)
            extra = f'<div class="ok">Índice NODA: <b>{n[0]}/100</b> · {h(n[1])}{" · VETO" if n[2] else ""}</div>' if n else '<div class="err">Puntúa los nueve criterios para calcular el Índice NODA.</div>'
        borrar = (f'<form method="post" action="{base}/{rid}/borrar" style="margin-top:14px">{self.csrf()}<label><input type="checkbox" required> Confirmo que quiero borrarlo</label><button class="peligro">Borrar</button></form>' if rid else '')
        self.pagina(f'{titulo}: {"nuevo" if rid is None else "editar"}', f'{extra}<form class="f" method="post" action="{base}/{rid or "nuevo"}">{self.csrf()}{campos_html}<button>Guardar</button> <a href="{base}">Cancelar</a></form>{borrar}')

    def presupuestos(self, con, m, resto, d, hoy):
        if m == 'POST':
            if resto == ['nuevo']:
                i = N.crear_presupuesto(con, d.get('cliente_id', ''), d.get('fecha', ''), d.get('validez', '30'), d.get('notas', ''))
                return self.ir(f'/presupuestos/{i}')
            if len(resto) == 2 and resto[0].isdigit():
                i, accion = int(resto[0]), resto[1]
                if accion == 'linea': N.anadir_linea(con, i, d.get('concepto', ''), d.get('cantidad', ''), d.get('precio', ''))
                elif accion == 'quitar' and d.get('linea', '').isdigit(): N.quitar_linea(con, i, int(d['linea']))
                elif accion == 'estado': N.cambiar_estado(con, i, d.get('estado', ''))
                elif accion == 'borrar': N.borrar_presupuesto(con, i); return self.ir('/presupuestos')
                else: return self.pagina('No encontrado', '', 404)
                return self.ir(f'/presupuestos/{i}?ok=1')
            return self.pagina('No encontrado', '', 404)
        clientes = N.nombres(con, 'clientes')
        if resto == ['csv']: return self.descarga(N.exportar_csv(con, 'presupuestos'), 'presupuestos.csv', 'text/csv; charset=utf-8')
        if not resto:
            ops = ''.join(f'<option value="{k}">{h(v)}</option>' for k, v in clientes.items())
            filas = []
            for r in N.filas(con, 'SELECT id FROM presupuestos ORDER BY id DESC'):
                p = N.presupuesto(con, r['id'])
                filas.append([f'<a href="/presupuestos/{p["id"]}">{h(p["numero"])}</a>', h(clientes.get(p['cliente_id'])), h(N.fecha_es(p['fecha'])), h(p['estado']), N.eur(p['base']), N.eur(p['total'])])
            form = (f'<form class="f" method="post" action="/presupuestos/nuevo">{self.csrf()}<label>Cliente<select name="cliente_id" required><option></option>{ops}</select></label>'
                    f'<label>Fecha<input type="date" name="fecha" value="{hoy.isoformat()}" required></label><label>Validez (días)<input name="validez" value="30"></label>'
                    f'<label>Condiciones y notas<textarea name="notas">Forma de pago: 50 % al aceptar y 50 % a la entrega.</textarea></label><button>Crear borrador</button></form>')
            return self.pagina('Presupuestos', '<div class="acc"><a class="btn sec" href="/presupuestos/csv">Exportar CSV</a></div>' + self.tabla(['Número', 'Cliente', 'Fecha', 'Estado', 'Base', 'Total con IVA'], filas) + '<h2>Nuevo presupuesto</h2>' + form)
        if not resto[0].isdigit(): return self.pagina('No encontrado', '', 404)
        i = int(resto[0]); p = N.presupuesto(con, i)
        if len(resto) == 2 and resto[1] == 'pdf':
            return self.descarga(N.pdf_de_html(N.html_presupuesto(con, i, self.server.demo)), f'{p["numero"]}.pdf', 'application/pdf')
        b = p['estado'] == 'borrador'
        def post(accion, dentro): return f'<form method="post" action="/presupuestos/{i}/{accion}" style="display:inline">{self.csrf()}{dentro}</form>'
        filas = [[h(l['concepto']), dec(l['cantidad']), N.eur(l['precio']), N.eur(l['importe']), post('quitar', f'<input type="hidden" name="linea" value="{l["id"]}"><button class="sec">Quitar</button>') if b else ''] for l in p['lineas']]
        acc = f'<a class="btn" href="/presupuestos/{i}/pdf">Descargar PDF</a>' + ''.join(post('estado', f'<input type="hidden" name="estado" value="{e}"><button class="sec">Marcar como {e}</button>') for e in N.TRANSICIONES[p['estado']]) + (post('borrar', '<button class="peligro">Borrar borrador</button>') if b else '')
        cuerpo = f'<div class="acc">{acc}</div><p>{h(clientes.get(p["cliente_id"]))} · {h(N.fecha_es(p["fecha"]))} · estado: <b>{h(p["estado"])}</b></p>'
        cuerpo += self.tabla(['Concepto', 'Cantidad', 'Precio', 'Importe', ''], filas)
        cuerpo += f'<p>Base {N.eur(p["base"])} · IVA {p["iva"]:g} % {N.eur(p["cuota_iva"])} · <b>Total {N.eur(p["total"])}</b></p>'
        if b:
            paquetes = ' · '.join(f'{x["nombre"]}: {x["precio"]} €' for x in N.NEGOCIO['precios']['paquetes'][1:])
            cuerpo += f'<h2>Añadir línea</h2><form class="f" method="post" action="/presupuestos/{i}/linea">{self.csrf()}<label>Concepto<input name="concepto" required></label><label>Cantidad<input name="cantidad" value="1" required></label><label>Precio unitario sin IVA<input name="precio" required></label><button>Añadir</button><p>Tarifa orientativa: {h(paquetes)}</p></form>'
        else: cuerpo += '<p>Emitido: ya no se puede modificar. El sistema no envía correos: envíalo tú.</p>'
        self.pagina(p['numero'], cuerpo)

    def rentab(self, con):
        filas = []
        for r in N.rentabilidad(con):
            pct = '' if r['margen_pct'] is None else f'<span class="{"mal" if r["margen_pct"] < 0 else ""}">{r["margen_pct"]:.0f} %</span>'
            filas.append([h(r['nombre']), h(r['cliente']), N.eur(r['precio']), dec(r['horas_previstas'] or 0), dec(r['reales']), '' if r['desviacion'] is None else f'{r["desviacion"]:+.0f} %', N.eur(r['coste']), N.eur(r['margen']), pct, '' if r['por_hora'] is None else N.eur(r['por_hora'])])
        self.pagina('Rentabilidad por proyecto', f'<p>Coste de la hora propia: {h(N.ajustes(con)["coste_hora"])} € (Ajustes). Coste = horas reales × coste hora + terceros. En proyectos en curso el margen es provisional.</p>'
                    + self.tabla(['Proyecto', 'Cliente', 'Precio', 'H. previstas', 'H. reales', 'Desviación', 'Coste', 'Margen', 'Margen %', '€/hora'], filas))

    def informe(self, con, mes, pdf):
        datos = N.informe(con, mes)
        tabla = self.tabla(['Indicador', mes], [[h(a), h(b)] for a, b in datos])
        if pdf:
            doc = (f'<!doctype html><meta charset=utf-8><style>body{{font:10pt sans-serif}}td,th{{border-bottom:.5pt solid #ccc;padding:2mm;text-align:left}}table{{width:100%;border-collapse:collapse}}</style>'
                   f'<h1>Nodavecta · Informe mensual {h(mes)}</h1>{"<p><b>EJEMPLO FICTICIO (datos de demostración)</b></p>" if self.server.demo else ""}{tabla}')
            return self.descarga(N.pdf_de_html(doc), f'informe-{mes}.pdf', 'application/pdf')
        self.pagina('Informe mensual', f'<div class="acc"><form class="acc" style="margin:0"><input type="month" name="mes" value="{h(mes)}"><button class="sec">Ver</button></form><a class="btn" href="/informe/pdf?mes={h(mes)}">Descargar PDF</a></div>{tabla}')

    def datos(self, con, m, resto, d, f):
        if m == 'POST' and resto == ['copia']:
            with tempfile.TemporaryDirectory() as t:
                data = N.copia(self.server.bd, Path(t)/'c.db').read_bytes()
            return self.descarga(data, f'nodavecta-{"demo-" if self.server.demo else ""}{dt.date.today():%Y%m%d}.db', 'application/octet-stream')
        if m == 'POST' and resto == ['restaurar']:
            if d.get('confirmo') != 'si': raise N.Error('Marca la casilla de confirmación')
            previa = N.restaurar(self.server.bd, f.get('archivo', b''), self.server.copias)
            return self.pagina('Datos y copias', f'<div class="ok">Restaurado. El estado anterior quedó en {h(previa)}</div>')
        self.pagina('Datos y copias', f'<p>Base de datos: <code>{h(self.server.bd.relative_to(N.ROOT) if self.server.bd.is_relative_to(N.ROOT) else self.server.bd)}</code></p><h2>Copia de seguridad</h2><form method="post" action="/datos/copia">{self.csrf()}<button>Descargar copia</button></form>'
                    f'<p>La copia contiene datos personales y no va cifrada: guárdala en un soporte cifrado.</p><h2>Restaurar</h2><form class="f" method="post" action="/datos/restaurar" enctype="multipart/form-data">{self.csrf()}'
                    '<label>Archivo .db<input type="file" name="archivo" accept=".db" required></label><label><input type="checkbox" name="confirmo" value="si" required> Sustituye TODOS los datos actuales</label><button class="peligro">Restaurar</button></form>'
                    '<h2>CSV</h2><p>Cada listado tiene exportación e importación propias.</p>')

def dec(x): return f'{x:g}'.replace('.', ',')

def hoy_iso(): return dt.date.today().isoformat()

def main():
    a = argparse.ArgumentParser(description=__doc__)
    a.add_argument('--demo', action='store_true', help='base de datos de demostración (ficticia)')
    a.add_argument('--puerto', type=int, default=8765)
    a = a.parse_args()
    ruta = N.AQUI/'datos'/('demo.db' if a.demo else 'nodavecta.db')
    if a.demo and not ruta.exists():
        import demo; demo.sembrar(ruta)
    srv = App(ruta, a.puerto, a.demo)
    print(f'Abre http://127.0.0.1:{a.puerto}   (base: {ruta.name}; Ctrl+C para salir)')
    try: srv.serve_forever()
    except KeyboardInterrupt: pass

if __name__ == '__main__': main()
