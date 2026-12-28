"""Nueve herramientas que se ejecutan en el navegador, sin datos personales."""
from comun import *

HERR = [
    ('calculadora-ahorro', 'Calculadora de ahorro', 'Cuántas horas libera, cuánto valen y cuánto dinero deja de salir de verdad.', 'Tiempo'),
    ('calculadora-roi', 'Calculadora de retorno (ROI)', 'Cuándo se recupera la inversión, en tres escenarios.', 'Dinero'),
    ('madurez-digital', 'Madurez digital', 'Diez preguntas para saber desde dónde partes.', 'Situación'),
    ('potencial-automatizacion', 'Potencial de automatización', 'Qué parte de una tarea concreta es razonable automatizar.', 'Tarea'),
    ('indice-noda', 'Índice NODA', 'Puntúa una oportunidad con nuestros nueve criterios.', 'Prioridad'),
    ('diagnostico-inicial', 'Diagnóstico inicial', 'Un informe preliminar que puedes imprimir o descargar.', 'Informe'),
    ('selector', 'Selector de automatizaciones', 'Filtra el catálogo por área, sector y presupuesto.', 'Ideas'),
    ('comparador', 'Comparador de plataformas', 'Make, n8n, Power Automate y Zapier según lo que te importe.', 'Tecnología'),
    ('estimador', 'Estimador de presupuesto', 'Un rango orientativo antes de hablar con nadie.', 'Precio'),
]


def numero(i, etiqueta, valor, ayuda='', mn=0, mx=1000000, paso='any'):
    a = f'<small id="{i}-h">{ayuda}</small>' if ayuda else ''
    d = f' aria-describedby="{i}-h"' if ayuda else ''
    return f'<div class="campo"><label for="{i}">{etiqueta}</label><input type="number" inputmode="decimal" id="{i}" name="{i}" value="{valor}" min="{mn}" max="{mx}" step="{paso}"{d}>{a}</div>'


def select(i, etiqueta, pares, sel=None, ayuda=''):
    o = ''.join(f'<option value="{e(v)}"{" selected" if v == sel else ""}>{e(t)}</option>' for v, t in pares)
    a = f'<small>{ayuda}</small>' if ayuda else ''
    return f'<div class="campo"><label for="{i}">{etiqueta}</label><select id="{i}" name="{i}">{o}</select>{a}</div>'


def rango(i, etiqueta, mn, mx, v, ayuda=''):
    a = f'<small>{e(ayuda)}</small>' if ayuda else ''
    return f'<div class="campo"><div><label for="{i}">{etiqueta}:</label> <output id="{i}-o">{v}</output></div><input type="range" id="{i}" name="{i}" min="{mn}" max="{mx}" value="{v}">{a}</div>'


PLATAFORMAS = [  # valoración propia orientativa 1-5
    {'id': 'make', 'nombre': 'Make', 'notas': {'facilidad': 4, 'conectores': 4, 'logica': 4, 'autoalojado': 1, 'microsoft': 3, 'coste': 4, 'codigo': 3}},
    {'id': 'n8n', 'nombre': 'n8n', 'notas': {'facilidad': 3, 'conectores': 3, 'logica': 5, 'autoalojado': 5, 'microsoft': 3, 'coste': 4, 'codigo': 5}},
    {'id': 'power-automate', 'nombre': 'Power Automate', 'notas': {'facilidad': 3, 'conectores': 4, 'logica': 4, 'autoalojado': 1, 'microsoft': 5, 'coste': 3, 'codigo': 2}},
    {'id': 'zapier', 'nombre': 'Zapier', 'notas': {'facilidad': 5, 'conectores': 5, 'logica': 3, 'autoalojado': 1, 'microsoft': 3, 'coste': 2, 'codigo': 3}},
]
CRITERIOS_CMP = [('facilidad', 'Que lo pueda mantener alguien no técnico'), ('conectores', 'Muchas aplicaciones ya conectadas'), ('logica', 'Lógica compleja, ramas y bucles'),
                 ('autoalojado', 'Alojarlo en nuestra infraestructura'), ('microsoft', 'Trabajamos con Microsoft 365'), ('coste', 'Coste contenido con mucho volumen'), ('codigo', 'Poder escribir código cuando haga falta')]

