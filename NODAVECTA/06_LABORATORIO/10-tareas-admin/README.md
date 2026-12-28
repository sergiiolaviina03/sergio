# 10 · Archivo y vencimientos administrativos

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
«scan_0032.pdf», «contrato FINAL bueno.txt»: nadie encuentra nada y los contratos se renuevan solos.

## Qué hace
Lee cada documento, lo clasifica, guarda una copia con nombre normalizado y avisa de los vencimientos próximos.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 10-tareas-admin       # ejecución limpia; salidas en 10-tareas-admin/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/10-tareas-admin
python3 -m unittest             # todas las pruebas
```

Entrada: Documentos .pdf (con texto) o .txt en una carpeta de entrada.

- `IMG_2291 (1).pdf`
- `IMG_2291.pdf`
- `acta.txt`
- `contrato FINAL bueno.txt`
- `documento(3).pdf`
- `notas sueltas.txt`
- `roto.pdf`
- `scan_0032.pdf`

## Diagrama
```mermaid
flowchart LR
  P0["Leer documento"]:::auto
  P1["Tipo, fecha y entidad"]:::auto
  P2["No clasificable"]:::humano
  P3["Copia renombrada"]:::auto
  P4["Vencimientos"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Leer documento → Tipo, fecha y entidad → [PERSONA: No clasificable] → Copia renombrada → Vencimientos

## Documentación técnica
pdfplumber y texto plano; reglas por cabecera; nombre AAAA-MM-DD_tipo_entidad_huella; duplicados por SHA-256.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- No borra ni mueve los originales: copia.
- Reconoce los tipos definidos en reglas (contrato, factura, nómina, póliza, acta).
- No hay OCR para documentos escaneados.

## Documentación comercial
**Mensaje:** Encuentra cualquier documento y entérate de las renovaciones antes de que pasen.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 120 operaciones al mes · 3 min a mano · 0,5 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 2,5 | 55,00 € | -65,00 € | no se recupera |
| Base | 5,0 | 110,00 € | -10,00 € | no se recupera |
| Alto (150 %) | 7,5 | 165,00 € | 45,00 € | 42 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Definir tipos documentales y plazos de conservación.
2. Conectar la carpeta de red o el almacenamiento en la nube.
3. Avisos de vencimiento por correo tras autorización.
