"""Iconos, ilustraciones, papelería, plantillas y firma. Ejecutar tras brand.py."""
import json, re, subprocess, tempfile, sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from brand import ROOT, C, OUT, mark, svg, text_path
import docgen, deckgen

E = json.loads((ROOT/'_sistema/datos/negocio.json').read_text(encoding='utf-8'))['empresa']

def contraste(a, b):
    """Relación de contraste WCAG 2.x entre dos colores de marca."""
    def lum(h):
        v = [int(h[i:i+2], 16)/255 for i in (1, 3, 5)]
        v = [x/12.92 if x <= .04045 else ((x+.055)/1.055)**2.4 for x in v]
        return .2126*v[0] + .7152*v[1] + .0722*v[2]
    hi, lo = sorted((lum(C[a]), lum(C[b])), reverse=True)
    return (hi+.05)/(lo+.05)

def tabla_contraste():
    pares = [('tinta','papel'),('grafito','papel'),('cobalto','papel'),('senal_texto','papel'),('validado','blanco'),('validado','papel'),
             ('blanco','cobalto'),('papel','tinta'),('senal','tinta'),('cobalto_claro','tinta'),('tinta','senal'),
             ('senal','papel'),('blanco','senal'),('cobalto_claro','papel'),('cobalto','tinta')]
    def uso(r): return 'Cualquier texto' if r >= 4.5 else ('Solo texto grande (18 pt, o 14 pt negrita) y gráficos' if r >= 3 else 'No usar para texto ni para informar')
    return '| Primer plano | Fondo | Contraste | Uso |\n|---|---|---|---|\n' + ''.join(
        f"| {a.replace('_',' ')} | {b.replace('_',' ')} | {contraste(a,b):.2f}:1".replace('.', ',') + f" | {uso(contraste(a,b))} |\n" for a, b in pares)

ICONS = {  # retícula 24, trazo 1.75, nodo de salida naranja = intervención humana
 'factura':'M6 3h12v18l-3-2-3 2-3-2-3 2zM9 8h6M9 12h6',
 'correo':'M3 6h18v12H3zM3 7l9 7 9-7',
 'clientes':'M8 11a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM2 20c0-4 3-6 6-6s6 2 6 6M16 7h6M16 11h6',
 'ventas':'M3 20h18M6 17v-5M11 17V8M16 17V4',
 'datos':'M4 4h16v16H4zM4 10h16M4 15h16M10 4v16',
 'documento':'M6 3h9l4 4v14H6zM15 3v4h4M9 13l2 2 4-4',
 'integracion':'M7 7h4v4H7zM13 13h4v4h-4zM11 9h4v4M9 11v4h4',
 'agente':'M5 5h14v10H10l-5 4zM9 10h.01M12 10h.01M15 10h.01',
 'inventario':'M3 8l9-5 9 5v8l-9 5-9-5zM3 8l9 5 9-5M12 13v8',
 'personas':'M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21c0-5 4-7 8-7s8 2 8 7',
 'alerta':'M12 3l10 18H2zM12 9v5M12 17h.01',
 'revision':'M2 12s4-7 10-7 10 7 10 7-4 7-10 7-10-7-10-7zM12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z',
}
def iconos():
    d=OUT/'iconos'; d.mkdir(exist_ok=True); cells=[]
    for i,(n,path) in enumerate(ICONS.items()):
        body=f'<path d="{path}" fill="none" stroke="{C["tinta"]}" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"/>'
        (d/f'{n}.svg').write_text(svg(24,24,body,label=n))
        cells.append(f'<g transform="translate({40+(i%6)*120},{40+(i//6)*120}) scale(2.5)">{body}</g>')
    (d/'muestrario.svg').write_text(svg(760,280,''.join(cells),bg=C['papel'],label='Muestrario de iconos'))

