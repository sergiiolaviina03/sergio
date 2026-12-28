"""Contacto, diagnóstico, presupuesto y gracias. El envío depende de la configuración (local | netlify | endpoint)."""
from comun import *


def inp(n, etq, tipo='text', req=False, auto='', ayuda=''):
    r = ' required' if req else ''
    a = f' autocomplete="{auto}"' if auto else ''
    h = f'<small>{ayuda}</small>' if ayuda else ''
    return f'<div class="campo"><label for="{n}">{etq}{"" if req else " <small>(opcional)</small>"}</label><input type="{tipo}" id="{n}" name="{n}" {"" if tipo == "number" else ' maxlength="200"'}{' min="0"' if tipo == "number" else ""}{r}{a}>{h}</div>'


def area(n, etq, req=True, ayuda=''):
    h = f'<small>{ayuda}</small>' if ayuda else ''
    return f'<div class="campo"><label for="{n}">{etq}</label><textarea id="{n}" name="{n}" maxlength="3000"{" required minlength=\"20\"" if req else ""}></textarea>{h}</div>'


def sel(n, etq, ops, req=True):
    o = '<option value="">Elige…</option>' + ''.join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in ops)
    return f'<div class="campo"><label for="{n}">{etq}</label><select id="{n}" name="{n}"{" required" if req else ""}>{o}</select></div>'


def formulario(nombre, campos, boton, cfg):
    modo = cfg['formularios']['modo']
    extra = ''
    accion = '/gracias/'
    if modo == 'netlify':
        extra = ' data-netlify="true" netlify-honeypot="web"'
    elif modo == 'endpoint':
        accion = cfg['formularios']['endpoint']
    aviso = '<p class="callout aviso"><b>Versión local</b>Este formulario valida tus datos pero todavía no envía nada: falta configurar el servicio de recepción.</p>' if modo == 'local' else ''
    return f'''{aviso}<form class="f-envio" name="{nombre}" method="post" action="{accion}" data-modo="{modo}"{extra}>
<input type="hidden" name="form-name" value="{nombre}">
<div class="hp" aria-hidden="true"><label for="web-{nombre}">No rellenes este campo</label><input type="text" id="web-{nombre}" name="web" tabindex="-1" autocomplete="off"></div>
{campos}
<label class="check"><input type="checkbox" name="consentimiento" value="si" required> <span>He leído la <a href="/legal/privacidad/">política de privacidad</a> y acepto que traten mis datos para responder a esta solicitud.</span></label>
<div class="actions"><button class="btn btn-pri" type="submit"><span>{boton}</span>{ARROW}</button></div>
<div class="estado-form" role="status" aria-live="polite"></div></form>'''


def contacto_base():
    return (inp('nombre', 'Nombre', req=True, auto='name') + '<div class="row2">' + inp('email', 'Correo electrónico', 'email', True, 'email') +
            inp('empresa', 'Empresa', auto='organization') + '</div>' + inp('telefono', 'Teléfono', 'tel', auto='tel'))


