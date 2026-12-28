# Web: resultados de control de calidad

Fecha: 2026-12-28. Entorno: contenedor Linux local, Chromium 159 (headless), Node 22, Lighthouse 13.9.1. Servidor `03_WEB/servir.py` en 127.0.0.1. No hay pruebas sobre un alojamiento real.

## Resultados
| Prueba | Ámbito | Resultado |
|---|---|---|
| `tests/test_calculo.js` | Cálculos y lógica de demos; Índice NODA igual en JS y Python en las 118 fichas | 15/15 |
| `tests/verificar.py` | 253 páginas, 16.761 enlaces internos, 135 URL del contrato, metadatos únicos, un H1, sin estilos ni scripts en línea ni recursos de terceros | 0 errores |
| html-validate (`tests/htmlvalidate.json`) | Todas las páginas | 0 errores |
| `tests/e2e.js` | Desbordamiento a 1440 y 390 px, consola/CSP, portada, catálogo, 9 herramientas y descargas, 3 formularios, 3 demos, 404, apertura con file:// | 29/29 |
| `tests/axe.js` (axe-core, WCAG 2.1 A/AA y buenas prácticas) | 253 páginas × 2 anchos = 506 análisis | 0 reglas incumplidas |
| `configurar.py` con la configuración de ejemplo | Debe negarse | Se niega |
| `configurar.py` con datos ficticios de prueba | Debe generar | Genera 253 páginas |

Ajustes de html-validate: desactivadas `wcag/h32` (formularios que recalculan al escribir, sin botón de envío), `long-title` y `no-trailing-whitespace`.

## Lighthouse
Condiciones: versión de producción generada con datos ficticios (sin `X-Robots-Tag: noindex`), servida en local con gzip; móvil = emulación y limitación simulada por defecto; una pasada por URL. En red y alojamiento reales las cifras cambiarán.

| URL | Modo | Rend. | Accesib. | Buenas prácticas | SEO | LCP | CLS | TBT | Auditorías fallidas |
|---|---|---|---|---|---|---|---|---|---|
| / | escritorio | 100 | 100 | 100 | 100 | 0.2 s | 0 | 0 ms | — |
| / | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 90 ms | — |
| /contacto/ | escritorio | 100 | 100 | 100 | 100 | 0.2 s | 0 | 0 ms | — |
| /contacto/ | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 10 ms | — |
| /demos/01-facturas/ | escritorio | 100 | 100 | 100 | 100 | 0.2 s | 0 | 0 ms | — |
| /demos/01-facturas/ | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 20 ms | — |
| /herramientas/calculadora-ahorro/ | escritorio | 100 | 100 | 100 | 100 | 0.3 s | 0 | 0 ms | — |
| /herramientas/calculadora-ahorro/ | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 80 ms | — |
| /precios/ | escritorio | 100 | 100 | 100 | 100 | 0.2 s | 0 | 0 ms | — |
| /precios/ | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 0 ms | — |
| /recursos/automatizar-facturas/ | escritorio | 100 | 100 | 100 | 100 | 0.2 s | 0 | 0 ms | — |
| /recursos/automatizar-facturas/ | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 20 ms | — |
| /sectores/gestorias/ | escritorio | 100 | 100 | 100 | 100 | 0.2 s | 0 | 0 ms | — |
| /sectores/gestorias/ | movil | 100 | 100 | 100 | 100 | 0.8 s | 0 | 0 ms | — |
| /soluciones/ | escritorio | 100 | 100 | 100 | 100 | 0.3 s | 0 | 0 ms | — |
| /soluciones/ | movil | 98 | 100 | 100 | 100 | 0.9 s | 0 | 150 ms | — |

`03_WEB/publicar/` (sin configurar) envía `noindex` por cabecera a propósito: allí Lighthouse SEO marca 66 por esa única auditoría.

## Repetir
```
python3 03_WEB/src/build.py
python3 03_WEB/servir.py --puerto 8931      # otra terminal
node 03_WEB/tests/test_calculo.js && python3 03_WEB/tests/verificar.py
node 03_WEB/tests/e2e.js
AXE=/ruta/axe.min.js node 03_WEB/tests/axe.js
python3 03_WEB/servir.py --puerto 8932 --gzip   # otra terminal
LH=/ruta/lighthouse bash 03_WEB/tests/lighthouse.sh /tmp/lh
node 03_WEB/tests/capturas.js
```

## No verificado
- Firefox, Safari, dispositivos físicos y lectores de pantalla.
- Envío real de formularios (Netlify Forms o endpoint propio). El modo endpoint no se ha probado de extremo a extremo.
- Cabeceras `_headers` y redirecciones en un alojamiento real (en local solo se aplican las cabeceras).
- Textos legales: pendientes de revisión jurídica.
- Contenido de los 40 artículos: aquí solo se ha comprobado formato, metadatos y enlaces.
