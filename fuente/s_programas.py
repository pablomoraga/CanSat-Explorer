from bloques import (chip, programa, guion, hat, cmd, c_blk, rep, bool_, s, n, m, v, grid)

# Atajos de bloques frecuentes
AL_EMPEZAR = lambda: hat('ctl', 'al empezar')  # noqa: E731


def espera(ms):
    return cmd('ctl', 'espera', n(ms), 'milisegundos')


def por_siempre(*body):
    return c_blk('ctl', 'por siempre', list(body))


def asigna(var, valor):
    return cmd('var', 'asigna a', m(var), 'el valor', valor)


TEMP_MS = lambda: rep('ms', 'ms temperatura ºC')  # noqa: E731
HUM_MS = lambda: rep('ms', 'ms humedad %')  # noqa: E731
T_DHT = lambda: rep('sen', 'temperatura (ºC) del DHT22 en pin', n(1))  # noqa: E731
H_DHT = lambda: rep('sen', 'humedad del DHT22 en pin', n(1))  # noqa: E731
ALT = lambda: rep('sen', 'bmx280 altitud (cm)')  # noqa: E731
PRES_HPA = lambda: rep('op', rep('sen', 'presión del bmx280'), '/', n(100))  # noqa: E731


P = []

# 1 -----------------------------------------------------------------------
P.append({
    'slug': 'hola-espacio', 'titulo': '¡Hola, espacio!', 'n': 1, 'nivel': 1, 'tiempo': '20 min',
    'conceptos': ['secuencia', 'al empezar'],
    'desc': 'Tu primer programa: un mensaje que recorre la pantalla de luces.',
    'objetivo': 'Hacer que la placa muestre el nombre de tu CanSat en su pantalla de luces cada vez que se enciende.',
    'material': ['Placa micro:STEAMakers y cable USB', 'MicroBlocks abierto y conectado (icono USB en verde)'],
    'pasos': [
        f'Añade la biblioteca <span class="lib">Pantalla LED</span> con <b>+ Biblioteca</b>.',
        f'Arrastra el bloque {chip("led", "anima el texto")} al área de programación. Escribe dentro el nombre de tu CanSat.',
        'Haz <b>clic</b> sobre el bloque. ¡El texto recorre la pantalla!',
        f'Ve a <b>Control</b> y encaja el bloque {chip("ctl", "al empezar")} encima. Así el mensaje saldrá cada vez que la placa se encienda.',
        'Desconecta el USB y vuelve a conectarlo. ¿Sale el mensaje sin tocar nada?',
    ],
    'pistas': ['Si el texto no sale, mira que el icono USB esté verde.', 'Los bloques encajan cuando ves una sombra blanca al acercarlos.'],
    'solucion': programa(guion(AL_EMPEZAR(), cmd('led', 'anima el texto', s('CAN-1 LISTO')))),
    'ciencia': '<p>Los satélites de verdad también avisan cuando se encienden: lo primero que envían es una señal de «estoy vivo». Los ingenieros la llaman <i>baliza</i>.</p>',
    'retos': ['Añade debajo otro <b>anima el texto</b> con el nombre de tu equipo.',
              'Busca en <b>Pantalla LED</b> cómo dibujar una carita al final.'],
})

