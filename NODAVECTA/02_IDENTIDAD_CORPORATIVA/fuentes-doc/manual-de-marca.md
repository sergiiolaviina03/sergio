---
titulo: Manual de identidad
subtitulo: Cómo se ve, se escribe y suena Nodavecta
tipo: Manual de marca
version: 2.0
fecha: 2026-12-28
clasificacion: Interno
aviso: El nombre y el signo no están registrados ni su disponibilidad legal confirmada.
---
# La idea
Nodo + vector. Un proceso es un recorrido entre puntos con dirección. El azul es lo que fluye solo; el naranja, lo que decide una persona.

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
La persona visible de la marca es **Sergio Laviña Pérez**, con la fórmula «Al frente de Nodavecta». Se usa en portadas y cierres de presentaciones, tarjetas y firma de correo. No se añade trayectoria, titulación ni fotografía que no haya facilitado y verificado; el correo y el teléfono se toman de `_sistema/datos/negocio.json`.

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
| Tinta | #0E1726 | 14, 23, 38 | Texto y fondos oscuros |
| Papel | #F5F2EB | 245, 242, 235 | Fondo principal |
| Cobalto | #2440E6 | 36, 64, 230 | Acción y flujo automático |
| Cobalto claro | #8FA0FF | 143, 160, 255 | Acento sobre tinta |
| Señal | #FF6A2B | 255, 106, 43 | Excepción o decisión humana (no para texto pequeño sobre claro) |
| Señal texto | #B8420F | 184, 66, 15 | Texto naranja accesible sobre claro |
| Validado | #12805C | 18, 128, 92 | Comprobación superada |
| Grafito | #4A5468 | 74, 84, 104 | Texto secundario |

## Contraste (WCAG 2.2, calculado)
| Primer plano | Fondo | Contraste | Uso |
|---|---|---|---|
| tinta | papel | 16,06:1 | Cualquier texto |
| grafito | papel | 6,81:1 | Cualquier texto |
| cobalto | papel | 6,36:1 | Cualquier texto |
| senal texto | papel | 4,91:1 | Cualquier texto |
| validado | blanco | 4,92:1 | Cualquier texto |
| validado | papel | 4,40:1 | Solo texto grande (18 pt, o 14 pt negrita) y gráficos |
| blanco | cobalto | 7,12:1 | Cualquier texto |
| papel | tinta | 16,06:1 | Cualquier texto |
| senal | tinta | 6,28:1 | Cualquier texto |
| cobalto claro | tinta | 7,39:1 | Cualquier texto |
| tinta | senal | 6,28:1 | Cualquier texto |
| senal | papel | 2,56:1 | No usar para texto ni para informar |
| blanco | senal | 2,86:1 | No usar para texto ni para informar |
| cobalto claro | papel | 2,17:1 | No usar para texto ni para informar |
| cobalto | tinta | 2,52:1 | No usar para texto ni para informar |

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
