"""Demo 03 · Presupuestos: interpreta solicitudes, valora con la tarifa, aplica reglas y genera PDF."""
from datetime import date, timedelta
from difflib import SequenceMatcher
import re
from comun.base import (EntradaInvalida, numero, norm, sha, euros, nif_valido, email_valido, leer_csv, leer_texto, escribir_csv, tabla, cifra)
from comun import pdf

META = {
    'slug': '03-presupuestos', 'nombre': 'Presupuestos a partir de solicitudes',
    'problema': 'Preparar un presupuesto exige buscar precios, calcular descuentos y maquetar; se envían tarde.',
    'que_hace': 'Lee la solicitud, localiza cada concepto en la tarifa, calcula descuentos, IVA y margen y genera el PDF. Si algo no cuadra, lo para.',
    'entrada': 'tarifa.csv (precios y costes) y solicitudes en .txt (cabecera + líneas «cantidad x concepto»).',
    'extensiones': ['.txt', '.csv'],
    'limitaciones': ['Las líneas deben seguir el formato «cantidad x concepto»; el texto libre requeriría otra capa de interpretación.',
                     'Tarifa y reglas de descuento de ejemplo.', 'No envía el presupuesto.'],
}
MARGEN_MINIMO = 0.30
IMPORTE_APROBACION = 3000.0
IVA = 0.21
MAX_TARIFA, MAX_LINEAS = 1000, 100

def cargar_tarifa(ruta):
    filas = leer_csv(ruta)
    t = []
    for i, f in enumerate(filas, 2):
        try:
            t.append({'codigo': f['codigo'].upper(), 'concepto': f['concepto'], 'precio': numero(f['precio']), 'coste': numero(f['coste'])})
        except (KeyError, ValueError) as e:
            raise EntradaInvalida(f'tarifa.csv, línea {i}: {e}')
    if not t:
        raise EntradaInvalida('la tarifa está vacía')
    if len(t) > MAX_TARIFA:
        raise EntradaInvalida(f'tarifa demasiado grande (máximo {MAX_TARIFA} artículos)')
    return t

def localizar(texto, tarifa):
    """Código exacto o similitud de texto. Devuelve (artículo, similitud)."""
    n = norm(texto)
    for a in tarifa:
        if re.search(rf'\b{re.escape(a["codigo"].lower())}\b', n):
            return a, 1.0
    mejor = max(tarifa, key=lambda a: SequenceMatcher(None, n, norm(a['concepto'])).ratio())
    return mejor, SequenceMatcher(None, n, norm(mejor['concepto'])).ratio()

def parsear(texto):
    cab, lineas = {}, []
    for l in texto.splitlines():
        l = l.strip()
        m = re.match(r'(\d+(?:[.,]\d+)?)\s*(?:x|×|uds?\.?)\s+(.+)', l, re.I)
        if m:
            lineas.append((numero(m.group(1)), m.group(2).strip()))
        elif ':' in l:
            k, v = l.split(':', 1); cab[norm(k)] = v.strip()
    return cab, lineas

def descuento(subtotal, cab):
    d = 0.05 if subtotal >= 2000 else 0.0
    m = re.search(r'(\d+)\s*%', cab.get('descuento solicitado', ''))
    return (int(m.group(1)) / 100 if m else d)

