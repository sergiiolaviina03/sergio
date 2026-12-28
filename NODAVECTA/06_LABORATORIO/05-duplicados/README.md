# 05 · Limpieza de duplicados de clientes

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
El mismo cliente aparece tres veces con distintas grafías; se duplican envíos y se pierde el historial.

## Qué hace
Normaliza nombres, teléfonos y NIF, puntúa parejas, une solo las seguras y propone las dudosas para decidir.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 05-duplicados       # ejecución limpia; salidas en 05-duplicados/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/05-duplicados
python3 -m unittest             # todas las pruebas
```

Entrada: clientes.csv con columnas id;nombre;nif;email;telefono;ciudad.

- `clientes.csv`

## Diagrama
```mermaid
flowchart LR
  P0["Normalizar datos"]:::auto
  P1["Comparar por bloques"]:::auto
  P2["Unir lo seguro"]:::auto
  P3["Decidir lo dudoso"]:::humano
  P4["Fichero maestro propuesto"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Normalizar datos → Comparar por bloques → Unir lo seguro → [PERSONA: Decidir lo dudoso] → Fichero maestro propuesto

## Documentación técnica
Bloqueo por palabra, teléfono, email y NIF; similitud difflib más señales exactas; unión automática desde 0,90 y revisión desde 0,70; unión por conjuntos disjuntos.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- No modifica el fichero original: genera una propuesta y una tabla de correspondencias.
- Similitud de cadenas, sin conocimiento externo: dos empresas con nombres casi iguales pueden requerir revisión.
- Comparación por bloques pensada para miles, no millones, de registros.

## Documentación comercial
**Mensaje:** Una sola ficha por cliente, sin borrar nada a ciegas.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 1 operaciones al mes · 600 min a mano · 90 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 4,2 | 93,50 € | -26,50 € | no se recupera |
| Base | 8,5 | 187,00 € | 67,00 € | 28 meses |
| Alto (150 %) | 12,8 | 280,50 € | 160,50 € | 12 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Exportar la base del CRM o programa de facturación.
2. Acordar qué dato gana en cada campo.
3. Aplicar la unión en el sistema de origen con copia de seguridad previa.
