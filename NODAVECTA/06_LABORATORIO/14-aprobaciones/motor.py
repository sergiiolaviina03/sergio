"""Demo 14 · Circuito de aprobaciones con reglas, separación de funciones y auditoría encadenada por hash."""
import json
from comun.base import (EntradaInvalida, numero, fecha, euros, leer_csv, leer_texto, escribir_csv, sha, sin_surrogados, tabla, cifra)

META = {
    'slug': '14-aprobaciones', 'nombre': 'Aprobación de gastos y compras',
    'problema': 'Las autorizaciones se piden de palabra o por mensajería y después nadie sabe quién aprobó qué.',
    'que_hace': 'Aplica las reglas de cada solicitud, aprueba solo lo menor, pide decisión a quien corresponde y deja un registro que delata manipulaciones.',
    'entrada': 'solicitudes.csv (id;fecha;solicitante;categoria;importe;concepto;justificante) y reglas.json.',
    'extensiones': ['.csv', '.json'],
    'limitaciones': ['Sin autenticación: en la demo quien pulsa «Aprobar» figura como responsable. En producción la identidad viene del inicio de sesión.',
                     'La cadena de hashes detecta cambios en el registro, no los impide.'],
}

def cargar_reglas(ruta):
    try:
        r = sin_surrogados(json.loads(leer_texto(ruta)))
        return {'auto': float(r['aprobacion_automatica_hasta']), 'direccion': float(r['requiere_direccion_desde']), 'categorias': r['categorias_permitidas'],
                'responsables': r['responsables'], 'justificante': float(r['justificante_obligatorio_desde'])}
    except (ValueError, KeyError, TypeError, RecursionError):
        raise EntradaInvalida('reglas.json incompleto o mal formado')

def encadenar(cadena, evento):
    prev = cadena[-1]['hash'] if cadena else '0' * 64
    e = dict(evento, anterior=prev)
    e['hash'] = sha(json.dumps(e, sort_keys=True, ensure_ascii=False))
    cadena.append(e)

def verificar(cadena):
    prev = '0' * 64
    for e in cadena:
        cuerpo = {k: v for k, v in e.items() if k != 'hash'}
        if cuerpo.get('anterior') != prev or sha(json.dumps(cuerpo, sort_keys=True, ensure_ascii=False)) != e['hash']:
            return False
        prev = e['hash']
    return True

def motor(ctx):
    reglas = cargar_reglas(ctx.entrada / 'reglas.json')
    sols = leer_csv(ctx.entrada / 'solicitudes.csv')
    cadena = ctx.estado.setdefault('auditoria', [])
    if not verificar(cadena):
        ctx.error('auditoria', 'el registro de auditoría ha sido alterado')
        raise EntradaInvalida('registro de auditoría alterado: no se continúa')
    estados = ctx.estado.setdefault('estados', {})
    filas, ids = [], set()
    for i, s in enumerate(sols, 2):
        try:
            sid, imp, quien = s['id'], numero(s['importe']), s['solicitante']
            fecha(s['fecha'])
            if not sid or sid in ids or imp <= 0 or not quien: raise ValueError('id repetido, importe no positivo o sin solicitante')
        except (KeyError, ValueError) as e:
            ctx.excepcion(f'línea {i}', f'solicitud no válida: {e}', str(s)[:150], aprobable=False); continue
        ids.add(sid)
        cat = s.get('categoria', '')
        aprobador = reglas['responsables'].get('direccion' if imp >= reglas['direccion'] else cat)
        if cat not in reglas['categorias']:
            estado, motivo = 'Rechazada', 'categoría no permitida'
        elif imp >= reglas['justificante'] and s.get('justificante', '').lower() not in ('si', 'sí'):
            estado, motivo = 'Devuelta', 'falta justificante'
        elif imp <= reglas['auto']:
            estado, motivo = 'Aprobada', f'automática (≤ {euros(reglas["auto"])})'
        else:
            if not aprobador or aprobador == quien:  # separación de funciones
                aprobador = reglas['responsables']['suplente'] if reglas['responsables'].get('suplente') != quien else 'sin aprobador'
            d = ctx.excepcion(sid, f'pendiente de {aprobador}', f"{quien} · {cat} · {euros(imp)} · {s.get('concepto', '')}", aprobable=aprobador != 'sin aprobador',
                              importe=imp, concepto=s.get('concepto'), solicitante=quien)
            if d:
                nota = ctx.decisiones[sid].get('nota', '')
                estado, motivo = ('Aprobada' if d == 'aprobar' else 'Rechazada'), f'decisión de {aprobador}' + (f': {nota}' if nota else '')
            else:
                estado, motivo = 'Pendiente', f'espera a {aprobador}'
        firma = sha(json.dumps([s, estado, motivo], sort_keys=True))[:16]
        if estados.get(sid) != firma:
            encadenar(cadena, {'n': len(cadena) + 1, 'solicitud': sid, 'importe': imp, 'estado': estado, 'motivo': motivo, 'run': ctx.run_id})
            estados[sid] = firma; ctx.log('estado', f'{sid}: {estado} · {motivo}')
        filas.append([sid, quien, cat, euros(imp), s.get('concepto', ''), estado, motivo])
    cols = ['Id', 'Solicitante', 'Categoría', 'Importe', 'Concepto', 'Estado', 'Motivo']
    escribir_csv(ctx.salida / 'estado_solicitudes.csv', cols, filas)
    (ctx.salida / 'auditoria.jsonl').write_text(''.join(json.dumps(e, ensure_ascii=False) + '\n' for e in cadena), encoding='utf-8')
    return {'mensaje': 'Cadena de auditoría verificada: íntegra.',
            'cifras': [cifra(len(filas), 'solicitudes'), cifra(sum(1 for f in filas if f[5] == 'Aprobada'), 'aprobadas'), cifra(sum(1 for f in filas if f[5] == 'Pendiente'), 'pendientes de una persona'), cifra(len(cadena), 'apuntes de auditoría')],
            'tablas': [tabla('Solicitudes', cols, filas), tabla('Auditoría (últimos apuntes)', ['N.º', 'Solicitud', 'Estado', 'Hash'], [[e['n'], e['solicitud'], e['estado'], e['hash'][:16] + '…'] for e in cadena[-12:]])]}
