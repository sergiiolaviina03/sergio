# 15 · Agente con herramientas y supervisión

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
Atender una petición obliga a mirar documentación, clientes y almacén y después escribir en otro sistema.

## Qué hace
Entiende la petición por reglas, consulta herramientas de lectura, propone las acciones de escritura y solo las ejecuta si una persona las aprueba. No usa un LLM.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 15-agente       # ejecución limpia; salidas en 15-agente/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/15-agente
python3 -m unittest             # todas las pruebas
```

Entrada: peticiones.txt (una por línea), clientes.csv, stock.csv y documentos .md.

- `clientes.csv`
- `manual_interno.md`
- `peticiones.txt`
- `stock.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Petición"]:::auto
  P1["Filtro de manipulación"]:::auto
  P2["Planificar y consultar"]:::auto
  P3["Aprobar toda escritura"]:::humano
  P4["Traza"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Petición → Filtro de manipulación → Planificar y consultar → [PERSONA: Aprobar toda escritura] → Traza

## Documentación técnica
Planificador determinista (sin LLM), 7 herramientas con permisos lectura, escritura o prohibida, máximo 6 pasos, identificador de acción idempotente. La recuperación reutiliza la demo 07.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- El planificador son reglas: solo entiende las intenciones programadas. No razona ni improvisa.
- Las acciones escriben en ficheros locales de la demo.
- La detección de inyección por patrones es un apoyo; la barrera real son los permisos y la aprobación.

## Documentación comercial
**Mensaje:** Un asistente que consulta por ti y nunca toca nada sin permiso.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Proyecto de automatización (desde 5.200,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 200 operaciones al mes · 6 min a mano · 2 min con revisión · coste de la hora de trabajo 22,00 € · implantación 5.200,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 6,7 | 146,67 € | 26,67 € | no se recupera |
| Base | 13,3 | 293,33 € | 173,33 € | 30 meses |
| Alto (150 %) | 20,0 | 440,00 € | 320,00 € | 16 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Listar herramientas y permisos con el cliente.
2. Conectar cada herramienta por API con credencial de mínimo privilegio.
3. Si se sustituye el planificador por un LLM, mantener permisos, aprobación y límites, y probar ataques.
