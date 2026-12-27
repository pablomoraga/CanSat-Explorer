from bloques import chip

from ilustraciones import fig_placa, fig_shield, fig_conexiones, fig_dht22, fig_bmp280, fig_bateria


from miniaturas import mini as _mini  # noqa: E402

_CATS = [
    ('azul', 'Electrónica del CanSat', 'El satélite: la placa va siempre metida en la shield.', [
        ('placa', 'Placa ESP32 micro:STEAMakers', '1', 'El cerebro: lee los sensores, guarda y envía los datos. Lleva ya sensor de temperatura y humedad, acelerómetro, luz, pantalla y WiFi.'),
        ('shield', 'Keyestudio Sensor Shield V2 (para micro:bit)', '1', 'Convierte cada pin en G-V-S para conectar sin soldar. Mide 65 × 58 mm: la lata debe dejarle sitio. Puentes V1 y V2 en 3,3 V.'),
        ('dht22', 'Sensor DHT22 (AM2302) en módulo de 3 patas', '1', 'Temperatura y humedad del aire exterior, lejos del calor del chip. Va al pin 1.'),
        ('bmp280', 'Módulo BMP280 (o BME280) de 3,3 V', '1', 'Presión y, a partir de ella, la altura. Va al conector IIC.'),
        ('cables', 'Cables dupont hembra-hembra de 10-20 cm', '8', '3 para el DHT22 y 4 para el BMP280, más uno de repuesto.'),
        ('bateria', 'Batería USB pequeña con pulsador + cable corto', '1', '2000-2600 mAh. Mejor si no se apaga sola con poco consumo.'),
    ]),
    ('morado', 'Estación de tierra', 'Recibe los datos por WiFi, los muestra y los dibuja.', [
        ('placa', 'Segunda placa micro:STEAMakers', '1', 'Crea el punto de acceso WiFi y recibe los mensajes del CanSat.'),
        ('oled', 'Pantalla OLED 0,96" 128 × 64, I2C (SSD1306)', '1', 'Muestra los últimos datos aunque no haya ordenador. 4 cables al conector IIC.'),
        ('ordenador', 'Ordenador con Chrome o Edge', '1', 'MicroBlocks para ver la gráfica y el panel web de la misión.'),
        ('usb', 'Cables USB de datos', '2', 'Algunos cables solo cargan: comprueba que MicroBlocks reconoce la placa.'),
    ]),
    ('naranja', 'La lata: diseño (2 h del curso)', 'Elige una opción: impresa en 3D o reutilizada.', [
        ('impresora', 'Impresora 3D y filamento PLA', '1 por centro', 'Para los modelos de Pablo Moraga o una lata diseñada con layerling.'),
        ('lata', 'O bien: bote cilíndrico (plástico, cartón o lata)', '1', 'Hasta 66 mm de diámetro y 115 mm de alto, como en el concurso.'),
        ('eva', 'Goma EVA, velcro y bridas', '—', 'Para sujetar placa, shield, sensores y batería por dentro.'),
        ('bascula', 'Báscula de cocina', '1 por clase', 'El CanSat completo no debe pasar de 350 g.'),
    ]),
    ('rosa', 'El paracaídas: costura (2 h del curso)', 'Un paracaídas hemisférico de gajos cosidos a mano.', [
        ('tela', 'Tela ligera (ripstop de nailon) o bolsa resistente', '50 × 50 cm', 'Ligera y que no deje pasar el aire.'),
        ('hilo', 'Hilo resistente, agujas, alfileres y tijeras', '—', 'Para coser los gajos y los cordones.'),
        ('hilo', 'Cordón fino de nailon', '6 m', '8-12 cordones de unos 50 cm.'),
        ('tela', 'Plantilla de gajos impresa', '1', 'Se calcula con el tamaño que da la calculadora del paracaídas.'),
    ]),
    ('verde', 'Para medir y probar', 'Para el método científico y las pruebas de caída.', [
        ('metro', 'Cinta métrica', '1', 'Medir la altura de lanzamiento y la cúpula.'),
        ('crono', 'Cronómetro (o el del móvil)', '1', 'Medir el tiempo de caída y comparar con los datos.'),
        ('cojin', 'Cojín o caja con papel arrugado', '1', 'Para las pruebas de caída en clase.'),
    ]),
]


