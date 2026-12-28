# 11 · Formularios validados antes de entrar al sistema

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Los formularios llegan con NIF erróneos, repetidos o de robots, y alguien los limpia a mano.

## Qué hace
Valida cada envío, filtra robots, exige consentimiento, evita duplicados y prepara el acuse de recibo.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 11-formularios       # ejecución limpia; salidas en 11-formularios/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/11-formularios
python3 -m unittest             # todas las pruebas
```

Entrada: envios.jsonl (una carga JSON por línea, como las que enviaría un formulario web).

- `envios.jsonl`

## Diagrama
```mermaid
flowchart LR
  P0["Recibir envío"]:::auto
  P1["Antispam"]:::auto
  P2["Validar datos y consentimiento"]:::auto
  P3["Alterados o dudosos"]:::humano
  P4["Alta y acuse"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Recibir envío → Antispam → Validar datos y consentimiento → [PERSONA: Alterados o dudosos] → Alta y acuse

## Documentación técnica
Validación de NIF, IBAN (mod 97), CP, email y teléfono; campo trampa y tiempo mínimo; clave de idempotencia y huella de contenido. Flujo n8n verificado en `n8n/11-formulario-validado.json`.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- No expone un webhook público: procesa un fichero de cargas. En producción se añade un punto de entrada con firma y límite de peticiones.
- Comprueba el formato de NIF e IBAN, no que existan.
- El texto de consentimiento debe revisarlo un jurista.

## Documentación comercial
**Mensaje:** Los datos entran limpios o no entran.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 150 operaciones al mes · 5 min a mano · 0,5 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 5,6 | 123,75 € | 3,75 € | no se recupera |
| Base | 11,2 | 247,50 € | 127,50 € | 15 meses |
| Alto (150 %) | 16,9 | 371,25 € | 251,25 € | 8 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Publicar un punto de entrada con HTTPS, firma y límite de peticiones.
2. Revisar el texto de consentimiento con un jurista.
3. Conectar el alta con el sistema de gestión.
