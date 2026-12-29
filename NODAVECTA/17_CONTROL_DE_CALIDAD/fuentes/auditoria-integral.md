---
titulo: Auditoría integral externa
subtitulo: Veinte áreas puntuadas con evidencia propia
tipo: Informe de auditoría
version: 1.0
fecha: diciembre de 2026
clasificacion: Uso interno
---

## Veredicto

**Media de las 20 áreas: 72 sobre 100.** La construcción técnica es sólida: la regeneración completa y todas las comprobaciones automáticas pasan. No está listo para lanzar: faltan las acciones externas, el manual de publicación manda subir la versión de prueba, cambiar correo o nombre en el fichero central no actualiza buena parte de los documentos, el informe ejecutivo describe un estado que ya no existe y los ZIP entregables están desfasados.

| Comprobación transversal | Resultado |
|---|---|
| Tratamiento de tú | Correcto en lo muestreado. El comprobador marca 20 casos, casi todos falsos positivos. «vosotros» y «usted» aparecen en el informe ejecutivo al describir un problema ya superado |
| Sergio Laviña Pérez como cara visible, sin biografía inventada | Correcto: nombre, cargo «Al frente de Nodavecta» y monograma, sin trayectoria ni foto |
| Su correo personal en algún archivo | No aparece. Búsqueda por patrón en ficheros, interior de ZIP, DOCX y XLSX y texto de los PDF |
| Clientes o cifras inventados | No se ha detectado ningún cliente. Los ejemplos se declaran ficticios o hipotéticos |
| Guía `00_EMPIEZA_AQUI` | No es exacta (ver «Guía de inicio») |

## Las 20 notas

«Máximo aquí» es 100 menos el peso de los criterios que exigen una acción externa.

| Área | Nota | Máximo aquí | ¿Llega a 95 sin acción externa? |
|---|---|---|---|
| Identidad corporativa | 75 | 90 | No |
| Diseño web | 79 | 90 | No |
| Experiencia de usuario | 79 | 90 | No |
| Conversión comercial | 56 | 80 | No |
| SEO técnico | 87 | 90 | No |
| SEO editorial | 73 | 90 | No |
| Calidad del contenido | 76 | 100 | Sí |
| Automatizaciones funcionales | 80 | 90 | No |
| Demostraciones | 80 | 90 | No |
| Capturas reales | 75 | 100 | Sí |
| Documentación PDF | 70 | 100 | Sí |
| Documentación Word | 67 | 85 | No |
| Presentaciones PowerPoint | 62 | 85 | No |
| Herramientas Excel | 75 | 90 | No |
| Estrategia comercial | 70 | 85 | No |
| Modelo de negocio | 65 | 80 | No |
| Metodología | 77 | 85 | No |
| Seguridad | 73 | 85 | No |
| Mantenibilidad | 73 | 100 | Sí |
| Preparación para el lanzamiento | 39 | 60 | No |

## Defectos graves

1. **El manual de publicación lleva a publicar la versión de prueba.** `16_LANZAMIENTO/fuentes/manual-de-publicacion.md`, apartados 2 y 3, manda generar y subir `03_WEB/publicar`, que tiene `noindex` y no envía formularios. `10_DOCUMENTACION_TECNICA/fuentes/publicacion-web.md` hace lo mismo y ninguno explica `configurar.py`. La guía solo lo parchea con un aviso.
2. **Los datos no salen de una sola fuente.** En una copia sustituí correo, teléfono, nombre y dominio en `_sistema/datos/negocio.json` y ejecuté `construir.py` (salida 0). Nueve PDF siguen con `[EMAIL DE CONTACTO]` o `[TELÉFONO]`: catálogo general, mantenimiento, contratación, preguntas frecuentes, dossier, plantillas de ventas, contrato, encargo y registro de actividades. El nombre nuevo no llega a documentos, presentaciones ni web. El dominio y la tarjeta sí cambian. El paso 3 de la guía promete lo contrario.
3. **Informe ejecutivo falso hoy.** `00_EMPIEZA_AQUI/fuentes/INFORME_EJECUTIVO.md` dice que no hay persona visible (línea 12), 362 diapositivas (son 374), 59 pruebas de laboratorio (son 70), tratamientos mezclados (línea 62), SEO 100 en Lighthouse (la versión de prueba da 66 a 69) y pide poner tu nombre en «Quiénes somos» (ya está).
4. **ZIP desfasados.** En `_paquetes/` el paquete completo, el comercial, el técnico, el de laboratorio, el web, el de identidad y el kit no coinciden con los archivos actuales. El `06_LABORATORIO/01-facturas/motor.py` empaquetado es anterior al aislamiento de la lectura de PDF, así que se entregaría código menos seguro. Además incluyen `crm.db`, que el empaquetador actual ya excluye.

