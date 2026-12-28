---
titulo: Propuesta técnica (ejemplo ficticio)
subtitulo: Distribuciones Arroyo Claro, S. L. · Piloto de captura de facturas
tipo: Ejemplo cumplimentado
version: 1.0
fecha: 2027-02-02
clasificacion: Cliente
aviso: EJEMPLO FICTICIO. La empresa, las personas, las fechas y las cifras son inventadas para mostrar el formato. No es un caso real.
---
| Campo | Valor |
|---|---|
| Cliente | Distribuciones Arroyo Claro, S. L. (ficticia), Getafe |
| Interlocutor | Lucía Ferrer, gerente |
| Responsable en Nodavecta | Responsable de proyecto (ficticio) |
| Referencia | AC-PRO-T-001 |

## 1. Objetivo medible

Registrar las facturas de proveedor sin teclear sus datos en al menos el 80 % de los casos, con revisión humana del resto y ninguna contabilizada sin aceptación.

## 2. Flujo propuesto

```flujo
inicio: Factura en el buzón único
paso: Extraer emisor, NIF, número, fecha e importes
ok: Cuadre de base, IVA y total; NIF y duplicados
humano: Nuria revisa las excepciones en una bandeja
paso: Generar fichero de importación al programa de gestión
fin: Borrador de asiento y PDF archivado
```

## 3. Alcance

**Incluido:** un flujo y dos sistemas (correo y programa de gestión por importación CSV), reglas acordadas, pruebas, manual, 1 sesión de formación y 30 días de corrección de defectos.

**Excluido:** OCR de fotos y escaneados (van a revisión), pagos, contabilización automática, migración de históricos, licencias y cambios de alcance.

## 4. Excepciones

| Caso | Qué hace el sistema | Quién decide |
|---|---|---|
| Falta un campo | A revisión | Nuria Pons |
| Posible duplicado | No registra y avisa | Andrés Molina |
| Proveedor nuevo | A revisión hasta crear la ficha | Andrés Molina |
| Sin texto legible | A revisión con el PDF | Nuria Pons |

## 5. Datos, seguridad y tecnología

| Aspecto | Propuesta |
|---|---|
| Herramienta | n8n con lectura de PDF con texto en Python; sin modelo de IA en el piloto |
| Alojamiento | Servidor en la UE a nombre del cliente, coste estimado 25 € al mes |
| Datos personales | Contactos que figuren en las facturas; encargo de tratamiento firmado antes de empezar |
| Reversión | Desactivar el flujo y volver al registro manual |

## 6. Criterios de aceptación

| N.º | Criterio |
|---|---|
| 1 | Muestra de 60 facturas: ninguna registrada con importe, NIF o número erróneo sin ir a revisión |
| 2 | Al menos el 80 % de la muestra se registra sin revisión |
| 3 | Una factura repetida no se registra dos veces |
| 4 | Si el destino no está disponible, no se pierde ni duplica nada |

## 7. Lo que necesitamos

50 facturas reales variadas como mínimo, buzón único, ejemplo del fichero de importación, maestro de proveedores depurado y una persona disponible 2 horas por semana.
