---
titulo: Presupuestación
subtitulo: Estimar, calcular el margen y no regalar horas
tipo: Manual
version: 1.0
fecha: 2026-12-28
clasificacion: Interno
aviso: BORRADOR OPERATIVO. Nodavecta aún no está constituida ni tiene clientes; los ejemplos son ficticios.
---

## 1. Tarifa

| Producto | Precio sin IVA | Horas de referencia |
|---|---|---|
| Conversación inicial | 0 € | 0,75 |
| Diagnóstico NODA | 550 € | 6 |
| Auditoría | desde 1.700 € | 20 |
| Piloto | desde 1.900 € | 18 |
| Proyecto | desde 5.200 € | 52 |
| Formación (hasta 10, 3 h) | 450 € | |
| Hora de consultoría | 65 € | |

Son precios propuestos para validar. El análisis financiero recomienda revisar formación, bolsa de horas y mantenimiento; no se cambia la tarifa sin decidirlo en la fuente `_sistema/datos/negocio.json`.

## 2. Estimar horas

| Componente | Horas orientativas |
|---|---|
| Flujo de complejidad baja, media, alta | 14, 18, 32 |
| Cada flujo adicional | 75 % del primero |
| Cada sistema por encima de 2 | 6 |
| Lectura de documentos y bandeja de revisión | 10 |
| Evaluación y control de IA | 14 |
| Depuración y carga de datos | 12 |
| Cada sesión de formación | 4 |

Es el mismo cálculo que el estimador de la web. Intervalo: desde horas × 0,85 × 65 € (nunca por debajo del mínimo del paquete) hasta horas × 1,3 × 65 €.

## 3. Comprobar el margen

- Horas reales previstas = horas estimadas × 1,25 más preventa y garantía.
- Ingreso por hora real = precio / horas reales. Coste mínimo de la hora propia: **42,76 €**.
- Si el ingreso por hora real queda cerca o por debajo del coste mínimo, subir el precio o recortar alcance.

> [!EJEMPLO]
> EJEMPLO FICTICIO. Piloto de facturas: 18 + 10 = 28 h. Intervalo 1.900 € a 2.400 €. Se ofrecen 2.400 €. Con un 25 % de desviación son 35 h: 68,57 €/h antes de preventa y garantía.

## 4. Emitir

1. Sistema interno, Presupuestos: cliente, fecha y validez de 30 días. Numera `NOD-AAAA-NNN` sin reutilizar.
2. Líneas claras; terceros aparte; descuento del diagnóstico (50 %, piloto contratado en 60 días) como línea negativa.
3. Condiciones: 50 % a la firma y 50 % a la aceptación, pago a 30 días como máximo.
4. Generar PDF, revisarlo y enviarlo desde tu correo; marcar como enviado lo bloquea.
5. Crear un seguimiento a 7 días.

- ☐ Incluye y excluye.
- ☐ Supuestos.
- ☐ Plazo desde accesos.
- ☐ Criterios de aceptación.
- ☐ Titular y NIF en Ajustes.

> [!AVISO]
> El presupuesto no es una factura. Retenciones e IVA dependen de la forma jurídica: confirmarlo con la gestoría.
