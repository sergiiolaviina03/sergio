# Web rediseñada: auditoría externa y correcciones

Entorno: contenedor Linux, Chromium headless, servidor local `03_WEB/servir.py`. No hay dispositivos reales, Safari, Firefox, usuarios ni alojamiento.

## Notas (rúbrica de `rubrica.md`)

Son juicio del auditor apoyado en la evidencia de abajo, no una medición. Sin prueba, el criterio vale 0.

| Área | Antes | Después | Desglose después |
|---|---|---|---|
| Diseño web | 61 | 77 | composición 31/35 · originalidad 16/20 · consistencia 18/20 · imágenes 12/15 (sin cambios, revisión parcial) · otros navegadores y dispositivos 0/10 |
| Experiencia de usuario | 75 | 82 | navegación 23/25 · formularios y herramientas 23/25 · accesibilidad 28/30 · claridad 8/10 · usuarios 0/10 |
| Conversión comercial | 55 | 60 | propuesta y CTA 22/25 · persona y contacto 10/25 (sin correo ni teléfono) · casos 14/15 · demos 14/15 · referencias y medición 0/20 |
| SEO técnico | 86 | 86 | metadatos 29/30 · datos estructurados 15/15 · Core Web Vitals local 23/25 · enlazado y 404 19/20 · producción 0/10 |

## Defectos encontrados y corregidos (en `03_WEB/src`)

| Defecto | Antes | Después |
|---|---|---|
| CTA de portada bajo el pliegue (borde inferior del botón) | 789 px en 1366x768; 755 px en 1280x720 | 655 px y 627 px |
| Canvas y aura de portada con CPU x4 (fotogramas por segundo) | 9 a 1920, 15 a 1366, 37 en 390 | 58-60 en los tres |
| Sin forma de pausar el movimiento continuo (WCAG 2.2.2) | ninguna | botón «Pausar movimiento»; el brillo del titular se reproduce una vez |
| Contraste de la frase animada de portada (Lighthouse) | 1,27:1 a media animación; accesibilidad 97 | opacidad mínima 0,62; 100 |
| Movimiento reducido: la cinta se convertía en un bloque naranja de texto | visible | cinta oculta |
| Menú móvil abierto al salir con el tabulador o pulsar fuera | seguía abierto | se cierra |
| Menú sin JavaScript en móvil ocupaba un tercio de la pantalla | varias filas | una fila desplazable |
| Páginas interiores planas respecto a la portada | cabecera crema igual en todas | cabecera oscura, recorrido de nodos propio por página, cursiva de acento, entrada animada, listas numeradas |
| Sin precio ni siguiente paso junto a los botones | no | conversación sin coste y precio del diagnóstico, tomados de `negocio.json` |

## Evidencia (estado final)

- `tests/verificar.py`: 253 páginas, 0 errores. `tests/e2e.js`: 31/31. `tests/test_calculo.js`: 15/15. html-validate: 0 errores.
- `tests/axe.js`: 506 análisis (253 páginas x 2 anchos), 0 reglas incumplidas.
- Lighthouse (versión de producción con datos ficticios, gzip, móvil y escritorio, 7 URL): 100 en rendimiento, accesibilidad, buenas prácticas y SEO; CLS 0; LCP 0,2-1,0 s. La calculadora en móvil falló en la tanda y se repitió aparte (100 en todo).
- Playwright: portada con scroll real en 360, 390, 768, 1366 y 1920 sin desbordamiento ni errores; 25 plantillas en 1366 y 390; movimiento reducido; sin JavaScript; tabulador; menú móvil; pausa y reanudación.

Las capturas se generaron en la carpeta temporal de la sesión y no se guardan en el repositorio. La cifra de fotogramas es de Chromium sin GPU: sirve para comparar, no predice un móvil concreto. La última regla CSS (margen bajo los casos) se añadió después de Lighthouse; se repitieron verificar, e2e y axe.

## Lo que sigue flojo o depende de fuera

- Sin correo, teléfono, titular legal, NIF ni domicilio: los textos legales muestran marcadores y la web no se puede publicar así.
- Los formularios no envían hasta configurar el servicio de recepción.
- Sin clientes ni testimonios (no se han inventado). Tres de los cuatro casos simulados dicen que no compensa en caja: es honesto, pero un comprador lo notará. Decisión del titular.
- Sin medición de conversión, dominio ni datos de posicionamiento.
- Sin probar: Safari, Firefox (las transiciones entre páginas y los efectos ligados al scroll degradan sin ellos), móviles reales, lectores de pantalla y usuarios.
- No se revisaron una a una las capturas de las demos ni los 253 renders.
- El cuerpo de las páginas interiores (tablas, fichas, formularios) sigue siendo sobrio; lo que ha subido es la cabecera y las listas.
