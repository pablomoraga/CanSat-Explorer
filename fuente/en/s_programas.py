from bloques import (chip, programa, guion, hat, cmd, c_blk, rep, bool_, s, n, m, v, grid)  # noqa: F401

# Shortcuts for frequent blocks (also used by the mission pages)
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
    'slug': 'hola-espacio', 'titulo': 'Hello, space!', 'n': 1, 'nivel': 1, 'tiempo': '20 min',
    'conceptos': ['sequence', 'when started'],
    'desc': 'Your first program: a message that scrolls across the LED display.',
    'objetivo': 'Make the board show your CanSat\'s name on its LED display every time it is switched on.',
    'material': ['micro:STEAMakers board and USB cable', 'MicroBlocks open and connected (USB icon green)'],
    'pasos': [
        'Add the <span class="lib">LED Display</span> library with <b>+ Library</b>.',
        f'Drag the {chip("led", "anima el texto")} block into the scripting area. Type your CanSat\'s name inside it.',
        '<b>Click</b> the block. The text scrolls across the display!',
        f'Go to <b>Control</b> and snap the {chip("ctl", "al empezar")} block on top. Now the message will appear every time the board is switched on.',
        'Unplug the USB and plug it back in. Does the message appear without touching anything?',
    ],
    'pistas': ['If the text does not appear, check that the USB icon is green.', 'Blocks snap together when you see a white shadow as you bring them close.'],
    'solucion': '',
    'ciencia': '<p>Real satellites also announce when they switch on: the first thing they send is an “I am alive” signal. Engineers call it a <i>beacon</i>.</p>',
    'retos': ['Add another <b>scroll text</b> underneath with your team\'s name.',
              'Look in <b>LED Display</b> for how to draw a smiley face at the end.'],
})

# 2 -----------------------------------------------------------------------
P.append({
    'slug': 'cuenta-atras', 'titulo': 'Countdown', 'n': 2, 'nivel': 1, 'tiempo': '30 min',
    'conceptos': ['variables', 'loops'],
    'desc': 'From 9 to 0 and… liftoff! Variables and loops.',
    'objetivo': 'Program a countdown from 9 to 0 on the display, with a beep for each number and a final liftoff message.',
    'material': ['Board and USB cable', '<span class="lib">LED Display</span> and <span class="lib">Tone</span> libraries'],
    'antes': '<p>A <b>variable</b> is a named box where the board keeps a number to use later. Create one in <b>Variables › Add a variable</b> and call it <code>count</code>.</p>',
    'pasos': [
        f'Start with {chip("ctl", "al empezar")} and {chip("var", "asigna a cuenta el valor 9")}.',
        f'Add {chip("ctl", "repite 10 veces")}. Inside it put {chip("led", "muestra carácter")} with the <code>count</code> variable inside.',
        f'Underneath, a short beep: {chip("snd", "toca la nota do en la octava 0 durante 100 ms")}.',
        f'Wait to complete one second: {chip("ctl", "espera 900 milisegundos")}.',
        f'Take one off the count: {chip("var", "aumenta cuenta en -1")}.',
        f'Outside the loop, at the end: {chip("led", "anima el texto")} with “LIFTOFF”.',
    ],
    'pistas': ['Why 10 times and not 9? Count the numbers from 9 to 0 on your fingers.',
               'If the count does not go down, check the <b>-1</b> in the change block.'],
    'solucion': '',
    'ciencia': '<p>A <b>loop</b> repeats the same blocks many times. Without it we would need 40 blocks in a row. Programmers always try not to repeat themselves.</p>',
    'retos': ['Make the beep for the last number longer and higher.',
              'Start the countdown when button A is pressed (look for the <b>when button A pressed</b> block).'],
})

# 3 -----------------------------------------------------------------------
P.append({
    'slug': 'botones-de-mando', 'titulo': 'The control buttons', 'n': 3, 'nivel': 1, 'tiempo': '25 min',
    'conceptos': ['events', 'display'],
    'desc': 'Buttons A and B as the spacecraft\'s controls.',
    'objetivo': 'Use button A to show an “up” arrow and button B to show a landing. You will learn what an <b>event</b> is.',
    'material': ['Board and USB cable', '<span class="lib">LED Display</span> library'],
    'pasos': [
        f'Drag in {chip("ctl", "cuando se pulse el botón A")}.',
        f'Underneath, the grid {chip("led", "pantalla")} block. Click the squares to draw an arrow pointing up.',
        f'Make another script with {chip("ctl", "cuando se pulse el botón B")} and draw a line on the ground.',
        'Press the buttons on the board. Each script waits for its turn: that is an <b>event</b>.',
    ],
    'solucion': '',
    'ciencia': '<p>An <b>event</b> is something that happens and that the program is waiting for: pressing a button, receiving a message… In the CanSat we will use button A to start recording data.</p>',
    'retos': ['What happens if you press A and B together? Explore the block\'s menu.',
              'Invent a third picture for the board\'s touch sensor: <b>ms touch ?</b>'],
})

