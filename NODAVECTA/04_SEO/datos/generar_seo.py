#!/usr/bin/env python3
"""Genera 04_SEO/datos/keywords.json y 04_SEO/plan-seo.xlsx. Editar aquí y regenerar."""
import json, re
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill, Border, Side
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parents[2]
C = {k: v.lstrip('#') for k, v in json.loads((ROOT/'_sistema/datos/marca.json').read_text())['colores'].items()}
FECHA = '2026-12-28'

# Competencia OBSERVADA el 28-12-2026 con un buscador que opera desde EE. UU. (no es la SERP de España).
OBS = {
 'agencias': 'Observada: agencias pequeñas con precio «desde», directorios y alguna consultora grande',
 'precio': 'Observada: artículos de agencias con horquillas de precio',
 'madrid': 'Observada: grandes consultoras (Deloitte, RSM, Forvis Mazars), especialistas y directorios',
 'facturas': 'Observada: proveedores de software (Billin, Factorial, Quipu, Cegid, Sage)',
 'comparativa': 'Observada: Make, Hostinger, G2, Capterra y blogs de herramientas',
 'calculadora': 'Observada: calculadoras de proveedores (Esker, Techsy, Aprender21 y otras)',
 'fincas': 'Observada: software de fincas y agentes de IA de proveedor',
 'cobros': 'Observada: software de facturación y cobro (Holded, Esker, Sage, GoCardless)',
 'seguridad': 'Observada: grandes proveedores (OpenAI, Telefónica, Zscaler, Sophos)',
 'gestorias': 'Observada: muchos blogs de proveedores de IA para asesorías',
 'fiscal': 'Observada: proveedores de software, despachos y organismos oficiales',
 'no': 'No observada',
}

# url: (título SEO, metadescripción, clúster, [enlaces internos], CTA, observación)
P = {}
def pag(url, titulo, meta, cluster, enlaces, cta, obs='no'):
    P[url] = (titulo, meta, cluster, enlaces, cta, obs)

CTA_DIAG = 'Pide una conversación inicial de 20 minutos'
CTA_DEMO = 'Prueba la demostración'
CTA_CALC = 'Calcula tu caso'
CTA_PRES = 'Pide presupuesto'
S = '/servicios/'
pag('/', 'Nodavecta: automatización e IA para pymes', 'Automatizamos tareas repetitivas en pymes con método: medimos, probamos y dejamos las decisiones en manos de personas.', 'marca', ['/servicios/', '/metodologia/', '/diagnostico/'], CTA_DIAG, 'agencias')
pag(S, 'Servicios de automatización para pymes', 'Auditoría, automatización a medida, integraciones, IA aplicada, formación y mantenimiento para pymes en España.', 'servicios', ['/precios/', '/soluciones/', '/metodologia/'], CTA_DIAG, 'agencias')
for slug, t, m in [
 ('auditoria-de-procesos', 'Auditoría de procesos para pymes', 'Medimos tareas, mapeamos excepciones y priorizamos qué automatizar, con escenarios económicos y plan de implantación.'),
 ('automatizacion-a-medida', 'Automatización de procesos a medida', 'Flujos adaptados a tu proceso, con pruebas documentadas, gestión de excepciones y manual de uso.'),
 ('inteligencia-artificial', 'Inteligencia artificial para empresas pequeñas', 'IA donde aporta y reglas donde bastan: clasificación, extracción y borradores con revisión humana.'),
 ('agentes-ia', 'Agentes de IA para pymes con límites claros', 'Agentes con permisos acotados, aprobación humana y registro de acciones. Te decimos cuándo no convienen.'),
 ('rpa', 'RPA para pymes: cuándo tiene sentido', 'Robotización de pantallas cuando no hay API. Antes valoramos alternativas más estables y económicas.'),
 ('integraciones-api', 'Integración de programas y API para pymes', 'Conectamos facturación, CRM, correo y hojas de cálculo para no volver a copiar datos a mano.'),
 ('procesamiento-documental', 'Procesamiento automático de documentos', 'Extracción de datos de facturas y formularios con validaciones y revisión de los casos dudosos.'),
 ('formacion', 'Formación en automatización e IA para equipos', 'Sesiones prácticas con tus tareas: qué delegar, qué revisar y cómo tratar los datos.'),
 ('mantenimiento', 'Mantenimiento de automatizaciones', 'Revisión de ejecuciones, alertas y ajustes mensuales, con horas y plazos de respuesta por escrito.')]:
    pag(f'{S}{slug}/', t, m, 'servicios', ['/servicios/', '/precios/', '/metodologia/'], CTA_DIAG, 'agencias')
