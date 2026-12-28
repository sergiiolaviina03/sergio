"""Demo 05 · Deduplicación de clientes: agrupa registros por NIF/email/teléfono/nombre sin borrar nada."""
import re
from difflib import SequenceMatcher
from comun.base import (EntradaInvalida, norm, nif_valido, email_valido, leer_csv, escribir_csv, libro_excel, tabla, cifra, sha)

META = {
    'slug': '05-duplicados', 'nombre': 'Limpieza de duplicados de clientes',
    'problema': 'El mismo cliente aparece tres veces con distintas grafías; se duplican envíos y se pierde el historial.',
    'que_hace': 'Normaliza nombres, teléfonos y NIF, puntúa parejas, une solo las seguras y propone las dudosas para decidir.',
    'entrada': 'clientes.csv con columnas id;nombre;nif;email;telefono;ciudad.',
    'extensiones': ['.csv'],
    'limitaciones': ['No modifica el fichero original: genera una propuesta y una tabla de correspondencias.',
                     'Similitud de cadenas, sin conocimiento externo: dos empresas con nombres casi iguales pueden requerir revisión.',
                     'Comparación por bloques pensada para miles, no millones, de registros.'],
}
UMBRAL_AUTO, UMBRAL_DUDA = 0.90, 0.70
MAX_PAREJAS = 50_000
SUFIJOS = r'\b(s\.?\s?l\.?\s?u?\.?|s\.?\s?a\.?|s\.?\s?c\.?|cb|sociedad limitada)(?=\W|$)'

def nombre_clave(n):
    return ' '.join(sorted(re.sub(r'[^a-z0-9ñ ]', ' ', re.sub(SUFIJOS, ' ', norm(n))).split()))

def tel(t):
    return re.sub(r'\D', '', t or '')[-9:]

def nif(t):
    return re.sub(r'[^A-Z0-9]', '', (t or '').upper())

def puntuar(a, b):
    """(puntuación 0-1, razones). NIF distintos y válidos impiden la unión automática."""
    razones, s = [], SequenceMatcher(None, nombre_clave(a['nombre']), nombre_clave(b['nombre'])).ratio()
    na, nb = nif(a.get('nif')), nif(b.get('nif'))
    if na and na == nb and nif_valido(na):
        return 0.99, ['mismo NIF']
    p = s * 0.6
    if s > 0.8: razones.append(f'nombre similar ({s:.0%})')
    ea, eb = (a.get('email') or '').lower(), (b.get('email') or '').lower()
    if ea and ea == eb: p += 0.3; razones.append('mismo email')
    if tel(a.get('telefono')) and tel(a.get('telefono')) == tel(b.get('telefono')): p += 0.25; razones.append('mismo teléfono')
    if a.get('ciudad') and norm(a['ciudad']) == norm(b.get('ciudad')): p += 0.08
    if na and nb and na != nb:
        p = min(p, UMBRAL_AUTO - 0.01); razones.append('NIF distintos')
    return min(p, 0.98), razones

def motor(ctx):
    filas = leer_csv(ctx.entrada / 'clientes.csv')
    if not filas or not {'id', 'nombre'} <= filas[0].keys():
        raise EntradaInvalida('clientes.csv necesita al menos las columnas id y nombre')
    regs, ids = [], set()
    for i, f in enumerate(filas, 2):
        if not f.get('id') or not f.get('nombre') or f['id'] in ids:
            ctx.excepcion(f'línea {i}', 'registro sin id o nombre, o id repetido', str(f)[:150], aprobable=False); continue
        ids.add(f['id']); regs.append(f)
        if f.get('email') and not email_valido(f['email']):
            ctx.log('calidad', f"{f['id']}: email no válido", 'AVISO')
    # bloqueo: solo se comparan registros que comparten algo
    bloques = {}
    for r in regs:
        claves = {('n', t[:4]) for t in nombre_clave(r['nombre']).split() if len(t) > 3}
        claves |= {('t', tel(r.get('telefono'))), ('e', (r.get('email') or '').lower()), ('f', nif(r.get('nif')))}
        for k in claves:
            if k[1]:
                bloques.setdefault(k, []).append(r['id'])
    por_id = {r['id']: r for r in regs}
    parejas = set()
    for g in bloques.values():
        if len(g) < 200:
            parejas.update(tuple(sorted((a, b))) for a in g for b in g if a < b)
        if len(parejas) > MAX_PAREJAS:
            raise EntradaInvalida(f'demasiadas parejas que comparar (máximo {MAX_PAREJAS}): divide el fichero')
    padre = {r['id']: r['id'] for r in regs}
    def raiz(x):
        while padre[x] != x:
            padre[x] = padre[padre[x]]; x = padre[x]
        return x
    uniones, dudas = [], []
    for a, b in sorted(parejas):
        p, raz = puntuar(por_id[a], por_id[b])
        if p >= UMBRAL_AUTO:
            unir = True; como = 'automática'
        elif p >= UMBRAL_DUDA:
            d = ctx.excepcion(f'{a}+{b}', '¿son el mismo cliente?', f"«{por_id[a]['nombre']}» y «{por_id[b]['nombre']}» · {p:.0%} · {', '.join(raz)}",
                              a=por_id[a], b=por_id[b])
            unir = d == 'aprobar'; como = 'aprobada por persona'
            if not d: dudas.append((a, b))
        else:
            continue
        if unir:
            padre[raiz(b)] = raiz(a); uniones.append([a, b, f'{p:.0%}', ', '.join(raz), como])
            ctx.log('union', f'{a} + {b} ({como})', puntuacion=round(p, 2))
    grupos = {}
    for r in regs:
        grupos.setdefault(raiz(r['id']), []).append(r)
    maestro, mapa = [], []
    for g in grupos.values():
        g.sort(key=lambda r: (-sum(1 for v in r.values() if v), r['id']))
        m = dict(g[0])
        for r in g[1:]:
            for k, v in r.items():
                if v and not m.get(k): m[k] = v
        maestro.append(m)
        mapa += [[r['id'], m['id'], r['nombre']] for r in g]
    cols = list(regs[0].keys()) if regs else ['id', 'nombre']
    maestro.sort(key=lambda r: r['id'])
    mf = [[r.get(c, '') for c in cols] for r in maestro]
    escribir_csv(ctx.salida / 'clientes_propuesta.csv', cols, mf)
    libro_excel(ctx.salida / 'deduplicacion.xlsx', [('Maestro propuesto', cols, mf), ('Correspondencias', ['id original', 'id maestro', 'nombre original'], sorted(mapa)),
                                                    ('Uniones', ['A', 'B', 'Puntuación', 'Razones', 'Cómo'], uniones)])
    return {'mensaje': f'{len(regs)} registros analizados; quedan {len(maestro)} clientes distintos. El original no se ha modificado.',
            'cifras': [cifra(len(regs), 'registros de entrada'), cifra(len(maestro), 'clientes distintos'), cifra(len(uniones), 'uniones'), cifra(len(dudas), 'parejas por decidir')],
            'tablas': [tabla('Uniones realizadas', ['A', 'B', 'Puntuación', 'Razones', 'Cómo'], uniones), tabla('Fichero maestro propuesto', cols, mf)]}
