"""Genera los README de cada demo, el README del laboratorio y resumen.json.
Las cifras económicas se CALCULAN desde las hipótesis de FICHAS y los precios de negocio.json;
las cifras de ejecución salen de salidas/resultado.json (ejecutar antes run_all.py).
Uso: python3 generar_docs.py"""
import json
from comun.base import LAB, demos, cargar_motor, cargar_json, euros

NEG = json.loads((LAB.parent / '_sistema/datos/negocio.json').read_text(encoding='utf-8'))
PAQ = {p['id']: p for p in NEG['precios']['paquetes']}
CUIDADO = NEG['precios']['mantenimiento'][0]
COSTE_HORA = 22.0

# pasos: (tipo, texto). eco: (operaciones/mes, min manual, min automatizado, paquete)
FICHAS = {
 '01-facturas': dict(eco=(200, 4, 1, 'piloto'),
   pasos=[('a', 'Llega el PDF'), ('a', 'Extraer texto y campos'), ('a', 'Comprobar NIF, cuadre y duplicado'), ('h', 'Revisar lo que no cuadra'), ('a', 'Registro CSV y Excel')],
   comercial='Deja de teclear facturas. El sistema registra las que cuadran y te enseña solo las que necesitan tu criterio.',
   tecnica='pdfplumber para el texto; expresiones regulares por etiqueta; validación de dígito de control de NIF/CIF, cuadre base + IVA y clave NIF+número contra duplicados. Huella SHA-256 para idempotencia.',
   adaptar=['Recoger 30–50 facturas reales y ajustar las reglas por proveedor.', 'Conectar la salida al programa contable (importación CSV o API).', 'Si hay escaneados, añadir OCR y medir su tasa de error antes de confiar en él.']),
 '02-correos': dict(eco=(600, 2, 0.6, 'piloto'),
   pasos=[('a', 'Leer .eml'), ('a', 'Puntuar categorías y prioridad'), ('h', 'Dudas, fraude y RGPD'), ('a', 'Borrador sin enviar'), ('a', 'Bandeja ordenada')],
   comercial='Lo urgente arriba, lo repetitivo con respuesta preparada y lo delicado siempre en manos de una persona.',
   tecnica='Módulo email de la biblioteca estándar; reglas ponderadas (el asunto puntúa doble); umbral de confianza por diferencia entre las dos primeras categorías; borradores .eml con X-Unsent.',
   adaptar=['Etiquetar 200 correos reales para calibrar reglas y medir aciertos.', 'Conectar IMAP o Microsoft Graph con permisos de solo lectura y borradores.', 'Valorar un modelo de lenguaje solo si las reglas no alcanzan, con revisión RGPD.']),
 '03-presupuestos': dict(eco=(40, 30, 8, 'piloto'),
   pasos=[('a', 'Leer solicitud'), ('a', 'Buscar en tarifa'), ('a', 'Descuento, margen e IVA'), ('h', 'Margen bajo o importe alto'), ('a', 'PDF numerado')],
   comercial='Presupuestos el mismo día, con los mismos criterios siempre y sin regalar margen por descuido.',
   tecnica='Tarifa CSV; coincidencia por código o similitud (difflib, umbral 0,6); descuento del 5 % desde 2.000 €; margen mínimo 30 % y aprobación desde 3.000 € de base; PDF con reportlab; versionado si cambia la solicitud.',
   adaptar=['Importar la tarifa y las reglas reales de descuento.', 'Conectar la entrada con el formulario web o el correo.', 'Añadir condiciones legales revisadas y plantilla con la marca del cliente.']),
 '04-informes-excel': dict(eco=(4, 180, 15, 'piloto'),
   pasos=[('a', 'Abrir cada libro'), ('a', 'Detectar cabecera y columnas'), ('a', 'Normalizar fechas e importes'), ('h', 'Filas dudosas'), ('a', 'Informe con fórmulas y gráfico')],
   comercial='El informe consolidado en segundos y una lista clara de las filas que hay que corregir en origen.',
   tecnica='openpyxl en lectura; sinónimos de cabecera; conversión de formatos españoles; informe con SUMIFS, celda de control y gráfico de barras.',
   adaptar=['Ampliar sinónimos con los ficheros reales.', 'Programar la recogida desde una carpeta compartida.', 'Si el origen es un TPV con API, leer de la API y prescindir del Excel.']),
 '05-duplicados': dict(eco=(1, 600, 90, 'piloto'),
   pasos=[('a', 'Normalizar datos'), ('a', 'Comparar por bloques'), ('a', 'Unir lo seguro'), ('h', 'Decidir lo dudoso'), ('a', 'Fichero maestro propuesto')],
   comercial='Una sola ficha por cliente, sin borrar nada a ciegas.',
   tecnica='Bloqueo por palabra, teléfono, email y NIF; similitud difflib más señales exactas; unión automática desde 0,90 y revisión desde 0,70; unión por conjuntos disjuntos.',
   adaptar=['Exportar la base del CRM o programa de facturación.', 'Acordar qué dato gana en cada campo.', 'Aplicar la unión en el sistema de origen con copia de seguridad previa.']),
 '06-incidencias': dict(eco=(150, 6, 1.5, 'piloto'),
   pasos=[('a', 'Recibir aviso'), ('a', 'Equipo y prioridad'), ('h', 'Sin señales: triaje'), ('a', 'Plazo en horas laborables'), ('a', 'Escalar vencidas')],
   comercial='Cada aviso con responsable y fecha límite; lo vencido sale a la luz solo.',
   tecnica='Matriz impacto × urgencia por palabras clave; SLA de 4, 9, 27 y 45 horas laborables; agrupación de repetidos del mismo cliente en 3 días.',
   adaptar=['Acordar plazos, equipos y calendario laboral (incluidos festivos autonómicos y locales).', 'Entrada desde formulario, correo o teléfono.', 'Avisos por correo o mensajería tras autorización.']),
 '07-asistente-documental': dict(eco=(120, 8, 2, 'proyecto'),
   pasos=[('a', 'Indexar documentos'), ('a', 'Excluir texto sospechoso'), ('a', 'Recuperar con BM25'), ('a', 'Responder citando'), ('h', 'Sin evidencia: preguntar a una persona')],
   comercial='Respuestas con la fuente a la vista; y cuando no lo sabe, lo dice.',
   tecnica='Fragmentación por apartados; BM25 propio con raíces ligeras en castellano; umbrales de puntuación (1,2) y cobertura (50 %). Sin LLM. `comun/llm_adapter.py` queda preparado y sin ejecutar.',
   adaptar=['Reunir la documentación vigente y nombrar responsables de cada documento.', 'Calibrar umbrales con un banco de preguntas reales y medir aciertos y abstenciones.', 'Antes de activar un LLM: contrato de encargado, RGPD, coste por consulta y pruebas de inyección.']),
 '08-crm': dict(eco=(80, 6, 1, 'piloto'),
   pasos=[('a', 'Importar contactos'), ('h', 'Sin consentimiento o dato erróneo'), ('a', 'Unir por email y puntuar'), ('a', 'Crear tarea con fecha')],
   comercial='Ningún contacto se queda sin siguiente paso.',
   tecnica='SQLite (contacto, actividad, tarea) con claves que impiden duplicar; puntuación por reglas; tareas en día laborable.',
   adaptar=['Sustituir SQLite por la API del CRM elegido.', 'Ajustar la puntuación con el histórico de ventas cuando lo haya.', 'Documentar la base jurídica de cada origen de contactos.']),
 '09-conciliacion': dict(eco=(250, 3, 0.8, 'piloto'),
   pasos=[('a', 'Leer extracto y facturas'), ('a', 'Referencia e importe'), ('a', 'Nombre y agrupados'), ('h', 'Parciales y dudas'), ('a', 'Pendiente de cobro')],
   comercial='Lo evidente se puntea solo; tú decides los casos raros con la propuesta delante.',
   tecnica='Dos pasadas: referencia exacta; después importe + nombre, combinaciones de hasta 3 facturas y tolerancia de comisión de 6 € siempre con aprobación.',
   adaptar=['Adaptar la lectura al formato CSV del banco (o Norma 43).', 'Conectar con el programa de facturación.', 'Ampliar a pagos a proveedores.']),
 '10-tareas-admin': dict(eco=(120, 3, 0.5, 'piloto'),
   pasos=[('a', 'Leer documento'), ('a', 'Tipo, fecha y entidad'), ('h', 'No clasificable'), ('a', 'Copia renombrada'), ('a', 'Vencimientos')],
   comercial='Encuentra cualquier documento y entérate de las renovaciones antes de que pasen.',
   tecnica='pdfplumber y texto plano; reglas por cabecera; nombre AAAA-MM-DD_tipo_entidad_huella; duplicados por SHA-256.',
   adaptar=['Definir tipos documentales y plazos de conservación.', 'Conectar la carpeta de red o el almacenamiento en la nube.', 'Avisos de vencimiento por correo tras autorización.']),
 '11-formularios': dict(eco=(150, 5, 0.5, 'piloto'),
   pasos=[('a', 'Recibir envío'), ('a', 'Antispam'), ('a', 'Validar datos y consentimiento'), ('h', 'Alterados o dudosos'), ('a', 'Alta y acuse')],
   comercial='Los datos entran limpios o no entran.',
   tecnica='Validación de NIF, IBAN (mod 97), CP, email y teléfono; campo trampa y tiempo mínimo; clave de idempotencia y huella de contenido. Flujo n8n verificado en `n8n/11-formulario-validado.json`.',
   adaptar=['Publicar un punto de entrada con HTTPS, firma y límite de peticiones.', 'Revisar el texto de consentimiento con un jurista.', 'Conectar el alta con el sistema de gestión.']),
 '12-informe-direccion': dict(eco=(1, 360, 30, 'piloto'),
   pasos=[('a', 'Leer datos'), ('h', 'Filas erróneas'), ('a', 'Calcular y comparar'), ('a', 'Alertas por umbral'), ('a', 'PDF y Excel')],
   comercial='El cierre del mes en una página, con las desviaciones señaladas.',
   tecnica='Agregación en Python; umbrales: caída de ventas >10 %, vencido >15 % de las ventas, resolución >24 h; gráfico vectorial con reportlab. Texto por plantillas.',
   adaptar=['Acordar indicadores, definiciones y umbrales.', 'Conectar las fuentes reales.', 'Programar la generación y revisar con dirección antes de automatizar el envío.']),
 '13-inventario': dict(eco=(20, 25, 5, 'piloto'),
   pasos=[('a', 'Calcular existencias'), ('a', 'Consumo y punto de pedido'), ('h', 'Datos incoherentes y pedidos grandes'), ('a', 'Borrador de pedido')],
   comercial='Comprar antes de quedarse sin género, con los números a la vista.',
   tecnica='Consumo medio de 30 días; punto de pedido = consumo × (plazo + 5); objetivo 30 días; lotes mínimos; aprobación desde 500 €.',
   adaptar=['Depurar el inventario inicial (imprescindible).', 'Leer movimientos del TPV o ERP.', 'Ajustar estacionalidad y mínimos por referencia.']),
 '14-aprobaciones': dict(eco=(60, 8, 2, 'piloto'),
   pasos=[('a', 'Recibir solicitud'), ('a', 'Aplicar reglas'), ('h', 'Aprobar o rechazar'), ('a', 'Auditoría encadenada'), ('a', 'Estado visible')],
   comercial='Saber quién aprobó qué, cuándo y por qué.',
   tecnica='Reglas en JSON; separación de funciones; la decisión queda ligada al contenido; cadena SHA-256 verificada en cada ejecución.',
   adaptar=['Acordar límites y responsables.', 'Autenticar a quien aprueba (cuenta corporativa).', 'Notificar y exportar a contabilidad.']),
 '15-agente': dict(eco=(200, 6, 2, 'proyecto'),
   pasos=[('a', 'Petición'), ('a', 'Filtro de manipulación'), ('a', 'Planificar y consultar'), ('h', 'Aprobar toda escritura'), ('a', 'Traza')],
   comercial='Un asistente que consulta por ti y nunca toca nada sin permiso.',
   tecnica='Planificador determinista (sin LLM), 7 herramientas con permisos lectura, escritura o prohibida, máximo 6 pasos, identificador de acción idempotente. La recuperación reutiliza la demo 07.',
   adaptar=['Listar herramientas y permisos con el cliente.', 'Conectar cada herramienta por API con credencial de mínimo privilegio.', 'Si se sustituye el planificador por un LLM, mantener permisos, aprobación y límites, y probar ataques.']),
}