def paginas(ctx):
    cfg = ctx['cfg']
    secs_op = [(s['slug'], s['nombre']) for s in ctx['sectores'].values()] + [('otro', 'Otro')]
    autos_op = [(a['id'], f'{a["id"]} · {a["nombre"]}') for a in ctx['cat']['automatizaciones']]
    directo = ''
    if cfg.get('email') and not cfg['email'].startswith('['):
        directo = f'<p>También puedes escribir a <a href="mailto:{e(cfg["email"])}">{e(cfg["email"])}</a>' + (f' o llamar al {e(cfg["telefono"])}' if not cfg['telefono'].startswith('[') else '') + '.</p>'
    else:
        directo = '<p>El correo y el teléfono de contacto se publicarán cuando la empresa esté dada de alta.</p>'
    out = []

    def pag(url, title, desc, etq, h1, entra, nombre, campos, boton, lateral):
        body = cabecera_pagina(etq, h1, entra) + seccion(f'<div class="split split-a"><div>{lateral}</div><div class="panel">{formulario(nombre, campos, boton, cfg)}</div></div>')
        out.append(Page(url, title, desc, body, [(etq, url)], scripts=['formularios']))

    pag('/contacto/', 'Contacto | Nodavecta', 'Cuéntanos una tarea que se repite. Conversación inicial de 20 minutos sin coste para saber si tiene sentido automatizarla.',
        'Contacto', 'Cuéntanos qué se repite.', 'No hace falta que sepas cómo se automatiza. Basta con explicar qué haces, cada cuánto y dónde se atasca.',
        'contacto', contacto_base() + area('mensaje', '¿Qué tarea te gustaría quitarte de encima?', ayuda='Al menos 20 caracteres. No incluyas contraseñas ni datos de tus clientes.'), 'Enviar mensaje',
        f'<h2>Qué pasa después</h2>{lista(["Te respondemos para fijar 20 minutos.", "Escuchamos y preguntamos. Sin presentación comercial.", "Te decimos si tiene sentido seguir y por qué vía, aunque la respuesta sea no."])}{directo}<p>¿Prefieres llegar con números? Usa el <a href="/herramientas/diagnostico-inicial/">diagnóstico inicial</a>.</p>')
    d = paquete('diagnostico')
    pag('/diagnostico/', 'Pedir Diagnóstico NODA | Nodavecta', f'Diagnóstico NODA: una sesión, hasta 5 procesos puntuados, matriz y hoja de ruta. {precio_txt(d)} + IVA. Solicítalo aquí.',
        'Diagnóstico', 'Pide el Diagnóstico NODA.', f'{precio_txt(d)} + IVA. {d["descuento"]}. Enviar el formulario no te compromete ni genera ningún cargo.',
        'diagnostico', contacto_base() + '<div class="row2">' + sel('sector', 'Sector', secs_op) + sel('personas', 'Personas en la empresa', [(x, x) for x in ['1-2', '3-10', '11-50', 'Más de 50']]) + '</div>' +
        area('procesos', '¿Qué procesos quieres revisar?', ayuda='Hasta cinco. Una línea por proceso es suficiente.') + inp('programas', 'Programas que usáis', ayuda='Por ejemplo: correo, hoja de cálculo, programa de facturación.'), 'Solicitar diagnóstico',
        f'<h2>Qué incluye</h2>{lista(d["incluye"])}<h3>No incluye</h3>{lista(d["excluye"], "ticks no")}<p><a href="/metodologia/">Cómo es el método</a></p>')
    pag('/presupuesto/', 'Pedir presupuesto de automatización | Nodavecta', 'Pide presupuesto para una automatización concreta: describe la tarea, los programas y el volumen. Propuesta con alcance y exclusiones.',
        'Presupuesto', 'Presupuesto para algo concreto.', 'Cuanto mejor describas la tarea, menos supuestos habrá en la propuesta. Si todavía no la tienes clara, empieza por el diagnóstico.',
        'presupuesto', contacto_base() + sel('solucion', 'Solución del catálogo', autos_op + [('otra', 'Otra / no está en la lista')], False) +
        area('descripcion', 'Describe la tarea de principio a fin') + '<div class="row2">' + inp('programas', 'Programas implicados', req=True) + inp('volumen', 'Veces al mes', 'number', True) + '</div>' +
        sel('plazo', '¿Para cuándo?', [('1m', 'En un mes'), ('3m', 'En tres meses'), ('sin', 'Sin prisa')]), 'Pedir presupuesto',
        '<h2>Qué recibirás</h2>' + lista(['Alcance y exclusiones por escrito.', 'Precio y forma de pago.', 'Plazo y lo que necesitamos de vosotros.', 'Costes mensuales de terceros estimados.']) + '<p>Rango previo en el <a href="/herramientas/estimador/">estimador</a>.</p>')

    body = cabecera_pagina('Formulario', 'Gracias.', 'Si el envío se ha completado, responderemos al correo que nos has indicado.') + \
        seccion(f'<div class="callout aviso" id="aviso-local" hidden><b>No se ha enviado nada</b><p>Estás en la versión local. Para recibir solicitudes hay que configurar el servicio de formularios y publicar la web.</p></div><p>Mientras tanto:</p><div class="actions">{btn("Ver demostraciones", "/demos/")}{btn("Probar las herramientas", "/herramientas/", "linea")}{btn("Volver al inicio", "/", "linea")}</div>')
    out.append(Page('/gracias/', 'Gracias | Nodavecta', 'Confirmación de envío del formulario de Nodavecta.', body, scripts=['formularios'], sitemap=False))
    return out
