---
titulo: Continuidad y recuperación
subtitulo: Qué hacer si falla el equipo, un proveedor o la única persona
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Riesgos y respuesta

| Suceso | Respuesta | Objetivo de recuperación |
|---|---|---|
| Equipo perdido o roto | Revocar sesiones, equipo de sustitución, restaurar copia | 2 días laborables |
| Cuenta comprometida | Cambiar credenciales, cerrar sesiones, revisar registros | Mismo día |
| Caída de un proveedor | Modo manual del cliente; reintentos sin duplicar | Según proveedor |
| Enfermedad o ausencia del titular | Aviso preparado y contacto de confianza | Aviso en 1 día |
| Base del sistema dañada | Datos y copias: restaurar la última copia | 1 hora |

Los objetivos son internos, no comprometidos con clientes.

## 2. Copias

| Qué | Cuándo | Dónde |
|---|---|---|
| Base del sistema interno | Semanal y antes de cambios | Soporte cifrado aparte |
| Documentos y contratos | Diaria | Servicio [SERVICIO] y copia aparte |
| Repositorios | En cada cambio | Remoto privado |
| Flujos de clientes | En cada entrega | Exportación versionada |

La base y las copias del sistema no van cifradas: el soporte debe estarlo.

## 3. Restaurar el sistema interno

1. Instalar Python 3.10 o superior y WeasyPrint.
2. Recuperar el proyecto desde la copia o repositorio.
3. `python3 app.py`, entrar en Datos y copias y restaurar el fichero. Sustituye todo y guarda antes el estado previo.
4. Comprobar recuentos de clientes, presupuestos y horas, y que el siguiente número de presupuesto es el esperado.

## 4. Si el titular no puede trabajar

- ☐ Persona de confianza designada: [NOMBRE].
- ☐ Sobre sellado con acceso de recuperación al gestor de contraseñas.
- ☐ Lista actualizada de clientes con mantenimiento y sus contactos.
- ☐ Cada cliente tiene documentación y exportaciones para que un tercero continúe.
- ☐ Texto preparado: qué deja de atenderse, desde cuándo y con quién hablar.

## 5. Ensayo

Trimestral: restaurar una copia en una carpeta vacía y anotar fecha, resultado y minutos empleados. Sin ensayo no se da la copia por buena.

| Fecha | Qué se restauró | Resultado | Minutos |
|---|---|---|---|
| [FECHA] | [COPIA] | [OK / FALLO] | [N] |