MADUREZ = [
    ('Datos', 'La información de clientes está en un único sitio fiable.'), ('Datos', 'Podemos sacar un informe de ventas o gastos sin prepararlo a mano.'),
    ('Procesos', 'Las tareas habituales tienen pasos escritos.'), ('Procesos', 'Sabemos cuánto tiempo consumen nuestras tareas repetidas.'),
    ('Herramientas', 'Nuestros programas principales permiten importar, exportar o conectarse.'), ('Herramientas', 'Los datos no se vuelven a teclear entre programas.'),
    ('Personas', 'Hay alguien responsable de mejorar cómo se trabaja.'), ('Personas', 'El equipo usa herramientas nuevas sin grandes resistencias.'),
    ('Seguridad', 'Cada persona tiene su propio usuario y se usa doble factor.'), ('Seguridad', 'Hay copias de seguridad y se ha probado recuperarlas.'),
]


def cuerpo(slug, ctx):
    crit = NODA['criterios']
    cat, secs = ctx['cat'], ctx['sectores']
    deps_op = [(d['id'], d['nombre']) for d in cat['departamentos']]
    secs_op = [(s['slug'], s['nombre']) for s in secs.values()]
    if slug == 'calculadora-ahorro':
        f = (numero('ops', 'Veces al mes que se hace la tarea', 200) + numero('minManual', 'Minutos por vez, a mano', 8) +
             numero('minAuto', 'Minutos de persona por vez, automatizado', 1, 'Revisar, confirmar. Puede ser 0.') +
             numero('pctExcepciones', 'Porcentaje que acabará en excepción', 10, mx=100) + numero('minExcepcion', 'Minutos para resolver una excepción', 10) +
             numero('costeHora', 'Coste por hora de quien lo hace (€)', 18, 'Salario bruto más seguros sociales, dividido por horas trabajadas.') +
             numero('gastoEvitable', 'Gasto que dejarás de pagar al mes (€)', 0, 'Horas extra, servicio externo, contrato temporal. Si no hay ninguno, déjalo en 0.') +
             numero('costeMensual', 'Coste mensual del sistema (€)', 60, 'Licencias, consumo y mantenimiento.'))
    elif slug == 'calculadora-roi':
        f = (numero('inversion', 'Inversión inicial (€ sin IVA)', paquete('piloto')['precio']) + numero('capacidad', 'Capacidad recuperada al mes (€)', 300, 'Sácala de la calculadora de ahorro.') +
             rango('pctAprovechado', 'Parte de esa capacidad que aprovecharás (%)', 0, 100, 50, 'Horas que de verdad irán a trabajo que aporta.') +
             numero('gastoEvitable', 'Gasto que dejarás de pagar al mes (€)', 50) + numero('costeMensual', 'Coste mensual del sistema (€)', PRE['mantenimiento'][0]['precio_mes'], 'Licencias, consumo y mantenimiento. El valor inicial es nuestro plan de mantenimiento más básico.') +
             select('meses', 'Horizonte', [('12', '12 meses'), ('24', '24 meses'), ('36', '36 meses')], '24'))
    elif slug == 'madurez-digital':
        opts = [('1', 'Nada'), ('2', 'Poco'), ('3', 'A medias'), ('4', 'Bastante'), ('5', 'Del todo')]
        f = ''.join(select(f'm{i}', f'{i + 1}. {t}', opts, '2') for i, (_, t) in enumerate(MADUREZ))
    elif slug == 'potencial-automatizacion':
        f = (numero('horasSemana', 'Horas a la semana que ocupa la tarea', 10) + rango('pctRepetitivo', 'Parte que se hace siempre igual (%)', 0, 100, 70) +
             rango('reglas', 'Reglas escribibles', 1, 5, 4, '1: criterio caso a caso · 5: reglas claras') + rango('digital', 'Datos en digital', 1, 5, 4, '1: papel · 5: digital y conectable') +
             rango('estabilidad', 'Estabilidad del proceso', 1, 5, 4, '1: cambia cada semana · 5: estable') + rango('pctExcepciones', 'Casos raros (%)', 0, 60, 10))
    elif slug == 'indice-noda':
        f = ''.join(rango(c['id'], c['nombre'] + (' (resta)' if c['inverso'] else ''), 1, 5, 3, f'{c["ayuda"]}. Peso {c["peso"]}.') for c in crit)
    elif slug == 'diagnostico-inicial':
        checks = ''.join(f'<label class="check"><input type="checkbox" name="dep[]" value="{v}"{" checked" if v == "administracion" else ""}> {e(t)}</label>' for v, t in deps_op)
        f = (select('sector', 'Sector', [('', 'Otro o prefiero no decirlo')] + secs_op) + f'<fieldset><legend>¿Dónde se pierde tiempo? (marca las que quieras)</legend><div class="row2">{checks}</div></fieldset>' +
             select('claro', '¿Tienes ya una tarea concreta en mente?', [('si', 'Sí, una clara'), ('no', 'No, queremos saber por dónde empezar')], 'no') +
             numero('ops', 'Veces al mes que se repite la tarea principal', 150) + numero('minutos', 'Minutos por vez', 6) + numero('costeHora', 'Coste por hora aproximado (€)', 18) +
             select('datos', '¿Cómo llega la información?', [('digital', 'En digital'), ('mixto', 'Mezcla de digital y papel'), ('papel', 'Sobre todo en papel')], 'digital') +
             select('reglas', '¿Las reglas están claras?', [('si', 'Sí'), ('medio', 'Más o menos'), ('no', 'No, depende de quién lo haga')], 'medio') +
             select('sensibles', '¿Hay datos de salud, menores o decisiones sobre personas?', [('no', 'No'), ('si', 'Sí')], 'no') +
             select('responsable', '¿Hay alguien responsable de ese proceso?', [('si', 'Sí'), ('no', 'No')], 'si'))
    elif slug == 'selector':
        f = (select('departamento', 'Área', [('', 'Todas')] + deps_op) + select('sector', 'Sector', [('', 'Cualquiera')] + secs_op) +
             select('complejidad', 'Complejidad máxima', [('', 'Cualquiera'), ('baja', 'Baja'), ('media', 'Media'), ('alta', 'Alta')]) +
             select('presupuesto', 'Presupuesto de implantación', [('', 'Sin límite')] + [(str(v), f'Hasta {eur(v)}') for v in (paquete('piloto')['precio'], 2 * paquete('piloto')['precio'], paquete('proyecto')['precio'] + paquete('piloto')['precio'])]))
    elif slug == 'comparador':
        niv = [('0', 'Me da igual'), ('1', 'Algo'), ('2', 'Bastante'), ('3', 'Es decisivo')]
        f = ''.join(select(k, t, niv, '2' if k in ('facilidad', 'coste') else '0') for k, t in CRITERIOS_CMP)
    else:  # estimador
        ch = lambda i, t: f'<label class="check"><input type="checkbox" id="{i}" name="{i}"> {t}</label>'
        f = (numero('flujos', 'Número de flujos o procesos', 1, mn=1, mx=12, paso=1) + numero('sistemas', 'Programas que hay que conectar', 2, mn=1, mx=10, paso=1) +
             select('complejidad', 'Complejidad', [('baja', 'Baja: reglas simples'), ('media', 'Media: algunas excepciones'), ('alta', 'Alta: muchas ramas o datos sucios')], 'media') +
             '<fieldset><legend>Además</legend>' + ch('ia', 'Usa IA (leer texto libre, redactar)') + ch('documentos', 'Lee documentos o fotos') + ch('migracion', 'Hay que limpiar y cargar datos existentes') + '</fieldset>' +
             numero('sesiones', 'Sesiones de formación adicionales', 0, mx=10, paso=1) +
             select('mantenimiento', 'Mantenimiento mensual', [('', 'Sin plan')] + [(m['id'], f'{m["nombre"]} · {m["precio_mes"]} €/mes') for m in PRE['mantenimiento']]))
    return f


