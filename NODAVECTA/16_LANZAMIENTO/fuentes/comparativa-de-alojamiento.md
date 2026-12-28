---
titulo: Comparativa de alojamiento
subtitulo: Dónde publicar la web estática de Nodavecta
tipo: Informe
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: Precios y condiciones consultados el 28 de diciembre de 2026. Comprobarlos antes de contratar.
---

## Qué hay que alojar

Una web estática: HTML, CSS, JavaScript e imágenes que se generan en `03_WEB/publicar/` con `python3 03_WEB/src/build.py`. No necesita base de datos ni servidor de aplicaciones. Es de uso comercial, así que las condiciones de los planes gratuitos importan.

## Recomendación

**Recomendada: Cloudflare Pages (plan gratuito)**, con el dominio registrado en un agente .es y el correo en un proveedor aparte.

**Alternativa: Netlify**, si se prefiere tener los formularios en el mismo panel.

Si se quiere todo con un único proveedor europeo (dominio, alojamiento y correo), un alojamiento compartido como el de OVHcloud es la tercera vía, con más trabajo de mantenimiento.

## Condiciones de uso comercial

| Servicio | Uso comercial en el plan gratuito | Fuente |
|---|---|---|
| Cloudflare Pages | No se ha encontrado prohibición. El acuerdo de autoservicio veta recoger datos de tarjetas en propiedades con servicios gratuitos | cloudflare.com/terms |
| Netlify Free | No se ha encontrado prohibición expresa; la página de precios describe el plan como de «uso individual» | netlify.com/pricing |
| Vercel Hobby | **No apto**: varias comparativas coinciden en que se limita a uso personal no comercial (no se ha podido citar el texto oficial) | Comparativas de 2026 |
| GitHub Pages | **No apto**: GitHub indica que no está pensado ni permitido como alojamiento gratuito para llevar un negocio en línea | docs.github.com |

## Comparativa

| Criterio evaluado | Cloudflare Pages | Netlify | OVHcloud compartido | Vercel Pro |
|---|---|---|---|---|
| Coste | 0 € | 0 € (300 créditos al mes); Personal 9 USD, Pro 20 USD | De pago; ver nota | Desde 20 USD por persona y mes |
| Facilidad | Arrastrar carpeta | Arrastrar carpeta | Subida por FTP y panel | Pensado para desarrolladores |
| Rendimiento | Red global de distribución | Red global de distribución | Servidor central; CDN según opción | Red global |
| Tráfico | Archivos estáticos sin límite | 20 créditos por GB (unos 15 GB si no se gastan en otra cosa) | Según plan | Según consumo |
| Seguridad y SSL | SSL automático, protección en el borde | SSL automático | SSL incluido | SSL automático |
| Formularios | Servicio externo o función propia | Integrados; en planes por créditos figuran sin límite | PHP propio o externo | Externo |
| Correo corporativo | No incluye buzones (sí reenvío entrante) | No incluye | Algunos planes incluyen buzones | No incluye |
| Escalado | Muy holgado | Limitado por créditos | Cambio de plan | Holgado, con coste variable |
| Mantenimiento | Casi nulo | Casi nulo | Renovaciones, FTP, buzones | Bajo |

## Límites relevantes

- Cloudflare Pages gratuito: 500 compilaciones al mes, 20.000 archivos por sitio, 25 MiB por archivo y 100 dominios propios por proyecto. La subida arrastrando admite como máximo 1.000 archivos; con más hay que usar la herramienta Wrangler.
- Cloudflare indica que para proyectos nuevos también ofrece Workers con archivos estáticos. Pages sigue sirviendo para este caso; conviene revisarlo si Cloudflare cambia su producto.
- Un proyecto creado subiendo archivos no puede pasar después a despliegue automático desde Git: habría que crear otro.
- Netlify Free: cada publicación en producción cuesta 15 créditos; si se agotan, el sitio puede quedar en pausa hasta el mes siguiente.

> [!NOTA]
> OVHcloud: los importes de sus planes de alojamiento no se han podido leer en la página oficial. Los resultados de búsqueda apuntan a un plan de entrada de unos 2,59 € al mes más IVA tras la promoción, sin verificar.

## Formularios

| Opción | Coste | Comentario |
|---|---|---|
| Formspree | Gratis hasta 50 envíos al mes; desde 10 USD al mes con pago anual (200 envíos) | Proveedor externo: revisar contrato de encargo y transferencia internacional |
| Netlify Forms | Incluido si se aloja en Netlify | Solo en Netlify |
| Función en Cloudflare + reenvío de correo | Dentro del plan gratuito para destinatarios verificados (cuota diaria de 100.000 peticiones) | Requiere programar; no se despliega arrastrando archivos |
| Enlace `mailto:` | 0 € | Provisional: depende del programa de correo del visitante |

## Correo corporativo

| Proveedor | Precio por buzón y mes sin impuestos | Notas |
|---|---|---|
| OVHcloud (Zimbra Starter) | 0,30 € | 15 GB; lo más barato |
| Zoho Mail Lite | 0,90 € (5 GB) o 1,13 € (10 GB), facturación anual | Buena relación precio y funciones |
| Google Workspace Business Starter | 6,80 € con compromiso anual; 8,10 € mensual | Incluye documentos y videollamadas; importe tomado de la ayuda de Google vía búsqueda |
| Microsoft 365 Business Basic | No verificado en euros | Alternativa si se trabaja con Office |

Propuesta: empezar con Zoho Mail Lite de 10 GB; pasar a Google o Microsoft cuando haga falta trabajo colaborativo.

## Dominio

El .es en OVHcloud cuesta 5,99 € más IVA el primer año y 6,99 € más IVA la renovación. Cloudflare no registra .es. Que `nodavecta.es` esté libre **no se ha comprobado**.

## Cuándo cambiar de opción

- Se añade área privada, base de datos o cobro en la web: revisar arquitectura y condiciones (no cobrar con tarjeta en una propiedad de Cloudflare sin plan de pago).
- Un cliente o sector exige alojamiento exclusivamente en la UE: usar un proveedor europeo.

## Fuentes

- [Límites de Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/) · [subida directa](https://developers.cloudflare.com/pages/get-started/direct-upload/) · [precios de funciones](https://developers.cloudflare.com/pages/functions/pricing/) · [condiciones](https://www.cloudflare.com/terms/)
- [Precios de Netlify](https://www.netlify.com/pricing/) · [formularios](https://docs.netlify.com/manage/forms/usage-and-billing/)
- [Vercel, uso razonable](https://vercel.com/docs/limits/fair-use-guidelines) · [límites de GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
- [Planes de Formspree](https://formspree.io/plans) · [precios de Zoho Mail](https://www.zoho.com/mail/zohomail-pricing.html) · [correo de OVHcloud](https://www.ovhcloud.com/es-es/emails/) · [dominio .es en OVHcloud](https://www.ovhcloud.com/es-es/domains/tld/es/) · [extensiones de Cloudflare Registrar](https://www.cloudflare.com/tld-policies/)