pag('/soluciones/', 'Catálogo de automatizaciones por departamento', 'Fichas de automatizaciones con flujo, requisitos, excepciones, coste orientativo y plazo. Filtra por área y sector.', 'soluciones', ['/departamentos/', '/sectores/', '/herramientas/selector/'], 'Elige una ficha y pide viabilidad')
pag('/departamentos/', 'Automatización por departamentos', 'Qué se puede automatizar en administración, ventas, atención al cliente, RR. HH. y operaciones.', 'soluciones', ['/soluciones/', '/sectores/', '/servicios/'], CTA_DIAG)
for i, n in [('administracion','administración'),('correo','correo'),('atencion-cliente','atención al cliente'),('ventas','ventas'),('marketing','marketing'),('rrhh','recursos humanos'),('operaciones','operaciones'),('datos','datos e informes'),('integraciones','integraciones')]:
    pag(f'/departamentos/{i}/', f'Automatizar {n} en una pyme', f'Tareas de {n} que se pueden automatizar, con sus excepciones, requisitos y qué debe seguir decidiendo una persona.', 'soluciones', ['/departamentos/', '/soluciones/', '/metodologia/'], CTA_DIAG)
pag('/sectores/', 'Automatización por sectores', 'Problemas repetitivos y propuestas de automatización para sectores concretos, con sus límites.', 'sectores', ['/soluciones/', '/departamentos/', '/demos/'], CTA_DIAG)
for slug, n, o in [('despachos-profesionales','despachos profesionales','no'),('inmobiliarias','inmobiliarias','no'),('clinicas-dentales','clínicas dentales','no'),('academias','academias','no'),('restaurantes','restaurantes','no'),('hoteles','hoteles','no'),('comercios','comercios','no'),('logistica','logística','no'),('constructoras','constructoras','no'),('talleres','talleres','no'),('administradores-fincas','administradores de fincas','fincas'),('distribuidores','distribuidores','no'),('gestorias','gestorías','gestorias'),('seguros','corredurías de seguros','no')]:
    pag(f'/sectores/{slug}/', f'Automatización para {n}', f'Qué automatizar en {n}: tareas repetitivas, demostraciones aplicables, límites y coste orientativo.', 'sectores', ['/sectores/', '/soluciones/', '/precios/'], CTA_DIAG, o)
pag('/tecnologias/', 'Herramientas de automatización que usamos', 'Make, n8n, Power Automate y Zapier: criterios para elegir según tus sistemas, volumen y equipo.', 'tecnologias', ['/servicios/integraciones-api/', '/recursos/make-vs-n8n-vs-power-automate/', '/herramientas/comparador/'], 'Compara opciones', 'comparativa')
for slug, n in [('make','Make'),('n8n','n8n'),('power-automate','Power Automate'),('zapier','Zapier')]:
    pag(f'/tecnologias/{slug}/', f'Consultoría de {n} para pymes', f'Cuándo elegir {n}, qué coste tiene en licencias y qué hay que cuidar para que el flujo aguante.', 'tecnologias', ['/tecnologias/', '/recursos/make-vs-n8n-vs-power-automate/', '/precios/'], CTA_DIAG, 'comparativa')
pag('/metodologia/', 'Método VECTA: cómo automatizamos', 'Cinco etapas con un entregable y una decisión al final de cada una: ver, evaluar, construir, testar y acompañar.', 'metodo', ['/precios/', '/herramientas/indice-noda/', '/seguridad/'], CTA_DIAG)
pag('/precios/', 'Precios de automatización para pymes', 'Precios orientativos sin IVA: diagnóstico, auditoría, piloto, proyecto y mantenimiento. Licencias aparte.', 'precio', ['/presupuesto/', '/herramientas/estimador/', '/servicios/'], CTA_PRES, 'precio')
pag('/demos/', 'Demostraciones de automatización', 'Demostraciones con datos ficticios que muestran entradas, reglas, errores y resultados.', 'demos', ['/soluciones/', '/sectores/', '/diagnostico/'], CTA_DEMO)
for slug, t, o in [('01-facturas','Demo: leer y validar facturas','facturas'),('02-correos','Demo: clasificar correos entrantes','no'),('03-presupuestos','Demo: generar presupuestos','no'),('04-informes-excel','Demo: informes a partir de Excel','no'),('05-duplicados','Demo: detectar clientes duplicados','no'),('09-conciliacion','Demo: conciliación bancaria','no'),('07-asistente-documental','Demo: asistente sobre documentos','no'),('08-crm','Demo: seguimiento en CRM','no'),('15-agente','Demo: agente con aprobación humana','no')]:
    pag(f'/demos/{slug}/', t, 'Demostración con datos ficticios: entrada, reglas aplicadas, excepciones y resultado. Con sus limitaciones.', 'demos', ['/demos/', '/soluciones/', '/contacto/'], CTA_DEMO, o)
