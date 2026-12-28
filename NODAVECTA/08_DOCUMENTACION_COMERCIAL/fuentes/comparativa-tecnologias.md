---
titulo: Comparativa de tecnologías de automatización
subtitulo: Make, n8n, Power Automate, Zapier, RPA, código e IA: cuándo cada una
tipo: Comparativa
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Precios de páginas oficiales consultados el 28-12-2026; cambian con frecuencia. Ejemplos SIMULADOS.
---
## Respuesta corta

| Si | Mire primero |
|---|---|
| Su empresa vive en Microsoft 365 | Power Automate |
| Une aplicaciones en la nube con ramas y listas | Make |
| Flujo lineal de dos o tres pasos, ya | Zapier |
| Tiene perfil técnico o datos que no deben salir | n8n autoalojado |
| El programa solo se maneja por pantalla | RPA |
| Volumen alto, lógica propia o integración exigente | Código a medida |
| Texto o documentos desordenados | IA, con revisión |

Lo decide dónde están sus datos, cuánto se ejecuta y quién lo cuidará dentro de un año.

## Cómo cobra cada plataforma

| Plataforma | Unidad | Precio publicado consultado |
|---|---|---|
| Make | Créditos: cada acción de módulo | Core desde 12 USD/mes (periodicidad no aclarada en la página). Gratis: 1.000 créditos, 2 escenarios |
| n8n Cloud | Ejecución completa | Starter 20 €/mes (2.500) y Pro 50 € (10.000), anual |
| Power Automate | Usuario o bot | Premium 13 € por usuario y mes; Process 130 € por bot y mes (sin IVA, anual) |
| Zapier | Tarea completada | Professional desde 19,99 USD/mes (anual, 750 tareas); gratis: 100 tareas |

En dólares, sin impuestos ni consumos de IA.

## El mismo proceso, distinta factura

SIMULADO: un formulario recibe 400 solicitudes al mes (100 basura); hay que filtrar, crear la ficha, avisar y anotar. En Zapier, disparador y filtro no consumen: unas 900 tareas, por encima de las 750 del escalón. En Make cuentan también los módulos previos al filtro (entre 900 y 1.300 operaciones según diseño), dentro de planes habituales. En n8n son 400 ejecuciones. Con muchos filtros las diferencias se estrechan: haga la cuenta con su volumen.

## Valoración cualitativa

| Criterio | Make | n8n | Power Automate | Zapier |
|---|---|---|---|---|
| Facilidad para no técnicos | Buena | Media | Media-buena | Muy buena |
| Ramas y listas | Muy buena | Muy buena | Buena | Limitada |
| Control de datos | Nube | Autoalojable | Ecosistema Microsoft | Nube |
| Código dentro del flujo | Limitado | Amplio | Limitado | Limitado |
| Programas sin API | No | No | Sí, con flujos de escritorio | No |

Es un juicio orientativo, no una medición: no hemos probado rendimiento ni disponibilidad. No tenemos flujos verificados en Make, Power Automate ni Zapier; en n8n hay tres flujos de ejemplo comprobados con la versión 1.123.112.

## Licencia de n8n

No es software libre en el sentido habitual: usa la Sustainable Use License. Permite uso interno y que un consultor construya y mantenga flujos para clientes; no permite ofrecerlo como servicio donde terceros creen sus flujos ni incrustarlo en un producto que los usuarios configuren. Sin coste de licencia no es gratis: servidor, copias, actualizaciones y alguien que responda.

## RPA, API o código

```flujo
inicio: ¿Qué sistema hay que tocar?
ok: ¿El programa ya hace lo que busca?
paso: ¿Hay conector o API? Intégrelo
ok: ¿Exporta o importa ficheros? Programe el intercambio
humano: Solo pantalla: valorar RPA y su fragilidad
fin: Documentar, vigilar y tener plan manual
```

## Reglas o IA

| Tarea | Mejor con |
|---|---|
| Calcular IVA, comprobar NIF, aplicar tarifas | Reglas |
| Entender una consulta escrita libremente | IA con revisión |
| Buscar en documentos | Búsqueda con citas; IA si hace falta redactar |
| Aprobar pagos | Personas, con reglas de enrutado |

![Ejemplo de reglas transparentes: tarifa, descuentos y aprobación en presupuestos](../recortes/presupuestos-resultado.png)

## Lo que ninguna plataforma resuelve sola

Qué pasa cuando el destino no responde, cómo no crear dos veces lo mismo, quién recibe el aviso y cómo cumple el RGPD. Ver [idempotencia](https://nodavecta.es/recursos/idempotencia-y-reintentos/).

## Prueba de dos semanas

1. Escriba resultado esperado y diez casos raros.
2. Construya en la candidata y anote horas.
3. Provoque fallos y mire qué ve una persona no técnica.
4. Calcule consumo con el volumen real y con el doble.
5. Pida a otra persona que explique el flujo. Es el mejor predictor del coste a un año, porque migrar entre plataformas es reconstruir.

> [!CTA]
> Use el [comparador](https://nodavecta.es/herramientas/comparador/) o traiga un proceso real: [conversación inicial](https://nodavecta.es/contacto/).

## Fuentes

- [Precios de Make](https://www.make.com/en/pricing), [n8n](https://n8n.io/pricing/), [Power Automate](https://www.microsoft.com/es-es/power-platform/products/power-automate/pricing) y [Zapier](https://zapier.com/pricing), consultados el 2026-12-28.
- [n8n: preguntas sobre la licencia Community](https://docs.n8n.io/n8n-community-license/community-license/license-faq.md), consultado el 2026-12-28.