# 4 -----------------------------------------------------------------------
P.append({
    'slug': 'termometro', 'titulo': 'The board thermometer', 'n': 4, 'nivel': 1, 'tiempo': '30 min',
    'conceptos': ['sensors', 'reporters'],
    'desc': 'Read temperature and humidity with the board\'s sensors.',
    'objetivo': 'Read temperature and humidity with the board\'s own sensor and show them on the display.',
    'material': ['Board and USB cable', '<span class="lib">micro:STEAMakers</span> library'],
    'pasos': [
        f'In the <b>micro:STEAMakers</b> category, click {chip("ms", "ms temperatura ºC")}. A bubble shows the temperature.',
        f'Click {chip("ms", "ms humedad %")}. Now breathe near the board and click again. What has changed?',
        f'Build a script with {chip("ctl", "por siempre")} that does {chip("led", "anima el texto")} with {chip("op", "une")} the temperature and the letter “C”.',
        'Add a 1-second wait inside the loop.',
    ],
    'pistas': ['The <b>join</b> block sticks texts and numbers together. Click its arrow to add more slots.'],
    'solucion': '',
    'ciencia': '<p>Breath contains water vapour, which is why humidity rises when you breathe on it. Have you noticed that the board\'s temperature is higher than the classroom\'s? The chip warms up while working. We will check it with the DHT22.</p>',
    'retos': ['Also show the humidity followed by “%”.',
              'If the temperature goes over 30 °C, make the board beep as an alarm (you will need the <b>if</b> block).'],
})

# 5 -----------------------------------------------------------------------
P.append({
    'slug': 'grafica-en-directo', 'titulo': 'Live graph', 'n': 5, 'nivel': 1, 'tiempo': '30 min',
    'conceptos': ['graphs', 'data'],
    'desc': 'Plot temperature and humidity as they change.',
    'objetivo': 'Draw a graph on the computer showing temperature and humidity in real time.',
    'material': ['Board and USB cable', 'A glass of warm water (optional)'],
    'pasos': [
        f'Build the script with {chip("ctl", "por siempre")} and inside it {chip("out", "añade al gráfico")}.',
        'Click the block\'s arrow to get two slots. Put the temperature in one and the humidity in the other.',
        'Add a half-second wait.',
        'Open the <b>Graph</b> window from the <b>Output</b> category and start the program.',
        'Experiment: cover the board with your hand, breathe on it, hold it near a glass of warm water…',
    ],
    'solucion': '',
    'ciencia': '<p>A graph is a way of <b>seeing</b> numbers. The line that goes up and down tells a story: when did you breathe on it? when did you take your hand away? In the graph window you can use <b>export data to CSV file</b> to save the data and analyse it later.</p>',
    'retos': ['Add light as a third line.', 'Export the data and open it in the <a href="../cansat/analizador.html">analyser</a>.'],
})

# 6 -----------------------------------------------------------------------
P.append({
    'slug': 'sensor-de-luz', 'titulo': 'Sun or shade?', 'n': 6, 'nivel': 2, 'tiempo': '30 min',
    'conceptos': ['conditionals', 'light'],
    'desc': 'Decide with “if… else” using the light sensor.',
    'objetivo': 'Make the board show a sun if there is light and a moon if it is dark. You will learn to make decisions with <b>if… else</b>.',
    'material': ['Board and USB cable'],
    'pasos': [
        f'Click {chip("ms", "ms luz")} with the board uncovered and then covered. Write down both values.',
        'Choose a number in between: it will be your <b>threshold</b>.',
        f'Inside a {chip("ctl", "por siempre")}, put {chip("ctl", "si … si no")}.',
        f'In the hexagonal slot put {chip("op", "… < …")} with the light and your threshold.',
        'At the top draw a moon; at the bottom (else), a sun.',
    ],
    'solucion': '',
    'ciencia': '<p>A <b>threshold</b> is the boundary that decides between two options. Satellites use light sensors to know where the Sun is and to point their solar panels.</p>',
    'retos': ['Secondary mission idea: it is dark inside the can. Can you detect when the lid is opened?',
              'Replace the sun and moon with colours using the <b>set display color</b> block.'],
})