def motor(ctx):
    tarifa = cargar_tarifa(ctx.entrada / 'tarifa.csv')
    solicitudes = sorted(ctx.entrada.glob('*.txt'))
    if not solicitudes:
        raise EntradaInvalida('no hay solicitudes .txt')
    emitidos = ctx.estado.setdefault('emitidos', {})
    filas, detalle = [], []
    for f in solicitudes:
        try:
            cab, lineas = parsear(leer_texto(f))
            if len(lineas) > MAX_LINEAS or any(len(d) > 200 for _, d in lineas):
                raise EntradaInvalida(f'solicitud desmesurada (máximo {MAX_LINEAS} líneas de 200 caracteres)')
        except (EntradaInvalida, ValueError) as e:
            ctx.error(f.name, str(e), e); continue
        faltan = [k for k in ('cliente', 'email') if not cab.get(k)]
        if faltan or not lineas:
            ctx.excepcion(f.name, 'solicitud incompleta', 'Falta: ' + ', '.join(faltan + ([] if lineas else ['líneas'])), aprobable=False)
            filas.append([f.name, cab.get('cliente', '—'), '—', 'Incompleta']); continue
        if not email_valido(cab['email']) or (cab.get('nif') and not nif_valido(cab['nif'])):
            ctx.excepcion(f.name, 'email o NIF del cliente no válido', f"{cab['email']} · {cab.get('nif', '')}", aprobable=False)
            filas.append([f.name, cab['cliente'], '—', 'Datos no válidos']); continue
        items, dudas = [], []
        for cant, desc in lineas:
            art, sim = localizar(desc, tarifa)
            if sim < 0.6 or not 0 < cant <= 10000:
                dudas.append(f'«{desc[:40]}» ×{cant:g}')
            else:
                items.append((art, cant, sim))
        if dudas:
            ctx.excepcion(f.name, 'concepto no encontrado en la tarifa o cantidad anómala', '; '.join(dudas), aprobable=False)
            filas.append([f.name, cab['cliente'], '—', 'Concepto desconocido']); continue
        bruto = sum(a['precio'] * c for a, c, _ in items)
        dto = descuento(bruto, cab)
        base = round(bruto * (1 - dto), 2)
        coste = sum(a['coste'] * c for a, c, _ in items)
        margen = (base - coste) / base if base else 0
        motivos = []
        if margen < MARGEN_MINIMO:
            motivos.append(f'margen {margen:.0%} inferior al mínimo {MARGEN_MINIMO:.0%}')
        if base > IMPORTE_APROBACION:
            motivos.append(f'importe {euros(base)} superior a {euros(IMPORTE_APROBACION)}')
        if motivos:
            d = ctx.excepcion(f.name, 'requiere aprobación de dirección', '; '.join(motivos), base=base, descuento=dto)
            if d != 'aprobar':
                filas.append([f.name, cab['cliente'], euros(base), 'Rechazado' if d else 'Pendiente de aprobación']); continue
        huella = sha(leer_texto(f) + str([(a['codigo'], a['precio']) for a, _, _ in items]))[:12]
        previo = emitidos.get(f.name)
        if previo and previo['huella'] == huella and (ctx.salida / previo['pdf']).exists():
            ctx.log('idempotencia', f'{f.name}: {previo["numero"]} ya emitido')
            filas.append([previo['numero'], cab['cliente'], euros(base), 'Ya emitido']); continue
        if previo:
            num, version = previo['numero'], previo['version'] + 1
        else:
            ctx.estado['serie'] = ctx.estado.get('serie', 0) + 1
            num, version = f"P-{date.today().year}-{ctx.estado['serie']:04d}", 1
        total = round(base * (1 + IVA), 2)
        nombre = f'{num}-v{version}.pdf'
        cuerpo = [['Concepto', 'Cant.', 'Precio', 'Importe']] + [[a['concepto'], f'{c:g}', euros(a['precio']), euros(a['precio'] * c)] for a, c, _ in items]
        pdf.documento(ctx.salida / nombre, [
            pdf.p(f'Presupuesto {num} (versión {version})', pdf.TITULO),
            pdf.p(f"Cliente: {cab['cliente']}\nNIF: {cab.get('nif', '—')}\nContacto: {cab['email']}\nFecha: {date.today():%d/%m/%Y} · Válido hasta: {date.today() + timedelta(30):%d/%m/%Y}"),
            pdf.espacio(5), pdf.tabla(cuerpo, [260, 45, 80, 80]), pdf.espacio(4),
            pdf.tabla([['Importe bruto', euros(bruto)], [f'Descuento {dto:.0%}', euros(bruto - base)], ['Base imponible', euros(base)],
                       ['IVA 21 %', euros(total - base)], ['TOTAL', euros(total)]], [160, 100]),
            pdf.espacio(5), pdf.p('Condiciones de ejemplo: 50 % al aceptar, resto a la entrega.')])
        emitidos[f.name] = {'numero': num, 'version': version, 'huella': huella, 'pdf': nombre}
        ctx.log('presupuesto', f'{num} generado', base=base, margen=round(margen, 3))
        filas.append([num, cab['cliente'], euros(base), 'PDF generado'])
        detalle += [[num, a['codigo'], a['concepto'], f'{c:g}', f'{s:.0%}'] for a, c, s in items]
    cols = ['Número / fichero', 'Cliente', 'Base imponible', 'Estado']
    escribir_csv(ctx.salida / 'presupuestos.csv', cols, filas)
    tablas = [tabla('Presupuestos', cols, filas)]
    if detalle:
        tablas.append(tabla('Cómo se ha interpretado cada línea', ['Presupuesto', 'Código', 'Concepto de tarifa', 'Cant.', 'Similitud'], detalle))
    return {'mensaje': f'{len(solicitudes)} solicitudes procesadas.',
            'cifras': [cifra(len(solicitudes), 'solicitudes'), cifra(sum(1 for x in filas if x[3] in ('PDF generado', 'Ya emitido')), 'presupuestos emitidos'), cifra(len(ctx.cola), 'a revisión humana')],
            'tablas': tablas}
