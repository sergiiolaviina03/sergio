---
titulo: Manual de operaciones
subtitulo: Cómo funciona Nodavecta cuando la lleva una persona
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Alcance y roles

Nodavecta empieza con una sola persona. Los roles se mantienen separados sobre el papel para saber qué sombrero se lleva y para poder delegar más adelante.

| Rol | Responde de | Hoy | Primer relevo razonable |
|---|---|---|---|
| Dirección | Precios, alcance, contratos, qué no se acepta | Titular | No se delega |
| Consultoría | Conversación, diagnóstico, auditoría, propuesta | Titular | Consultor colaborador |
| Construcción | Flujos, código, pruebas, despliegue | Titular | Técnico colaborador |
| Soporte | Incidencias, mantenimiento, informes | Titular | Técnico colaborador |
| Administración | Presupuestos, facturas, cobros, copias | Titular | Gestoría externa |

> [!AVISO]
> Trabajar en solitario tiene un punto débil: nadie revisa lo que se entrega y nadie cubre una baja. Se compensa con listas de control, pausa de 24 horas antes de la prueba final y el plan de `12_OPERACIONES/manuales/continuidad-y-recuperacion.pdf`.

## 2. Dónde vive cada cosa

| Información | Sitio | Nota |
|---|---|---|
| Clientes, contactos, oportunidades, proyectos, horas, presupuestos, mantenimientos, incidencias, versiones | Sistema interno (`12_OPERACIONES/sistema`) | Local, sin contraseña: equipo cifrado y bloqueado |
| Contratos y entregables firmados | Carpeta por cliente, cifrada | Fuera del repositorio |
| Código y flujos | Repositorio privado, uno por cliente | Sin secretos |
| Credenciales | Gestor de contraseñas | Ver `15_LEGAL_Y_SEGURIDAD/gestion-de-accesos-y-credenciales.pdf` |
| Facturas | Software de facturación homologado | El sistema interno no factura |

Arranque del sistema: `python3 app.py` en `12_OPERACIONES/sistema` y abrir `http://127.0.0.1:8765`. Para practicar: `python3 app.py --demo`, que usa datos ficticios.

## 3. Ritmo de trabajo

### Cada día (15 minutos)

1. Abrir Inicio: seguimientos y tareas vencidos, entregables retrasados y renovaciones a 60 días.
2. Revisar el buzón de soporte y clasificar incidencias antes de ponerse a construir.
3. Anotar las horas del día anterior que falten.

### Cada viernes (1 hora)

- ☐ Horas cargadas en todos los proyectos.
- ☐ Desviación de horas de cada proyecto revisada en Rentabilidad.
- ☐ Cada oportunidad abierta tiene un seguimiento con fecha.
- ☐ Copia de la base descargada desde Datos y copias.
- ☐ Plan de la semana siguiente con como máximo 2 proyectos en construcción.

### Cada mes (medio día)

- ☐ Informes mensuales de mantenimiento enviados antes del día 10.
- ☐ Facturas emitidas y cobros comprobados.
- ☐ Accesos de clientes sin uso retirados (trimestral como mínimo).
- ☐ Copia restaurada en una carpeta de prueba (trimestral como mínimo).

## 4. Capacidad

El modelo financiero supone 140 horas de trabajo al mes y un 60 % dedicado a entrega: **84 horas**. Con una desviación prevista del 25 %, un piloto de 18 horas ocupa unas 29,5 horas reales y un proyecto de 52 unas 81 (`14_FINANZAS/analisis-rentabilidad.pdf`).

| Regla | Criterio |
|---|---|
| Aceptar un proyecto | Caben sus horas reales en las 84 h del mes junto al mantenimiento ya contratado |
| Simultaneidad | Máximo 2 proyectos en construcción |
| Si no cabe | Se da fecha de inicio posterior por escrito; no se promete antes |

## 5. Criterios para decir que no

- El proceso no tiene responsable en el cliente.
- Riesgo 5 o datos 1 sin un análisis específico pagado.
- Se pide actuar sin revisión humana sobre pagos, borrados o decisiones sobre personas.
- Se pide saltarse condiciones de una plataforma o tratar datos sin base legítima.
- Se exige un ahorro garantizado.

> [!EJEMPLO]
> EJEMPLO FICTICIO. Un comercio pide que un agente conteste y devuelva dinero sin revisión. Se ofrece preparar la devolución y que una persona la apruebe. Si no lo acepta, no se presupuesta.