def ilustraciones():
    d=OUT/'ilustraciones'; d.mkdir(exist_ok=True)
    def node(x,y,kind):
        if kind=='humano': return f'<rect x="{x-16}" y="{y-16}" width="32" height="32" rx="6" fill="{C["senal"]}"/>'
        if kind=='ok': return f'<circle cx="{x}" cy="{y}" r="16" fill="{C["validado"]}"/>'
        return f'<circle cx="{x}" cy="{y}" r="16" fill="{C["cobalto"]}"/>'
    def line(p,c=None): return f'<path d="{p}" fill="none" stroke="{c or C["cobalto"]}" stroke-width="5" stroke-linejoin="round"/>'
    scenes={
     'convergencia':line('M60 80H260V200H420')+line('M60 200H420')+line('M60 320H260V200H420')+line('M420 200H580')+node(60,80,'a')+node(60,200,'a')+node(60,320,'a')+node(420,200,'ok')+node(580,200,'a'),
     'excepcion':line('M60 200H260H580')+line('M260 200V90H460V200',C['senal'])+node(60,200,'a')+node(260,200,'ok')+node(360,90,'humano')+node(580,200,'a'),
     'ciclo':line('M160 100H480V300H160Z')+node(160,100,'a')+node(480,100,'a')+node(480,300,'ok')+node(160,300,'humano'),
    }
    for n,b in scenes.items(): (d/f'{n}.svg').write_text(svg(640,400,b,bg=C['papel'],label=n))

def papeleria():
    d=OUT/'papeleria'; d.mkdir(exist_ok=True); w,h=850,550
    lg=lambda x,y,k,v: (lambda tp,tw: mark(*v[:3],tx=x,ty=y,k=k)+f'<g transform="translate({x},{y})">{text_path("nodavecta",44*k,80*k,48*k,v[3])[0]}</g>')(None,None)
    inv=(C['papel'],C['papel'],C['senal'],C['papel'])
    front=svg(w,h,lg(70,235,1.4,inv),bg=C['tinta'],label='Tarjeta anverso')
    t=lambda s,sz,y,c: text_path(s,sz,70,y,c,0)[0]
    back=svg(w,h,t(E['responsable'],52,128,C['tinta'])+t(E['cargo'],32,182,C['cobalto'])+t('Automatización, integración e IA para pymes',26,232,C['grafito'])
             +t(E['email'],30,378,C['tinta'])+t(E['telefono'],30,426,C['tinta'])+t(E['dominio_provisional']+' (dominio pendiente)',30,474,C['tinta'])
             +mark(C['cobalto'],C['cobalto'],C['senal'],tx=680,ty=340,k=1.6),bg=C['papel'],label='Tarjeta reverso')
    (d/'tarjeta-anverso.svg').write_text(front); (d/'tarjeta-reverso.svg').write_text(back)
    # plantillas de publicación
    r=OUT/'redes'
    for n,l1,l2 in [('post-pregunta','¿Qué tarea','repites cada día?'),('post-antes-despues','Antes: copiar.','Después: revisar.'),('post-consejo','Simplifica antes','de automatizar.')]:
        a,_=text_path(l1,100,90,470,C['papel']); b,_=text_path(l2,100,90,590,C['cobalto_claro'])
        (r/f'{n}.svg').write_text(svg(1080,1080,a+b+lg(90,880,1.0,inv),bg=C['tinta'],label=n))
    jobs=[{'svg':str(p),'w':w,'h':h,'scale':2,'out':str(p.with_suffix('.png'))} for p in d.glob('tarjeta*.svg')]
    jobs+=[{'svg':str(p),'w':1080,'h':1080,'out':str(p.with_suffix('.png'))} for p in r.glob('post*.svg')]
    jobs+=[{'svg':str(OUT/'iconos/muestrario.svg'),'w':760,'h':280,'scale':2,'out':str(OUT/'iconos/muestrario.png')}]
    jobs+=[{'svg':str(p),'w':640,'h':400,'scale':2,'out':str(p.with_suffix('.png'))} for p in (OUT/'ilustraciones').glob('*.svg')]
    with tempfile.NamedTemporaryFile('w',suffix='.json',delete=False) as f: json.dump(jobs,f)
    subprocess.run(['node',str(ROOT/'_sistema/lib/render.js'),f.name],check=True)
    # tarjetas listas para imprenta (85×55 mm)
    from weasyprint import HTML
    HTML(string='<style>@page{size:85mm 55mm;margin:0}body{margin:0}img{width:85mm;height:55mm;display:block}</style>'+''.join(f'<img src="{(d/n).as_uri()}">' for n in ['tarjeta-anverso.png','tarjeta-reverso.png'])).write_pdf(d/'tarjetas-85x55.pdf')
    (d/'firma-correo.html').write_text(f'''<!doctype html><meta charset="utf-8"><title>Firma de correo</title>
<!-- Copiar y pegar en el cliente de correo. Subir el PNG a tu web y ajustar la URL del logo. -->
<table cellpadding="0" cellspacing="0" style="font-family:Arial,sans-serif;font-size:13px;color:{C['tinta']}"><tr>
<td style="padding-right:16px;border-right:3px solid {C['cobalto']}"><img src="../logo/png/isotipo-color.png" width="56" height="56" alt="Nodavecta"></td>
<td style="padding-left:16px"><b style="font-size:15px">{E["responsable"]}</b><br>{E["cargo"]}<br>Automatización, integración e IA para pymes<br>{E["telefono"]} · {E["email"]}<br><span style="color:{C['grafito']};font-size:11px">[Aviso de confidencialidad y datos del titular — revisar]</span></td></tr></table>''')