pag('/herramientas/', 'Herramientas gratuitas de automatización', 'Calculadoras y test para estimar ahorro, retorno y madurez digital antes de invertir.', 'herramientas', ['/recursos/', '/diagnostico/', '/precios/'], CTA_CALC, 'calculadora')
for slug, t, m, o in [
 ('calculadora-ahorro','Calculadora de ahorro de tiempo','Calcula las horas que consume una tarea repetitiva y cuántas podrías liberar, con hipótesis visibles.','calculadora'),
 ('calculadora-roi','Calculadora de ROI de automatización','Estima plazo de recuperación por escenarios, incluyendo implantación, licencias y mantenimiento.','calculadora'),
 ('madurez-digital','Test de madurez digital para pymes','Responde unas preguntas y detecta qué ordenar antes de automatizar.','no'),
 ('potencial-automatizacion','Test de potencial de automatización','Valora si tus tareas son repetitivas, estables y con datos suficientes.','no'),
 ('indice-noda','Índice NODA: qué proceso automatizar primero','Puntúa un proceso de 0 a 100 con nueve criterios y una regla de veto por riesgo o falta de datos.','no'),
 ('selector','Selector de automatizaciones','Encuentra fichas según tu sector, departamento y problema.','no'),
 ('comparador','Comparador Make, n8n, Zapier y Power Automate','Compara plataformas según volumen, sistemas, equipo y alojamiento.','comparativa'),
 ('estimador','Estimador de presupuesto de automatización','Horquilla orientativa según sistemas, excepciones y volumen. No es una oferta.','precio')]:
    pag(f'/herramientas/{slug}/', t, m, 'herramientas', ['/herramientas/', '/precios/', '/diagnostico/'], CTA_CALC, o)
pag('/diagnostico/', 'Diagnóstico de procesos para pymes', 'Diagnóstico NODA: hasta cinco procesos puntuados, matriz de prioridades y hoja de ruta.', 'compra', ['/metodologia/', '/precios/', '/herramientas/indice-noda/'], 'Solicita el diagnóstico', 'agencias')
pag('/presupuesto/', 'Presupuesto de automatización', 'Describe tu proceso y sistemas para recibir una propuesta con alcance, exclusiones y precio.', 'compra', ['/precios/', '/metodologia/', '/seguridad/'], CTA_PRES, 'precio')
pag('/preguntas-frecuentes/', 'Preguntas frecuentes sobre automatización', 'Plazos, precios, datos, propiedad de los flujos y mantenimiento, respondido sin rodeos.', 'compra', ['/precios/', '/seguridad/', '/contacto/'], CTA_DIAG)
pag('/seguridad/', 'Seguridad y datos en automatizaciones', 'Mínimo privilegio, cuentas del cliente, revisión humana y tratamiento de datos en cada proyecto.', 'seguridad', ['/legal/privacidad/', '/recursos/rgpd-en-automatizaciones/', '/metodologia/'], CTA_DIAG)

# Artículos: título y descripción salen de la cabecera de cada .md
ART_LINKS = {
 'finanzas': ['/departamentos/administracion/', '/demos/01-facturas/', '/herramientas/calculadora-ahorro/'],
 'priorizacion-y-retorno': ['/herramientas/calculadora-roi/', '/herramientas/indice-noda/', '/diagnostico/'],
 'metodo': ['/metodologia/', '/herramientas/indice-noda/', '/servicios/auditoria-de-procesos/'],
 'ventas-y-clientes': ['/departamentos/ventas/', '/soluciones/', '/demos/08-crm/'],
 'datos-y-documentos': ['/departamentos/datos/', '/servicios/procesamiento-documental/', '/demos/04-informes-excel/'],
 'datos': ['/departamentos/datos/', '/demos/04-informes-excel/', '/servicios/formacion/'],
 'documentos': ['/servicios/procesamiento-documental/', '/demos/01-facturas/', '/soluciones/'],
 'tecnologias': ['/tecnologias/', '/herramientas/comparador/', '/servicios/integraciones-api/'],
 'ia': ['/servicios/inteligencia-artificial/', '/servicios/agentes-ia/', '/demos/15-agente/'],
 'seguridad': ['/seguridad/', '/legal/privacidad/', '/metodologia/'],
 'sectores': ['/sectores/', '/soluciones/', '/precios/'],
 'local': ['/precios/', '/diagnostico/', '/contacto/'],
 'tamano': ['/precios/', '/herramientas/potencial-automatizacion/', '/diagnostico/'],
 'atencion': ['/departamentos/atencion-cliente/', '/soluciones/', '/contacto/'],
 'compra-y-mantenimiento': ['/precios/', '/servicios/mantenimiento/', '/presupuesto/'],
}
ART_OBS = {'automatizar-facturas':'facturas','ocr-facturas':'facturas','make-vs-n8n-vs-power-automate':'comparativa','zapier-vs-make':'comparativa',
 'calcular-roi-automatizacion':'calculadora','automatizacion-para-administradores-de-fincas':'fincas','automatizacion-de-procesos-en-madrid':'madrid',
 'automatizar-recordatorios-de-cobro':'cobros','inyeccion-de-instrucciones':'seguridad','automatizacion-para-gestorias':'gestorias','contratar-consultoria-automatizacion':'agencias'}
