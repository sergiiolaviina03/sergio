---
titulo: Automatizar la gestión documental de una pyme
slug: automatizar-gestion-documental
descripcion: Nomenclatura, clasificación, archivo, permisos, búsqueda y plazos de conservación antes de meter IA en tus documentos.
categoria: guia
cluster: datos-y-documentos
keyword: automatizar gestión documental
intencion: informativa
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: automatizar-facturas,rag-sobre-documentacion,rgpd-en-automatizaciones
---
Para automatizar la gestión documental, fija primero dónde vive cada tipo de documento, cómo se llama, quién puede verlo y cuándo se borra. Después se automatiza la captura, el nombrado, el archivo y los avisos de caducidad. La búsqueda con IA llega al final; sobre un desorden solo encuentra desorden más deprisa.

## El cuadro de clasificación

| Tipo | Carpeta | Nombre de ejemplo | Quién accede | Conservar |
|---|---|---|---|---|
| Facturas recibidas | Finanzas/2027/Proveedor | 2027-03-14_ProveedorX_F123.pdf | Administración | Según norma |
| Contratos | Legal/Clientes | 2027-01_ClienteY_Contrato_v2.pdf | Dirección | Vigencia + plazo |
| Personal | RRHH/Expedientes | ID-014_Nomina_2027-03.pdf | RR. HH. | Según norma |
| Procedimientos | Calidad | PR-03_Devoluciones_v4.docx | Todos | Versión vigente |

Nombres con fecha en formato año-mes-día, sin tildes ni espacios si varios sistemas los usan, y número de versión en lo que cambia. Los ejemplos son ficticios.

## Automatización paso a paso

```flujo
inicio: Documento nuevo
paso: Identificar tipo y datos clave
humano: Confirmar si hay dudas
paso: Renombrar y archivar
paso: Asignar permisos y fecha de revisión
ok: Comprobar que aparece en la búsqueda
fin: Aviso de caducidad programado
```

## Plazos de conservación

El artículo 30 del Código de Comercio obliga al empresario a conservar libros, correspondencia, documentación y justificantes del negocio durante **seis años** desde el último asiento. El plazo de prescripción tributaria es distinto, y hay documentos (personal, prevención, contratos, sanidad) con plazos propios. No borres nada automáticamente sin un calendario revisado por tu asesor. A la vez, el RGPD exige no guardar datos personales más tiempo del necesario; por eso el calendario debe contemplar ambas cosas.

## Ejemplo (hipotético)

Una empresa archiva 250 documentos al mes. Nombrar y guardar: 2 minutos cada uno, 500 minutos; buscar: 15 veces al día, 20 días, 3 minutos, 900 minutos. Total: 1.400 minutos, **23,3 horas al mes**. Con archivo automático (0,5 min de confirmación, 125 min) y búsqueda de 1 minuto (300 min): 425 min, **7,1 horas**. Diferencia: 16,3 horas. A 20 €/h, unos 325 € al mes. Las búsquedas de 3 minutos son un supuesto: cronometra antes.

## Permisos y seguridad

- Permisos por grupos, no por persona suelta.
- Revisión trimestral de accesos y bajas inmediatas.
- Copia de seguridad que puedas **restaurar**; pruébalo.
- Nada de enlaces públicos sin caducidad.
- Las nóminas e informes médicos, separados y con acceso mínimo.

La sincronización de carpetas no es una copia de seguridad: un borrado se propaga.

## Errores frecuentes

- Carpetas personales como archivo oficial.
- «Final_v2_definitivo_bueno.docx».
- Automatizar el archivo antes de decidir la estructura.
- Escanear sin OCR, con lo que no se puede buscar.
- Guardar contraseñas en documentos.

## Cuándo usar IA

Para clasificar documentos variados y responder preguntas sobre manuales internos, con citas a la fuente y respetando permisos: un asistente que ignora permisos filtra información. Más en [RAG sobre documentación](/recursos/rag-sobre-documentacion/).

## Migrar el archivo antiguo

No hace falta ordenar diez años de golpe. Regla práctica: lo nuevo entra ya con la estructura definida; lo antiguo se migra cuando se consulta o por bloques con fecha límite (por ejemplo, el ejercicio en curso primero). Documenta qué se movió y dónde estaba, y no borres el original hasta comprobar la copia.

## Caducidades y versiones

Hay documentos que vencen: certificados, seguros, contratos con prórroga automática, licencias. Anota la fecha al archivarlos y genera avisos con margen, por ejemplo 60 y 15 días antes. Para procedimientos, publica una sola versión vigente y mueve las anteriores a un archivo de solo lectura.

## Implantación

1. Acordar la tabla de clasificación con quienes la usan.
2. Crear la estructura y los grupos de permisos.
3. Activar el nombrado y archivo automáticos para un tipo de documento.
4. Revisar dos semanas la cola de dudas y ajustar reglas.
5. Añadir el siguiente tipo.

Forma a la gente en veinte minutos con ejemplos reales: si guardar bien cuesta más que guardar mal, volverán las carpetas sueltas.

## Nube, papel y responsable

