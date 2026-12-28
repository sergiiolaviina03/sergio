"""Contexto de ejecución común: registro JSONL, cola de excepciones con decisiones humanas,
estado persistente (idempotencia), escritura segura de CSV/XLSX y ejecución de motores.
Solo biblioteca estándar + openpyxl."""
import csv, hashlib, importlib.util, json, os, re, shutil, subprocess, sys, threading, time, traceback, unicodedata, uuid, zipfile
from datetime import datetime, timezone
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
MAX_FICHERO = 2 * 1024 * 1024        # 2 MB por fichero de entrada
MAX_DESCOMPRIMIDO = 20 * 1024 * 1024 # límite para XLSX/DOCX (bombas ZIP)
MAX_FILAS = 5000
MAX_ENTRADAS_ZIP = 2000
SEGUNDOS_PDF = 15
_CARGA = threading.RLock()
FICTICIO = 'EJEMPLO FICTICIO'

class EntradaInvalida(Exception):
    """El fichero no se puede procesar; se envía a la cola de excepciones."""

# ---------- utilidades ----------
def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else str(data).encode('utf-8', 'surrogatepass')).hexdigest()

def sin_surrogados(x):
    """Un JSON puede traer «\\ud800» suelto, que no se puede escribir en disco: se sustituye."""
    if isinstance(x, str):
        return re.sub(r'[\ud800-\udfff]', '?', x)
    if isinstance(x, list):
        return [sin_surrogados(v) for v in x]
    if isinstance(x, dict):
        return {sin_surrogados(k): sin_surrogados(v) for k, v in x.items()}
    return x

def norm(texto):
    """Minúsculas, sin acentos ni espacios repetidos."""
    t = unicodedata.normalize('NFKD', str(texto or ''))
    t = ''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'\s+', ' ', t).strip().lower()

def numero(valor):
    """Convierte '1.234,56 €', '1234.56', 1234.56 o '(12,00)' a float. Lanza ValueError."""
    if isinstance(valor, (int, float)) and not isinstance(valor, bool):
        r = float(valor)
    else:
        s = str(valor or '').replace('€', '').replace('EUR', '').replace('\xa0', '').replace(' ', '')
        neg = s.startswith('(') and s.endswith(')')
        s = s.strip('()')
        if ',' in s:
            s = s.replace('.', '').replace(',', '.')
        elif re.fullmatch(r'-?\d{1,3}(\.\d{3})+', s):
            s = s.replace('.', '')
        if not re.fullmatch(r'-?\d+(\.\d+)?', s):
            raise ValueError(f'importe no reconocido: {valor!r}')
        r = -float(s) if neg else float(s)
    if r != r or abs(r) > 1e12:
        raise ValueError('importe fuera de rango')
    return r

def fecha(valor):
    """Acepta AAAA-MM-DD, DD/MM/AAAA, DD-MM-AA, datetime. Devuelve date o lanza ValueError."""
    if isinstance(valor, datetime):
        return valor.date()
    if hasattr(valor, 'year') and hasattr(valor, 'month'):
        return valor
    s = str(valor or '').strip()
    for f in ('%Y-%m-%d', '%d/%m/%Y', '%d-%m-%Y', '%d.%m.%Y', '%d/%m/%y', '%d-%m-%y', '%Y/%m/%d'):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    meses = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
    m = re.fullmatch(r'(\d{1,2}) de (\w+) de (\d{4})', norm(s))
    if m and m.group(2) in meses:
        return datetime(int(m.group(3)), meses.index(m.group(2)) + 1, int(m.group(1))).date()
    raise ValueError(f'fecha no reconocida: {valor!r}')

def euros(x):
    return f'{x:,.2f}'.replace(',', '·').replace('.', ',').replace('·', '.') + ' €'

# ---------- validadores españoles ----------
_LETRAS = 'TRWAGMYFPDXBNJZSQVHLCKE'
def nif_valido(v):
    """Comprueba el dígito de control de DNI, NIE y CIF (no comprueba que exista)."""
    s = re.sub(r'[\s\-.]', '', str(v or '').upper())
    if re.fullmatch(r'\d{8}[A-Z]', s):
        return _LETRAS[int(s[:8]) % 23] == s[8]
    if re.fullmatch(r'[XYZ]\d{7}[A-Z]', s):
        return _LETRAS[int(str('XYZ'.index(s[0])) + s[1:8]) % 23] == s[8]
    if re.fullmatch(r'[ABCDEFGHJNPQRSUVW]\d{7}[0-9A-J]', s):
        d = s[1:8]
        total = sum(int(c) for c in d[1::2])
        total += sum(sum(divmod(int(c) * 2, 10)) for c in d[0::2])
        control = (10 - total % 10) % 10
        letra = 'JABCDEFGHI'[control]
        if s[0] in 'PQRSNW':
            return s[8] == letra
        if s[0] in 'ABEH':
            return s[8] == str(control)
        return s[8] in (str(control), letra)
    return False

