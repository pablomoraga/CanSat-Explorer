# -*- coding: utf-8 -*-
"""Páginas nuevas en los dos idiomas: tarjeta microSD, GPS, LoRa, conexionado completo y fuentes y créditos.
También la tabla completa de pines de la placa (se usa en «La placa ESP32 micro:STEAMakers»)."""
from html import escape

from idioma import t
from ilustraciones import fig_gps, fig_lora, fig_final, fig_microsd, _conex
from mb_nuevos import GPS_PRUEBA, ESPNOW_CANSAT, ESPNOW_TIERRA, ALCANCE_CANSAT, ALCANCE_TIERRA
from mb_panel import panel


def _a(url, texto):
    return f'<a href="{url}" target="_blank" rel="noopener">{texto}</a>'


FGCOCA = 'https://fgcoca.github.io/ESP32-micro-STEAMakers/'
DEMO = 'https://democratizandocansat.es/'
KS0319 = 'https://wiki.keyestudio.com/KS0319_keyestudio_GPS_Module'
HORTAL = 'https://docs.google.com/document/d/1YEZ7V9meLFI_SfYUvdkzkKsGVES1p6X0XZu9k7tKn24/edit?usp=sharing'
MB_SRC = 'https://codeberg.org/MicroBlocks/smallvm'


def _fig_parte(parte, aria):
    return f'<svg viewBox="0 0 1000 700" role="img" aria-label="{aria}">' + _conex('c' + parte[0] + '-', (parte,)) + '</svg>'


# ---------------------------------------------------------------- tabla de pines
def _fila(pin, gpio, tag, cls, uso):
    return f'<tr><td><b>{pin}</b></td><td><code>{gpio}</code></td><td><span class="tag {cls}">{tag}</span> {uso}</td></tr>'


LIBRE, OCUP, OJO = t('libre', 'free'), t('ocupado', 'in use'), t('mejor no', 'avoid')
TABLA_PINES = (
    f'<div class="tabla"><table class="pin-t"><tr><th>{t("Pin", "Pin")}</th><th>GPIO</th><th>{t("Uso en CanSat Explorer", "Use in CanSat Explorer")}</th></tr>'
    + _fila('P0', '12', OJO, 'rojo', t('Patita de arranque del ESP32: con un sensor conectado, la placa puede no arrancar.', 'ESP32 boot pin: with a sensor on it, the board may not start.'))
    + _fila('P1', '14', 'DHT22', 'verde', t('Señal del sensor de temperatura y humedad.', 'Signal of the temperature and humidity sensor.'))
    + _fila('P2', '32', LIBRE, '', t('Entrada analógica: para la misión secundaria.', 'Analogue input: for the secondary mission.'))
    + _fila('P3', '13', OCUP, 'rojo', t('Pantalla de 25 LED de la placa.', 'The board’s 25-LED display.'))
    + _fila('P4', '27', OCUP, 'rojo', t('Zona táctil de la placa.', 'The board’s touch area.'))
    + _fila('P5', '0', OCUP, 'rojo', t('Botón A.', 'Button A.'))
    + _fila('P6', '2', OJO, 'rojo', t('Otra patita de arranque.', 'Another boot pin.'))
    + _fila('P7', '25', LIBRE, '', t('Libre.', 'Free.'))
    + _fila('P8', '4', LIBRE, '', t('Libre (en MicroPython el GPS usa aquí su salida, sin cable).', 'Free (in MicroPython the GPS uses its output here, with no wire).'))
    + _fila('P9', '16', 'GPS', 'verde', t('Entrada del puerto serie de MicroBlocks: aquí va el TXD del GPS.', 'MicroBlocks serial input: the GPS TXD goes here.'))
    + _fila('P10', '26', LIBRE, '', t('Libre (RST del módulo LoRa, si lo ponéis).', 'Free (LoRa module RST, if you add one).'))
    + _fila('P11', '17', OCUP, 'rojo', t('Botón B. También es la salida del puerto serie: con el GPS en marcha, no uséis el botón B.', 'Button B. It is also the serial output: while the GPS is running, do not use button B.'))
    + _fila('P12', '15', LIBRE, '', t('Libre (NSS del módulo LoRa, si lo ponéis).', 'Free (LoRa module NSS, if you add one).'))
    + _fila('P13 · P14 · P15 · P16', '18 · 19 · 23 · 5', 'microSD', 'azul', t('Bus SPI de la ranura microSD (SCK, MISO, MOSI, CS). El conector SPI de la shield es este mismo bus.', 'SPI bus of the microSD slot (SCK, MISO, MOSI, CS). The shield’s SPI header is this same bus.'))
    + _fila('P19 · P20', '22 · 21', 'I2C', 'azul', t('SCL y SDA: BMP280, OLED y los sensores de la placa.', 'SCL and SDA: BMP280, OLED and the board’s sensors.'))
    + _fila('3V · GND', '—', '', '', t('Alimentación de los sensores (3,3 voltios y tierra).', 'Sensor power (3.3 volts and ground).'))
    + '</table></div>'
    + '<p class="hint">' + t('Sin pin en el conector, dentro de la placa: zumbador (GPIO 33), micrófono (35), sensor de luz (39) y medidor de energía (36). Los GPIO 34 a 39 solo sirven como entrada.',
                             'With no pin on the connector, inside the board: buzzer (GPIO 33), microphone (35), light sensor (39) and energy meter (36). GPIO 34 to 39 are input only.')
    + ' ' + t('Fuentes', 'Sources') + ': ' + _a(FGCOCA, t('documentación de la ESP32 micro:STEAMakers de Federico Coca', 'ESP32 micro:STEAMakers documentation by Federico Coca'))
    + t(' y el ', ' and the ') + _a(MB_SRC, t('código del firmware de MicroBlocks', 'MicroBlocks firmware source code')) + '.</p>')

RESUMEN_LIBRES = t(
    '<div class="caja ciencia"><h3>¿Cuántos pines quedan libres?</h3><p>Con el DHT22 (P1), el BMP280 (I2C), el GPS (P9) y la microSD (P13-P16) quedan <b>cinco pines libres</b>: P2, P7, P8, P10 y P12 (P2 es el único analógico). Alcanzan para una misión secundaria o para un módulo LoRa.</p></div>',
    '<div class="caja ciencia"><h3>How many pins are still free?</h3><p>With the DHT22 (P1), the BMP280 (I2C), the GPS (P9) and the microSD (P13-P16) there are still <b>five free pins</b>: P2, P7, P8, P10 and P12 (P2 is the only analogue one). Enough for a secondary mission or a LoRa module.</p></div>')

# ---------------------------------------------------------------- microSD
MP_SD = t('''from cansat import *

carpeta = sd_monta()              # '/sd' si hay tarjeta; '' si no (memoria de la placa)
archivo = nuevo_archivo(carpeta)  # /sd/vuelo1.csv, /sd/vuelo2.csv…
with open(archivo, 'w') as f:
    f.write('t,temp,pres,alt\\n')
    f.write('0,21,94748,0\\n')
    f.flush()                     # se escribe ya en la tarjeta
print('Guardado en', archivo)''', '''from cansat import *

carpeta = sd_monta()              # '/sd' if there is a card; '' if not (board memory)
archivo = nuevo_archivo(carpeta)  # /sd/vuelo1.csv, /sd/vuelo2.csv…
with open(archivo, 'w') as f:
    f.write('t,temp,pres,alt\\n')
    f.write('0,21,94748,0\\n')
    f.flush()                     # written to the card right now
print('Saved to', archivo)''')