# 2 -----------------------------------------------------------------------
P.append({
    'slug': 'cuenta-atras', 'titulo': 'Cuenta atrás', 'n': 2, 'nivel': 1, 'tiempo': '30 min',
    'conceptos': ['variables', 'bucles'],
    'desc': 'Del 9 al 0 y… ¡despegue! Variables y bucles.',
    'objetivo': 'Programar una cuenta atrás del 9 al 0 en la pantalla, con un pitido en cada número y un mensaje final de despegue.',
    'material': ['Placa y cable USB', 'Bibliotecas <span class="lib">Pantalla LED</span> y <span class="lib">Tonos</span>'],
    'antes': '<p>Una <b>variable</b> es una caja con nombre donde la placa guarda un número para usarlo después. Crea una en <b>Variables › Crea una variable</b> y llámala <code>cuenta</code>.</p>',
    'pasos': [
        f'Empieza con {chip("ctl", "al empezar")} y {chip("var", "asigna a cuenta el valor 9")}.',
        f'Añade {chip("ctl", "repite 10 veces")}. Dentro pon {chip("led", "muestra carácter")} con la variable <code>cuenta</code> dentro.',
        f'Debajo, un pitido corto: {chip("snd", "toca la nota do en la octava 0 durante 100 ms")}.',
        f'Espera para completar un segundo: {chip("ctl", "espera 900 milisegundos")}.',
        f'Resta uno a la cuenta: {chip("var", "aumenta cuenta en -1")}.',
        f'Fuera del bucle, al final: {chip("led", "anima el texto")} con «DESPEGUE».',
    ],
    'pistas': ['¿Por qué 10 veces y no 9? Cuenta los números del 9 al 0 con los dedos.',
               'Si la cuenta no baja, revisa el <b>-1</b> en el bloque aumenta.'],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        asigna('cuenta', n(9)),
        c_blk('ctl', ['repite', n(10), 'veces'], [
            cmd('led', 'muestra carácter', v('cuenta')),
            cmd('snd', 'toca la nota', m('do'), 'en la octava', n(0), 'durante', n(100), 'ms'),
            espera(900),
            cmd('var', 'aumenta', m('cuenta'), 'en', n(-1)),
        ]),
        cmd('led', 'anima el texto', s('DESPEGUE')),
    ), libs=['Pantalla LED', 'Tonos']),
    'ciencia': '<p>El <b>bucle</b> repite los mismos bloques muchas veces. Sin él tendríamos que poner 40 bloques seguidos. Los programadores siempre buscan no repetirse.</p>',
    'retos': ['Haz que el pitido del último número sea más largo y más agudo.',
              'Empieza la cuenta cuando se pulse el botón A (busca el bloque <b>cuando se pulse el botón A</b>).'],
})

# 3 -----------------------------------------------------------------------
P.append({
    'slug': 'botones-de-mando', 'titulo': 'Los botones de mando', 'n': 3, 'nivel': 1, 'tiempo': '25 min',
    'conceptos': ['eventos', 'pantalla'],
    'desc': 'Los botones A y B como mandos de la nave.',
    'objetivo': 'Usar el botón A para mostrar una flecha de «subir» y el botón B para mostrar un aterrizaje. Así aprenderás qué es un <b>evento</b>.',
    'material': ['Placa y cable USB', 'Biblioteca <span class="lib">Pantalla LED</span>'],
    'pasos': [
        f'Arrastra {chip("ctl", "cuando se pulse el botón A")}.',
        f'Debajo, el bloque {chip("led", "pantalla")} de cuadritos. Haz clic en los cuadritos para dibujar una flecha hacia arriba.',
        f'Haz otro guion con {chip("ctl", "cuando se pulse el botón B")} y dibuja una línea en el suelo.',
        'Pulsa los botones de la placa. Cada guion espera su turno: eso es un <b>evento</b>.',
    ],
    'solucion': programa(
        guion(hat('ctl', 'cuando se pulse el botón', m('A')),
              cmd('led', 'pantalla', grid('..#.. .###. #.#.# ..#.. ..#..')),
              cmd('snd', 'toca la nota', m('sol'), 'en la octava', n(1), 'durante', n(200), 'ms')),
        guion(hat('ctl', 'cuando se pulse el botón', m('B')),
              cmd('led', 'pantalla', grid('..... ..#.. .###. ..... #####')),
              cmd('snd', 'toca la nota', m('do'), 'en la octava', n(0), 'durante', n(200), 'ms')),
        libs=['Pantalla LED', 'Tonos']),
    'ciencia': '<p>Un <b>evento</b> es algo que pasa y que el programa está esperando: pulsar un botón, recibir un mensaje… En el CanSat usaremos el botón A para empezar a grabar datos.</p>',
    'retos': ['¿Qué pasa si pulsas A y B a la vez? Investiga el menú del bloque.',
              'Inventa un tercer dibujo para el sensor táctil de la placa: <b>ms táctil ?</b>'],
})

