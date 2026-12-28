from bloques import chip

from ilustraciones import fig_placa, fig_shield, fig_conexiones, fig_dht22, fig_bmp280, fig_bateria


from miniaturas import mini as _mini  # noqa: E402

_CATS = [
    ('azul', 'CanSat electronics', 'The satellite: the board always sits inside the shield.', [
        ('placa', 'ESP32 micro:STEAMakers board', '1', 'The brain: reads the sensors, stores and sends the data. It already has a temperature and humidity sensor, accelerometer, light sensor, display and WiFi.'),
        ('shield', 'Keyestudio Sensor Shield V2 (for micro:bit)', '1', 'Turns every pin into G-V-S to connect without soldering. It measures 65 × 58 mm: the can must leave room for it. V1 and V2 jumpers on 3.3 V.'),
        ('dht22', 'DHT22 (AM2302) sensor on a 3-pin module', '1', 'Temperature and humidity of the outside air, away from the chip\'s heat. Goes to pin 1.'),
        ('bmp280', 'BMP280 (or BME280) 3.3 V module', '1', 'Pressure and, from it, altitude. Goes to the IIC header.'),
        ('cables', 'Female-female dupont wires, 10-20 cm', '8', '3 for the DHT22 and 4 for the BMP280, plus a spare.'),
        ('bateria', 'Small USB battery with a button + short cable', '1', '2000-2600 mAh. Ideally one that does not switch off by itself at low current.'),
    ]),
    ('morado', 'Ground station', 'Receives the data over WiFi, shows it and plots it.', [
        ('placa', 'Second micro:STEAMakers board', '1', 'Creates the WiFi access point and receives the CanSat\'s messages.'),
        ('oled', '0.96" 128 × 64 I2C OLED display (SSD1306)', '1', 'Shows the latest data even without a computer. 4 wires to the IIC header.'),
        ('ordenador', 'Computer with Chrome or Edge', '1', 'MicroBlocks to see the graph and the mission web panel.'),
        ('usb', 'USB data cables', '2', 'Some cables only charge: check that MicroBlocks recognises the board.'),
    ]),
    ('naranja', 'The can: design (2 h of the course)', 'Choose one option: 3D printed or reused.', [
        ('impresora', '3D printer and PLA filament', '1 per school', 'For Pablo Moraga\'s models or a can designed with layerling.'),
        ('lata', 'Or: a cylindrical tub (plastic, cardboard or a can)', '1', 'Up to 66 mm across and 115 mm tall, as in the competition.'),
        ('eva', 'EVA foam, velcro and cable ties', '—', 'To hold the board, shield, sensors and battery in place inside.'),
        ('bascula', 'Kitchen scale', '1 per class', 'The complete CanSat must not exceed 350 g.'),
    ]),
    ('rosa', 'The parachute: sewing (2 h of the course)', 'A hemispherical parachute of hand-sewn gores.', [
        ('tela', 'Light fabric (nylon ripstop) or a strong bag', '50 × 50 cm', 'Light and airtight.'),
        ('hilo', 'Strong thread, needles, pins and scissors', '—', 'To sew the gores and the lines.'),
        ('hilo', 'Thin nylon cord', '6 m', '8-12 lines of about 50 cm.'),
        ('tela', 'Printed gore pattern', '1', 'Worked out from the size given by the parachute calculator.'),
    ]),
    ('verde', 'For measuring and testing', 'For the scientific method and the drop tests.', [
        ('metro', 'Tape measure', '1', 'Measure the launch height and the canopy.'),
        ('crono', 'Stopwatch (or a phone)', '1', 'Time the fall and compare with the data.'),
        ('cojin', 'Cushion or box of crumpled paper', '1', 'For drop tests in class.'),
    ]),
]


def _tabla(color, titulo, sub, filas):
    cuerpo = ''.join(f'<tr><td class="lm-img">{_mini(k)}</td><td><b>{nombre}</b></td><td class="lm-n">{n}</td><td>{nota}</td></tr>'
                     for k, nombre, n, nota in filas)
    return (f'<section class="lm lm-{color}"><header><h3>{titulo}</h3><p>{sub}</p></header>'
            f'<div class="tabla"><table><thead><tr><th></th><th>Item</th><th>Quantity</th><th>What for</th></tr></thead>'
            f'<tbody>{cuerpo}</tbody></table></div></section>')