def cif_ficticio(n, letra='B'):
    """Genera un CIF con control válido a partir de un número (solo para datos sintéticos)."""
    d = f'{n:07d}'
    total = sum(int(c) for c in d[1::2]) + sum(sum(divmod(int(c) * 2, 10)) for c in d[0::2])
    return f'{letra}{d}{(10 - total % 10) % 10}'

def dni_ficticio(n):
    return f'{n:08d}{_LETRAS[n % 23]}'

def iban_valido(v):
    s = re.sub(r'\s', '', str(v or '').upper())
    if not re.fullmatch(r'ES\d{22}', s):
        return False
    r = s[4:] + s[:4]
    return int(''.join(str(int(c, 36)) for c in r)) % 97 == 1

def iban_ficticio(cuenta):
    bban = f'{cuenta:020d}'
    control = 98 - int(bban + '142800') % 97
    return f'ES{control:02d}{bban}'

def email_valido(v):
    return bool(re.fullmatch(r"[A-Za-z0-9._%+\-]{1,64}@[A-Za-z0-9\-]+(\.[A-Za-z0-9\-]+)*\.[A-Za-z]{2,}", str(v or '')))

# ---------- escritura segura ----------
def celda_segura(v):
    """Neutraliza la inyección de fórmulas en CSV/XLSX (OWASP): antepone un apóstrofo."""
    if not isinstance(v, str):
        return v
    v = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff\ufffe\uffff]', '', v)
    if v[:1] in ('=', '+', '-', '@', '\t', '\r', '\n', '＝', '＋', '－', '＠') and not re.fullmatch(r'-?\d+([.,]\d+)?', v):
        return "'" + v
    return v

def escribir_csv(ruta, columnas, filas):
    ruta = Path(ruta); ruta.parent.mkdir(parents=True, exist_ok=True)
    with open(ruta, 'w', newline='', encoding='utf-8-sig', errors='replace') as f:
        w = csv.writer(f, delimiter=';')
        w.writerow([celda_segura(c) for c in columnas])
        w.writerows([[str(c).replace('.', ',') if isinstance(c, float) else celda_segura(c) for c in fila] for fila in filas])
    return ruta

def leer_csv(ruta):
    """Lee CSV con ; o , y codificación UTF-8 o Latin-1. Devuelve lista de dicts."""
    texto = leer_texto(ruta)
    if not texto.strip():
        raise EntradaInvalida('el fichero está vacío')
    primera = texto.splitlines()[0]
    sep = ';' if primera.count(';') >= primera.count(',') else ','
    try:
        filas = list(csv.DictReader(texto.splitlines(keepends=True), delimiter=sep, restval=''))
    except csv.Error as x:
        raise EntradaInvalida(f'CSV mal formado: {x}')
    if len(filas) > MAX_FILAS:
        raise EntradaInvalida(f'demasiadas filas (máximo {MAX_FILAS})')
    # celdas que faltan quedan vacías y las sobrantes (clave None) se descartan
    return [{k.strip().lower(): v.strip() for k, v in f.items() if k is not None} for f in filas]

def leer_texto(ruta):
    datos = leer_bytes(ruta)
    if b'\x00' in datos:
        raise EntradaInvalida('contenido binario donde se esperaba texto')
    for cod in ('utf-8-sig', 'cp1252'):
        try:
            return datos.decode(cod)
        except UnicodeDecodeError:
            pass
    raise EntradaInvalida('codificación de texto no reconocida')

def leer_bytes(ruta):
    ruta = Path(ruta)
    if not ruta.is_file():
        raise EntradaInvalida(f'falta el fichero {ruta.name}')
    if ruta.stat().st_size > MAX_FICHERO:
        raise EntradaInvalida('fichero mayor de 2 MB')
    return ruta.read_bytes()

def comprobar_zip(ruta):
    leer_bytes(ruta)
    try:
        with zipfile.ZipFile(ruta) as z:
            if len(z.infolist()) > MAX_ENTRADAS_ZIP or sum(i.file_size for i in z.infolist()) > MAX_DESCOMPRIMIDO:
                raise EntradaInvalida('contenido descomprimido excesivo')
    except zipfile.BadZipFile:
        raise EntradaInvalida('fichero ofimático dañado (no es un ZIP válido)')