def _tabla(color, titulo, sub, filas):
    cuerpo = ''.join(f'<tr><td class="lm-img">{_mini(k)}</td><td><b>{nombre}</b></td><td class="lm-n">{n}</td><td>{nota}</td></tr>'
                     for k, nombre, n, nota in filas)
    return (f'<section class="lm lm-{color}"><header><h3>{titulo}</h3><p>{sub}</p></header>'
            f'<div class="tabla"><table><thead><tr><th></th><th>Material</th><th>Cantidad</th><th>Para qué</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div></section>')


LISTA_HTML = ('<p>Material por <b>equipo</b> de 4 o 5 alumnos. Los colores separan cada parte del proyecto; '
              'la impresora, la báscula y la estación de tierra pueden compartirse entre toda la clase.</p>'
              + '<p class="lm-ley">' + ''.join(f'<span class="lm-chip lm-{c}">{t}</span>' for c, t, _, _ in _CATS) + '</p>'
              + ''.join(_tabla(*c) for c in _CATS))


PAGINAS = [
    {
        'slug': 'placa',
        'titulo': 'La placa ESP32 micro:STEAMakers',
        'desc': 'El cerebro del CanSat: qué sensores trae y cómo se llaman sus pines.',
        'html': f'''
<p>La <b>ESP32 micro:STEAMakers</b> es un ordenador diminuto con el tamaño de una tarjeta. Por fuera se parece a una micro:bit, pero por dentro lleva un chip <b>ESP32</b> con <b>WiFi</b> y <b>Bluetooth</b>, y muchos sensores ya incluidos.</p>
<figure>{fig_placa()}<figcaption>La placa por delante y por detrás. Dibujo hecho a partir de la documentación de la placa.</figcaption></figure>
<h2>Lo que trae de serie</h2>
<div class="tabla"><table>
<tr><th>Componente</th><th>Para qué sirve en el CanSat</th><th>Bloque en MicroBlocks</th></tr>
<tr><td>Temperatura y humedad (AHT20)</td><td>Medir el aire… aunque se calienta con la placa (lo comprobarás)</td><td>{chip("ms", "ms temperatura ºC")} {chip("ms", "ms humedad %")}</td></tr>
<tr><td>Acelerómetro y giroscopio (MPU6050)</td><td>Detectar la caída, el golpe del aterrizaje y los giros</td><td>{chip("ms", "ms aceleración z m/s²")}</td></tr>
<tr><td>Sensor de luz</td><td>¿Hay sol o sombra? ¿Se ha abierto la lata?</td><td>{chip("ms", "ms luz")}</td></tr>
<tr><td>Micrófono</td><td>Medir el ruido</td><td>{chip("ms", "ms sonido")}</td></tr>
<tr><td>Pantalla de 25 LED de colores</td><td>Mostrar mensajes y avisos</td><td>{chip("led", "anima el texto")}</td></tr>
<tr><td>Zumbador</td><td>Pitar para encontrar el CanSat tras aterrizar</td><td>{chip("snd", "toca la nota … en la octava … durante … ms")}</td></tr>
<tr><td>Botones A y B</td><td>Empezar y parar la grabación</td><td>{chip("in", "cuando se pulse el botón A")}</td></tr>
<tr><td>WiFi</td><td>Enviar los datos a la estación de tierra</td><td>{chip("wifi", "envía par … = … por wifi")}</td></tr>
</table></div>
<h2>Los pines del conector de borde</h2>
<p>La tira dorada de abajo tiene los <b>pines</b>: por ahí se conectan sensores externos. En MicroBlocks se llaman con los mismos números que en una micro:bit (P0, P1, P2…), así que encaja en la shield.</p>
<div class="tabla"><table class="pin-t">
<tr><th>Pin</th><th>Uso en CanSat Explorer</th></tr>
<tr><td>P1</td><td><span class="tag verde">DHT22</span> Señal del sensor de temperatura y humedad</td></tr>
<tr><td>P2</td><td><span class="tag">libre</span> Para la misión secundaria</td></tr>
<tr><td>P19 · P20</td><td><span class="tag azul">I2C</span> SCL y SDA: aquí van el BMP280 y los sensores de la placa</td></tr>
<tr><td>P5 · P11</td><td><span class="tag rojo">ocupados</span> Son los botones A y B</td></tr>
<tr><td>P0</td><td><span class="tag rojo">mejor no</span> Si tiene un sensor conectado al encender, la placa puede no arrancar</td></tr>
<tr><td>3V · GND</td><td>Alimentación de los sensores (3,3 voltios y tierra)</td></tr>
</table></div>
<div class="caja ciencia"><h3>¿Por qué no usamos P0?</h3><p>Ese pin está unido a una patita especial del chip ESP32 que decide cómo arranca. Si un sensor la tiene «encendida» justo al conectar la batería, la placa se lía y no arranca. Por eso usamos P1 para el DHT22.</p></div>
<p class="hint">Fuente de los datos de pines: el código abierto del firmware de MicroBlocks para esta placa y la <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">documentación de la ESP32 micro:STEAMakers</a> de Federico Coca.</p>
'''
    },
    {
        'slug': 'shield',
        'titulo': 'La shield de sensores',
        'desc': 'La placa de expansión Keyestudio V2: conectar sensores sin soldar.',
        'html': f'''
<p>Una <b>shield</b> («escudo») es una placa que se pone debajo de la principal para que sea más fácil conectar cosas. Usamos la <b>Keyestudio Sensor Shield V2</b> para micro:bit: la placa micro:STEAMakers entra en su ranura y cada pin queda en una fila de tres patitas.</p>
<figure>{fig_shield()}<figcaption>La Keyestudio Sensor Shield V2 y sus partes.</figcaption></figure>
<h2>Las tres patitas de cada pin: G, V, S</h2>
<div class="tabla"><table>
<tr><th>Letra</th><th>Significa</th><th>Color de cable habitual</th></tr>
<tr><td><b>G</b></td><td>GND, «tierra» o negativo (−)</td><td>negro o marrón</td></tr>
<tr><td><b>V</b></td><td>Voltaje, positivo (+)</td><td>rojo</td></tr>
<tr><td><b>S</b></td><td>Señal: por aquí viajan los datos</td><td>amarillo, naranja o blanco</td></tr>
</table></div>
<h2>Así se conecta todo</h2>
<figure>{fig_conexiones()}<figcaption>El DHT22 va a la fila del pin 1 y el BMP280 al conector IIC.</figcaption></figure>
<h2>Antes de empezar</h2>
<ol>
<li>Busca abajo a la derecha los dos <b>puentes verdes</b>, marcados <b>V1</b> y <b>V2</b>. Eligen el voltaje de las filas rojas: V1 para los pines 0-9 y V2 para los pines 10-20 y el conector IIC. Pon los dos en el lado <b>3V3</b>.</li>
<li>Mete la placa en la ranura sin forzar, con la pantalla de luces hacia fuera, como indica el dibujo de la shield.</li>
<li>Conecta los sensores con la placa <b>apagada</b>.</li>
<li>Alimenta por el USB de la placa (para programar) o por la entrada de la shield (cuando vuele).</li>
</ol>
<div class="caja aviso"><h3>Ojo con el tamaño</h3><p>La shield mide unos 6,5 × 5,8 cm y pesa unos 31 g. Dentro de una lata de refresco va muy justa. Para Primaria recomendamos un bote algo más ancho (de 8 a 9 cm) o, si queréis ir a la lata estándar, conectar el BMP280 al conector I2C de la propia placa y dejar la shield para las prácticas en clase.</p></div>
'''
    },
    {
        'slug': 'dht22',
        'titulo': 'Sensor DHT22',
        'desc': 'Temperatura y humedad del aire. Se conecta al pin P1.',
        'html': f'''
<p>El <b>DHT22</b> es una cajita blanca con rejilla. Dentro tiene un termómetro y un medidor de humedad. Le pregunta al aire cada 2 segundos y responde con números enteros: grados centígrados (°C) y tanto por ciento de humedad (%).</p>
<h2>Conexión</h2>
<div class="tabla"><table>
<tr><th>Pata del DHT22</th><th>Va a la shield, fila P1</th></tr>
<tr><td>+ (o VCC)</td><td>V</td></tr>
<tr><td>− (o GND)</td><td>G</td></tr>
<tr><td>OUT (o DATA, S)</td><td>S</td></tr>
</table></div>
<figure>{fig_dht22()}<figcaption>El módulo DHT22 y adónde va cada pata en la fila 1 de la shield.</figcaption></figure>
<p class="hint">Usamos el DHT22 en módulo de 3 patas, que ya lleva la resistencia que necesita. Si tienes el sensor suelto de 4 patas, necesitarás una resistencia de 10 kΩ entre + y la señal.</p>
<h2>En MicroBlocks</h2>
<p>Añade la biblioteca <span class="lib">Temperature Humidity (DHT11, DHT22)</span> (carpeta <i>Sensing</i>). Aparecerán estos bloques:</p>
<p>{chip("sen", "temperatura (ºC) del DHT22 en pin 1")} {chip("sen", "humedad del DHT22 en pin 1")}</p>
<p>Haz clic sobre uno de ellos: aparecerá un globo con el valor. Lo practicarás en el programa <a href="../programas/sensor-dht22.html">El sensor DHT22</a>.</p>
<div class="caja ciencia"><h3>¿Por qué un sensor fuera de la placa?</h3><p>El chip de la placa se calienta al trabajar (¡y más con el WiFi encendido!). El sensor de temperatura de la placa nota ese calor. El DHT22, separado con sus cables y cerca de un agujero de la lata, mide mejor el aire de fuera.</p></div>
'''
    },
    {
        'slug': 'bmp280',
        'titulo': 'Sensor BMP280',
        'desc': 'Presión del aire y altura. Se conecta por I2C con cuatro cables.',
        'html': f'''
<p>El <b>BMP280</b> es un sensor muy pequeño que mide la <b>presión del aire</b> (y también la temperatura). Es el instrumento clave de la misión: con la presión sabremos <b>a qué altura</b> está el CanSat.</p>
<h2>¿Qué es la presión del aire?</h2>
<p>Encima de nosotros hay muchos kilómetros de aire, y ese aire pesa. La presión es lo que «aprieta» ese aire. Cuanto más alto subes, menos aire tienes encima y <b>menos presión</b> hay. Cerca del suelo, si subes unos 8 metros, la presión baja aproximadamente 1 hectopascal (hPa).</p>
<div class="calc" data-calc="altura"><label>Presión abajo (hPa)<input name="p0" type="number" value="1013" step="0.1"></label><label>Presión arriba (hPa)<input name="p" type="number" value="1011" step="0.1"></label><label>Altura aproximada<output></output></label></div>
<h2>Conexión I2C</h2>
<p>I2C es un «idioma» que permite que varios sensores compartan los mismos dos cables de datos. Necesita cuatro cables:</p>
<div class="tabla"><table>
<tr><th>Pata del BMP280</th><th>Conector IIC de la shield</th><th>O conector I2C de la placa</th></tr>
<tr><td>VCC (o VIN)</td><td>V2 (con el puente V2 en 3V3)</td><td>3V3</td></tr>
<tr><td>GND</td><td>G</td><td>GND</td></tr>
<tr><td>SCL</td><td>19</td><td>SCL</td></tr>
<tr><td>SDA</td><td>20</td><td>SDA</td></tr>
</table></div>
<figure>{fig_bmp280()}<figcaption>El módulo BMP280. Las patas CSB y SDO no se conectan.</figcaption></figure>
<p class="hint">Si tu módulo no indica que admite 5 V, conéctalo siempre a 3,3 V.</p>
<h2>En MicroBlocks</h2>
<p>Añade la biblioteca <span class="lib">Barometric Pressure (BMX280)</span> (carpeta <i>Sensing</i>). Los bloques que usaremos:</p>
<ul>
<li>{chip("sen", "bmp280 conectado")}: comprueba que el sensor responde.</li>
<li>{chip("sen", "presión del bmx280")}: presión en pascales (Pa). Divide entre 100 para tener hPa.</li>
<li>{chip("sen", "bmx280 establecer altitud de referencia 0 metros")}: dice «aquí es el suelo».</li>
<li>{chip("sen", "bmx280 altitud (cm)")}: cuántos centímetros has subido desde el suelo.</li>
<li>{chip("sen", "temperatura del bmx280")}: temperatura en centésimas de grado (2350 = 23,50 °C).</li>
</ul>
<p class="hint">Hay módulos con el sensor BME280, casi iguales, que además miden la humedad. La misma biblioteca sirve para los dos.</p>
'''
    },
    {
        'slug': 'energia',
        'titulo': 'Energía: la batería',
        'desc': 'Cómo alimentar el CanSat en vuelo y cuánto dura la batería.',
        'html': f'''
<p>Mientras programas, la placa recibe energía por el cable USB del ordenador. Pero el CanSat vuela solo: necesita su propia <b>batería</b>.</p>
<h2>La opción más sencilla: una batería USB pequeña</h2>
<figure>{fig_bateria()}</figure>
<p>Una batería externa (power bank) de las de cargar el móvil, pequeña y ligera, se conecta al USB de la placa con un cable corto. Es segura, se recarga y no necesita cables especiales.</p>
<ul>
<li>Busca una de <b>2000 a 2600 mAh</b>: suelen pesar entre 50 y 70 g.</li>
<li>Algunas se apagan solas si el aparato gasta poco. Pruébala 20 minutos antes del lanzamiento.</li>
<li>Sujétala bien dentro de la lata (con velcro o goma EVA) para que no golpee la placa al aterrizar.</li>
</ul>
<h2>¿Cuánto durará?</h2>
<p>La capacidad de la batería se mide en <b>miliamperios hora (mAh)</b>. Si la placa gasta unos 150 mA con el WiFi encendido, una batería de 2000 mAh duraría 2000 ÷ 150 ≈ 13 horas. En la práctica dura algo menos, porque la batería pierde energía al convertir el voltaje.</p>
<div class="calc" data-calc="pila"><label>Batería (mAh)<input name="mah" type="number" value="2000"></label><label>Consumo (mA)<input name="ma" type="number" value="150"></label><label>Duración teórica<output></output></label></div>
<div class="caja ciencia"><h3>Reto para 6.º</h3><p>La placa trae un medidor de consumo. Con el bloque <b>ms energía mA</b> puedes medir cuánto gasta de verdad tu CanSat con todos los sensores y el WiFi funcionando, y calcular cuánto aguantará tu batería.</p></div>
'''
    },
    {
        'slug': 'lista-de-material',
        'titulo': 'Lista de material',
        'desc': 'Todo lo que necesita cada equipo, con alternativas.',
        'html': LISTA_HTML
    },
]

SECCION = {
    'id': 'material', 'num': '02', 'titulo': 'El material', 'corto': 'Material',
    'desc': 'La placa ESP32 micro:STEAMakers, la shield, los sensores DHT22 y BMP280, la batería y la lista de la compra.',
    'intro': '<p>Conoce las piezas de tu satélite: el cerebro (la placa), la shield para conectar sin soldar, los dos sensores externos y la batería.</p>',
    'paginas': PAGINAS,
}
