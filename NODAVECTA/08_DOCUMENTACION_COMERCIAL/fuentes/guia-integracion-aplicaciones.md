---
titulo: Guía de integración de aplicaciones
subtitulo: Que los programas compartan datos sin duplicar, perder ni romperse en silencio
tipo: Guía
version: 1.0
fecha: 2026-12-28
clasificacion: Público
aviso: Los ejemplos y datos son SIMULADOS. Nodavecta está en fase de lanzamiento y todavía no tiene clientes.
---
## Qué es integrar

Es que un dato se escriba una vez y llegue donde haga falta, con una fuente que manda. Antes de conectar, responda por cada dato: ¿quién es su dueño?, ¿en qué sentido viaja?, ¿qué pasa si ambos lados lo cambian?

| Dato (ejemplo) | Manda | Recibe | Conflicto |
|---|---|---|---|
| Ficha de cliente | CRM | Facturación y correo | Decide una persona |
| Precio | Programa de gestión | Tienda en línea | Gana el programa |
| Stock | Almacén | Tienda y marketplaces | Reserva antes de vender |
| Factura | Facturación | Contabilidad | No se edita en destino |

## Las vías, de mejor a peor

| Vía | Cuándo | Comentario |
|---|---|---|
| Conector incluido en el programa | Existe y cubre el caso | La más barata |
| API | El proveedor la ofrece | Estable si está documentada |
| Webhook | Hace falta reaccionar al momento | Requiere recibir y confirmar |
| Ficheros programados (CSV, XLSX) | Sin API pero con exportación | Sencillo y auditable |
| Automatización de pantalla (RPA) | No hay otra | Frágil ante cambios de interfaz |

Ver [RPA frente a API](https://nodavecta.es/recursos/rpa-vs-api/) y [webhooks](https://nodavecta.es/recursos/webhooks-explicados/).

## Un pedido que no se pierde ni se duplica

```flujo
inicio: Evento: pedido nuevo en la tienda
ok: Verificar origen y guardar el evento
ok: ¿Ya se procesó este identificador?
paso: Crear el pedido en el programa de gestión
paso: Reintentar con espera si falla
humano: Resolver la cola de fallos persistentes
fin: Conciliar pedidos de origen y destino cada día
```

Los tres mecanismos que evitan la mayoría de los desastres son: **identificador único** para no repetir, **reintentos con cola** para no perder y **conciliación periódica** para detectar lo que escapó. Ver [idempotencia y reintentos](https://nodavecta.es/recursos/idempotencia-y-reintentos/).

## Entradas validadas

Un sistema ajeno o un formulario público es una puerta. En la demostración de formularios, de diez envíos ficticios se dan de alta dos; se filtra un robot, un repetido no produce efecto y el resto se rechaza o se revisa.

![Cada envío con su resultado y motivo](../recortes/formularios-resultado.png)

La demo procesa un fichero de cargas; en producción el punto de entrada necesita firma, límite de peticiones y registro. [Probarla](https://nodavecta.es/demos/11-formularios/).

## Ejemplo de reposición

La demostración de inventario calcula existencias desde movimientos y propone pedidos como borrador; marca un dato incoherente (stock negativo) en lugar de disimularlo.

![Pedidos propuestos y situación de existencias](../recortes/inventario-resultado.png)

## Plataformas de automatización

Make, n8n, Power Automate y Zapier resuelven buena parte de las integraciones con pantalla visual. No diseñan por usted los reintentos ni el control de duplicados. La comparación detallada está en la [comparativa de tecnologías](https://nodavecta.es/recursos/make-vs-n8n-vs-power-automate/).

## Seguridad mínima

- Cuentas de servicio a nombre de la empresa, con permisos justos.
- Claves en un gestor, nunca en hojas o correos.
- Registros sin datos personales innecesarios y con plazo de borrado.
- Contrato de encargo (artículo 28 del RGPD) con cada proveedor que trate datos.
- Un plan manual para el día que el sistema ajeno caiga.

## Coste orientativo

Integrar una tienda en línea con el programa de gestión: entre 5.300 y 12.800 € y 20 a 100 € al mes de terceros. Sincronizar contactos entre CRM, correo y facturación: entre 1.900 y 3.800 € y 15 a 50 € al mes. Son rangos del catálogo, no presupuestos.

> [!CTA]
> Mándenos la lista de programas que usa y qué copia a mano entre ellos. [Presupuesto](https://nodavecta.es/presupuesto/).
