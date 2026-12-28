---
titulo: RPA o API: cómo conectar sistemas sin arrepentirse
slug: rpa-vs-api
descripcion: Cuándo usar una API, cuándo un robot de interfaz (RPA) y cuándo un fichero. Criterios, riesgos y un árbol de decisión para pymes.
categoria: comparativa
cluster: tecnologias
keyword: rpa vs api
intencion: comparar
fecha: 2026-12-28
autor: Sergio Laviña Pérez
relacionados: webhooks-explicados, make-vs-n8n-vs-power-automate, idempotencia-y-reintentos
---
Si el sistema ofrece una API que hace lo que necesitas, úsala. El RPA (un robot que maneja la pantalla como lo haría una persona) es para cuando no hay API, importación de ficheros ni acceso permitido a los datos, y el ahorro justifica mantener algo que se rompe cuando cambia un botón.

## Qué es cada cosa, sin jerga

- **API**: una puerta pensada para programas. Se pide o se envía un dato con un formato definido y se recibe una respuesta con código de éxito o error.
- **Webhook**: el aviso inverso, el sistema llama a tu flujo cuando ocurre algo. Lo explicamos en [webhooks](/recursos/webhooks-explicados/).
- **RPA**: software que hace clics, escribe en campos y lee la pantalla. Power Automate, por ejemplo, lo llama flujos de escritorio y sirve para aplicaciones antiguas, web, escritorio y Excel.
- **Fichero**: exportar e importar CSV, Excel o XML. Poco vistoso, muy fiable cuando el formato es estable.

## Orden de preferencia

```flujo
inicio: Hay que mover datos a un sistema
ok: ¿Tiene API o conector oficial?
ok: Si no, ¿admite importación de ficheros?
ok: Si no, ¿el proveedor ofrece acceso o integración de pago?
humano: Valorar cambiar el proceso o el programa
paso: Solo entonces, robot de interfaz
fin: Vigilancia y plan manual de reserva
```

Ese penúltimo paso se salta demasiado a menudo. A veces la respuesta correcta es dejar de usar el programa que obliga a robotizar.

## Comparativa

| Criterio | API | RPA | Fichero |
| --- | --- | --- | --- |
| Fiabilidad ante cambios | Alta si hay versiones y aviso de cambios | Baja: un rediseño rompe el robot | Media: depende del formato |
| Velocidad | Alta | Limitada por la aplicación | Por lotes |
| Errores | Códigos claros | Capturas de pantalla e interpretación | Filas rechazadas |
| Infraestructura | Ninguna especial | Un equipo o máquina virtual encendida, con sesión | Carpeta compartida o SFTP |
| Credenciales | Claves revocables con permisos | Usuario y contraseña de una cuenta | Acceso a la carpeta |
| Coste recurrente | A veces cuota de acceso | Licencias de robot y mantenimiento | Bajo |

Sobre licencias, como referencia: Microsoft publica Power Automate Premium, que incluye RPA asistido, a 13 € por usuario y mes, y Process, para ejecución desatendida, a 130 € por bot y mes, sin IVA y con pago anual, en la fecha de consulta. «Asistido» significa que alguien está delante; «desatendido», que el robot trabaja solo, y ahí la cuenta cambia.

## Caso ficticio

Una gestoría tiene que volcar 200 altas al mes en un programa de escritorio sin API. Alternativas reales:

- El programa admite importar un fichero con un diseño concreto. Se genera ese fichero desde el formulario de alta, con validaciones previas, y una persona lo importa una vez al día. Cinco minutos diarios, casi sin mantenimiento.
- El robot rellena las pantallas. Ahorra esos cinco minutos, pero exige una máquina encendida, se detiene con una ventana emergente inesperada y hay que retocarlo en cada actualización.

En muchos casos gana la primera. La segunda se justifica con volumen alto, pantallas estables y un responsable que la vigile.

## Si aun así hace falta RPA

- Cuenta propia del robot, con los permisos mínimos y sin doble factor desactivado «para que funcione» sin control compensatorio.
- Selectores por identificador de elemento, no por coordenadas de pantalla.
- Comprobación después de cada acción importante: el robot debe leer que el registro quedó grabado.
- Captura y registro cuando falla, sin datos personales innecesarios en las capturas.
- Procedimiento manual escrito para el día en que no arranque.
- Revisar las condiciones de uso del programa o portal: algunos prohíben el acceso automatizado.

## Riesgos propios de la API

No todo es perfecto. Hay límites de peticiones, campos que la API no expone, versiones que se retiran y permisos más amplios de lo necesario. Pide al proveedor la documentación, un entorno de pruebas y las condiciones de acceso antes de presupuestar. Y diseña los reintentos para no duplicar: ve a [idempotencia](/recursos/idempotencia-y-reintentos/).

## Preguntas para tu proveedor de software