MANUAL=f'''---
titulo: Manual de identidad
subtitulo: Cómo se ve, se escribe y suena Nodavecta
tipo: Manual de marca
version: 2.0
fecha: 2026-12-28
clasificacion: Interno
aviso: El nombre y el signo no están registrados ni su disponibilidad legal confirmada.
---
# La idea
{json.loads((ROOT/'_sistema/datos/marca.json').read_text())['concepto']}

Nodavecta ayuda a que el trabajo repetido avance solo y a que las decisiones importantes sigan en manos de una persona. La identidad hace visible esa promesa: cada vez que aparece el naranja, alguien decide.

## Personalidad
| Somos | No somos |
|---|---|
| Precisos: cifras con sus hipótesis | Grandilocuentes: «revolucionamos tu negocio» |
| Cercanos: lenguaje de la oficina | Informales en exceso |
| Técnicos cuando hace falta | Crípticos |
| Honestos con los límites | Vendedores de magia |

## Mensajes
- Lema: **Procesos que avanzan. Decisiones que siguen siendo tuyas.**
- En una frase: automatizamos tareas repetitivas de pymes, con pruebas, registro y revisión humana.
- Palabras que usamos: proceso, excepción, revisar, medir, devolver horas.
- Palabras que evitamos: disruptivo, 360, sinergias, «100 % automático», «sin errores».

## Quién da la cara
La persona visible de la marca es **{E['responsable']}**, con la fórmula «{E['cargo']}». Se usa en portadas y cierres de presentaciones, tarjetas y firma de correo. No se añade trayectoria, titulación ni fotografía que no haya facilitado y verificado; el correo y el teléfono se toman de `_sistema/datos/negocio.json`.

## Tratamiento
Se habla siempre de tú, también en notas de presentación, formularios y mensajes.

# Logotipo
![Versión horizontal principal](../logo/png/horizontal-color.png)
![Versión vertical](../logo/png/vertical-color.png)
El isotipo es una N trazada como recorrido: círculo de entrada, tramo automático y cuadrado naranja de salida revisada.

## Variantes
| Archivo | Uso |
|---|---|
| horizontal-color | Fondos claros (uso por defecto) |
| horizontal-inverso | Fondos tinta u oscuros |
| horizontal-tinta | Impresión a una tinta |
| horizontal-blanco | Sobre fotografía o cobalto |
| vertical-* | Formatos estrechos |
| isotipo-*, favicon | Avatar, pestaña, iconos |

## Normas
- Área de protección: el ancho del cuadrado naranja en los cuatro lados.
- Tamaño mínimo: horizontal 28 mm / 120 px; isotipo 6 mm / 16 px.
- No deformar, girar, añadir sombras, contornos ni degradados. No recolorear el nodo de salida salvo en versiones de una tinta.

# Color
| Nombre | Hex | RGB | Función |
|---|---|---|---|
| Tinta | {C['tinta']} | 14, 23, 38 | Texto y fondos oscuros |
| Papel | {C['papel']} | 245, 242, 235 | Fondo principal |
| Cobalto | {C['cobalto']} | 36, 64, 230 | Acción y flujo automático |
| Cobalto claro | {C['cobalto_claro']} | 143, 160, 255 | Acento sobre tinta |
| Señal | {C['senal']} | 255, 106, 43 | Excepción o decisión humana (no para texto pequeño sobre claro) |
| Señal texto | {C['senal_texto']} | 184, 66, 15 | Texto naranja accesible sobre claro |
| Validado | {C['validado']} | 18, 128, 92 | Comprobación superada |
| Grafito | {C['grafito']} | 74, 84, 104 | Texto secundario |

## Contraste (WCAG 2.2, calculado)
{tabla_contraste()}
El naranja señal (#FF6A2B) se usa como texto solo sobre tinta. Sobre claro, los textos y bordes que informan usan señal texto. El verde validado sobre papel no sirve para texto pequeño: úsalo sobre blanco o como borde. En el isotipo, el naranja es parte del logotipo, que WCAG exime.

## Tamaños mínimos
| Soporte | Texto mínimo |
|---|---|
| Presentaciones | 13 pt (cuerpo recomendado 16 a 22 pt) |
| Capturas proyectadas | 12 pt equivalentes |
| Tarjeta impresa | 7 pt |

Proporción orientativa: 60 % papel, 25 % tinta, 12 % cobalto, 3 % señal. El color nunca es el único portador de información: se acompaña de etiqueta.

# Tipografía
| Familia | Uso | Pesos |
|---|---|---|
| Inter Display | Titulares | 600, 700 |
| Inter | Texto | 400, 500, 600 |
| JetBrains Mono | Etiquetas, datos, registros | 400, 500 |

Las tres tienen licencia SIL Open Font License. Están en `fuentes/`: instálalas antes de editar Word o PowerPoint.

# Iconos, patrones e ilustración
![Sistema de iconos: retícula de 24, trazo 1,75 y extremos redondeados](../iconos/muestrario.png)
![Patrón de recorrido](../patrones/patron-recorrido.png)
![Ilustración: varias entradas convergen en un control](../ilustraciones/convergencia.png)
![Ilustración: la excepción sale del recorrido y la resuelve una persona](../ilustraciones/excepcion.png)

Ilustramos recorridos, no metáforas. La persona se dibuja como cuadrado y el paso automático como círculo, para no depender solo del color. No usamos robots humanoides, cerebros digitales, manos tocando hologramas ni degradados decorativos.

## Componentes
- **Diagrama de flujo:** entrada en tinta, paso automático con borde cobalto, persona con borde naranja, control verde, salida cobalto.
- **Tarjeta:** fondo blanco sobre papel, filete superior cobalto de 3 px, sin sombras pesadas.
- **Etiqueta:** JetBrains Mono en mayúsculas, espaciado 0,12 em.
- **Botón principal:** cobalto con texto blanco; secundario: borde tinta.

# Aplicaciones
![Cabecera de LinkedIn](../redes/linkedin-cabecera.png)
![Tarjeta, anverso](../papeleria/tarjeta-anverso.png)
![Tarjeta, reverso](../papeleria/tarjeta-reverso.png)
![Plantilla de publicación](../redes/post-pregunta.png)

| Recurso | Ubicación |
|---|---|
| Firma de correo | `papeleria/firma-correo.html` |
| Tarjetas para imprenta (sin sangrado; pedir plantilla a la imprenta) | `papeleria/tarjetas-85x55.pdf` |
| Plantilla Word | `plantillas/plantilla-word.docx` |
| Plantilla de informe | `plantillas/plantilla-informe.docx` |
| Plantilla de presupuesto | `plantillas/plantilla-presupuesto.docx` |
| Plantilla PowerPoint | `plantillas/plantilla-presentacion.pptx` |
'''