def economia(f):
    ops, manual, auto, paquete = f['eco']
    imp = PAQ[paquete]['precio']
    filas = []
    for nombre, factor in (('Prudente (50 % del volumen)', .5), ('Base', 1), ('Alto (150 %)', 1.5)):
        horas = ops * factor * (manual - auto) / 60
        valor = horas * COSTE_HORA
        neto = valor - CUIDADO['precio_mes']
        rec = f'{imp / neto:.0f} meses'.replace('1 meses', '1 mes') if neto > 0 and imp / neto <= 60 else 'no se recupera'
        filas.append((nombre, f'{horas:.1f}'.replace('.', ','), euros(valor), euros(neto), rec))
    return paquete, imp, filas

def readme(slug):
    m, f = cargar_motor(slug).META, FICHAS[slug]
    ids = [f'P{i}' for i in range(len(f['pasos']))]
    mer = '\n'.join(f'  {i}["{t}"]:::{ "humano" if k == "h" else "auto"}' for i, (k, t) in zip(ids, f['pasos']))
    mer += '\n  ' + ' --> '.join(ids)
    texto = ' → '.join(f'[PERSONA: {t}]' if k == 'h' else t for k, t in f['pasos'])
    paquete, imp, filas = economia(f)
    ops, manual, auto, _ = f['eco']
    tabla = '\n'.join(f'| {" | ".join(x)} |' for x in filas)
    ent = '\n'.join(f'- `{p.name}`' for p in sorted((LAB / slug / 'datos').iterdir()))
    lim = '\n'.join(f'- {x}' for x in m['limitaciones'])
    ada = '\n'.join(f'{i}. {x}' for i, x in enumerate(f['adaptar'], 1))
    return f'''# {slug[:2]} · {m['nombre']}

> EJEMPLO FICTICIO: todos los datos, empresas y personas son inventados. Demostración funcional, no un caso de cliente.

## Problema
{m['problema']}

## Qué hace
{m['que_hace']}

## Cómo ejecutarlo
Desde `06_LABORATORIO/`:

```bash
python3 run_all.py {slug}       # ejecución limpia; salidas en {slug}/salidas/
python3 app.py                  # http://127.0.0.1:8765/demo/{slug}
python3 -m unittest             # todas las pruebas
```

Entrada: {m['entrada']}

{ent}

## Diagrama
```mermaid
flowchart LR
{mer}
  classDef auto fill:#2440E6,color:#fff,stroke:#2440E6
  classDef humano fill:#FF6A2B,color:#0E1726,stroke:#FF6A2B
```
{texto}

## Documentación técnica
{f['tecnica']}

- Lógica: `motor.py` · pruebas: `pruebas.py` · utilidades comunes: `../comun/`.
- Salidas en `salidas/`: resultados, `registro.jsonl` (marca de tiempo UTC por evento), `excepciones.json`, `decisiones.json`, `estado.json`.
- Decisión humana: desde la web, o en Python con `comun.base.decidir(carpeta_salidas, id, 'aprobar'|'rechazar')` y volver a ejecutar. Si el dato cambia, se vuelve a preguntar.
- Errores: una entrada dañada se anota y va a la cola; el resto del lote continúa cuando es posible.

## Limitaciones
{lim}

## Documentación comercial
**Mensaje:** {f['comercial']}

**Para quién:** pymes que hacen esta tarea a mano de forma repetida. **Cómo se contrata:** {PAQ[paquete]['nombre']} (desde {euros(imp)}, sin IVA) y, después, {CUIDADO['nombre']} ({euros(CUIDADO['precio_mes'])}/mes). Precios orientativos, pendientes de validar en mercado. Licencias y consumos de terceros aparte.

## Estimación económica (hipótesis, no resultados medidos)
Hipótesis: {ops} operaciones al mes · {str(manual).replace('.', ',')} min a mano · {str(auto).replace('.', ',')} min con revisión · coste de la hora de trabajo {euros(COSTE_HORA)} · implantación {euros(imp)} · mantenimiento {euros(CUIDADO['precio_mes'])}/mes.

| Escenario | Horas liberadas/mes | Valor/mes | Neto tras mantenimiento | Recuperación |
|---|---|---|---|---|
{tabla}

Hora liberada no es dinero ahorrado si no se dedica a otra cosa. Si el escenario base no se recupera o tarda más de 24 meses, la recomendación es no contratarlo así (o agrupar varios procesos).

## Cómo adaptarlo a un cliente
{ada}
'''

