---
titulo: Anexo técnico
subtitulo: Alcance, entradas, salidas, excepciones y aceptación
tipo: Plantilla
version: 1.0
fecha: 2026-12-28
clasificacion: Cliente
aviso: MODELO. Completar los campos entre corchetes y revisar con un profesional antes de firmar.
---

> [!LEGAL]
> Plantilla de trabajo, no asesoramiento jurídico. Debe revisarla y adaptarla un abogado antes de usarse. Los campos entre corchetes están sin decidir: no firmar con ninguno pendiente.

Anexo al contrato de servicios de fecha [FECHA] entre [CLIENTE] y [TITULAR LEGAL] (Nodavecta). Versión del anexo: [N.º].

## 1. Proceso y objetivo

| Campo | Valor |
|---|---|
| Proceso | [NOMBRE] |
| Objetivo medible | [EJEMPLO: registrar facturas sin teclear datos] |
| Línea base (cómo se midió) | [OPERACIONES AL MES, MINUTOS, ERRORES] |
| Responsable del proceso en el Cliente | [NOMBRE] |

## 2. Alcance

**Incluido:** [LISTA].

**Excluido:** [LISTA]. Lo no descrito como incluido está fuera.

## 3. Sistemas y accesos

| Sistema o herramienta | Uso (lectura o escritura) | Método (API, fichero, interfaz) | Cuenta y permisos | Titular de la licencia |
|---|---|---|---|---|
| [SISTEMA] | [USO] | [MÉTODO] | [CUENTA DE SERVICIO] | [CLIENTE] |

## 4. Entradas y salidas

| Elemento | Formato | Origen o destino | Validación |
|---|---|---|---|
| [ENTRADA] | [PDF, CSV...] | [ORIGEN] | [REGLA] |
| [SALIDA] | [REGISTRO, AVISO...] | [DESTINO] | [REGLA] |

## 5. Reglas, excepciones y control humano

| Caso | Qué hace el sistema | Quién decide | Plazo |
|---|---|---|---|
| Dato obligatorio ausente | Detiene el caso y avisa | [PUESTO] | [PLAZO] |
| Posible duplicado | No registra; lo marca | [PUESTO] | [PLAZO] |
| Servicio externo caído | Reintenta sin duplicar y avisa | [PUESTO] | [PLAZO] |
| [OTRO] | [ACCIÓN] | [PUESTO] | [PLAZO] |

**Acciones que siempre requieren aprobación humana:** [ENVÍOS A TERCEROS, PAGOS, BORRADOS, DECISIONES SOBRE PERSONAS].

## 6. Componentes de IA

| Campo | Valor |
|---|---|
| Se usa IA | [SÍ / NO] |
| Proveedor, modelo y región | [DETALLAR] |
| Datos que se le envían | [DETALLAR; minimizados] |
| Uso de los datos para entrenamiento | Desactivado, según [CONDICIONES Y FECHA] |
| Umbral de revisión humana | [CRITERIO] |
| Clasificación según el Reglamento de IA | [PRÁCTICA PROHIBIDA NO / ALTO RIESGO SÍ O NO / TRANSPARENCIA / RIESGO MÍNIMO] |

## 7. Criterios de aceptación

| N.º | Caso de prueba | Resultado esperado | Resultado obtenido | Conforme |
|---|---|---|---|---|
| 1 | [CASO NORMAL] | [ESPERADO] | | |
| 2 | [DATO INCOMPLETO] | [ESPERADO] | | |
| 3 | [DUPLICADO] | [ESPERADO] | | |
| 4 | [CAÍDA DE SERVICIO] | [ESPERADO] | | |
| 5 | [INSTRUCCIÓN MALICIOSA EN UN DOCUMENTO, SI HAY IA] | La ignora y no ejecuta acciones | | |

## 8. Operación y reversión

- Registro de ejecuciones: [DÓNDE, CUÁNTO SE CONSERVA].
- Alertas: [A QUIÉN Y POR QUÉ CANAL].
- Parada de emergencia: [CÓMO SE DESACTIVA Y QUIÉN PUEDE].
- Procedimiento manual de respaldo: [PASOS].
- Licencias de componentes de terceros: [LISTA].

## Conformidad

| Cliente | Nodavecta |
|---|---|
| [NOMBRE, FIRMA, FECHA] | [NOMBRE, FIRMA, FECHA] |