# 4 -----------------------------------------------------------------------
P.append({
    'slug': 'termometro', 'titulo': 'El termómetro de la placa', 'n': 4, 'nivel': 1, 'tiempo': '30 min',
    'conceptos': ['sensores', 'reporteros'],
    'desc': 'Lee la temperatura y la humedad con los sensores de la placa.',
    'objetivo': 'Leer la temperatura y la humedad con el sensor de la propia placa y mostrarlas en la pantalla.',
    'material': ['Placa y cable USB', 'Biblioteca <span class="lib">micro:STEAMakers</span>'],
    'pasos': [
        f'En la categoría <b>micro:STEAMakers</b>, haz clic en {chip("ms", "ms temperatura ºC")}. Sale un globo con la temperatura.',
        f'Haz clic en {chip("ms", "ms humedad %")}. Ahora sopla cerca de la placa y vuelve a hacer clic. ¿Qué ha cambiado?',
        f'Construye un guion con {chip("ctl", "por siempre")} que haga {chip("led", "anima el texto")} con {chip("op", "une")} la temperatura y la letra «C».',
        'Añade una espera de 1 segundo dentro del bucle.',
    ],
    'pistas': ['El bloque <b>une</b> pega textos y números. Pulsa su flecha para añadir más huecos.'],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        por_siempre(
            cmd('led', 'anima el texto', rep('op', 'une', TEMP_MS(), s('C'))),
            espera(1000),
        ),
    ), libs=['micro:STEAMakers', 'Pantalla LED']),
    'ciencia': '<p>El aliento tiene vapor de agua, por eso sube la humedad al soplar. ¿Has notado que la temperatura de la placa es más alta que la de la clase? El chip se calienta al trabajar. Lo comprobaremos con el DHT22.</p>',
    'retos': ['Muestra también la humedad seguida de «%».',
              'Si la temperatura pasa de 30 °C, que la placa pite como alarma (necesitarás el bloque <b>si</b>).'],
})

# 5 -----------------------------------------------------------------------
P.append({
    'slug': 'grafica-en-directo', 'titulo': 'Gráfica en directo', 'n': 5, 'nivel': 1, 'tiempo': '30 min',
    'conceptos': ['gráficas', 'datos'],
    'desc': 'Dibuja la temperatura y la humedad mientras cambian.',
    'objetivo': 'Dibujar en el ordenador una gráfica que muestre la temperatura y la humedad en tiempo real.',
    'material': ['Placa y cable USB', 'Un vaso con agua tibia (opcional)'],
    'pasos': [
        f'Construye el guion con {chip("ctl", "por siempre")} y dentro {chip("out", "añade al gráfico")}.',
        'Pulsa la flecha del bloque para tener dos huecos. Mete la temperatura en uno y la humedad en otro.',
        'Pon una espera de medio segundo.',
        'Abre la ventana <b>Gráfico</b> desde la categoría <b>Salida</b> y pon el programa en marcha.',
        'Experimenta: tapa la placa con la mano, sopla, acércala a un vaso de agua tibia…',
    ],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        por_siempre(
            cmd('out', 'añade al gráfico', TEMP_MS(), HUM_MS()),
            espera(500),
        ),
    ), libs=['micro:STEAMakers']),
    'ciencia': '<p>Una gráfica es una forma de <b>ver</b> los números. La línea que sube y baja cuenta una historia: ¿cuándo soplaste? ¿cuándo quitaste la mano? En la ventana del gráfico puedes usar <b>exportar datos a archivo CSV</b> para guardarlos y analizarlos después.</p>',
    'retos': ['Añade la luz como tercera línea.', 'Exporta los datos y ábrelos en el <a href="../cansat/analizador.html">analizador</a>.'],
})

# 6 -----------------------------------------------------------------------
P.append({
    'slug': 'sensor-de-luz', 'titulo': '¿Sol o sombra?', 'n': 6, 'nivel': 2, 'tiempo': '30 min',
    'conceptos': ['condicionales', 'luz'],
    'desc': 'Decidir con «si… si no» usando el sensor de luz.',
    'objetivo': 'Hacer que la placa muestre un sol si hay luz y una luna si está a oscuras. Aprenderás a tomar decisiones con <b>si… si no</b>.',
    'material': ['Placa y cable USB'],
    'pasos': [
        f'Haz clic en {chip("ms", "ms luz")} con la placa al descubierto y luego tapándola. Apunta los dos valores.',
        'Elige un número que esté entre los dos: será tu <b>umbral</b>.',
        f'Dentro de un {chip("ctl", "por siempre")}, pon {chip("ctl", "si … si no")}.',
        f'En el hueco hexagonal mete {chip("op", "… < …")} con la luz y tu umbral.',
        'Arriba dibuja una luna; abajo (si no), un sol.',
    ],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        por_siempre(
            c_blk('ctl', ['si', bool_('op', rep('ms', 'ms luz'), '<', n(20))],
                  [cmd('led', 'pantalla', grid('.##.. ..##. ...#. ..##. .##..'))],
                  ['si no'],
                  [cmd('led', 'pantalla', grid('#.#.# .###. ##### .###. #.#.#'))]),
            espera(200),
        ),
    ), libs=['micro:STEAMakers', 'Pantalla LED']),
    'ciencia': '<p>Un <b>umbral</b> es la frontera que decide entre dos opciones. Los satélites usan sensores de luz para saber hacia dónde está el Sol y orientar sus paneles solares.</p>',
    'retos': ['Idea de misión secundaria: dentro de la lata está oscuro. ¿Puedes detectar cuándo se abre la tapa?',
              'Cambia el sol y la luna por colores con el bloque <b>fija el color de la pantalla a</b>.'],
})

