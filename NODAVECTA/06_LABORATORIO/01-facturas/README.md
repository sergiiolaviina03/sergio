# 01 · Lectura y registro de facturas

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Las facturas de proveedores se teclean a mano y los errores aparecen al cierre.

## Qué hace
Lee cada PDF, extrae emisor, NIF, número, fecha e importes, comprueba cuadres y duplicados y genera el registro.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 01-facturas       # ejecución limpia; salidas en 01-facturas/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/01-facturas
python3 -m unittest             # todas las pruebas
```

Entrada: Facturas en PDF con texto seleccionable (se pueden subir más).

- `fra_agua_2201.pdf`
- `fra_corrupta.pdf`
- `fra_descuadre_90.pdf`
- `fra_escaneada.pdf`
- `fra_hosting_77.pdf`
- `fra_limpieza_118.pdf`
- `fra_nif_erroneo_5.pdf`
- `fra_papeleria_0412.pdf`
- `fra_papeleria_0412_copia.pdf`

## Diagrama
```mermaid
flowchart LR
  P0["Llega el PDF"]:::auto
  P1["Extraer texto y campos"]:::auto
  P2["Comprobar NIF, cuadre y duplicado"]:::auto
  P3["Revisar lo que no cuadra"]:::humano
  P4["Registro CSV y Excel"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Llega el PDF → Extraer texto y campos → Comprobar NIF, cuadre y duplicado → [PERSONA: Revisar lo que no cuadra] → Registro CSV y Excel

## Documentación técnica
pdfplumber para el texto; expresiones regulares por etiqueta; validación de dígito de control de NIF/CIF, cuadre base + IVA y clave NIF+número contra duplicados. Huella SHA-256 para idempotencia.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Solo PDF con texto: no hay OCR; los escaneados van a revisión.
- La extracción usa reglas sobre etiquetas habituales en castellano; un diseño de factura nuevo puede requerir ajustar reglas.
- Un solo tipo de IVA por factura; sin recargo de equivalencia ni rectificativas.

## Documentación comercial
**Mensaje:** Deja de teclear facturas. El sistema registra las que cuadran y te enseña solo las que necesitan tu criterio.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 200 operaciones al mes · 4 min a mano · 1 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 5,0 | 110,00 € | -10,00 € | no se recupera |
| Base | 10,0 | 220,00 € | 100,00 € | 19 meses |
| Alto (150 %) | 15,0 | 330,00 € | 210,00 € | 9 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Recoger 30–50 facturas reales y ajustar las reglas por proveedor.
2. Conectar la salida al programa contable (importación CSV o API).
3. Si hay escaneados, añadir OCR y medir su tasa de error antes de confiar en él.
