---
titulo: Manual de administrador (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Captura de facturas: configuración y mantenimiento
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-03-11
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Administrador en el cliente | Andrés Molina |
| Dónde se ejecuta | Servidor en la UE a nombre del cliente (ficticio) |
| Herramienta y versión | n8n; lector en Python; flujo 1.0 |
| Secretos | Almacén de la plataforma; ninguna clave en este documento |

## Componentes

| Componente | Función | Configurable |
|---|---|---|
| Disparador de correo | Recoge adjuntos | Buzón y frecuencia |
| Lector y reglas | Extrae y valida | Tipos de IVA y tolerancia de 0,02 € |
| Exportador | Genera el CSV | Columnas y carpeta |
| Registro | Guarda identificador, hora y resultado | Conservación 12 meses |

## Tareas habituales

| Tarea | Pasos |
|---|---|
| Parar el flujo | Desactivar el flujo en n8n; registrar a mano |
| Reanudar | Activar y procesar los correos pendientes; los ya registrados se omiten |
| Cambiar una clave | Crear la nueva, sustituir en el almacén, probar y revocar la anterior |
| Añadir un usuario | Cuenta nominativa con permisos mínimos y doble factor |
| Copia | Exportar el flujo tras cada cambio; copia diaria del servidor |

## Cambios

Cualquier cambio de reglas o destino se prueba con la muestra de referencia, se numera (1.1, 2.0) y se anota cómo revertirlo.

## Alertas

Correo a Andrés Molina si falla una ejecución o si no hay ninguna en un día laborable.
