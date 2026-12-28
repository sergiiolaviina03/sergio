#!/usr/bin/env python3
"""Banco de pruebas web del laboratorio Nodavecta. Solo escucha en 127.0.0.1.
Uso: python3 app.py [--puerto 8765]"""
import argparse, html, json, mimetypes, re, secrets, shutil, sys, threading
from email import policy
from email.parser import BytesParser
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, quote, unquote, urlsplit

from comun.base import LAB, MAX_FICHERO, demos, cargar_motor, ejecutar, decidir, cargar_json

RAIZ = LAB.parent
TRABAJO = LAB / '.trabajo'
TOKEN = secrets.token_urlsafe(24)
MAX_PETICION = 4 * 1024 * 1024
MAX_FICHEROS = 40
TEXTO = {'.csv', '.txt', '.json', '.jsonl', '.md', '.eml'}
CERROJOS = {}
e = lambda s: html.escape(str(s), quote=True)

def marca():
    return json.loads((RAIZ / '_sistema/datos/marca.json').read_text())['colores']

def css():
    c = marca()
    fuentes = ''.join(f"@font-face{{font-family:'{fam}';font-weight:{peso};src:url(/fuente/{f})}}" for fam, peso, f in (
        ('Inter', 400, 'Inter-Regular.otf'), ('Inter', 500, 'Inter-Medium.otf'), ('Inter', 600, 'Inter-SemiBold.otf'), ('Inter', 700, 'Inter-Bold.otf'),
        ('InterD', 700, 'InterDisplay-Bold.otf'), ('JBM', 400, 'JetBrainsMono-Regular.ttf')))
    variables = ''.join(f'--{k}:{v};' for k, v in c.items())
    return fuentes + ':root{' + variables + '}' + (LAB / 'comun/app.css').read_text()

def espacio(slug):
    """Copia de trabajo de la demo: los datos de ejemplo nunca se modifican."""
    base = TRABAJO / slug
    if not (base / 'entrada').exists():
        shutil.copytree(LAB / slug / 'datos', base / 'entrada')
    (base / 'salidas').mkdir(parents=True, exist_ok=True)
    return base

def nombre_seguro(n, extensiones):
    n = Path(str(n).replace('\\', '/')).name
    n = re.sub(r'[^\w.\- ()]', '_', n).lstrip('. ')
    raiz, ext = Path(n).stem, Path(n).suffix
    n = raiz.encode()[:120].decode('utf-8', 'ignore') + ext[:10]   # los sistemas de ficheros limitan en bytes
    if not n or Path(n).suffix.lower() not in extensiones:
        raise ValueError(f'tipo de fichero no admitido; esta demo acepta {", ".join(extensiones)}')
    return n

def como_texto(p):
    if p.suffix.lower() not in TEXTO or p.stat().st_size > 60_000:
        return None
    d = p.read_bytes()
    if b'\x00' in d:
        return None
    try:
        return d.decode('utf-8-sig')
    except UnicodeDecodeError:
        return None

# ---------- vistas ----------
def pagina(titulo, cuerpo):
    return f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)} · Laboratorio Nodavecta</title><link rel="stylesheet" href="/app.css"><link rel="icon" href="/logo/favicon.svg"></head><body>
<header class="barra"><a href="/"><img src="/logo/horizontal-blanco.svg" alt="Nodavecta" height="28"></a><span>Laboratorio de automatizaciones</span>
<em>Datos ficticios · se ejecuta en este equipo · no envía nada</em></header><main>{cuerpo}</main></body></html>'''

def portada():
    tarjetas = ''
    for slug in demos():
        m = cargar_motor(slug).META
        tarjetas += f'<a class="tarjeta" href="/demo/{e(slug)}"><span class="num">{e(slug[:2])}</span><h2>{e(m["nombre"])}</h2><p>{e(m["problema"])}</p><b>Probar →</b></a>'
    return pagina('Demostraciones', f'''<section class="hero"><h1>Quince automatizaciones que se ejecutan de verdad</h1>
