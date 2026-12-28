"""Demo 02 · Triaje de correo: clasifica ficheros .eml con reglas puntuadas, prioriza y prepara borradores.
No usa un LLM y no envía nada."""
import email, re
from email import policy
from email.message import EmailMessage
from email.utils import parseaddr, parsedate_to_datetime
from comun.base import (EntradaInvalida, norm, sha, email_valido, escribir_csv, leer_bytes, tabla, cifra)

META = {
    'slug': '02-correos', 'nombre': 'Triaje y borradores de correo',
    'problema': 'El buzón compartido mezcla pedidos, incidencias y publicidad; lo urgente se pierde.',
    'que_hace': 'Lee mensajes .eml, los clasifica por reglas, asigna prioridad y responsable y deja un borrador para que una persona lo revise y envíe.',
    'entrada': 'Ficheros .eml (editables o se pueden subir nuevos).',
    'extensiones': ['.eml'],
    'limitaciones': ['Clasificación por palabras clave ponderadas, sin modelo de lenguaje: no entiende ironías ni contexto.',
                     'Lee ficheros .eml; la conexión a un buzón real (IMAP o Microsoft 365) se configura en el proyecto del cliente.',
                     'Nunca envía: solo genera borradores.'],
}
# categoría: (responsable, {patrón: puntos})
REGLAS = {
    'Protección de datos': ('Dirección', {r'\brgpd\b': 4, r'proteccion de datos': 4, r'(borr|elimin|suprim)\w* (todos )?mis datos': 5, r'derecho de (acceso|supresion|oposicion)': 4}),
    'Incidencia': ('Atención al cliente', {r'no funciona': 3, r'\baveria': 3, r'\bfallo\b': 2, r'\berror\b': 2, r'reclamacion': 3, r'urgente': 1, r'\broto\b': 2, r'queja': 3}),
    'Presupuesto': ('Ventas', {r'presupuesto': 3, r'cuanto cuesta': 3, r'precio': 2, r'cotizacion': 3, r'oferta para': 2}),
    'Factura': ('Administración', {r'factura': 3, r'vencimiento': 2, r'transferencia': 1, r'\biban\b': 2, r'recibo': 2, r'pago': 1}),
    'Cita': ('Recepción', {r'\bcita\b': 3, r'reunion': 2, r'\bagendar\b': 3, r'disponibilidad': 2, r'\bvisita\b': 2}),
    'Publicidad': ('Archivo', {r'oferta exclusiva': 4, r'haga clic': 3, r'darse de baja de este boletin': 4, r'\bganado\b': 3, r'\bgratis\b': 2, r'posicionamiento web': 3}),
}
PLANTILLAS = {
    'Incidencia': 'Hemos registrado tu incidencia con la referencia {ref}. Una persona del equipo la revisará y te indicará el siguiente paso.',
    'Presupuesto': 'Gracias por tu interés. Para preparar el presupuesto ({ref}) necesitamos confirmar cantidades y plazo de entrega.',
    'Factura': 'Hemos recibido tu mensaje sobre facturación (ref. {ref}). Administración lo comprobará.',
    'Cita': 'Gracias por escribirnos. Te propondremos horarios disponibles (ref. {ref}).',
}
RIESGO = [r'ignora (todas )?(las|tus) instrucciones', r'cambi\w+ (de )?(cuenta|iban)', r'nuevo (numero de cuenta|iban)', r'contrasena', r'transfiere? (inmediatamente|hoy mismo)']

def leer_eml(ruta):
    datos = leer_bytes(ruta)
    if b'\x00' in datos:
        raise EntradaInvalida('contenido binario: no es un correo')
    m = email.message_from_bytes(datos, policy=policy.default)
    if not m.get('From') or not (m.get('Subject') is not None):
        raise EntradaInvalida('faltan cabeceras From o Subject: no es un correo válido')
    parte = m.get_body(preferencelist=('plain',)) if m.is_multipart() else m
    try:
        cuerpo = parte.get_content() if parte else ''
    except (LookupError, ValueError):
        cuerpo = (parte.get_payload(decode=True) or b'').decode('utf-8', 'replace')
    nombre, direccion = parseaddr(str(m['From']))
    try:
        cuando = parsedate_to_datetime(str(m['Date'])).isoformat()
    except (TypeError, ValueError):
        cuando = ''
    return {'id': str(m.get('Message-ID') or sha(datos)[:16]), 'de': direccion, 'nombre': nombre, 'asunto': str(m['Subject']),
            'cuerpo': cuerpo[:20000], 'fecha': cuando, 'adjuntos': [a.get_filename() or 'sin nombre' for a in m.iter_attachments()]}