EXPLICA = {
    'calculadora-ahorro': ('Tres cifras que no son lo mismo', ['<strong>Tiempo</strong>: horas que tu equipo deja de dedicar a la tarea, descontando revisión y excepciones.', '<strong>Capacidad recuperada</strong>: esas horas multiplicadas por su coste. No entra en tu cuenta bancaria; es trabajo que puedes hacer en su lugar.', '<strong>Ahorro económico real</strong>: gasto que desaparece menos lo que cuesta el sistema. Puede ser negativo, y conviene saberlo antes.']),
    'calculadora-roi': ('Cómo se calculan los escenarios', ['Prudente: 60 % del beneficio y 25 % más de inversión.', 'Probable: tus cifras tal cual.', 'Favorable: 15 % más de beneficio y 5 % menos de inversión.', 'La recuperación «solo caja» ignora la capacidad: es la más exigente.',]),
    'madurez-digital': ('Para qué sirve', ['No es una nota: señala qué conviene ordenar antes de automatizar.', 'Cada respuesta vale de 0 a 100 y el total es la media.']),
    'potencial-automatizacion': ('Qué significa el rango', ['Es una heurística nuestra, no una medición. Combina repetición, reglas, datos, estabilidad y excepciones.', 'Nunca damos más del 90 %: siempre queda supervisión.']),
    'indice-noda': ('La fórmula', [NODA['formula'], NODA['regla_veto'], 'Es la misma que usamos en el catálogo, en los informes y en las hojas de cálculo.']),
    'diagnostico-inicial': ('Qué es y qué no', ['Un punto de partida generado con reglas, sin IA y sin enviar nada.', 'No sustituye a observar el proceso.']),
    'selector': ('Cómo ordena', ['Primero lo específico de tu sector y después por Índice NODA.']),
    'comparador': ('Sobre las notas', ['Son una valoración propia y orientativa (1 a 5), no un banco de pruebas. Precios y funciones cambian: confírmalos en la web oficial de cada plataforma.', 'Nodavecta no es partner ni distribuidor certificado de ninguna.']),
    'estimador': ('Cómo se estima', ['Horas por bloques de trabajo, valoradas al precio por hora que resulta del paquete que corresponda (precio entre horas de referencia), con un margen y su mínimo.', 'Licencias, consumos de terceros e IVA aparte. No es una oferta.']),
}


