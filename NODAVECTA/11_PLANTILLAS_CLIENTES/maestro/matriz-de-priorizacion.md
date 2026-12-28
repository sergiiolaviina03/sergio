---
titulo: Matriz de priorización
subtitulo: Impacto frente a esfuerzo
fecha_ejemplo: 2027-01-28
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-MAT-001}} |

## Regla

Impacto alto: horas liberadas de 15 o más al mes. Esfuerzo alto: complejidad técnica de 4 o 5. El Índice NODA ordena dentro de cada cuadrante.

## Datos

| Proceso | Horas liberadas/mes | Complejidad | Índice |
|---|---|---|---|
| {{Proceso 1::{p1_nombre}}} | {{Horas liberadas 1::{p1_h}}} | {{Complejidad 1::{p1_complejidad}}} | {{Índice 1::{p1_idx}}} |
| {{Proceso 2::{p2_nombre}}} | {{Horas liberadas 2::{p2_h}}} | {{Complejidad 2::{p2_complejidad}}} | {{Índice 2::{p2_idx}}} |
| {{Proceso 3::{p3_nombre}}} | {{Horas liberadas 3::{p3_h}}} | {{Complejidad 3::{p3_complejidad}}} | {{Índice 3::{p3_idx}}} |
| {{Proceso 4::{p4_nombre}}} | {{Horas liberadas 4::{p4_h}}} | {{Complejidad 4::{p4_complejidad}}} | {{Índice 4::{p4_idx}}} |
| {{Proceso 5::{p5_nombre}}} | {{Horas liberadas 5::{p5_h}}} | {{Complejidad 5::{p5_complejidad}}} | {{Índice 5::{p5_idx}}} |

## Matriz

| | Esfuerzo bajo o medio | Esfuerzo alto |
|---|---|---|
| **Impacto alto** | {{Hacer primero::P1 (facturas)}} | {{Planificar::P3 (pedidos)}} |
| **Impacto bajo** | {{Mejorar sin proyecto::P2, P4, P5}} | {{Descartar::Ninguno}} |

## Orden acordado

1. {{Primero::P1: piloto.}}
2. {{Segundo::P4, P2 y P5: mejoras internas sin desarrollo.}}
3. {{Tercero::P3: revisar cuando el catálogo esté unificado.}}

**Acordado por:** {{Nombre y fecha::Lucía Ferrer, 28-01-2027}}
