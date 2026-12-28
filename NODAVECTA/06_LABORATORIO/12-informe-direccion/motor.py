"""Demo 12 · Informe mensual para dirección: indicadores, comparación, alertas y PDF con gráfico.
El texto del informe sale de plantillas y reglas, no de un modelo de lenguaje."""
from comun.base import (EntradaInvalida, numero, fecha, euros, leer_csv, libro_excel, tabla, cifra)
from comun import pdf
from reportlab.graphics.shapes import Drawing, Rect, String
from reportlab.lib import colors

META = {
    'slug': '12-informe-direccion', 'nombre': 'Informe mensual de dirección',
    'problema': 'El cierre del mes se monta a mano juntando ventas, cobros e incidencias y llega tarde.',
    'que_hace': 'Calcula los indicadores del último mes, los compara con el anterior, dispara alertas por umbral y genera PDF y Excel.',
    'entrada': 'ventas.csv (fecha;linea;importe), cobros.csv (factura;vencimiento;importe;cobrado) e incidencias.csv (fecha;horas_resolucion).',
    'extensiones': ['.csv'],
    'limitaciones': ['Indicadores y umbrales de ejemplo, a acordar con cada cliente.', 'Las alertas señalan desviaciones; no explican las causas.',
                     'Texto generado por plantillas, sin modelo de lenguaje.'],
}

def filas_validas(ctx, nombre, campos, conv):
    filas = leer_csv(ctx.entrada / nombre)
    if not filas or not set(campos) <= filas[0].keys():
        raise EntradaInvalida(f'{nombre} necesita las columnas {", ".join(campos)}')
    res = []
    for i, f in enumerate(filas, 2):
        try:
            res.append(conv(f))
        except (ValueError, TypeError) as e:
            ctx.excepcion(f'{nombre}:{i}', f'fila excluida del informe: {e}', str(f)[:150], aprobable=False)
    return res

def grafico(meses, valores):
    d = Drawing(480, 150); m = max(valores) or 1; w = 440 / max(len(valores), 1)
    for i, (mes, v) in enumerate(zip(meses, valores)):
        h = 110 * max(v, 0) / m
        d.add(Rect(20 + i * w + 6, 20, w - 12, h, fillColor=colors.HexColor('#2440E6'), strokeColor=None))
        d.add(String(20 + i * w + w / 2, 8, mes, fontSize=8, textAnchor='middle'))
        d.add(String(20 + i * w + w / 2, 24 + h, euros(v), fontSize=7.5, textAnchor='middle'))
    return d

def motor(ctx):
    ventas = filas_validas(ctx, 'ventas.csv', ['fecha', 'linea', 'importe'], lambda f: (fecha(f['fecha']), f['linea'] or 'Sin línea', numero(f['importe'])))
    cobros = filas_validas(ctx, 'cobros.csv', ['factura', 'vencimiento', 'importe', 'cobrado'], lambda f: (f['factura'], fecha(f['vencimiento']), numero(f['importe']), numero(f['cobrado'] or 0)))
    incid = filas_validas(ctx, 'incidencias.csv', ['fecha', 'horas_resolucion'], lambda f: (fecha(f['fecha']), numero(f['horas_resolucion'])))
    if not ventas:
        raise EntradaInvalida('no hay ventas válidas')
    meses = sorted({f'{v[0]:%Y-%m}' for v in ventas})[-6:]
    actual, anterior = meses[-1], meses[-2] if len(meses) > 1 else None
    vm = {m: sum(v[2] for v in ventas if f'{v[0]:%Y-%m}' == m) for m in meses}
    def horas(m):
        x = [h for f, h in incid if f'{f:%Y-%m}' == m]
        return (len(x), sum(x) / len(x) if x else 0)
    corte = max(v[0] for v in ventas)
    vencido = sum(i - c for _, v, i, c in cobros if v < corte and i - c > 0.005)
    pendiente = sum(i - c for _, _, i, c in cobros if i - c > 0.005)
    def var(a, b):
        return f'{(a - b) / b:+.1%}'.replace('.', ',') if b else '—'
    n_i, h_i = horas(actual); n_a, h_a = horas(anterior) if anterior else (0, 0)
    kpis = [['Ventas del mes', euros(vm[actual]), euros(vm[anterior]) if anterior else '—', var(vm[actual], vm.get(anterior))],
            ['Incidencias', str(n_i), str(n_a), var(n_i, n_a)],
            ['Horas medias de resolución', f'{h_i:.1f}'.replace('.', ','), f'{h_a:.1f}'.replace('.', ','), var(h_i, h_a)],
            ['Cobros vencidos a fecha de corte', euros(vencido), '—', '—'],
            ['Pendiente total de cobro', euros(pendiente), '—', '—']]
    alertas = []
    if anterior and vm[anterior] and (vm[actual] - vm[anterior]) / vm[anterior] < -0.10:
        alertas.append(f'Las ventas caen un {abs(vm[actual]-vm[anterior])/vm[anterior]:.0%} frente al mes anterior (umbral 10 %).')
    if vencido > 0.15 * vm[actual]:
        alertas.append(f'Lo vencido sin cobrar ({euros(vencido)}) supera el 15 % de las ventas del mes.')
    if h_i > 24:
        alertas.append(f'La resolución media de incidencias supera las 24 horas.')
    lineas = sorted({v[1] for v in ventas})
    por_linea = [[l, euros(sum(v[2] for v in ventas if v[1] == l and f'{v[0]:%Y-%m}' == actual)),
                  euros(sum(v[2] for v in ventas if v[1] == l and f'{v[0]:%Y-%m}' == anterior)) if anterior else '—'] for l in lineas]
    cols = ['Indicador', actual, anterior or '—', 'Variación']
    el = [pdf.p(f'Informe de dirección · {actual}', pdf.TITULO), pdf.p(f'Datos hasta el {corte:%d/%m/%Y}.'), pdf.espacio(), pdf.tabla([cols] + kpis, [190, 100, 100, 80]),
          pdf.espacio(6), pdf.p('Ventas por mes'), grafico(meses, [vm[m] for m in meses]), pdf.espacio(4), pdf.tabla([['Línea', actual, anterior or '—']] + por_linea, [200, 110, 110]),
          pdf.espacio(5), pdf.p('Alertas para decidir'), pdf.p('\n'.join('• ' + a for a in alertas) or 'Ningún umbral superado.'),
          pdf.espacio(4), pdf.p(f'Filas excluidas por errores de datos: {len(ctx.cola)}. Revisarlas antes de tomar decisiones.')]
    pdf.documento(ctx.salida / f'informe_{actual}.pdf', el)
    libro_excel(ctx.salida / f'indicadores_{actual}.xlsx', [('Indicadores', cols, kpis), ('Por línea', ['Línea', actual, anterior or '—'], por_linea)])
    for a in alertas:
        ctx.log('alerta', a, 'AVISO')
    ctx.log('informe', f'PDF y Excel de {actual} generados')
    return {'mensaje': f'Informe de {actual} generado.' + (f' {len(ctx.cola)} filas excluidas: revisarlas.' if ctx.cola else ''),
            'cifras': [cifra(euros(vm[actual]), 'ventas del mes'), cifra(var(vm[actual], vm.get(anterior)), 'frente al mes anterior'), cifra(len(alertas), 'alertas'), cifra(len(ctx.cola), 'filas excluidas')],
            'tablas': [tabla('Indicadores', cols, kpis), tabla('Ventas por línea', ['Línea', actual, anterior or '—'], por_linea), tabla('Alertas', ['Alerta'], [[a] for a in alertas])]}
