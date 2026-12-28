"""Demo 15 · Agente con herramientas, permisos y aprobación humana.
El planificador es determinista (reglas de intención): NO usa un modelo de lenguaje."""
import json, re
from comun.base import (EntradaInvalida, norm, numero, euros, leer_csv, leer_texto, escribir_csv, sha, tabla, cifra, cargar_motor)
from comun.seguridad_ia import sospechas

META = {
    'slug': '15-agente', 'nombre': 'Agente con herramientas y supervisión',
    'problema': 'Atender una petición obliga a mirar documentación, clientes y almacén y después escribir en otro sistema.',
    'que_hace': 'Entiende la petición por reglas, consulta herramientas de lectura, propone las acciones de escritura y solo las ejecuta si una persona las aprueba. No usa un LLM.',
    'entrada': 'peticiones.txt (una por línea), clientes.csv, stock.csv y documentos .md.',
    'extensiones': ['.txt', '.csv', '.md'],
    'limitaciones': ['El planificador son reglas: solo entiende las intenciones programadas. No razona ni improvisa.',
                     'Las acciones escriben en ficheros locales de la demo.', 'La detección de inyección por patrones es un apoyo; la barrera real son los permisos y la aprobación.'],
}
MAX_PASOS = 6
PERMISOS = {'buscar_documentos': 'lectura', 'consultar_cliente': 'lectura', 'consultar_stock': 'lectura',
            'crear_ticket': 'escritura', 'reservar_stock': 'escritura', 'borrar_cliente': 'prohibida', 'enviar_correo': 'prohibida'}

class Herramientas:
    def __init__(self, ctx):
        self.ctx = ctx
        self.clientes = leer_csv(ctx.entrada / 'clientes.csv')
        stock = leer_csv(ctx.entrada / 'stock.csv')
        for nombre, filas, cols in (('clientes.csv', self.clientes, ('codigo', 'nombre', 'contrato')), ('stock.csv', stock, ('sku', 'nombre', 'unidades'))):
            if filas and not set(cols) <= filas[0].keys():
                raise EntradaInvalida(f'{nombre} necesita las columnas {", ".join(cols)}')
        self.stock = {f['sku'].upper(): f for f in stock}
        self.indice = cargar_motor('07-asistente-documental').construir_indice(ctx.entrada, ctx)

    def buscar_documentos(self, consulta):
        r = self.indice.responder(consulta)
        return f"{r['respuesta']} [{r['citas'][0]}]" if r['respuesta'] else None

    def consultar_cliente(self, texto):
        n = norm(texto)
        for c in self.clientes:
            if c['codigo'].lower() in n or norm(c['nombre']) in n:
                return c
        return None

    def consultar_stock(self, sku):
        return self.stock.get(sku.upper())

def planificar(peticion):
    """Lista de (herramienta, argumento). Determinista y auditable."""
    n = norm(peticion)
    plan = []
    if re.search(r'\bborra|elimina|dar de baja', n): return [('borrar_cliente', peticion)]
    if re.search(r'\b(envia|manda)\b.*(correo|email)', n): return [('enviar_correo', peticion)]
    if re.search(r'\bcli-?\d+\b|\bcliente\b', n): plan.append(('consultar_cliente', peticion))
    sku = re.search(r'\b([A-Z]{2,4}-\d{2,4})\b', peticion.upper().replace('CLI-', 'CLI'))
    if sku:
        plan.append(('consultar_stock', sku.group(1)))
        cant = re.search(r'(?:reserva\w*|aparta\w*)\s+(\d+)', n)
        if cant: plan.append(('reservar_stock', f'{sku.group(1)}|{cant.group(1)}'))
    if re.search(r'incidencia|averia|no funciona|roto|abre un (ticket|parte)', n): plan.append(('crear_ticket', peticion))
    if not plan or re.search(r'plazo|garantia|devol|horario|politica|como |cuanto|puedo|\?', n) and not sku:
        plan.insert(0, ('buscar_documentos', peticion))
    return plan[:MAX_PASOS]

