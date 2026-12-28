# Power Automate: guía de montaje paso a paso (no es un paquete importable)

**Aviso.** Aquí no hay ningún `.zip` ni solución. Microsoft documenta cómo exportar e importar paquetes de flujos, pero no el formato interno para escribirlos a mano, así que no se puede generar uno y garantizar que se importe. Estos tres montajes **no se han ejecutado en Power Automate**.

Documentación oficial consultada el 28/12/2026:

- Exportar e importar: <https://learn.microsoft.com/en-us/power-automate/export-import-flow-non-solution>
- Aprobaciones: <https://learn.microsoft.com/en-us/connectors/approvals/>
- Disparador HTTP: <https://learn.microsoft.com/en-us/power-automate/oauth-authentication>
- Correo: <https://learn.microsoft.com/en-us/connectors/office365/>

Los nombres aparecen en inglés, como en la documentación; en tu pantalla pueden estar traducidos. Comprueba en tu licencia qué conectores son prémium antes de prometer nada a un cliente.

## 1. Triaje de correo (equivale a la demo 02)

1. Flujo de nube automatizado con el disparador **When a new email arrives (V3)**, apuntando a una carpeta de pruebas.
2. **Condición** de riesgo: el asunto o el cuerpo contiene «ignora las instrucciones», «nuevo IBAN», «cambio de cuenta», «mis datos» o «RGPD». Si se cumple, anótalo en una lista y avisa a una persona. No redactes nada.
3. Si no, condiciones anidadas: «no funciona», «avería», «error» (Incidencia); «presupuesto», «cuánto cuesta», «precio» (Presupuesto); «factura», «transferencia» (Factura); «cita», «reunión», «agendar» (Cita). Si no encaja en ninguna, va a la persona.
4. En las categorías claras usa **Draft an email message**. No uses ninguna acción de envío.

El cuerpo llega en HTML: conviértelo a texto antes de comparar y prueba con correos reales, porque estas condiciones no desempatan entre categorías como la demo.

## 2. Formulario validado (equivale a la demo 11)

1. Disparador **When an HTTP request is received**. Indica el esquema JSON con `id_envio`, `nombre`, `email`, `nif`, `cp`, `consentimiento`, `web_oculta`.
2. En «quién puede activar el flujo», no dejes **Anyone** salvo para pruebas: cualquiera con la URL podría dispararlo. Restringe a usuarios de tu organización.
3. **Condición** de validez: `id_envio` y `nombre` rellenos, `email` con una sola `@` y un punto en el dominio, `cp` de cinco cifras, `consentimiento` verdadero y `web_oculta` vacío.
4. Busca `id_envio` en la lista de altas: si ya existe, responde sin crear otra.
5. Responde con la acción de respuesta HTTP: 200 si es válido, 422 si no.
6. El dígito de control del NIF/CIF no se comprueba con condiciones: hazlo en el sistema de destino o márcalo como «sin verificar».

## 3. Aprobación de gastos (equivale a la demo 14)

1. Disparador manual o un formulario con `id`, `solicitante`, `importe`, `justificante`.
2. Si `importe` ≥ 30 y no hay justificante: **Devuelta**.
3. Si no, y `importe` ≤ 50: **Aprobada automática**.
4. En el resto: **Start and wait for an approval**, asignada a Dirección si `importe` ≥ 800 y al responsable si no. La respuesta es `Approve` o `Reject` (distingue mayúsculas).
5. Comprueba que el aprobador no sea el solicitante y guarda quién decidió, cuándo y su comentario.

| Prueba (importe, justificante) | Resultado esperado |
|---|---|
| S-001: 22,40 €, no | Aprobada automática |
| S-002: 186 €, sí | Pendiente del responsable |
| S-003: 1.200 €, sí | Pendiente de Dirección |
| S-005: 95 €, no | Devuelta |

## Antes de entregarlo a un cliente

Rama de error en cada acción externa, envío repetido sin efecto, propietario secundario del flujo, contrato de encargado del tratamiento y revisión RGPD. Cuando funcione, exporta tu propio paquete y guárdalo como copia.
