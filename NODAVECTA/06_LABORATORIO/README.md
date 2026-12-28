# Laboratorio de automatizaciones Nodavecta

Quince demostraciones que se ejecutan de verdad en local, con Python 3, sin claves ni conexión. **Todos los datos son ficticios.**

```bash
pip install -r requirements.txt
python3 app.py              # web en http://127.0.0.1:8765 (solo este equipo)
python3 run_all.py          # ejecuta las 15 desde cero
python3 -m unittest         # pruebas
python3 generar_datos.py    # regenera las entradas sintéticas
python3 generar_docs.py     # regenera README y resumen.json
```

| Demo | Nombre |
|---|---|
| [01-facturas](01-facturas/README.md) | Lectura y registro de facturas |
| [02-correos](02-correos/README.md) | Triaje y borradores de correo |
| [03-presupuestos](03-presupuestos/README.md) | Presupuestos a partir de solicitudes |
| [04-informes-excel](04-informes-excel/README.md) | Consolidación de Excel e informe |
| [05-duplicados](05-duplicados/README.md) | Limpieza de duplicados de clientes |
| [06-incidencias](06-incidencias/README.md) | Registro y escalado de incidencias |
| [07-asistente-documental](07-asistente-documental/README.md) | Asistente sobre documentación interna |
| [08-crm](08-crm/README.md) | Contactos y seguimiento comercial (CRM) |
| [09-conciliacion](09-conciliacion/README.md) | Conciliación bancaria |
| [10-tareas-admin](10-tareas-admin/README.md) | Archivo y vencimientos administrativos |
| [11-formularios](11-formularios/README.md) | Formularios validados antes de entrar al sistema |
| [12-informe-direccion](12-informe-direccion/README.md) | Informe mensual de dirección |
| [13-inventario](13-inventario/README.md) | Control de existencias y reposición |
| [14-aprobaciones](14-aprobaciones/README.md) | Aprobación de gastos y compras |
| [15-agente](15-agente/README.md) | Agente con herramientas y supervisión |

## Alcance, sin adornos
- **Sin modelo de lenguaje.** Las demos 07 y 15 usan búsqueda BM25 y reglas. `comun/llm_adapter.py` es un adaptador opcional que **no se ha ejecutado** contra ningún proveedor.
- **Sin OCR.** Solo PDF con texto; los escaneados van a revisión.
- **Sin conexiones externas.** No leen buzones, bancos ni CRM reales y no envían nada.
- La web es un banco de pruebas local de un solo usuario, sin autenticación: no publicarla en internet.

## Seguridad aplicada
Escucha solo en 127.0.0.1; comprueba la cabecera Host; token antifalsificación en formularios; todo texto escapado y política CSP sin scripts; límites de 2 MB por fichero y 4 MB por petición; lista blanca de extensiones y nombres saneados; CSV y Excel neutralizados contra inyección de fórmulas; límite de tamaño descomprimido en XLSX y DOCX; filas y columnas acotadas; los PDF se leen en un proceso aparte con tiempo y memoria limitados. `tests/test_hostil.py` reproduce los ataques. No hay revisión externa.

## n8n
En `n8n/` hay tres flujos (correo, formulario con webhook y aprobación de gastos). Verificados con n8n 1.123.112 el 2026-12-28: 7/7 comprobaciones correctas (importación, ejecución de los dos manuales y llamadas al webhook). Detalle en `n8n/verificacion.json`; se repite con `python3 n8n/verificar.py /ruta/al/binario/n8n`. Replican la lógica esencial, no la demo completa, y no incluyen conexiones a sistemas del cliente. No hay flujos verificados para Make, Power Automate ni Zapier.

## Make y Power Automate
[Guía de montaje en Make](make/README.md) y [en Power Automate](power-automate/README.md). Son instrucciones paso a paso, **no ficheros importables**, y no se han ejecutado en esas plataformas.

## Capturas y vídeos
En `../07_CAPTURAS_REALES/laboratorio/`, generados con `node herramientas/capturar.js http://127.0.0.1:8765` y la web en marcha.