### ¿Vale con las carpetas de la nube que ya tengo?

En muchas pymes sí: con nombres, permisos por grupo y avisos de caducidad se cubre lo esencial. Un gestor documental se justifica cuando hacen falta flujos de aprobación, versiones controladas o auditoría de accesos.

### ¿Se puede destruir el papel después de escanear?

No des por hecho que la copia basta. Depende del tipo de documento y de las garantías del escaneado; confirma con tu asesor antes de destruir originales y conserva lo que tenga firma o valor probatorio.

### ¿Quién mantiene la estructura?

Una persona designada, que aprueba tipos nuevos y revisa permisos. Sin ella, en un año reaparecen las carpetas «Varios».

## Lista de comprobación

Antes de dar la estructura por buena, haz esta prueba con dos personas que no hayan participado en el diseño:

- [ ] Archivan cinco documentos distintos en el lugar correcto sin preguntar.
- [ ] Encuentran un contrato concreto en menos de un minuto.
- [ ] No pueden abrir lo que no les corresponde.
- [ ] Se ha restaurado un fichero desde la copia de seguridad.
- [ ] Cada tipo tiene un plazo de conservación anotado y revisado.
- [ ] Una baja de personal retira sus accesos el mismo día.
- [ ] Está escrito quién aprueba crear una carpeta nueva.

Repite la prueba a los tres meses, porque las estructuras se degradan cuando entran tipos de documento que nadie previó.

## Nombres que no se discuten

Fija un patrón y muéstralo con ejemplos correctos e incorrectos:

| Correcto | Incorrecto | Problema |
|---|---|---|
| 2027-03-14_ProveedorX_F123.pdf | factura marzo.pdf | No se sabe de quién |
| 2027-01_ClienteY_Contrato_v2.pdf | Contrato_final_bueno.pdf | No se sabe cuál es |
| PR-03_Devoluciones_v4.docx | proced devol (copia).docx | Versiones sueltas |

Los tres ejemplos correctos son ficticios. El patrón importa menos que su cumplimiento: si la herramienta propone el nombre a partir de los datos leídos, el acuerdo se mantiene solo.

## Qué se hace con un documento que no encaja

Decide antes el destino de lo raro: una carpeta «Pendiente de clasificar» con un responsable y un plazo. Sin plazo se convierte en el nuevo desorden. Si un mismo tipo de documento aparece allí a menudo, se añade una categoría. Una persona revisa la carpeta cada viernes: con 20 documentos a un minuto son 20 minutos, mucho menos que buscar durante meses.

## Acceso y bajas

La tabla de permisos debe responder a «quién ve esto y por qué». Revisa cada trimestre los accesos directos a documentos sensibles y los enlaces compartidos fuera de la empresa. Cuando alguien se va, retira accesos el mismo día, traspasa sus documentos a un responsable y revisa las carpetas personales, que es donde suele quedar lo único.

## Restaurar de verdad

Probar la copia significa recuperar un fichero concreto de hace un mes y abrirlo. Anota cuánto tardaste. Si la única persona que sabe hacerlo está de vacaciones, el plan no existe. Escribe los pasos y que los siga otra persona.

## Costes que aparecen después

Además de la herramienta, cuenta el almacenamiento, el escaneo del archivo antiguo, las horas de clasificar y la formación. Ejemplo hipotético: escanear 3.000 hojas a 20 hojas por minuto son 150 minutos de escáner, pero preparar, nombrar y revisar 600 documentos a 2 minutos son 20 horas. El tiempo humano suele ser la partida grande, y es la que conviene decidir por bloques en lugar de hacerlo todo. Para facturas, el [flujo de entrada de facturas](/recursos/automatizar-facturas/) ya nombra y archiva.

## Cuándo merece la pena automatizar el archivo

Si entran menos de 30 documentos al mes, un patrón de nombres y una revisión semanal probablemente basten. Si entran cientos, si varias personas archivan o si se buscan documentos a diario, la automatización ahorra de verdad. Mide durante una semana cuántas búsquedas fallan: es el número que justifica, o no, el proyecto.

## Documentos difíciles y salida

Los documentos manuscritos, fotos malas y formularios heterogéneos requieren revisión. La firma electrónica y el valor probatorio tienen requisitos propios. La herramienta de gestión documental que elijas debe permitirte exportar todo si cambias de proveedor.

Ver [procesamiento documental](/servicios/procesamiento-documental/), la [demo del asistente documental](/demos/07-asistente-documental/) con datos ficticios, [facturas](/recursos/automatizar-facturas/) y la página de [seguridad](/seguridad/).

## Fuentes

- Código de Comercio, artículo 30: https://www.boe.es/buscar/pdf/1885/BOE-A-1885-6627-consolidado.pdf (consultado el 28-12-2026).
- Reglamento (UE) 2016/679, artículo 5: https://eur-lex.europa.eu/eli/reg/2016/679/oj (consultado el 28-12-2026).

> [!CTA]
> Haz la tabla de clasificación de tus cinco documentos principales y [revísala con nosotros](/diagnostico/).