ARTS = {}
for f in sorted((ROOT/'03_WEB/contenido/recursos').glob('*.md')):
    head = re.match(r'---\n(.*?)\n---', f.read_text(), re.S).group(1)
    d = {k: v.strip() for k, v in (l.split(':', 1) for l in head.splitlines() if ':' in l)}
    ARTS[d['slug']] = d
    cta = CTA_DEMO if 'facturas' in d['slug'] else CTA_DIAG
    pag(f"/recursos/{d['slug']}/", d['titulo'], d['descripcion'], d['cluster'], ART_LINKS[d['cluster']], cta, ART_OBS.get(d['slug'], 'no'))

# Palabras clave: «término|intención» ; intención i=informacional c=comercial t=transaccional n=navegacional
K = {
'/': ['nodavecta|n', 'automatización e ia para pymes|c', 'consultora de automatización para pymes|c'],
S: ['servicios de automatización de procesos|c', 'empresa de automatización de procesos|c'],
S+'auditoria-de-procesos/': ['auditoría de procesos pymes|c', 'consultor de optimización de procesos|c', 'analizar procesos de una empresa|i'],
S+'automatizacion-a-medida/': ['automatización a medida para empresas|t', 'agencia de automatización|c', 'automatizar tareas repetitivas empresa|c'],
S+'inteligencia-artificial/': ['consultoría inteligencia artificial pymes|c', 'implantar ia en una pyme|c', 'agencia de ia para empresas|c'],
S+'agentes-ia/': ['contratar agente de ia|t', 'desarrollo de agentes de ia para pymes|c'],
S+'rpa/': ['consultoría rpa pymes|c', 'rpa para pequeñas empresas|c', 'automatizar programa sin api|i'],
S+'integraciones-api/': ['integración de api para empresas|c', 'conectar erp y crm|c', 'sincronizar tienda online y facturación|c'],
S+'procesamiento-documental/': ['procesamiento automático de documentos|c', 'extracción de datos de documentos con ia|c'],
S+'formacion/': ['formación ia para empresas|c', 'curso de automatización para empleados|c', 'alfabetización en ia empresa|i'],
S+'mantenimiento/': ['mantenimiento de flujos n8n|c', 'soporte de escenarios make|c'],
'/soluciones/': ['ejemplos de automatización de procesos|i', 'casos de uso de automatización en pymes|i', 'qué se puede automatizar en una empresa|i'],
'/departamentos/': ['automatización por departamentos|i'],
'/departamentos/administracion/': ['automatizar tareas administrativas|c', 'automatización administrativa|c'],
'/departamentos/correo/': ['reenviar y archivar adjuntos automáticamente|i', 'clasificar correos con ia|i'],
'/departamentos/atencion-cliente/': ['automatizar respuestas a clientes|c', 'chatbot de atención al cliente pymes|c'],
'/departamentos/ventas/': ['automatización de ventas pymes|c', 'automatizar seguimiento de leads|c'],
'/departamentos/marketing/': ['automatizar tareas de marketing|i'],
'/departamentos/rrhh/': ['automatizar procesos de recursos humanos|c', 'automatizar onboarding de empleados|i'],
'/departamentos/operaciones/': ['automatizar operaciones internas|c', 'automatizar partes de trabajo|i'],
'/departamentos/datos/': ['automatizar cuadro de mando|c', 'consolidar datos de varias hojas|i'],
'/departamentos/integraciones/': ['automatizar traspaso de datos entre programas|c'],
'/sectores/': ['automatización por sectores|i'],
'/sectores/despachos-profesionales/': ['automatización para despachos de abogados|c', 'automatizar despacho profesional|c'],
'/sectores/inmobiliarias/': ['software de automatización para inmobiliarias|c'],
'/sectores/clinicas-dentales/': ['automatizar citas clínica dental|c', 'recordatorios de citas clínica dental|c'],
'/sectores/academias/': ['automatizar matrículas academia|c'],
'/sectores/restaurantes/': ['automatizar reservas restaurante|c', 'automatizar pedidos a proveedores restaurante|c'],
'/sectores/hoteles/': ['automatización para hoteles pequeños|c'],
'/sectores/comercios/': ['automatización para comercios|c'],
'/sectores/logistica/': ['automatizar albaranes|c'],
'/sectores/constructoras/': ['automatizar partes de obra|c'],
'/sectores/talleres/': ['automatizar avisos taller mecánico|c'],
'/sectores/administradores-fincas/': ['ia para administradores de fincas|c'],
'/sectores/distribuidores/': ['automatizar pedidos por correo distribuidor|c'],
'/sectores/gestorias/': ['ia para gestorías|c', 'ia para asesorías|c'],
'/sectores/seguros/': ['automatización correduría de seguros|c'],
'/tecnologias/': ['herramientas de automatización de procesos|i', 'plataformas de automatización sin código|i'],
'/tecnologias/make/': ['consultor make españa|c', 'agencia make|c'],
'/tecnologias/n8n/': ['consultor n8n españa|c', 'agencia n8n|c', 'instalar n8n en servidor propio|i'],
'/tecnologias/power-automate/': ['consultor power automate|c', 'automatizar microsoft 365|c'],
'/tecnologias/zapier/': ['consultor zapier|c', 'experto en zapier españa|c'],
'/metodologia/': ['metodología de automatización de procesos|i'],
'/precios/': ['cuánto cuesta automatizar un proceso|c', 'precio automatización de procesos|c', 'precio consultoría de automatización|c', 'cuánto cuesta implantar ia en una pyme|c'],
'/presupuesto/': ['presupuesto automatización empresa|t', 'presupuesto agente de ia|t'],
'/diagnostico/': ['diagnóstico de procesos pymes|t', 'diagnóstico digital empresa|t'],
'/preguntas-frecuentes/': ['preguntas sobre automatización de procesos|i'],
'/seguridad/': ['seguridad en automatizaciones|i'],
'/demos/': ['demo automatización de procesos|c'],
'/demos/01-facturas/': ['demo ocr facturas|c'],
'/demos/02-correos/': ['clasificador automático de correos ejemplo|i'],
'/demos/03-presupuestos/': ['generador automático de presupuestos ejemplo|i'],
'/demos/04-informes-excel/': ['informe automático desde excel ejemplo|i'],
'/demos/05-duplicados/': ['eliminar clientes duplicados|i'],
'/demos/07-asistente-documental/': ['asistente ia sobre documentos ejemplo|i'],
'/demos/08-crm/': ['ejemplo automatización crm|i'],
'/demos/09-conciliacion/': ['automatizar conciliación bancaria|c'],
'/demos/15-agente/': ['ejemplo de agente de ia con supervisión|i'],
'/herramientas/': ['herramientas gratuitas automatización|i'],
'/herramientas/calculadora-ahorro/': ['calculadora de ahorro de tiempo|i'],
'/herramientas/calculadora-roi/': ['calculadora roi automatización|c'],
'/herramientas/madurez-digital/': ['test de madurez digital|i'],
'/herramientas/potencial-automatizacion/': ['test potencial de automatización|i'],
'/herramientas/indice-noda/': ['priorizar procesos para automatizar|i', 'índice noda|n'],
'/herramientas/selector/': ['qué automatización necesito|i'],
'/herramientas/comparador/': ['comparador de herramientas de automatización|c'],
'/herramientas/estimador/': ['estimar coste de automatización|c'],
}
A = {
'que-automatizar-primero': ['qué automatizar primero|i', 'por dónde empezar a automatizar|i', 'procesos candidatos a automatizar|i'],
'calcular-roi-automatizacion': ['calcular roi automatización|i', 'retorno de inversión rpa|i', 'plazo de recuperación automatización|i'],
'coste-tareas-manuales': ['coste de tareas manuales|i', 'cuánto cuesta teclear datos a mano|i'],
'mapear-un-proceso': ['cómo mapear un proceso|i', 'diagrama de flujo de un proceso ejemplo|i'],
'excepciones-en-automatizacion': ['excepciones en automatización|i', 'gestión de errores en automatizaciones|i'],
'ahorro-tiempo-vs-ahorro-real': ['ahorro real de la automatización|i', 'ahorro de tiempo vs ahorro de costes|i'],
'contratar-consultoria-automatizacion': ['cómo contratar consultoría de automatización|c', 'elegir agencia de automatización|c'],
'errores-al-automatizar': ['errores al automatizar procesos|i', 'por qué fallan los proyectos de automatización|i'],
'mantenimiento-de-automatizaciones': ['mantenimiento de automatizaciones|c', 'qué incluye un mantenimiento de automatización|c'],
'automatizacion-para-autonomos-y-micropymes': ['automatización para autónomos|i', 'automatización para micropymes|i'],
'automatizar-facturas': ['automatizar facturas de proveedores|c', 'automatizar contabilización de facturas|c', 'descargar facturas del correo automáticamente|i'],
'automatizar-recordatorios-de-cobro': ['automatizar recordatorios de cobro|c', 'reclamar facturas impagadas automáticamente|c'],
'automatizar-presupuestos': ['automatizar presupuestos|c', 'hacer presupuestos automáticos|i'],
'automatizar-excel': ['automatizar excel|i', 'macros o power query|i'],
'automatizar-informes': ['automatizar informes|i', 'informe de dirección automático|i'],
'automatizar-correo': ['automatizar correo electrónico empresa|i', 'respuestas automáticas con ia correo|i'],
'automatizar-atencion-cliente': ['automatizar atención al cliente|c', 'ia en atención al cliente pymes|i'],
'automatizar-crm-ventas': ['automatizar crm|c', 'automatizar seguimiento comercial|i'],
'automatizar-gestion-documental': ['automatizar gestión documental|c', 'organizar documentos de empresa automáticamente|i'],
'automatizar-pedidos-e-inventario': ['automatizar pedidos e inventario|c', 'alertas de stock automáticas|i'],
'make-vs-n8n-vs-power-automate': ['make vs n8n|c', 'n8n vs power automate|c', 'mejor herramienta de automatización para pymes|c'],
'zapier-vs-make': ['zapier vs make|c', 'alternativas a zapier|c'],
'rpa-vs-api': ['rpa vs api|i', 'qué es rpa|i'],
'ia-o-reglas': ['cuándo usar inteligencia artificial o reglas|i', 'automatización con o sin ia|i'],
'agentes-de-ia-para-empresas': ['agentes de ia para empresas|i', 'qué es un agente de ia|i'],
'rag-sobre-documentacion': ['rag sobre documentación de empresa|i', 'chatbot con documentos propios|c'],
'ocr-facturas': ['ocr facturas|c', 'extraer datos de facturas pdf|i'],
'inyeccion-de-instrucciones': ['inyección de instrucciones ia|i', 'prompt injection empresas|i'],
'rgpd-en-automatizaciones': ['rgpd automatización|i', 'protección de datos al usar ia en la empresa|i', 'encargado del tratamiento automatización|i'],
'reglamento-europeo-ia-pymes': ['reglamento europeo de ia pymes|i', 'ai act obligaciones pymes|i', 'obligación de transparencia chatbot ia|i'],
'idempotencia-y-reintentos': ['idempotencia automatización|i', 'evitar duplicados en n8n|i'],
'webhooks-explicados': ['qué es un webhook|i', 'webhook ejemplo|i'],
'whatsapp-business-automatizacion': ['automatizar whatsapp business|c', 'precio api whatsapp business españa|c'],
'excel-power-query': ['power query excel|i', 'combinar archivos excel automáticamente|i'],
'automatizacion-para-gestorias': ['automatización para gestorías|c', 'verifactu gestorías plazos|i', 'factura electrónica 2028 gestoría|i'],
'automatizacion-para-inmobiliarias': ['automatización para inmobiliarias|c', 'automatizar leads de portales inmobiliarios|c'],
'automatizacion-para-clinicas': ['automatización para clínicas|c', 'recordatorios de citas automáticos clínica|c'],
'automatizacion-para-ecommerce': ['automatización para ecommerce|c', 'automatizar pedidos tienda online|c'],
'automatizacion-para-administradores-de-fincas': ['automatización para administradores de fincas|c', 'automatizar incidencias comunidad de propietarios|c'],
'automatizacion-de-procesos-en-madrid': ['automatización de procesos madrid|t', 'consultora de automatización madrid|t', 'agencia de ia madrid|t'],
}
assert set(A) == set(ARTS), set(A) ^ set(ARTS)
K.update({f'/recursos/{s}/': v for s, v in A.items()})