HEAD='---\ntitulo: {t}\nsubtitulo: {s}\ntipo: Plantilla\nversion: 1.0\nfecha: [FECHA]\nclasificacion: Cliente\n---\n'
PLANT={
 'plantilla-word':HEAD.format(t='[Título del documento]',s='[Subtítulo]')+'# [Sección]\nTexto del cuerpo. Usa los estilos Título 1, 2 y 3.\n## [Apartado]\n- [Punto]\n\n| [Campo] | [Valor] |\n|---|---|\n| [ ] | [ ] |\n> [!NOTA] Destacado.\n',
 'plantilla-informe':HEAD.format(t='Informe de [asunto]',s='[Cliente]')+'# Resumen para dirección\n[Tres frases: situación, hallazgo principal y decisión que se pide.]\n# Contexto y alcance\n[Qué se analizó, qué no, y con qué datos.]\n# Hallazgos\n| Hallazgo | Evidencia | Impacto | Confianza |\n|---|---|---|---|\n| [ ] | [ ] | [ ] | [ ] |\n# Recomendación\n[Acción, responsable, fecha y criterio de éxito.]\n# Supuestos y limitaciones\n- [ ]\n',
 'plantilla-presupuesto':HEAD.format(t='Presupuesto n.º [AAAA-NNN]',s='[Cliente] · válido 30 días')+'## Emisor y cliente\n| | Emisor | Cliente |\n|---|---|---|\n| Nombre | [TITULAR LEGAL] | [ ] |\n| NIF | [NIF] | [ ] |\n| Domicilio | [DOMICILIO] | [ ] |\n## Conceptos\n| Concepto | Cantidad | Precio | Importe |\n|---|---|---|---|\n| [ ] | 1 | [ ] € | [ ] € |\n\n| Base imponible | IVA 21 % | Retención si procede | Total |\n|---|---|---|---|\n| [ ] € | [ ] € | [ ] € | [ ] € |\n## Alcance, exclusiones y aceptación\n- Incluye: [ ]\n- No incluye: licencias y consumos de terceros, [ ]\n- Criterios de aceptación: [ ]\n- Forma de pago: [50 % al inicio y 50 % a la aceptación]\n> [!LEGAL] Revisar fiscalidad, retenciones y condiciones con una gestoría antes de emitir.\n\nAceptado (nombre, firma y fecha): ______________________\n',
}

