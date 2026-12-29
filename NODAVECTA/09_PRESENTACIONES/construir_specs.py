#!/usr/bin/env python3
"""Genera las especificaciones JSON de fuentes/ a partir de las fuentes de verdad.
Uso: python3 09_PRESENTACIONES/construir_specs.py  (después: recortar.py y deckgen.py)"""
import json, statistics
from pathlib import Path
AQUI = Path(__file__).resolve().parent
R = AQUI.parent
F = AQUI/'fuentes'
load = lambda p: json.loads((R/p).read_text(encoding='utf-8'))
CAT = {a['id']: a for a in load('05_CATALOGO_AUTOMATIZACIONES/datos/catalogo.json')['automatizaciones']}
SEC = {s['slug']: s for s in load('05_CATALOGO_AUTOMATIZACIONES/datos/sectores.json')['sectores']}
DEM = {d['slug']: d for d in load('06_LABORATORIO/resumen.json')['demos']}
NEG = load('_sistema/datos/negocio.json')
import sys; sys.path.insert(0, str(AQUI))
from sectores_visual import VISUAL

def num(v): return f'{v:,.0f}'.replace(',', '.') if float(v).is_integer() else f'{v:.1f}'.replace('.', ',')
def eur(v): return f'{v:,.0f} €'.replace(',', '.')

# ---------- constructores de diapositivas (cada una con sus notas) ----------
def S(tipo, notas, **kw): return dict(tipo=tipo, notas=notas, **kw)
def portada(k, t, sub, n): return S('portada', n, kicker=k, titulo=t, sub=sub)
def frase(k, t, sub, n): return S('frase', n, kicker=k, titulo=t, sub=sub)
def puntos(k, t, ps, n): return S('puntos', n, kicker=k, titulo=t, puntos=[{'t': a, 'd': b} for a, b in ps])
def flujo(k, t, pasos, pie, n): return S('flujo', n, kicker=k, titulo=t, pasos=[{'tipo': a, 'texto': b} for a, b in pasos], pie=pie)
def ad(k, t, a, d, pie, n): return S('antes_despues', n, kicker=k, titulo=t, antes=a, despues=d, pie=pie)
def cifras(k, t, cs, pie, n): return S('cifras', n, kicker=k, titulo=t, cifras=[{'n': a, 't': b} for a, b in cs], pie=pie)
def tabla(k, t, filas, pie, n): return S('tabla', n, kicker=k, titulo=t, filas=filas, pie=pie)
def img(k, t, f, ps, pie, n): return S('imagen', n, kicker=k, titulo=t, imagen=f'../img/{f}.png', puntos=ps, pie=pie)
def matriz(k, t, ex, ey, items, pie, n): return S('matriz', n, kicker=k, titulo=t, eje_x=ex, eje_y=ey, items=[{'t': a, 'x': x, 'y': y} for a, x, y in items], pie=pie)
def cierre(t, sub, pasos, n): return S('cierre', n, titulo=t, sub=sub, pasos=pasos)

def guardar(nombre, titulo, slides):
    (F/f'{nombre}.json').write_text(json.dumps({'titulo': titulo, 'slides': slides}, ensure_ascii=False, indent=1), encoding='utf-8')

PIE_DEMO = 'Captura real (recortada) con datos ficticios.'
HIP = 'Hipótesis propias, no datos de clientes. Se miden antes de presupuestar. Precios sin IVA.'
MEDIANA = 'En el catálogo, la recuperación mediana estimada ronda los 14 meses.'

def precios(n='Dar el rango sin rodeos y callar. Todo precio es orientativo y sin IVA; no se cierra cifra sin ver el proceso y sus excepciones.'):
    return tabla('Cómo se empieza', 'Precios visibles, en escalones',
        [['Paso', 'Precio (sin IVA)', 'Qué te llevas'],
         ['Conversación, 20 min', 'Sin coste', 'Saber si tiene sentido seguir'],
         ['Diagnóstico NODA', '550 €', 'Hasta 5 procesos puntuados y hoja de ruta'],
         ['Auditoría', 'desde 1.700 €', 'Mapas, tiempos medidos y escenarios'],
         ['Piloto', 'desde 1.900 €', '1 flujo probado, manual y formación'],
         ['Proyecto', 'desde 5.200 €', 'Varios flujos, pruebas, alertas y reversión'],
         ['Mantenimiento', '120 a 590 €/mes', 'Opcional. Revisión y ajustes']],
        'Licencias y consumos de terceros, aparte. El 50 % del diagnóstico se descuenta si hay piloto en 60 días.', n)

METODO = tabla('Método VECTA', 'Cinco etapas y una decisión al final de cada una',
    [['Etapa', 'Qué entregamos', 'Qué decides']] + [[f"{e['letra']} · {e['nombre']}", e['entregable'], e['decision']] for e in NEG['metodo']['etapas']],
    'En cada puerta se puede parar. Nada pasa a datos reales sin aceptación por escrito.',
    'Recorrer las filas en un minuto. Cada etapa termina en una decisión del cliente y «no automatizar» es una salida válida.')

CIERRE_STD = ['20 minutos sin coste: nos cuentas una tarea que pese', 'Medimos dos semanas con una hoja sencilla', 'Diagnóstico NODA (550 €) o ficha de proceso', 'Piloto acotado, con criterio de aceptación']
NOTA_CIERRE = 'Pedir un solo compromiso: fecha para la conversación o la medición. Enviar el resumen por escrito el mismo día.'