INT = {'i': 'informacional', 'c': 'comercial', 't': 'transaccional', 'n': 'navegacional'}
KPI = {'i': 'Impresiones, clics y posición media en Search Console; clics a enlaces internos',
       'c': 'Clics orgánicos, uso de CTA y contactos originados',
       't': 'Formularios enviados desde tráfico orgánico y su cualificación',
       'n': 'Clics e impresiones de marca'}
ALTA = {'/precios/', '/diagnostico/', '/herramientas/indice-noda/', '/herramientas/calculadora-roi/', '/sectores/gestorias/', '/sectores/administradores-fincas/'} | {
    f'/recursos/{s}/' for s in ['que-automatizar-primero','calcular-roi-automatizacion','automatizar-facturas','automatizar-recordatorios-de-cobro','automatizacion-para-gestorias','automatizacion-para-administradores-de-fincas','contratar-consultoria-automatizacion','automatizacion-de-procesos-en-madrid']}

rows, seen = [], set()
for url, ks in K.items():
    titulo, meta, cluster, enlaces, cta, obs = P[url]
    assert len(titulo) <= 60 and len(meta) <= 155, (url, len(titulo), len(meta))
    for e in enlaces: assert e in P or e.startswith('/legal/') or e == '/contacto/' or e == '/recursos/', (url, e)
    for x in ks:
        kw, i = x.split('|'); assert kw not in seen, kw; seen.add(kw)
        fuerte = obs in ('facturas', 'comparativa', 'calculadora', 'seguridad', 'madrid', 'gestorias')
        if url in ALTA or url == '/': pr = 'P1'
        elif i in 'ct' and url.startswith(('/servicios', '/sectores', '/recursos')): pr = 'P2'
        else: pr = 'P3'
        # potencial: juicio propio según cercanía a la compra y competencia observada
        pot = 'alto' if i in 'ct' and not fuerte else 'medio' if i in 'ct' or url in ALTA else 'bajo'
        estado = 'Artículo redactado, sin publicar' if url.startswith('/recursos/') else 'Planificada (URL del contrato)'
        rows.append({'palabra_clave': kw, 'volumen': 'sin dato fiable', 'intencion': INT[i], 'competencia_observada': OBS[obs], 'potencial': pot,
            'cluster': cluster, 'url': url, 'prioridad': pr, 'titulo_seo': titulo, 'metadescripcion': meta, 'enlaces_internos': enlaces, 'cta': cta,
            'estado': estado, 'fecha_revision': {'P1': '2027-03-31', 'P2': '2027-06-30', 'P3': '2027-09-30'}[pr], 'indicadores': KPI[i]})