def main():
    resumen = []
    for slug in demos():
        (LAB / slug / 'README.md').write_text(readme(slug), encoding='utf-8')
        m, r = cargar_motor(slug).META, cargar_json(LAB / slug / 'salidas/resultado.json', None)
        if r is None:
            raise SystemExit('Ejecute antes run_all.py')
        cap = LAB.parent / '07_CAPTURAS_REALES/laboratorio'
        video = cap / f'{slug}.mp4'
        resumen.append({'slug': slug, 'nombre': m['nombre'], 'problema': m['problema'], 'que_hace': m['que_hace'], 'entrada': m['entrada'],
                        'resultado': r['mensaje'], 'cifras': r['cifras'], 'limitaciones': m['limitaciones'],
                        'capturas': [p.relative_to(LAB.parent).as_posix() for p in sorted(cap.glob(f'{slug}_*.png'))],
                        'video': video.relative_to(LAB.parent).as_posix() if video.exists() else None})
    (LAB / 'resumen.json').write_text(json.dumps({'demos': resumen}, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    ver = cargar_json(LAB / 'n8n/verificacion.json', {'pruebas': [], 'n8n': '—', 'fecha': '—'})
    ok = sum(p['ok'] for p in ver['pruebas'])
    indice = '\n'.join(f"| [{d['slug']}]({d['slug']}/README.md) | {d['nombre']} |" for d in resumen)
    (LAB / 'README.md').write_text(f'''# Laboratorio de automatizaciones Nodavecta

Quince demostraciones que se ejecutan de verdad en local, con Python 3, sin claves ni conexión. **Todos los datos son ficticios.**

```bash
pip install -r requirements.txt
python3 app.py              # web en http://127.0.0.1:8765 (solo este equipo)
python3 run_all.py          # ejecuta las 15 desde cero
python3 -m unittest         # pruebas
python3 generar_datos.py    # regenera las entradas sintéticas
python3 generar_docs.py     # regenera README y resumen.json
```

| Demo | Nombre |
|---|---|
{indice}

## Alcance, sin adornos
- **Sin modelo de lenguaje.** Las demos 07 y 15 usan búsqueda BM25 y reglas. `comun/llm_adapter.py` es un adaptador opcional que **no se ha ejecutado** contra ningún proveedor.
- **Sin OCR.** Solo PDF con texto; los escaneados van a revisión.
- **Sin conexiones externas.** No leen buzones, bancos ni CRM reales y no envían nada.
- La web es un banco de pruebas local de un solo usuario, sin autenticación: no publicarla en internet.

## Seguridad aplicada
Escucha solo en 127.0.0.1; comprueba la cabecera Host; token antifalsificación en formularios; todo texto escapado y política CSP sin scripts; límites de 2 MB por fichero y 4 MB por petición; lista blanca de extensiones y nombres saneados; CSV y Excel neutralizados contra inyección de fórmulas; límite de tamaño descomprimido en XLSX y DOCX; filas y columnas acotadas; los PDF se leen en un proceso aparte con tiempo y memoria limitados. `tests/test_hostil.py` reproduce los ataques. No hay revisión externa.

## n8n
En `n8n/` hay tres flujos (correo, formulario con webhook y aprobación de gastos). Verificados con n8n {ver['n8n']} el {ver['fecha'][:10]}: {ok}/{len(ver['pruebas'])} comprobaciones correctas (importación, ejecución de los dos manuales y llamadas al webhook). Detalle en `n8n/verificacion.json`; se repite con `python3 n8n/verificar.py /ruta/al/binario/n8n`. Replican la lógica esencial, no la demo completa, y no incluyen conexiones a sistemas del cliente. No hay flujos verificados para Make, Power Automate ni Zapier.

## Make y Power Automate
[Guía de montaje en Make](make/README.md) y [en Power Automate](power-automate/README.md). Son instrucciones paso a paso, **no ficheros importables**, y no se han ejecutado en esas plataformas.

## Capturas y vídeos
En `../07_CAPTURAS_REALES/laboratorio/`, generados con `node herramientas/capturar.js http://127.0.0.1:8765` y la web en marcha.
''', encoding='utf-8')
    print(f'{len(resumen)} README y resumen.json generados')
    for slug in demos():
        print(slug, economia(FICHAS[slug])[2][1][4])

if __name__ == '__main__':
    main()