MICROSD = {
    'slug': 'microsd',
    'titulo': t('La tarjeta microSD', 'The microSD card'),
    'desc': t('Una segunda caja negra en la ranura de la placa: cuándo se puede usar y cómo.', 'A second black box in the board’s slot: when it can be used and how.'),
    'html': f'''
<p>{t('Por detrás, la micro:STEAMakers tiene una <b>ranura para tarjetas microSD</b>, como la de un móvil. En una tarjeta caben años de datos y se puede leer directamente en el ordenador con un lector. Es la caja negra «de verdad» de los satélites: los datos viajan en una memoria que se puede sacar.',
             'On the back, the micro:STEAMakers has a <b>microSD card slot</b>, like the one in a phone. A card holds years of data and can be read straight on a computer with a card reader. It is the “real” black box of satellites: the data travel on a memory you can take out.')}</p>
<figure>{fig_microsd()}<figcaption>{t('La tarjeta entra con los contactos dorados mirando a la placa. Ponla siempre con la placa apagada.', 'The card goes in with the gold contacts facing the board. Always insert it with the board switched off.')}</figcaption></figure>

<h2>{t('¿Con qué programa se puede usar?', 'Which software can use it?')}</h2>
<div class="tabla"><table><tr><th>{t('Programa', 'Software')}</th><th>microSD</th><th>{t('Dónde guarda la caja negra', 'Where the black box is saved')}</th></tr>
<tr><td><b>MicroBlocks</b></td><td><span class="tag rojo">{t('no', 'no')}</span></td><td>{t('En la <b>memoria interna</b> de la placa (biblioteca <span class="lib">Archivos</span>). Caben muchas horas de datos y no se borra al quitar la batería. Se baja al ordenador con el menú ⚙️ → <b>bajar archivo de la placa</b>.',
                                                                                                    'In the board’s <b>internal memory</b> (<span class="lib">Files</span> library). It holds many hours of data and is not erased when the battery is removed. Download it with the ⚙️ menu → <b>download file from board</b>.')}</td></tr>
<tr><td><b>MicroPython</b></td><td><span class="tag verde">{t('sí', 'yes')}</span></td><td>{t('En la <b>microSD</b> (carpeta <code>/sd</code>). Si no hay tarjeta, en la memoria interna.', 'On the <b>microSD</b> (folder <code>/sd</code>). With no card, in the internal memory.')}</td></tr>
<tr><td>steamakersblocks · ArduinoBlocks</td><td><span class="tag verde">{t('sí', 'yes')}</span></td><td>{t('Tienen bloques de tarjeta SD. Es lo que usa ', 'They have SD card blocks. This is what ')}{_a(DEMO, 'Democratizando CanSat')}{t(' para Secundaria.', ' uses for secondary school.')}</td></tr>
</table></div>
<div class="caja aviso"><h3>{t('¿Por qué MicroBlocks no puede?', 'Why can’t MicroBlocks?')}</h3><p>{t('Hemos revisado el código del firmware de MicroBlocks: su biblioteca de archivos solo trabaja con la memoria interna del ESP32 (sistema LittleFS) y no trae controlador de tarjetas SD. Para el CanSat no es un problema: la memoria interna guarda el vuelo igual de bien. Si en el futuro MicroBlocks añade la microSD, solo habrá que cambiar el bloque de archivo.',
                                                                                          'We checked the MicroBlocks firmware source: its file library only works with the ESP32’s internal memory (LittleFS) and has no SD card driver. For the CanSat this is not a problem: the internal memory stores the flight just as well. If MicroBlocks adds microSD support in the future, only the file block will need changing.')}</p></div>

<h2>{t('Preparar la tarjeta', 'Preparing the card')}</h2>
<ol class="pasos">
<li>{t('Usa una tarjeta de <b>32 GB o menos</b> y formatéala en el ordenador como <b>FAT32</b>.', 'Use a card of <b>32 GB or less</b> and format it on the computer as <b>FAT32</b>.')}</li>
<li>{t('Métela en la ranura con la placa <b>apagada</b>.', 'Put it in the slot with the board <b>switched off</b>.')}</li>
<li>{t('La ranura usa los pines <b>P13, P14, P15 y P16</b> (bus SPI). Con tarjeta, no conectes nada más a esos pines ni al conector SPI de la shield, salvo un módulo con su propio pin de selección (como LoRa).', 'The slot uses pins <b>P13, P14, P15 and P16</b> (SPI bus). With a card in, do not connect anything else to those pins or to the shield’s SPI header, except a module with its own select pin (such as LoRa).')}</li>
<li>{t('Al terminar, apaga la placa <b>antes</b> de sacar la tarjeta. Si no, el último trozo del archivo se puede perder.', 'When finished, switch the board off <b>before</b> taking the card out. Otherwise the last part of the file may be lost.')}</li>
</ol>

<h2>{t('Guardar en la microSD con MicroPython', 'Saving to the microSD with MicroPython')}</h2>
<p>{t('El archivo <code>cansat.py</code> trae dos ayudas: <code>sd_monta()</code> prepara la tarjeta y <code>nuevo_archivo()</code> elige un nombre libre para no borrar nunca un vuelo anterior.', 'The <code>cansat.py</code> file includes two helpers: <code>sd_monta()</code> prepares the card and <code>nuevo_archivo()</code> picks a free name so a previous flight is never overwritten.')}</p>
<pre class="code"><code>{escape(MP_SD)}</code></pre>
<p>{t('La versión completa está en la solución en MicroPython de <a href="../cansat/caja-negra.html">La caja negra</a>. En la estación de tierra se hace igual: así hay <b>dos copias</b> del vuelo, una en el CanSat y otra en tierra.', 'The full version is in the MicroPython solution of <a href="../cansat/caja-negra.html">The black box</a>. The ground station does the same: so there are <b>two copies</b> of the flight, one in the CanSat and one on the ground.')}</p>
<div class="caja ciencia"><h3>{t('¿Por qué <code>f.flush()</code>?', 'Why <code>f.flush()</code>?')}</h3><p>{t('Para ir más deprisa, la placa junta lo que escribes y lo pasa a la tarjeta de vez en cuando. <code>flush</code> la obliga a escribirlo ya: si el golpe del aterrizaje desconecta la batería, no se pierde nada.', 'To go faster, the board collects what you write and passes it to the card now and then. <code>flush</code> forces it to write now: if the landing bump disconnects the battery, nothing is lost.')}</p></div>
'''
}

# ---------------------------------------------------------------- GPS
MP_GPS = t('''from cansat import *
import time

gps = GPS()                 # TXD del GPS en el pin P9
while True:
    gps.lee()
    print(gps.satelites, 'satélites ·', gps.lat, gps.lon)
    time.sleep_ms(200)''', '''from cansat import *
import time

gps = GPS()                 # GPS TXD on pin P9
while True:
    gps.lee()
    print(gps.satelites, 'satellites ·', gps.lat, gps.lon)
    time.sleep_ms(200)''')

