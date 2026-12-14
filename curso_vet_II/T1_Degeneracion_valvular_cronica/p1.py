from dsl import Scene
import ilus
from mapdef import *

def mapscene(chap, done, key, intro, narr, ipause=0):
    """Escena de mapa: el centro y las ramas previas aparecen primero; la nueva rama se dibuja mientras se dicta."""
    sc = Scene('Mapa conceptual · ' + BR[key][0], chap, O, chapter_title='Mapa conceptual: ' + BR[key][0])
    m = sc.map('DVC', O); prev(m, done)
    sc.say(intro[0], intro[1] if len(intro) > 1 else '', ipause)
    b = build(m, key)
    sc.say('Nueva rama: ' + BR[key][0] + '.')
    for k, (txt, src, pause) in zip(kids(key), narr):
        m.kid(b, k); sc.say(txt, src, pause)
    return sc


def scenes():
    out = []
    # ───────────────────────── 0. PRESENTACIÓN
    sc = Scene('Degeneración valvular crónica', 'Tema 1 · Presentación', O, 'Presentación del tema')
    sc.h('Degeneración valvular crónica', 'Endocardiosis valvular · Clínica Médica Veterinaria II · Tema 1')
    sc.say('Bienvenido al primer tema de Clínica Médica Veterinaria II: la degeneración valvular crónica, que también se llama endocardiosis valvular.')
    sc.say('Es, con diferencia, la enfermedad cardíaca que más vas a encontrarte en perros, así que merece que le dediquemos todo el tiempo necesario.')
    c = sc.card('Orden del tema', cls='sm')
    for t in ['Qué es y a quién afecta · etiología', 'Fisiopatología: cómo se altera la circulación', 'Evolución, complicaciones y signos clínicos', 'Estadios clínicos y examen físico', 'Diagnóstico: ECG, radiología, ecocardiografía', 'Tratamiento por estadios, con dosis', 'Manejo de la tos · cirugía · repaso final']:
        c.line(t)
    sc.say('Seguiremos este orden. Primero, qué es y a quién afecta, y por qué ocurre. Después, cómo se altera la circulación. Luego la evolución, las complicaciones y los signos. Más tarde los estadios clínicos, el diagnóstico y el tratamiento, con todas las dosis. Y terminaremos con el manejo de la tos, la cirugía y un repaso final.', pause=4)
    k = sc.card('Código visual', area='full', cls='sm')
    k.line('Naranja: esta enfermedad, la degeneración valvular crónica')
    k.line('Rojo: alerta clínica, dato que no debes olvidar', red=True)
    k.line('Amarillo: regla mnemotécnica')
    k.line('Lila: explicación complementaria, no evaluable')
    sc.say('Para que puedas estudiar con tu libreta, usaré siempre el mismo código de colores. Esta enfermedad es naranja. Lo que aparece en rojo es una alerta clínica. En amarillo irán las reglas mnemotécnicas. Y en lila, las explicaciones complementarias, que sirven para entender pero no son materia evaluable.')
    sc.say('Cuando veas el aviso «Tiempo para apuntar», es una pausa pensada para que copies el esquema. Y puedes pausar el vídeo cuando quieras.', pause=3)
    out.append(sc)

    # ───────────────────────── 1. DEFINICIÓN
    sc = Scene('Definición', '1 · Definición', O, 'Definición de la degeneración valvular crónica')
    sc.h('Definición', 'Degeneración valvular crónica (DVC) o endocardiosis valvular')
    sc.say('Empecemos por lo básico: ¿qué es exactamente esta enfermedad?')
    c = sc.card('DVC = endocardiosis valvular', area='L')
    c.line('Enfermedad <b>degenerativa idiopática</b>')
    sc.say('Es una enfermedad degenerativa e idiopática. Degenerativa significa que el propio tejido se va deteriorando con el paso del tiempo. E idiopática, que no conocemos la causa exacta.', 'p1.def')
    c.line('De las válvulas <b>atrioventriculares</b>: mitral y tricúspide')
    sc.say('Afecta a las válvulas atrioventriculares, que son las que separan el atrio del ventrículo en cada lado del corazón: la mitral, a la izquierda, y la tricúspide, a la derecha.', 'p1.def')
    c.line('<b>Engrosamiento nodular</b> de los bordes → <b>insuficiencia</b>')
    sc.say('Lo característico es un engrosamiento nodular de los bordes de las valvas. Nodular quiere decir que se forman pequeños nódulos, engrosamientos irregulares en el borde libre. Y ese engrosamiento hace que la válvula no cierre bien. A eso lo llamamos insuficiencia valvular.', 'p1.def', 3)
    sc.note('Imagina una puerta de dos hojas con los cantos hinchados: aunque la cierres, entre las hojas queda un hueco por el que pasa el aire. Con la válvula, lo que se escapa por ese hueco es sangre.', area='L')
    sc.say('Una imagen que ayuda: una puerta de dos hojas con los cantos hinchados. Aunque la cierres, queda un hueco por el que se escapa el aire. Con la válvula pasa lo mismo, pero lo que se escapa es sangre. Esto es una explicación complementaria.')
    c.line('<b>Enfermedad cardíaca adquirida más frecuente</b> en el perro', b=False)
    sc.say('Y es la enfermedad cardíaca adquirida más frecuente en los perros. Adquirida significa que el animal no nace con ella, sino que la desarrolla a lo largo de la vida.', 'p1.freq', 4)
    ch = sc.chain(area='R')
    ch.step('Degeneración del tejido valvular')
    sc.say('Ahora te lo cuento como una cadena de causa y efecto, que es como conviene estudiarla. Primero, la degeneración del tejido de la válvula.')
    ch.step('Engrosamiento nodular del borde libre')
    sc.say('Esto produce un engrosamiento nodular del borde libre de las valvas.')
    ch.step('Mala coaptación')
    sc.say('Con los bordes deformados, las valvas ya no se juntan bien al cerrarse. Esa unión de los bordes se llama coaptación.')
    ch.step('Regurgitación valvular', red=True)
    sc.say('Y si no coaptan, la sangre retrocede cuando debería avanzar. Eso es la regurgitación, y de ella se derivan todos los signos de la enfermedad.', pause=5)
    out.append(sc)

    sc = Scene('Aspecto de la valva afectada', '1 · Definición', O, 'La valva afectada: macroscopía e histología')
    sc.h('La valva mitral afectada', 'Macroscopía e histología', area='L')
    im = sc.img('im-001-003.png', 'Valva afectada. Imagen del documento original.', w=640, area='L')
    sc.say('Veamos cómo es una valva afectada. Esta es una fotografía del documento. Fíjate en el aspecto engrosado y deformado de los bordes de la valva.', 'p1.img_gross', 3)
    hi = sc.img('im-001-002.png', 'Valva mitral con degeneración mixomatosa de grado 4 (HE). Barra = 1 mm. Imagen del documento original.', w=720, area='R')
    hi.mark(38, 28, 'zona mixomatosa', dir='dl', len_=60).mark(8, 60, 'base de la valva', dir='ur', len_=60).mark(86, 70, 'borde libre', dir='ul', len_=60)
    sc.say('Y esto es un corte al microscopio de una valva mitral con degeneración mixomatosa de grado 4, teñido con hematoxilina-eosina. La barra equivale a un milímetro.', 'p1.img_hist')
    sc.say('Busca la zona mixomatosa. Se aprecia una hinchazón y una distorsión marcadas desde la zona media hasta la zona distal y el borde libre, que está a la derecha de la imagen. En el extremo izquierdo está la base de la valva.', 'p1.img_hist')
    sc.alert('Este tejido es sobre todo tejido conectivo laxo, con poca fibrosis organizada. Esa degeneración mixomatosa es característica de la enfermedad valvular degenerativa crónica del perro.', title='LO QUE DEBES RECONOCER', area='L')
    sc.say('Lo que debes reconocer es que se trata, sobre todo, de tejido conectivo laxo, con poca evidencia de fibrosis organizada. Esta degeneración mixomatosa es característica de la enfermedad valvular degenerativa crónica en el perro.', 'p1.img_hist', 5)
    out.append(sc)

    # ───────────────────────── 2. EPIDEMIOLOGÍA
    sc = Scene('Epidemiología', '2 · Epidemiología', O, 'Epidemiología: raza, edad y sexo')
    sc.h('Epidemiología', 'La incidencia y la progresión dependen de raza, edad y género')
    sc.say('Hablemos ahora de a quién afecta. La incidencia y la progresión de la enfermedad están fuertemente asociadas a tres factores: la raza, la edad y el sexo.')
    tb = sc.table(['Factor', 'Dato del temario'], cls='sm')
    tb.row(['Raza', 'Razas pequeñas: Cocker spaniel, Caniche miniatura, Papillón, Chihuahua, Teckel, Schnauzer miniatura, Shih tzu, Lhasa Apso… y mestizos de poco peso (&lt; 15 kg)'])
    sc.say('Raza. Es especialmente frecuente en razas pequeñas: el Cocker spaniel, el Caniche miniatura, el Papillón, el Chihuahua, el Teckel, el Schnauzer miniatura, el Shih tzu, el Lhasa Apso y razas similares. En el primer apartado del documento también aparece el Yorkshire. Y se observa con frecuencia en perros mestizos de poco peso, de menos de quince kilos.', 'p1.razas p2.epi_raza')
    tb.row(['Razas grandes', 'Menos frecuente, pero también pueden verse afectadas'])
    sc.say('Las razas grandes también pueden padecerla, aunque con menor incidencia. Más adelante veremos que, cuando la padecen, la toleran peor.', 'p1.grandes p2.epi_raza')
    tb.row(['Edad', 'Estudios posmortem, razas pequeñas: lesiones valvulares avanzadas en el 58 % de los perros con más de 9 años. Incluyendo cambios leves: hasta el 85 % de los individuos con más de 13 años'])
    sc.say('Edad. Algunos estudios posmortem han detectado degeneración valvular avanzada en el cincuenta y ocho por ciento de los perros de estas razas pequeñas con más de nueve años. Y si se incluyen los cambios degenerativos leves, la prevalencia llega hasta el ochenta y cinco por ciento de los individuos con más de trece años.', 'p2.epi_edad', 4)
    tb.row(['Cavalier King Charles', 'Debuta antes: 3-4 años en machos y a partir de 4-5 años en hembras'], red=True)
    sc.say('El Cavalier King Charles Spaniel es la excepción: desarrolla la enfermedad a una edad más joven, entre los tres y los cuatro años en los machos, y a partir de los cuatro o cinco años en las hembras.', 'p2.ckcs', 4)
    tb.row(['Sexo', 'Aproximadamente 1,5 veces más común en machos que en hembras'])
    sc.say('Sexo. La enfermedad es aproximadamente una vez y media más común en machos que en hembras.', 'p1.sexo p2.sexo15', 5)
    out.append(sc)

    sc = Scene('Válvulas afectadas', '2 · Epidemiología', O, 'Qué válvula se afecta')
    sc.h('¿Qué válvula se afecta?', 'La mitral es la más afectada')
    sc.say('¿Y qué válvula se afecta? La válvula atrioventricular izquierda, es decir, la mitral, es la que se afecta con más frecuencia. A veces también se ve afectada la válvula atrioventricular derecha, la tricúspide.', 'p2.mitral')
    c = sc.card('Datos documentados', area='L')
    c.line('<b>62 %</b>: afectación exclusiva de la válvula mitral')
    sc.say('Se ha documentado la afectación exclusiva de la válvula mitral en el sesenta y dos por ciento de los perros con degeneración valvular crónica.', 'p2.mitral')
    c.line('<b>32,5 %</b>: mitral y tricúspide juntas')
    sc.say('Y en el treinta y dos coma cinco por ciento de las ocasiones, están afectadas la mitral y la tricúspide a la vez.', 'p2.mitral', 4)
    m = sc.mnemo('Perro de bolso', area='R')
    m.part('Talla', 'Si cabe en un bolso de mano o en un transportín: razas pequeñas, &lt; 15 kg')
    sc.say('Una regla para recordar el perfil del paciente: el perro de bolso. Si el perro cabe en un transportín de cabina, es un candidato típico.')
    m.part('Edad', 'Cuanto más mayor, más lesión: 58 % &gt; 9 años · 85 % &gt; 13 años')
    sc.say('Y cuanto más mayor, más lesión. Más de nueve años, cincuenta y ocho por ciento. Más de trece años, ochenta y cinco.')
    m.part('Cavalier', 'Se adelanta: 3-4 años ♂ · 4-5 años ♀ — el macho siempre un año antes')
    sc.say('El Cavalier se adelanta: tres o cuatro años el macho, cuatro o cinco la hembra. El macho siempre va un año por delante, igual que en el conjunto de la enfermedad hay más machos.', pause=5)
    out.append(sc)

    # ───────────────────────── 3. ETIOLOGÍA
    sc = Scene('Etiología', '3 · Etiología', O, 'Etiología y lesiones valvulares')
    sc.h('Etiología', 'Desconocida: lo que sí sabemos')
    sc.say('Pasemos a la etiología. Y aquí hay que ser honestos: la etiología de la degeneración valvular crónica sigue sin resolverse.')
    c = sc.card('Etiología', area='L')
    c.line('Causa exacta <b>desconocida</b>')
    sc.say('La etiología exacta de la endocardiosis valvular permanece desconocida.', 'p1.etio')
    c.line('Posible base <b>hereditaria</b>: Teckel y Cavalier King Charles Spaniel (herencia <b>poligénica</b>)')
    sc.say('Sin embargo, se ha publicado una posible base hereditaria en dos razas: el Teckel y el Cavalier King Charles Spaniel. Se sugiere un modo de herencia poligénico, es decir, que intervienen varios genes a la vez y no uno solo.', 'p1.etio', 4)
    c2 = sc.card('Cambios degenerativos', area='L')
    c2.line('Afectan a las <b>células</b> y a la <b>matriz extracelular</b> de la válvula')
    sc.say('Lo que sí conocemos es qué cambia en la válvula. Hay cambios degenerativos en los componentes celulares y en la matriz extracelular de todo el aparato valvular, mitral y tricúspide.', 'p1.cambios')
    c2.line('Tanto en las <b>hojas valvulares</b> como en las <b>cuerdas tendinosas</b>')
    sc.say('Y afectan tanto a las hojas valvulares como a las cuerdas tendinosas, que son los cordones que sujetan la válvula al músculo del ventrículo.', 'p1.cambios')
    c2.line('<b>Disminución y desorganización</b> de las fibras de colágeno')
    sc.say('Primero: disminución y desorganización de las fibras de colágeno. El colágeno es el armazón que da resistencia a la válvula.', 'p1.cambios')
    c2.line('<b>Aumento desorganizado</b> de mucopolisacáridos y fibras de elastina')
    sc.say('Segundo: aumento desorganizado de los mucopolisacáridos y de las fibras de elastina. Es esta acumulación la que le da ese aspecto mixomatoso, blando e hinchado.', 'p1.cambios')
    c2.line('Alteraciones en las <b>células de cobertura endotelial</b> y otros componentes')
    sc.say('Y tercero: alteraciones en las células de cobertura endotelial y en otros componentes valvulares.', 'p1.cambios', 4)
    ch = sc.chain(area='R')
    ch.step('Colágeno ↓ y desorganizado + mucopolisacáridos ↑')
    sc.say('Resumiendo el mecanismo: se pierde el colágeno ordenado y se acumulan mucopolisacáridos y elastina sin orden.', 'p1.cambios')
    ch.step('Engrosamiento y deformación', red=False)
    sc.say('Como consecuencia, se producen zonas de engrosamiento y deformación de las válvulas.', 'p1.engros')
    ch.step('Más marcadas en los bordes libres')
    sc.say('Y estas zonas son más marcadas en los bordes libres, que son justo las partes que tienen que cerrar.', 'p1.engros', 4)
    out.append(sc)

    sc = Scene('Prolapso de la válvula mitral', '3 · Etiología', O, 'Prolapso de la válvula mitral')
    sc.h('Prolapso mitral', 'Complicación frecuente de la degeneración mixomatosa', area='L')
    sh = dict(n=1, d=3, p=4, r=5, j=6)
    sc.svg(ilus.mitral(sh), w=870, area='L')
    sc.say('Veamos la complicación estructural más frecuente: el prolapso de la válvula mitral. Primero, una valva normal, que coapta bien: sus bordes se unen justo en el plano de cierre.')
    sc.say('Ahora, la valva degenerada: más gruesa y deformada.')
    sc.say('Pero ahí no queda todo. Los cordones que la sujetan, las cuerdas tendinosas, se alargan y pueden incluso romperse. Entonces el borde de la valva se desplaza hacia atrás del plano de cierre, hacia el atrio. Eso es el prolapso.', 'p1.prolapso', 3)
    sc.say('Si la cuerda se rompe, la valva queda sin sujeción en esa zona.', 'p1.prolapso')
    sc.say('Y por la apertura que queda, la sangre retrocede hacia el atrio izquierdo.', 'p1.prolapso', 3)
    sc.alert('Prolapso de la válvula mitral: desplazamiento del borde hacia atrás del plano de cierre por elongación e incluso rotura de las cuerdas tendinosas. Es una complicación frecuente de la degeneración mixomatosa valvular.', title='DEFINICIÓN', area='R')
    sc.say('Quédate con la definición: prolapso es el desplazamiento del borde hacia atrás del plano de cierre, debido a la elongación, e incluso rotura, de las cuerdas tendinosas. Es una complicación frecuente de la degeneración mixomatosa valvular.', 'p1.prolapso', 6)
    sc.note('Esta ilustración es un esquema educativo propio, no una imagen clínica real.', area='R')
    sc.say('Por cierto, este dibujo es un esquema educativo, no una imagen clínica real.')
    out.append(sc)

    # ───────────────────────── MAPA 1
    out.append(mapscene('Mapa 1', [], 'def', ('Vamos a empezar el mapa conceptual. Coge tu libreta y escribe en el centro: DVC, degeneración valvular crónica.',), [
        ('Definición: enfermedad degenerativa e idiopática.', 'p1.def', 0),
        ('De las válvulas mitral y tricúspide.', 'p1.def', 0),
        ('Con engrosamiento nodular de los bordes, que causa insuficiencia.', 'p1.def', 0),
        ('Y es la cardiopatía adquirida más frecuente del perro.', 'p1.freq', 5)], ipause=4))
    out.append(mapscene('Mapa 1', ['def'], 'eti', ('Seguimos con la etiología.',), [
        ('Causa desconocida.', 'p1.etio', 0),
        ('Con base hereditaria en Teckel y Cavalier, poligénica.', 'p1.etio', 0),
        ('Menos colágeno y más mucopolisacáridos y elastina, desorganizados.', 'p1.cambios', 0),
        ('Y el prolapso mitral como complicación frecuente.', 'p1.prolapso', 5)]))
    out.append(mapscene('Mapa 1', ['def', 'eti'], 'epi', ('Ahora la epidemiología.',), [
        ('Razas pequeñas y mestizos de menos de quince kilos.', 'p1.razas p2.epi_raza', 0),
        ('Edad: cincuenta y ocho por ciento por encima de nueve años, ochenta y cinco por ciento por encima de trece.', 'p2.epi_edad', 0),
        ('El Cavalier debuta antes: tres a cuatro años los machos, cuatro a cinco las hembras.', 'p2.ckcs', 0),
        ('Y los machos se afectan una vez y media más que las hembras.', 'p1.sexo p2.sexo15', 6)]))
    return out