# 7 -----------------------------------------------------------------------
P.append({
    'slug': 'detector-de-caida', 'titulo': 'Detector de caída', 'n': 7, 'nivel': 2, 'tiempo': '40 min',
    'conceptos': ['acelerómetro', 'experimento'],
    'desc': 'El acelerómetro sabe cuándo la placa cae y cuándo choca.',
    'objetivo': 'Usar el acelerómetro para descubrir qué pasa durante una caída y hacer que la placa pite cuando aterriza.',
    'material': ['Placa y cable USB largo', 'Un cojín o una caja con papel arrugado'],
    'pasos': [
        f'Con la placa quieta y tumbada, haz clic en {chip("ms", "ms aceleración z m/s²")}. Debería salir un número cerca de 10.',
        'Haz una gráfica de la aceleración en z con una espera de 50 ms.',
        'Con la gráfica abierta, deja caer la placa <b>unos 30 cm sobre el cojín</b> (sujeta el cable). ¿Qué hace la línea?',
        f'Ahora haz un guion que pite cuando haya un golpe fuerte: si {chip("op", "valor absoluto de")} la aceleración pasa de 25.',
    ],
    'pistas': ['Durante la caída la línea baja casi a 0; en el golpe da un pico enorme.'],
    'solucion': programa(
        guion(AL_EMPEZAR(),
              por_siempre(cmd('out', 'añade al gráfico', rep('ms', 'ms aceleración', m('z'), 'm/s²')), espera(50))),
        guion(AL_EMPEZAR(),
              por_siempre(
                  c_blk('ctl', ['si', bool_('op', rep('op', 'valor absoluto de', rep('ms', 'ms aceleración', m('z'), 'm/s²')), '>', n(25))],
                        [cmd('led', 'anima el texto', s('TOCADO')),
                         cmd('snd', 'toca la nota', m('la'), 'en la octava', n(1), 'durante', n(500), 'ms')]))),
        libs=['micro:STEAMakers', 'Pantalla LED', 'Tonos']),
    'ciencia': '<p>Quieta, la placa nota la <b>gravedad</b>: unos 10 m/s². Mientras cae libremente, «flota» y marca casi 0, igual que los astronautas en la Estación Espacial. Cuando el paracaídas está abierto y baja a velocidad constante, vuelve a marcar unos 10. ¡Con este sensor sabremos cuándo se abrió el paracaídas!</p>',
    'retos': ['Misión secundaria: tras aterrizar, que pite cada 3 segundos para encontrar el CanSat.',
              'Cuenta cuántos golpes ha recibido la placa con una variable.'],
})

# 8 -----------------------------------------------------------------------
P.append({
    'slug': 'sensor-dht22', 'titulo': 'El sensor DHT22', 'n': 8, 'nivel': 2, 'tiempo': '40 min',
    'conceptos': ['sensor externo', 'comparar'],
    'desc': 'Conecta tu primer sensor externo y compáralo con el de la placa.',
    'objetivo': 'Conectar el DHT22 a la shield, leer la temperatura y la humedad, y compararlas con las del sensor de la placa.',
    'material': ['Placa en la shield (selector en 3,3 V)', 'Sensor DHT22 y 3 cables', 'Biblioteca <span class="lib">Temperature Humidity (DHT11, DHT22)</span>'],
    'antes': '<p>Conecta el DHT22 con la placa apagada como se explica en <a href="../material/dht22.html">Sensor DHT22</a>: <b>+ a V</b>, <b>− a G</b> y <b>OUT a S</b>, todo en la fila <b>P1</b>.</p>',
    'pasos': [
        'Conecta el USB y añade la biblioteca del DHT22.',
        f'Haz clic en {chip("sen", "temperatura (ºC) del DHT22 en pin 1")}. ¿Sale un número razonable?',
        'Dibuja en la gráfica las dos temperaturas a la vez: la del DHT22 y la de la placa.',
        'Espera 5 minutos con el programa en marcha. ¿Cuál marca más? ¿Se separan las líneas?',
        'Apunta los resultados en el diario de misión.',
    ],
    'pistas': ['El DHT22 solo mide cada 2 segundos. Si le preguntas más rápido, repite el último valor.',
               'Si sale 0, revisa los cables y que el número de pin sea 1.'],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        por_siempre(
            cmd('out', 'añade al gráfico', T_DHT(), TEMP_MS()),
            espera(2000),
        ),
    ), libs=['Temperature Humidity (DHT11, DHT22)', 'micro:STEAMakers']),
    'ciencia': '<p>Normalmente la placa marca 2 o 3 grados más que el DHT22: su chip se calienta al trabajar. Por eso, en el CanSat, el sensor «oficial» de temperatura será el DHT22, colocado junto a un agujero de la lata. Comparar instrumentos es lo que hacen los científicos para saber en cuál pueden confiar.</p>',
    'retos': ['Compara también las dos humedades.', 'Mete el DHT22 en la nevera dos minutos (¡sin la placa!) y observa cuánto tarda en volver a la temperatura de la clase.'],
})