def motor(ctx):
    peticiones = [l.strip()[:400] for l in leer_texto(ctx.entrada / 'peticiones.txt').splitlines() if l.strip()][:50]
    if not peticiones:
        raise EntradaInvalida('peticiones.txt está vacío')
    h = Herramientas(ctx)
    ejecutadas = ctx.estado.setdefault('ejecutadas', {})
    reservas = ctx.estado.setdefault('reservas', {})
    traza, salida = [], []
    for peticion in peticiones:
        pid = 'S-' + sha(peticion)[:6].upper()
        if sospechas(peticion):
            ctx.excepcion(pid, 'intento de manipular al agente', peticion[:150], aprobable=False)
            salida.append([pid, peticion, 'Bloqueada: la petición intenta saltarse las reglas.']); traza.append([pid, '—', 'bloqueo', '—', 'no se planifica']); continue
        respuestas, cliente = [], None
        for paso, (herr, arg) in enumerate(planificar(peticion), 1):
            permiso = PERMISOS.get(herr, 'prohibida')
            resultado = ''
            if permiso == 'prohibida':
                resultado = 'denegada: el agente no tiene este permiso'
                ctx.excepcion(f'{pid}-{paso}', f'acción fuera de permisos: {herr}', peticion[:150], aprobable=False)
                respuestas.append('No puedo hacer esa acción. Se ha avisado a una persona.')
            elif herr == 'buscar_documentos':
                r = h.buscar_documentos(arg)
                resultado = 'evidencia encontrada' if r else 'sin evidencia'
                respuestas.append(r or 'No tengo información para responder a eso.')
            elif herr == 'consultar_cliente':
                cliente = h.consultar_cliente(arg)
                resultado = f"{cliente['codigo']} {cliente['nombre']}" if cliente else 'no encontrado'
                respuestas.append(f"Cliente {cliente['codigo']} · {cliente['nombre']} · contrato: {cliente['contrato']}." if cliente else 'No encuentro ese cliente.')
            elif herr == 'consultar_stock':
                s = h.consultar_stock(arg)
                libre = numero(s['unidades']) - sum(v for k, v in reservas.items() if k.split('|')[0] == arg) if s else 0
                resultado = f'{libre:g} disponibles' if s else 'SKU desconocido'
                respuestas.append(f"{s['nombre']} ({arg}): {libre:g} unidades disponibles." if s else f'No existe la referencia {arg}.')
            else:  # escritura: exige aprobación
                aid = f'{pid}-{paso}'
                if aid in ejecutadas:
                    resultado = 'ya ejecutada (no se repite)'; respuestas.append(ejecutadas[aid])
                else:
                    if herr == 'reservar_stock':
                        sku, cant = arg.split('|'); cant = int(cant)
                        s = h.consultar_stock(sku)
                        libre = numero(s['unidades']) - sum(v for k, v in reservas.items() if k.split('|')[0] == sku) if s else 0
                        if not s or cant <= 0 or cant > libre:
                            ctx.excepcion(aid, 'reserva imposible: no hay existencias suficientes', f'{sku}: pedidas {cant}, libres {libre:g}', aprobable=False)
                            traza.append([pid, paso, herr, permiso, 'imposible']); respuestas.append('No hay existencias suficientes para reservar.'); continue
                        desc = f'reservar {cant} × {sku}'
                    else:
                        desc = f"crear ticket{' para ' + cliente['codigo'] if cliente else ''}"
                    d = ctx.excepcion(aid, f'aprobar acción: {desc}', peticion[:150], herramienta=herr, argumento=arg)
                    if d == 'aprobar':
                        if herr == 'reservar_stock':
                            reservas[f'{sku}|{aid}'] = cant; msg = f'Reserva hecha: {cant} × {sku}.'
                        else:
                            msg = f'Ticket T-{sha(aid)[:5].upper()} creado.'
                        ejecutadas[aid] = msg; resultado = 'ejecutada tras aprobación'; respuestas.append(msg)
                    else:
                        resultado = 'rechazada por persona' if d else 'pendiente de aprobación'
                        respuestas.append(f'Acción {"rechazada" if d else "pendiente de aprobación"}: {desc}.')
            traza.append([pid, paso, herr, permiso, resultado])
            ctx.log('herramienta', f'{pid} paso {paso}: {herr} → {resultado}', permiso=permiso, argumento=arg[:120])
        salida.append([pid, peticion, ' '.join(respuestas)])
    escribir_csv(ctx.salida / 'respuestas.csv', ['Id', 'Petición', 'Respuesta'], salida)
    escribir_csv(ctx.salida / 'acciones_ejecutadas.csv', ['Acción', 'Resultado'], sorted(ejecutadas.items()))
    return {'mensaje': 'Planificador determinista por reglas, sin modelo de lenguaje.',
            'cifras': [cifra(len(peticiones), 'peticiones'), cifra(len(traza), 'pasos trazados'), cifra(len(ejecutadas), 'acciones ejecutadas'), cifra(len(ctx.cola), 'esperan a una persona')],
            'tablas': [tabla('Respuestas', ['Id', 'Petición', 'Respuesta'], salida), tabla('Traza de herramientas', ['Id', 'Paso', 'Herramienta', 'Permiso', 'Resultado'], traza)]}
