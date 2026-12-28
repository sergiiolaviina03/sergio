"""Demo 11 · Recepción de formularios (cargas tipo webhook): validación, antispam, consentimiento e idempotencia."""
import json, re
from comun.base import (EntradaInvalida, norm, nif_valido, iban_valido, email_valido, leer_texto, escribir_csv, sha, sin_surrogados, tabla, cifra, MAX_FILAS)

META = {
    'slug': '11-formularios', 'nombre': 'Formularios validados antes de entrar al sistema',
    'problema': 'Los formularios llegan con NIF erróneos, repetidos o de robots, y alguien los limpia a mano.',
    'que_hace': 'Valida cada envío, filtra robots, exige consentimiento, evita duplicados y prepara el acuse de recibo.',
    'entrada': 'envios.jsonl (una carga JSON por línea, como las que enviaría un formulario web).',
    'extensiones': ['.jsonl'],
    'limitaciones': ['No expone un webhook público: procesa un fichero de cargas. En producción se añade un punto de entrada con firma y límite de peticiones.',
                     'Comprueba el formato de NIF e IBAN, no que existan.', 'El texto de consentimiento debe revisarlo un jurista.'],
}
OBLIGATORIOS = ('id_envio', 'nombre', 'email', 'nif', 'cp')

def validar(d):
    errores = [f'falta {c}' for c in OBLIGATORIOS if not str(d.get(c) or '').strip()]
    if errores:
        return errores
    if not email_valido(d['email']): errores.append('email no válido')
    if not nif_valido(d['nif']): errores.append('NIF/CIF no válido')
    if not re.fullmatch(r'(0[1-9]|[1-4]\d|5[0-2])\d{3}', str(d['cp'])): errores.append('código postal no válido')
    if d.get('iban') and not iban_valido(d['iban']): errores.append('IBAN no válido')
    if d.get('telefono') and not re.fullmatch(r'(\+34)?[6-9]\d{8}', re.sub(r'[\s\-]', '', str(d['telefono']))): errores.append('teléfono no válido')
    if d.get('consentimiento') is not True: errores.append('sin consentimiento de tratamiento de datos')
    if len(str(d.get('mensaje') or '')) > 2000: errores.append('mensaje demasiado largo')
    return errores

def es_robot(d):
    m = str(d.get('mensaje') or '')
    return bool(d.get('web_oculta')) or len(re.findall(r'https?://', m)) > 2 or (isinstance(d.get('segundos'), (int, float)) and d['segundos'] < 3)

def motor(ctx):
    lineas = [l for l in leer_texto(ctx.entrada / 'envios.jsonl').splitlines() if l.strip()]
    if len(lineas) > MAX_FILAS:
        raise EntradaInvalida('demasiados envíos')
    vistos = ctx.estado.setdefault('vistos', {})       # id_envio -> huella
    altas = ctx.estado.setdefault('altas', {})         # huella -> registro
    filas, spam, rep, nuevas = [], 0, 0, 0
    for i, linea in enumerate(lineas, 1):
        try:
            d = sin_surrogados(json.loads(linea))
            if not isinstance(d, dict):
                raise ValueError
        except (ValueError, RecursionError):
            ctx.error(f'línea {i}', 'JSON mal formado'); filas.append([i, '—', '—', 'Error', 'JSON mal formado']); continue
        ident = str(d.get('id_envio') or f'línea {i}')[:60]
        nombre = str(d.get('nombre') or '')[:60]
        if es_robot(d):
            spam += 1; ctx.log('antispam', f'{ident}: descartado como robot'); filas.append([i, ident, nombre, 'Spam', 'trampa, enlaces o envío instantáneo']); continue
        errs = validar(d)
        if errs:
            ctx.excepcion(ident, errs[0], '; '.join(errs), aprobable=False, nombre=nombre)
            filas.append([i, ident, nombre, 'Rechazado', '; '.join(errs)]); continue
        huella = sha('|'.join([d['email'].lower(), d['nif'].upper(), norm(d.get('mensaje'))]))[:16]
        if vistos.get(ident) == huella or (huella in altas and altas[huella]['id_envio'] != ident):
            rep += 1; ctx.log('idempotencia', f'{ident}: envío repetido, sin efecto'); filas.append([i, ident, nombre, 'Repetido', 'ya registrado']); continue
        if ident in vistos:
            d2 = ctx.excepcion(ident, 'mismo id de envío con contenido distinto', 'Posible reenvío alterado.', huella_nueva=huella)
            if d2 != 'aprobar':
                filas.append([i, ident, nombre, 'En revisión', 'id repetido con cambios']); continue
        vistos[ident] = huella
        altas[huella] = {'id_envio': ident, 'nombre': d['nombre'], 'email': d['email'].lower(), 'nif': d['nif'].upper(), 'cp': str(d['cp']), 'mensaje': str(d.get('mensaje') or '')[:200]}
        (ctx.salida / 'acuses').mkdir(exist_ok=True)
        (ctx.salida / 'acuses' / f'{sha(ident)[:8]}.txt').write_text(
            f"EJEMPLO FICTICIO · borrador no enviado\nPara: {d['email']}\nAsunto: Hemos recibido tu solicitud\n\nHola, {d['nombre']}:\nTu solicitud {ident} ha quedado registrada.\n", encoding='utf-8')
        nuevas += 1; ctx.log('alta', f'{ident}: aceptado'); filas.append([i, ident, nombre, 'Aceptado', 'acuse preparado'])
    cols = ['id_envio', 'nombre', 'email', 'nif', 'cp', 'mensaje']
    escribir_csv(ctx.salida / 'altas.csv', cols, [[a[c] for c in cols] for a in altas.values()])
    return {'mensaje': f'{len(lineas)} envíos: {nuevas} altas nuevas, {rep} repetidos, {spam} de robots.',
            'cifras': [cifra(len(altas), 'altas válidas'), cifra(spam, 'robots filtrados'), cifra(rep, 'repetidos sin efecto'), cifra(len(ctx.cola), 'rechazados o a revisar')],
            'tablas': [tabla('Resultado de cada envío', ['Línea', 'Id', 'Nombre', 'Resultado', 'Detalle'], filas)]}