# 9 -----------------------------------------------------------------------
P.append({
    'slug': 'barometro', 'titulo': 'Presión y altura con el BMP280', 'n': 9, 'nivel': 2, 'tiempo': '45 min',
    'conceptos': ['presión', 'altura'],
    'desc': 'Mide la presión y descubre cuántos centímetros subes.',
    'objetivo': 'Conectar el BMP280, medir la presión del aire y usarla para saber cuánto ha subido la placa desde el suelo.',
    'material': ['Placa y shield', 'Módulo BMP280 y 4 cables', 'Biblioteca <span class="lib">Barometric Pressure (BMX280)</span>', 'Una escalera o una mesa'],
    'antes': '<p>Conecta el BMP280 al conector I2C con la placa apagada, como se explica en <a href="../material/bmp280.html">Sensor BMP280</a>.</p>',
    'pasos': [
        f'Haz clic en {chip("sen", "bmp280 conectado")}. Si sale verdadero, el sensor responde.',
        f'Haz clic en {chip("sen", "presión del bmx280")}. Divide entre 100 para tenerla en hectopascales (hPa).',
        f'Al empezar, di cuál es el suelo: {chip("sen", "bmx280 establecer altitud de referencia 0 metros")}.',
        f'Dibuja {chip("sen", "bmx280 altitud (cm)")} en la gráfica.',
        'Con la placa en el suelo, ponla en marcha. Luego súbela a la mesa, a tu cabeza, sube un piso… ¿Cuántos centímetros marca?',
    ],
    'pistas': ['La altura se mueve un poco aunque la placa esté quieta: es normal, son unos pocos centímetros de «ruido».',
               'Si cambias de sitio, vuelve a poner la altitud de referencia a 0.'],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        cmd('sen', 'bmx280 establecer altitud de referencia', n(0), 'metros'),
        por_siempre(
            cmd('out', 'añade al gráfico', ALT()),
            cmd('out', 'di', rep('op', 'une', PRES_HPA(), s(' hPa'))),
            espera(500),
        ),
    ), libs=['Barometric Pressure (BMX280)']),
    'ciencia': '<p>Cuanto más subes, menos aire tienes encima y menos presión hay. Cerca del suelo, subir 8 metros hace bajar la presión 1 hPa. Los aviones y los satélites que bajan a la Tierra usan este truco para saber a qué altura van.</p>',
    'retos': ['Mide la altura de tu colegio, piso a piso. Compárala con lo que dice la persona que conserja o un plano.',
              'Muestra la altura en metros en la pantalla (¿entre cuánto hay que dividir?).'],
})

