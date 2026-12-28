"""Demo 04 · Consolida Excel de ventas desordenados y genera un informe con fórmulas y gráficos."""
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.styles import Font, PatternFill
from comun.base import (EntradaInvalida, MAX_FILAS, comprobar_zip, numero, fecha, norm, sha, euros, celda_segura, escribir_csv, tabla, cifra)

META = {
    'slug': '04-informes-excel', 'nombre': 'Consolidación de Excel e informe',
    'problema': 'Cada tienda envía su Excel con columnas, fechas e importes distintos; consolidar lleva una mañana.',
    'que_hace': 'Detecta la cabecera y las columnas de cada libro, normaliza fechas e importes, aparta las filas dudosas y genera un informe con fórmulas y gráfico.',
    'entrada': 'Ficheros .xlsx de ventas con formatos heterogéneos (se pueden subir más).',
    'extensiones': ['.xlsx'],
    'limitaciones': ['Reconoce los nombres de columna de una lista de sinónimos ampliable.', 'Solo .xlsx (no .xls ni macros).',
                     'Las fórmulas del informe se calculan al abrirlo en Excel o LibreOffice.'],
}
SINONIMOS = {
    'fecha': ('fecha', 'fecha venta', 'dia', 'f. venta', 'date'),
    'producto': ('producto', 'articulo', 'concepto', 'descripcion'),
    'unidades': ('unidades', 'uds', 'cantidad', 'uds.', 'qty'),
    'importe': ('importe', 'total', 'importe (€)', 'venta', 'importe total'),
    'vendedor': ('vendedor', 'comercial', 'empleado', 'atendido por'),
}

MAX_COLUMNAS = 50

def detectar_cabecera(filas):
    for i, f in enumerate(filas[:15]):
        mapa = {}
        for j, v in enumerate(f):
            n = norm(v)
            for campo, sins in SINONIMOS.items():
                if n in sins and campo not in mapa:
                    mapa[campo] = j
        if {'fecha', 'producto', 'importe'} <= mapa.keys():
            return i, mapa
    return None, None

def leer_libro(ruta):
    comprobar_zip(ruta)
    try:
        wb = load_workbook(ruta, read_only=True, data_only=True)
    except Exception:
        raise EntradaInvalida('no se puede abrir como libro de Excel')
    for ws in wb.worksheets[:10]:
        filas = []
        # límites explícitos: una sola celda en la columna XFD obligaría a rellenar 16.384 por fila
        for f in ws.iter_rows(values_only=True, max_row=MAX_FILAS + 1, max_col=MAX_COLUMNAS):
            f = list(f)
            while f and f[-1] in (None, ''):   # max_col rellena cada fila con celdas vacías
                f.pop()
            filas.append(f)
            if len(filas) > MAX_FILAS:
                raise EntradaInvalida(f'más de {MAX_FILAS} filas')
        i, mapa = detectar_cabecera(filas)
        if i is not None:
            return ws.title, i, mapa, filas[i + 1:]
    raise EntradaInvalida('no se encuentra una cabecera con fecha, producto e importe')

def motor(ctx):
    ficheros = sorted(ctx.entrada.glob('*.xlsx'))
    if not ficheros:
        raise EntradaInvalida('no hay ficheros .xlsx')
    datos, vistos, resumen = [], set(), []
    for f in ficheros:
        try:
            hoja, ic, mapa, filas = leer_libro(f)
        except EntradaInvalida as e:
            ctx.error(f.name, str(e), e); resumen.append([f.name, '—', 0, 0, str(e)]); continue
        ok = malas = 0
        for k, fila in enumerate(filas, ic + 2):
            val = lambda c: fila[mapa[c]] if c in mapa and mapa[c] < len(fila) else None
            if all(v in (None, '') for v in fila) or any(norm(v).startswith(('total', 'subtotal')) for v in fila[:3] if isinstance(v, str)):
                continue
            ident = f'{f.name}!{k}'
            try:
                reg = {'fecha': fecha(val('fecha')), 'producto': ' '.join(str(val('producto') or '').split()).capitalize(),
                       'unidades': numero(val('unidades') if val('unidades') not in (None, '') else 1), 'importe': numero(val('importe')),
                       'vendedor': ' '.join(str(val('vendedor') or 'Sin asignar').split()).title(), 'origen': f.stem}
                if not reg['producto']:
                    raise ValueError('producto vacío')
            except (ValueError, TypeError) as e:
                d = ctx.excepcion(ident, f'fila no interpretable: {e}', 'Contenido: ' + ' | '.join('' if v is None else str(v) for v in fila)[:200], aprobable=False)
                malas += 1; continue
            clave = (reg['fecha'], norm(reg['producto']), reg['unidades'], reg['importe'], norm(reg['vendedor']), f.name)
            motivo = 'fila idéntica repetida' if clave in vistos else 'importe negativo (¿devolución?)' if reg['importe'] < 0 else None
            vistos.add(clave)
            if motivo:
                d = ctx.excepcion(ident, motivo, f"{reg['fecha']} · {reg['producto']} · {euros(reg['importe'])}",
                                  importe=reg['importe'], producto=reg['producto'])
                if d != 'aprobar':
                    malas += 1; continue
            datos.append(reg); ok += 1
        resumen.append([f.name, hoja, ok, malas, f'cabecera en fila {ic + 1}'])
        ctx.log('lectura', f'{f.name}: {ok} filas válidas, {malas} apartadas', columnas=mapa)
    if not datos:
        raise EntradaInvalida('ninguna fila válida en los ficheros')
    datos.sort(key=lambda r: (r['fecha'], r['origen'], r['producto']))
    meses = sorted({r['fecha'].strftime('%Y-%m') for r in datos})
    origenes = sorted({r['origen'] for r in datos})
    productos = sorted({r['producto'] for r in datos})
    informe(ctx.salida / 'informe_ventas.xlsx', datos, meses, origenes, productos)
    escribir_csv(ctx.salida / 'ventas_consolidadas.csv', ['fecha', 'origen', 'producto', 'unidades', 'importe', 'vendedor'],
                 [[r['fecha'].isoformat(), r['origen'], r['producto'], r['unidades'], r['importe'], r['vendedor']] for r in datos])
    total = sum(r['importe'] for r in datos)
    por_mes = [[m] + [euros(sum(r['importe'] for r in datos if r['origen'] == o and r['fecha'].strftime('%Y-%m') == m)) for o in origenes] for m in meses]
    return {'mensaje': f'{len(datos)} filas consolidadas de {len(ficheros)} ficheros.',
            'cifras': [cifra(len(datos), 'filas consolidadas'), cifra(euros(total), 'ventas totales'), cifra(len(ctx.cola), 'filas apartadas')],
            'tablas': [tabla('Lectura de cada fichero', ['Fichero', 'Hoja', 'Válidas', 'Apartadas', 'Detalle'], resumen),
                       tabla('Ventas por mes y origen', ['Mes'] + origenes, por_mes)]}

