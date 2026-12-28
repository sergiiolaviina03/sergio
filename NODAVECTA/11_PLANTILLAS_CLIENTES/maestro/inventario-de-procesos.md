---
titulo: Inventario de procesos
subtitulo: Procesos candidatos y línea base
fecha_ejemplo: 2027-01-19
---
| Campo | Valor |
|---|---|
| Cliente | {{Cliente::Distribuciones Arroyo Claro, S. L. (ficticia), Getafe}} |
| Interlocutor | {{Interlocutor y cargo::Lucía Ferrer, gerente}} |
| Responsable en Nodavecta | {{Responsable en Nodavecta::Responsable de proyecto (ficticio)}} |
| Referencia | {{Referencia::AC-INV-001}} |

%T > [!NOTA]
%T > Un proceso sin responsable no se puntúa. Horas al mes = volumen × minutos / 60.

## Inventario

| ID | Proceso | Responsable | Volumen/mes | Min por caso | Horas/mes |
|---|---|---|---|---|---|
| P1 | {{Proceso 1::{p1_nombre}}} | {{Responsable 1::Andrés Molina}} | {{Volumen 1::{p1_ops}}} | {{Minutos 1::{p1_mm}}} | {{Horas 1::{p1_manual}}} |
| P2 | {{Proceso 2::{p2_nombre}}} | {{Responsable 2::Andrés Molina}} | {{Volumen 2::{p2_ops}}} | {{Minutos 2::{p2_mm}}} | {{Horas 2::{p2_manual}}} |
| P3 | {{Proceso 3::{p3_nombre}}} | {{Responsable 3::Lucía Ferrer}} | {{Volumen 3::{p3_ops}}} | {{Minutos 3::{p3_mm}}} | {{Horas 3::{p3_manual}}} |
| P4 | {{Proceso 4::{p4_nombre}}} | {{Responsable 4::Lucía Ferrer}} | {{Volumen 4::{p4_ops}}} | {{Minutos 4::{p4_mm}}} | {{Horas 4::{p4_manual}}} |
| P5 | {{Proceso 5::{p5_nombre}}} | {{Responsable 5::Nuria Pons}} | {{Volumen 5::{p5_ops}}} | {{Minutos 5::{p5_mm}}} | {{Horas 5::{p5_manual}}} |
| | **Total** | | | | {{Total de horas::{total_h_manual}}} |

## Ficha por proceso

| Proceso | Entra | Sale | Sistemas | Excepciones habituales |
|---|---|---|---|---|
| P1 | {{Entrada 1::PDF, foto o papel}} | {{Salida 1::Asiento y archivo}} | {{Sistemas 1::Correo, programa de gestión}} | {{Excepciones 1::Proveedor nuevo, dos tipos de IVA, escaneado ilegible}} |
| P2 | {{Entrada 2::Listado de vencidos}} | {{Salida 2::Correo al cliente}} | {{Sistemas 2::Programa de gestión, correo}} | {{Excepciones 2::Factura discutida, pago aplazado}} |
| P3 | {{Entrada 3::Correo en texto libre o adjunto}} | {{Salida 3::Pedido grabado}} | {{Sistemas 3::Correo, programa de gestión}} | {{Excepciones 3::«Lo de siempre», cajas o unidades}} |
| P4 | {{Entrada 4::Exportaciones de ventas}} | {{Salida 4::Informe semanal}} | {{Sistemas 4::Programa de gestión, hoja de cálculo}} | {{Excepciones 4::Devoluciones de la semana anterior}} |
| P5 | {{Entrada 5::Datos por correo o teléfono}} | {{Salida 5::Ficha de cliente}} | {{Sistemas 5::Programa de gestión}} | {{Excepciones 5::Datos fiscales incompletos}} |
