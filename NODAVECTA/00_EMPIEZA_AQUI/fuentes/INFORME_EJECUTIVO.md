---
titulo: Informe ejecutivo
subtitulo: Qué hay, qué está probado, qué falta y qué tienes que hacer
tipo: Informe
version: 2.0
fecha: 2026-12-29
clasificacion: Interno
---
# En una página
Nodavecta tiene web, identidad, catálogo, laboratorio de demostraciones, documentación, presentaciones, modelo financiero y sistema de gestión. **Todavía no puede vender**: faltan dominio, contacto, titular, alta fiscal y revisión jurídica.

> [!AVISO]
> Una auditoría independiente dio **72 sobre 100** de media en 20 áreas. Ningún área llega a 95. Después se corrigieron parte de sus defectos, y esas correcciones no se han vuelto a puntuar.

## Qué se ha creado
| Área | Contenido | Carpeta |
|---|---|---|
| Identidad | Logotipos, favicon, iconos, papelería, plantillas y manual | 02_IDENTIDAD_CORPORATIVA |
| Web | 253 páginas, 9 herramientas, 3 demos interactivas, 3 formularios | 03_WEB |
| SEO | 198 palabras clave, documento maestro, calendario de 12 meses, 40 artículos | 04_SEO, 03_WEB/contenido |
| Catálogo | 118 automatizaciones y 25 sectores | 05_CATALOGO_AUTOMATIZACIONES |
| Laboratorio | 15 demos funcionales, 3 flujos n8n, capturas y 3 vídeos | 06_LABORATORIO, 07_CAPTURAS_REALES |
| Comercial | 15 publicaciones, ventas, mensajes y 30 publicaciones de LinkedIn | 08 y 13 |
| Presentaciones | 38 presentaciones, 374 diapositivas con notas | 09_PRESENTACIONES |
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
| Laboratorio | 70 de 70 pruebas |
| Sistema interno | 20 de 20 pruebas |
| Cálculos de la web | 15 de 15; recorrido en navegador 31 de 31 |
| Enlaces y metadatos de la web | 253 páginas, 0 errores |
| Accesibilidad (axe) | Sin reglas incumplidas |
| Lighthouse en local | Rendimiento, accesibilidad y buenas prácticas 100; SEO 66–69 en la versión de prueba porque lleva noindex |
| Modelo financiero | 2.657 comprobaciones, sin discrepancias |
| Presentaciones | 374 diapositivas sin incidencias del comprobador |

## Puntuación independiente
| Área | Nota |
|---|---|
| Identidad corporativa / Diseño web / Experiencia de usuario | 75 / 79 / 79 |
| Conversión comercial / SEO técnico / SEO editorial | 56 / 87 / 73 |
| Contenido / Automatizaciones / Demostraciones | 76 / 80 / 80 |
| Capturas / PDF / Word | 75 / 70 / 67 |
| PowerPoint / Excel / Estrategia comercial | 62 / 75 / 70 |
| Modelo de negocio / Metodología / Seguridad | 65 / 77 / 73 |
| Mantenibilidad / Preparación para el lanzamiento | 73 / 39 |

## Limitaciones
- No se ha probado en Safari, Firefox, móviles reales, lectores de pantalla, Microsoft Word, PowerPoint ni Excel.
- Los precios no están validados con clientes. No hay clientes ni proyectos reales.
- Las demos usan datos sintéticos, no leen documentos escaneados y no usan un modelo de lenguaje.
- Las guías de Make y Power Automate son de montaje, no flujos importables.
- La recuperación mediana estimada en el catálogo es de unos 14 meses; con 120 € al mes de mantenimiento, unos 24.
- Las 25 presentaciones sectoriales comparten esqueleto.
- No se pudo consultar OEPM, TMview ni EUIPO.

## Servicios externos y credenciales
Las demos básicas no necesitan ninguno. Para clientes reales: proveedor de modelos de lenguaje, OCR, cuentas de automatización, APIs de sus sistemas y WhatsApp Business. Para la web: dominio, alojamiento, formularios y correo.

## Acciones legales y administrativas
1. Comprobar la marca y registrar el dominio.
2. Alta de actividad con una gestoría y seguro de responsabilidad civil.
3. Revisión jurídica de contratos, textos legales y encargo de tratamiento.

La lista completa está en `PENDING_EXTERNAL_ACTIONS.md`.

## Cómo empezar a vender
Sigue `00_EMPIEZA_AQUI/EMPIEZA_AQUI.pdf`.

## Cómo publicar la web
Sigue `16_LANZAMIENTO/manual-de-publicacion.pdf`. Recomendado: Cloudflare Pages; alternativa: Netlify. Rellena los datos reales y ejecuta `03_WEB/configurar.py`, que se niega a generar producción si faltan.

## Coste de puesta en marcha, primer año
| Escenario | Importe |
|---|---|
| Solo presencia: dominio, alojamiento y un buzón | 19,55 € más impuestos |
| Autónomo con marca en 2 clases y cuota reducida | 1.190,27 €, más MEI, IVA y partidas sin precio |

Sin precio todavía: gestoría, revisión jurídica, seguro, licencias, equipo y publicidad. Detalle y fuentes en `16_LANZAMIENTO`.
