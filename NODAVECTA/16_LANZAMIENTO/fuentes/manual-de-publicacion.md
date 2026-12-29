---
titulo: Manual de publicación
subtitulo: Paso a paso para publicar y mantener la web sin ser técnico
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: Los nombres de botones pueden cambiar. No se incluyen capturas de paneles externos.
---

## Antes de empezar

- Dos o tres horas, más la espera de cambios de DNS (hasta 48 horas).
- Tarjeta para el dominio y el correo, móvil para la verificación en dos pasos y un gestor de contraseñas.
- Los datos legales reales (titular, NIF, domicilio, correo) sustituidos en la web: **no publicar con campos entre corchetes**.

> [!AVISO]
> Publicar, comprar y contratar son decisiones del titular. Este manual no autoriza a nadie a hacerlas en su nombre.

## 1. Comprar el dominio

1. Buscar `nodavecta.es` en un agente registrador (ejemplo: OVHcloud). Si está ocupado, decidir otro nombre antes de seguir y revisar la marca.
2. Registrarlo **a nombre del titular**, no de un proveedor.
3. Activar renovación automática y verificación en dos pasos. Guardar usuario y códigos en el gestor.

Si el dominio final no es `nodavecta.es`, hay que cambiarlo en `_sistema/datos/negocio.json` y regenerar la web.

## 2. Generar la web

En el ordenador con el proyecto (necesita Python 3):

> [!AVISO]
> `03_WEB/publicar/` es la versión de **prueba**: pide a los buscadores que no la indexen y sus formularios no envían nada. **No la publiques.** Se publica `03_WEB/produccion/`.

1. Abre un terminal en la carpeta del proyecto.
2. Copia `16_LANZAMIENTO/config/config.ejemplo.json` como `config.json` en la misma carpeta y rellena dominio, titular, NIF, domicilio, correo, teléfono, estado y formularios (apartado 7). Pon `revisado` en `true` solo cuando un profesional haya revisado los textos legales.
3. Ejecuta `python3 03_WEB/configurar.py`. Si falta algún dato, no genera nada y te dice cuál.
4. Vista previa: `python3 03_WEB/servir.py --dir 03_WEB/produccion` y abre la dirección que muestre.

## 3. Publicar en Cloudflare Pages

1. Crear una cuenta en cloudflare.com y activar la verificación en dos pasos.
2. En **Workers & Pages**, **Create application**, **Get started**, **Drag and drop your files**.
3. Poner el nombre `nodavecta` y arrastrar la carpeta `produccion` (máximo 1.000 archivos).
4. **Deploy site**. Cloudflare da una dirección `*.pages.dev`: revisar ahí la web completa.

> [!NOTA]
> Si la carpeta supera 1.000 archivos, una persona técnica puede publicar con `npx wrangler pages deploy 03_WEB/produccion` (requiere Node.js).

## 4. Conectar el dominio

Para usar el dominio sin «www», Cloudflare exige gestionar allí las DNS.

