"""Demo 01 · Lectura de facturas PDF con texto, validación y registro contable.
Lee de verdad los PDF con pdfplumber. No hace OCR: un PDF escaneado va a revisión."""
import re
import pdfplumber
from comun.base import (EntradaInvalida, MAX_FICHERO, numero, fecha, nif_valido, norm, sha, euros,
                        escribir_csv, libro_excel, tabla, cifra)

META = {
    'slug': '01-facturas', 'nombre': 'Lectura y registro de facturas',
    'problema': 'Las facturas de proveedores se teclean a mano y los errores aparecen al cierre.',
    'que_hace': 'Lee cada PDF, extrae emisor, NIF, número, fecha e importes, comprueba cuadres y duplicados y genera el registro.',
    'entrada': 'Facturas en PDF con texto seleccionable (se pueden subir más).',
    'extensiones': ['.pdf'],
    'limitaciones': ['Solo PDF con texto: no hay OCR; los escaneados van a revisión.',
                     'La extracción usa reglas sobre etiquetas habituales en castellano; un diseño de factura nuevo puede requerir ajustar reglas.',
                     'Un solo tipo de IVA por factura; sin recargo de equivalencia ni rectificativas.'],
}
MAX_PAGINAS = 10
IVAS = (0, 4, 10, 21)

def extraer_texto(ruta):
    if ruta.stat().st_size > MAX_FICHERO:
        raise EntradaInvalida('fichero mayor de 2 MB')
    try:
        with pdfplumber.open(ruta) as pdf:
            if len(pdf.pages) > MAX_PAGINAS:
                raise EntradaInvalida(f'más de {MAX_PAGINAS} páginas')
            return '\n'.join(pg.extract_text() or '' for pg in pdf.pages)
    except EntradaInvalida:
        raise
    except Exception:
        raise EntradaInvalida('el PDF está dañado o no es un PDF')

def _busca(patron, texto):
    m = re.search(patron, texto, re.I | re.M)
    return m.group(1).strip() if m else None

def interpretar(texto):
    """Devuelve los campos encontrados (None si no aparecen)."""
    imp = r'[:\s]*(-?[\d.]+,\d{2})\s*(?:€|EUR)?'
    c = {
        'numero': _busca(r'(?:factura\s*(?:n[ºo°.]*|número)|n[ºo°]\s*de\s*factura|^número)\s*[:\s]\s*([A-Z0-9][A-Z0-9\-/]{1,30})', texto),
        'fecha': _busca(r'fecha(?:\s*de\s*(?:emisión|factura|expedición))?\s*[:\s]\s*(\d{1,2}[/\-.]\d{1,2}[/\-.]\d{2,4}|\d{1,2} de \w+ de \d{4})', texto),
        'emisor': _busca(r'^(?:emisor|proveedor)\s*:\s*(.+)$', texto),
        'nif': _busca(r'(?:NIF|CIF)(?:\s*emisor)?\s*[:\s]\s*([A-Z0-9][A-Z0-9\-]{7,9}[A-Z0-9])', texto),
        'base': _busca(r'^base\s+imponible' + imp, texto),
        'tipo': _busca(r'IVA\s*\(?\s*(\d{1,2})\s*%', texto),
        'cuota': _busca(r'IVA\s*\(?\s*\d{1,2}\s*%\s*\)?' + imp, texto),
        'total': _busca(r'^(?:total\s+factura|total\s+a\s+pagar|total)' + imp, texto),
    }
    return c

def validar(c, hoy):
    """Lista de problemas de negocio de una factura ya interpretada."""
    faltan = [k for k in ('numero', 'fecha', 'emisor', 'nif', 'base', 'tipo', 'cuota', 'total') if not c.get(k)]
    if faltan:
        return [f'faltan campos: {", ".join(faltan)}']
    probs = []
    try:
        f = fecha(c['fecha'])
        if f > hoy:
            probs.append(f'fecha futura ({f.isoformat()})')
        base, cuota, total = numero(c['base']), numero(c['cuota']), numero(c['total'])
        tipo = int(c['tipo'])
    except ValueError as e:
        return [str(e)]
    if not nif_valido(c['nif']):
        probs.append(f'NIF con dígito de control incorrecto ({c["nif"]})')
    if tipo not in IVAS:
        probs.append(f'tipo de IVA no habitual ({tipo} %)')
    if abs(base * tipo / 100 - cuota) > 0.02:
        probs.append(f'la cuota no corresponde al {tipo} %: {euros(cuota)} frente a {euros(base*tipo/100)}')
    if abs(base + cuota - total) > 0.02:
        probs.append(f'base + IVA ({euros(base+cuota)}) no coincide con el total ({euros(total)})')
    return probs

