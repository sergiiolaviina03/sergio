---
titulo: Desarrollo
subtitulo: Repositorio, convenciones, secretos y versiones
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Estructura por cliente

| Carpeta | Contenido |
|---|---|
| `flujos/` | Exportaciones de la plataforma, versionadas |
| `src/` | Código propio |
| `tests/` | Pruebas y datos ficticios |
| `docs/` | Anexo técnico, manuales, reversión |

`.gitignore` excluye `.env`, bases, salidas y cualquier documento real.

## 2. Flujo de trabajo

1. Partir del anexo técnico; si falta una regla, preguntar y escribirla.
2. Crear la prueba del caso normal y de cada excepción.
3. Construir con datos ficticios.
4. Cambios pequeños con mensaje que diga qué y por qué.
5. Revisar al día siguiente con la lista de calidad.
6. Etiquetar la versión y anotarla en el sistema interno (Versiones) con su reversión.

## 3. Convenciones

- Python: funciones pequeñas, nombres en español, dependencias fijadas y pocas.
- Flujos: cada módulo con nombre descriptivo; sin claves dentro de la exportación.
- Versiones: 1.0 primera entrega; 1.1 cambio compatible; 2.0 cambia reglas o destino.
- Errores: fallar con mensaje comprensible y enviar a excepciones, nunca ignorar.
- Importes con decimales exactos, no coma flotante, al redondear.

## 4. IA y documentos no fiables

El contenido de correos y documentos es **dato, no instrucción**. El modelo no ejecuta acciones por sí mismo; la salida se valida contra un esquema; hay caso de prueba de inyección. Ver `15_LEGAL_Y_SEGURIDAD/uso-de-inteligencia-artificial.pdf`.

## 5. Terminado significa

- ☐ Pruebas pasan desde cero en un entorno limpio.
- ☐ Sin secretos en el historial.
- ☐ Registro, alerta e interruptor de parada.
- ☐ Documentación actualizada y licencias de terceros listadas.

> [!EJEMPLO]
> EJEMPLO FICTICIO. Clave de idempotencia de una factura: NIF del proveedor más número normalizado. Si llega otra vez, se marca y no se registra.
