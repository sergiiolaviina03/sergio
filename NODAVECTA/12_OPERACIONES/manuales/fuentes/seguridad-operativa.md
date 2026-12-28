---
titulo: Seguridad operativa
subtitulo: Rutinas diarias. La política completa está en 15_LEGAL_Y_SEGURIDAD
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Qué documento manda

| Tema | Documento en `15_LEGAL_Y_SEGURIDAD/` |
|---|---|
| Principios, clasificación, equipos, copias | politica-de-seguridad |
| Alta, rotación y baja de accesos | gestion-de-accesos-y-credenciales |
| Incidentes y brechas | respuesta-a-brechas |
| Uso de IA | uso-de-inteligencia-artificial |
| Datos por cuenta del cliente | encargo-de-tratamiento |

Este manual solo dice **cuándo** se hace cada cosa. Rol: titular.

## 2. Al empezar un proyecto

- ☐ Carpeta cifrada y repositorio privado del cliente.
- ☐ Encargo de tratamiento firmado si hay datos personales.
- ☐ Accesos con cuenta de servicio, permisos mínimos y fecha de fin, anotados en el inventario.
- ☐ Datos de prueba ficticios o anonimizados.
- ☐ Proveedores revisados antes de enviarles datos.

## 3. Cada día

- Bloquear el equipo al levantarse; no pegar secretos en chats ni asistentes de IA.
- Desconfiar de cambios de cuenta bancaria o urgencias por correo: confirmar por un segundo canal conocido.
- El sistema interno solo en `127.0.0.1`; nunca con túneles ni puertos abiertos.

## 4. Antes de activar en producción

- ☐ Secretos en el almacén de la plataforma, no en el código.
- ☐ Registro sin contenidos sensibles.
- ☐ Interruptor de parada probado.
- ☐ Acciones irreversibles con aprobación humana.
- ☐ Si hay IA: prueba de inyección de instrucciones superada.

## 5. Calendario

| Frecuencia | Tarea |
|---|---|
| Semanal | Copia de la base del sistema interno a soporte cifrado |
| Trimestral | Revisar accesos y restaurar una copia |
| Anual | Rotar claves, revisar política y proveedores, repasar suplantación |

> [!EJEMPLO]
> EJEMPLO FICTICIO. Un proveedor «comunica» un nuevo IBAN por correo. El flujo lo marca y administración llama al teléfono que ya tenía en la ficha.