def texto_pdf(ruta, paginas=10):
    """Texto de un PDF, extraído en un proceso aparte con tiempo y memoria acotados."""
    leer_bytes(ruta)
    try:
        r = subprocess.run([sys.executable, str(LAB / 'comun/pdf_texto.py'), str(Path(ruta).resolve()), str(paginas)],
                           capture_output=True, timeout=SEGUNDOS_PDF)
    except subprocess.TimeoutExpired:
        raise EntradaInvalida('el PDF tarda demasiado en procesarse (posible fichero malicioso)')
    if r.returncode == 3:
        raise EntradaInvalida('contenido descomprimido excesivo')
    if r.returncode == 5:
        raise EntradaInvalida(f'más de {paginas} páginas')
    if r.returncode != 0:
        raise EntradaInvalida('el PDF está dañado o no es un PDF')
    return r.stdout.decode('utf-8', 'replace')

def guardar_json(ruta, obj):
    ruta = Path(ruta); ruta.parent.mkdir(parents=True, exist_ok=True)
    tmp = ruta.with_name(ruta.name + '.tmp')
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=1, default=str), encoding='utf-8', errors='replace')
    os.replace(tmp, ruta)

def cargar_json(ruta, defecto):
    try:
        return json.loads(Path(ruta).read_text(encoding='utf-8'))
    except (FileNotFoundError, json.JSONDecodeError):
        return defecto

def libro_excel(ruta, hojas):
    """hojas = [(nombre, columnas, filas)]; cabecera con el color de marca y celdas saneadas."""
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook(); wb.remove(wb.active)
    for nombre, cols, filas in hojas:
        ws = wb.create_sheet(nombre[:31])
        ws.append(list(cols))
        for f in filas:
            ws.append([celda_segura(c) for c in f])
        for c in ws[1]:
            c.font = Font(bold=True, color='FFFFFF'); c.fill = PatternFill('solid', fgColor='0E1726')
            c.alignment = Alignment(vertical='center')
        for i, col in enumerate(cols):
            ancho = max([len(str(col))] + [len(str(f[i])) for f in filas[:200] if i < len(f)])
            ws.column_dimensions[ws.cell(1, i + 1).column_letter].width = min(50, ancho + 3)
        ws.freeze_panes = 'A2'
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    wb.save(ruta)
    return wb

# ---------- contexto ----------
class Ctx:
    def __init__(self, slug, entrada, salida):
        self.slug, self.entrada, self.salida = slug, Path(entrada), Path(salida)
        self.salida.mkdir(parents=True, exist_ok=True)
        self.run_id = uuid.uuid4().hex[:8]
        self.estado = cargar_json(self.salida / 'estado.json', {})
        self.decisiones = cargar_json(self.salida / 'decisiones.json', {})
        self.cola = {}       # id -> excepción pendiente
        self.eventos = []
        self.errores = 0

    def log(self, paso, mensaje, nivel='INFO', **datos):
        ev = {'ts': datetime.now(timezone.utc).isoformat(timespec='milliseconds'), 'run': self.run_id,
              'demo': self.slug, 'nivel': nivel, 'paso': paso, 'mensaje': mensaje}
        if datos:
            ev['datos'] = datos
        self.eventos.append(ev)
        with open(self.salida / 'registro.jsonl', 'a', encoding='utf-8', errors='replace') as f:
            f.write(json.dumps(ev, ensure_ascii=False, default=str) + '\n')

    def excepcion(self, id_, motivo, detalle='', aprobable=True, **datos):
        """Envía un caso a revisión humana. Si la persona ya decidió, devuelve la decisión
        ('aprobar' | 'rechazar') y no lo vuelve a encolar. Si no, devuelve None.
        La decisión queda ligada al contenido: si el dato cambia, se vuelve a preguntar."""
        huella = sha(json.dumps([id_, motivo, datos], sort_keys=True, default=str))[:12]
        d = self.decisiones.get(id_)
        if d and d.get('huella') == huella and (aprobable or d['accion'] == 'rechazar'):
            self.log('decision_humana', f"{id_}: {d['accion']} (decisión registrada)", accion=d['accion'], id=id_)
            return d['accion']
        self.cola[id_] = {'id': id_, 'motivo': motivo, 'detalle': detalle, 'aprobable': aprobable,
                          'huella': huella, 'datos': datos}
        self.log('excepcion', f'{id_}: {motivo}', 'AVISO', id=id_)
        return None

    def error(self, id_, mensaje, exc=None):
        """Entrada corrupta o fallo de un elemento: no detiene el lote."""
        self.errores += 1
        self.log('error', f'{id_}: {mensaje}', 'ERROR', id=id_, tipo=type(exc).__name__ if exc else None)
        self.cola[id_] = {'id': id_, 'motivo': mensaje, 'detalle': 'Corregir o sustituir el fichero y volver a ejecutar.',
                          'aprobable': False, 'huella': sha(id_ + mensaje)[:12], 'datos': {}}

