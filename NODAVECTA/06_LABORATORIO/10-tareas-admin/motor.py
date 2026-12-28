"""Demo 10 · Archivo de documentos: identifica tipo, fecha y entidad, renombra copias y controla vencimientos."""
import re, shutil
from datetime import date, timedelta
import pdfplumber
from comun.base import (EntradaInvalida, norm, fecha, leer_texto, leer_bytes, sha, escribir_csv, tabla, cifra)

META = {
    'slug': '10-tareas-admin', 'nombre': 'Archivo y vencimientos administrativos',
    'problema': '«scan_0032.pdf», «contrato FINAL bueno.txt»: nadie encuentra nada y los contratos se renuevan solos.',
    'que_hace': 'Lee cada documento, lo clasifica, guarda una copia con nombre normalizado y avisa de los vencimientos próximos.',
    'entrada': 'Documentos .pdf (con texto) o .txt en una carpeta de entrada.',
    'extensiones': ['.pdf', '.txt'],
    'limitaciones': ['No borra ni mueve los originales: copia.', 'Reconoce los tipos definidos en reglas (contrato, factura, nómina, póliza, acta).',
                     'No hay OCR para documentos escaneados.'],
}
TIPOS = {'contrato': r'\bcontrato\b', 'poliza': r'\bpoliza\b', 'factura': r'\bfactura\b', 'nomina': r'\bnomina\b', 'acta': r'\bacta\b'}

def leer(ruta):
    if ruta.suffix.lower() == '.txt':
        return leer_texto(ruta)
    leer_bytes(ruta)
    try:
        with pdfplumber.open(ruta) as pdf:
            return '\n'.join(p.extract_text() or '' for p in pdf.pages[:10])
    except Exception:
        raise EntradaInvalida('PDF dañado')

def analizar(texto):
    lineas = [l.strip() for l in re.sub(r'\(?EJEMPLO FICTICIO\)?( · datos sintéticos generados para la demostración)?', '', texto).splitlines() if l.strip()]
    cab = norm(' '.join(lineas[:2]))
    tipo = next((t for t, p in TIPOS.items() if re.search(p, cab)), None)
    def campo(p):
        m = re.search(p, texto, re.I | re.M)
        return m.group(1).strip() if m else None
    f = campo(r'^fecha\s*:\s*([\d/\-.]+|\d{1,2} de \w+ de \d{4})')
    v = campo(r'(?:vencimiento|vence|válido hasta|finaliza)\s*(?:el)?\s*:?\s*([\d]{1,2}[/\-][\d]{1,2}[/\-]\d{2,4})')
    ent = campo(r'^(?:cliente|proveedor|trabajador|entidad|parte)\s*:\s*(.+)$')
    return tipo, f, v, ent

def slug(t):
    return re.sub(r'[^a-z0-9]+', '-', norm(t)).strip('-')[:40]

def motor(ctx):
    docs = sorted(p for p in ctx.entrada.glob('*') if p.suffix.lower() in META['extensiones'])
    if not docs:
        raise EntradaInvalida('no hay documentos')
    archivados = ctx.estado.setdefault('archivados', {})  # hash -> fila
    hoy = date.today()
    filas, vencimientos, omitidos, actuales = [], [], 0, {}
    for p in docs:
        try:
            h = sha(leer_bytes(p))
            if h in actuales:
                ctx.log('duplicado', f'{p.name}: idéntico a {actuales[h]}', 'AVISO'); filas.append([p.name, '—', f'Copia idéntica de {actuales[h]}', '—']); continue
            actuales[h] = p.name
            texto = leer(p)
        except EntradaInvalida as e:
            ctx.error(p.name, str(e), e); continue
        tipo, f, v, ent = analizar(texto)
        try:
            fd = fecha(f) if f else None
            vd = fecha(v) if v else None
        except ValueError as e:
            ctx.excepcion(p.name, str(e), 'Revisar las fechas del documento.', aprobable=False); continue
        if not (tipo and fd and ent):
            faltan = [n for n, x in (('tipo', tipo), ('fecha', fd), ('entidad', ent)) if not x]
            d = ctx.excepcion(p.name, 'no se puede clasificar', 'No se identifica: ' + ', '.join(faltan), texto=texto[:150])
            if d != 'aprobar':
                filas.append([p.name, tipo or '—', 'Descartado' if d else 'A revisión', '—']); continue
            tipo, fd, ent = tipo or 'otros', fd or hoy, ent or 'sin-identificar'
        destino = f'archivo/{fd.year}/{tipo}/{fd.isoformat()}_{tipo}_{slug(ent)}_{h[:6]}{p.suffix.lower()}'
        (ctx.salida / destino).parent.mkdir(parents=True, exist_ok=True)
        if h in archivados and (ctx.salida / archivados[h]).exists():
            omitidos += 1; destino = archivados[h]; ctx.log('idempotencia', f'{p.name}: ya archivado')
        else:
            shutil.copyfile(p, ctx.salida / destino); archivados[h] = destino; ctx.log('archivo', f'{p.name} → {destino}')
        filas.append([p.name, tipo, destino, h[:12]])
        if vd:
            dias = (vd - hoy).days
            estado = 'VENCIDO' if dias < 0 else 'Vence en 30 días o menos' if dias <= 30 else 'Vence en 90 días o menos' if dias <= 90 else 'En vigor'
            vencimientos.append([vd.isoformat(), tipo, ent, dias, estado])
    vencimientos.sort()
    cols = ['Original', 'Tipo', 'Archivado como', 'SHA-256 (12)']
    escribir_csv(ctx.salida / 'indice_documental.csv', cols, filas)
    escribir_csv(ctx.salida / 'vencimientos.csv', ['Vence', 'Tipo', 'Entidad', 'Días', 'Estado'], vencimientos)
    return {'mensaje': f'{len(docs)} documentos revisados; {omitidos} ya estaban archivados. Originales intactos.',
            'cifras': [cifra(len(docs), 'documentos'), cifra(sum(1 for x in filas if str(x[2]).startswith('archivo/')), 'archivados'),
                       cifra(sum(1 for x in vencimientos if x[3] <= 90), 'vencidos o por vencer'), cifra(len(ctx.cola), 'a revisión')],
            'tablas': [tabla('Índice documental', cols, filas), tabla('Vencimientos', ['Vence', 'Tipo', 'Entidad', 'Días', 'Estado'], vencimientos)]}
