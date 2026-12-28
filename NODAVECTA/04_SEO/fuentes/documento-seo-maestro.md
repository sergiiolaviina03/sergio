---
titulo: Documento maestro de SEO
subtitulo: Arquitectura, SEO técnico, local, buscadores con IA y medición
tipo: Guía
version: 1.1
fecha: 2026-12-28
clasificacion: Interno
aviso: Sin volúmenes de búsqueda ni promesas de posiciones.
---
## 1. Objetivo y principios

Atraer a responsables de pymes con un problema de proceso concreto y llevarlos a una conversación. Se mide en contactos cualificados, no en visitas.

1. Cada página responde a una intención distinta.
2. Contenido propio: proceso, excepciones, hipótesis, coste y cuándo no automatizar.
3. Nada de casos, reseñas, cifras o certificaciones inventadas.
4. Sin páginas clonadas por ciudad o sector.

Material de trabajo: `04_SEO/plan-seo.xlsx` (palabras clave y calendario) y `04_SEO/datos/keywords.json`.

> [!AVISO] Límite de la investigación
> No hay herramienta de volúmenes ni datos de Search Console. La competencia se observó a mano el 28-12-2026 con un buscador que opera desde Estados Unidos; hay que repetirla desde España antes de priorizar en firme.

## 2. Arquitectura: pilares y clústeres

| Pilar | Página pilar | Apoyos | Conversión |
|---|---|---|---|
| Qué automatizar y cuánto rinde | /metodologia/ | priorización, ROI, coste manual, mapear, excepciones, herramientas de cálculo | /diagnostico/ |
| Servicios | /servicios/ | nueve servicios, mantenimiento, contratación | /presupuesto/ |
| Procesos | /soluciones/ y /departamentos/ | artículos de facturas, cobros, correo, CRM, informes; demos | /contacto/ |
| Sectores | /sectores/ | gestorías, administradores de fincas, inmobiliarias, ecommerce, clínicas | /diagnostico/ |
| Tecnología | /tecnologias/ | comparativas, APIs, webhooks, idempotencia | /herramientas/comparador/ |
| IA, seguridad y cumplimiento | /seguridad/ | agentes, RAG, RGPD, Reglamento de IA, inyección de instrucciones | /contacto/ |
| Local | artículo de Madrid | precios, contratación | /contacto/ |

Reglas de enlazado:

1. Todo artículo enlaza a su pilar, a dos o tres relacionados y a una página de conversión.
2. Cada página de sector o departamento enlaza a soluciones y demos que existan.
3. El texto del enlace describe el destino.
4. Ninguna página importante a más de tres clics de la portada.

Riesgo de canibalización: parejas como «artículo de gestorías» y «/sectores/gestorias/». La página de sector vende la propuesta; el artículo explica cómo hacerlo. Si Search Console muestra que compiten por la misma consulta, unir o diferenciar.

## 3. Orden de trabajo

1. **Antes de publicar:** portada, servicios, precios, diagnóstico, metodología, seguridad y legales.
2. **P1:** artículos y sectores de gestorías y administradores de fincas, ROI, facturas y cobros.
3. **P2:** resto de servicios, sectores y artículos con intención comercial.
4. **P3:** informacionales y ampliaciones.

El calendario publica cinco artículos al mes durante ocho meses y los revisa cuatro meses después. Los 40 artículos están redactados pero sin publicar; publicar requiere autorización del titular. Si no hay capacidad para revisarlos, publicar menos.

## 4. Contenido, autoría y calidad editorial

### 4.1. Estado medido a 28-12-2026

| Medida | Antes de la revisión | Ahora |
|---|---|---|
| Palabras en los 40 artículos (sin cabecera) | unas 41.000 | unas 57.800 |
| Palabras por artículo, mínimo y mediana | 980 y 1.025 | más de 1.400 y unas 1.440 |
| Artículos sin enlace entrante desde otro artículo | 9 | 0 |
| Artículos sin fuentes externas | 10 | 10 |

El recuento exacto por artículo está en la pestaña «Artículos» de `plan-seo.xlsx`. Los diez artículos sin fuentes externas son de método y sus cifras son ejemplos ficticios; si se les añade una afirmación normativa, de precio o de mercado, tendrá que llevar fuente y fecha.

