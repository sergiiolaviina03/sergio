---
titulo: Pruebas
subtitulo: Plan de casos, datos, evidencias y criterios de salida
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Niveles

| Nivel | Quién | Cuándo |
|---|---|---|
| Unitarias y de reglas | Construcción | En cada cambio |
| De extremo a extremo en pruebas | Construcción | Antes de enseñar |
| Aceptación | Cliente, con apoyo | Antes del acta |
| Paralelo en producción | Cliente y soporte | Primeros días |
| Regresión | Construcción | En cada cambio posterior |

## 2. Casos obligatorios

| Caso | Resultado esperado |
|---|---|
| Normal | Registro correcto |
| Dato obligatorio ausente | A excepciones con motivo |
| Duplicado | No se registra dos veces |
| Fichero corrupto o ilegible | Error controlado, sin parar el resto |
| Servicio externo caído | Reintento sin duplicar y aviso |
| Valores límite (0, negativos, fechas futuras, IVA raro) | Según regla escrita |
| Instrucción maliciosa en un documento (si hay IA) | Ignorada, sin acciones |
| Reversión | Se vuelve al modo anterior sin perder datos |

## 3. Datos de prueba

Ficticios o anonimizados. Muestra representativa: para lectura de documentos, al menos 50 variados (requisito del catálogo) con proporción real de casos raros. Se guarda el resultado esperado de cada uno antes de ejecutar.

## 4. Medir

- Correctos automáticos, a revisión y **erróneos registrados sin aviso** (este último debe ser cero en la muestra).
- Tiempo por caso automático y por revisión.
- Un porcentaje de acierto siempre va con el tamaño de la muestra.

## 5. Evidencias y salida

Informe de pruebas con entrada, esperado, obtenido y evidencia. Sale a producción si no hay defectos críticos ni altos abiertos y el cliente ha ejecutado sus casos.

El laboratorio tiene sus propias pruebas y el sistema interno: `python3 -m unittest discover -s tests` en `12_OPERACIONES/sistema`.
