# Sistema interno Nodavecta

Aplicación local para llevar clientes, oportunidades (con Índice NODA), proyectos, horas, presupuestos, mantenimientos, incidencias y automatizaciones. Python 3.10+ y SQLite. Sin cuotas ni servicios externos.

## Arrancar

```bash
cd 12_OPERACIONES/sistema
python3 app.py --demo    # datos FICTICIOS en datos/demo.db
python3 app.py           # base real, datos/nodavecta.db (empieza vacía)
```

Abrir `http://127.0.0.1:8765`. Opción `--puerto N`. Para recrear la demo: `python3 demo.py`.
Los PDF necesitan WeasyPrint (`pip install weasyprint`); el resto es biblioteca estándar. La app lee `_sistema/datos/negocio.json` y las fuentes de `_sistema/fuentes/`, así que debe ejecutarse dentro del proyecto.

Antes del primer presupuesto real: completar titular, NIF y domicilio en **Ajustes**.

## Qué hace

- Avisos en Inicio: seguimientos y tareas vencidos, entregables retrasados y renovaciones a 60 días.
- Presupuestos numerados `NOD-AAAA-NNN` (no se reutilizan), con IVA y PDF. Al marcarlos como enviados quedan bloqueados. **No envía correos.**
- Rentabilidad por proyecto: horas reales, desviación, margen y euros por hora.
- Informe mensual en pantalla y PDF.
- CSV por listado (separador `;`, UTF-8). La importación añade filas, no actualiza, y es todo o nada. Los textos que empiezan por `= + - @` se exportan con un apóstrofo delante.
- Copia y restauración desde **Datos y copias**. Restaurar sustituye todo y guarda antes el estado previo en `datos/backups/`.

## Seguridad y límites

- Solo escucha en `127.0.0.1`; comprueba las cabeceras Host y Origin; CSRF y escape de HTML.
- La base y las copias se crean con permisos de solo propietario (Linux y macOS; en Windows depende de la carpeta).
- Restaurar valida tipos, fechas y estados antes de sustituir nada. La importación CSV admite hasta 20.000 filas por archivo.
- **No tiene contraseña ni usuarios:** cualquier persona o programa con acceso a tu equipo puede entrar. No exponerla en red ni con túneles. Usar el equipo con bloqueo y disco cifrado.
- La base y las copias no van cifradas. `.gitignore` las excluye; no copiarlas a carpetas públicas.
- Pensada para una persona. No es un programa de facturación: las facturas (Verifactu incluido) deben salir de un software homologado.
- Protección de datos: registrar el tratamiento y borrar los contactos cuando proceda (revisar con un profesional).

## Pruebas

```bash
python3 -m unittest discover -s tests
```

Capturas de la demo en `07_CAPTURAS_REALES/sistema/`; se regeneran con `python3 _sistema/construir.py` (o `node capturar.js URL` con la demo en marcha).

## Migrar a HubSpot, Holded u Odoo

Cuándo: más de una persona, necesidad de correo y calendario integrados o de facturación en la misma herramienta.

1. Descargar una copia `.db` y archivarla.
2. Exportar CSV en este orden: clientes, contactos, oportunidades, proyectos, tareas, horas, presupuestos, mantenimientos.
3. Importar respetando las relaciones: la columna `id` es la clave; `cliente_id` apunta a `clientes.id`. Guardar el `id` antiguo en un campo propio para cruzarlo.
4. Comprobar recuentos y sumas antes de dejar de usar la app.

| Aquí | HubSpot | Holded | Odoo |
|---|---|---|---|
| clientes | Empresas | Contactos | Contactos (empresa) |
| contactos | Contactos | Personas de contacto | Contactos (persona) |
| oportunidades | Negocios | CRM: oportunidades | CRM |
| proyectos y tareas | Proyectos o tareas, según plan | Proyectos | Proyecto |
| horas | No es su función principal | Control de tiempos | Partes de horas |
| presupuestos | Presupuestos, según plan | Presupuestos | Ventas |
| mantenimientos | Negocios recurrentes | Facturas recurrentes | Suscripciones, según edición |

Los nombres, planes, límites y formatos de importación de cada producto cambian: verificarlos en su documentación antes de contratar. Los CSV exportan solo datos propios; las líneas de presupuesto y los ajustes están en la base `.db`.
