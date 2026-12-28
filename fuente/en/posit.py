"""Collapsible notes («Tip») with explanations and tricks (English version)."""
from html import escape

COLORES = ('amarillo', 'azul', 'verde', 'rosa')


def posit(titulo, html, color='amarillo'):
    color = color if color in COLORES else 'amarillo'
    return (f'<details class="posit posit-{color}"><summary><span class="posit-chincheta" aria-hidden="true"></span>'
            f'<span class="posit-et">Tip</span> {escape(titulo)}</summary>'
            f'<div class="posit-txt">{html}</div></details>')


def posits(*items):
    """Several notes in a row: posits(('Title', 'html', 'azul'), ...)"""
    return '<div class="posits">' + ''.join(posit(*it) for it in items) + '</div>'


# Reusable notes -------------------------------------------------------------

PRESION = ('What is air pressure?', '''
<p>Air has mass and gravity pulls it towards the Earth. <b>Air pressure</b> is the force with which that air pushes on every bit of surface. At sea level it is about <b>1013 hPa</b> (hectopascals), the same as having a 10-metre column of water on top of us.</p>
<p><b>Why it drops as you go up:</b> the higher we are, the less air is left above us and the less it weighs. Near the ground, pressure drops by roughly <b>1 hPa every 8 metres</b>.</p>
<p><b>Classroom analogy:</b> a pile of gym mats. The bottom one is squashed flat (lots of pressure); the top one, hardly at all.</p>
<p><b>Units:</b> the BMP280 gives pressure in pascals (Pa). 100 Pa = 1 hPa. Weather forecasts use hPa or millibars (they are the same).</p>''', 'azul')

BMP280 = ('BMP280 sensor: what it measures', '''
<p>The BMP280 (by Bosch) is a <b>digital barometer</b>: it measures <b>air pressure</b> and <b>temperature</b>. Inside there is a tiny membrane that bends with pressure; a circuit turns that bending into a number.</p>
<ul><li><b>Pressure:</b> from 300 to 1100 hPa, precise enough to notice height changes of a few centimetres.</li>
<li><b>Altitude:</b> it does not measure it directly: it <b>works it out</b> from the pressure, comparing it with the pressure at a reference point (the ground).</li>
<li><b>Temperature:</b> used mainly to correct the pressure reading.</li></ul>
<p><b>Limitation:</b> if the weather changes (a storm arrives), pressure changes even if we don't move. That is why the reference altitude is set just before each launch.</p>''', 'azul')

DHT22 = ('DHT22 sensor: temperature and humidity', '''
<p>The DHT22 (also called AM2302) measures air <b>temperature</b> (from −40 to 80 °C, with an error of about ±0.5 °C) and <b>relative humidity</b> (from 0 to 100 %).</p>
<p><b>Relative humidity:</b> tells you how much water vapour the air holds compared with the most it could hold at that temperature. At 100 % the air is “full” and fog or dew appear.</p>
<p><b>Why it is slow:</b> the sensor only gives a new reading every 2 seconds. If you ask faster, it returns the last value.</p>
<p><b>Why use it as well as the board's sensor:</b> the ESP32 chip warms up while working and the board's sensor feels that heat. The DHT22, kept apart, measures the outside air better.</p>''', 'verde')

ACELEROMETRO = ('The accelerometer and free fall', '''
<p>An <b>accelerometer</b> measures acceleration: how fast speed changes. Lying still on the table it reads about <b>9.8 m/s²</b> on the vertical axis: that is gravity “holding” it against the table.</p>
<p><b>In free fall</b> it reads almost 0: the sensor falls together with the board and feels no support (the weightless feeling of astronauts, who are in continuous free fall around the Earth).</p>
<p><b>With the parachute open</b> the CanSat quickly reaches a constant speed (terminal velocity). Since its speed no longer changes, the sensor reads about 9.8 m/s² again.</p>
<p><b>On landing</b> the speed changes suddenly and a very high peak appears. That is how we detect the impact.</p>''', 'rosa')

