---
titulo: Manual de administrador
subtitulo: Captura de facturas: configuración y mantenimiento
subtitulo_plantilla: Configuración y mantenimiento
fecha_ejemplo: 2027-03-11
---
| Campo | Valor |
|---|---|
| Administrador en el cliente | {{Administrador::Andrés Molina}} |
| Dónde se ejecuta | {{Entorno::Servidor en la UE a nombre del cliente (ficticio)}} |
| Herramienta y versión | {{Herramienta::n8n; lector en Python; flujo 1.0}} |
| Secretos | {{Secretos::Almacén de la plataforma; ninguna clave en este documento}} |

## Componentes

| Componente | Función | Configurable |
|---|---|---|
| {{Componente 1::Disparador de correo}} | {{Función 1::Recoge adjuntos}} | {{Config 1::Buzón y frecuencia}} |
| {{Componente 2::Lector y reglas}} | {{Función 2::Extrae y valida}} | {{Config 2::Tipos de IVA y tolerancia de 0,02 €}} |
| {{Componente 3::Exportador}} | {{Función 3::Genera el CSV}} | {{Config 3::Columnas y carpeta}} |
| {{Componente 4::Registro}} | {{Función 4::Guarda identificador, hora y resultado}} | {{Config 4::Conservación 12 meses}} |

## Tareas habituales

| Tarea | Pasos |
|---|---|
| Parar el flujo | {{Parar::Desactivar el flujo en n8n; registrar a mano}} |
| Reanudar | {{Reanudar::Activar y procesar los correos pendientes; los ya registrados se omiten}} |
| Cambiar una clave | {{Rotar::Crear la nueva, sustituir en el almacén, probar y revocar la anterior}} |
| Añadir un usuario | {{Alta::Cuenta nominativa con permisos mínimos y doble factor}} |
| Copia | {{Copia::Exportar el flujo tras cada cambio; copia diaria del servidor}} |

## Cambios

Cualquier cambio de reglas o destino se prueba con la muestra de referencia, se numera (1.1, 2.0) y se anota cómo revertirlo.

## Alertas

{{Alertas::Correo a Andrés Molina si falla una ejecución o si no hay ninguna en un día laborable.}}