GPS = {
    'slug': 'gps',
    'titulo': t('El GPS', 'The GPS'),
    'desc': t('Saber dónde está el CanSat con el módulo Keyestudio KS0319: conexión, programa y cómo leer la posición.', 'Knowing where the CanSat is with the Keyestudio KS0319 module: wiring, program and how to read the position.'),
    'html': f'''
<p>{t('Un <b>GPS</b> escucha las señales de los satélites de navegación que dan vueltas a la Tierra. Cada satélite envía la hora exacta; comparando lo que tardan en llegar las señales de al menos cuatro, el receptor calcula dónde está. Con él, el CanSat puede decir su <b>latitud</b> y su <b>longitud</b>.',
             'A <b>GPS</b> listens to the signals of the navigation satellites that orbit the Earth. Each satellite sends the exact time; by comparing how long the signals of at least four take to arrive, the receiver works out where it is. With it, the CanSat can tell its <b>latitude</b> and <b>longitude</b>.')}</p>

<h2>{t('El módulo Keyestudio KS0319', 'The Keyestudio KS0319 module')}</h2>
<div class="tabla"><table>
<tr><td><b>{t('Chip', 'Chip')}</b></td><td>u-blox NEO-7M</td></tr>
<tr><td><b>{t('Alimentación', 'Power')}</b></td><td>{t('3,3 a 5 V, unos 40 mA. En la shield, a 3,3 V (puentes en 3V3).', '3.3 to 5 V, about 40 mA. On the shield, at 3.3 V (jumpers on 3V3).')}</td></tr>
<tr><td><b>{t('Comunicación', 'Communication')}</b></td><td>{t('Puerto serie a 9600 baudios; envía su posición una vez por segundo en frases de texto NMEA.', 'Serial port at 9600 baud; sends its position once a second as NMEA text sentences.')}</td></tr>
<tr><td><b>{t('Antena', 'Antenna')}</b></td><td>{t('Cerámica, en la placa (la pieza cuadrada color crema). Tiene conector SMA para una antena externa.', 'Ceramic, on the board (the cream square part). It has an SMA connector for an external antenna.')}</td></tr>
<tr><td><b>{t('Precisión', 'Accuracy')}</b></td><td>{t('Unos 2,5 metros, y solo al aire libre: dentro del edificio no ve los satélites.', 'About 2.5 metres, and only outdoors: inside the building it cannot see the satellites.')}</td></tr>
<tr><td><b>{t('Patas', 'Pins')}</b></td><td>VCC · GND · TXD · RXD · PPS</td></tr>
</table></div>
<p class="hint">{t('Datos de la ', 'Data from the ')}{_a(KS0319, t('wiki de Keyestudio', 'Keyestudio wiki'))}.</p>

<h2>{t('Conexión: fila del pin 9', 'Wiring: pin 9 row')}</h2>
<figure>{fig_gps()}<figcaption>{t('Solo tres cables. El GPS habla y la placa escucha: no hace falta conectar RXD ni PPS.', 'Just three wires. The GPS talks and the board listens: there is no need to connect RXD or PPS.')}</figcaption></figure>
<div class="tabla"><table><tr><th>{t('Pata del GPS', 'GPS pin')}</th><th>{t('Shield, fila 9', 'Shield, row 9')}</th><th>{t('Cable', 'Wire')}</th></tr>
<tr><td><b>VCC</b></td><td>V</td><td>{t('rojo', 'red')}</td></tr>
<tr><td><b>GND</b></td><td>G</td><td>{t('negro', 'black')}</td></tr>
<tr><td><b>TXD</b></td><td>S</td><td>{t('amarillo', 'yellow')}</td></tr>
<tr><td>RXD · PPS</td><td>{t('sin conectar', 'not connected')}</td><td>—</td></tr></table></div>
<div class="caja aviso"><h3>{t('¿Por qué el pin 9?', 'Why pin 9?')}</h3><p>{t('En esta placa, MicroBlocks recibe el puerto serie por el <b>pin 9</b> y envía por el <b>pin 11</b>, que es también el <b>botón B</b>. Mientras el GPS esté funcionando, no uséis el botón B: usad el A.', 'On this board, MicroBlocks receives the serial port on <b>pin 9</b> and sends on <b>pin 11</b>, which is also <b>button B</b>. While the GPS is running, do not use button B: use A.')}</p></div>

<h2>{t('Qué dice el GPS', 'What the GPS says')}</h2>
<p>{t('Cada segundo envía varias líneas de texto. La que nos interesa empieza por <code>$GPGGA</code> y tiene los datos separados por comas:', 'Every second it sends several lines of text. The one we want starts with <code>$GPGGA</code> and has its data separated by commas:')}</p>
<pre class="code"><code>$GPGGA,103045.00,3711.1234,N,00335.5000,W,1,08,1.0,690.2,M,…</code></pre>
<div class="tabla"><table><tr><th>{t('Trozo', 'Item')}</th><th>{t('Ejemplo', 'Example')}</th><th>{t('Significa', 'Means')}</th></tr>
<tr><td>2</td><td>103045.00</td><td>{t('Hora (10:30:45, hora universal)', 'Time (10:30:45, universal time)')}</td></tr>
<tr><td>3 · 4</td><td>3711.1234 · N</td><td>{t('Latitud: 37 grados y 11,1234 minutos al norte', 'Latitude: 37 degrees and 11.1234 minutes north')}</td></tr>
<tr><td>5 · 6</td><td>00335.5000 · W</td><td>{t('Longitud: 3 grados y 35,5 minutos al oeste', 'Longitude: 3 degrees and 35.5 minutes west')}</td></tr>
<tr><td>8</td><td>08</td><td>{t('Satélites que ve', 'Satellites in view')}</td></tr>
</table></div>
<p>{t('Si los trozos 3 a 6 llegan vacíos, el GPS todavía no ha encontrado los satélites. <b>La primera vez puede tardar varios minutos</b>: enciéndelo al aire libre, con la antena mirando al cielo, y espera a que parpadee su luz.', 'If items 3 to 6 are empty, the GPS has not found the satellites yet. <b>The first time it may take several minutes</b>: switch it on outdoors, antenna facing the sky, and wait for its light to blink.')}</p>

<h2>{t('Programa de prueba', 'Test program')}</h2>
<p>{t('El primer guion junta las letras que llegan por el puerto serie hasta el salto de línea, busca la frase <b>GGA</b>, la parte por las comas con <b>divide</b> y guarda la latitud, la longitud y los satélites en variables. Los otros dos las enseñan.', 'The first script collects the characters arriving on the serial port up to the line break, looks for the <b>GGA</b> sentence, splits it at the commas with <b>split</b> and stores the latitude, longitude and satellites in variables. The other two show them.')}</p>
{panel('gps-prueba', GPS_PRUEBA, t('Prueba del GPS: latitud, longitud y satélites', 'GPS test: latitude, longitude and satellites'))}
<div class="caja ciencia"><h3>{t('De «3711.1234N» a grados', 'From “3711.1234N” to degrees')}</h3><p>{t('MicroBlocks no usa decimales, así que guardamos la posición tal como llega. Para ponerla en un mapa: los primeros dígitos son los grados y el resto, minutos. 37 grados + 11,1234 ÷ 60 = <b>37,1854</b>. Al sur (S) y al oeste (W) los números son negativos: 3 + 35,5 ÷ 60 = 3,5917 → <b>−3,5917</b>. ¡Buena actividad de matemáticas!', 'MicroBlocks has no decimals, so we keep the position as it arrives. To put it on a map: the first digits are degrees and the rest, minutes. 37 degrees + 11.1234 ÷ 60 = <b>37.1854</b>. South (S) and west (W) are negative: 3 + 35.5 ÷ 60 = 3.5917 → <b>−3.5917</b>. A good maths activity!')}</p></div>

<h2>{t('Con MicroPython', 'With MicroPython')}</h2>
<p>{t('La clase <code>GPS</code> de <code>cansat.py</code> hace lo mismo y ya da la posición en grados con decimales.', 'The <code>GPS</code> class in <code>cansat.py</code> does the same and already gives the position in decimal degrees.')}</p>
<pre class="code"><code>{escape(MP_GPS)}</code></pre>

<div class="caja retos"><h3>{t('¿Merece la pena en nuestro CanSat?', 'Is it worth it in our CanSat?')}</h3><p>{t('Desde una escalera o una ventana, la lata se mueve menos que el error del GPS (2,5 m): no veréis el recorrido. Sí sirve para aprender cómo funciona, para lanzamientos en un campo abierto (con cometa o con dron, siempre con permiso) y para <b>encontrar el CanSat</b> si cae lejos. En el programa final se guarda en dos columnas más: <code>lat</code> y <code>lon</code>.', 'From a staircase or a window, the can moves less than the GPS error (2.5 m): you will not see its path. It is useful for learning how it works, for launches in an open field (with a kite or a drone, always with permission) and for <b>finding the CanSat</b> if it lands far away. The final program saves it in two more columns: <code>lat</code> and <code>lon</code>.')}</p></div>
'''
}