## Evidencia propia

| Prueba | Resultado |
|---|---|
| `python3 _sistema/construir.py --solo-comprobar` | Salida 0. Laboratorio 70, sistema 20, catálogo 118 fichas y 25 sectores, plantillas 238, finanzas 2.657 sin discrepancias, web 253 páginas y 17.577 enlaces, cálculo 15 de 15, 374 diapositivas sin incidencias |
| `construir.py --sin-capturas` completo, en copia | Salida 0 |
| Pruebas de navegador `e2e.js` | 31 de 31 |
| axe-core, 253 páginas a dos anchos | 506 análisis, 0 incumplimientos |
| Lighthouse, 8 páginas, móvil y escritorio, local | Rendimiento, accesibilidad y buenas prácticas 100; SEO 66 a 69 solo por `noindex`; LCP 0,2 a 0,9 s; CLS hasta 0,005 |
| html-validate | Sin errores |
| Metadatos de 252 páginas | Sin duplicados, un H1 por página, títulos hasta 60 y descripciones hasta 160 caracteres |
| `configurar.py` con datos ficticios, en copia | Genera 253 páginas sin marcadores ni `noindex` |
| Laboratorio en marcha con peticiones hostiles | Host ajeno 400, recorrido de rutas 404, POST sin testigo 404, CSP y cabeceras presentes |
| `empaquetar.py`, en copia | Genera los 7 ZIP |

## Evidencia y faltas por área

Cada nota indica los puntos por criterio en el orden de la rúbrica.

### Identidad, diseño y experiencia

- **Identidad, 75** (25, 21, 14, 9, 6, 0). Logotipos en SVG y PNG, favicon, iconos, patrones y redes, todos vistos en PNG. Contraste y tamaños mínimos en el manual de marca. Tarjeta y firma muestran marcadores de correo y teléfono. El monograma es correcto pero genérico. `verificacion-nombre.pdf` declara sin consultar OEPM, TMview y EUIPO.
- **Diseño web, 79** (32, 15, 19, 13, 0). 48 renders de 16 páginas a 390, 768 y 1440 píxeles: jerarquía clara y componentes coherentes. Faltan Safari, Firefox y móviles reales.
- **Experiencia de usuario, 79** (22, 23, 26, 8, 0). Navegación, formularios y herramientas pasan e2e; axe sin fallos. El teclado y el foco no se han recorrido a mano en todas las pantallas. Sin prueba con usuarios.

### Conversión y SEO

- **Conversión, 56** (20, 10, 13, 13, 0). Persona visible, pero sin correo ni teléfono publicables y sin reserva de cita detrás de «Reservar conversación». Los casos explican cuándo no compensa. Sin referencias ni medición.
- **SEO técnico, 87** (28, 14, 25, 20, 0). Canonical, sitemap de 251 direcciones, robots, datos estructurados veraces y 404. `nodavecta.es` no resuelve: nada medido en producción.
- **SEO editorial, 73** (21, 23, 17, 12, 0). 40 artículos de 1.373 a 1.625 palabras, con poca repetición literal y fuentes oficiales en 30. Dos leídos a fondo y el resto por patrones. Sin volúmenes ni posiciones.

### Contenido, automatizaciones, demos y capturas

- **Calidad del contenido, 76** (24, 15, 19, 13, 5). Muestra de 30 afirmaciones correctas: 9 recuentos (fichas, sectores, presentaciones, diapositivas, demos, artículos, páginas y pruebas), 10 precios que coinciden con la web, 5 datos normativos (RD 238/2026 y Orden HAC/1028/2026 en el BOE, plazos de 2027 y 2028, Verifactu 2028 y su convalidación, contrastada con fuentes secundarias) y 6 cálculos. Restan el informe ejecutivo, la promesa falsa de la guía y la repetición de fichas y presentaciones sectoriales. El artículo 50 del Reglamento de IA no se ha contrastado.
- **Automatizaciones, 80** (30, 23, 19, 8, 0). Pruebas en verde con entradas corruptas, bombas PDF y XLSX, idempotencia y revisión humana. Para n8n existe el registro `06_LABORATORIO/n8n/verificacion.json` (7 de 7), que no he vuelto a ejecutar. Make y Power Automate son solo guías. Ningún sistema real.
- **Demostraciones, 80** (38, 19, 23, 0). 15 demos cubiertas por pruebas, con entrada, resultado, excepciones y registro. La interfaz es sobria y densa en tablas. Sin documentos reales.
- **Capturas, 75** (28, 19, 20, 8). Capturas del laboratorio y del sistema vistas en hoja de contactos; existen guiones de captura, pero no los he reejecutado y los 6 vídeos no se han visto. Texto pequeño al insertarlas en guías y diapositivas.

### Documentos y hojas de cálculo

