---
titulo: Informe ejecutivo
subtitulo: Qué hay, qué está probado, qué falta y qué tienes que hacer
tipo: Informe
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
---
# En una página
Nodavecta tiene web, identidad, catálogo, laboratorio de demostraciones, documentación, presentaciones, modelo financiero y sistema de gestión. **Todavía no puede vender**: faltan dominio, contacto, titular, alta fiscal y revisión jurídica.

> [!AVISO] La revisión independiente concluye que hoy una pyme no contrataría: no hay persona visible, ni forma de contacto, ni dominio propio. Es lo primero que hay que resolver.

## Qué se ha creado
| Área | Contenido | Carpeta |
|---|---|---|
| Identidad | Logotipos, favicon, iconos, papelería, plantillas y manual | 02_IDENTIDAD_CORPORATIVA |
| Web | 253 páginas, 9 herramientas, 3 demos interactivas, 3 formularios | 03_WEB |
| SEO | 198 palabras clave, documento maestro, calendario de 12 meses, 40 artículos | 04_SEO, 03_WEB/contenido |
| Catálogo | 118 automatizaciones y 25 sectores | 05_CATALOGO_AUTOMATIZACIONES |
| Laboratorio | 15 demos funcionales, 3 flujos n8n, capturas y 3 vídeos | 06_LABORATORIO, 07_CAPTURAS_REALES |
| Comercial | 15 publicaciones, ventas, mensajes y 30 publicaciones de LinkedIn | 08 y 13 |
| Presentaciones | 38 presentaciones, 362 diapositivas con notas | 09_PRESENTACIONES |
| Entrega a clientes | 17 plantillas y 17 ejemplos ficticios | 11_PLANTILLAS_CLIENTES |
| Operación | 16 manuales y aplicación local de CRM y proyectos | 10 y 12 |
| Negocio | Informe de mercado, modelo financiero a 36 meses | 01 y 14 |
| Legal y lanzamiento | Contratos y políticas modelo, alojamiento y guía de publicación | 15 y 16 |

## Qué se ha mejorado y sustituido
| Versión inicial | Ahora |
|---|---|
| Unas 30 páginas, sin probar en navegador | 253 páginas probadas en navegador |
| Una demo de 4 facturas | 15 demos con pruebas, registro y excepciones |
| Documentos de pocas páginas | Publicaciones con índice, diagramas y capturas reales |
| Identidad verde y lima | Identidad nueva: cobalto es automático, naranja es decisión humana |
| Diagnóstico 290 €, piloto 790 €, proyecto 1.950 € | 550 €, desde 1.900 € y desde 5.200 € |

La versión inicial está íntegra en `18_ARCHIVO_VERSION_ANTERIOR`.

## Qué se ha probado
| Prueba | Resultado |
|---|---|
| Laboratorio | 59 de 59 pruebas |
| Sistema interno | 15 de 15 pruebas |
| Cálculos de la web | 15 de 15; recorrido en navegador 29 de 29 |
| Enlaces y metadatos de la web | 0 errores |
| Accesibilidad (axe) | Sin reglas incumplidas en las páginas analizadas |
| Lighthouse, 8 páginas, móvil y escritorio, en local | Rendimiento 98–100; accesibilidad, buenas prácticas y SEO 100 |
| Excel | Sin errores de fórmula tras recalcular en LibreOffice |
| n8n | Los 3 flujos se importan; los manuales y el webhook se ejecutan |

Lighthouse se midió en local sobre una versión de producción con datos ficticios, no en un alojamiento real.

## Limitaciones
- No se ha probado en Safari, Firefox, móviles reales, lectores de pantalla, Microsoft Word ni PowerPoint.
- La revisión visual de documentos fue por muestra, no página a página.
- Las demos usan datos sintéticos, no leen documentos escaneados y no usan un modelo de lenguaje.
- No hay flujos para Make ni Power Automate.
- Los precios no están validados con clientes. Piloto y proyecto superan las referencias publicadas encontradas.
- La recuperación mediana estimada en el catálogo es de unos 14 meses; con 120 € al mes de mantenimiento, unos 24.
- Varias demos no recuperan la inversión por sí solas: conviene venderlas por control y errores, o agrupadas.
- Los tratamientos se mezclan: tú, vosotros y usted.
- Algunas presentaciones tienen letra pequeña en tablas y capturas, y las 25 sectoriales comparten estructura.
- El escenario financiero ambicioso no es viable para una sola persona.
- Los 40 artículos son breves (unas 900–1.100 palabras) y necesitan lectura editorial.
- No se pudo consultar OEPM, TMview ni EUIPO: el acceso fue rechazado o bloqueado.

## Servicios externos y credenciales
Las demos básicas no necesitan ninguno. Para clientes reales: proveedor de modelos de lenguaje, OCR, cuentas de automatización, APIs de sus sistemas y WhatsApp Business. Para la web: dominio, alojamiento, formularios y correo.

## Acciones legales y administrativas
1. Comprobar la marca y registrar el dominio.
2. Alta de actividad con una gestoría y seguro de responsabilidad civil.
3. Revisión jurídica de contratos, textos legales y encargo de tratamiento.

La lista completa está en `PENDING_EXTERNAL_ACTIONS.md`.

## Cómo empezar a vender
1. Pon tu nombre, trayectoria y contacto en «Quiénes somos».
2. Resuelve dominio, correo y alta fiscal.
3. Ensaya las demos de facturas, correos y aprobaciones.
4. Elige un solo sector y sigue el plan de 30 días de `13_VENTAS`.
5. Busca un primer piloto que acepte medirse antes y después.

## Cómo publicar la web
Sigue `16_LANZAMIENTO/manual-de-publicacion.pdf`. Recomendado: Cloudflare Pages; alternativa: Netlify. Rellena los datos reales y ejecuta `03_WEB/configurar.py`, que se niega a generar producción si faltan.

## Coste de puesta en marcha, primer año
| Escenario | Importe |
|---|---|
| Solo presencia: dominio, alojamiento y un buzón | 19,55 € más impuestos |
| Autónomo con marca en 2 clases y cuota reducida | 1.190,27 €, más MEI, IVA y partidas sin precio |

Sin precio todavía: gestoría, revisión jurídica, seguro, licencias, equipo y publicidad. Detalle y fuentes en `16_LANZAMIENTO`.