def motor(ctx):
    from datetime import date
    hoy = date.today()
    registro = ctx.estado.setdefault('registro', {})   # clave nif|numero -> fila
    hashes = ctx.estado.setdefault('hashes', {})       # sha del fichero -> clave
    ficheros = sorted(p for p in ctx.entrada.glob('*') if p.suffix.lower() == '.pdf')
    if not ficheros:
        raise EntradaInvalida('no hay ningún PDF en la entrada')
    nuevas = repetidas = 0
    detalle = []
    for f in ficheros:
        try:
            h = sha(f.read_bytes()[:MAX_FICHERO + 1])
            if h in hashes and hashes[h] in registro and registro[hashes[h]]['fichero'] == f.name:
                repetidas += 1; ctx.log('idempotencia', f'{f.name}: ya registrada, se omite')
                detalle.append([f.name, 'Ya registrada', registro[hashes[h]]['numero']]); continue
            texto = extraer_texto(f)
            if len(texto.strip()) < 30:
                d = ctx.excepcion(f.name, 'PDF sin texto (probablemente escaneado)', 'Requiere OCR o tecleo manual.', aprobable=False)
                detalle.append([f.name, 'Rechazada' if d else 'A revisión', 'sin texto']); continue
            c = interpretar(texto)
            ctx.log('extraccion', f'{f.name}: campos leídos', campos={k: v for k, v in c.items() if v})
            probs = validar(c, hoy)
            clave = f"{(c.get('nif') or '').upper()}|{norm(c.get('numero'))}"
            if not probs and clave in registro and registro[clave]['fichero'] != f.name:
                probs = [f'posible duplicado de {registro[clave]["fichero"]} (mismo NIF y número)']
            if probs:
                incompleta = probs[0].startswith('faltan') or probs[0].startswith('posible duplicado')
                d = ctx.excepcion(f.name, probs[0], '; '.join(probs), aprobable=not incompleta,
                                  numero=c.get('numero'), emisor=c.get('emisor'), total=c.get('total'))
                if d != 'aprobar':
                    detalle.append([f.name, 'Rechazada' if d else 'A revisión', probs[0]]); continue
            fc = fecha(c['fecha'])
            registro[clave] = {'fichero': f.name, 'fecha': fc.isoformat(), 'numero': c['numero'], 'emisor': c['emisor'],
                               'nif': c['nif'].upper(), 'base': numero(c['base']), 'tipo': int(c['tipo']),
                               'cuota': numero(c['cuota']), 'total': numero(c['total']),
                               'revisada': 'sí' if probs else 'no'}
            hashes[h] = clave; nuevas += 1
            ctx.log('registro', f'{f.name}: registrada', total=c['total'])
            detalle.append([f.name, 'Registrada' + (' (aprobada por persona)' if probs else ''), c['numero']])
        except EntradaInvalida as e:
            ctx.error(f.name, str(e), e); detalle.append([f.name, 'Error', str(e)])
    cols = ['fecha', 'numero', 'emisor', 'nif', 'base', 'tipo', 'cuota', 'total', 'fichero', 'revisada']
    filas = [[r[c] for c in cols] for r in sorted(registro.values(), key=lambda r: (r['fecha'], r['numero']))]
    escribir_csv(ctx.salida / 'registro_facturas.csv', cols, filas)
    wb = libro_excel(ctx.salida / 'registro_facturas.xlsx', [('Facturas', cols, filas)])
    ws = wb['Facturas']; n = len(filas) + 1
    if filas:
        ws.append(['TOTAL', None, None, None, f'=SUM(E2:E{n})', None, f'=SUM(G2:G{n})', f'=SUM(H2:H{n})'])
        for fila in ws.iter_rows(min_row=2, min_col=5, max_col=8):
            for celda in fila:
                celda.number_format = '#,##0.00 €' if celda.column != 6 else '0'
        wb.save(ctx.salida / 'registro_facturas.xlsx')
    total = sum(r['total'] for r in registro.values())
    return {'mensaje': f'{len(ficheros)} PDF leídos: {nuevas} registrados, {repetidas} ya estaban, {len(ctx.cola)} a revisión.',
            'cifras': [cifra(len(registro), 'facturas en el registro'), cifra(euros(total), 'importe registrado'), cifra(len(ctx.cola), 'a revisión humana')],
            'tablas': [tabla('Resultado por fichero', ['Fichero', 'Estado', 'Detalle'], detalle),
                       tabla('Registro de facturas', cols, [[f[0], f[1], f[2], f[3], euros(f[4]), f'{f[5]} %', euros(f[6]), euros(f[7]), f[8], f[9]] for f in filas])]}