rows.sort(key=lambda r: (r['prioridad'], r['cluster'], r['url']))
json.dump({'fecha': FECHA, 'nota': 'Sin volúmenes: no hay dato fiable. Potencial y prioridad son juicio propio. Competencia observada con buscador desde EE. UU.',
           'total': len(rows), 'palabras_clave': rows}, open(ROOT/'04_SEO/datos/keywords.json', 'w'), ensure_ascii=False, indent=1)

# Calendario: 5 artículos al mes (meses 1-8) y revisión 4 meses después
MESES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre']
ORDEN = ['que-automatizar-primero','automatizar-facturas','calcular-roi-automatizacion','automatizacion-para-gestorias','contratar-consultoria-automatizacion',
 'automatizar-recordatorios-de-cobro','automatizacion-para-administradores-de-fincas','automatizacion-de-procesos-en-madrid','coste-tareas-manuales','mapear-un-proceso',
 'excepciones-en-automatizacion','make-vs-n8n-vs-power-automate','ocr-facturas','rgpd-en-automatizaciones','automatizar-excel',
 'reglamento-europeo-ia-pymes','ia-o-reglas','automatizar-presupuestos','automatizar-correo','mantenimiento-de-automatizaciones',
 'automatizacion-para-inmobiliarias','automatizar-crm-ventas','zapier-vs-make','errores-al-automatizar','ahorro-tiempo-vs-ahorro-real',
 'agentes-de-ia-para-empresas','automatizar-atencion-cliente','automatizar-gestion-documental','automatizacion-para-autonomos-y-micropymes','automatizar-informes',
 'automatizacion-para-ecommerce','whatsapp-business-automatizacion','automatizacion-para-clinicas','rpa-vs-api','automatizar-pedidos-e-inventario',
 'excel-power-query','inyeccion-de-instrucciones','rag-sobre-documentacion','webhooks-explicados','idempotencia-y-reintentos']
