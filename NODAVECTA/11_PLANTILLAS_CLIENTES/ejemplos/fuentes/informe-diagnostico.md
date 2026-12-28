---
titulo: Informe de diagnóstico (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Diagnóstico NODA
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-01-28
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Cliente | Distribuciones Arroyo Claro, S. L. (ficticia), Getafe |
| Interlocutor | Lucía Ferrer, gerente |
| Responsable en Nodavecta | Responsable de proyecto (ficticio) |
| Referencia | AC-DIA-001 |


## 1. Resumen para dirección

Se han revisado 5 procesos. El único candidato a piloto es la captura de facturas de proveedor (Índice NODA 70), que hoy ocupa 42,0 horas al mes. El resto requiere condiciones previas o no compensa todavía.

**Decisión propuesta:** construir un piloto de captura de facturas; no automatizar de momento los otros cuatro procesos.

## 2. Contexto y método

| Aspecto | Detalle |
|---|---|
| Actividad y tamaño | Distribución de productos de limpieza e higiene para hostelería; 14 personas |
| Sesión | 19-01-2027, 90 minutos |
| Personas entrevistadas | Lucía Ferrer (gerente), Andrés Molina (administración), Nuria Pons (administrativa) |
| Sistemas | Correo corporativo, programa de gestión con importación CSV, hojas de cálculo |
| Base de las cifras | Volúmenes del programa de gestión (últimos 3 meses); minutos cronometrados en 10 casos de facturas y estimados por el equipo en el resto |

## 3. Situación actual del proceso prioritario

```flujo
inicio: La factura llega por correo, en papel o como foto
paso: Nuria la abre y teclea proveedor, número, fecha e importes
paso: Guarda el PDF en una carpeta por mes
humano: Andrés busca duplicados de memoria antes de pagar
fin: Asiento registrado en el programa de gestión
```

## 4. Hallazgos

| N.º | Hallazgo | Evidencia | Efecto |
|---|---|---|---|
| 1 | Las facturas entran por tres vías | Observación de 10 casos | Retrasos y duplicados |
| 2 | Maestro de proveedores con fichas repetidas | Exportación del programa | Asientos en la ficha equivocada |
| 3 | El cierre mensual genera horas extra | 6 h al mes pagadas, según gerencia | Coste directo estimado: 132 € al mes |
| 4 | Las reclamaciones de cobro dependen de la memoria | Entrevista | Vencimientos sin seguimiento |

## 5. Puntuación de procesos

Cada criterio se puntúa de 1 a 5 con las anclas del informe de oportunidades, a partir de datos observados.

| Proceso | Índice NODA | Banda |
|---|---|---|
| Captura y registro de facturas de proveedor | 70 | Prioridad alta |
| Recordatorios de cobro | 54 | Con condiciones |
| Pedidos recibidos por correo | 48 | No todavía |
| Informe semanal de ventas | 54 | Con condiciones |
| Alta de clientes nuevos | 31 | No todavía |

## 6. Recomendaciones y hoja de ruta

1. Depurar el maestro de proveedores y usar un único buzón de facturas (antes del piloto).
2. Piloto de captura de facturas con revisión humana.
3. Revisar cobros a los 3 meses, ya con el mismo plan de mantenimiento.

| Cuándo | Acción | Responsable |
|---|---|---|
| Semanas 1-2 | Depurar proveedores y crear buzón único | Andrés Molina |
| Semanas 3-9 | Piloto, pruebas e implantación | Nodavecta y Nuria Pons |
| 3 meses después | Medir resultados y decidir siguiente paso | Lucía Ferrer |

## 7. Límites de este diagnóstico

No hubo observación presencial prolongada ni revisión técnica del programa de gestión; la importación CSV se verifica antes de construir. Las cifras estimadas pueden cambiar.