- ¿Hay API documentada? ¿Lectura y escritura? ¿Tiene coste?
- ¿Existe entorno de pruebas?
- ¿Cómo avisan de cambios que rompan integraciones?
- ¿Qué límites de uso aplican?
- ¿Puedo exportar todos mis datos, con sus relaciones?

Si la respuesta a la última es no, el problema es anterior a la automatización.

## Cómo lo abordamos

En [integraciones y API](/servicios/integraciones-api/) empezamos por comprobar qué permite cada sistema; en [RPA](/servicios/rpa/) solo cuando no queda una vía mejor. La demostración de [conciliación](/demos/09-conciliacion/) muestra con datos ficticios un proceso que se resuelve con ficheros, sin robots.

## Cuánto cuesta un robot de verdad

La licencia es la parte visible. Suma el equipo o máquina virtual donde corre, el tiempo de construcción con sus excepciones, y sobre todo el mantenimiento: cada actualización del programa o del navegador puede exigir retoques. Presupuesta horas mensuales desde el primer día, y decide quién atiende cuando el robot se detiene un viernes.

Haz la cuenta con un supuesto explícito. Si la tarea consume 8 horas al mes y el mantenimiento del robot se lleva 3, el ahorro neto es de 5 horas menos la licencia y la inversión inicial. Con esos números, muchas veces no sale. La [calculadora de ROI](/herramientas/calculadora-roi/) permite probar escenarios.

## Señales de que un robot va a dar problemas

- La aplicación cambia de diseño a menudo o la gestiona un tercero que no avisa.
- Aparecen ventanas emergentes, verificaciones humanas o doble factor en cada acceso.
- El proceso exige juicio: elegir entre registros parecidos.
- No hay forma de comprobar por otra vía que el dato quedó bien.

Con dos o más de estas, replantea el proceso antes de construir. Un campo obligatorio en origen o un cambio de proveedor puede costar menos que un robot frágil.

## Ejemplo de cuenta a un año

Tarea ficticia: copiar 200 altas al mes a un programa sin API, 4 minutos cada una, 800 minutos al mes, **13,3 horas**. Con importación por fichero: 2 horas al mes de revisión y 600 € de construcción. Con robot: 1 hora de revisión, 3 de mantenimiento, 2.000 € de construcción y una licencia de 130 € al mes si es desatendido (precio consultado en Microsoft, sin IVA). A 22 €/h, el coste anual manual es 13,3 × 12 × 22 = 3.520 €. Fichero: 2 × 12 × 22 = 528 € más 600 = 1.128 €. Robot: 4 × 12 × 22 = 1.056 + 1.560 de licencia + 2.000 = **4.616 €**. El primer año el robot cuesta más que hacerlo a mano. Los números son inventados, pero el orden de las partidas no suele cambiar: la licencia y el mantenimiento pesan más que la construcción en tareas pequeñas.

## Qué probar antes de fiarte de cualquiera de los tres

| Prueba | API | RPA | Fichero |
| --- | --- | --- | --- |
| Registro que ya existe | Respuesta clara | Pantalla de aviso inesperada | Fila rechazada o duplicada |
| Campo obligatorio vacío | Código de error | Ventana emergente | Fila rechazada |
| Sistema caído | Reintento controlado | Robot detenido | Fichero en espera |
| Cambio de versión | Aviso previo si el proveedor avisa | Fallo al pulsar | Columnas descuadradas |

Ejecuta cada caso y anota qué ve la persona que tiene que arreglarlo.

## Fichero sin sorpresas

Si eliges importar ficheros, fija codificación, separador, formato de fecha y de decimales, y guarda una copia de cada fichero enviado con su resultado. Valida antes de importar: número de columnas, identificadores repetidos y totales. Un fichero mal formado que se importa a medias es más difícil de deshacer que un error de API.

## El plan para el día que falla

Cada vía necesita saber cómo se trabaja sin ella. Escribe quién hace la carga a mano, con qué prioridad y cómo se evita duplicar lo que ya entró. Para eso necesitas identificadores de negocio, como se explica en [idempotencia y reintentos](/recursos/idempotencia-y-reintentos/). Sin identificadores, reprocesar tras un fallo es adivinar.

## Límites

Este criterio es general. Hay aplicaciones con API pobres donde el robot es más estable, y entornos virtualizados donde el RPA solo puede guiarse por imagen, con menor fiabilidad. Sin ver el sistema no se puede afirmar qué es viable.

> [!CTA]
> Cuéntanos qué programa no se deja conectar y revisamos las vías antes de proponer un robot. [Solicita un diagnóstico](/diagnostico/).

## Fuentes

- [Microsoft Learn: introducción a los flujos de escritorio](https://learn.microsoft.com/en-us/power-automate/desktop-flows/introduction), consultado el 2026-12-28.
- [Precios de Power Automate, Microsoft España](https://www.microsoft.com/es-es/power-platform/products/power-automate/pricing), consultado el 2026-12-28.