WIFI = ('How does data travel over WiFi?', '''
<p>WiFi uses 2.4 GHz <b>radio waves</b>: invisible, travelling at the speed of light. The CanSat board sends them through a small antenna printed on the board itself.</p>
<p><b>Access point:</b> the ground station creates its own WiFi network (like a phone sharing its data). No router or internet is needed.</p>
<p><b>Range:</b> in open ground, from a few tens of metres to over a hundred. Metal, water and bodies reduce it a lot: a closed aluminium can or a person in the way can cut the signal.</p>
<p><b>Why not ESP-NOW or LoRa:</b> the official MicroBlocks firmware for this board does not include ESP-NOW, and LoRa needs an extra module and more wiring. The WiFi Radio library is official and good enough for launches from low heights.</p>''', 'azul')

I2C = ('What is I2C?', '''
<p>I2C is a “language” that lets the board talk to several sensors using only <b>two data wires</b>: <b>SDA</b> (the data) and <b>SCL</b> (the clock that sets the pace), plus power and GND.</p>
<p>Each sensor has an <b>address</b>, like a house number. The micro:STEAMakers already has two sensors on that bus (the temperature and humidity sensor and the accelerometer) and the BMP280 joins them without getting in the way.</p>''', 'amarillo')

VARIABLE = ('Variables', '''
<p>A variable is a named space in memory where the program keeps a value that can change. Analogy: a box with a label. You can <b>look</b> inside, <b>change</b> what is there or <b>add</b> something to it.</p>
<p>Common mistake: forgetting to give it a starting value when the program begins.</p>''')

BUCLE = ('Loops', '''
<p>A loop repeats a group of instructions. <b>repeat N</b> is used when we know how many times; <b>forever</b>, for jobs that never end (like measuring non-stop).</p>
<p>Classroom idea: write the countdown instructions on the board without a loop and with a loop, and compare.</p>''')

EVENTO = ('Events', '''
<p>An event is something that happens (a button press, a message arriving) and starts a script. In MicroBlocks every script with a hat block runs at the same time as the others: this is <b>concurrent programming</b>, like several people working in parallel.</p>''')

CONDICIONAL = ('Conditionals', '''
<p>A conditional (<b>if… else</b>) chooses between two paths depending on a question that can only be answered true or false. That is why the slot is hexagonal: only true/false blocks fit there.</p>
<p>The <b>threshold</b> is the boundary value. Finding it by measuring (not by guessing) is part of the scientific method.</p>''')

CSV = ('Data in CSV format', '''
<p>CSV (comma-separated values) is a text format: each line is one reading and each value is separated by a comma. The first line usually holds the column names.</p>
<pre class="code">t,temp,alt
0,19,0
1,19,52</pre>
<p>It opens in any spreadsheet (LibreOffice Calc, Excel, Google Sheets) to make graphs and averages.</p>''', 'verde')

PARACAIDAS = ('The physics of a parachute', '''
<p>Two forces act on a falling object: <b>weight</b> (downwards) and <b>air resistance</b> (upwards), which grows the faster it falls and the bigger its surface.</p>
<p>At first the object speeds up; air resistance grows until it equals the weight and, from then on, it falls at a <b>constant speed</b> (terminal velocity). A bigger parachute reaches that balance at a lower speed.</p>
<p><b>Variables in the experiment:</b> we change only the size (independent variable), measure the time (dependent variable) and keep height and weight the same (controlled variables).</p>''', 'rosa')

BATERIA = ('Battery capacity (mAh)', '''
<p><b>Milliamp hours (mAh)</b> tell you how much charge a battery holds. A 2000 mAh battery could supply 2000 mA for one hour, or 200 mA for 10 hours.</p>
<p>Approximate running time = capacity (mAh) ÷ current (mA). In practice it is a little less because of losses when converting the voltage.</p>''', 'amarillo')