# ---------------------------------------------------------------- LoRa
LORA = {
    'slug': 'lora',
    'titulo': t('Ampliación: radio LoRa', 'Extension: LoRa radio'),
    'desc': t('Enviar los datos a kilómetros de distancia: qué es LoRa, si cabe en la placa y cómo se conectaría.', 'Sending the data kilometres away: what LoRa is, whether it fits on the board and how it would be wired.'),
    'html': f'''
<p>{t('El WiFi llega a unas decenas de metros. Los CanSat del desafío europeo usan radios de <b>largo alcance</b> porque caen desde 1 km. La más usada en las escuelas es <b>LoRa</b> (de «long range», largo alcance): envía mensajes cortos a varios kilómetros gastando muy poca batería.',
             'WiFi reaches a few dozen metres. CanSats in the European challenge use <b>long-range</b> radios because they fall from 1 km. The one most used in schools is <b>LoRa</b> (“long range”): it sends short messages several kilometres away using very little battery.')}</p>

<h2>{t('¿Se puede poner en la micro:STEAMakers?', 'Can it go on the micro:STEAMakers?')}</h2>
<p>{t('<b>Sí</b>, con un módulo <b>SX1276 / RFM95</b> de 868 MHz conectado por el bus SPI. Quedan pines libres suficientes:', '<b>Yes</b>, with an 868 MHz <b>SX1276 / RFM95</b> module connected over the SPI bus. There are enough free pins:')}</p>
<figure>{fig_lora()}<figcaption>{t('SCK, MISO y MOSI se comparten con la microSD (es un bus: varios aparatos con un pin de selección cada uno). La selección del LoRa (NSS) va al pin 12 y el reinicio (RST) al pin 10.', 'SCK, MISO and MOSI are shared with the microSD (it is a bus: several devices, each with its own select pin). The LoRa select (NSS) goes to pin 12 and reset (RST) to pin 10.')}</figcaption></figure>
<div class="tabla"><table><tr><th>{t('Módulo LoRa', 'LoRa module')}</th><th>{t('Shield', 'Shield')}</th><th>{t('Notas', 'Notes')}</th></tr>
<tr><td>3.3V · GND</td><td>{t('Conector SPI: V2 y G', 'SPI header: V2 and G')}</td><td>{t('<b>Solo 3,3 V</b>: a 5 V se estropea.', '<b>3.3 V only</b>: 5 V damages it.')}</td></tr>
<tr><td>SCK · MISO · MOSI</td><td>{t('Conector SPI: 13, 14 y 15', 'SPI header: 13, 14 and 15')}</td><td>{t('Compartidos con la microSD.', 'Shared with the microSD.')}</td></tr>
<tr><td>NSS</td><td>{t('Fila 12, S', 'Row 12, S')}</td><td>{t('Selección del módulo.', 'Module select.')}</td></tr>
<tr><td>RST</td><td>{t('Fila 10, S', 'Row 10, S')}</td><td>{t('Reinicio.', 'Reset.')}</td></tr>
<tr><td>DIO0</td><td>{t('sin conectar', 'not connected')}</td><td>{t('Aviso de mensaje nuevo; la biblioteca puede preguntarlo al módulo. Si la vuestra lo pide, usad la fila 7.', 'New-message signal; the library can ask the module instead. If yours needs it, use row 7.')}</td></tr></table></div>
<div class="caja aviso"><h3>{t('Antes de emitir', 'Before transmitting')}</h3><ul>
<li>{t('Pon <b>siempre la antena</b> antes de encender: emitir sin antena puede romper el módulo.', '<b>Always fit the antenna</b> before switching on: transmitting without one can break the module.')}</li>
<li>{t('En Europa se usa la banda de <b>868 MHz</b> (no la de 915 MHz, que es de América). La potencia por defecto, 14 dBm, es la permitida.', 'Europe uses the <b>868 MHz</b> band (not 915 MHz, which is for the Americas). The default power, 14 dBm, is the allowed one.')}</li>
<li>{t('Cada equipo, su propia «palabra de sincronización» para no mezclarse.', 'Each team uses its own “sync word” so messages do not mix.')}</li></ul></div>

<h2>{t('Programarlo con MicroBlocks', 'Programming it with MicroBlocks')}</h2>
<p>{t('Toni Hortal ha escrito una biblioteca de MicroBlocks para el SX1276 / RFM95 y una guía en catalán: ', 'Toni Hortal has written a MicroBlocks library for the SX1276 / RFM95 and a guide in Catalan: ')}{_a(HORTAL, 'LoRa - LoRaWAN + ESP32 STEAMakers + MicroBlocks')}{t('. Trae bloques para iniciar el módulo, enviar datos, comprobar si ha llegado un mensaje, leerlo y conocer la intensidad de la señal (RSSI). Por defecto trabaja a 868 MHz, con ancho de banda de 125 kHz y factor de dispersión 7.',
                 '. It has blocks to start the module, send data, check whether a message has arrived, read it and get the signal strength (RSSI). By default it works at 868 MHz, with 125 kHz bandwidth and spreading factor 7.')}</p>
<div class="caja ciencia"><h3>{t('Pendiente de probar', 'Still to be tested')}</h3><p>{t('Esa guía usa la <b>ESP32 STEAMakers</b> (formato Arduino) con su módulo LoRa enchufable, no la micro:STEAMakers. Antes de llevarlo al aula, comprobad en la biblioteca cómo se eligen los pines NSS y RST y haced una prueba con dos placas en el patio.', 'That guide uses the <b>ESP32 STEAMakers</b> (Arduino format) with its plug-in LoRa module, not the micro:STEAMakers. Before taking it to class, check in the library how the NSS and RST pins are chosen and test it with two boards in the playground.')}</p></div>

<h2>{t('WiFi o LoRa', 'WiFi or LoRa')}</h2>
<div class="tabla"><table><tr><th></th><th>WiFi Radio</th><th>LoRa</th></tr>
<tr><td>{t('Alcance', 'Range')}</td><td>{t('decenas de metros', 'tens of metres')}</td><td>{t('kilómetros, sin obstáculos', 'kilometres, line of sight')}</td></tr>
<tr><td>{t('Material', 'Hardware')}</td><td>{t('ya viene en la placa', 'built into the board')}</td><td>{t('módulo y antena (unos 10 €)', 'module and antenna (about €10)')}</td></tr>
<tr><td>{t('Mensajes', 'Messages')}</td><td>{t('cortos y rápidos', 'short and fast')}</td><td>{t('muy cortos (pocas decenas de letras)', 'very short (a few dozen characters)')}</td></tr>
<tr><td>{t('Dificultad', 'Difficulty')}</td><td>{t('Primaria', 'Primary')}</td><td>{t('club de robótica, Secundaria', 'robotics club, secondary')}</td></tr></table></div>
<p>{t('Para Primaria recomendamos el WiFi, que ya funciona sin piezas extra. LoRa es un buen paso siguiente, y es el que usa ', 'For primary school we recommend WiFi, which works with no extra parts. LoRa is a good next step, and it is what ')}{_a(DEMO + 'html/cansat-iot.html', 'CanSat IoT')}{t(' de Democratizando CanSat: el receptor publica los datos en Internet (MQTT) para verlos en un panel web.', ' by Democratizando CanSat uses: the receiver publishes the data on the Internet (MQTT) to view them on a web dashboard.')}</p>
'''
}

# ---------------------------------------------------------------- conexionado completo
CONEXIONADO = {
    'slug': 'conexionado',
    'titulo': t('El conexionado, paso a paso', 'The wiring, step by step'),
    'desc': t('Cada pieza que se añade, con su dibujo, y el montaje final del CanSat Explorer.', 'Each part you add, with its drawing, and the final CanSat Explorer assembly.'),
    'html': f'''
<p>{t('Conectad las piezas <b>de una en una</b> y probad cada una con su programa antes de añadir la siguiente. Si algo falla, sabréis enseguida qué ha sido. Siempre con la batería y el USB <b>desconectados</b>.',
             'Connect the parts <b>one at a time</b> and test each with its program before adding the next. If something fails, you will know at once what it was. Always with the battery and USB <b>disconnected</b>.')}</p>
<h2>{t('0 · La placa en la shield', '0 · The board in the shield')}</h2>
<p>{t('Mete la placa en la ranura de la shield con la pantalla hacia fuera y pon los dos <b>puentes V1 y V2 en 3V3</b>. Así todos los sensores trabajan a 3,3 voltios, como el chip.', 'Plug the board into the shield slot with the display facing out and set both <b>jumpers V1 and V2 to 3V3</b>. That way all sensors work at 3.3 volts, like the chip.')}</p>
<h2>{t('1 · DHT22: temperatura y humedad', '1 · DHT22: temperature and humidity')}</h2>
<figure>{_fig_parte('dht', t('El DHT22 a la fila del pin 1: + a V, OUT a S y − a G', 'The DHT22 on the pin 1 row: + to V, OUT to S and − to G'))}<figcaption>{t('Fila 1: + → V, OUT → S, − → G. Pruébalo con el <a href="../placa/sensor-dht22.html">reto 8</a>.', 'Row 1: + → V, OUT → S, − → G. Test it with <a href="../placa/sensor-dht22.html">challenge 8</a>.')}</figcaption></figure>
<h2>{t('2 · BMP280: presión y altura', '2 · BMP280: pressure and altitude')}</h2>
<figure>{_fig_parte('bmp', t('El BMP280 al conector I2C: VCC a V2, GND a G, SCL a 19 y SDA a 20', 'The BMP280 on the I2C header: VCC to V2, GND to G, SCL to 19 and SDA to 20'))}<figcaption>{t('Conector IIC: VCC → V2, GND → G, SCL → 19, SDA → 20. Pruébalo con el <a href="../placa/barometro.html">reto 9</a>.', 'IIC header: VCC → V2, GND → G, SCL → 19, SDA → 20. Test it with <a href="../placa/barometro.html">challenge 9</a>.')}</figcaption></figure>
<h2>{t('3 · GPS (opcional)', '3 · GPS (optional)')}</h2>
<figure>{_fig_parte('gps', t('El GPS a la fila del pin 9: VCC a V, GND a G y TXD a S', 'The GPS on the pin 9 row: VCC to V, GND to G and TXD to S'))}<figcaption>{t('Fila 9: VCC → V, GND → G, TXD → S. Pruébalo con el programa de <a href="../placa/gps.html">El GPS</a>.', 'Row 9: VCC → V, GND → G, TXD → S. Test it with the program in <a href="../placa/gps.html">The GPS</a>.')}</figcaption></figure>
<h2>{t('4 · microSD (opcional, con MicroPython)', '4 · microSD (optional, with MicroPython)')}</h2>
<p>{t('No lleva cables: va en la ranura de atrás de la placa y ocupa los pines 13 a 16. Lo explicamos en <a href="../placa/microsd.html">La tarjeta microSD</a>.', 'It needs no wires: it goes in the slot on the back of the board and uses pins 13 to 16. See <a href="../placa/microsd.html">The microSD card</a>.')}</p>
<h2>{t('5 · El montaje final', '5 · The final assembly')}</h2>
<figure>{fig_final()}<figcaption>{t('El CanSat Explorer completo: DHT22, BMP280 y GPS. Falta solo la batería, que se enchufa al final al micro USB de la shield.', 'The complete CanSat Explorer: DHT22, BMP280 and GPS. Only the battery is missing; it plugs into the shield’s micro USB at the end.')}</figcaption></figure>
<div class="tabla"><table><tr><th>{t('Pieza', 'Part')}</th><th>{t('Dónde', 'Where')}</th><th>{t('Pines de la placa', 'Board pins')}</th></tr>
<tr><td>DHT22</td><td>{t('Fila 1 (G · V · S)', 'Row 1 (G · V · S)')}</td><td>P1</td></tr>
<tr><td>BMP280</td><td>{t('Conector IIC', 'IIC header')}</td><td>P19 (SCL) · P20 (SDA)</td></tr>
<tr><td>GPS</td><td>{t('Fila 9 (G · V · S)', 'Row 9 (G · V · S)')}</td><td>P9</td></tr>
<tr><td>microSD</td><td>{t('Ranura de la placa', 'Board slot')}</td><td>P13 · P14 · P15 · P16</td></tr>
<tr><td>{t('Batería', 'Battery')}</td><td>{t('Micro USB de la shield', 'Shield micro USB')}</td><td>—</td></tr>
<tr><td>{t('Libres', 'Free')}</td><td colspan="2">P2 · P7 · P8 · P10 · P12</td></tr></table></div>
<div class="caja aviso"><h3>{t('Antes de enchufar la batería', 'Before plugging in the battery')}</h3><ol>
<li>{t('Puentes V1 y V2 en 3V3.', 'Jumpers V1 and V2 on 3V3.')}</li>
<li>{t('Ningún cable rojo (V) toca un pin negro (G).', 'No red wire (V) touches a black pin (G).')}</li>
<li>{t('Las patas de los módulos no se tocan entre sí.', 'Module pins do not touch each other.')}</li>
<li>{t('Tira suavemente de cada cable: ninguno se suelta.', 'Pull each wire gently: none comes loose.')}</li>
<li>{t('Al encender, si algo se calienta o huele raro, desconecta enseguida.', 'When switching on, if anything gets hot or smells odd, disconnect at once.')}</li></ol></div>
'''
}