### 4.2. Autoría visible

Los 40 artículos llevan `autor: Sergio Laviña Pérez` en la cabecera. La página web y los datos estructurados deben mostrar el mismo nombre, como persona autora, con Nodavecta como editora. No se le atribuyen titulaciones, certificaciones ni experiencia que no estén documentadas. Una página de autor solo tiene sentido cuando él aporte y apruebe su biografía.

### 4.3. Reglas de edición

1. Trato de tú en todo el contenido; comprobar con `_sistema/comprobar_tratamiento.py`.
2. Ejemplos rotulados como ficticios o hipotéticos, con la cuenta a la vista.
3. Precios, plazos y normas con fuente y fecha de consulta.
4. Revisión trimestral de precios y normas; si no se ha podido comprobar algo, se dice.
5. Lo que más diferencia un artículo es la experiencia propia: añadir capturas y preguntas reales cuando las haya, nunca antes.

## 5. SEO técnico: lista de verificación

| Área | Requisito |
|---|---|
| Rastreo | robots.txt accesible, sin bloquear CSS ni JS; sitemap.xml solo con URL 200 canónicas |
| Indexación | Canónica autorreferente; `noindex` en /gracias/ y 404; entorno de pruebas protegido |
| URL | Las del contrato, en minúsculas, con barra final; redirección 301 al cambiar |
| Metadatos | Título único (≤60) y descripción (≤155); un H1 |
| Datos estructurados | Organization, BreadcrumbList y Article que coincidan con lo visible. Sin reseñas ni valoraciones |
| Rendimiento | LCP ≤2,5 s, INP ≤200 ms, CLS ≤0,1 en el percentil 75 [S9] |
| Accesibilidad | Texto alternativo, contraste, navegación con teclado, formularios etiquetados |
| Dominio | HTTPS y una sola versión (con o sin www) |
| Social | Open Graph con imagen propia |

No usar el marcado FAQ para conseguir resultados enriquecidos: Google dejó de mostrarlos en mayo de 2026 [S4]. Las preguntas frecuentes siguen siendo útiles para quien lee.

## 6. SEO local: Madrid

- Una sola página local útil (el artículo de Madrid), con lo que cambia al trabajar en persona. No crear páginas por municipio.
- **Perfil de Empresa de Google:** hoy no procede, porque no hay actividad constituida. Cuando la haya, comprobar que se atiende a clientes en persona. Si se trabaja desde un domicilio, se oculta la dirección y se indica zona de servicio. Una oficina virtual o buzón sin atención no es válida [S5].
- El nombre del perfil debe ser el real, sin palabras clave añadidas [S5].
- Nombre, teléfono y dirección idénticos en web y directorios.
- Reseñas: pedirlas solo a clientes reales y sin incentivos.
- Vías con más recorrido que la búsqueda al empezar (hipótesis): asociaciones empresariales, colegios profesionales y charlas.

## 7. Buscadores con IA (GEO y AEO)

### 7.1. Documentado por las propias plataformas

- Google: para aparecer en AI Overviews y AI Mode basta con estar indexado, poder mostrar fragmento e incluir el sitio en las funciones de IA generativa en Search Console. Cumplirlo no garantiza aparecer [S1].
- Google: no hacen falta llms.txt, marcado especial ni datos estructurados específicos; Google Search ignora esos archivos [S1] [S2].
- Google: no es necesario trocear el contenido ni escribir de forma especial para la IA; producir muchas páginas por variantes de consulta incumple su política de abuso de contenido a escala [S2].
- OpenAI: bloquear `OAI-SearchBot` excluye el sitio de las respuestas de búsqueda de ChatGPT. `GPTBot` se refiere al entrenamiento y es independiente. `ChatGPT-User` responde a peticiones de usuarios y puede no respetar robots.txt [S3].

### 7.2. Razonable pero no demostrado

| Práctica | Por qué se hace igualmente |
|---|---|
| Respuesta directa al principio de cada apartado | Ayuda a quien lee |
| Tablas, definiciones y fechas de actualización | Claridad y verificabilidad |
| Citar fuentes primarias | Confianza |
| Menciones externas legítimas (charlas, colaboraciones reales) | Visibilidad general; su efecto en las citas de IA no está medido por nosotros |