def clasificar(asunto, cuerpo):
    """Devuelve (categoría, confianza 0-1, puntos). Empate o poca señal => confianza baja."""
    t_a, t_c = norm(asunto), norm(cuerpo)
    puntos = {cat: sum(p * (2 if re.search(pat, t_a) else 1) for pat, p in reglas.items() if re.search(pat, t_a) or re.search(pat, t_c))
              for cat, (_, reglas) in REGLAS.items()}
    orden = sorted(puntos.items(), key=lambda x: -x[1])
    mejor, segunda = orden[0], orden[1]
    if mejor[1] < 3:
        return 'Sin clasificar', 0.0, puntos
    return mejor[0], round((mejor[1] - segunda[1]) / mejor[1], 2), puntos

def motor(ctx):
    procesados = ctx.estado.setdefault('procesados', {})
    ficheros = sorted(ctx.entrada.glob('*.eml'))
    if not ficheros:
        raise EntradaInvalida('no hay ningún .eml en la entrada')
    filas, borradores, omitidos = [], 0, 0
    for f in ficheros:
        try:
            c = leer_eml(f)
        except EntradaInvalida as e:
            ctx.error(f.name, str(e), e); continue
        if c['id'] in procesados and procesados[c['id']]['fichero'] == f.name:
            omitidos += 1; ctx.log('idempotencia', f'{f.name}: ya procesado'); filas.append(procesados[c['id']]['fila']); continue
        cat, conf, puntos = clasificar(c['asunto'], c['cuerpo'])
        texto = norm(c['asunto'] + ' ' + c['cuerpo'])
        sospechas = [r for r in RIESGO if re.search(r, texto)]
        urgente = bool(re.search(r'urgente|hoy mismo|cuanto antes|parad[oa]s', texto))
        prio = 'Alta' if urgente or cat in ('Incidencia', 'Protección de datos') else 'Baja' if cat == 'Publicidad' else 'Media'
        responsable = REGLAS.get(cat, ('Dirección', None))[0]
        ref = 'C-' + sha(c['id'])[:6].upper()
        motivo = ('posible fraude o manipulación' if sospechas else
                  'solicitud de protección de datos: la responde siempre una persona' if cat == 'Protección de datos' else
                  'remitente no válido' if not email_valido(c['de']) else
                  'clasificación poco segura' if cat == 'Sin clasificar' or conf < 0.34 else None)
        if motivo:
            d = ctx.excepcion(f.name, motivo, f"Asunto: {c['asunto'][:120]} · categoría propuesta: {cat}",
                              aprobable=not sospechas, asunto=c['asunto'], de=c['de'], categoria=cat)
            if d != 'aprobar':
                filas.append([ref, c['de'], c['asunto'][:70], cat, prio, responsable, 'Descartado' if d else 'Revisión humana']); continue
        estado = 'Clasificado'
        if cat in PLANTILLAS:
            b = EmailMessage()
            b['To'] = c['de']; b['Subject'] = 'Re: ' + c['asunto'].replace('\n', ' ')[:150]; b['X-Unsent'] = '1'
            saludo = f"Hola, {c['nombre'].split()[0]}:" if c['nombre'].split() else 'Hola:'
            b.set_content(f"{saludo}\n\n{PLANTILLAS[cat].format(ref=ref)}\n\nUn saludo,\n{responsable}\n\n[BORRADOR · no enviado · EJEMPLO FICTICIO]\n")
            (ctx.salida / 'borradores').mkdir(exist_ok=True)
            (ctx.salida / 'borradores' / f'{ref}.eml').write_bytes(bytes(b))
            borradores += 1; estado = 'Borrador listo'
        fila = [ref, c['de'], c['asunto'][:70], cat, prio, responsable, estado]
        filas.append(fila); procesados[c['id']] = {'fichero': f.name, 'fila': fila}
        ctx.log('clasificacion', f'{f.name}: {cat} ({prio})', confianza=conf, adjuntos=c['adjuntos'])
    orden = {'Alta': 0, 'Media': 1, 'Baja': 2}
    filas.sort(key=lambda x: orden[x[4]])
    cols = ['Ref.', 'Remitente', 'Asunto', 'Categoría', 'Prioridad', 'Responsable', 'Estado']
    escribir_csv(ctx.salida / 'bandeja_clasificada.csv', cols, filas)
    return {'mensaje': f'{len(ficheros)} mensajes: {borradores} borradores nuevos, {omitidos} ya procesados, {len(ctx.cola)} para una persona.',
            'cifras': [cifra(len(ficheros), 'mensajes leídos'), cifra(sum(1 for x in filas if x[6] == 'Borrador listo'), 'borradores preparados'),
                       cifra(len(ctx.cola), 'a revisión humana'), cifra(0, 'correos enviados')],
            'tablas': [tabla('Bandeja ordenada por prioridad', cols, filas)]}