- **PDF, 70** (21, 30, 15, 4). 135 PDF y 951 páginas vistos a tamaño miniatura. Sin tablas rotas ni texto cortado apreciables. Páginas casi vacías en `EMPIEZA_AQUI.pdf` 4 a 11, `catalogo-detallado-automatizaciones.pdf` 41, 42, 136, 179 y 200, y `manual-de-marca.pdf` 7 y 11. De 157 enlaces externos distintos, 49 apuntan a `nodavecta.es`, que aún no existe.
- **Word, 67** (23, 26, 18, 0). 100 documentos convertidos con LibreOffice y 8 revisados con la vista. 99 usan estilos de título y solo 7 llevan índice. Portada distinta a la del PDF y fuentes Inter sin incrustar. Difieren en páginas el informe de mercado (7 y 11), el catálogo detallado (188 y 219) y el manual de ventas (7 y 9).
- **PowerPoint, 62** (15, 27, 10, 10, 0). 38 presentaciones, 374 diapositivas y 374 con notas; texto entre 12,2 y 22 puntos. La matriz «Qué se mira primero y qué después» escala los ejes al mínimo y máximo, sin escala ni cuadrantes, y puede contradecir la clasificación (`sector-clinicas-dentales`, diapositiva 8). Las 25 sectoriales comparten esqueleto y las demos no son del sector: una clínica ve presupuestos de reformas. Tablas pequeñas en `demostraciones-tecnicas`, diapositivas 14, 17 y 25.
- **Excel, 75** (36, 23, 16, 0). Modelo de 23 hojas con validaciones, formatos condicionales, 4 gráficos y verificación independiente en Python. Sin protección de hojas, fórmulas sin valores guardados (una vista previa sin recálculo las muestra vacías) e impresión ilegible en los libros de catálogo y SEO.

### Negocio, método, seguridad y entrega

- **Estrategia comercial, 70** (38, 16, 16, 0). Cliente ideal, guiones, objeciones, plan y cumplimiento de comunicaciones. El escenario ambicioso llega al 192 % de tu capacidad y depende de colaboradores. Sin validar.
- **Modelo de negocio, 65** (32, 17, 16, 0). Costes, tres escenarios y sensibilidad visibles. Precios sin validar, piloto y proyecto por encima de las referencias publicadas y plazos de recuperación largos en el catálogo (mediana 14 meses, 24 con mantenimiento de 120 € al mes).
- **Metodología, 77** (37, 24, 16, 0). Cinco etapas con entregables y puertas; Índice NODA con anclas en los cinco niveles de los nueve criterios; el ejemplo suma 70 correctamente. Los 17 ejemplos de plantillas son ficticios. No aplicada.
- **Seguridad, 73** (34, 22, 17, 0). Web con CSP estricta, laboratorio resistente a lo probado, sin claves detectadas, políticas completas. Restan los ZIP con código antiguo. Sin revisión jurídica ni técnica externa.
- **Mantenibilidad, 73** (27, 11, 22, 13). Una orden regenera y comprueba, pero no empaqueta. Fuente única incumplida. `PROGRESS.md` da por pendiente lo ya hecho y `QUALITY_ASSURANCE.md` remite a informes anteriores.
- **Preparación para el lanzamiento, 39** (19, 20, 0). La guía ordena bien los pasos, pero tiene los errores de abajo. `configurar.py` genera con datos ficticios; no hay alojamiento, dominio, correo, alta ni legal revisado.

## Guía de inicio

El archivo pedido como `00_EMPIEZA_AQUI/EMPIEZA_AQUI.md` no existe: el fuente está en `00_EMPIEZA_AQUI/fuentes/EMPIEZA_AQUI.md`.

| Lo que cita | Comprobación |
|---|---|
| `construir.py`, `--solo-comprobar`, `empaquetar.py` | Funcionan |
| `configurar.py`, `config.ejemplo.json` | Funcionan; la salida `produccion/` se crea al ejecutarlo |
| `centro-de-control.html` y sus 302 enlaces | Existen |
| `06_LABORATORIO/README.md`, `12_OPERACIONES/sistema`, `PENDING_EXTERNAL_ACTIONS.md`, `negocio.json` | Existen |
| `17_CONTROL_DE_CALIDAD/auditoria-integral.md` | Ruta errónea: el fuente está en `17_CONTROL_DE_CALIDAD/fuentes/` y el PDF y Word una carpeta arriba |
| Paso 3, «actualiza documentos, presentaciones, tarjeta y firma» | Falso en parte (defecto 2) |
| Paso 1, cambio de nombre | Falso: el nombre no se propaga |
| `python3 03_WEB/servir.py --dir 03_WEB/produccion` | El programa existe; no he servido la versión de producción |
| Portada y pie del PDF | Muestran `Versión "2.0"` con comillas |