assert set(ORDEN) == set(ARTS) and len(ORDEN) == 40
cal = []
for n, s in enumerate(ORDEN):
    m = n // 5
    amp = 'Añadir ejemplo con captura propia, preguntas reales recibidas y enlaces a páginas nuevas; revisar precios y fechas'
    for mes, accion, detalle in [(m, 'Publicar', 'Revisar datos, fuentes y enlaces antes de publicar'), (m+4, 'Revisar y ampliar', amp)]:
        cal.append([mes+1, f'{MESES[mes]} 2027', accion, ARTS[s]['titulo'], f'/recursos/{s}/', ARTS[s]['cluster'], detalle, 'Pendiente'])
cal.sort(key=lambda r: (r[0], r[2] != 'Publicar'))

wb = Workbook()
H = PatternFill('solid', fgColor=C['tinta']); Z = PatternFill('solid', fgColor=C['papel'])
line = Side(style='thin', color='DDD8CF')
def hoja(ws, cab, filas, anchos, lista=None):
    ws.append(cab)
    for f in filas: ws.append(f)
    for i, a in enumerate(anchos, 1): ws.column_dimensions[ws.cell(1, i).column_letter].width = a
    for r in ws.iter_rows():
        for c in r:
            c.alignment = Alignment(vertical='top', wrap_text=True); c.border = Border(bottom=line)
            c.font = Font(name='Inter', size=9)
            if c.row == 1: c.fill = H; c.font = Font(name='Inter', size=9, bold=True, color='FFFFFF')
            elif c.row % 2 == 0: c.fill = Z
    ws.freeze_panes = 'B2'; ws.auto_filter.ref = ws.dimensions; ws.print_title_rows = '1:1'
    ws.page_setup.orientation = 'landscape'; ws.page_setup.paperSize = 9
    ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
    if lista:
        col, ops = lista
        dv = DataValidation(type='list', formula1=f'"{ops}"', allow_blank=True); ws.add_data_validation(dv); dv.add(f'{col}2:{col}{len(filas)+1}')

ws = wb.active; ws.title = 'Palabras clave'
cab = ['Palabra clave','Intención','URL objetivo','Clúster','Prioridad','Título SEO','Metadescripción','Enlaces internos','CTA','Estado','Fecha de revisión','Indicadores','Volumen','Competencia observada','Potencial']
import datetime as dt
filas = [[r['palabra_clave'], r['intencion'], r['url'], r['cluster'], r['prioridad'], r['titulo_seo'], r['metadescripcion'], '\n'.join(r['enlaces_internos']), r['cta'], r['estado'],
          dt.date.fromisoformat(r['fecha_revision']), r['indicadores'], r['volumen'], r['competencia_observada'], r['potencial']] for r in rows]
