---
titulo: Gestión de accesos y credenciales
subtitulo: Alta, uso, rotación y baja
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR. La empresa aún no está constituida: nada de esto describe una operación en marcha.
---

> [!LEGAL]
> Documento de trabajo, no asesoramiento jurídico. Revisarlo con un profesional y actualizarlo con los datos y proveedores reales antes de aplicarlo.

## Reglas

1. Una cuenta por persona. No se comparten usuarios.
2. Autenticación multifactor obligatoria, preferiblemente con llave de seguridad o aplicación; evitar SMS cuando haya alternativa.
3. Contraseñas largas, únicas y generadas en un gestor de contraseñas: [PRODUCTO].
4. Las credenciales nunca viajan por correo, chat, tiques, capturas ni código. Se entregan con la función de compartición del gestor o las introduce el cliente.
5. En automatizaciones, cuenta de servicio específica, con permisos mínimos y claves en el almacén de secretos de la plataforma.
6. El dominio, el alojamiento y el correo tienen dos administradores o, si solo hay una persona, códigos de recuperación impresos en lugar seguro.

## Alta de un acceso de cliente

| Paso | Comprobación |
|---|---|
| Solicitud | Sistema, motivo, permisos, fecha de fin |
| Aprobación | La da el cliente por escrito |
| Creación | Cuenta nominativa o de servicio en el sistema del cliente |
| Registro | Inventario de accesos (sin contraseñas) |

## Inventario de accesos

| Cliente | Sistema | Cuenta | Permisos | Alta | Revisión | Baja |
|---|---|---|---|---|---|---|
| [CLIENTE] | [SISTEMA] | [CUENTA] | [PERMISOS] | [FECHA] | [FECHA] | |

## Rotación y revisión

- Revisión trimestral de accesos: lo que no se usa se retira.
- Rotación de claves al menos cada [12] meses y de inmediato ante sospecha, salida de una persona o exposición accidental.

## Baja

En [1] día laborable desde que termine la necesidad: revocar cuentas, tokens y sesiones, rotar secretos compartidos, borrar copias locales y dejar constancia. El cliente confirma.

## Si una credencial se expone

1. Revocarla o cambiarla primero; borrar el mensaje o el fichero no basta.
2. Revisar los registros de uso.
3. Valorar si es una violación de datos y seguir el procedimiento de brechas.

## Recurso

[INCIBE: autenticación](https://www.incibe.es/empresas/tematicas/autenticacion).