## Qué falta para llegar a 95

### Corregible aquí, por prioridad

1. Reescribir manual de publicación y `publicacion-web` para `configurar.py` y `produccion/`.
2. Hacer que correo, teléfono y nombre salgan de `negocio.json` en todos los documentos, con una prueba que lo verifique; o corregir la guía.
3. Actualizar el informe ejecutivo, `PROGRESS.md` y `QUALITY_ASSURANCE.md`.
4. Regenerar los ZIP y añadir a `construir.py` una comprobación de que están al día.
5. Corregir la ruta de la auditoría y las comillas de versión en la guía.
6. Quitar las páginas casi vacías (guía, catálogo detallado, manual de marca).
7. Rehacer la matriz de las presentaciones sectoriales con escala fija y cuadrantes.
8. Dar a cada sector datos de demo propios y alguna diapositiva distinta.
9. Añadir índice a los Word largos e igualar portada y fuentes.
10. Ampliar capturas insertadas y tablas pequeñas; regenerar y revisar capturas y vídeos.
11. Proteger las hojas de cálculo, guardar valores calculados y ajustar la impresión.
12. Sustituir o marcar en los PDF los enlaces al dominio aún inexistente.

Con esto pueden llegar a 95 Calidad del contenido, Capturas, PDF y Mantenibilidad. Las otras dieciséis no, porque su máximo en este entorno es 90 o menos.

### Acción externa

| Acción | Áreas que desbloquea |
|---|---|
| Búsqueda de marca y registro del dominio | Identidad, preparación |
| Correo, teléfono y alta de actividad | Conversión, preparación |
| Publicar y medir en producción | SEO técnico y editorial, diseño |
| Probar en Safari, Firefox, móviles, Word, PowerPoint y Excel | Diseño, Word, PowerPoint, Excel |
| Usuarios, primeras conversaciones y clientes | Experiencia, conversión, demos, estrategia, modelo, método, automatizaciones |
| Revisión jurídica y de seguridad externa | Seguridad, preparación |

## Cobertura de la revisión

Inventario al empezar: 1.528 archivos sin contar `.git`.

| Tipo | Total | Revisado completo | Por muestreo | Sin revisar |
|---|---|---|---|---|
| HTML | 287 | 253 páginas web con pruebas automáticas | Vista humana de 16 | Resto de HTML |
| PDF | 169 | 135 vistos en miniatura | Algunas páginas ampliadas | 34 de laboratorio y archivo anterior |
| DOCX | 108 | Ninguno en Word | 100 convertidos, 8 vistos | 8 |
| PPTX | 41 | 38 vistas sus diapositivas en PDF | Recuento de notas | 3 |
| XLSX | 13 | 0 | Estructura; 4 vistos | Celda a celda |
| Markdown | 188 | Guía, informe, método y pendientes, entre otros | Búsquedas en el resto | La mayoría sin lectura íntegra |
| PNG, SVG, WEBP, MP4 | 290 | PNG de identidad | Capturas en hoja de contactos | SVG uno a uno y los vídeos |
| Python y JavaScript | 114 | 0 línea a línea | Ejecutados por las pruebas | Revisión de código completa |
| ZIP | 8 | 7 comparados con el árbol | | El ZIP de la versión anterior |
| JSON, CSV, EML, fuentes y resto | El resto | 0 | Puntual | Casi todo |

No se ha auditado `18_ARCHIVO_VERSION_ANTERIOR` más allá de la búsqueda de tu correo. `revision-externa.md` no se ha leído. Vi el encabezado de `web-resultados.md` cuando ya había hecho mis pruebas web y no lo he usado. No se ha modificado nada del proyecto salvo este informe y sus dos salidas; las pruebas que escriben se hicieron en una copia.

## Corregido después de puntuar (sin nueva puntuación)

Las notas de arriba **no cambian**: nadie independiente ha vuelto a puntuar.

- Manual de publicación y documentación técnica: ahora se publica `03_WEB/produccion/`, generada con `configurar.py`.
- Correo, teléfono y titular legal de `negocio.json` se insertan en documentos y presentaciones al regenerar. NIF, domicilio y el nombre del responsable siguen sin centralizar del todo.
- Sin enlaces al dominio propio en documentos mientras no esté registrado.
- Matrices sectoriales con cuadrantes, ejes relativos y explicación del número.
- Excel de catálogo y SEO preparados para imprimir a lo ancho de una página.
- Guía `EMPIEZA_AQUI` corregida e informe ejecutivo actualizado; paquetes ZIP regenerados.

Siguen sin corregir: páginas casi vacías en catálogo y manual de marca, esqueleto común de las presentaciones sectoriales, letra pequeña en algunas diapositivas, índices y portada en Word, y protección y valores guardados en Excel.