def paginas(ctx):
    out = []
    cat = ctx['cat']
    puntos_roi = EXPLICA['calculadora-roi'][1][:4] + ['No esperes retornos de semanas: en las hipótesis de nuestro propio catálogo, ' + frase_recuperacion(cat['automatizaciones']) + '.']
    slim = [{'id': a['id'], 'slug': a['slug'], 'nombre': a['nombre'], 'departamento': a['departamento'], 'sectores': a['sectores'], 'complejidad': a['complejidad'],
             'indice': a['indice'], 'coste': a['coste'], 'problema': corta(a['problema'], 140)} for a in cat['automatizaciones']]
    base = {'criterios': NODA['criterios'], 'bandas': NODA['bandas'], 'veto': NODA['regla_veto'], 'precios': PRE}
    for slug, nombre, texto, _ in HERR:
        datos = {'herramienta': slug}
        datos.update({k: base[k] for k in ('criterios', 'bandas', 'veto', 'precios')})
        if slug in ('selector', 'diagnostico-inicial'):
            datos['autos'] = slim
            datos['deps'] = {d['id']: d['nombre'] for d in cat['departamentos']}
            datos['sectores'] = {s: v['nombre'] for s, v in ctx['sectores'].items()}
        if slug == 'comparador':
            datos['plataformas'] = PLATAFORMAS
            datos['etiquetas'] = dict(CRITERIOS_CMP)
        if slug == 'madurez-digital':
            datos['dimensiones'] = [d for d, _ in MADUREZ]
        url = f'/herramientas/{slug}/'
        tit, puntos = EXPLICA[slug]
        if slug == 'calculadora-roi':
            puntos = puntos_roi
        body = cabecera_pagina('Herramienta abierta', nombre, texto + ' Se calcula en tu navegador: no pedimos tu nombre ni tu correo, y no se envía nada.') + \
            seccion(f'''<noscript><p class="callout aviso">Esta herramienta necesita JavaScript.</p></noscript><div class="tool"><form id="herr" novalidate>{cuerpo(slug, ctx)}</form>
<div class="res"><div id="res" aria-live="polite"></div><div class="actions no-print"><button type="button" class="btn btn-s" data-imprimir><span>Imprimir o guardar en PDF</span></button><button type="button" class="btn btn-s" id="descargar"><span>Descargar informe</span></button></div></div></div>''') + \
            seccion(f'<div class="split"><h2>{tit}</h2>{lista(puntos)}</div><p class="actions">' + btn('Comentarlo con nosotros', '/contacto/') + btn('Otras herramientas', '/herramientas/', 'linea') + '</p>', 'blanco no-print') + \
            datos_json('datos-herr', datos)
        out.append(Page(url, corta(f'{nombre} | Nodavecta', 60), corta(f'{texto} Gratis, sin registro y sin enviar datos.', 155), body,
                        [('Herramientas', '/herramientas/'), (nombre, url)], scripts=['calculo', 'herramientas'], clase='herr'))
    lis = tarjetas_enlace([(n, f'/herramientas/{s}/', t, m) for s, n, t, m in HERR])
    out.append(Page('/herramientas/', 'Herramientas gratuitas de automatización | Nodavecta', 'Calcula ahorro y retorno, puntúa procesos con el Índice NODA, estima presupuesto y genera un diagnóstico inicial sin registrarte.',
                    cabecera_pagina('Herramientas', 'Haz la cuenta antes de creernos.', 'Nueve herramientas abiertas con las mismas fórmulas que usamos en las propuestas. Sin registro, sin cookies, sin envío de datos.') + seccion(lis) + cta(),
                    [('Herramientas', '/herramientas/')]))
    return out