if __name__=='__main__':
    iconos(); ilustraciones(); papeleria()
    (OUT/'fuentes-doc').mkdir(exist_ok=True)
    m=OUT/'fuentes-doc/manual-de-marca.md'; m.write_text(MANUAL); docgen.build(m,OUT)
    for n,t in PLANT.items():
        f=OUT/'fuentes-doc'/f'{n}.md'; f.write_text(t); docgen.build(f,OUT/'plantillas',('docx',))
    ej=[{"tipo":"portada","kicker":"[Tipo de presentación]","titulo":"[Título]","sub":"[Cliente · fecha]","notas":"Sustituir los textos entre corchetes."},
        {"tipo":"seccion","numero":"01","titulo":"[Sección]","sub":"[Qué vamos a ver]","notas":""},
        {"tipo":"puntos","kicker":"[Contexto]","titulo":"[Idea en una línea]","puntos":[{"t":"[Uno]","d":"[Detalle]"},{"t":"[Dos]","d":"[Detalle]"},{"t":"[Tres]","d":"[Detalle]"}],"notas":""},
        {"tipo":"flujo","kicker":"[Proceso]","titulo":"[Cómo funciona]","pasos":[{"tipo":"inicio","texto":"[Entrada]"},{"tipo":"paso","texto":"[Paso]"},{"tipo":"humano","texto":"[Revisión]"},{"tipo":"fin","texto":"[Salida]"}],"notas":""},
        {"tipo":"tabla","kicker":"[Datos]","titulo":"[Comparación]","filas":[["[Criterio]","[A]","[B]"],["[ ]","[ ]","[ ]"]],"notas":""},
        {"tipo":"cierre","titulo":"[Siguiente paso]","sub":"[Fecha y responsable]","pasos":["[Acción 1]","[Acción 2]"],"notas":""}]
    f=OUT/'fuentes-doc/plantilla-presentacion.json'; f.write_text(json.dumps({"titulo":"Plantilla Nodavecta","slides":ej},ensure_ascii=False,indent=1))
    deckgen.build(f,OUT/'plantillas')
    print('identidad completa')