# ---------- presentaciones generales ----------
def generales():
    med = len(CAT)
    guardar('01-corporativa-general', 'Nodavecta · Presentación corporativa', [
        portada('Presentación corporativa', 'Procesos que avanzan. Decisiones que siguen siendo tuyas.', 'Automatización, integración e IA aplicada para pymes en España.',
                'Presentarse en 30 segundos y preguntar: «¿qué tarea te ha molestado esta semana?». La respuesta orienta el resto.'),
        frase('El problema', 'Alguien de tu equipo copia datos de un sitio a otro. Cada día.', 'Y cuando se equivoca, se descubre tarde.',
              'Pausa. Pedir un ejemplo propio. No enseñar nada más hasta que lo den.'),
        puntos('Qué hacemos', 'Cuatro trabajos, un mismo criterio', [
            ('Automatizar tareas', 'Documentos, correo, avisos, informes y traspasos entre programas.'),
            ('Integrar sistemas', 'Que el dato se escriba una vez y llegue donde hace falta.'),
            ('IA con supervisión', 'Solo donde las reglas no bastan, con fuente citada y revisión humana.'),
            ('Mejorar el proceso', 'Antes de automatizar, quitar pasos que sobran.')],
            'No recitar el catálogo. Elegir la columna que responde al ejemplo que acaban de dar.'),
        ad('Antes y después', 'La misma tarea, con y sin flujo',
           ['Se teclea cada documento', 'El error aparece en el cierre', 'Depende de que alguien se acuerde', 'Nadie sabe quién aprobó qué'],
           ['Se lee, se valida y se propone', 'El descuadre se para en la entrada', 'Cada caso tiene plazo y responsable', 'Cada decisión queda registrada'],
           'La columna derecha describe cómo se diseña un flujo, no resultados obtenidos con clientes.',
           'Señalar la línea que más se parezca a su caso y preguntar cuántas veces pasó el mes pasado.'),
        METODO,
        puntos('Índice NODA', 'Priorizamos con una nota que puedes rehacer', [
            ('Cuánto pesa hoy', 'Frecuencia, tiempo por ejecución, volumen y errores.'),
            ('Cuánto se puede', 'Estabilidad del proceso y disponibilidad de los datos.'),
            ('Cuánto devuelve', 'Retorno económico, calculado con tus cifras.'),
            ('Cuánto cuesta fallar', 'Complejidad y riesgo restan. Riesgo 5 o sin datos: veto.')],
            'Explicar las bandas: 70 o más, candidato a piloto; 50 a 69, con condiciones; menos de 50, todavía no. La fórmula es la misma en la web y en la hoja de cálculo.'),
        matriz('Ejemplo ilustrativo', 'Qué se hace primero', 'Facilidad', 'Valor',
           [('Registro de facturas', .55, .78), ('Aviso de vencimientos', .80, .62), ('Triaje de correo', .45, .55), ('Agente de expedientes', .10, .70), ('Informe mensual', .68, .40)],
           'EJEMPLO FICTICIO de priorización; las posiciones reales salen de puntuar tus procesos.',
           'Empezar por arriba a la derecha. El agente está arriba pero lejos: se deja para después de tener datos ordenados.'),
        img('Demo ejecutable', 'Lo enseñamos funcionando, no en diapositivas', '01-facturas-res',
            ['9 PDF leídos: 4 registrados y 5 a revisión', 'El descuadre y el NIF erróneo no entran solos'], PIE_DEMO,
            'Si hay ordenador, pasar a la demo real (python3 app.py). Si no, contar la fila del descuadre: base más IVA no cuadra con el total.'),
        img('La frontera', 'Lo dudoso lo decide una persona', '01-facturas-exc', ['Cada excepción con su motivo', 'Aprobar o rechazar, y queda escrito'], PIE_DEMO,
            'Preguntar: «¿qué caso tuyo rompería esto?». Anotarlo como excepción; es material para la propuesta.'),
        precios(),
        cifras('Dónde estamos', 'Empezamos ahora: esto es lo que puedes comprobar',
            [(str(med), 'automatizaciones descritas en el catálogo, con sus excepciones'), ('15', 'demos ejecutables en local, con datos ficticios'),
             ('25', 'sectores analizados')],
            'Nodavecta está en fase de lanzamiento: todavía no hay clientes y no enseñamos casos que no existen. Las demos prueban el método, no resultados en tu negocio: para eso está el piloto.',
            'Decirlo sin disculparse. La garantía es el piloto acotado con aceptación por escrito, no un logo ajeno.'),
        puntos('Compromisos', 'Lo que puedes exigirnos', [
            ('Cuentas a tu nombre', 'Flujos, credenciales y datos son tuyos. Plan de salida documentado.'),
            ('Datos mínimos', 'Encargo de tratamiento y lista de proveedores antes de tocar datos reales.'),
            ('Sin cifras mágicas', 'No garantizamos ahorros. Medimos antes y después.'),
            ('Un «no» a tiempo', 'Si no compensa, lo decimos y explicamos por qué.')],
            'Enlazar con la objeción de dependencia del proveedor: documentación, exportación y reversión.'),
        cierre('Empecemos por una tarea', 'Una sola, la que más pese.', CIERRE_STD, NOTA_CIERRE),
    ])

    guardar('02-comercial-breve', 'Nodavecta · Presentación comercial breve', [
        portada('En 10 minutos', 'Menos teclear. Más decidir.', 'Automatización para pymes, con las excepciones a la vista.', 'Para reuniones cortas o ferias. Pregunta inicial: «¿qué copias a mano?».'),
        frase('La idea', 'Lo repetido lo hace el flujo. Lo dudoso lo decides tú.', 'Azul: fluye solo. Naranja: decide una persona.', 'Explicar el código de color: aparecerá en todos los diagramas.'),
        flujo('Cómo funciona', 'Un flujo típico de entrada de documentos',
              [('inicio', 'Llega un documento'), ('paso', 'Se leen los datos'), ('ok', 'Se comprueban cuadres y duplicados'), ('humano', 'Revisas solo lo dudoso'), ('fin', 'Registro y archivo')],
              'Nada se contabiliza en firme sin aceptación.', 'Contarlo con el documento que ellos manejan: factura, pedido, parte o solicitud.'),
        img('Demo real', 'Así se ve el resultado', '01-facturas-res', ['4 facturas registradas', '5 apartadas con su motivo'], PIE_DEMO, 'Detenerse en la factura duplicada: es el ejemplo que todo el mundo reconoce.'),
        ad('Qué cambia', 'En la práctica', ['Teclear y buscar', 'Perseguir a quien falta', 'Descubrir errores tarde'], ['Revisar excepciones', 'Ver pendientes con responsable', 'Parar el error al entrar'],
           'Descripción del diseño, no resultados de clientes. ' + MEDIANA, 'Ser claro con el plazo: se gana antes control que dinero.'),
        precios(),
        cierre('¿Hablamos 20 minutos?', 'Sin coste y sin compromiso.', CIERRE_STD[:3], NOTA_CIERRE),
    ])

    guardar('03-primera-reunion', 'Nodavecta · Primera reunión', [
        portada('Primera reunión', 'Antes de proponer nada, escuchar', '90 minutos para entender cómo trabajas.', 'Pedir permiso para tomar notas. No grabar sin informar y acordarlo.'),
        tabla('Agenda', 'Cómo usamos los 90 minutos', [['Minutos', 'Qué hacemos', 'Qué aportas'], ['5', 'Objetivo y agenda', 'Permiso para tomar notas'], ['20', 'Tu negocio', 'Cómo entra un pedido o expediente'],
              ['45', 'Hasta 5 procesos', 'Quien hace la tarea, con datos tapados'], ['10', 'Puntuar en voz alta', 'Frecuencia, errores, estabilidad'], ['10', 'Siguientes pasos', 'Material y fecha de devolución']],
              'Nunca pedimos contraseñas en la reunión ni por correo.', 'Acordar la agenda y los tiempos. Si solo hay 45 minutos, mirar dos procesos, no cinco por encima.'),
        puntos('Preguntas', 'Enséñanos el último caso real', [('Qué la dispara', '¿Cómo empieza la tarea y cómo sabes que ha terminado?'), ('Quién la hace', '¿Qué pasa cuando esa persona no está?'),
              ('Qué sobra', '¿Qué pasos existen solo «por si acaso»?'), ('Qué no delegar', '¿Qué decisión nunca dejarías a un programa?')],
              'Callar y dejar que lo enseñen. No proponer soluciones todavía.'),
        puntos('Números', 'Sin medida no hay cálculo', [('Volumen', '¿Cuántas veces ocurrió el mes pasado? ¿Hay meses punta?'), ('Tiempo', 'Minutos de un caso normal y de uno complicado.'),
              ('Errores', 'El último error y cuánto costó arreglarlo.'), ('Excepciones', 'De cada 10 casos, ¿cuántos se salen de lo normal?')],
              'Si son impresiones, anotarlo como hipótesis y proponer medir dos semanas antes de calcular ningún retorno.'),
        puntos('Sistemas y datos', 'Lo que decide la viabilidad', [('Programas', '¿Cuáles intervienen y quién los administra?'), ('Acceso', '¿Exportación o API? ¿Qué plan tienes contratado?'),
              ('Datos personales', '¿Los hay de salud, menores o financieros?'), ('Decisión', '¿Quién decide, con qué presupuesto y para cuándo?')],
              'Si hay datos sensibles, decir ya que hará falta análisis previo de protección de datos.'),
        tabla('Intercambio', 'Lo que pedimos y lo que te dejamos', [['Nos das', 'Te dejamos'], ['90 minutos con quien hace la tarea', 'Resumen escrito el mismo día'], ['3 a 5 ejemplos con datos tapados', 'Procesos puntuados con Índice NODA'],
              ['Un responsable que decida', 'Recomendación, incluso si es «no»'], ['Medir dos semanas si no hay datos', 'Fecha concreta de devolución']],
              'El informe de diagnóstico se entrega en 5 días laborables tras la sesión.', 'Cerrar fechas en la misma reunión.'),
        tabla('Después', 'Dos rutas posibles', [['Ruta', 'Para quién', 'Pasos']] + [[x['nombre'].split(' · ')[1], x['para'], ' → '.join(x['pasos'])] for x in NEG['metodo']['rutas']],
              'En las dos, cada paso se decide antes de dar el siguiente.', 'Preguntar en cuál se reconocen.'),
        cierre('Manos a la obra', 'Empezamos por tu último caso real.', ['Resumen por escrito hoy', 'Nos envías ejemplos con datos tapados', 'Sesión de devolución de 45 minutos'], NOTA_CIERRE),
    ])

    guardar('04-auditoria-procesos', 'Nodavecta · Auditoría de procesos', [
        portada('Auditoría de procesos', 'Saber dónde se va el tiempo antes de gastar', 'Hasta 3 departamentos y 15 procesos. Desde 1.700 €.', 'Para quien no sabe por dónde empezar o sospecha que el problema es el proceso.'),
        frase('Por qué', 'Automatizar un proceso malo solo lo estropea más deprisa.', 'Primero se observa, después se simplifica y al final se automatiza.', 'Usar un ejemplo suyo: un paso que existe «porque siempre se ha hecho».'),
        tabla('Cómo la hacemos', 'De la observación a un plan', [['Paso', 'Qué pasa', 'Qué queda'], ['1 · Alcance', 'Acordamos departamentos y procesos', 'Lista y responsables'], ['2 · Observación', 'Medimos la tarea, no a las personas', 'Tiempos y volúmenes'],
              ['3 · Mapas', 'Cómo se hace y cómo se propone', 'Mapa actual y propuesto'], ['4 · Puntuación', 'Índice NODA por proceso', 'Orden de prioridad'], ['5 · Devolución', 'Decides tú', 'Plan de implantación']],
              'Antes de observar se informa al equipo de para qué es.', 'Aclarar que no es un control de rendimiento.'),
        puntos('Entregables', 'Lo que queda en tu mano', [('Mapas', 'Cómo se trabaja hoy y cómo se propone, con excepciones.'), ('Línea base', 'Tiempos y volúmenes medidos, no supuestos.'),
              ('Análisis económico', 'Escenarios prudente, medio y favorable.'), ('Plan', 'Orden, coste orientativo, riesgos y qué no tocar.')], 'El plan sirve aunque se ejecute con otro proveedor.'),
        tabla('Qué elegir', 'Diagnóstico o auditoría', [['', 'Diagnóstico NODA', 'Auditoría'], ['Precio', '550 €', 'desde 1.700 €'], ['Alcance', 'Hasta 5 procesos', '3 departamentos, 15 procesos'],
              ['Tiempos', 'Declarados', 'Observados y medidos'], ['Economía', 'Orientativa', 'Por escenarios'], ['Incluye desarrollo', 'No', 'No']],
              'El 50 % del diagnóstico se descuenta si se contrata un piloto en 60 días.', 'Si dudan, empezar por el diagnóstico.'),
        matriz('EJEMPLO FICTICIO', 'El resultado cabe en una hoja', 'Facilidad', 'Valor',
               [('Cuadre de caja', .75, .55), ('Pedidos por correo', .42, .82), ('Vacaciones', .80, .28), ('Planificación rutas', .12, .60), ('Cobros pendientes', .62, .74)],
               'Posiciones inventadas para ilustrar el formato del entregable.', 'Explicar los cuadrantes: hacer ya, preparar, si sobra tiempo, descartar.'),
        cifras('EJEMPLO DE CÁLCULO', 'Una tarea, en números que se pueden discutir', [('200', 'casos al mes (hipótesis)'), ('6→2', 'minutos por caso'), ('13 h', 'al mes liberables'), ('293 €', 'al mes a 22 €/h, antes de costes')],
               'Ejemplo ficticio. A eso hay que restar licencias y mantenimiento. Con piloto de 1.900 € y 120 €/mes de cuidado: unos 11 meses, sin contar licencias. ' + MEDIANA,
               'Enseñar la resta: 293 menos 120 son 173 al mes. No esconderla.'),
        tabla('Límites', 'Lo que la auditoría no hace', [['No incluido'], ['Desarrollo de automatizaciones'], ['Licencias de terceros'], ['Certificación legal ni auditoría de cumplimiento'], ['Evaluación individual de personas'], ['Cifras de ahorro garantizadas']],
              'Los límites se escriben en la propuesta.', 'Decirlo antes de que lo supongan incluido.'),
        cierre('Medir antes de construir', 'Una decisión con datos propios.', ['Conversación de 20 minutos', 'Acordar departamentos y procesos', 'Calendario de observación', 'Informe y devolución'], NOTA_CIERRE),
    ])

    guardar('05-inteligencia-artificial', 'Nodavecta · IA aplicada', [
        portada('Inteligencia artificial aplicada', 'IA donde aporta. Reglas donde bastan.', 'Con fuentes citadas, permisos acotados y una persona al final.', 'Preguntar qué esperan de la IA y qué les preocupa.'),
        frase('Criterio', 'Si una regla lo resuelve, no hace falta un modelo de lenguaje.', 'Es más barato, predecible y fácil de probar.', 'Desactivar la expectativa de «una IA que lo haga todo».'),
        tabla('Elegir herramienta', 'Regla, modelo o persona', [['Tarea', 'Se resuelve con', 'Por qué'], ['Cuadrar una factura', 'Reglas', 'La aritmética no se opina'], ['Leer un formato libre', 'Modelo y validación', 'Varía cada vez'],
              ['Responder con un manual', 'Búsqueda con citas', 'Hay que ver la fuente'], ['Aceptar una reclamación', 'Persona', 'Tiene consecuencias'], ['Filtrar candidatos', 'No lo proponemos', 'Alto riesgo en el Reglamento de IA']],
              'La clasificación legal de cada caso se revisa con asesoramiento jurídico.', 'Pedir que coloquen una tarea suya en una fila.'),
        flujo('Patrón seguro', 'Cómo entra un modelo en un flujo', [('inicio', 'Documento o pregunta'), ('paso', 'El modelo propone'), ('ok', 'Reglas comprueban'), ('humano', 'Persona revisa lo dudoso'), ('fin', 'Acción registrada')],
              'El modelo no escribe directamente en tus sistemas.', 'La idea clave: propone, no decide.'),
        img('Demo sin modelo de lenguaje', 'Responder citando, o callarse', '07-asistente-documental-exc', ['Se abstiene si no hay evidencia', 'Excluye un documento con instrucciones ocultas'],
              PIE_DEMO + ' La demo busca por texto (BM25): no usa un LLM.', 'Ser explícito: esta demo no es IA generativa; enseña el comportamiento que exigiremos cuando la haya.'),
        puntos('Riesgos', 'Lo que puede salir mal y cómo se acota', [('Inventar', 'Citas obligatorias y abstención si no hay evidencia.'), ('Manipulación', 'El contenido de documentos se trata como dato, no como orden.'),
              ('Fuga de datos', 'Mínimos datos, proveedor y ubicación conocidos, sin entrenar con ellos.'), ('Coste y deriva', 'Banco de preguntas de prueba y límite de consumo (IAA-10).')],
              'Reconocer que la detección de inyecciones no es infalible: la barrera real son los permisos.'),
        tabla('Del catálogo', 'Cinco usos candidatos', [['Uso', 'Quién decide'], ['Asistente sobre documentación interna', 'El responsable de cada documento'], ['Clasificar documentos en lote', 'Revisión de los dudosos'],
              ['Sugerir cuenta contable', 'El contable'], ['Revisar contratos contra una lista', 'El profesional'], ['Leer formularios manuscritos', 'Revisión de baja confianza']],
              'Ninguno se ofrece sin pruebas con ejemplos tuyos.', 'Preguntar cuál tiene ejemplos disponibles para probar.'),
        puntos('Antes de empezar', 'Cuatro condiciones', [('Ejemplos reales', 'Muestra representativa, con casos difíciles y datos tapados.'), ('Criterio de acierto', 'Qué es correcto y cuánto error es aceptable.'),
              ('Responsable', 'Alguien que revise y pueda apagarlo.'), ('Datos en regla', 'Base jurídica, encargo y, si procede, evaluación de impacto.')], 'Si falta alguna, se prepara primero.'),
        cierre('Probar en pequeño', 'Un caso, un banco de pruebas y un responsable.', CIERRE_STD, NOTA_CIERRE),
    ])

    def tabla_cat(ids, nota):
        filas = [['Automatización', 'Problema que ataca', 'Decide una persona']]
        filas += [[CAT[i]['nombre'], CAT[i]['problema'], CAT[i]['humano']] for i in ids]
        return tabla('Del catálogo', 'Candidatas para empezar', filas, 'El orden sale de puntuar tus procesos, no de esta lista.', nota)

    guardar('06-automatizacion-administrativa', 'Nodavecta · Automatización administrativa', [
        portada('Administración', 'La oficina sin papeles perdidos', 'Archivo, vencimientos, formularios y aprobaciones.', 'Público: gerencia y responsable de administración.'),
        ad('Antes y después', 'El día de administración', ['Ficheros «scan_0032.pdf» sin orden', 'Contratos que se renuevan solos', 'Formularios con NIF erróneos', 'Autorizaciones de palabra'],
           ['Copia archivada con nombre claro', 'Aviso antes de cada vencimiento', 'Validación al entrar', 'Aprobación registrada'], 'Los originales no se borran ni se mueven en la demo.', 'Preguntar cuál de las cuatro les ha costado dinero.'),
        flujo('Flujo tipo', 'Del fichero suelto al aviso', [('inicio', 'Documento entra'), ('paso', 'Clasificar por reglas'), ('paso', 'Copiar y renombrar'), ('humano', 'Revisar lo no identificado'), ('fin', 'Aviso de vencimiento')],
              'Lo que no encaja en ningún tipo no se fuerza: va a revisión.', 'Destacar que no se inventa la clasificación.'),
        img('Demo 10', 'Archivo y vencimientos', '10-tareas-admin-res', ['Nombre nuevo con fecha, tipo y entidad', 'Lo que no se identifica va a revisión'], PIE_DEMO + ' 8 documentos, 5 archivados, 3 vencidos o por vencer, 2 a revisión. No hay OCR.', 'Enseñar cómo «contrato FINAL bueno.txt» acaba con fecha, tipo y entidad.'),
        img('Demo 11', 'Formularios validados', '11-formularios-res', ['2 altas válidas de 10 envíos', 'Robots, repetidos y sin consentimiento, fuera'], PIE_DEMO + ' Comprueba el formato de NIF, no que exista.', 'El texto de consentimiento debe revisarlo un jurista.'),
        img('Demo 14', 'Quién aprobó qué', '14-aprobaciones-res', ['Automático solo hasta 50 €', 'El resto espera a su responsable'], PIE_DEMO + ' Sin autenticación en la demo.', 'En producción la identidad viene del inicio de sesión. El registro detecta cambios, no los impide.'),
        tabla_cat(['ADM-17', 'ADM-12', 'ADM-06'], 'Elegir con ellos cuál de las tres se parece más a su problema.'),
        precios(),
        cierre('Un viernes sin buscar papeles', 'Empezamos por una carpeta.', CIERRE_STD, NOTA_CIERRE),
    ])

    guardar('07-automatizacion-financiera', 'Nodavecta · Automatización financiera', [
        portada('Finanzas', 'Cerrar el mes sin sorpresas', 'Facturas, bancos, cobros e informe de dirección.', 'Público: gerencia y contabilidad. No sustituimos a la asesoría.'),
        ad('Antes y después', 'El cierre', ['Facturas tecleadas una a una', 'Extracto punteado a mano', 'Cobros vencidos sin seguimiento', 'El informe llega tarde'],
           ['Datos leídos y comprobados', 'Lo seguro casa; lo dudoso se decide', 'Pendientes con fecha', 'Indicadores y alertas generados'], 'Nada se paga ni se contabiliza en firme de forma automática.', 'Fijar esta frontera antes de seguir.'),
        flujo('Facturas', 'De PDF a registro', [('inicio', 'Factura en PDF'), ('paso', 'Extraer campos'), ('ok', 'Cuadres, NIF y duplicados'), ('humano', 'Revisar lo dudoso'), ('fin', 'Registro exportable')],
              'La demo lee PDF con texto; los escaneados van a revisión.', 'Preguntar qué porcentaje les llega en foto: cambia el diseño.'),
        img('Demo 01', 'Nueve facturas, cinco dudas', '01-facturas-res', ['4 registradas, 990,55 €', '5 a revisión con motivo'], PIE_DEMO, 'Leer el descuadre en voz alta: 430,76 frente a 440,00.'),
        img('Demo 09', 'Conciliación bancaria', '09-conciliacion-res', ['4 de 8 cobros casados', 'Cobro agrupado: dos facturas'], PIE_DEMO + ' Parte de un CSV; no hay conexión bancaria.', 'Método visible en cada fila: referencia, importe y nombre.'),
        img('Demo 09', 'Lo que no casa solo', '09-conciliacion-exc', ['Comisión, parcial y sin referencia', 'Propuesta, no decisión'], PIE_DEMO, 'Es la parte que más tranquiliza a contabilidad.'),
        img('Demo 12', 'Informe mensual', '12-informe-direccion-res', ['Ventas, incidencias y cobros', 'Alertas por umbral'], PIE_DEMO + ' Las alertas señalan; no explican causas.', 'Los indicadores y umbrales se acuerdan con el cliente.'),
        tabla_cat(['ADM-03', 'ADM-04', 'ADM-10'], 'La previsión de tesorería requiere datos ordenados: suele ir después.'),
        puntos('Control', 'Cuatro reglas en todo flujo de dinero', [('Sin pagos solos', 'Toda orden de pago la autoriza una persona.'), ('Cambio de cuenta', 'Se verifica por otro canal: es un fraude habitual.'),
              ('Trazabilidad', 'Quién validó, cuándo y con qué datos.'), ('Reversión', 'Se puede volver al proceso manual.')], 'Recordar la demo de correo: el cambio de cuenta urgente va a revisión humana.'),
        cierre('Menos cierre, más análisis', 'Empezamos por las facturas o el banco.', CIERRE_STD, NOTA_CIERRE),
    ])

    guardar('08-automatizacion-comercial', 'Nodavecta · Automatización comercial', [
        portada('Ventas', 'Ningún interesado sin siguiente paso', 'Contactos, presupuestos y seguimiento.', 'Público: propietario y comercial.'),
        ad('Antes y después', 'El recorrido de un contacto', ['Apuntado en tres sitios', 'Nadie llama a tiempo', 'El presupuesto tarda días', 'No se sabe qué está pendiente'],
           ['Un contacto, sin duplicados', 'Tarea con fecha y responsable', 'Borrador de presupuesto desde tarifa', 'Embudo visible'], 'No enviamos comunicaciones comerciales sin base para ello.', 'Preguntar cuántos presupuestos sin respuesta hay hoy.'),
        flujo('Flujo tipo', 'Del formulario a la llamada', [('inicio', 'Contacto de web o feria'), ('paso', 'Unir y puntuar'), ('paso', 'Crear tarea'), ('humano', 'Llama una persona'), ('fin', 'Etapa actualizada')],
              'La puntuación usa reglas visibles, no predicción.', 'Ofrecer cambiar las reglas con ellos en directo.'),
        img('Demo 08', 'Embudo ordenado', '08-crm-res', ['4 contactos, 3 cualificados', 'Lista comprada sin consentimiento: apartada'], PIE_DEMO, 'CRM de demostración; con el cliente se conecta al suyo por API.'),
        img('Demo 03', 'Presupuestos con freno', '03-presupuestos-res', ['1 emitido de 5 solicitudes', 'Margen bajo o importe alto: aprobación'], PIE_DEMO + ' Tarifa de ejemplo.', 'El dato que importa: se para cuando algo no cuadra.'),
        img('Demo 02', 'Correo clasificado', '02-correos-res', ['4 borradores preparados', '0 correos enviados'], PIE_DEMO + ' Clasifica por palabras clave.', 'Nunca envía: una persona revisa.'),
        tabla_cat(['VEN-01', 'VEN-03', 'VEN-04'], 'Seguimiento de presupuestos suele ser la de recuperación más visible; hay que medirlo.'),
        puntos('Consentimiento', 'Vender sin molestar', [('Base jurídica', 'Se comprueba el origen antes de contactar.'), ('Baja sencilla', 'Se respeta de inmediato y queda registrada.'),
              ('Sin listas compradas', 'No entran en el embudo sin revisión.'), ('Persona al envío', 'Lo que sale con tu nombre lo apruebas.')], 'Evitar dar consejo jurídico: remitir a su asesor.'),
        cierre('Que no se enfríe nadie', 'Empezamos por los presupuestos pendientes.', CIERRE_STD, NOTA_CIERRE),
    ])

    guardar('09-automatizacion-excel', 'Nodavecta · Automatización con Excel', [
        portada('Excel', 'Sigue usando Excel. Sin copiar y pegar.', 'Consolidar, limpiar y generar informes a partir de tus libros.', 'Tranquilizar: no se trata de quitar Excel.'),
        frase('El síntoma', 'La primera mañana del mes se va en juntar hojas.', 'Columnas distintas, fechas distintas, importes como texto.', 'Preguntar cuántos ficheros juntan y quién lo hace.'),
        ad('Antes y después', 'Consolidar', ['Abrir libro por libro', 'Arreglar fechas e importes', 'Filas repetidas sin ver', 'Fórmulas rotas al pegar'],
           ['Carpeta de entrada', 'Formatos normalizados', 'Dudas apartadas con motivo', 'Informe nuevo con fórmulas'], 'Solo .xlsx; no .xls ni macros.', 'Si tienen macros, hay que verlas antes de presupuestar.'),
        flujo('Flujo', 'De varios libros a uno', [('inicio', 'Libros de cada tienda'), ('paso', 'Detectar cabecera y columnas'), ('ok', 'Validar fechas e importes'), ('humano', 'Decidir filas dudosas'), ('fin', 'Informe con gráfico')],
              'Las fórmulas se calculan al abrir el informe.', 'Enseñar la lista de sinónimos de columnas como ejemplo de regla ampliable.'),
        img('Demo 04', '62 filas de 4 ficheros', '04-informes-excel-res', ['Un fichero dañado no para el resto', '5 filas apartadas'], PIE_DEMO, 'Cada fichero dice en qué fila encontró la cabecera.'),
        img('Demo 04', 'Lo que no se adivina', '04-informes-excel-exc', ['Fila idéntica repetida', 'Importe negativo: ¿es una devolución?'], PIE_DEMO, 'Pregunta: «¿qué haces hoy con una devolución?».'),
        img('Demo 05', 'Clientes repetidos', '05-duplicados-res', ['Une solo lo seguro', 'La pareja dudosa queda para decidir'], PIE_DEMO + ' 11 registros, 9 clientes distintos. Une solo lo seguro; el original no se modifica.', 'La pareja dudosa (85 %) queda para decidir.'),
        matriz('Orientación', '¿Sigue valiendo una hoja?', 'Personas que escriben a la vez', 'Volumen y riesgo',
               [('Hoja personal', .10, .15), ('Lista compartida pequeña', .45, .28), ('Consolidado mensual', .25, .55), ('Stock en varios canales', .72, .80), ('Cobros y pedidos', .55, .68)],
               'Orientativo. Arriba a la derecha conviene una base de datos o el programa de gestión.', 'Ser honesto: a veces la respuesta es un módulo que ya pagan.'),
        tabla_cat(['DAT-01', 'DAT-02', 'DAT-04'], 'Relacionar con los ficheros que acaben de describir.'),
        cierre('Tráenos un libro', 'Con datos tapados basta.', CIERRE_STD, NOTA_CIERRE),
    ])

    guardar('10-agentes-ia', 'Nodavecta · Agentes de IA', [
        portada('Agentes de IA', 'Un agente propone. Tú autorizas.', 'Herramientas acotadas, permisos mínimos y traza de cada paso.', 'Público con curiosidad por «agentes». Ajustar expectativas pronto.'),
        frase('Definición', 'Un agente elige qué herramienta usar. Por eso necesita límites.', 'Consultar puede ir solo. Escribir requiere permiso.', 'Explicar con el ejemplo de un empleado nuevo: acceso de lectura primero.'),
        tabla('No todo es un agente', 'Tres niveles de automatización', [['', 'Flujo fijo', 'Asistente', 'Agente'], ['Decide el camino', 'No', 'No', 'Sí, acotado'], ['Escribe en sistemas', 'Sí, definido', 'No', 'Con aprobación'], ['Previsibilidad', 'Alta', 'Media', 'Menor'], ['Cuándo', 'Reglas claras', 'Consultas', 'Peticiones variadas']],
              'Se elige el nivel más simple que resuelva el caso.', 'La mayoría de casos caben en las dos primeras columnas.'),
        flujo('Bucle', 'Cómo atiende una petición', [('inicio', 'Petición'), ('paso', 'Consultar datos'), ('paso', 'Proponer acción'), ('humano', 'Aprobar o rechazar'), ('ok', 'Ejecutar y registrar')],
              'Las acciones prohibidas no existen como herramienta disponible.', 'Señalar que borrar un cliente está denegado por permisos, no por buena voluntad.'),
        img('Demo 15 · planificador por reglas', 'La traza, paso a paso', '15-agente-res', ['12 pasos trazados, 0 acciones ejecutadas', 'Lectura libre; escritura pendiente'], PIE_DEMO + ' No usa un LLM: entiende solo lo programado.', 'Decirlo claro: la demo enseña la arquitectura de control, no la comprensión de lenguaje.'),
        img('Demo 15', 'Lo que no hace', '15-agente-exc', ['Sin existencias: no reserva', 'Sin permiso: no borra', 'Instrucción maliciosa: se bloquea'], PIE_DEMO, 'La detección de inyección por patrones es un apoyo; la barrera son permisos y aprobación.'),
        matriz('Autonomía', 'Cuánta libertad dar', 'Autonomía del agente', 'Daño si falla',
               [('Consultar stock', .80, .12), ('Abrir un ticket', .55, .35), ('Reservar material', .35, .55), ('Enviar al cliente', .25, .68), ('Pagar o borrar', .02, .95)],
               'Orientativo. Cuanto más daño, menos autonomía.', 'Pedir que coloquen una acción suya.'),
        puntos('Controles', 'Lo mínimo exigible', [('Permisos', 'Cada herramienta, lectura o escritura, con su propio límite.'), ('Aprobación', 'Toda escritura sensible espera a una persona.'),
              ('Registro', 'Cada paso con su resultado, para revisar.'), ('Interruptor', 'Se puede apagar y volver al proceso manual.')], 'Preguntar quién sería el responsable de aprobar.'),
        cierre('Empieza en modo lectura', 'La escritura llega cuando haya confianza medida.', CIERRE_STD, NOTA_CIERRE),
    ])

    # demostraciones técnicas
    ds = list(DEM.values())
    sl = [portada('Demostraciones técnicas', '15 demos que se ejecutan', 'En local, con datos ficticios y límites declarados.', 'Elegir 2 o 3 según el interés; no recorrer las 15. Arrancar: cd 06_LABORATORIO y python3 app.py.'),
          puntos('Arquitectura', 'Todas siguen el mismo patrón', [('Entrada', 'Ficheros que se pueden editar o sustituir.'), ('Reglas y controles', 'Comprobaciones explícitas; sin modelo de lenguaje.'), ('Cola de decisión', 'Lo dudoso espera a una persona.'), ('Registro', 'Cada ejecución deja traza y ficheros de salida.')],
                 'Público técnico: enseñar registro.jsonl tras ejecutar.')]
    for i in range(0, 15, 3):
        sl.append(tabla('Índice', f'Demos {i+1} a {i+3}', [['Demo', 'Qué hace', 'Límite principal']] + [[d['nombre'], d['problema'], d['limitaciones'][0]] for d in ds[i:i+3]],
                  'Datos ficticios.', 'Preguntar cuál quieren ver en vivo.'))
    for d in ds:
        cs = ' · '.join(f"{c['n']} {c['t']}" for c in d['cifras'][:4])
        sl.append(img(f"Demo {d['slug'][:2]}", d['nombre'], f"{d['slug']}-res", [], f"Datos ficticios. Límite: {d['limitaciones'][0]}",
                  f"En la ejecución: {cs}. Problema: {d['problema']} Qué hace: {d['que_hace']} Decir en voz alta: {' '.join(d['limitaciones'])}"))
    for slug, t in (('14-aprobaciones', 'Aprobaciones: cada caso, su responsable'), ('06-incidencias', 'Incidencias: lo ambiguo no se asigna'), ('07-asistente-documental', 'Documentación: abstenerse también es responder')):
        sl.append(img('Excepciones', t, f'{slug}-exc', [], PIE_DEMO, f"Enseñar la cola de decisión de la demo {slug[:2]} y aprobar o rechazar un caso en vivo."))
    sl.append(cierre('¿Qué caso tuyo lo rompería?', 'Esa excepción es el principio de la propuesta.', ['Anotar la excepción', 'Probarla con datos de ejemplo tuyos', 'Acotar un piloto'], NOTA_CIERRE))
    guardar('11-demostraciones-tecnicas', 'Nodavecta · Demostraciones técnicas', sl)

    SIM = 'SIMULADO · '
    N = 'Recordar en voz alta que es un proyecto inventado para enseñar el formato del informe. Ninguna cifra es de un cliente. '
    guardar('12-resultados-proyecto-SIMULADO', 'Nodavecta · Informe de resultados (SIMULADO)', [
        portada('SIMULADO · EJEMPLO FICTICIO', 'Así presentaremos los resultados', 'SIMULADO: «Gestoría Ejemplo» no existe y ninguna cifra es real.', N),
        frase(SIM + 'Encargo', 'Dejar de perseguir la documentación cliente a cliente.', 'EJEMPLO FICTICIO: 90 carteras, piloto sobre la recogida mensual (ADM-11).', N + 'Alcance: un flujo y dos sistemas.'),
        tabla(SIM + 'Línea base', 'Qué se midió antes', [['Indicador', 'Antes (SIMULADO)', 'Cómo se mide'], ['Minutos por cliente y mes', '18', 'Hoja de tiempos, 2 semanas'], ['Clientes completos a día 10', '41 de 90', 'Lista de pendientes'], ['Documentos sin identificar', '12 %', 'Muestra de 100'], ['Recordatorios manuales', '160 al mes', 'Buzón']],
              'SIMULADO. Sin línea base no hay resultado que presentar.', N),
        ad(SIM + 'Cambio', 'Antes y después del piloto', ['Peticiones correo a correo', 'Pendientes en la cabeza de cada uno', 'Adjuntos sin nombre', 'Recordatorios cuando alguien se acuerda'],
           ['Lista de pendientes por cliente', 'Panel común con responsable', 'Subida con tipo de documento', 'Borradores de recordatorio que se aprueban'], 'SIMULADO.', N),
        cifras(SIM + 'Resultado', 'Segundo mes tras la implantación', [('18→7', 'minutos por cliente y mes'), ('16,5 h', 'liberadas al mes'), ('61/90', 'clientes que usan la subida'), ('63/90', 'completos a día 10')],
               'SIMULADO. 90 × 11 minutos = 16,5 horas. No mide calidad del asesoramiento ni ingresos.', N),
        tabla(SIM + 'Honestidad', 'Lo previsto frente a lo medido', [['Indicador', 'Previsto', 'Medido'], ['Minutos por cliente', '5', '7'], ['Adopción de la subida', '80 clientes', '61 clientes'], ['Documentos sin identificar', '3 %', '6 %'], ['Plazo de implantación', '4 semanas', '6 semanas']],
              'SIMULADO. Las desviaciones se enseñan en la primera página, no en un anexo.', N + 'Este es el mensaje principal: se informa también de lo que no salió.'),
        puntos(SIM + 'Aprendizajes', 'Lo que no salió como se esperaba', [('Fotos ilegibles', 'Parte de los clientes manda fotos; se añade aviso al subir.'), ('Adopción', '29 clientes siguen por correo; se les acompaña, sin forzar.'), ('Plazo', 'Faltaban accesos; se piden antes de empezar.'), ('Excepciones', 'Dos carteras tienen criterios propios, fuera del flujo.')], N),
        cifras(SIM + 'Economía', 'La cuenta completa', [('363 €', 'al mes en tiempo (16,5 h × 22 €)'), ('−160 €', 'mantenimiento y licencias'), ('2.675', '€ entre piloto y diagnóstico'), ('≈13', 'meses para recuperar')],
               'SIMULADO. 2.400 + 550 − 275 € de descuento. Neto de 203 €/mes. Las horas solo son dinero si se usan en otra cosa.', N + 'No hay retorno rápido y se dice.'),
        puntos(SIM + 'Decisión', 'Qué se propone ahora', [('Mantener', 'Cuidado Base, revisión mensual.'), ('Corregir', 'Aviso de foto ilegible antes de ampliar.'), ('Medir', 'Repetir la medición a los tres meses.'), ('Retirar si no', 'Si la adopción no sube, se revisa o se apaga.')], N),
        cierre('SIMULADO: la decisión es tuya', 'Continuar, corregir, ampliar o retirar.', ['Revisar indicadores juntos', 'Elegir una de las cuatro opciones', 'Fijar la siguiente medición'], N),
    ])

    guardar('13-formacion-clientes', 'Nodavecta · Formación para clientes', [
        portada('Formación práctica', 'Trabajar con tu flujo', 'Sesión de 3 horas, hasta 10 personas.', 'Presentarse y aclarar el objetivo: que mañana puedan resolver la cola sin ayuda.'),
        tabla('Agenda', 'Tres horas, casi todo práctica', [['Bloque', 'Minutos', 'Al terminar sabrás'], ['Qué hace y qué no', '20', 'Dónde está la frontera'], ['La cola de excepciones', '60', 'Resolver casos'], ['Cuando algo falla', '40', 'A quién avisar y cómo seguir'], ['Datos y seguridad', '30', 'Qué no hacer'], ['Ejercicio final', '30', 'Hacerlo solos']],
              'La formación se hace con casos de ejemplo o con datos tapados.', 'Pedir que cada persona traiga un caso raro que recuerde.'),
        flujo('Tu día', 'Cómo convive el flujo contigo', [('inicio', 'Llegan los casos'), ('paso', 'El flujo hace lo repetido'), ('humano', 'Miras la cola'), ('humano', 'Apruebas, rechazas o corriges'), ('fin', 'Queda registrado')],
              'La cola se revisa a diario; fija quién y a qué hora.', 'Acordar en la sala el responsable y su suplente.'),
        img('Práctica 1', 'Tu cola de decisiones', '01-facturas-exc', ['Primero leer el motivo', 'Luego mirar el original'], PIE_DEMO, 'Ejecutar la demo 01 y que cada persona resuelva un caso.'),
        puntos('Tres acciones', 'Aprobar, rechazar o corregir', [('Aprobar', 'El dato es correcto y lo has comprobado con el original.'), ('Rechazar', 'No debe entrar. Deja una nota con el porqué.'), ('Corregir', 'Arregla la entrada y vuelve a ejecutar.'), ('Ante la duda', 'No apruebes. Pregunta al responsable.')], 'Insistir: aprobar sin mirar anula el control.'),
        img('Práctica 2', 'Quién puede aprobar qué', '14-aprobaciones-res', ['Cada importe tiene responsable', 'Lo que falta se devuelve'], PIE_DEMO, 'Revisar juntos las reglas reales de la empresa, no las de ejemplo.'),
        tabla('Incidencias', 'Si algo falla', [['Señal', 'Qué haces'], ['No llegan casos', 'Comprobar la entrada y avisar'], ['Datos raros', 'No aprobar; apartar un ejemplo'], ['Error repetido', 'Avisar con el registro de la ejecución'], ['Hay urgencia', 'Proceso manual previsto en el plan'], ['Posible fraude', 'Parar y confirmar por otro canal']],
              'El plazo de respuesta es el del plan de mantenimiento contratado.', 'Ensayar la vuelta al proceso manual una vez.'),
        puntos('Seguridad', 'Cuatro normas', [('Contraseñas', 'Nunca por correo ni mensajería. Gestor de contraseñas.'), ('Datos', 'No pegar datos personales en herramientas no autorizadas.'), ('Accesos', 'Cada persona el suyo. Se retiran al marcharse.'), ('Avisar', 'Un envío erróneo se comunica el mismo día.')], 'Explicar que una brecha tiene plazos legales: avisar pronto importa.'),
        ad('Tu trabajo', 'Lo que cambia para el equipo', ['Teclear y copiar', 'Buscar el fichero', 'Recordar de memoria'], ['Revisar excepciones', 'Decidir con el motivo delante', 'Proponer reglas nuevas'], 'Las reglas mejoran con tus observaciones.', 'Recoger las preocupaciones abiertamente.'),
        cierre('Ahora te toca', 'Ejercicio: resolver la cola sin ayuda.', ['Cada persona resuelve dos casos', 'Anotar una regla que falta', 'Confirmar responsable y suplente'], 'Cerrar con acta de formación y el manual entregado.'),
    ])