# 10 ----------------------------------------------------------------------
P.append({
    'slug': 'caja-negra', 'titulo': 'La caja negra', 'n': 10, 'nivel': 3, 'tiempo': '45 min',
    'conceptos': ['archivos', 'CSV'],
    'desc': 'Guarda los datos en la memoria de la placa por si falla la comunicación.',
    'objetivo': 'Guardar cada segundo el tiempo, la temperatura, la presión y la altura en un archivo dentro de la placa, para recuperarlo después del vuelo.',
    'material': ['Placa con el DHT22 y el BMP280 conectados', 'Biblioteca <span class="lib">Archivos</span>', 'Opcional: tarjeta microSD (solo con MicroPython)'],
    'antes': '<p>Los aviones llevan una <b>caja negra</b> que lo graba todo. Si el WiFi falla durante el vuelo, nuestro CanSat tendrá su propia caja negra: un archivo con los datos separados por comas. Este formato se llama <b>CSV</b> y lo entienden todas las hojas de cálculo.</p>',
    'pasos': [
        f'Al empezar, crea un nombre de archivo nuevo: «vuelo» + (número de archivos + 1) + «.csv». Así cada encendido tiene su propio archivo (vuelo1.csv, vuelo2.csv…) y <b>nunca se borra un vuelo</b>. Guárdalo en la variable <code>archivo</code>.',
        'Escribe la primera línea con los títulos: <code>t,temp,pres,alt</code>.',
        f'Espera a que se pulse el botón A con {chip("ctl", "espera hasta que")} y {chip("in", "botón A")}. Así no se llena la memoria antes del lanzamiento.',
        f'Reinicia el {chip("in", "cronómetro")} y repite 300 veces (5 minutos): añade una línea con el tiempo en segundos, la temperatura, la presión y la altura, separados por comas.',
        f'Para que sea <b>exactamente</b> una medida por segundo, suma 1000 a la variable <code>siguiente</code> y espera hasta que el cronómetro llegue a ese número. Con {chip("ctl", "espera 1000 milisegundos")} el ritmo se retrasa, porque leer los sensores también tarda.',
        'Al final, cierra el archivo y muestra «FIN».',
        'Para recuperarlo: conecta la placa, abre el menú del engranaje ⚙️ y elige <b>bajar archivo de la placa</b>. Si no ves la opción, haz clic en el engranaje con la tecla Mayúsculas pulsada.',
    ],
    'pistas': ['El cronómetro cuenta milisegundos: divide entre 1000 para tener segundos.',
               'Usa el bloque <b>une</b> para formar la línea: t , temp , alt.'],
    'solucion': programa(guion(
        AL_EMPEZAR(),
        cmd('fil', 'borra archivo', s('vuelo.csv')),
        cmd('fil', 'añade línea', s('t,temp,alt'), 'al archivo', s('vuelo.csv')),
        cmd('led', 'anima el texto', s('PULSA A')),
        cmd('ctl', 'espera hasta que', bool_('in', 'botón', m('A'))),
        cmd('sen', 'bmx280 establecer altitud de referencia', n(0), 'metros'),
        cmd('in', 'reinicia cronómetro'),
        c_blk('ctl', ['repite', n(300), 'veces'], [
            cmd('fil', 'añade línea',
                rep('op', 'une', rep('op', rep('in', 'cronómetro'), '/', n(1000)), s(','), T_DHT(), s(','), ALT()),
                'al archivo', s('vuelo.csv')),
            espera(1000),
        ]),
        cmd('fil', 'cierra archivo', s('vuelo.csv')),
        cmd('led', 'anima el texto', s('FIN')),
    ), libs=['Archivos', 'Temperature Humidity (DHT11, DHT22)', 'Barometric Pressure (BMX280)', 'Pantalla LED']),
    'ciencia': '<p>La memoria de la placa no se borra al quitar la batería. Por eso los datos siguen ahí al recogerla del suelo. Y como cada encendido crea un archivo nuevo, si la batería se suelta en pleno vuelo y la placa se reinicia, el primer archivo sigue intacto.</p><p>La presión se guarda en pascales (Pa): divide entre 100 para tener hectopascales (hPa). El <a href="../cansat/analizador.html">analizador de vuelo</a> lo hace solo.</p><p>¿Quieres guardarlo también en una tarjeta microSD? En MicroBlocks no se puede; con MicroPython, sí: mira <a href="../placa/microsd.html">La tarjeta microSD</a> y la solución en MicroPython de abajo.</p>',
    'retos': ['Añade la humedad como quinta columna.', 'Haz que la pantalla muestre un punto parpadeante mientras graba.', 'Conecta el GPS y añade dos columnas más: <code>lat</code> y <code>lon</code>.'],
})

