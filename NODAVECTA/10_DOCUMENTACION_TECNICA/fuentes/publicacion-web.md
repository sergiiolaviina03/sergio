---
titulo: Publicación web
subtitulo: Resumen operativo; el detalle está en 16_LANZAMIENTO
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Documentos que mandan

- `16_LANZAMIENTO/manual-de-publicacion.pdf`: dominio, alojamiento, correo, formularios, analítica y recuperación.
- `16_LANZAMIENTO/checklist-de-lanzamiento.pdf`: comprobaciones antes de abrir.
- `16_LANZAMIENTO/comparativa-de-alojamiento.pdf`.

Publicar, comprar o contratar requiere autorización expresa del titular.

## 2. Actualización habitual

1. Editar la fuente, nunca el HTML generado.
2. `python3 03_WEB/configurar.py` (usa `16_LANZAMIENTO/config/config.json`; genera `03_WEB/produccion/`).
3. Vista previa: `python3 03_WEB/servir.py --dir 03_WEB/produccion`.
4. Revisar portada, contacto y una página interior, en móvil y escritorio.
5. Publicar `produccion/` (nunca `publicar/`, que es la versión de prueba) y comprobar; si falla, volver a la versión anterior desde el panel.

## 3. Antes de cada publicación

- ☐ Sin campos entre corchetes visibles.
- ☐ Precios iguales a `negocio.json`.
- ☐ Nada presentado como cliente o caso real.
- ☐ Formulario de prueba recibido.
- ☐ Legales revisados si cambian formularios, analítica o proveedores.
