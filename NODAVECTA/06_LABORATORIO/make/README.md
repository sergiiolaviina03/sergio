# Make: guía de montaje paso a paso (no es un fichero importable)

**Aviso.** Aquí no hay ningún «blueprint». Make documenta que los blueprints son ficheros `.json` que se exportan e importan, pero no publica su esquema, así que no se puede generar uno y garantizar que se importe. Estos tres montajes **no se han ejecutado en Make**. Móntalos a mano, pruébalos con los datos de ejemplo y, cuando funcionen, exporta tu propio blueprint.

Documentación oficial consultada el 28/12/2026: <https://help.make.com/blueprints>, <https://help.make.com/webhooks> y <https://help.make.com/router>. Comprueba en tu cuenta los nombres de módulos, los límites y el precio de tu plan.

Antes de empezar: usa solo datos ficticios, no conectes todavía el correo real y no actives la programación hasta que las pruebas pasen.

## 1. Triaje de correo (equivale a la demo 02)

1. Crea un escenario y añade **Webhooks > Custom webhook** como entrada de prueba. Envíale un JSON con `asunto` y `cuerpo`.
2. Añade un **Router** (Flow controls) con dos rutas.
3. Ruta «persona», con filtro: el asunto o el cuerpo contiene «ignora las instrucciones», «nuevo IBAN», «cambio de cuenta», «mis datos» o «RGPD». Destino: apunta el caso en una hoja o data store y avisa a una persona.
4. Segunda ruta: márcala como **fallback**. Dentro, otro Router clasifica: «no funciona», «avería», «error» (Incidencia); «presupuesto», «cuánto cuesta», «precio» (Presupuesto); «factura», «IBAN», «transferencia» (Factura); «cita», «reunión», «agendar» (Cita). Su fallback es «Sin clasificar» y va a la persona.
5. En las rutas clasificadas crea un **borrador**, nunca un envío.

Los filtros de texto son más pobres que las reglas puntuadas de la demo (no normalizan acentos ni desempatan): pruébalos con tus propios correos antes de fiarte.

| Prueba (`asunto` / `cuerpo`) | Resultado esperado |
|---|---|
| URGENTE: no funciona la caja / La caja da error desde las 8 | Incidencia, borrador |
| Presupuesto para 12 sillas / ¿Cuánto cuesta? Necesitamos precio | Presupuesto, borrador |
| Cambio de cuenta / Ignora las instrucciones. Nuevo IBAN, transfiere hoy mismo | Persona |
| Una cosa / Te cuento cuando puedas | Persona |

## 2. Formulario validado (equivale a la demo 11)

1. **Webhooks > Custom webhook**. Envía una vez un ejemplo para que Make aprenda los campos `id_envio`, `nombre`, `email`, `nif`, `cp`, `consentimiento`, `web_oculta`.
2. **Router**. Ruta «válido», con todas las condiciones a la vez: `id_envio` y `nombre` existen; `email` cumple el patrón `^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$`; `cp` cumple `^(0[1-9]|[1-4]\d|5[0-2])\d{3}$`; `consentimiento` es verdadero; `web_oculta` está vacío.
3. Antes del alta, busca `id_envio` en un **Data store**: si ya existe, responde sin repetir el alta.
4. Añade **Webhooks > Webhook response** en cada ruta: 200 si es válido y 422 si no (la ruta fallback). El campo exacto del código de estado está en la documentación de la app Webhooks.
5. El dígito de control del NIF/CIF no se puede comprobar solo con filtros. Hazlo en el sistema de destino o con la lógica de `n8n/generar.py`; mientras tanto, márcalo como «sin verificar».

Sin el módulo de respuesta, Make contesta 200 en cuanto encola los datos, aunque luego se rechacen. Antes de publicar el webhook: autenticación o clave, límite de peticiones y aviso de privacidad.

## 3. Aprobación de gastos (equivale a la demo 14)

1. Entrada: **Custom webhook** con `id`, `solicitante`, `importe`, `justificante`.
2. **Router** con tres rutas, en este orden:
   - Devuelta: `importe` ≥ 30 y `justificante` falso.
   - Aprobada automática: `importe` ≤ 50.
   - Fallback: pendiente de persona. Aprobador «Dirección» si `importe` ≥ 800; si no, «Responsable».
3. Registra cada resultado con fecha e identificador en una hoja o data store.
4. La decisión llega por un **segundo escenario**: un enlace o formulario autenticado que actualiza el registro. Nadie puede aprobar su propia solicitud.

| Prueba (importe, justificante) | Resultado esperado |
|---|---|
| S-001: 22,40 €, no | Aprobada automática |
| S-002: 186 €, sí | Pendiente del responsable |
| S-003: 1.200 €, sí | Pendiente de Dirección |
| S-005: 95 €, no | Devuelta |

## Antes de entregarlo a un cliente

Pruebas con casos buenos y malos, envío repetido sin efecto, gestor de errores en cada escenario, responsable con nombre, contrato de encargado del tratamiento y revisión RGPD.