# 11 ----------------------------------------------------------------------
P.append({
    'slug': 'mensajes-wifi', 'titulo': 'Mensajes entre dos placas', 'n': 11, 'nivel': 3, 'tiempo': '45 min',
    'conceptos': ['comunicación', 'WiFi'],
    'desc': 'Una placa crea su propia red WiFi y la otra le envía mensajes.',
    'objetivo': 'Conseguir que dos placas se envíen mensajes por WiFi, sin router: la estación de tierra crea su propia red y el CanSat se conecta a ella.',
    'material': ['Dos placas y dos cables USB (o un ordenador por placa)', 'Biblioteca <span class="lib">WiFi Radio</span> en las dos'],
    'antes': '''<p>La <b>estación de tierra</b> crea un <b>punto de acceso</b>: una red WiFi propia, como la que hace un móvil al compartir datos. El CanSat se conecta a esa red. Después, todo lo que una placa envía con <b>WiFi Radio</b> lo recibe la otra.</p>
<div class="caja aviso"><h3>Cada equipo, su red</h3><p>Usad un nombre de red distinto por equipo (CAN1, CAN2…) y una contraseña de <b>al menos 8 caracteres</b>. Si dos equipos usan el mismo nombre, se mezclarán los mensajes.</p></div>''',
    'pasos': [
        'En la placa de <b>tierra</b>: crea el punto de acceso, elige el grupo 1 y, por siempre, si ha llegado un mensaje, muéstralo.',
        'En la placa del <b>CanSat</b>: conéctate a esa red con la misma contraseña, elige el grupo 1 y, al pulsar A, envía un texto.',
        'Enciende primero la placa de tierra y después la del CanSat.',
        'Pulsa A en el CanSat. ¿Aparece el mensaje en la tierra?',
    ],
    'pistas': ['Si no llega nada, haz clic en <b>dirección IP</b> en las dos placas. Si sale 0.0.0.0, esa placa no está conectada.',
               'La placa de tierra suele tener la dirección 192.168.4.1.'],
    'solucion': '<h3>Estación de tierra</h3>' + programa(guion(
        AL_EMPEZAR(),
        cmd('wifi', 'crea punto de acceso wifi', s('CAN1'), 'con contraseña', s('mision2027')),
        cmd('wifi', 'establece grupo wifi a', n(1), '(0-255)'),
        por_siempre(
            c_blk('ctl', ['si', bool_('wifi', '¿mensaje wifi recibido?')],
                  [cmd('led', 'anima el texto', rep('wifi', 'último texto recibido por wifi'))]),
        ),
    ), libs=['WiFi Radio', 'Pantalla LED']) + '<h3>CanSat</h3>' + programa(
        guion(AL_EMPEZAR(),
              cmd('wifi', 'conéctate a la wifi', s('CAN1'), 'con contraseña', s('mision2027')),
              cmd('wifi', 'establece grupo wifi a', n(1), '(0-255)'),
              cmd('led', 'anima el texto', s('OK'))),
        guion(hat('ctl', 'cuando se pulse el botón', m('A')),
              cmd('wifi', 'envía texto', s('HOLA TIERRA'), 'por wifi')),
        libs=['WiFi Radio', 'Pantalla LED']),
    'ciencia': '<p>El WiFi usa ondas de radio invisibles, como las de la radio del coche pero mucho más rápidas. En campo abierto, sin obstáculos, llegan a decenas de metros. Las paredes y los cuerpos las frenan: por eso conviene que la estación de tierra «vea» el CanSat.</p>',
    'retos': ['Que la tierra conteste «RECIBIDO» y el CanSat lo muestre.',
              'Aleja las placas poco a poco en el patio. ¿Hasta dónde llegan los mensajes?'],
})

