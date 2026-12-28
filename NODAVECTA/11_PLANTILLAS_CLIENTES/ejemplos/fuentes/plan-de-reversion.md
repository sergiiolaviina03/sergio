---
titulo: Plan de reversión (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Cómo volver al modo anterior
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-03-10
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Cliente | Distribuciones Arroyo Claro, S. L. (ficticia), Getafe |
| Interlocutor | Lucía Ferrer, gerente |
| Responsable en Nodavecta | Responsable de proyecto (ficticio) |
| Referencia | AC-REV-001 |

## Cuándo revertir

| Señal | Quién decide |
|---|---|
| Un importe o proveedor erróneo registrado sin aviso | Andrés Molina |
| Registros duplicados | Andrés Molina |
| Flujo parado más de 1 día laborable | Nuria Pons |

## Pasos

1. Desactivar el flujo en n8n.
2. Anotar la última factura registrada correctamente.
3. Anular en el programa de gestión los asientos erróneos, sin borrar el registro del flujo.
4. Volver al registro manual desde el buzón, desde la anotada.
5. Avisar a soporte y abrir incidencia P1.

## Recuperación

Corregir, probar con la muestra de referencia, reactivar y comprobar que las ya registradas se omiten.

## Ensayo

| Fecha | Quién | Tiempo | Resultado |
|---|---|---|---|
| 10-03-2027 | Nuria Pons | 5 minutos | Correcto |
