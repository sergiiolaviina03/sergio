# Revisión externa (director de pyme y auditor de calidad)

Fecha: 2026-12-28. Alcance: comprobaciones automáticas sobre todos los archivos y revisión visual **por muestra** (no se ha mirado cada página).

## Lo comprobado y correcto
- Web reconstruida: `verificar.py` 253 páginas y 0 errores; `test_calculo.js` 15/15; `e2e.js` 29/29. Lighthouse no se ha repetido.
- Laboratorio 8/8 y sistema interno 15/15 (`pytest`, sobre una copia).
- Los PDF, DOCX, PPTX y XLSX se abren. Solo fallan tres ficheros dañados a propósito en las demos.
- Excel recalculado con LibreOffice: sin errores en catálogo (2.248 fórmulas), modelo financiero (5.032) y SEO (6). Las 116 celdas vacías del catálogo son marcas de veto condicionales.
- Centro de control regenerado: 304 enlaces, ninguno roto. Enlaces de los PDF a `nodavecta.es`: todos corresponden a páginas que existen en la web generada (ver hallazgo 1).
- Precios: no quedan 450/1.200/1.400/3.500 € como precios vigentes. Los 450 € que aparecen en la oferta son la formación.
- Recuperación recalculada: mediana 13,8 meses (24,0 con 120 €/mes); 63 de 118 entre 12 y 24 meses. Coincide con lo escrito.
- Búsqueda de clientes, certificaciones, colaboraciones o experiencia inventados en PDF y web: nada encontrado. Los ejemplos revisados están rotulados.
- Ortografía (hunspell es_ES sobre web y PDF de las carpetas 01-02, 08-09 y 11-16): sin erratas claras; lo marcado son tecnicismos, nombres y formas con pronombre.

## Hallazgos
| # | Hallazgo | Gravedad | Estado | Evidencia |
|---|---|---|---|---|
| 1 | Los PDF comerciales enlazan a `nodavecta.es`, dominio sin registrar según el propio proyecto. Si no se consigue, los documentos llevan a una web ajena o a nada | Crítica | Pendiente (titular) | `negocio.json` «dominio_provisional»; anotaciones de `catalogo-general-servicios.pdf` |
| 2 | Sin correo, teléfono, titular, NIF ni domicilio: el «siguiente paso» de los documentos imprime `[EMAIL DE CONTACTO]` y `[TELÉFONO]`; los formularios no envían | Crítica | Pendiente (titular) | Última página del dossier; `/contacto/` «Versión local» |
| 3 | No hay ninguna persona detrás: «Quiénes somos» no tiene nombre, trayectoria ni foto, y habla de «nosotros» y «consultora» | Alta | Pendiente (titular; no se puede inventar) | `/nosotros/` |
| 4 | Tres tratamientos distintos: web y presentaciones 01-02 de tú, el resto de presentaciones de vosotros, dossier, catálogo y algunos artículos de usted | Alta | Pendiente (decidir uno y reescribir) | «Puede calcularlo usted», «Traednos un libro», «Que decidas tú» |
| 5 | El dossier alteraba el lema («siguen siendo suyas») | Media | Corregido | `dossier-corporativo.md` |
| 6 | Menú móvil: el botón se veía como un guion, no como un menú | Media | Corregido | Captura a 390 px antes y después; `estilos.css` |
| 7 | Portada: «índice noda» en minúsculas | Media | Corregido | `paginas/inicio.py` |
| 8 | Informe SIMULADO: «16 h» en una diapositiva y 16,5 h en otra | Media | Corregido | `12-resultados-proyecto-SIMULADO` |
| 9 | Precio de Make: artículos y comparativa afirmaban «12 USD en pago mensual»; la página no lo aclara y el informe de mercado decía lo mismo | Media | Corregido | make.com/en/pricing |
| 10 | Informe de mercado: el apartado 9 llamaba «actuales» a los precios sustituidos | Baja | Corregido (título) | Apartado 9 |
| 11 | El mismo informe compara con becai, que publica precios con IVA, frente a los nuestros sin IVA | Baja | Pendiente | becai.eu; línea 116 del informe |
| 12 | Faltan `PROGRESS.md`, `QUALITY_ASSURANCE.md`, `CHANGELOG.md` e informe ejecutivo; el centro de control los omite sin avisar y no hay ZIP. `CLAUDE.md` manda leer `PROGRESS.md` | Media | Pendiente (puede estar en curso) | `generar_centro.py`; `ls` |
| 13 | Los tres casos de la web dan ahorro real negativo o mínimo (−120, −90, 70 €/mes) con implantaciones de 1.900 a 5.200 €. Es honesto, pero invita a no comprar | Alta (comercial) | Pendiente (decisión de negocio) | `/casos/` |
| 14 | Presentaciones con media diapositiva vacía, tablas y capturas de letra muy pequeña, sobre todo la 11; los 25 dosieres de sector repiten la misma plantilla | Media | Pendiente | Hojas de contacto de 01, 06, 09, 11 y sector-gestorias |
| 15 | La corporativa exhibe un «0» gigante de clientes | Media (comercial) | Pendiente | 01, diapositiva 11 |
| 16 | Páginas casi vacías por restos de índice o tabla | Baja | Pendiente | `dossier-sectores.pdf` págs. 3 y 5; manual de marca pág. 5 |
| 17 | El plan financiero «Ambicioso» exige hasta el 345 % de la capacidad del titular | Media | Pendiente | `modelo-financiero.xlsx`, Dashboard |