# ---------- una por sector ----------
def guion():
    out = {}
    for block in (F/'sectores_guion.txt').read_text(encoding='utf-8').strip().split('\n#')[0:]:
        ls = block.lstrip('#').split('\n')
        slug, lead, demo, medir = ls[0].split('|')
        d = {l[0]: l[2:].split('|') for l in ls[1:]}
        out[slug] = (lead, demo, medir, d['T'], d['A'], d['D'], d['P'][0], d['C'])
    return out

CORTO_PASO = {'Documentación lista para contabilizar': 'Listo para contabilizar'}
TITULO_CORTO = {'ADM-11': 'Recogida mensual de documentación contable', 'OPE-05': 'Recepción de mercancía contra pedido', 'INT-11': 'Recogida programada de ficheros en portales'}
DEMO_TIT = {'09-conciliacion': 'Conciliar cobros, con las dudas aparte', '07-asistente-documental': 'Responder citando, o abstenerse'}

def prioridad(ids):
    """Sitúa las candidatas según las puntuaciones del catálogo (mismas variables que el Índice NODA)."""
    lim = lambda v: min(1.0, max(0.0, (v - 2) / 2.2))
    out = []
    for i in ids:
        n = CAT[i]['indice']
        out.append({'t': CAT[i]['nombre'], 'x': lim((n['estabilidad'] + n['datos'] + 6 - n['complejidad'] + 6 - n['riesgo']) / 4),
                    'y': lim(sum(n[k] for k in ('frecuencia', 'tiempo', 'volumen', 'errores', 'retorno')) / 5)})
    return out