# 7 -----------------------------------------------------------------------
P.append({
    'slug': 'detector-de-caida', 'titulo': 'Fall detector', 'n': 7, 'nivel': 2, 'tiempo': '40 min',
    'conceptos': ['accelerometer', 'experiment'],
    'desc': 'The accelerometer knows when the board is falling and when it hits.',
    'objetivo': 'Use the accelerometer to find out what happens during a fall and make the board beep when it lands.',
    'material': ['Board and a long USB cable', 'A cushion or a box of crumpled paper'],
    'pasos': [
        f'With the board lying still, click {chip("ms", "ms aceleración z m/s²")}. You should get a number close to 10.',
        'Make a graph of the z acceleration with a 50 ms wait.',
        'With the graph open, drop the board <b>about 30 cm onto the cushion</b> (hold the cable). What does the line do?',
        f'Now make a script that beeps when there is a hard bump: if the {chip("op", "valor absoluto de")} the acceleration goes over 25.',
    ],
    'pistas': ['During the fall the line drops almost to 0; on impact there is a huge peak.'],
    'solucion': '',
    'ciencia': '<p>Lying still, the board feels <b>gravity</b>: about 10 m/s². While it falls freely, it “floats” and reads almost 0, just like astronauts on the Space Station. When the parachute is open and it falls at constant speed, it reads about 10 again. With this sensor we will know when the parachute opened!</p>',
    'retos': ['Secondary mission: after landing, make it beep every 3 seconds so you can find the CanSat.',
              'Count how many bumps the board has had with a variable.'],
})

# 8 -----------------------------------------------------------------------
P.append({
    'slug': 'sensor-dht22', 'titulo': 'The DHT22 sensor', 'n': 8, 'nivel': 2, 'tiempo': '40 min',
    'conceptos': ['external sensor', 'compare'],
    'desc': 'Connect your first external sensor and compare it with the board\'s.',
    'objetivo': 'Connect the DHT22 to the shield, read temperature and humidity, and compare them with the board\'s sensor.',
    'material': ['Board in the shield (selector on 3.3 V)', 'DHT22 sensor and 3 wires', '<span class="lib">Temperature Humidity (DHT11, DHT22)</span> library'],
    'antes': '<p>Connect the DHT22 with the board switched off as explained in <a href="../material/dht22.html">DHT22 sensor</a>: <b>+ to V</b>, <b>− to G</b> and <b>OUT to S</b>, all on row <b>P1</b>.</p>',
    'pasos': [
        'Plug in the USB and add the DHT22 library.',
        f'Click {chip("sen", "temperatura (ºC) del DHT22 en pin 1")}. Do you get a sensible number?',
        'Plot both temperatures on the graph at the same time: the DHT22\'s and the board\'s.',
        'Wait 5 minutes with the program running. Which reads higher? Do the lines drift apart?',
        'Write the results in the mission log.',
    ],
    'pistas': ['The DHT22 only measures every 2 seconds. If you ask faster, it repeats the last value.',
               'If it reads 0, check the wires and that the pin number is 1.'],
    'solucion': '',
    'ciencia': '<p>The board usually reads 2 or 3 degrees more than the DHT22: its chip warms up while working. That is why the CanSat\'s “official” temperature sensor will be the DHT22, placed next to a hole in the can. Comparing instruments is what scientists do to know which one they can trust.</p>',
    'retos': ['Compare the two humidities too.', 'Put the DHT22 in the fridge for two minutes (without the board!) and see how long it takes to get back to classroom temperature.'],
})

# 9 -----------------------------------------------------------------------
P.append({
    'slug': 'barometro', 'titulo': 'Pressure and altitude with the BMP280', 'n': 9, 'nivel': 2, 'tiempo': '45 min',
    'conceptos': ['pressure', 'altitude'],
    'desc': 'Measure pressure and find out how many centimetres you climb.',
    'objetivo': 'Connect the BMP280, measure air pressure and use it to know how far the board has risen from the ground.',
    'material': ['Board and shield', 'BMP280 module and 4 wires', '<span class="lib">Barometric Pressure (BMX280)</span> library', 'Stairs or a table'],
    'antes': '<p>Connect the BMP280 to the I2C header with the board switched off, as explained in <a href="../material/bmp280.html">BMP280 sensor</a>.</p>',
    'pasos': [
        f'Click {chip("sen", "bmp280 conectado")}. If it says true, the sensor is responding.',
        f'Click {chip("sen", "presión del bmx280")}. Divide by 100 to get it in hectopascals (hPa).',
        f'When the program starts, say where the ground is: {chip("sen", "bmx280 establecer altitud de referencia 0 metros")}.',
        f'Plot {chip("sen", "bmx280 altitud (cm)")} on the graph.',
        'Start it with the board on the floor. Then lift it onto the table, up to your head, up a floor… How many centimetres does it show?',
    ],
    'pistas': ['The altitude moves a little even when the board is still: that is normal, a few centimetres of “noise”.',
               'If you change place, set the reference altitude to 0 again.'],
    'solucion': '',
    'ciencia': '<p>The higher you go, the less air is above you and the lower the pressure. Near the ground, rising 8 metres makes the pressure drop by 1 hPa. Aircraft and satellites returning to Earth use this trick to know how high they are.</p>',
    'retos': ['Measure the height of your school, floor by floor. Compare it with what the caretaker says or a plan of the building.',
              'Show the altitude in metres on the display (what do you need to divide by?).'],
})