## Muestra de afirmaciones contrastadas (28-12-2026)
| Afirmación | Resultado |
|---|---|
| Verifactu aplazado al 6-10-2028 (RDL 43/2026) | Coincide (fuentes secundarias) |
| Convalidación el 22-12-2026 | Coincide (BOE-A-2026-27040) |
| RD 238/2026, factura electrónica | Coincide |
| Orden HAC/1028/2026 | Coincide (AEAT) |
| 6-10-2027 para más de 8 M€ | Coincide (AEAT) |
| INE: IA en 33,6 % y 21,4 % | Coincide |
| DIRCE: 3.356.719 empresas; Madrid 536.548 | Coincide |
| Reglamento (UE) 2026/1744, publicado 24-7-2026 | Coincide |
| Alto riesgo: 2-12-2027 y 2-8-2028 | Coincide |
| Artículo 4: medidas de apoyo, sin nivel exigido | Coincide (fuente secundaria) |
| Política de WhatsApp de 1-1-2026 y ventana de 24 h | Coincide |
| AEPD, orientaciones sobre IA agéntica | Coincide (18-2-2026) |
| n8n 20 € y 50 € | Coincide |
| Zapier desde 19,99 USD anual | Coincide |
| Power Automate 13 € y 130 € | Coincide |
| Make Core 12 USD | Coincide el importe; la periodicidad no (hallazgo 9) |
| becai 390 €, 79/179/399 € | Coincide (con IVA) |
| Flowmatic, mantenimiento de agencia 50-150 € | Coincide |

## Valoración franca
**¿Parece una empresa profesional?** En forma, sí: web rápida y sobria, identidad coherente, precios con exclusiones, demos que funcionan. Bastante por encima de lo habitual en un proveedor pequeño. Pero parece un proyecto muy bien preparado, no todavía una empresa: no hay nadie, no hay cómo contactar y el dominio no es suyo.

**¿Confiaría una pyme?** Hoy no contrataría: no puedo llamar, no sé quién responde ni con qué nombre facturará, y no hay una sola referencia. Con los hallazgos 1-3 resueltos, pagaría como mucho un diagnóstico de 550 €. No firmaría un proyecto de 5.200 € cuando los propios ejemplos no lo amortizan.

**Qué mejoraría considerablemente, por orden:**
1. Poner una persona real, con trayectoria verificable, y contacto directo.
2. Registrar el dominio antes de enviar un solo PDF.
3. Conseguir un primer piloto con un cliente dispuesto a ser referencia, medido antes y después.
4. Un solo tratamiento en todo.
5. Un caso de ejemplo donde sí compense, con supuestos a la vista, junto a otro donde no.
6. Reducir material: un dossier, una presentación comercial y una por sector prioritario. El volumen actual es difícil de mantener (normativa y precios caducan) y huele a generado en serie.