# ---------------------------------------------------------------- fuentes y créditos
def _fuente(titulo, url, autor, licencia, uso):
    return (f'<tr><td>{_a(url, titulo)}</td><td>{autor}</td><td>{licencia}</td><td>{uso}</td></tr>')


FUENTES = {
    'titulo': t('Fuentes y créditos', 'Sources and credits'),
    'desc': t('Autoría, licencia y todo el material consultado o utilizado, con su autor y su licencia.', 'Authorship, licence and all the material consulted or used, with its author and licence.'),
    'html': f'''
<h2>{t('Autoría', 'Authorship')}</h2>
<p class="lead">{t('CanSat Explorer es un material del <b>Club Robótica Granada</b>.', 'CanSat Explorer is a <b>Club Robótica Granada</b> resource.')}</p>
<p>{t('Elaborado por Pablo Moraga. Los contenidos se publican con licencia ', 'Created by Pablo Moraga. The content is published under the ')}{_a(t('https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es', 'https://creativecommons.org/licenses/by-nc-nd/4.0/'), 'Creative Commons BY-NC-ND 4.0')}{t(': puedes usarlos y compartirlos citando la autoría, sin fines comerciales y sin modificarlos.', ' licence: you may use and share it with attribution, non-commercially and without modifications.')}</p>
<p>{t('Los dibujos, las animaciones, los programas y los textos son originales. Los datos técnicos (pines, especificaciones, funcionamiento de las bibliotecas) proceden de las fuentes de esta página, que se citan donde se usan.', 'The drawings, animations, programs and texts are original. The technical data (pins, specifications, how libraries work) come from the sources on this page, cited where they are used.')}</p>

<h2>{t('Fuentes utilizadas', 'Sources used')}</h2>
<div class="tabla"><table><tr><th>{t('Fuente', 'Source')}</th><th>{t('Autoría', 'Author')}</th><th>{t('Licencia', 'Licence')}</th><th>{t('Para qué la hemos usado', 'What we used it for')}</th></tr>
{_fuente(t('Desafío CanSat', 'CanSat challenge'), 'https://esero.es/desafios/cansat/', 'ESERO España · ESA', '—', t('Qué es un CanSat, misión primaria y secundaria, normas del concurso.', 'What a CanSat is, primary and secondary mission, competition rules.'))}
{_fuente('CanSat Zero', 'https://esero.es/practicas-abierto/cansat-zero/index.html', 'ESERO España (Parque de las Ciencias, Granada) · ESA', 'CC BY-SA 4.0', t('Introducción al desafío y reto del paracaídas (hexágono, seis puntos de enganche, prueba con un satélite de prueba).', 'Introduction to the challenge and the parachute task (hexagon, six attachment points, test with a dummy satellite).'))}
{_fuente('Democratizando CanSat III', DEMO, 'Pedro Ruiz Fernández · Club Robótica Granada', 'CC BY-SA 4.0', t('Progresión de sensores; datos en CSV y JSON; altitud de referencia al arrancar; periodo fijo de 1 s con «espera hasta que»; grabación en microSD en el CanSat y en tierra; GPS NEO-7M; reto CanSat IoT con LoRa y MQTT.', 'Sensor progression; CSV and JSON data; reference altitude at start-up; fixed 1 s period with “wait until”; microSD logging on the CanSat and on the ground; NEO-7M GPS; CanSat IoT challenge with LoRa and MQTT.'))}
{_fuente(t('Democratizando CanSat: software MicroBlocks', 'Democratizando CanSat: MicroBlocks software'), DEMO + 'html/software-microblocks.html', 'Pedro Ruiz Fernández', 'CC BY-SA 4.0', t('Unidades de MicroBlocks (presión en Pa, altitud en cm) y bibliotecas para el CanSat.', 'MicroBlocks units (pressure in Pa, altitude in cm) and libraries for the CanSat.'))}
{_fuente('CanSat IoT', DEMO + 'html/cansat-iot.html', 'Pedro Ruiz Fernández', 'CC BY-SA 4.0', t('Idea de ampliación: datos del vuelo en Internet con MQTT y un panel web.', 'Extension idea: flight data on the Internet with MQTT and a web dashboard.'))}
{_fuente('Democratizando Cansat', 'https://pedroruizf.github.io/democratizandoCansat/', 'Pedro Ruiz Fernández · Club Robótica Granada', 'CC BY-SA 4.0', t('Los modelos 3D de la lata, del propio autor de esta web.', 'The 3D can models, by the author of this website.'))}
{_fuente('ESP32 micro:STEAMakers', FGCOCA, 'Federico Coca', '—', t('Pines del conector de borde, ranura microSD (SPI), sensores internos, shields y guía de MicroBlocks.', 'Edge connector pins, microSD slot (SPI), internal sensors, shields and MicroBlocks guide.'))}
{_fuente(t('Manual de la ESP32 micro:STEAMakers', 'ESP32 micro:STEAMakers manual'), 'https://docs.innovadidactic.com/_media/es/manuals/manual_esp32_micro_steamakers.pdf', 'Innovadidactic', '—', t('Datos del fabricante de la placa.', 'Board manufacturer data.'))}
{_fuente('LoRa - LoRaWAN + ESP32 STEAMakers + MicroBlocks', HORTAL, 'Toni Hortal', 'CC BY-NC-SA 4.0', t('Biblioteca LoRa de MicroBlocks, sus bloques y la configuración por defecto (en catalán).', 'MicroBlocks LoRa library, its blocks and default settings (in Catalan).'))}
{_fuente('KS0319 Keyestudio GPS Module', KS0319, 'Keyestudio', '—', t('Especificaciones y patas del GPS NEO-7M.', 'NEO-7M GPS specifications and pins.'))}
{_fuente('Keyestudio Sensor Shield V2', 'https://wiki.keyestudio.com/', 'Keyestudio', '—', t('Conectores de la shield.', 'Shield headers.'))}
{_fuente('MicroBlocks', 'https://microblocks.fun/', t('Equipo de MicroBlocks (John Maloney, Bernat Romagosa y colaboradores)', 'MicroBlocks team (John Maloney, Bernat Romagosa and contributors)'), 'MPL 2.0', t('El editor, la traducción oficial de los bloques y las bibliotecas Archivos, BMX280, DHT, OLED Graphics y WiFi Radio.', 'The editor, the official block names and the Files, BMX280, DHT, OLED Graphics and WiFi Radio libraries.'))}
{_fuente(t('Código del firmware de MicroBlocks', 'MicroBlocks firmware source code'), MB_SRC, t('Equipo de MicroBlocks', 'MicroBlocks team'), 'MPL 2.0', t('Comprobar los pines del puerto serie (P9 y P11) y que no hay controlador de microSD.', 'Checking the serial port pins (P9 and P11) and that there is no microSD driver.'))}
{_fuente(t('Biblioteca micro:STEAMakers de MicroBlocks', 'micro:STEAMakers library for MicroBlocks'), MB_SRC, 'Joan Guillén', 'MPL 2.0', t('Bloques de la pantalla, los sensores y la energía de la placa.', 'Blocks for the board’s display, sensors and energy.'))}
{_fuente('MicroPython', 'https://micropython.org/', 'Damien George', 'MIT', t('Versiones opcionales de los programas; tarjeta SD, puerto serie y radio ESP-NOW (módulo espnow) del ESP32.', 'Optional program versions; ESP32 SD card, serial port and ESP-NOW radio (espnow module).'))}
{_fuente('Fraunces', 'https://fonts.google.com/specimen/Fraunces', 'Undercase Type (Phaedra Charles y Flavia Zimbardi)', 'SIL OFL 1.1', t('La letra del título del logo (Black, versión suave), convertida a trazos.', 'The lettering of the logo title (Black, soft version), converted to outlines.'))}
</table></div>

<h2>{t('Agradecimientos', 'Thanks')}</h2>
<ul>
<li>{t('A Pedro Ruiz Fernández y a todo el Club Robótica Granada, por abrir el camino del CanSat con bloques.', 'To Pedro Ruiz Fernández and the whole Club Robótica Granada, for opening the way to block-based CanSats.')}</li>
<li>{t('A Federico Coca, Toni Hortal y Joan Guillén, por documentar y compartir su trabajo con la micro:STEAMakers.', 'To Federico Coca, Toni Hortal and Joan Guillén, for documenting and sharing their work with the micro:STEAMakers.')}</li>
<li>{t('A ESERO España, por el desafío CanSat y CanSat Zero.', 'To ESERO Spain, for the CanSat challenge and CanSat Zero.')}</li>
</ul>
<h2>{t('Otros materiales del autor', 'Other resources by the author')}</h2>
<ul>
<li>{_a('https://pablomoraga.github.io/microbit-en-el-aula/', 'micro:bit en el aula')}</li>
<li>{_a('https://pablomoraga.github.io/Descifrando-CoCube/', 'Descifrando CoCube')}</li>
</ul>
'''
}