1. En Cloudflare, añadir el dominio y elegir el plan gratuito.
2. En el registrador, **desactivar DNSSEC** si está activo.
3. Sustituir los servidores de nombres por los dos que indique Cloudflare.
4. Esperar a que Cloudflare marque el dominio como activo.
5. En el proyecto de Pages, **Custom domains**: añadir el dominio y también `www`, y [redirigir www al dominio raíz](https://developers.cloudflare.com/pages/how-to/www-redirect/).
6. Activar DNSSEC en Cloudflare y copiar el registro DS en el registrador.
7. Comprobar `https://` en ambas direcciones.

## 5. Correo corporativo

1. Contratar el proveedor elegido (por ejemplo, Zoho Mail Lite) con el dominio.
2. Verificar el dominio con el registro TXT que indique el proveedor, en **DNS** de Cloudflare.
3. Añadir los registros **MX** exactamente como los muestre el proveedor. No copiar valores de tutoriales.
4. Crear el buzón principal y alias como `privacidad@`.
5. Activar la verificación en dos pasos.

## 6. SPF, DKIM y DMARC

Sirven para que los correos no acaben en spam y nadie suplante el dominio.

| Registro | Nombre | Valor | Regla |
|---|---|---|---|
| SPF (TXT) | `@` | El que dé el proveedor, del tipo `v=spf1 include:... ~all` | Solo un registro SPF por dominio |
| DKIM (TXT o CNAME) | El que dé el proveedor | La clave que genere su panel | Activarlo también en el panel del proveedor |
| DMARC (TXT) | `_dmarc` | `v=DMARC1; p=none; rua=mailto:[BUZÓN DE INFORMES]` | Empezar en observación |

1. Configurar SPF y DKIM y esperar 48 horas.
2. Añadir DMARC con `p=none`.
3. Revisar informes unas semanas; cuando todo lo legítimo pase, cambiar a `p=quarantine` y después a `p=reject`.
4. Prueba: enviar un correo a una cuenta de Gmail, «Mostrar original», y comprobar que SPF, DKIM y DMARC dicen PASS.

## 7. Formularios

La web tiene tres formularios (contacto, diagnóstico y presupuesto) y tres modos de envío, que se eligen en la configuración de la carpeta `16_LANZAMIENTO/config/` (opción `formularios.modo`).

| Modo | Qué hace | Cuándo usarlo |
|---|---|---|
| `local` | Valida los datos pero **no envía nada** y lo avisa en pantalla | Solo para pruebas; no captar con él |
| `endpoint` | Envía los datos a la dirección indicada en `formularios.endpoint` | Con Cloudflare Pages y un servicio como Formspree |
| `netlify` | Usa los formularios integrados de Netlify | Solo si se publica en Netlify |

Con Formspree:

1. Crear la cuenta, crear un formulario y verificar el correo de destino.
2. Revisar y aceptar sus condiciones de tratamiento de datos.
3. Poner `formularios.modo` en `endpoint` y la dirección del formulario en `formularios.endpoint`; regenerar y publicar.
4. Enviar una prueba real desde cada formulario: debe llegar el correo y aparecer la página de gracias.
5. Anotar el proveedor en la política de privacidad y en el registro de actividades.

Con Netlify: poner el modo `netlify`, publicar arrastrando la carpeta en Netlify, comprobar que los tres formularios aparecen en la sección de formularios del panel y activar el aviso por correo.

## 8. Google Search Console

1. Entrar en search.google.com/search-console con una cuenta propia del negocio.
2. **Añadir propiedad**, tipo **Dominio**.
3. Copiar el registro TXT en las DNS de Cloudflare (nombre `@`) y pulsar **Verificar**. Puede tardar hasta 24 o 48 horas.
4. En **Sitemaps**, enviar `https://nodavecta.es/sitemap.xml` (comprobar antes que abre).

## 9. Analítica con consentimiento

La web se publica **sin cookies ni rastreadores**, y así puede seguir: con Search Console basta al principio.

Si se quiere medir visitas:

1. Elegir herramienta y leer sus condiciones (Cloudflare Web Analytics es gratuita y declara no recoger datos personales).
2. Cargarla **solo después de que el visitante acepte**, con botones de aceptar y rechazar igual de visibles y un enlace para cambiar la decisión. La AEPD admite eximir del consentimiento ciertas mediciones de audiencia muy limitadas; no dar por hecho que la herramienta elegida cumple esas condiciones sin revisarlo.
3. No activar la inyección automática de la analítica en el panel, porque saltaría el consentimiento.
4. Actualizar la política de cookies, la de privacidad y el texto del pie «Sin cookies ni rastreadores».
5. Comprobar en el navegador (herramientas de desarrollador, pestaña Red) que no se carga nada antes de aceptar.

## 10. Actualizar la web

1. Editar la fuente (nunca el HTML generado).
2. `python3 03_WEB/configurar.py` y revisar `03_WEB/produccion/` en local.
3. En el proyecto de Cloudflare, **Create deployment** y arrastrar de nuevo la carpeta completa.
4. Revisar la portada, contacto y una página interior.
5. Guardar los cambios en el control de versiones (repositorio privado; subirlo a uno público requiere decisión expresa).

## 11. Recuperación

| Problema | Qué hacer |
|---|---|
| Una publicación rompe la web | **Workers & Pages**, proyecto, **Deployments**, menú de la versión buena, **Rollback to this deployment** |
| Se pierde el ordenador | Recuperar el proyecto desde la copia o el repositorio y regenerar |
| El dominio no resuelve | Comprobar caducidad y pago en el registrador y los servidores de nombres |
| No llega el correo | Comprobar MX y el estado del proveedor |
| No llegan formularios | Mirar el panel del servicio, la carpeta de spam y el límite mensual; publicar el correo directo mientras tanto |
| Cuenta comprometida | Cambiar contraseña, cerrar sesiones, revisar DNS y seguir el procedimiento de incidentes |

## Calendario de mantenimiento

| Frecuencia | Tarea |
|---|---|
| Semanal | Enviar un formulario de prueba |
| Mensual | Search Console, enlaces rotos, precios |
| Trimestral | Accesos, restauración de la copia, informes DMARC |
| Anual | Renovaciones, textos legales, condiciones de proveedores |

## Fuentes

- [Subida directa](https://developers.cloudflare.com/pages/get-started/direct-upload/), [dominios propios](https://developers.cloudflare.com/pages/configuration/custom-domains/), [volver a una versión anterior](https://developers.cloudflare.com/pages/configuration/rollbacks/) y [DNSSEC](https://developers.cloudflare.com/dns/dnssec/) en Cloudflare
- Google: [requisitos para remitentes](https://support.google.com/mail/answer/81126?hl=es), [DMARC](https://support.google.com/a/answer/2466580?hl=es), [verificación en Search Console](https://support.google.com/webmasters/answer/9008080?hl=es) y [sitemaps](https://support.google.com/webmasters/answer/7451001?hl=es)
- AEPD: [cookies](https://www.aepd.es/guias/guia-cookies.pdf) y [medición de audiencia](https://www.aepd.es/guias/guia-cookies-analiticas-externas.pdf)
