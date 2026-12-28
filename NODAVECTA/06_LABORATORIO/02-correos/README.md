# 02 · Triaje y borradores de correo

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
El buzón compartido mezcla pedidos, incidencias y publicidad; lo urgente se pierde.

## Qué hace
Lee mensajes .eml, los clasifica por reglas, asigna prioridad y responsable y deja un borrador para que una persona lo revise y envíe.

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py 02-correos       # ejecución limpia; salidas en 02-correos/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/02-correos
python3 -m unittest             # todas las pruebas
```

Entrada: Ficheros .eml (editables o se pueden subir nuevos).

- `01.eml`
- `02.eml`
- `03.eml`
- `04.eml`
- `05.eml`
- `06.eml`
- `07.eml`
- `08.eml`
- `09_danado.eml`

## Diagrama
```mermaid
flowchart LR
  P0["Leer .eml"]:::auto
  P1["Puntuar categorías y prioridad"]:::auto
  P2["Dudas, fraude y RGPD"]:::humano
  P3["Borrador sin enviar"]:::auto
  P4["Bandeja ordenada"]:::auto
  P0 --> P1 --> P2 --> P3 --> P4
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
Leer .eml → Puntuar categorías y prioridad → [PERSONA: Dudas, fraude y RGPD] → Borrador sin enviar → Bandeja ordenada

## Documentación técnica
Módulo email de la biblioteca estándar; reglas ponderadas (el asunto puntúa doble); umbral de confianza por diferencia entre las dos primeras categorías; borradores .eml con X-Unsent.

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
- Clasificación por palabras clave ponderadas, sin modelo de lenguaje: no entiende ironías ni contexto.
- Lee ficheros .eml; la conexión a un buzón real (IMAP o Microsoft 365) se configura en el proyecto del cliente.
- Nunca envía: solo genera borradores.

## Documentación comercial
**Mensaje:** Lo urgente arriba, lo repetitivo con respuesta preparada y lo delicado siempre en manos de una persona.

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** Piloto (desde 1.900,00 €, sin IVA) y, después, Cuidado Base (120,00 €/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: 600 operaciones al mes · 2 min a mano · 0,6 min con revisión · coste de la hora de trabajo 22,00 € · implantación 1.900,00 € · mantenimiento 120,00 €/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
| Prudente (50 % del volumen) | 7,0 | 154,00 € | 34,00 € | 56 meses |
| Base | 14,0 | 308,00 € | 188,00 € | 10 meses |
| Alto (150 %) | 21,0 | 462,00 € | 342,00 € | 6 meses |

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
1. Etiquetar 200 correos reales para calibrar reglas y medir aciertos.
2. Conectar IMAP o Microsoft Graph con permisos de solo lectura y borradores.
3. Valorar un modelo de lenguaje solo si las reglas no alcanzan, con revisión RGPD.