PAGINAS_PLACA = [MICROSD, GPS, LORA]
# ---------------------------------------------------------------- ESP-NOW (MicroPython)
MP_EN_CANSAT = t('''from cansat import *
from machine import Pin
import dht
import time

radio_inicia('CAN1')              # el mismo nombre en el CanSat y en su estación
sensor = dht.DHT22(Pin(PIN[1]))
bmp = BMP280()
gps = None                        # con GPS en el pin 9: gps = GPS()
carpeta = sd_monta()              # caja negra en la microSD, o en la placa si no hay tarjeta
archivo = nuevo_archivo(carpeta)

pantalla('..#.. .###. #.#.# ..#.. ..#..', VERDE)   # flecha: listo
while not boton_a():
    time.sleep_ms(20)
bmp.suelo()                       # altura 0 en el punto de lanzamiento
tono(880, 200)
inicio = time.ticks_ms()
siguiente = 0
temp = hum = ''
n = 0

with open(archivo, 'w') as f:
    f.write('t,temp,hum,pres,alt,lat,lon\\n')
    while True:
        if n % 2 == 0:            # el DHT22 necesita 2 s entre lecturas
            try:
                sensor.measure()
                temp, hum = sensor.temperature(), sensor.humidity()
            except OSError:
                pass              # si falla una lectura, seguimos con la anterior
        lat = lon = ''
        if gps:
            gps.lee()
            lat, lon = gps.lat or '', gps.lon or ''
        t = time.ticks_diff(time.ticks_ms(), inicio) // 1000
        linea = '{},{},{},{},{},{},{}'.format(t, temp, hum, bmp.presion(), bmp.altura_cm(), lat, lon)
        f.write(linea + '\\n')
        f.flush()                 # guardado ya, aunque se suelte la batería
        radio_envia(linea)        # y enviado a la estación de tierra
        cifra(n % 10, AZUL)
        n += 1
        siguiente += 1000         # una medida cada segundo exacto
        while time.ticks_diff(time.ticks_ms(), inicio) < siguiente:
            time.sleep_ms(5)
''', '''from cansat import *
from machine import Pin
import dht
import time

radio_inicia('CAN1')              # the same name on the CanSat and its ground station
sensor = dht.DHT22(Pin(PIN[1]))
bmp = BMP280()
gps = None                        # with a GPS on pin 9: gps = GPS()
folder = sd_monta()               # black box on the microSD, or on the board if there is no card
file = nuevo_archivo(folder)

pantalla('..#.. .###. #.#.# ..#.. ..#..', VERDE)   # arrow: ready
while not boton_a():
    time.sleep_ms(20)
bmp.suelo()                       # height 0 at the launch point
tono(880, 200)
start = time.ticks_ms()
next_t = 0
temp = hum = ''
n = 0

with open(file, 'w') as f:
    f.write('t,temp,hum,pres,alt,lat,lon\\n')
    while True:
        if n % 2 == 0:            # the DHT22 needs 2 s between readings
            try:
                sensor.measure()
                temp, hum = sensor.temperature(), sensor.humidity()
            except OSError:
                pass              # if a reading fails, keep the previous one
        lat = lon = ''
        if gps:
            gps.lee()
            lat, lon = gps.lat or '', gps.lon or ''
        t = time.ticks_diff(time.ticks_ms(), start) // 1000
        line = '{},{},{},{},{},{},{}'.format(t, temp, hum, bmp.presion(), bmp.altura_cm(), lat, lon)
        f.write(line + '\\n')
        f.flush()                 # saved now, even if the battery comes loose
        radio_envia(line)         # and sent to the ground station
        cifra(n % 10, AZUL)
        n += 1
        next_t += 1000            # one reading every exact second
        while time.ticks_diff(time.ticks_ms(), start) < next_t:
            time.sleep_ms(5)
''')

MP_EN_TIERRA = t('''from cansat import *
import time

radio_inicia('CAN1')
carpeta = sd_monta()
archivo = nuevo_archivo(carpeta, 'tierra')   # tierra1.csv, tierra2.csv…
print('Guardando en', archivo)
recibidos = 0

with open(archivo, 'w') as f:
    f.write('t,temp,hum,pres,alt,lat,lon\\n')
    while True:
        linea = radio_recibe(100)            # espera hasta 0,1 s a que llegue algo
        if linea:
            f.write(linea + '\\n')
            f.flush()
            recibidos += 1
            c = linea.split(',')
            # Thonny › Ver › Trazador dibuja estos números: temperatura y altura en metros
            print(c[1], int(c[4]) // 100)
            cifra(recibidos % 10, VERDE)
''', '''from cansat import *
import time

radio_inicia('CAN1')
folder = sd_monta()
file = nuevo_archivo(folder, 'tierra')      # tierra1.csv, tierra2.csv…
print('Saving to', file)
received = 0

with open(file, 'w') as f:
    f.write('t,temp,hum,pres,alt,lat,lon\\n')
    while True:
        line = radio_recibe(100)            # waits up to 0.1 s for something to arrive
        if line:
            f.write(line + '\\n')
            f.flush()
            received += 1
            c = line.split(',')
            # Thonny › View › Plotter draws these numbers: temperature and height in metres
            print(c[1], int(c[4]) // 100)
            cifra(received % 10, VERDE)
''')

MP_ALCANCE = t('''# --- CanSat: envía un número cada medio segundo ---
from cansat import *
import time

radio_inicia('CAN1')
n = 0
while True:
    radio_envia(n)
    cifra(n % 10, AZUL)
    n += 1
    time.sleep_ms(500)

# --- Estación de tierra (en la otra placa) ---
# from cansat import *
# radio_inicia('CAN1')
# primero = ultimo = None
# recibidos = 0
# while True:
#     m = radio_recibe(100)
#     if m:
#         ultimo = int(m)
#         if primero is None:
#             primero = ultimo
#         recibidos += 1
#         enviados = ultimo - primero + 1
#         perdidos = 100 - recibidos * 100 // enviados
#         s = radio_senal()                     # -40 muy buena … -90 casi nada
#         barras = max(0, min(5, (s + 95) // 10)) if s else 0
#         pantalla(''.join('#####' if 5 - f <= barras else '.....' for f in range(5)), VERDE)
#         print('señal', s, 'dBm · perdidos', perdidos, '%')
''', '''# --- CanSat: sends a number every half second ---
from cansat import *
import time

radio_inicia('CAN1')
n = 0
while True:
    radio_envia(n)
    cifra(n % 10, AZUL)
    n += 1
    time.sleep_ms(500)

# --- Ground station (on the other board) ---
# from cansat import *
# radio_inicia('CAN1')
# first = last = None
# received = 0
# while True:
#     m = radio_recibe(100)
#     if m:
#         last = int(m)
#         if first is None:
#             first = last
#         received += 1
#         sent = last - first + 1
#         lost = 100 - received * 100 // sent
#         s = radio_senal()                     # -40 very good … -90 almost nothing
#         bars = max(0, min(5, (s + 95) // 10)) if s else 0
#         pantalla(''.join('#####' if 5 - r <= bars else '.....' for r in range(5)), VERDE)
#         print('signal', s, 'dBm · lost', lost, '%')
''')

MPY_DOC = 'https://docs.micropython.org/en/latest/library/espnow.html'
ESPRESSIF_NOW = 'https://docs.espressif.com/projects/arduino-esp32/en/latest/libraries/espnow.html'