# 10 ----------------------------------------------------------------------
P.append({
    'slug': 'caja-negra', 'titulo': 'The black box', 'n': 10, 'nivel': 3, 'tiempo': '45 min',
    'conceptos': ['files', 'CSV'],
    'desc': 'Store the data in the board\'s memory in case communication fails.',
    'objetivo': 'Store the time, temperature, pressure and altitude every second in a file inside the board, to get it back after the flight.',
    'material': ['Board with the DHT22 and BMP280 connected', '<span class="lib">Files</span> library', 'Optional: microSD card (MicroPython only)'],
    'antes': '<p>Aircraft carry a <b>black box</b> that records everything. If WiFi fails during the flight, our CanSat will have its own black box: a file with the data separated by commas. This format is called <b>CSV</b> and every spreadsheet understands it.</p>',
    'pasos': [
        f'At the start, make a new file name: “vuelo” + (number of files + 1) + “.csv”. That way each power-on has its own file (vuelo1.csv, vuelo2.csv…) and <b>a flight is never deleted</b>. Store it in the variable <code>file</code>.',
        'Write the first line with the headings: <code>t,temp,pres,alt</code>.',
        f'Wait until button A is pressed with {chip("ctl", "espera hasta que")} and {chip("in", "botón A")}. That way the memory does not fill up before the launch.',
        f'Reset the {chip("in", "cronómetro")} and repeat 300 times (5 minutes): add a line with the time in seconds, the temperature, the pressure and the altitude, separated by commas.',
        f'To take <b>exactly</b> one reading per second, add 1000 to the variable <code>next</code> and wait until the timer reaches that number. With {chip("ctl", "espera 1000 milisegundos")} the rhythm drifts, because reading the sensors also takes time.',
        'At the end, close the file and show “END”.',
        'To get it back: connect the board, open the gear menu ⚙️ and choose <b>download file from board</b>. If you do not see the option, click the gear while holding Shift.',
    ],
    'pistas': ['The timer counts milliseconds: divide by 1000 to get seconds.',
               'Use the <b>join</b> block to build the line: t , temp , alt.'],
    'solucion': '',
    'ciencia': '<p>The board memory is not erased when the battery is removed. That is why the data are still there when you pick it up. And since each power-on creates a new file, if the battery comes loose mid-flight and the board restarts, the first file is still intact.</p><p>Pressure is stored in pascals (Pa): divide by 100 to get hectopascals (hPa). The <a href="../cansat/analizador.html">flight analyser</a> does it for you.</p><p>Want to save it on a microSD card too? MicroBlocks cannot; MicroPython can: see <a href="../placa/microsd.html">The microSD card</a> and the MicroPython solution below.</p>',
    'retos': ['Add the humidity as a fifth column.', 'Make the display show a blinking dot while recording.', 'Connect the GPS and add two more columns: <code>lat</code> and <code>lon</code>.'],
})