hoja(ws, cab, filas, [34,13,36,18,9,32,46,32,22,18,13,30,13,34,10], ('E', 'P1,P2,P3'))
for c in ws['K'][1:]: c.number_format = 'dd/mm/yyyy'
hoja(wb.create_sheet('Calendario 12 meses'), ['Mes nº','Mes','Acción','Artículo','URL','Clúster','Qué hacer','Estado'], cal, [8,16,17,46,48,22,60,12], ('H', 'Pendiente,En curso,Hecho'))
res = wb.create_sheet('Resumen', 0)
res.append(['Indicador', 'Valor'])
n = len(rows) + 1
for k, v in [('Palabras clave', f"=COUNTA('Palabras clave'!A2:A{n})"), ('Prioridad P1', f"=COUNTIF('Palabras clave'!E2:E{n},\"P1\")"),
             ('Prioridad P2', f"=COUNTIF('Palabras clave'!E2:E{n},\"P2\")"), ('Prioridad P3', f"=COUNTIF('Palabras clave'!E2:E{n},\"P3\")"),
             ('Publicaciones planificadas', f"=COUNTIF('Calendario 12 meses'!C2:C81,\"Publicar\")"), ('Revisiones planificadas', f"=COUNTIF('Calendario 12 meses'!C2:C81,\"Revisar y ampliar\")")]:
    res.append([k, v])
res.append(['Cómo leerlo', 'Sin volúmenes de búsqueda: no hay dato fiable. Potencial y prioridad son juicio propio. El mes 1 es el primero con la web publicada (fechas 2027 orientativas). Revisar con datos de Search Console a los 3 meses.'])
res.column_dimensions['A'].width = 30; res.column_dimensions['B'].width = 90
for r in res.iter_rows():
    for c in r:
        c.font = Font(name='Inter', size=10, bold=c.row == 1, color='FFFFFF' if c.row == 1 else '000000'); c.alignment = Alignment(vertical='top', wrap_text=True, horizontal='left')
        if c.row == 1: c.fill = H
res.page_setup.orientation = 'landscape'; res.page_setup.paperSize = 9; res.page_setup.fitToWidth = 1; res.sheet_properties.pageSetUpPr.fitToPage = True
# Inventario de artículos: medido sobre los .md en cada generación
cuerpos = {f.stem: f.read_text().split('\n---\n', 1)[1] for f in sorted((ROOT/'03_WEB/contenido/recursos').glob('*.md'))}
inv = []
for s, t in cuerpos.items():
    entrantes = sum(f'](/recursos/{s}/' in o for k, o in cuerpos.items() if k != s)
    inv.append([ARTS[s]['titulo'], f'/recursos/{s}/', ARTS[s].get('autor', ''), len(t.split()),
                len(re.findall(r'\]\(/', t)), entrantes, len(set(re.findall(r'https?://[^\s)]+', t))),
                dt.date.fromisoformat(ARTS[s]['fecha'])])
wa = wb.create_sheet('Artículos')
hoja(wa, ['Artículo','URL','Autor','Palabras','Enlaces internos','Artículos que lo enlazan','Fuentes externas','Fecha'], inv, [52,52,22,10,16,22,16,12])
for c in wa['H'][1:]: c.number_format = 'dd/mm/yyyy'
m = len(inv) + 1
for k, v in [('Artículos', f"=COUNTA('Artículos'!A2:A{m})"), ('Palabras en artículos', f"=SUM('Artículos'!D2:D{m})"),
             ('Palabras por artículo (media)', f"=ROUND(AVERAGE('Artículos'!D2:D{m}),0)"), ('Artículos sin fuentes externas', f"=COUNTIF('Artículos'!G2:G{m},0)")]:
    res.insert_rows(res.max_row); r = res.max_row - 1
    res.cell(r, 1, k); res.cell(r, 2, v)
    for c in res[r]: c.font = Font(name='Inter', size=10); c.alignment = Alignment(vertical='top', wrap_text=True, horizontal='left')
for _ws in wb.worksheets:  # impresión: apaisado, a lo ancho de una página, cabecera repetida
    _ws.page_setup.orientation = 'landscape'; _ws.page_setup.paperSize = 8 if _ws.max_column > 12 else 9
    _ws.sheet_properties.pageSetUpPr.fitToPage = True; _ws.page_setup.fitToWidth = 1; _ws.page_setup.fitToHeight = 0
    _ws.print_title_rows = _ws.print_title_rows or '1:1'
wb.save(ROOT/'04_SEO/plan-seo.xlsx')
print(len(rows), 'palabras;', len(cal), 'filas de calendario;', len({r['url'] for r in rows}), 'URL')
