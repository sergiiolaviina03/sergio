# Contrato entre bloques (leer antes de producir nada)
Leer también `../CLAUDE.md`, `datos/negocio.json`, `datos/marca.json`, y la cabecera de `lib/docgen.py` y `lib/deckgen.py`.
Cada bloque escribe SOLO en sus carpetas. No hacer `git add/commit/push`. No editar `_sistema/lib` ni `_sistema/datos` (pedir el cambio en el informe final).

## URLs de la web (todas con / final)
/ · /nosotros/ · /servicios/ · /servicios/{auditoria-de-procesos,automatizacion-a-medida,inteligencia-artificial,agentes-ia,rpa,integraciones-api,procesamiento-documental,formacion,mantenimiento}/
/soluciones/ (catálogo filtrable) · /soluciones/{slug de automatización}/ · /departamentos/ · /departamentos/{id}/ · /sectores/ · /sectores/{slug}/
/tecnologias/ · /tecnologias/{make,n8n,power-automate,zapier}/ · /metodologia/ · /precios/ · /demos/ · /demos/{slug}/
/herramientas/ · /herramientas/{calculadora-ahorro,calculadora-roi,madurez-digital,potencial-automatizacion,indice-noda,diagnostico-inicial,selector,comparador,estimador}/
/casos/ · /recursos/ · /recursos/{slug}/ · /preguntas-frecuentes/ · /contacto/ · /diagnostico/ · /presupuesto/ · /gracias/ · /seguridad/
/legal/{aviso-legal,privacidad,cookies}/ · /404.html

## Departamentos (id)
administracion, correo, atencion-cliente, ventas, marketing, rrhh, operaciones, datos, ia, integraciones

## Sectores (slug)
gestorias, asesorias-fiscales-laborales, despachos-profesionales, inmobiliarias, clinicas, clinicas-dentales, academias, centros-educativos, restaurantes, hoteles, ecommerce, comercios, logistica, transporte, constructoras, mantenimiento, agencias-marketing, servicios-profesionales, talleres, concesionarios, seguros, distribuidores, industria, administradores-fincas, seleccion-personal

## Demostraciones (NN-slug)
01-facturas, 02-correos, 03-presupuestos, 04-informes-excel, 05-duplicados, 06-incidencias, 07-asistente-documental, 08-crm, 09-conciliacion, 10-tareas-admin, 11-formularios, 12-informe-direccion, 13-inventario, 14-aprobaciones, 15-agente

## 05_CATALOGO_AUTOMATIZACIONES/datos/catalogo.json
{"departamentos":[{"id","nombre","resumen"}],
 "automatizaciones":[{"id":"ADM-01","slug","nombre","departamento","sectores":[slug|"todos"],"tecnologias":[],"complejidad":"baja|media|alta",
 "problema","manual","automatizado","flujo":[{"tipo":"inicio|paso|humano|ok|fin","texto"}],"herramientas":[],"requisitos":[],"entradas":[],"salidas":[],
 "validaciones":[],"excepciones":[],"humano","riesgos":[],"coste":{"implantacion_desde":0,"implantacion_hasta":0,"mensual_terceros_desde":0,"mensual_terceros_hasta":0},
 "plazo_dias":[min,max],"hipotesis":{"ops_mes":0,"min_manual":0,"min_automatizado":0,"coste_hora":0},"indicadores":[],"ampliaciones":[],"ejemplo",
 "demo":null|"NN-slug","indice":{"frecuencia":1,"tiempo":1,"volumen":1,"errores":1,"estabilidad":1,"datos":1,"retorno":1,"complejidad":1,"riesgo":1}}]}
El ahorro en horas, euros y el Índice NODA se CALCULAN desde estos datos; no se escriben a mano.

## 05_CATALOGO_AUTOMATIZACIONES/datos/sectores.json
{"sectores":[{"slug","nombre","resumen","problemas":[],"oportunidades":[],"automatizaciones":[ids],"propuesta_valor","demos":["NN-slug"],"mensaje_comercial","argumento_economico","limitaciones":[],"regulado":false}]}

## 06_LABORATORIO/resumen.json
{"demos":[{"slug":"NN-slug","nombre","problema","que_hace","entrada","resultado","cifras":[{"n","t"}],"limitaciones":[],"capturas":["07_CAPTURAS_REALES/laboratorio/x.png"],"video":null|ruta}]}

## Artículos: 03_WEB/contenido/recursos/{slug}.md
Formato docgen + cabecera: titulo (≤60), slug, descripcion (≤155), categoria (guia|tutorial|comparativa|sector|seguridad|negocio), cluster, keyword, intencion, fecha, relacionados (slugs separados por coma). Sin # H1 en el cuerpo (empezar en ##). Enlaces internos con rutas absolutas del sitio.
Slugs (40):
A (procesos y negocio): que-automatizar-primero, calcular-roi-automatizacion, coste-tareas-manuales, mapear-un-proceso, excepciones-en-automatizacion, ahorro-tiempo-vs-ahorro-real, contratar-consultoria-automatizacion, errores-al-automatizar, mantenimiento-de-automatizaciones, automatizacion-para-autonomos-y-micropymes, automatizar-facturas, automatizar-recordatorios-de-cobro, automatizar-presupuestos, automatizar-excel, automatizar-informes, automatizar-correo, automatizar-atencion-cliente, automatizar-crm-ventas, automatizar-gestion-documental, automatizar-pedidos-e-inventario
B (tecnología, IA, sectores): make-vs-n8n-vs-power-automate, zapier-vs-make, rpa-vs-api, ia-o-reglas, agentes-de-ia-para-empresas, rag-sobre-documentacion, ocr-facturas, inyeccion-de-instrucciones, rgpd-en-automatizaciones, reglamento-europeo-ia-pymes, idempotencia-y-reintentos, webhooks-explicados, whatsapp-business-automatizacion, excel-power-query, automatizacion-para-gestorias, automatizacion-para-inmobiliarias, automatizacion-para-clinicas, automatizacion-para-ecommerce, automatizacion-para-administradores-de-fincas, automatizacion-de-procesos-en-madrid