# 12 ----------------------------------------------------------------------
P.append({
    'slug': 'telemetria', 'titulo': 'Telemetría: datos en directo', 'n': 12, 'nivel': 3, 'tiempo': '60 min',
    'conceptos': ['telemetría', 'pares nombre = valor'],
    'desc': 'El CanSat envía temperatura y altura; la tierra las dibuja.',
    'objetivo': 'Enviar cada segundo la temperatura y la altura desde el CanSat y dibujarlas en la gráfica de la estación de tierra.',
    'material': ['Dos placas', 'El CanSat con el DHT22 y el BMP280', 'Bibliotecas <span class="lib">WiFi Radio</span>, DHT22 y BMX280'],
    'antes': '<p><b>Telemetría</b> significa «medir a distancia». Para que la tierra sepa qué número es cada cosa, enviaremos <b>pares</b>: un nombre corto y un número, como <code>T = 21</code> o <code>A = 350</code>.</p>',
    'pasos': [
        f'En el <b>CanSat</b>, por siempre: {chip("wifi", "envía par T = … por wifi")} con la temperatura del DHT22, luego {chip("wifi", "envía par A = … por wifi")} con la altura, y espera 1 segundo.',
        'En la <b>tierra</b>, crea dos variables: <code>temperatura</code> y <code>altura</code>.',
        f'Cuando llegue un mensaje, mira el nombre con {chip("wifi", "último texto recibido por wifi")}: si es «T», guarda {chip("wifi", "último número recibido por wifi")} en temperatura; si es «A», en altura.',
        'En otro guion de la tierra, añade las dos variables al gráfico cada segundo.',
        'Prueba subiendo y bajando el CanSat por la escalera mientras miras la gráfica.',
    ],
    'pistas': ['Los números viajan sin decimales. Por eso enviamos la altura en centímetros.',
               'Comprueba primero que funciona el programa 11.'],
    'solucion': '<h3>CanSat (emisor)</h3>' + programa(guion(
        AL_EMPEZAR(),
        cmd('wifi', 'conéctate a la wifi', s('CAN1'), 'con contraseña', s('mision2027')),
        cmd('wifi', 'establece grupo wifi a', n(1), '(0-255)'),
        cmd('sen', 'bmx280 establecer altitud de referencia', n(0), 'metros'),
        por_siempre(
            cmd('wifi', 'envía par', s('T'), '=', T_DHT(), 'por wifi'),
            cmd('wifi', 'envía par', s('A'), '=', ALT(), 'por wifi'),
            espera(1000),
        ),
    ), libs=['WiFi Radio', 'Temperature Humidity (DHT11, DHT22)', 'Barometric Pressure (BMX280)']) +
    '<h3>Estación de tierra (receptor)</h3>' + programa(
        guion(AL_EMPEZAR(),
              cmd('wifi', 'crea punto de acceso wifi', s('CAN1'), 'con contraseña', s('mision2027')),
              cmd('wifi', 'establece grupo wifi a', n(1), '(0-255)'),
              por_siempre(
                  c_blk('ctl', ['si', bool_('wifi', '¿mensaje wifi recibido?')], [
                      c_blk('ctl', ['si', bool_('op', rep('wifi', 'último texto recibido por wifi'), '=', s('T'))],
                            [asigna('temperatura', rep('wifi', 'último número recibido por wifi'))]),
                      c_blk('ctl', ['si', bool_('op', rep('wifi', 'último texto recibido por wifi'), '=', s('A'))],
                            [asigna('altura', rep('wifi', 'último número recibido por wifi'))]),
                  ]))),
        guion(AL_EMPEZAR(),
              por_siempre(cmd('out', 'añade al gráfico', v('temperatura'), v('altura')), espera(1000))),
        libs=['WiFi Radio']),
    'ciencia': '<p>Las sondas espaciales envían telemetría igual: cada dato con su etiqueta. Así, aunque se pierda algún mensaje por el camino, los demás siguen teniendo sentido.</p>',
    'retos': ['Envía también la presión en hPa con la etiqueta «P».',
              'Combina este programa con la caja negra: el CanSat envía <b>y</b> guarda. Lo tienes en <a href="../cansat/programa-final.html">El programa final</a>.'],
})

for p in P:
    p['practica'] = True

SECCION = {
    'id': 'programas', 'num': '04', 'titulo': 'Primeros programas', 'corto': 'Programas', 'numerada': True,
    'desc': '12 programas guiados con MicroBlocks: de la cuenta atrás a la telemetría en directo.',
    'intro': f'<p>Doce retos de menos a más. Cada uno tiene un objetivo, los pasos, pistas, una solución en bloques y retos extra. Al terminar uno, márcalo como hecho. Llevas <b data-progreso="{len(P)}">0 de {len(P)}</b>.</p>'
             '<div class="caja prof"><h3>Ruta recomendada</h3><p>1 a 5: solo con la placa (sin cables). 6 y 7: experimentos con sensores de la placa. 8 y 9: sensores externos. 10 a 12: lo que necesita el CanSat para volar.</p></div>',
    'paginas': P,
}


# Soluciones en texto de MicroBlocks: bloques, imagen arrastrable, .ubp y «Abrir en MicroBlocks» ---------
def _aplica_soluciones():
    from mb_retos import SOLUCIONES
    from mb_panel import panel
    for p in P:
        partes = SOLUCIONES.get(p['slug'])
        if not partes:
            continue
        p['solucion'] = ''.join((f'<h3>{sub}</h3>' if sub else '') + panel(nombre, src, desc)
                                for sub, nombre, src, desc in partes)


_aplica_soluciones()


# Simuladores de los primeros retos -------------------------------------------------------------------
def _aplica_simuladores():
    from simuladores import SIMS, SCRIPT
    for p in P:
        if p['slug'] in SIMS:
            p['sim'] = SIMS[p['slug']] + SCRIPT


_aplica_simuladores()