def _codigo(c):
    return f'<pre class="code"><code>{escape(c.strip())}</code></pre><button class="copiar" type="button">{t("Copiar el código", "Copy the code")}</button>'


PILOT = 'https://microblocks.fun/run-pilot/microblocks.html'
ESPNOW_UBL = 'https://codeberg.org/MicroBlocks/smallvm/src/branch/dev/Libraries/Network/ESP%20Now.ubl'


def _pp(nombre, src, desc):
    return panel(nombre, src, desc, editor='run-pilot')


ESPNOW = {
    'slug': 'esp-now',
    'titulo': t('Enviar con ESP-NOW', 'Sending with ESP-NOW'),
    'desc': t('La radio directa entre placas ESP32: sin red WiFi, más rápida y con algo más de alcance. Con bloques (MicroBlocks pilot) o con MicroPython.',
              'The direct radio between ESP32 boards: no WiFi network, faster and with a bit more range. With blocks (MicroBlocks pilot) or MicroPython.'),
    'html': f'''
<p>{t('<b>ESP-NOW</b> es una forma de hablar por radio que trae el chip ESP32 de la placa. Usa la misma antena que el WiFi, pero <b>no necesita red ni contraseña</b>: el CanSat lanza su mensaje al aire y la estación de tierra lo recoge, como un walkie-talkie. Por eso arranca al instante, no se «desconecta» en plena caída y suele llegar un poco más lejos.',
       '<b>ESP-NOW</b> is a way of talking by radio built into the board’s ESP32 chip. It uses the same antenna as WiFi, but <b>needs no network or password</b>: the CanSat throws its message into the air and the ground station picks it up, like a walkie-talkie. That is why it starts instantly, does not “disconnect” mid-fall and usually reaches a little further.')}</p>
<h2>{t('¿WiFi Radio o ESP-NOW?', 'WiFi Radio or ESP-NOW?')}</h2>
<div class="tabla"><table><tr><th></th><th>WiFi Radio</th><th>ESP-NOW</th></tr>
<tr><td><b>{t('Programa', 'Software')}</b></td><td>{t('MicroBlocks normal', 'Normal MicroBlocks')}</td><td>{t('MicroBlocks <b>pilot</b> (biblioteca «ESP Now») o MicroPython', 'MicroBlocks <b>pilot</b> (“ESP Now” library) or MicroPython')}</td></tr>
<tr><td><b>{t('Red WiFi', 'WiFi network')}</b></td><td>{t('Hace falta: la estación crea la red y el CanSat se conecta', 'Needed: the station creates the network and the CanSat joins it')}</td><td>{t('No hace falta', 'Not needed')}</td></tr>
<tr><td><b>{t('Al encender', 'On power-up')}</b></td><td>{t('Tarda unos segundos en conectarse', 'Takes a few seconds to connect')}</td><td>{t('Envía al momento', 'Sends at once')}</td></tr>
<tr><td><b>{t('Si se corta la señal', 'If the signal drops')}</b></td><td>{t('Tiene que volver a conectarse', 'Has to reconnect')}</td><td>{t('Llega el siguiente mensaje y ya está', 'The next message just arrives')}</td></tr>
<tr><td><b>{t('Alcance aproximado', 'Approximate range')}</b></td><td>{t('Unas decenas de metros, hasta unos 100 m', 'A few tens of metres, up to about 100 m')}</td><td>{t('Algo más: unos 100-200 m', 'A bit more: about 100-200 m')}</td></tr>
<tr><td><b>{t('Equipos', 'Teams')}</b></td><td>{t('Cada uno con su red y su grupo', 'Each with its own network and group')}</td><td>{t('Cada uno con su grupo (0 a 255)', 'Each with its own group (0 to 255)')}</td></tr>
</table></div>
<p class="hint">{t('Los alcances son orientativos, al aire libre y con la antena de la placa. Medid el vuestro con el reto de abajo. Los mensajes de radio a veces se pierden, sobre todo con mucho WiFi alrededor: por eso la caja negra guarda siempre una copia en la placa.', 'Ranges are approximate, outdoors and with the board’s antenna. Measure yours with the challenge below. Radio messages are sometimes lost, especially with lots of WiFi around: that is why the black box always keeps a copy on the board.')}</p>
<div class="caja aviso"><h3>{t('No se mezclan', 'They do not mix')}</h3><p>{t('Una placa con ESP-NOW <b>no se entiende</b> con otra que use WiFi Radio. El CanSat y su estación de tierra tienen que usar los dos ESP-NOW. Y entre bloques y MicroPython tampoco: los dos con bloques o los dos con MicroPython.', 'A board using ESP-NOW <b>cannot talk</b> to one using WiFi Radio. The CanSat and its ground station must both use ESP-NOW. Blocks and MicroPython do not mix either: both with blocks or both with MicroPython.')}</p></div>

<h2>{t('Con bloques: MicroBlocks pilot', 'With blocks: MicroBlocks pilot')}</h2>
<p>{t('La biblioteca oficial «ESP Now» todavía solo está en la <b>versión pilot</b> de MicroBlocks, la de pruebas, que trae las novedades antes que la normal. Puede tener algún fallo: si algo va raro, volved a WiFi Radio con la versión normal.', 'The official “ESP Now” library is still only in the <b>pilot version</b> of MicroBlocks, the test version that gets new features before the normal one. It may have the odd bug: if something goes wrong, go back to WiFi Radio with the normal version.')}</p>
<ol class="pasos">
<li>{t('Abre', 'Open')} {_a(PILOT, 'microblocks.fun/run-pilot')} {t('en Chrome o Edge.', 'in Chrome or Edge.')}</li>
<li>{t('Conecta la placa y actualiza su firmware desde ese editor (menú ⚙ › <b>actualiza firmware de la placa</b>): los bloques de ESP-NOW van dentro del firmware pilot. <b>Las dos placas</b>, el CanSat y la estación.', 'Connect the board and update its firmware from that editor (⚙ menu › <b>update firmware on board</b>): the ESP-NOW blocks live inside the pilot firmware. <b>Both boards</b>, the CanSat and the station.')}</li>
<li>{t('Añade la biblioteca <b>ESP Now</b> (botón <b>Añadir biblioteca</b>, carpeta <i>Network</i>). Si abres los programas de esta página, se carga sola.', 'Add the <b>ESP Now</b> library (<b>Add Library</b> button, <i>Network</i> folder). If you open the programs on this page, it loads by itself.')}</li>
<li>{t('Cada equipo usa un <b>grupo</b> distinto: CAN1 el grupo 1, CAN2 el 2… El mismo en el CanSat y en su estación.', 'Each team uses a different <b>group</b>: CAN1 group 1, CAN2 group 2… The same on the CanSat and its station.')}</li>
</ol>
<p class="hint">{t('Los botones «Abrir en MicroBlocks» de esta página abren la versión pilot.', 'The “Open in MicroBlocks” buttons on this page open the pilot version.')}</p>

<h3>{t('El programa del CanSat', 'The CanSat program')}</h3>
<p>{t('Es el <a href="programa-final.html">programa final</a> con dos cambios: en lugar de conectarse a la red, elige canal y grupo de ESP-NOW, y envía cada línea CSV con <b>espNow envia datos en crudo</b>. Todo lo demás (caja negra, GPS, pitido de aterrizaje) es igual.', 'It is the <a href="programa-final.html">final program</a> with two changes: instead of joining the network, it chooses the ESP-NOW channel and group, and sends each CSV line with <b>espNow send raw</b>. Everything else (black box, GPS, landing beep) is the same.')}</p>
{_pp('espnow-cansat', ESPNOW_CANSAT, t('CanSat con ESP-NOW', 'CanSat with ESP-NOW'))}

<h3>{t('El programa de la estación de tierra', 'The ground station program')}</h3>
<p>{t('Mira si ha llegado algo con <b>espNow recive datos en crudo</b>: si el texto no está vacío, lo guarda en <code>tierra1.csv</code>, lo dibuja en la gráfica y lo muestra en la pantalla OLED, igual que la <a href="estacion-de-tierra.html">estación con WiFi</a>.', 'It checks whether anything has arrived with <b>espNow receive raw</b>: if the text is not empty, it saves it in <code>tierra1.csv</code>, plots it and shows it on the OLED screen, just like the <a href="estacion-de-tierra.html">WiFi station</a>.')}</p>
{_pp('espnow-estacion', ESPNOW_TIERRA, t('Estación de tierra con ESP-NOW', 'Ground station with ESP-NOW'))}

<h2>{t('Reto: ¿hasta dónde llega?', 'Challenge: how far does it reach?')}</h2>
<p>{t('El CanSat envía un número cada medio segundo (0, 1, 2…). La estación cuenta los que le llegan y calcula qué porcentaje se ha perdido por el camino.', 'The CanSat sends a number every half second (0, 1, 2…). The station counts the ones that arrive and works out what percentage was lost on the way.')}</p>
<ol class="pasos">
<li>{t('En el patio, la estación se queda conectada al ordenador (mira el globo de «di» y la gráfica) y otra persona se aleja con el CanSat <b>dentro de la lata cerrada</b>.', 'In the playground, the station stays connected to the computer (watch the “say” bubble and the graph) and another person walks away with the CanSat <b>inside the closed can</b>.')}</li>
<li>{t('Cada 10 pasos, anotad el porcentaje de perdidos.', 'Every 10 steps, write down the percentage lost.')}</li>
<li>{t('¿A qué distancia se pierde más de la mitad? Repetid con la lata girada o con alguien en medio. Comparadlo con WiFi Radio.', 'At what distance is more than half lost? Repeat with the can turned round or with someone in between. Compare it with WiFi Radio.')}</li>
</ol>
<h3>{t('CanSat: envía un número', 'CanSat: sends a number')}</h3>
{_pp('espnow-alcance-cansat', ALCANCE_CANSAT, t('Prueba de alcance: CanSat', 'Range test: CanSat'))}
<h3>{t('Estación: cuenta los perdidos', 'Station: counts the lost ones')}</h3>
{_pp('espnow-alcance-estacion', ALCANCE_TIERRA, t('Prueba de alcance: estación', 'Range test: station'))}
<div class="caja ciencia"><h3>{t('¿Por qué se pierden mensajes?', 'Why are messages lost?')}</h3><p>{t('La señal se debilita con la distancia: al doble de distancia llega con la cuarta parte de energía. Además, el cuerpo humano, los árboles y las paredes absorben las ondas de 2,4 GHz (¡las mismas del microondas!), y otras redes WiFi y Bluetooth «hablan» a la vez en el mismo canal.', 'The signal weakens with distance: at twice the distance it arrives with a quarter of the energy. Also, the human body, trees and walls absorb 2.4 GHz waves (the same as a microwave oven!), and other WiFi and Bluetooth networks “talk” at the same time on the same channel.')}</p></div>

<h2>{t('Con MicroPython', 'With MicroPython')}</h2>
<p>{t('Si programáis en <a href="../microblocks/opcion-micropython.html">MicroPython</a>, ESP-NOW viene incluido (versión 1.20 o más nueva) y <code>cansat.py</code> trae <code>radio_inicia()</code>, <code>radio_envia()</code>, <code>radio_recibe()</code> y <code>radio_senal()</code>, que da la intensidad de la señal (RSSI). Elegid un nombre de equipo (<code>CAN1</code>…) igual en las dos placas.', 'If you program in <a href="../microblocks/opcion-micropython.html">MicroPython</a>, ESP-NOW is built in (version 1.20 or newer) and <code>cansat.py</code> has <code>radio_inicia()</code>, <code>radio_envia()</code>, <code>radio_recibe()</code> and <code>radio_senal()</code>, which gives the signal strength (RSSI). Choose a team name (<code>CAN1</code>…), the same on both boards.')}</p>
<details class="caja"><summary><b>{t('CanSat en MicroPython', 'CanSat in MicroPython')}</b></summary>{_codigo(MP_EN_CANSAT)}<p class="hint">{t('Guárdalo en la placa como <code>main.py</code> para que arranque solo con la batería.', 'Save it on the board as <code>main.py</code> so it starts by itself with the battery.')}</p></details>
<details class="caja"><summary><b>{t('Estación de tierra en MicroPython', 'Ground station in MicroPython')}</b></summary>{_codigo(MP_EN_TIERRA)}</details>
<details class="caja"><summary><b>{t('Prueba de alcance con barras de señal (MicroPython)', 'Range test with signal bars (MicroPython)')}</b></summary>{_codigo(MP_ALCANCE)}
<p class="hint">{t('El RSSI es la fuerza de la señal en dBm: <b>-40</b> muy buena, <b>-70</b> buena, por debajo de <b>-90</b> casi no llega. Con <code>radio_inicia(\'CAN1\', largo_alcance=True)</code> en las dos placas se prueba el modo de largo alcance, si vuestro firmware lo trae.', 'RSSI is the signal strength in dBm: <b>-40</b> very good, <b>-70</b> good, below <b>-90</b> it hardly arrives. With <code>radio_inicia(\'CAN1\', largo_alcance=True)</code> on both boards you can try long-range mode, if your firmware has it.')}</p></details>

<div class="caja"><h3>{t('Pendiente de probar', 'Still to be tested')}</h3><p>{t('Los programas siguen la biblioteca oficial «ESP Now» de MicroBlocks pilot y la documentación de MicroPython, pero aún no se han probado en vuelo con la micro:STEAMakers. Si algo no funciona, contadlo en el club.', 'The programs follow the official MicroBlocks pilot “ESP Now” library and the MicroPython documentation, but have not yet been flight-tested with the micro:STEAMakers. If something does not work, tell the club.')}</p></div>
<p class="hint">{t('Fuentes:', 'Sources:')} {_a(ESPNOW_UBL, t('biblioteca ESP Now de MicroBlocks', 'MicroBlocks ESP Now library'))} · {_a(MPY_DOC, t('módulo espnow de MicroPython', 'MicroPython espnow module'))} · {_a(ESPRESSIF_NOW, 'Espressif ESP-NOW')}.</p>
''',
}