def informe(ruta, datos, meses, origenes, productos):
    from openpyxl import Workbook
    wb = Workbook(); res = wb.active; res.title = 'Resumen'; d = wb.create_sheet('Datos')
    d.append(['Fecha', 'Mes', 'Origen', 'Producto', 'Unidades', 'Importe', 'Vendedor'])
    for r in datos:
        d.append([r['fecha'], r['fecha'].strftime('%Y-%m'), celda_segura(r['origen']), celda_segura(r['producto']), r['unidades'], r['importe'], celda_segura(r['vendedor'])])
    n = len(datos) + 1
    for i in range(2, n + 1):
        d.cell(i, 1).number_format = 'DD/MM/YYYY'; d.cell(i, 6).number_format = '#,##0.00 €'
    for i, a in enumerate((12, 10, 18, 28, 10, 14, 22), 1):
        d.column_dimensions['ABCDEFG'[i - 1]].width = a
    def bloque(fila0, titulo, etiquetas, columna):
        res.cell(fila0, 1, titulo); res.cell(fila0, 2, 'Importe'); res.cell(fila0, 3, 'Unidades')
        for i, e in enumerate(etiquetas, fila0 + 1):
            res.cell(i, 1, celda_segura(e))
            res.cell(i, 2, f'=SUMIFS(Datos!$F$2:$F${n},Datos!${columna}$2:${columna}${n},A{i})').number_format = '#,##0.00 €'
            res.cell(i, 3, f'=SUMIFS(Datos!$E$2:$E${n},Datos!${columna}$2:${columna}${n},A{i})')
        fin = fila0 + len(etiquetas)
        res.cell(fin + 1, 1, 'Total'); res.cell(fin + 1, 2, f'=SUM(B{fila0+1}:B{fin})').number_format = '#,##0.00 €'
        res.cell(fin + 1, 3, f'=SUM(C{fila0+1}:C{fin})')
        for c in range(1, 4):
            res.cell(fila0, c).font = Font(bold=True, color='FFFFFF'); res.cell(fila0, c).fill = PatternFill('solid', fgColor='0E1726')
            res.cell(fin + 1, c).font = Font(bold=True)
        return fin + 3
    f2 = bloque(1, 'Mes', meses, 'B'); f3 = bloque(f2, 'Origen', origenes, 'C'); f4 = bloque(f3, 'Producto', productos, 'D')
    res.cell(f4, 1, 'Control: diferencia entre resumen y datos')
    res.cell(f4, 2, f'=ROUND(B{f2-2}-SUM(Datos!F2:F{n}),2)')
    ch = BarChart(); ch.title = 'Ventas por mes'; ch.y_axis.title = '€'; ch.legend = None
    ch.add_data(Reference(res, min_col=2, min_row=1, max_row=1 + len(meses)), titles_from_data=True)
    ch.set_categories(Reference(res, min_col=1, min_row=2, max_row=1 + len(meses)))
    ch.x_axis.delete = False; ch.y_axis.delete = False
    ch.series[0].graphicalProperties.solidFill = '2440E6'; ch.width, ch.height = 18, 8
    res.add_chart(ch, 'E2')
    res.column_dimensions['A'].width = 44; res.column_dimensions['B'].width = 18; res.column_dimensions['C'].width = 12
    wb.save(ruta)
