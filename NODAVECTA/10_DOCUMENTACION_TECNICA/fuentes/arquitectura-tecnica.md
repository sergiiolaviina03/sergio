---
titulo: Arquitectura técnica
subtitulo: Sistema interno, web, laboratorio y patrón de cada automatización
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Componentes propios

| Componente | Tecnología | Ubicación | Datos |
|---|---|---|---|
| Datos únicos | JSON | `_sistema/datos/` | Empresa, precios, método, marca |
| Generadores de documentos | Python, WeasyPrint, python-docx | `_sistema/lib/` | Sin datos personales |
| Web | HTML estático generado con Python | `03_WEB/` | Formularios, según configuración |
| Laboratorio | Python | `06_LABORATORIO/` | Solo ficticios |
| Sistema interno | Python 3.10+, SQLite, biblioteca estándar | `12_OPERACIONES/sistema/` | Datos de clientes, en local |

El sistema interno tiene tres piezas: `nucleo.py` (esquema, validación, cálculos, copias, presupuestos), `app.py` (interfaz web en `127.0.0.1:8765`) y `demo.py` (datos ficticios). Sin usuarios ni contraseña; comprueba la cabecera Host, usa CSRF y escapa el HTML. Lee `negocio.json`, así que debe ejecutarse dentro del proyecto.

## 2. Patrón de una automatización de cliente

```flujo
inicio: Disparador: correo, fichero, formulario o programación
paso: Validar la entrada y calcular la clave de idempotencia
paso: Extraer o transformar
ok: Comprobar reglas de negocio
humano: Bandeja de excepciones si algo no cumple
paso: Escribir en el sistema de destino
fin: Registro, alerta y archivo
```

## 3. Decisiones de diseño

| Decisión | Criterio |
|---|---|
| API o fichero o interfaz | API primero; fichero de importación si es fiable; interfaz (RPA) solo si no hay otra |
| Reglas o IA | Reglas si el caso se puede escribir; IA para texto libre, con umbral y revisión |
| Plataforma (Make, n8n, Power Automate) | Según licencias del cliente, volumen, ubicación de datos y quién la mantendrá |
| Código propio | Cuando las reglas o las pruebas no caben cómodamente en la plataforma |
| Titularidad | Cuentas y licencias a nombre del cliente siempre que sea posible |

## 4. Requisitos mínimos

- Entornos de pruebas y producción separados (obligatorio en proyecto; en piloto, al menos datos y destino de prueba).
- Idempotencia: la misma entrada dos veces no crea dos registros.
- Reintentos acotados con espera creciente; después, a excepciones.
- Registro con identificador, hora y resultado, sin contenidos sensibles.
- Parada con un solo interruptor y procedimiento manual escrito.
- Secretos fuera del código.

## 5. Ficha de arquitectura por proyecto

| Campo | Valor |
|---|---|
| Sistemas y método de conexión | [DETALLAR] |
| Dónde se ejecuta y en qué región | [DETALLAR] |
| Datos personales y base del encargo | [DETALLAR] |
| Volumen y límites de las API | [DETALLAR] |
| Coste mensual de terceros | [IMPORTE] |
| Cómo se revierte | [PASOS] |

## 6. Límites conocidos

El sistema interno está pensado para una persona: con más usuarios, migrar (ver `12_OPERACIONES/sistema/README.md`). El laboratorio demuestra técnicas, no son productos instalables en un cliente.