### 7.3. Especulativo: no invertir

Publicar llms.txt esperando más visibilidad en Google, «optimizadores» que prometen citas, menciones artificiales y marcado inventado para IA.

### 7.4. Decisión sobre robots.txt

Permitir `Googlebot`, `Bingbot` y `OAI-SearchBot`. Permitir o no `GPTBot` es una decisión del titular sobre el uso del contenido para entrenamiento; no cambia la presencia en la búsqueda de ChatGPT.

## 8. Medición

### 8.1. Alta de herramientas (tras publicar, con autorización)

1. **Google Search Console:** verificar el dominio por DNS, enviar el sitemap y comprobar que el sitio está incluido en las funciones de IA generativa.
2. **Bing Webmaster Tools:** importar desde Search Console. Ofrece un informe de citas en experiencias con IA (versión preliminar) [S6].
3. **Google Analytics 4** (o una analítica más respetuosa): solo tras consentimiento.

### 8.2. Consentimiento

- Ninguna cookie de analítica o publicidad antes de aceptar; «Rechazar» tan visible como «Aceptar»; poder cambiar la decisión [S7].
- El modo de consentimiento de Google transmite la decisión; no sustituye al consentimiento [S8].
- Consentimiento denegado por defecto. No enviar a analítica nombres, correos ni texto de formularios.
- Con rechazos habrá menos datos: Search Console sigue dando clics e impresiones sin cookies en el sitio.

> [!LEGAL]
> La política de cookies y el texto del aviso deben revisarse con un profesional antes de publicar.

### 8.3. Eventos

| Evento | Cuándo |
|---|---|
| `cta_click` | Clic en una llamada a la acción |
| `demo_start` | Primer uso de una demostración |
| `tool_complete` | Resultado de calculadora o test |
| `form_submit` | Envío correcto de contacto, diagnóstico o presupuesto |

### 8.4. Cuadro de mando mensual

| Indicador | Fuente | Para decidir |
|---|---|---|
| Páginas indexadas y errores | Search Console | Corregir rastreo |
| Impresiones y clics sin marca | Search Console | Qué ampliar |
| Consultas en posiciones 5–20 | Search Console | Mejorar antes de crear |
| Apariciones en funciones de IA | Search Console y Bing | Observar; no es un contacto |
| Contactos y cualificados por página | Formularios | Prioridad real |
| Core Web Vitals | Search Console | Rendimiento |

No hay objetivos numéricos: sin línea base serían inventados. Fijarlos tras tres meses de datos.

## 9. Rutina

- **Semanal:** errores de indexación y formularios.
- **Mensual:** cuadro de mando y una mejora de contenido.
- **Trimestral:** precios de plataformas, fechas normativas, enlaces rotos y revisión de palabras clave.

Fechas que caducan y conviene vigilar: factura electrónica (octubre de 2027 y 2028), alto riesgo del Reglamento de IA (diciembre de 2027) y convocatorias de ayudas.

## 10. Fuentes

Consultadas el 28-12-2026. P: página abierta; R: solo resumen del buscador.

| Código | Fuente | Acceso |
|---|---|---|
| S1 | [Google Search Central, funciones de IA](https://developers.google.com/search/docs/appearance/ai-features) | P |
| S2 | [Google Search Central, guía de optimización para IA](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) | P |
| S3 | [OpenAI, rastreadores](https://developers.openai.com/api/docs/bots) | P |
| S4 | [Search Engine Journal, fin de los resultados enriquecidos FAQ](https://www.searchenginejournal.com/google-drops-faq-rich-results-from-search/574429/) | R |
| S5 | [Google, directrices del Perfil de Empresa](https://support.google.com/business/answer/3038177?hl=es) | P |
| S6 | [CXL, informe de IA de Bing Webmaster Tools](https://cxl.com/blog/bing-ai-visibility-tracking-webmaster-tools/) | R |
| S7 | [Guía de cookies de la AEPD, resumen de tercero](https://getconsentio.com/guia/guia-cookies-aepd) | R |
| S8 | [Advanze, modo de consentimiento v2](https://advanze.es/consent-mode-v2-implementacion/) | R |
| S9 | [web.dev, umbrales de Core Web Vitals](https://web.dev/articles/defining-core-web-vitals-thresholds) | R |