LISTA_HTML = ('<p>Materials per <b>team</b> of 4 or 5 pupils. The colours separate each part of the project; '
              'the printer, the scale and the ground station can be shared by the whole class.</p>'
              + '<p class="lm-ley">' + ''.join(f'<span class="lm-chip lm-{c}">{t}</span>' for c, t, _, _ in _CATS) + '</p>'
              + ''.join(_tabla(*c) for c in _CATS))


PAGINAS = [
    {
        'slug': 'placa',
        'titulo': 'The ESP32 micro:STEAMakers board',
        'desc': 'The CanSat\'s brain: which sensors it has and what its pins are called.',
        'html': f'''
<p>The <b>ESP32 micro:STEAMakers</b> is a tiny computer the size of a card. On the outside it looks like a micro:bit, but inside it has an <b>ESP32</b> chip with <b>WiFi</b> and <b>Bluetooth</b>, and many built-in sensors.</p>
<figure>{fig_placa()}<figcaption>The board from the front and the back. Drawing based on the board's documentation.</figcaption></figure>
<h2>What it comes with</h2>
<div class="tabla"><table>
<tr><th>Component</th><th>What it does in the CanSat</th><th>MicroBlocks block</th></tr>
<tr><td>Temperature and humidity (AHT20)</td><td>Measure the air… although it warms up with the board (you will check this)</td><td>{chip("ms", "ms temperatura ºC")} {chip("ms", "ms humedad %")}</td></tr>
<tr><td>Accelerometer and gyroscope (MPU6050)</td><td>Detect the fall, the landing bump and spinning</td><td>{chip("ms", "ms aceleración z m/s²")}</td></tr>
<tr><td>Light sensor</td><td>Sun or shade? Has the can been opened?</td><td>{chip("ms", "ms luz")}</td></tr>
<tr><td>Microphone</td><td>Measure noise</td><td>{chip("ms", "ms sonido")}</td></tr>
<tr><td>Display of 25 colour LEDs</td><td>Show messages and warnings</td><td>{chip("led", "anima el texto")}</td></tr>
<tr><td>Buzzer</td><td>Beep to find the CanSat after landing</td><td>{chip("snd", "toca la nota … en la octava … durante … ms")}</td></tr>
<tr><td>Buttons A and B</td><td>Start and stop recording</td><td>{chip("in", "cuando se pulse el botón A")}</td></tr>
<tr><td>WiFi</td><td>Send the data to the ground station</td><td>{chip("wifi", "envía par … = … por wifi")}</td></tr>
</table></div>
<h2>The edge connector pins</h2>
<p>The gold strip at the bottom holds the <b>pins</b>: that is where external sensors connect. In MicroBlocks they have the same numbers as on a micro:bit (P0, P1, P2…), so it fits the shield.</p>
<div class="tabla"><table class="pin-t">
<tr><th>Pin</th><th>Use in CanSat Explorer</th></tr>
<tr><td>P1</td><td><span class="tag verde">DHT22</span> Signal from the temperature and humidity sensor</td></tr>
<tr><td>P2</td><td><span class="tag">free</span> For the secondary mission</td></tr>
<tr><td>P19 · P20</td><td><span class="tag azul">I2C</span> SCL and SDA: the BMP280 and the board's sensors go here</td></tr>
<tr><td>P5 · P11</td><td><span class="tag rojo">in use</span> They are buttons A and B</td></tr>
<tr><td>P0</td><td><span class="tag rojo">better not</span> If a sensor is connected when it is switched on, the board may not start</td></tr>
<tr><td>3V · GND</td><td>Power for the sensors (3.3 volts and ground)</td></tr>
</table></div>
<div class="caja ciencia"><h3>Why don't we use P0?</h3><p>That pin is linked to a special leg of the ESP32 chip that decides how it starts up. If a sensor holds it “on” just as the battery is connected, the board gets confused and does not start. That is why we use P1 for the DHT22.</p></div>
<p class="hint">Source of the pin data: the open-source MicroBlocks firmware for this board and the <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">ESP32 micro:STEAMakers documentation</a> by Federico Coca.</p>
'''
    },
    {
        'slug': 'shield',
        'titulo': 'The sensor shield',
        'desc': 'The Keyestudio V2 expansion board: connect sensors without soldering.',
        'html': f'''
<p>A <b>shield</b> is a board that goes under the main one to make it easier to connect things. We use the <b>Keyestudio Sensor Shield V2</b> for micro:bit: the micro:STEAMakers board slides into its slot and every pin ends up on a row of three little pins.</p>
<figure>{fig_shield()}<figcaption>The Keyestudio Sensor Shield V2 and its parts.</figcaption></figure>
<h2>The three pins of each row: G, V, S</h2>
<div class="tabla"><table>
<tr><th>Letter</th><th>Means</th><th>Usual wire colour</th></tr>
<tr><td><b>G</b></td><td>GND, “ground” or negative (−)</td><td>black or brown</td></tr>
<tr><td><b>V</b></td><td>Voltage, positive (+)</td><td>red</td></tr>
<tr><td><b>S</b></td><td>Signal: the data travels here</td><td>yellow, orange or white</td></tr>
</table></div>
<h2>How everything connects</h2>
<figure>{fig_conexiones()}<figcaption>The DHT22 goes on the pin 1 row and the BMP280 on the IIC header.</figcaption></figure>
<h2>Before you start</h2>
<ol>
<li>At the bottom right, find the two <b>green jumpers</b>, marked <b>V1</b> and <b>V2</b>. They choose the voltage of the red rows: V1 for pins 0-9 and V2 for pins 10-20 and the IIC header. Put both on the <b>3V3</b> side.</li>
<li>Slide the board into the slot without forcing it, with the LED display facing out, as shown on the shield.</li>
<li>Connect the sensors with the board <b>switched off</b>.</li>
<li>Power it through the board's USB (for programming) or the shield's input (when it flies).</li>
</ol>
<div class="caja aviso"><h3>Watch the size</h3><p>The shield measures about 6.5 × 5.8 cm and weighs about 31 g. It is a very tight fit inside a drinks can. For primary school we recommend a slightly wider container (8 to 9 cm) or, if you want the standard can, connecting the BMP280 to the board's own I2C header and keeping the shield for class practice.</p></div>
'''
    },
    {
        'slug': 'dht22',
        'titulo': 'DHT22 sensor',
        'desc': 'Air temperature and humidity. Connects to pin P1.',
        'html': f'''
<p>The <b>DHT22</b> is a little white box with a grille. Inside there is a thermometer and a humidity meter. It asks the air every 2 seconds and answers with whole numbers: degrees Celsius (°C) and percent humidity (%).</p>
<h2>Connection</h2>
<div class="tabla"><table>
<tr><th>DHT22 pin</th><th>Goes to the shield, row P1</th></tr>
<tr><td>+ (or VCC)</td><td>V</td></tr>
<tr><td>− (or GND)</td><td>G</td></tr>
<tr><td>OUT (or DATA, S)</td><td>S</td></tr>
</table></div>
<figure>{fig_dht22()}<figcaption>The DHT22 module and where each pin goes on row 1 of the shield.</figcaption></figure>
<p class="hint">We use the DHT22 on a 3-pin module, which already has the resistor it needs. If you have the bare 4-pin sensor, you will need a 10 kΩ resistor between + and the signal.</p>
<h2>In MicroBlocks</h2>
<p>Add the <span class="lib">Temperature Humidity (DHT11, DHT22)</span> library (<i>Sensing</i> folder). These blocks will appear:</p>
<p>{chip("sen", "temperatura (ºC) del DHT22 en pin 1")} {chip("sen", "humedad del DHT22 en pin 1")}</p>
<p>Click one of them: a bubble will show the value. You will practise this in the program <a href="../programas/sensor-dht22.html">The DHT22 sensor</a>.</p>
<div class="caja ciencia"><h3>Why a sensor outside the board?</h3><p>The board's chip warms up while working (even more with WiFi on!). The board's temperature sensor feels that heat. The DHT22, held away by its wires and near a hole in the can, measures the outside air better.</p></div>
'''
    },
    {
        'slug': 'bmp280',
        'titulo': 'BMP280 sensor',
        'desc': 'Air pressure and altitude. Connects over I2C with four wires.',
        'html': f'''
<p>The <b>BMP280</b> is a very small sensor that measures <b>air pressure</b> (and temperature too). It is the key instrument of the mission: from the pressure we will know <b>how high</b> the CanSat is.</p>
<h2>What is air pressure?</h2>
<p>Above us there are many kilometres of air, and that air has weight. Pressure is how hard that air “squeezes”. The higher you go, the less air there is above you and the <b>lower the pressure</b>. Near the ground, if you go up about 8 metres, pressure drops by roughly 1 hectopascal (hPa).</p>
<div class="calc" data-calc="altura"><label>Pressure below (hPa)<input name="p0" type="number" value="1013" step="0.1"></label><label>Pressure above (hPa)<input name="p" type="number" value="1011" step="0.1"></label><label>Approximate height<output></output></label></div>
<h2>I2C connection</h2>
<p>I2C is a “language” that lets several sensors share the same two data wires. It needs four wires:</p>
<div class="tabla"><table>
<tr><th>BMP280 pin</th><th>Shield IIC header</th><th>Or the board's I2C header</th></tr>
<tr><td>VCC (or VIN)</td><td>V2 (with the V2 jumper on 3V3)</td><td>3V3</td></tr>
<tr><td>GND</td><td>G</td><td>GND</td></tr>
<tr><td>SCL</td><td>19</td><td>SCL</td></tr>
<tr><td>SDA</td><td>20</td><td>SDA</td></tr>
</table></div>
<figure>{fig_bmp280()}<figcaption>The BMP280 module. The CSB and SDO pins are not connected.</figcaption></figure>
<p class="hint">If your module does not say it accepts 5 V, always connect it to 3.3 V.</p>
<h2>In MicroBlocks</h2>
<p>Add the <span class="lib">Barometric Pressure (BMX280)</span> library (<i>Sensing</i> folder). The blocks we will use:</p>
<ul>
<li>{chip("sen", "bmp280 conectado")}: checks that the sensor responds.</li>
<li>{chip("sen", "presión del bmx280")}: pressure in pascals (Pa). Divide by 100 to get hPa.</li>
<li>{chip("sen", "bmx280 establecer altitud de referencia 0 metros")}: says “this is the ground”.</li>
<li>{chip("sen", "bmx280 altitud (cm)")}: how many centimetres you have gone up from the ground.</li>
<li>{chip("sen", "temperatura del bmx280")}: temperature in hundredths of a degree (2350 = 23.50 °C).</li>
</ul>
<p class="hint">Some modules carry the BME280 sensor, almost identical, which also measures humidity. The same library works for both.</p>
'''
    },
    {
        'slug': 'energia',
        'titulo': 'Power: the battery',
        'desc': 'How to power the CanSat in flight and how long the battery lasts.',
        'html': f'''
<p>While you are programming, the board gets power through the computer's USB cable. But the CanSat flies on its own: it needs its own <b>battery</b>.</p>
<h2>The simplest option: a small USB battery</h2>
<figure>{fig_bateria()}</figure>
<p>A small, light power bank of the kind used to charge phones connects to the board's USB with a short cable. It is safe, rechargeable and needs no special wiring.</p>
<ul>
<li>Look for one of <b>2000 to 2600 mAh</b>: they usually weigh between 50 and 70 g.</li>
<li>Some switch off by themselves if the device draws little current. Test it for 20 minutes before the launch.</li>
<li>Fix it firmly inside the can (with velcro or EVA foam) so it does not hit the board on landing.</li>
</ul>
<h2>How long will it last?</h2>
<p>Battery capacity is measured in <b>milliamp hours (mAh)</b>. If the board draws about 150 mA with WiFi on, a 2000 mAh battery would last 2000 ÷ 150 ≈ 13 hours. In practice it lasts a little less, because the battery loses energy when converting the voltage.</p>
<div class="calc" data-calc="pila"><label>Battery (mAh)<input name="mah" type="number" value="2000"></label><label>Current (mA)<input name="ma" type="number" value="150"></label><label>Theoretical running time<output></output></label></div>
<div class="caja ciencia"><h3>Challenge for Year 6</h3><p>The board has a built-in current meter. With the <b>ms energy mA</b> block you can measure how much your CanSat really uses with all the sensors and WiFi running, and work out how long your battery will last.</p></div>
'''
    },
    {
        'slug': 'lista-de-material',
        'titulo': 'Materials list',
        'desc': 'Everything each team needs, with alternatives.',
        'html': LISTA_HTML
    },
]

SECCION = {
    'id': 'material', 'num': '02', 'titulo': 'The materials', 'corto': 'Materials',
    'desc': 'The ESP32 micro:STEAMakers board, the shield, the DHT22 and BMP280 sensors, the battery and the shopping list.',
    'intro': '<p>Get to know the parts of your satellite: the brain (the board), the shield for connecting without soldering, the two external sensors and the battery.</p>',
    'paginas': PAGINAS,
}