<p>Cambia los datos de entrada, pulsa «Ejecutar» y revisa el resultado, las excepciones y el registro. Lo <span class="auto">automático</span> va en cobalto;
lo que <span class="humano">decide una persona</span>, en naranja.</p></section><div class="rejilla">{tarjetas}</div>''')

def formulario(accion, contenido, clase='', multipart=False):
    enc = ' enctype="multipart/form-data"' if multipart else ''
    return f'<form method="post" action="{e(accion)}" class="{clase}"{enc}><input type="hidden" name="token" value="{TOKEN}">{contenido}</form>'

ESTADOS = {'Estado', 'Resultado', 'Situación', 'Respuesta', 'Respuesta (texto literal)'}

def celda(v, columna=''):
    s = str(v)
    clase = 'h' if columna in ESTADOS and re.search(r'revisión|pendiente|vencid|rechaz|error|bloque|denegad|rotura|devuelt|descart|no válid|incomplet|desconocid|incoherente|no hay existencias|no puedo|no lo sé|no atendida|spam|imposible', s, re.I) else ''
    if len(s) <= 18:
        clase += ' c'
    return f'<td class="{clase}">{e(s)}</td>'

def vista_demo(slug, aviso=''):
    m = cargar_motor(slug).META
    base = espacio(slug); ent, sal = base / 'entrada', base / 'salidas'
    u = f'/demo/{slug}'
    editores = ''
    ficheros = sorted(p for p in ent.iterdir() if p.is_file())
    abiertos = 0
    for i, p in enumerate(ficheros):
        t = como_texto(p)
        enlace = f'/entrada/{slug}/{quote(p.name)}'
        if t is None:
            editores += f'<div class="binario"><code>{e(p.name)}</code><span>{f"{p.stat().st_size:,}".replace(",", ".")} bytes</span><a href="{enlace}" target="_blank">ver</a><label><input type="checkbox" name="quitar" value="{e(p.name)}"> quitar</label></div>'
        else:
            abre = ' open' if abiertos < 1 and p.suffix != '.md' else ''
            abiertos += bool(abre)
            filas = min(14, max(4, t.count('\n') + 2))
            editores += f'<details{abre}><summary><code>{e(p.name)}</code></summary><textarea name="f:{e(p.name)}" rows="{filas}" spellcheck="false">\n{e(t)}</textarea><label><input type="checkbox" name="quitar" value="{e(p.name)}"> quitar este fichero</label></details>'
    subir = f'<label class="subir">Añadir o sustituir ficheros ({e(", ".join(m["extensiones"]))}, máx. 2 MB)<input type="file" name="subida" multiple accept="{e(",".join(m["extensiones"]))}"></label>'
    entrada = formulario(u + '/ejecutar', f'<p class="nota">{e(m["entrada"])}</p>{editores}{subir}<div class="acciones"><button class="principal">Ejecutar</button></div>', multipart=True) + \
              formulario(u + '/restablecer', '<button class="secundario">Restablecer datos de ejemplo</button>', 'suelto')
    res = cargar_json(sal / 'resultado.json', None)
    if res:
        cifras = ''.join(f'<div class="cifra"><b>{e(c["n"])}</b><span>{e(c["t"])}</span></div>' for c in res['cifras'])
        tablas = ''
        for t in res['tablas']:
            cab = ''.join(f'<th>{e(c)}</th>' for c in t['columnas'])
            filas = ''.join('<tr>' + ''.join(celda(v, c) for c, v in zip(t['columnas'], f)) + '</tr>' for f in t['filas'][:60]) or f'<tr><td colspan="{len(t["columnas"])}" class="vacio">Sin filas</td></tr>'
            mas = f'<p class="nota">Se muestran 60 de {len(t["filas"])} filas; el resto está en los ficheros generados.</p>' if len(t['filas']) > 60 else ''
            tablas += f'<h3>{e(t["titulo"])}</h3><div class="tabla"><table><thead><tr>{cab}</tr></thead><tbody>{filas}</tbody></table></div>{mas}'
        gen = sorted(p for p in sal.rglob('*') if p.is_file() and p.name not in ('estado.json', 'resultado.json', 'decisiones.json', 'excepciones.json'))
        enlaces = ''.join(f'<li><a href="/salida/{slug}/{quote(p.relative_to(sal).as_posix())}">{e(p.relative_to(sal).as_posix())}</a></li>' for p in gen[:40])
        resultado = f'<p class="mensaje {"" if res["ok"] else "fallo"}">{e(res["mensaje"])} <small>Ejecución {e(res["run"])} · {e(res["ms"])} ms</small></p><div class="cifras">{cifras}</div>{tablas}<h3>Ficheros generados</h3><ul class="ficheros">{enlaces}</ul>'
    else:
        resultado = '<p class="vacio">Todavía no se ha ejecutado. Pulsa «Ejecutar».</p>'
    cola = cargar_json(sal / 'excepciones.json', [])
    exc = ''
    for x in cola:
        botones = f'<input type="hidden" name="id" value="{e(x["id"])}"><input name="nota" placeholder="Nota (opcional)" maxlength="300">'
        if x['aprobable']:
            botones += '<button name="accion" value="aprobar" class="aprobar">Aprobar</button>'
        botones += '<button name="accion" value="rechazar" class="secundario">Rechazar</button>' if x['aprobable'] else '<span class="nota">Hay que corregir la entrada y volver a ejecutar.</span>'
        exc += f'<li><div><code>{e(x["id"])}</code><strong>{e(x["motivo"])}</strong><p>{e(x["detalle"])}</p></div>{formulario(u + "/decidir", botones, "decidir") if x["aprobable"] else "<p class=nota>Corregir en la entrada y volver a ejecutar.</p>"}</li>'
    exc = f'<ul class="cola">{exc}</ul>' if exc else '<p class="vacio">' + ('No hay casos pendientes.' if res else 'La cola aparecerá tras ejecutar.') + '</p>'
    registro = ''
    f = sal / 'registro.jsonl'
    if f.exists():
        for linea in f.read_text(encoding='utf-8').splitlines()[-30:]:
            try:
                ev = json.loads(linea)
            except ValueError:
                continue
            registro += f'<tr class="{e(ev["nivel"])}"><td>{e(ev["ts"][11:23])}</td><td>{e(ev["run"])}</td><td>{e(ev["nivel"])}</td><td>{e(ev["paso"])}</td><td>{e(ev["mensaje"][:220])}</td></tr>'
    registro = f'<div class="tabla registro"><table><thead><tr><th>Hora (UTC)</th><th>Ejecución</th><th>Nivel</th><th>Paso</th><th>Mensaje</th></tr></thead><tbody>{registro}</tbody></table></div>' if registro else '<p class="vacio">Sin eventos.</p>'
    limites = ''.join(f'<li>{e(x)}</li>' for x in m['limitaciones'])
    aviso = f'<p class="aviso" role="alert">{e(aviso)}</p>' if aviso else ''
    return pagina(m['nombre'], f'''{aviso}<section class="intro"><p class="migas"><a href="/">Demostraciones</a> / {e(slug)}</p><h1>{e(m["nombre"])}</h1>