def decidir(salida, id_, accion, nota='', quien='responsable (demo)'):
    """Registra la decisión humana sobre una excepción pendiente."""
    if accion not in ('aprobar', 'rechazar'):
        raise ValueError('acción no válida')
    salida = Path(salida)
    cola = cargar_json(salida / 'excepciones.json', [])
    item = next((e for e in cola if e['id'] == id_), None)
    if not item:
        raise KeyError(f'no hay excepción pendiente con id {id_!r}')
    if accion == 'aprobar' and not item['aprobable']:
        raise ValueError('este caso no se puede aprobar: hay que corregir la entrada')
    d = cargar_json(salida / 'decisiones.json', {})
    d[id_] = {'accion': accion, 'huella': item['huella'], 'nota': nota[:300], 'quien': quien,
              'ts': datetime.now(timezone.utc).isoformat(timespec='seconds')}
    guardar_json(salida / 'decisiones.json', d)

# ---------- ejecución ----------
def demos():
    return sorted(p.name for p in LAB.iterdir() if re.match(r'\d\d-', p.name) and (p / 'motor.py').exists())

def cargar_motor(slug):
    nombre = 'motor_' + slug.replace('-', '_')
    with _CARGA:   # sin cerrojo, otro hilo podría ver el módulo a medio cargar
        if nombre in sys.modules:
            return sys.modules[nombre]
        if str(LAB) not in sys.path:
            sys.path.insert(0, str(LAB))
        spec = importlib.util.spec_from_file_location(nombre, LAB / slug / 'motor.py')
        mod = importlib.util.module_from_spec(spec); sys.modules[nombre] = mod
        try:
            spec.loader.exec_module(mod)
        except BaseException:
            del sys.modules[nombre]
            raise
        return mod

def ejecutar(slug, entrada=None, salida=None):
    """Ejecuta un motor y devuelve el resultado; persiste resultado.json y excepciones.json."""
    motor = cargar_motor(slug)
    ctx = Ctx(slug, entrada or LAB / slug / 'datos', salida or LAB / slug / 'salidas')
    t0 = time.perf_counter()
    ctx.log('inicio', 'Ejecución iniciada')
    ok = True
    try:
        res = motor.motor(ctx) or {}
    except EntradaInvalida as e:
        ok, res = False, {'mensaje': f'No se ha podido procesar la entrada: {e}'}
        ctx.error('entrada', str(e), e)
    except Exception as e:  # fallo no previsto: se registra y se informa sin ocultarlo
        ok, res = False, {'mensaje': f'Error no previsto ({type(e).__name__}). Revisa la entrada; el detalle está en el registro.'}
        ctx.error('entrada', f'error no previsto: {type(e).__name__}: {e}', e)
        ctx.log('traza', traceback.format_exc()[-1500:], 'ERROR')
    guardar_json(ctx.salida / 'estado.json', ctx.estado)
    guardar_json(ctx.salida / 'excepciones.json', list(ctx.cola.values()))
    ms = round((time.perf_counter() - t0) * 1000)
    res.update({'ok': ok, 'run': ctx.run_id, 'ms': ms, 'pendientes': len(ctx.cola), 'errores': ctx.errores})
    res.setdefault('cifras', []); res.setdefault('tablas', []); res.setdefault('mensaje', '')
    ctx.log('fin', f'Ejecución terminada en {ms} ms · {len(ctx.cola)} pendientes de revisión', ok=ok)
    guardar_json(ctx.salida / 'resultado.json', res)
    res['excepciones'] = list(ctx.cola.values()); res['eventos'] = ctx.eventos
    return res

def tabla(titulo, columnas, filas):
    return {'titulo': titulo, 'columnas': list(columnas), 'filas': [list(f) for f in filas]}

def cifra(n, t):
    return {'n': str(n), 't': t}