# 11 ----------------------------------------------------------------------
P.append({
    'slug': 'mensajes-wifi', 'titulo': 'Messages between two boards', 'n': 11, 'nivel': 3, 'tiempo': '45 min',
    'conceptos': ['communication', 'WiFi'],
    'desc': 'One board creates its own WiFi network and the other sends it messages.',
    'objetivo': 'Get two boards to send each other messages over WiFi, with no router: the ground station creates its own network and the CanSat joins it.',
    'material': ['Two boards and two USB cables (or one computer per board)', '<span class="lib">WiFi Radio</span> library on both'],
    'antes': '''<p>The <b>ground station</b> creates an <b>access point</b>: its own WiFi network, like the one a phone makes when sharing its data. The CanSat joins that network. After that, everything one board sends with <b>WiFi Radio</b> is received by the other.</p>
<div class="caja aviso"><h3>Each team, its own network</h3><p>Use a different network name for each team (CAN1, CAN2…) and a password of <b>at least 8 characters</b>. If two teams use the same name, their messages will get mixed up.</p></div>''',
    'pasos': [
        'On the <b>ground</b> board: create the access point, choose group 1 and, forever, if a message has arrived, show it.',
        'On the <b>CanSat</b> board: connect to that network with the same password, choose group 1 and, when A is pressed, send a text.',
        'Switch on the ground board first and then the CanSat.',
        'Press A on the CanSat. Does the message appear on the ground?',
    ],
    'pistas': ['If nothing arrives, click <b>IP address</b> on both boards. If it shows 0.0.0.0, that board is not connected.',
               'The ground board usually has the address 192.168.4.1.'],
    'solucion': '',
    'ciencia': '<p>WiFi uses invisible radio waves, like those of a car radio but much faster. In open ground, with no obstacles, they reach tens of metres. Walls and bodies block them: that is why the ground station should be able to “see” the CanSat.</p>',
    'retos': ['Make the ground reply “RECEIVED” and the CanSat show it.',
              'Move the boards apart little by little in the playground. How far do the messages reach?'],
})

# 12 ----------------------------------------------------------------------
P.append({
    'slug': 'telemetria', 'titulo': 'Telemetry: live data', 'n': 12, 'nivel': 3, 'tiempo': '60 min',
    'conceptos': ['telemetry', 'name = value pairs'],
    'desc': 'The CanSat sends temperature and altitude; the ground plots them.',
    'objetivo': 'Send the temperature and altitude from the CanSat every second and plot them on the ground station graph.',
    'material': ['Two boards', 'The CanSat with the DHT22 and the BMP280', '<span class="lib">WiFi Radio</span>, DHT22 and BMX280 libraries'],
    'antes': '<p><b>Telemetry</b> means “measuring at a distance”. So the ground knows which number is which, we will send <b>pairs</b>: a short name and a number, like <code>T = 21</code> or <code>A = 350</code>.</p>',
    'pasos': [
        f'On the <b>CanSat</b>, forever: {chip("wifi", "envía par T = … por wifi")} with the DHT22 temperature, then {chip("wifi", "envía par A = … por wifi")} with the altitude, and wait 1 second.',
        'On the <b>ground</b>, create two variables: <code>temperature</code> and <code>altitude</code>.',
        f'When a message arrives, look at its name with {chip("wifi", "último texto recibido por wifi")}: if it is “T”, store {chip("wifi", "último número recibido por wifi")} in temperature; if it is “A”, in altitude.',
        'In another ground script, add both variables to the graph every second.',
        'Test it by carrying the CanSat up and down the stairs while watching the graph.',
    ],
    'pistas': ['Numbers travel without decimals. That is why we send the altitude in centimetres.',
               'First check that program 11 works.'],
    'solucion': '',
    'ciencia': '<p>Space probes send telemetry in the same way: every value with its label. That way, even if a message is lost on the way, the others still make sense.</p>',
    'retos': ['Also send the pressure in hPa with the label “P”.',
              'Combine this program with the black box: the CanSat sends <b>and</b> stores. You will find it in <a href="../cansat/programa-final.html">The final program</a>.'],
})

for p in P:
    p['practica'] = True

SECCION = {
    'id': 'programas', 'num': '04', 'titulo': 'First programs', 'corto': 'Programs', 'numerada': True,
    'desc': '12 guided programs with MicroBlocks: from the countdown to live telemetry.',
    'intro': f'<p>Twelve challenges from easy to hard. Each one has an objective, steps, hints, a block solution and extra challenges. When you finish one, mark it as done. You have done <b data-progreso="{len(P)}">0 of {len(P)}</b>.</p>'
             '<div class="caja prof"><h3>Recommended route</h3><p>1 to 5: just the board (no wires). 6 and 7: experiments with the board\'s sensors. 8 and 9: external sensors. 10 to 12: what the CanSat needs to fly.</p></div>',
    'paginas': P,
}


# MicroBlocks text solutions: blocks, draggable image, .ubp and «Open in MicroBlocks» ---------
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


# Simulators for the first challenges ----------------------------------------------------------------
def _aplica_simuladores():
    from simuladores import SIMS, SCRIPT
    for p in P:
        if p['slug'] in SIMS:
            p['sim'] = SIMS[p['slug']] + SCRIPT


_aplica_simuladores()
