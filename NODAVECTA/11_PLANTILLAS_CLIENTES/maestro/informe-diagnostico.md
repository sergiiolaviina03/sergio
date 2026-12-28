---
titulo: Informe de diagnóstico
subtitulo: Diagnóstico NODA
fecha_ejemplo: 2027-01-28
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-DIA-001}} |

%T > [!NOTA]
%T > Máximo 5 procesos. Cada cifra debe indicar si es medida, del sistema o estimada.

## 1. Resumen para dirección

{{Conclusión principal en tres frases::Se han revisado 5 procesos. El único candidato a piloto es la captura de facturas de proveedor (Índice NODA {p1_idx}), que hoy ocupa {p1_manual} horas al mes. El resto requiere condiciones previas o no compensa todavía.}}

**Decisión propuesta:** {{Construir, simplificar o descartar::construir un piloto de captura de facturas; no automatizar de momento los otros cuatro procesos.}}

## 2. Contexto y método

| Aspecto | Detalle |
|---|---|
| Actividad y tamaño | {{Actividad y plantilla::Distribución de productos de limpieza e higiene para hostelería; 14 personas}} |
| Sesión | {{Fecha y duración::19-01-2027, 90 minutos}} |
| Personas entrevistadas | {{Personas::Lucía Ferrer (gerente), Andrés Molina (administración), Nuria Pons (administrativa)}} |
| Sistemas | {{Sistemas revisados::Correo corporativo, programa de gestión con importación CSV, hojas de cálculo}} |
| Base de las cifras | {{Medido, sistema o estimado::Volúmenes del programa de gestión (últimos 3 meses); minutos cronometrados en 10 casos de facturas y estimados por el equipo en el resto}} |

## 3. Situación actual del proceso prioritario

```flujo
inicio: {{Disparador::La factura llega por correo, en papel o como foto}}
paso: {{Paso actual 1::Nuria la abre y teclea proveedor, número, fecha e importes}}
paso: {{Paso actual 2::Guarda el PDF en una carpeta por mes}}
humano: {{Control actual::Andrés busca duplicados de memoria antes de pagar}}
fin: {{Resultado actual::Asiento registrado en el programa de gestión}}
```

## 4. Hallazgos

| N.º | Hallazgo | Evidencia | Efecto |
|---|---|---|---|
| 1 | {{Hallazgo 1::Las facturas entran por tres vías}} | {{Evidencia 1::Observación de 10 casos}} | {{Efecto 1::Retrasos y duplicados}} |
| 2 | {{Hallazgo 2::Maestro de proveedores con fichas repetidas}} | {{Evidencia 2::Exportación del programa}} | {{Efecto 2::Asientos en la ficha equivocada}} |
| 3 | {{Hallazgo 3::El cierre mensual genera horas extra}} | {{Evidencia 3::6 h al mes pagadas, según gerencia}} | {{Efecto 3::Coste directo estimado: {evit} al mes}} |
| 4 | {{Hallazgo 4::Las reclamaciones de cobro dependen de la memoria}} | {{Evidencia 4::Entrevista}} | {{Efecto 4::Vencimientos sin seguimiento}} |

## 5. Puntuación de procesos

Cada criterio se puntúa de 1 a 5 con las anclas del informe de oportunidades, a partir de datos observados.

| Proceso | Índice NODA | Banda |
|---|---|---|
| {{Proceso 1::{p1_nombre}}} | {{Índice 1::{p1_idx}}} | {{Banda 1::{p1_banda}}} |
| {{Proceso 2::{p2_nombre}}} | {{Índice 2::{p2_idx}}} | {{Banda 2::{p2_banda}}} |
| {{Proceso 3::{p3_nombre}}} | {{Índice 3::{p3_idx}}} | {{Banda 3::{p3_banda}}} |
| {{Proceso 4::{p4_nombre}}} | {{Índice 4::{p4_idx}}} | {{Banda 4::{p4_banda}}} |
| {{Proceso 5::{p5_nombre}}} | {{Índice 5::{p5_idx}}} | {{Banda 5::{p5_banda}}} |

## 6. Recomendaciones y hoja de ruta

1. {{Recomendación sin tecnología::Depurar el maestro de proveedores y usar un único buzón de facturas (antes del piloto).}}
2. {{Recomendación de piloto::Piloto de captura de facturas con revisión humana.}}
3. {{Recomendación posterior::Revisar cobros a los 3 meses, ya con el mismo plan de mantenimiento.}}

| Cuándo | Acción | Responsable |
|---|---|---|
| {{Plazo 1::Semanas 1-2}} | {{Acción 1::Depurar proveedores y crear buzón único}} | {{Responsable 1::Andrés Molina}} |
| {{Plazo 2::Semanas 3-9}} | {{Acción 2::Piloto, pruebas e implantación}} | {{Responsable 2::Nodavecta y Nuria Pons}} |
| {{Plazo 3::3 meses después}} | {{Acción 3::Medir resultados y decidir siguiente paso}} | {{Responsable 3::Lucía Ferrer}} |

## 7. Límites de este diagnóstico

{{Límites::No hubo observación presencial prolongada ni revisión técnica del programa de gestión; la importación CSV se verifica antes de construir. Las cifras estimadas pueden cambiar.}}