def sectores():
    g = guion()
    assert set(g) == set(SEC) == set(VISUAL), set(SEC) ^ set(VISUAL)
    for slug, s in SEC.items():
        lead, demo, medir, T, A, D, puente, C = g[slug]
        orden, forma, tit_dolor, (tipo, tit_dia, dia), nota_dia = VISUAL[slug]
        a, d = CAT[lead], DEM[demo]
        h = a['hipotesis']; horas = h['ops_mes']*(h['min_manual']-h['min_automatizado'])/60
        nom = s['nombre']
        resto = [i for i in s['automatizaciones'] if i != lead][:4]
        imagen = f'{demo}-exc' if demo == '07-asistente-documental' else f'{demo}-res'
        salud = slug.startswith('clinicas')
        cif = ' · '.join(f"{c['n']} {c['t']}" for c in d['cifras'][:3])
        pasos = ['20 minutos sin coste, sobre una sola tarea', f'Medir dos semanas {medir}',
                 'Auditoría y análisis de protección de datos' if salud else 'Diagnóstico NODA (550 €) o ficha de proceso',
                 'Piloto acotado, con aceptación por escrito']
        if len(pasos[1]) > 80: pasos[1] = 'Dos semanas midiendo ' + medir

        pr = portada('Automatización por sector', nom, s['mensaje_comercial'],
                     f"{s['resumen']} Abrir preguntando qué situación te suena más. Propuesta de valor: {s['propuesta_valor']}")
        dolor = puntos('Lo que suele pasar', tit_dolor, list(zip(T, C)),
                       f"Situaciones típicas: {'; '.join(s['problemas'])}. Son hipótesis sobre el sector, no un diagnóstico de su negocio. Pedir que elijan una y que cuenten la última vez que ocurrió.")
        dolor['forma'] = forma
        diagrama = S(tipo, nota_dia + ' Es un escenario típico, no un cliente real.', kicker=f'{nom} · escenario típico', titulo=tit_dia, **dia)
        antes = ad('Hoy y con flujo', 'Cuatro cambios concretos', A, D, 'Escenario típico del sector, no un cliente real.',
                   f'Contar la fila que hayan elegido. Preguntar quién hace hoy esa tarea. Oportunidades a tener en la cabeza: {"; ".join(s["oportunidades"])}.')
        primero = flujo(f'Primer flujo candidato · {lead}', TITULO_CORTO.get(lead, a['nombre']), [(f['tipo'], CORTO_PASO.get(f['texto'], f['texto'])) for f in a['flujo']],
                        'Decide una persona: ' + a['humano'],
                        f"Excepciones que hay que preguntar: {'; '.join(a['excepciones'])}. Necesitaremos: {'; '.join(a['requisitos'])}. Plazo orientativo: {a['plazo_dias'][0]} a {a['plazo_dias'][1]} días laborables.")
        prio = matriz('Orden propuesto', 'Qué se mira primero y qué después', 'Facilidad', 'Valor', [], 'El número es el orden propuesto por encaje, no la nota. Posiciones relativas entre estas opciones (hipótesis del catálogo).',
                      'El número 1 es el primer candidato por encaje con el sector, aunque otro puntúe más alto. No se abre el segundo hasta medir el primero. '
                      + ' '.join(f"{CAT[i]['nombre']}: decide una persona: {CAT[i]['humano']}" for i in resto))
        prio['items'] = prioridad([lead] + resto)
        prio.update(eje_x='Facilidad relativa', eje_y='Valor relativo', cuadrantes=['Preparar', 'Primero', 'Al final', 'Si sobra tiempo'])
        demo_ = img(f'Demo {demo[:2]} · datos ficticios', DEMO_TIT.get(demo, d['nombre']), imagen,
                    [puente] + ([] if demo == '07-asistente-documental' else [f"{d['cifras'][-1]['n']} {d['cifras'][-1]['t']}"]),
                    'Datos ficticios. Límite: ' + d['limitaciones'][0],
                    f"Demo {demo}: {d['que_hace']} En la ejecución: {cif}. Decir en voz alta: {' '.join(d['limitaciones'])} Si hay ordenador, ejecutarla.")
        cuentas = cifras('Hipótesis de partida', 'Las cuentas, para corregirlas juntos',
                         [(f"{num(h['min_manual'])}→{num(h['min_automatizado'])}", f"minutos por caso ({num(h['ops_mes'])} casos al mes)"),
                          (f"{horas:.0f} h", 'liberables al mes, si la hipótesis se cumple'),
                          (num(a['coste']['implantacion_desde']) + ' €', f"de implantación, desde; terceros {a['coste']['mensual_terceros_desde']} a {a['coste']['mensual_terceros_hasta']} €/mes")],
                         f"{s['argumento_economico']} Cifras propias, no de clientes; coste hora supuesto: {num(h['coste_hora'])} €. Sin IVA.",
                         f"Pide sus números y tacha los nuestros. No prometas retorno rápido: {MEDIANA} Resta licencias y mantenimiento antes de dar un plazo.")
        cond = tabla('Lo que hay que respetar', 'Condiciones que fijamos por escrito', [['Antes de tocar datos reales']] + [[x] for x in s['limitaciones']],
                     ('Sector con obligaciones específicas. ' if s['regulado'] else '') + 'Esto no es asesoramiento jurídico: revísalo con tu asesor.',
                     'Sacar el tema antes que ellos. Si no pueden cumplir una condición, se rediseña el alcance o no se hace.')
        fin = cierre('Empecemos por una tarea', s['propuesta_valor'], pasos, NOTA_CIERRE + (' En sanidad no se propone piloto sin auditoría previa.' if salud else ''))

        cuerpo = [diagrama, dolor, primero, demo_, prio, cuentas] if orden == 'mapa' else [dolor, antes, diagrama, primero, demo_, prio, cuentas]
        cuerpo.insert(2 if s['regulado'] else len(cuerpo), cond)
        guardar(f'sector-{slug}', f'Nodavecta · {nom}', [pr] + cuerpo + [fin])

if __name__ == '__main__':
    generales(); sectores(); print(len(list(F.glob('*.json'))), 'especificaciones')
