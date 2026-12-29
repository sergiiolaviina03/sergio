---
titulo: Empieza aquí
subtitulo: Qué tienes que hacer para lanzar Nodavecta, en orden
tipo: Guía de lanzamiento
version: 2.0
continuo: si
fecha: diciembre de 2026
clasificacion: Uso interno
---

> [!AVISO]
> No se ha publicado ni contratado nada. La web, el dominio, el correo, el alta y los textos legales dependen de ti. Con las comprobaciones de este proyecto no basta para afirmar que el negocio cumple la ley ni que la marca está disponible.

# Antes de gastar dinero

1. **Lee el informe de auditoría** (`17_CONTROL_DE_CALIDAD/auditoria-integral.pdf`): notas por área y lo que falta.
2. **Ensaya la oferta.** Abre tres demos del laboratorio y explícalas en voz alta. Cómo arrancarlas: `06_LABORATORIO/README.md`.
3. **Habla con cinco pymes antes de fijar precios.** Los precios actuales salen de un modelo de costes, no del mercado. Usa el guion de `13_VENTAS`.
4. **Decide si el repositorio sigue siendo público.** Contiene tu nombre, tus precios y tus guiones de venta. Recomendado: GitHub, *Settings*, *Change visibility*, *Private*.

# Paso 1. Marca y dominio

| Acción | Dónde | Hecho cuando |
|---|---|---|
| Buscar «Nodavecta» en marcas (clases 35 y 42) | OEPM y TMview | Tienes la búsqueda guardada y sin choques, o has cambiado de nombre |
| Registrar el dominio a tu nombre | Un registrador | Renovación automática y verificación en dos pasos activas |
| Solicitar la marca (opcional al principio) | OEPM | Tienes justificante |

El dominio se cambia en `_sistema/datos/negocio.json` (`dominio_provisional`). Cuando lo registres, pon ahí `dominio_registrado` en `true` para que los documentos vuelvan a enlazarlo. Cambiar el **nombre** de la marca no es automático: está escrito también en textos y logotipos.

# Paso 2. Alta y cobertura

1. Pide cita con una gestoría: alta en Hacienda y en autónomos (o sociedad), IVA, facturación y obligaciones de facturación electrónica que te apliquen.
2. Pregunta por el seguro de responsabilidad civil profesional.
3. Si vas a contar con colaboradores, consulta antes cómo contratarlos.
4. Encarga la **revisión jurídica** de `15_LEGAL_Y_SEGURIDAD` y de las páginas legales de la web. Son plantillas, no asesoramiento.

# Paso 3. Correo y teléfono

1. Crea un correo con tu dominio y activa la verificación en dos pasos.
2. Configura SPF, DKIM y DMARC (pasos en el manual de publicación de `16_LANZAMIENTO`).
3. Decide qué teléfono publicas.
4. Escribe correo, teléfono y titular legal en `_sistema/datos/negocio.json` y ejecuta `python3 _sistema/construir.py`: rellena esos huecos en documentos, presentaciones, tarjeta y firma. La web usa `config.json` (paso 4). NIF y domicilio de contratos y plantillas se rellenan a mano en cada documento.

# Paso 4. Web

1. Copia `16_LANZAMIENTO/config/config.ejemplo.json` como `config.json` en la misma carpeta.
2. Rellena dominio, titular, NIF, domicilio, correo, teléfono, estado y formularios. Pon `revisado` en `true` **solo** cuando un profesional haya revisado los textos legales.
3. Ejecuta `python3 03_WEB/configurar.py`. Si falta un dato, se niega y dice cuál.
4. Revisa en local: `python3 03_WEB/servir.py --dir 03_WEB/produccion`.
5. Publica la carpeta `03_WEB/produccion/` (no `publicar/`, que es la versión de prueba y no envía formularios). Guía: `16_LANZAMIENTO`, manual de publicación.
6. Envía una prueba desde cada formulario y comprueba que llega.
7. Prueba en un móvil real, en Safari y en Firefox.
8. Da de alta la web en Google Search Console y envía el sitemap.

# Paso 5. Antes de enseñar documentos

1. Abre en PowerPoint las presentaciones que vayas a usar y en Word los documentos que vayas a editar. Aquí solo se han probado con LibreOffice.
2. Lee lo que va firmado con tu nombre, incluidos los 40 artículos, y cambia lo que no dirías tú.
3. Si quieres biografía o foto en «Quiénes somos», escríbelas tú: no se ha inventado ninguna.

# Los primeros 30 días

| Semana | Qué hacer | Meta |
|---|---|---|
| 1 | Pasos 1 a 3 y lista de 30 pymes de tu entorno | Lista con motivo de contacto |
| 2 | Paso 4 y ensayo de la conversación de 20 minutos | Web publicada y probada |
| 3 | Contactos personales y respetando la normativa de comunicaciones comerciales | 5 conversaciones |
| 4 | Ofrecer el Diagnóstico NODA a quien encaje | 1 diagnóstico pedido |

Las metas son objetivos de trabajo, no previsiones de ventas. El detalle está en el plan de acción comercial de `13_VENTAS`.

# Acciones externas pendientes

La lista completa y numerada está en `PENDING_EXTERNAL_ACTIONS.md`. Ninguna está hecha.

# Cómo usar el proyecto

| Quiero | Abrir o ejecutar |
|---|---|
| Ver todo de un vistazo | `00_EMPIEZA_AQUI/centro-de-control.html` |
| Cambiar precios o datos | `_sistema/datos/negocio.json` y después `python3 _sistema/construir.py` |
| Comprobar que nada se ha roto | `python3 _sistema/construir.py --solo-comprobar` |
| Hacer los paquetes ZIP | `python3 _sistema/empaquetar.py` |
| Gestionar clientes y propuestas | `12_OPERACIONES/sistema` (tiene su propio README) |