LUZ = ('The light sensor', '''
<p>The board has a <b>phototransistor</b>: a component that lets more current through the more light it receives. MicroBlocks turns it into a number. It is not a physical unit (like lux) but a relative value: good for comparing “more light” and “less light”.</p>''', 'amarillo')

FIRMWARE = ('What is firmware?', '''
<p>Firmware is the board's internal program. The MicroBlocks firmware is a “virtual machine”: an interpreter that runs the blocks straight away. That is why nothing needs compiling and the board responds live.</p>
<p>You install it once. If the board is used with another environment (Arduino, ArduinoBlocks…), you need to install it again.</p>''')

ESERO = ('What is ESERO?', '''
<p>ESERO (European Space Education Resource Office) is the European Space Agency (ESA) education resource office. In Spain it is run by the Parque de las Ciencias in Granada and offers training, materials and challenges for teachers and pupils: CanSat, Mission X, Astro Pi, Climate Detectives…</p>''', 'azul')

AHT20 = ("The board's temperature sensor", '''
<p>The micro:STEAMakers has a small sensor on its back (an <b>AHT20</b>) that measures air <b>temperature</b> and <b>relative humidity</b>. Nothing needs connecting: the <b>micro:STEAMakers</b> library is enough.</p>
<p><b>Careful:</b> it sits very close to the ESP32 chip, which warms up while working, especially with WiFi on. It usually reads 1 or 2 degrees too high. That is why the CanSat also uses the <b>DHT22</b>, which sits away from the board.</p>
<p><b>Quick experiment:</b> measure in class, then breathe near the sensor and measure again. Humidity rises at once; temperature, much less.</p>''', 'verde')

SHIELD = ('Why do we build the CanSat with the shield?', '''
<p>The board has an edge connector with very thin pins. The <b>shield</b> turns each pin into a row of three pins (<b>G</b> ground, <b>V</b> power and <b>S</b> signal), so sensors connect with dupont wires <b>without soldering</b> and without a breadboard.</p>
<p>It also has an <b>IIC</b> header ready for the BMP280 and jumpers to choose 3.3 V or 5 V. Everything stays firm inside the can and can be taken apart to reuse.</p>''', 'azul')

CLIC = ('Try a block by clicking it', '''
<p>In MicroBlocks any block or script runs <b>when you click on it</b>, with nothing to download: the board responds straight away. It is the best way to explore: click a sensor block and a bubble shows its value.</p>
<p>The script that is running lights up. To stop everything, use the red button at the top right.</p>''')

ALIMENTAR = ('A battery you can switch off from outside', '''
<p>Choose a small USB battery with a <b>power button</b> that does not switch itself off when the board draws little current. That way you switch the CanSat on just before launch without opening the can.</p>
<p>To compare batteries, convert mAh to <b>watt hours</b>: Wh = volts × amp hours. A 2500 mAh battery at 3.7 V stores about 9.25 Wh.</p>''', 'amarillo')

MASA = ('Mass and descent speed', '''
<p>In the CanSat competition the can may weigh no more than <b>350 g</b> and must descend at between 6 and 12 m/s (ideally 8 to 11). In the playground, from much lower down, it is enough for it to come down slowly and land in one piece.</p>
<p>Weigh the assembled CanSat <b>with the battery</b>: it is the heaviest part.</p>''', 'rosa')

SEGURIDAD = ('Before every launch', '''
<p>Check in this order: battery charged and on, data reaching the ground station, reference altitude set to zero on the ground, parachute folded with no tangled lines, and the landing area clear.</p>''', 'rosa')

COMPRA = ('Buying the materials for the class', '''
<p>Buy <b>10 % more</b> wires and sensors: some will arrive faulty or get lost. Test every sensor as soon as it arrives, with the program from its challenge.</p>
<p>Cheap USB cables are sometimes <b>charge-only</b>: check that MicroBlocks recognises the board with each cable and mark the good ones with coloured tape.</p>''', 'amarillo')