<p>{e(m["que_hace"])}</p><details><summary>Limitaciones de esta demostración</summary><ul>{limites}</ul></details></section>
<section id="entrada" class="caja"><h2>1 · Entrada</h2>{entrada}</section>
<section id="resultado" class="caja"><h2>2 · Resultado</h2>{resultado}</section>
<section id="excepciones" class="caja humano-caja"><h2>3 · Decide una persona <span class="chip">{len(cola)}</span></h2>{exc}</section>
<section id="registro" class="caja"><h2>4 · Registro de ejecución</h2>{registro}</section>''')

class Manejador(BaseHTTPRequestHandler):
    server_version = 'LaboratorioNodavecta'
    sys_version = ''
    timeout = 30   # corta conexiones que no terminan de enviar

    def log_message(self, fmt, *args):
        sys.stderr.write('[app] ' + (fmt % args) + '\n')

    def enviar(self, codigo, cuerpo, tipo='text/html; charset=utf-8', extra=None):
        if isinstance(cuerpo, str):
            cuerpo = cuerpo.encode('utf-8')
        self.send_response(codigo)
        cab = {'Content-Type': tipo, 'Content-Length': str(len(cuerpo)), 'X-Content-Type-Options': 'nosniff', 'Referrer-Policy': 'same-origin',
               'Content-Security-Policy': "default-src 'none'; style-src 'self'; font-src 'self'; img-src 'self'; form-action 'self'; frame-ancestors 'none'; base-uri 'none'",
               'Cache-Control': 'no-store', 'X-Frame-Options': 'DENY', 'Cross-Origin-Resource-Policy': 'same-origin', **(extra or {})}
        for k, v in cab.items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != 'HEAD':
            self.wfile.write(cuerpo)

    def error_(self, codigo, msg):
        self.enviar(codigo, pagina('Error', f'<section class="caja"><h1>Error {codigo}</h1><p>{e(msg)}</p><p><a href="/">Volver</a></p></section>'))

    def host_valido(self):
        puerto = self.server.server_address[1]
        return self.headers.get('Host') in (f'127.0.0.1:{puerto}', f'localhost:{puerto}')  # evita DNS rebinding

    def fichero(self, base, rel):
        try:
            p = (base / rel).resolve()
            valido = p.is_relative_to(base.resolve()) and p.is_file()
        except (ValueError, OSError):   # byte nulo, nombre demasiado largo…
            valido = False
        if not valido:
            return self.error_(404, 'No encontrado')
        tipos = {'.pdf': 'application/pdf', '.svg': 'image/svg+xml', '.otf': 'font/otf', '.ttf': 'font/ttf', '.png': 'image/png'}
        tipo = tipos.get(p.suffix.lower())
        extra = {}
        if not tipo:
            if p.suffix.lower() in ('.txt', '.json', '.jsonl', '.eml', '.md'):
                tipo = 'text/plain; charset=utf-8'
            else:
                tipo = mimetypes.guess_type(p.name)[0] or 'application/octet-stream'
                extra = {'Content-Disposition': f"attachment; filename*=UTF-8''{quote(p.name)}"}
        self.enviar(200, p.read_bytes(), tipo, extra)

    def protegido(self, accion):
        """Ningún fallo imprevisto deja la conexión colgada ni enseña la traza."""
        try:
            accion()
        except (BrokenPipeError, ConnectionResetError, TimeoutError):
            self.close_connection = True
        except Exception as ex:
            sys.stderr.write(f'[app] ERROR {type(ex).__name__}: {ex}\n')
            self.close_connection = True
            self.error_(500, 'Algo ha fallado. Mira la consola.')

    def do_GET(self):
        self.protegido(self.get)

    def do_POST(self):
        self.protegido(self.post)

    def get(self):
        if not self.host_valido():
            return self.error_(400, 'Cabecera Host no permitida')
        ruta = unquote(urlsplit(self.path).path)
        partes = ruta.strip('/').split('/', 2)
        if ruta == '/':
            return self.enviar(200, portada())
        if ruta == '/app.css':
            return self.enviar(200, css(), 'text/css; charset=utf-8')
        if partes[0] == 'fuente' and len(partes) == 2:
            return self.fichero(RAIZ / '_sistema/fuentes', partes[1])
        if partes[0] == 'logo' and len(partes) == 2:
            carpeta = 'favicon' if partes[1].startswith('favicon') else 'logo/svg'
            return self.fichero(RAIZ / '02_IDENTIDAD_CORPORATIVA' / carpeta, partes[1])
        if len(partes) >= 2 and partes[1] in demos():
            if partes[0] == 'demo' and len(partes) == 2:
                with CERROJOS.setdefault(partes[1], threading.Lock()):
                    return self.enviar(200, vista_demo(partes[1]))
            if partes[0] in ('entrada', 'salida') and len(partes) == 3:
                sub = 'entrada' if partes[0] == 'entrada' else 'salidas'
                with CERROJOS.setdefault(partes[1], threading.Lock()):
                    return self.fichero(espacio(partes[1]) / sub, partes[2])
        self.error_(404, 'No encontrado')

    def do_HEAD(self):
        self.do_GET()

    def leer_formulario(self):
        """Devuelve (campos {nombre:[valores]}, ficheros [(nombre, bytes)])."""
        try:
            n = int(self.headers.get('Content-Length', ''))
        except ValueError:
            raise ValueError('petición sin longitud')
        if not 0 <= n <= MAX_PETICION:
            raise OverflowError
        cuerpo = self.rfile.read(n)
        ct = self.headers.get('Content-Type', '')
        campos, ficheros = {}, []
        if ct.startswith('multipart/form-data'):
            msg = BytesParser(policy=policy.compat32).parsebytes(b'Content-Type: ' + ct.encode('latin-1') + b'\r\n\r\n' + cuerpo)
            for parte in msg.get_payload() if msg.is_multipart() else []:
                nombre = parte.get_param('name', header='content-disposition')
                fich = parte.get_param('filename', header='content-disposition')
                datos = parte.get_payload(decode=True) or b''
                dec = lambda s: s.encode('ascii', 'surrogateescape').decode('utf-8', 'replace') if isinstance(s, str) else (s[2] if s else s)
                if fich is not None:
                    if dec(fich):
                        ficheros.append((dec(fich), datos))
                elif nombre:
                    campos.setdefault(dec(nombre), []).append(datos.decode('utf-8', 'replace'))
        else:
            campos = parse_qs(cuerpo.decode('utf-8', 'replace'), keep_blank_values=True)
        return campos, ficheros

    def post(self):
        if not self.host_valido():
            return self.error_(400, 'Cabecera Host no permitida')
        origen = self.headers.get('Origin')
        if origen and origen != 'null' and urlsplit(origen).netloc != self.headers.get('Host'):
            return self.error_(403, 'Origen no permitido')
        partes = urlsplit(self.path).path.strip('/').split('/')
        if len(partes) != 3 or partes[0] != 'demo' or partes[1] not in demos() or partes[2] not in ('ejecutar', 'decidir', 'restablecer'):
            return self.error_(404, 'No encontrado')
        slug, accion = partes[1], partes[2]
        try:
            campos, ficheros = self.leer_formulario()
        except OverflowError:
            self.close_connection = True
            return self.error_(413, 'La petición supera el límite de 4 MB.')
        except ValueError as ex:
            return self.error_(400, str(ex))
        if not secrets.compare_digest(campos.get('token', [''])[0].encode('utf-8', 'replace'), TOKEN.encode()):
            return self.error_(403, 'Formulario caducado: recarga la página.')
        with CERROJOS.setdefault(slug, threading.Lock()):
            base = espacio(slug); ent, sal = base / 'entrada', base / 'salidas'
            destino = 'resultado'
            try:
                if accion == 'restablecer':
                    shutil.rmtree(base); destino = 'entrada'
                elif accion == 'decidir':
                    decidir(sal, campos.get('id', [''])[0], campos.get('accion', [''])[0], campos.get('nota', [''])[0])
                    ejecutar(slug, ent, sal)
                else:
                    self.guardar_entrada(slug, ent, campos, ficheros)
                    ejecutar(slug, ent, sal)
            except (ValueError, KeyError) as ex:
                return self.enviar(400, vista_demo(slug, str(ex.args[0]) if ex.args else 'Petición no válida'))
        self.send_response(303); self.send_header('Location', f'/demo/{slug}#{destino}'); self.send_header('Content-Length', '0'); self.end_headers()

    def guardar_entrada(self, slug, ent, campos, ficheros):
        ext = cargar_motor(slug).META['extensiones']
        nuevos = []
        for nombre, datos in ficheros:  # validar todo antes de escribir nada
            if len(datos) > MAX_FICHERO:
                raise ValueError(f'{nombre[:60]}: supera 2 MB')
            nuevos.append((nombre_seguro(nombre, ext), datos))
        existentes = {p.name for p in ent.iterdir()}
        if len(existentes | {n for n, _ in nuevos}) > MAX_FICHEROS:
            raise ValueError(f'demasiados ficheros (máximo {MAX_FICHEROS})')
        for clave, valores in campos.items():
            if not clave.startswith('f:') or clave[2:] not in existentes:
                continue
            p = ent / clave[2:]
            texto = valores[0].replace('\r\n', '\n')
            antes = como_texto(p)
            if antes is not None and texto != antes.replace('\r\n', '\n'):
                if len(texto.encode()) > MAX_FICHERO:
                    raise ValueError('texto demasiado largo')
                p.write_text(texto, encoding='utf-8')
        for n in campos.get('quitar', []):
            if n in existentes:
                (ent / n).unlink(missing_ok=True)
        for n, datos in nuevos:
            (ent / n).write_bytes(datos)

def crear_servidor(puerto=8765):
    return ThreadingHTTPServer(('127.0.0.1', puerto), Manejador)

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('--puerto', type=int, default=8765)
    srv = crear_servidor(a.parse_args().puerto)
    print(f'Laboratorio en http://127.0.0.1:{srv.server_address[1]}/  (Ctrl+C para salir)')
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print('\nCerrado.')