PAGINAS_CANSAT = [CONEXIONADO, ESPNOW]


# ---------------------------------------------------------------- ampliación de «La placa»
FILAS_EXTRA = t(
    '<tr><td>Ranura microSD</td><td>Segunda caja negra (con MicroPython). Ver <a href="microsd.html">La tarjeta microSD</a></td><td>—</td></tr>'
    '<tr><td>Medidor de energía (INA180)</td><td>Saber cuánto gasta el CanSat y cuánto durará la batería</td><td>{ms}</td></tr>'
    '<tr><td>Zona táctil</td><td>Un botón más, sin piezas móviles</td><td>{tc}</td></tr>',
    '<tr><td>microSD slot</td><td>Second black box (with MicroPython). See <a href="microsd.html">The microSD card</a></td><td>—</td></tr>'
    '<tr><td>Energy meter (INA180)</td><td>Find out how much the CanSat uses and how long the battery will last</td><td>{ms}</td></tr>'
    '<tr><td>Touch area</td><td>One more button, with no moving parts</td><td>{tc}</td></tr>')

FICHA = t(
    '''<h2>Ficha técnica</h2>
<div class="tabla"><table>
<tr><td><b>Chip</b></td><td>ESP32-WROOM-32: dos núcleos a 240 MHz, 520 KB de memoria RAM y 4 MB de memoria para programas y archivos</td></tr>
<tr><td><b>Comunicación</b></td><td>WiFi 2,4 GHz y Bluetooth 4.2 / BLE; USB-C para programarla</td></tr>
<tr><td><b>Buses</b></td><td>I2C (P19 y P20, más el conector de atrás), SPI (P13 a P16, el de la microSD) y puerto serie (en MicroBlocks, P9 y P11)</td></tr>
<tr><td><b>Alimentación</b></td><td>5 V por USB-C; trabaja a 3,3 V. En el CanSat, la batería va a la shield: micro USB de 5 V o jack de 7-9 V</td></tr>
<tr><td><b>Formato</b></td><td>El de la micro:bit: encaja en sus shields y accesorios</td></tr>
</table></div>
<p class="hint">Para saber más: la <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">documentación de Federico Coca</a> (pines, shields, actividades y guía de MicroBlocks) y el <a href="https://docs.innovadidactic.com/_media/es/manuals/manual_esp32_micro_steamakers.pdf" target="_blank" rel="noopener">manual del fabricante</a>.</p>
''',
    '''<h2>Specifications</h2>
<div class="tabla"><table>
<tr><td><b>Chip</b></td><td>ESP32-WROOM-32: two cores at 240 MHz, 520 KB of RAM and 4 MB of memory for programs and files</td></tr>
<tr><td><b>Communication</b></td><td>2.4 GHz WiFi and Bluetooth 4.2 / BLE; USB-C for programming</td></tr>
<tr><td><b>Buses</b></td><td>I2C (P19 and P20, plus the header on the back), SPI (P13 to P16, the microSD one) and serial port (in MicroBlocks, P9 and P11)</td></tr>
<tr><td><b>Power</b></td><td>5 V over USB-C; works at 3.3 V. In the CanSat, the battery goes to the shield: 5 V micro USB or 7-9 V jack</td></tr>
<tr><td><b>Form factor</b></td><td>The micro:bit one: it fits its shields and accessories</td></tr>
</table></div>
<p class="hint">To learn more: <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">Federico Coca’s documentation</a> (pins, shields, activities and MicroBlocks guide, in Spanish) and the <a href="https://docs.innovadidactic.com/_media/es/manuals/manual_esp32_micro_steamakers.pdf" target="_blank" rel="noopener">manufacturer’s manual</a>.</p>
''')
