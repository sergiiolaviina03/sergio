---
titulo: Automatizar pedidos e inventario en una pyme
slug: automatizar-pedidos-e-inventario
descripcion: Unificar canales de pedido, mantener el stock fiable, calcular el punto de pedido y evitar compras automáticas erróneas.
categoria: tutorial
cluster: datos-y-documentos
keyword: automatizar pedidos e inventario
intencion: informativa
fecha: 2026-12-28
relacionados: excepciones-en-automatizacion,idempotencia-y-reintentos,automatizar-informes
---
Automatiza primero la entrada de pedidos y la actualización del stock con un único registro maestro. Después, los avisos de reposición. La compra automática, solo al final y con límites. Si el inventario del sistema no coincide con el de la estantería, ninguna automatización lo arreglará.

## Paso 1. Una sola verdad

Decide qué sistema manda sobre las existencias: ERP, programa de gestión o tienda en línea. Los demás leen de él. Cada artículo necesita un código único; «camiseta azul M» escrita de tres formas son tres productos para una máquina.

## Paso 2. Unificar canales

```flujo
inicio: Pedido por web, correo o teléfono
paso: Validar código, cantidad y cliente
humano: Resolver artículos no reconocidos
paso: Reservar stock
paso: Crear orden de preparación
ok: Conciliar pedidos recibidos y servidos
fin: Estado comunicado al cliente
```

Cada pedido lleva un identificador único para que un reintento no lo duplique. Lo explica [idempotencia y reintentos](/recursos/idempotencia-y-reintentos/).

## Paso 3. Punto de pedido

**Punto de pedido = consumo medio diario × plazo de entrega + stock de seguridad**

Ejemplo (hipotético): se venden 12 unidades al día, el proveedor tarda 6 días y se quiere un colchón de 30 unidades. 12 × 6 + 30 = **102 unidades**. Cuando el disponible (físico menos reservado más pedido en camino) baja de 102, se avisa.

| Situación | Físico | Reservado | En camino | Disponible | ¿Pedir? |
|---|---|---|---|---|---|
| A | 130 | 10 | 0 | 120 | No |
| B | 110 | 20 | 0 | 90 | Sí |
| C | 90 | 10 | 40 | 120 | No |

El caso C muestra el error típico: ignorar lo ya pedido y comprar dos veces.

## Paso 4. Recuento y ajustes

El sistema se desvía por roturas, devoluciones y errores de preparación. Programa recuentos cíclicos (pocos artículos cada día, los de más rotación más a menudo) y registra el motivo de cada ajuste.

## Ejemplo de tiempo (hipotético)

200 pedidos al mes tecleados desde correo, 6 minutos cada uno: **20 horas**. Con extracción y validación, 80 % sin intervención y 20 % (40 pedidos) a 6 minutos: 4 horas. Libera 16 horas al mes. El 80 % depende de cómo lleguen los pedidos: si son mensajes de voz o fotos de una libreta, será mucho menor.

## Excepciones típicas

- Código inexistente o ambiguo.
- Cantidad muy superior a lo habitual.
- Cliente bloqueado por impago.
- Stock insuficiente: decidir entre parcial, sustituto o esperar.
- Precio distinto del acordado.

Ninguna debe resolverse sola sin una regla escrita.

## Errores que salen caros

- Sincronización en dos sentidos sin decidir quién gana, que sobrescribe datos.
- Vender en la web stock que ya está reservado para el mostrador.
- Compras automáticas sin importe máximo.
- Usar ventas de un mes de campaña como consumo medio.
- Olvidar unidades de medida (cajas frente a unidades).

## Compra automática: condiciones

Activa solo si el artículo es estable, el proveedor tiene un canal fiable, hay un tope de importe y una persona puede anular antes del envío. Empieza generando el borrador de pedido, no enviándolo.

## Antes de conectar: limpiar el catálogo

Exporta los artículos y busca códigos duplicados, unidades inconsistentes y productos descatalogados. Crea una tabla de equivalencias para los nombres que usan los clientes («caja azul 12u») con tus códigos. Esta tabla es lo que convierte pedidos en texto libre en líneas fiables, y conviene revisarla cuando entra un producto nuevo.

## Indicadores

- Diferencia entre stock del sistema y recuento físico, por artículo.
- Roturas de stock al mes.
- Pedidos con error de preparación.
- Porcentaje de pedidos que entran sin tocar.
- Valor del stock inmovilizado.

Mídelos antes. Automatizar la entrada reduce tecleo, pero si la diferencia de inventario no baja, el problema está en la recepción o la preparación.

## Puesta en marcha por canales

Empieza por el canal más estructurado (tienda web) y deja el teléfono y el mensaje para el final. Durante las primeras semanas, concilia a diario pedidos recibidos con órdenes creadas y con expediciones. Si los tres totales no coinciden, para y revisa antes de seguir.

## Preguntas habituales

### ¿Necesito un ERP?

No siempre. Con pocos artículos y un solo canal, el programa de facturación o la tienda pueden llevar el stock. Con varios almacenes, canales y lotes, una hoja compartida deja de ser fiable y conviene un sistema con reservas.

### ¿Y los lotes y caducidades?

Deben registrarse en la recepción y respetarse al preparar, normalmente sacando primero lo que antes vence. Si la trazabilidad es obligatoria en tu sector, diséñala desde el principio.

### ¿Cómo manejo devoluciones?

Como un flujo propio: entrada, inspección, decisión de reponer o desechar y abono. Volver a sumar stock sin inspeccionar estropea el inventario.

### ¿Qué pasa si cae la conexión?

Los pedidos deben quedar en cola y procesarse después sin duplicarse, con un procedimiento manual documentado.

## Lista antes de activar

Comprueba con el almacén:

- [ ] Los códigos de artículo son únicos y las unidades están claras.
- [ ] Un mismo pedido enviado dos veces no se registra dos veces.
- [ ] Un artículo sin stock genera una decisión, no un error silencioso.
- [ ] Las reservas se liberan al anular un pedido.
- [ ] Existe tope de importe para cualquier borrador de compra.
- [ ] Se sabe preparar pedidos a mano si el sistema no está disponible.
- [ ] Alguien revisa cada día la cola de líneas no reconocidas.

Anota quién hace cada comprobación y cada cuánto; una lista sin responsable deja de revisarse al segundo mes.

## Límites

La fórmula supone demanda bastante regular; productos estacionales, de moda o de cola larga piden otro tratamiento y mucho juicio. No predice promociones ni rupturas del proveedor.

Prueba la [demo de inventario](/demos/13-inventario/) con datos ficticios. Lee sobre [excepciones](/recursos/excepciones-en-automatizacion/) y el sector [distribuidores](/sectores/distribuidores/) o [comercios](/sectores/comercios/).

> [!CTA]
> Envíanos un extracto ficticio o anonimizado de pedidos y stock desde [presupuesto](/presupuesto/) y vemos qué canal atacar primero.
