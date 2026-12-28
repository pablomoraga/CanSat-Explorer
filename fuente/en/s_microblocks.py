from bloques import chip, programa, guion, hat, cmd, c_blk, s, n, m, rep, bool_, col, v  # noqa: F401

IDE_SVG = '''<svg viewBox="0 0 680 360" role="img" aria-label="Diagram of the MicroBlocks window: top bar with USB connection and start and stop buttons, categories on the left, block palette in the middle and scripting area on the right">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<rect x="10" y="10" width="660" height="320" rx="10" fill="#fff" stroke="#141d33" stroke-width="2"/>
<rect x="10" y="10" width="660" height="40" rx="10" fill="#3b4250"/><rect x="10" y="40" width="660" height="10" fill="#3b4250"/>
<circle cx="40" cy="30" r="11" fill="#2fb44a"/><path d="M35 30h10M40 25v10" stroke="#fff" stroke-width="2"/>
<rect x="64" y="20" width="20" height="20" rx="4" fill="#5b6475"/><rect x="92" y="20" width="20" height="20" rx="4" fill="#5b6475"/><rect x="120" y="20" width="20" height="20" rx="4" fill="#5b6475"/>
<circle cx="610" cy="30" r="11" fill="#e8483a"/><rect x="605" y="25" width="10" height="10" fill="#fff"/>
<circle cx="640" cy="30" r="11" fill="#2fb44a"/><path d="M636 24l9 6-9 6z" fill="#fff"/>
<rect x="10" y="50" width="120" height="280" fill="#eceff3"/>
<g font-size="12">''' + ''.join(
    f'<rect x="18" y="{60+i*26}" width="104" height="20" rx="4" fill="{c}"/><text x="26" y="{74+i*26}" fill="#fff" font-weight="700">{t}</text>'
    for i, (t, c) in enumerate([('Output', '#3A73C9'), ('Input', '#B9479A'), ('Pins', '#7A57B8'), ('Control', '#D18C25'),
                                ('Operators', '#4E9E3A'), ('Variables', '#D3732A'), ('Data', '#C8443F')])) + '''
<rect x="18" y="250" width="104" height="22" rx="4" fill="#fff" stroke="#9aa6b8"/><text x="26" y="265" font-weight="700">+ Library</text>
</g>
<rect x="130" y="50" width="190" height="280" fill="#f6f7f9"/>
<g>''' + ''.join(f'<rect x="142" y="{66+i*34}" width="{w}" height="24" rx="6" fill="#D18C25"/>' for i, w in enumerate([120, 150, 96, 140, 110, 130])) + '''</g>
<rect x="320" y="50" width="350" height="280" fill="#fbfbfc"/>
<rect x="360" y="90" width="150" height="30" rx="14" fill="#D18C25"/><text x="372" y="110" fill="#fff" font-weight="700">when started</text>
<rect x="360" y="122" width="200" height="28" rx="5" fill="#4852BF"/><text x="372" y="141" fill="#fff" font-weight="700">scroll text</text><rect x="476" y="128" width="72" height="16" rx="3" fill="#fff"/>
<rect x="520" y="230" width="120" height="34" rx="17" fill="#fff" stroke="#141d33"/><text x="534" y="252">say: «23»</text>
<g font-size="12" font-weight="700" fill="#ff5a36">
<text x="30" y="352">① USB connection</text><text x="150" y="352">② Categories and palette</text><text x="360" y="352">③ Scripting area</text><text x="560" y="352">④ Stop / start</text>
</g>
</g></svg>'''

PAGINAS = [
    {
        'slug': 'que-es-microblocks',
        'titulo': 'What is MicroBlocks?',
        'desc': 'A block language that talks live to the board.',
        'html': f'''
<p><b>MicroBlocks</b> is a free program for programming boards with <b>coloured blocks</b> that click together like puzzle pieces. It runs in the browser and is available in many languages.</p>
<h2>Its superpower: it is “live”</h2>
<p>In other programs you write the program, send it to the board and wait. Not in MicroBlocks: <b>you click a block and the board does it straight away</b>. If you change a number while the program is running, the board changes at once. That lets you try out ideas very quickly, like a scientist doing experiments.</p>
{programa(guion(cmd("led", "anima el texto", s("Hello!"))))}
<p class="hint">Try it: with the board connected, click this block in MicroBlocks and the message will scroll across the LED display.</p>
<h2>Its four key ideas</h2>
<div class="dos">
<div class="caja"><h3>⚡ Live</h3><p>Nothing to download: every change reaches the board instantly. Click a block and it runs.</p></div>
<div class="caja"><h3>🧑‍🤝‍🧑 Multitasking</h3><p>Several scripts run at once without getting in each other's way: one measures, another sends the data and another watches for the landing.</p></div>
<div class="caja"><h3>🔋 Autonomous</h3><p>The program stays stored on the board and keeps running on the battery, with no computer. Just what a satellite needs!</p></div>
<div class="caja"><h3>🔁 Portable</h3><p>The same blocks work on the micro:bit, CoCube, micro:STEAMakers and many other boards.</p></div>
</div>
<h2>An example with three scripts at once</h2>
<p>The first makes a dot blink (the CanSat is “alive”), the second shows the temperature when you press A and the third beeps when you cover the light sensor. They all run at the same time:</p>
{programa(
    guion(hat("ctl", "al empezar"), c_blk("ctl", "por siempre", [cmd("ms", "ms enciende x", n(3), "y", n(3), "con", col("#2f7bff")), cmd("ctl", "espera", n(500), "milisegundos"), cmd("ms", "ms limpia la pantalla"), cmd("ctl", "espera", n(500), "milisegundos")])),
    guion(hat("ctl", "cuando se pulse el botón", m("A")), cmd("led", "anima el texto", rep("ms", "ms temperatura ºC"))),
    guion(hat("ctl", "cuando", bool_("op", rep("ms", "ms luz"), "<", n(10))), cmd("snd", "toca la nota", m("do"), "en la octava", n(1), "durante", n(200), "ms")),
    libs=["micro:STEAMakers", "Pantalla LED", "Tonos"])}
<h2>Whole numbers only</h2>
<p>MicroBlocks works with whole numbers: 7 divided by 2 gives 3. That is why we measure altitude in <b>centimetres</b> and time in <b>milliseconds</b>: that way we don't lose precision.</p>
<p class="hint">More about MicroBlocks on <a href="https://pablomoraga.github.io/microbit-en-el-aula/conoce/microblocks.html" target="_blank" rel="noopener">micro:bit en el aula</a> and <a href="https://pablomoraga.github.io/Descifrando-CoCube/microblocks/index.html" target="_blank" rel="noopener">Descifrando CoCube</a> (in Spanish).</p>
<div class="caja ciencia"><h3>Who makes it?</h3><p>MicroBlocks is an open-source project created by an international team of educators and programmers. Visit its website at <a href="https://microblocks.fun/" target="_blank" rel="noopener">microblocks.fun</a>.</p></div>
'''
    },
    {
        'slug': 'abrir-y-conectar',
        'titulo': 'Open MicroBlocks and connect the board',
        'desc': 'First steps: open the editor, choose your language and connect over USB.',
        'html': f'''
<ol class="pasos">
<li>Open <b>Google Chrome</b> or <b>Microsoft Edge</b> (Firefox and Safari cannot connect to the board).</li>
<li>Go to <a href="https://microblocks.fun/run/microblocks.html" target="_blank" rel="noopener">microblocks.fun/run</a>. If you prefer, you can also download the app from <a href="https://microblocks.fun/download" target="_blank" rel="noopener">microblocks.fun/download</a>.</li>
<li>To change the language, click the <b>globe</b> icon 🌐 in the top bar and choose yours.</li>
<li>Connect the board to the computer with a USB <b>data</b> cable.</li>
<li>Click the <b>USB</b> icon in the top bar and, in the browser window, choose the board's port and click <b>Connect</b>.</li>
<li>When the USB icon turns <b>green</b>, the board is connected!</li>
</ol>
<figure>{IDE_SVG}<figcaption>The parts of the MicroBlocks window.</figcaption></figure>
<div class="caja aviso"><h3>If no port appears</h3><ul>
<li>Try another cable: many phone charging cables <b>do not carry data</b>.</li>
<li>Some computers need the driver for the board's USB chip (CH340). There are instructions in the <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">board documentation</a>.</li>
<li>Close other tabs or programs that might be using the board.</li>
</ul></div>
'''
    },
    {
        'slug': 'firmware',
        'titulo': 'Prepare the board (firmware)',
        'desc': 'Install the MicroBlocks “translator” on the board. You only do it once.',
        'html': '''
<p>For the board to understand the blocks, it needs a small program inside called <b>firmware</b>. It is like teaching it the MicroBlocks language. You install it <b>just once</b> (and when there is a new version).</p>
<ol class="pasos">
<li>Connect the board over USB.</li>
<li>In MicroBlocks, click the <b>gear</b> icon ⚙️ in the top bar.</li>
<li>Choose <b>update firmware on board</b>.</li>
<li>In the list of boards, choose <b>micro:STEAMakers</b>.</li>
<li>Wait for it to finish (it takes a minute). Do not unplug the cable in the meantime.</li>
<li>Connect again with the USB icon. When the board is ready, MicroBlocks will load the <span class="lib">micro:STEAMakers</span> library by itself.</li>
</ol>
<div class="caja aviso"><h3>If the board is not in the list</h3><p>Use the MicroBlocks pilot version, which includes the newest boards: <a href="https://microblocks.fun/run-pilot/microblocks.html" target="_blank" rel="noopener">microblocks.fun/run-pilot</a>.</p></div>
<div class="caja prof"><h3>For teachers</h3><p>It is worth installing the firmware on every board before the first session and checking that each one connects. Number the boards and cables with a sticker: it saves a lot of time.</p></div>
'''
    },
    {
        'slug': 'la-ventana',
        'titulo': 'Get to know the MicroBlocks window',
        'desc': 'Categories, palette, scripting area, speech bubbles and graphs.',
        'html': '',
    },
    {
        'slug': 'bibliotecas',
        'titulo': 'Adding libraries',
        'desc': 'The extra block drawers for the sensors and WiFi.',
        'html': '''
<p>MicroBlocks comes with the basic blocks. For the sensors and WiFi you need to add <b>libraries</b>: new drawers of blocks. Click <b>+ Library</b> (below the categories), open the folder and choose the library.</p>
<div class="tabla"><table>
<tr><th>Library</th><th>Folder</th><th>What for</th></tr>
<tr><td><span class="lib">micro:STEAMakers</span></td><td>Kits and Boards</td><td>The board's sensors: temperature, humidity, light, sound, accelerometer… (it usually loads by itself)</td></tr>
<tr><td><span class="lib">LED Display</span></td><td>(main)</td><td>Messages and pictures on the LED display</td></tr>
<tr><td><span class="lib">Tone</span></td><td>(main)</td><td>Notes on the buzzer</td></tr>
<tr><td><span class="lib">Temperature Humidity (DHT11, DHT22)</span></td><td>Sensing</td><td>The DHT22 sensor</td></tr>
<tr><td><span class="lib">Barometric Pressure (BMX280)</span></td><td>Sensing</td><td>The BMP280 sensor</td></tr>
<tr><td><span class="lib">WiFi Radio</span></td><td>Network</td><td>Send and receive data between boards (also loads <span class="lib">WiFi</span>)</td></tr>
<tr><td><span class="lib">Files</span></td><td>Other</td><td>Store data in the board's memory</td></tr>
</table></div>
<div class="caja ciencia"><h3>Did you know…?</h3><p>Libraries are made of blocks too: they are written in MicroBlocks. If you right-click a library block and choose to show its definition, you can see how it is programmed inside.</p></div>
'''
    },
    {
        'slug': 'guardar-y-abrir',
        'titulo': 'Saving and opening projects',
        'desc': 'Save on the computer and understand what stays inside the board.',
        'html': '',
    },
    {
        'slug': 'problemas',
        'titulo': 'Common problems',
        'desc': 'What to do when something does not work.',
        'html': '''
<div class="tabla"><table>
<tr><th>If this happens…</th><th>Try this</th></tr>
<tr><td>The USB icon does not turn green</td><td>Change the cable (it must be a data cable), close other MicroBlocks tabs, unplug and plug in again.</td></tr>
<tr><td>The <b>ms…</b> blocks do not appear</td><td>Add the <span class="lib">micro:STEAMakers</span> library or reinstall the firmware choosing micro:STEAMakers.</td></tr>
<tr><td>The DHT22 reads 0</td><td>Check that the signal goes to <b>S</b> on row <b>P1</b> and that the block says pin <b>1</b>. Wait 2 seconds between readings.</td></tr>
<tr><td><b>bmp280 connected</b> reports false</td><td>Check the four wires. SDA and SCL are often mixed up: try swapping them.</td></tr>
<tr><td>The board does not start on the battery</td><td>Is anything connected to P0? Remove it. Is the battery charged?</td></tr>
<tr><td>No data arrives over WiFi</td><td>Both boards must use the same network name, password and group. Switch the ground station on first.</td></tr>
<tr><td>Everything is acting strangely</td><td>Press ■ (stop), unplug, count to five and plug in again. It works more often than you would think.</td></tr>
</table></div>
'''
    },
]

SECCION = {
    'id': 'microblocks', 'num': '03', 'titulo': 'MicroBlocks', 'corto': 'MicroBlocks',
    'desc': 'Open the editor, prepare the board, get to know the window, add libraries and solve problems.',
    'intro': '<p>MicroBlocks is the language we will use to give instructions to the CanSat. Follow these pages in order the first time: in one session you will have the board connected and obeying.</p>',
    'paginas': PAGINAS,
}


def _badge(x, y, k):
    return (f'<g><circle cx="{x}" cy="{y}" r="12" fill="#1f63c6" stroke="#fff" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{k}</text></g>')


VENTANA_SVG = ('<svg viewBox="0 0 720 400" role="img" aria-label="MicroBlocks window with eight numbered areas">'
    '<defs><filter id="sv" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#0b1a3a" flood-opacity=".25"/></filter></defs>'
    '<g font-family="system-ui,sans-serif" font-size="12" fill="#101a2c">'
    '<rect x="10" y="10" width="700" height="370" rx="14" fill="#fff" stroke="#0b1a3a" stroke-width="2" filter="url(#sv)"/>'
    '<path d="M10 24a14 14 0 0 1 14-14h672a14 14 0 0 1 14 14v30H10z" fill="#2d3442"/>'
    '<circle cx="34" cy="32" r="11" fill="#2fb44a"/><path d="M29 32h10M34 27v10" stroke="#fff" stroke-width="2.2"/>'
    '<g fill="#c9d1dd"><circle cx="70" cy="32" r="9" fill="none" stroke="#c9d1dd" stroke-width="2"/><path d="M61 32h18M70 23c-4 5-4 13 0 18M70 23c4 5 4 13 0 18" stroke="#c9d1dd" stroke-width="1.5" fill="none"/>'
    '<rect x="92" y="23" width="14" height="18" rx="2"/><circle cx="128" cy="32" r="8" fill="none" stroke="#c9d1dd" stroke-width="3" stroke-dasharray="4 2"/></g>'
    '<rect x="520" y="22" width="56" height="20" rx="4" fill="#3c4556"/><path d="M528 37l8-9 8 6 8-8 8 4" stroke="#5aa9ff" stroke-width="2" fill="none"/>'
    '<circle cx="636" cy="32" r="12" fill="#e8483a"/><rect x="631" y="27" width="10" height="10" rx="1" fill="#fff"/>'
    '<circle cx="672" cy="32" r="12" fill="#2fb44a"/><path d="M668 26l9 6-9 6z" fill="#fff"/>'
    '<rect x="10" y="54" width="130" height="326" fill="#eef1f5"/>'
    + ''.join(f'<rect x="20" y="{66 + i * 27}" width="110" height="21" rx="5" fill="{c}"/><text x="30" y="{81 + i * 27}" fill="#fff" font-weight="700">{t}</text>'
              for i, (t, c) in enumerate([('Output', '#3A73C9'), ('Input', '#B9479A'), ('Pins', '#7A57B8'), ('Control', '#D18C25'),
                                          ('Operators', '#4E9E3A'), ('Variables', '#D3732A'), ('Data', '#C8443F')]))
    + '<line x1="20" y1="260" x2="130" y2="260" stroke="#c9d1dd"/>'
    '<rect x="20" y="268" width="110" height="21" rx="5" fill="#2E8C83"/><text x="30" y="283" fill="#fff" font-weight="700">micro:STEAM…</text>'
    '<rect x="20" y="295" width="110" height="21" rx="5" fill="#4852BF"/><text x="30" y="310" fill="#fff" font-weight="700">LED Display</text>'
    '<rect x="20" y="330" width="110" height="24" rx="5" fill="#fff" stroke="#9aa6b8"/><text x="30" y="346" font-weight="700">+ Add Library</text>'
    '<rect x="140" y="54" width="200" height="326" fill="#f6f7f9"/>'
    + ''.join(f'<rect x="152" y="{70 + i * 38}" width="{w}" height="26" rx="6" fill="#D18C25"/><rect x="152" y="{70 + i * 38}" width="{w}" height="4" rx="2" fill="#fff" opacity=".18"/>'
              for i, w in enumerate([118, 160, 98, 150, 120, 136, 104, 140]))
    + '<rect x="340" y="54" width="370" height="326" fill="#fbfcfd"/>'
    '<g transform="translate(380 92)"><rect width="120" height="30" rx="14" fill="#D18C25"/><text x="12" y="20" fill="#fff" font-weight="700">when started</text>'
    '<rect y="32" width="230" height="30" rx="5" fill="#4852BF"/><text x="12" y="52" fill="#fff" font-weight="700">scroll text</text><rect x="110" y="38" width="108" height="18" rx="3" fill="#fff"/><text x="118" y="51" font-weight="600">CAN-1 READY</text>'
    '<rect y="64" width="190" height="30" rx="5" fill="#D18C25"/><text x="12" y="84" fill="#fff" font-weight="700">forever</text><rect y="94" width="16" height="44" fill="#D18C25"/>'
    '<rect x="16" y="96" width="200" height="30" rx="5" fill="#3A73C9"/><text x="28" y="116" fill="#fff" font-weight="700">graph</text><rect x="138" y="102" width="70" height="18" rx="9" fill="#2E8C83"/>'
    '<rect y="136" width="190" height="12" rx="4" fill="#D18C25"/></g>'
    '<g transform="translate(560 270)"><rect width="128" height="40" rx="18" fill="#fff" stroke="#0b1a3a" stroke-width="1.5"/><path d="M24 40l-6 12 18-12" fill="#fff" stroke="#0b1a3a" stroke-width="1.5"/><text x="20" y="25" font-size="14">say: 23 ºC</text></g>'
    + _badge(150, 80, 1) + _badge(132, 342, 2) + _badge(348, 76, 3) + _badge(380, 86, 4)
    + _badge(96, 54, 5) + _badge(548, 54, 6) + _badge(34, 54, 7) + _badge(654, 54, 8)
    + '</g></svg>')

VENTANA_HTML = f'''
<figure>{VENTANA_SVG}<figcaption>The eight areas of the MicroBlocks window.</figcaption></figure>
<div class="tabla"><table>
<tr><th>No.</th><th>Area</th><th>What it is for</th></tr>
<tr><td>1</td><td><b>Categories</b></td><td>Output, Input, Pins, Control, Operators, Variables, Data and My Blocks, each with its own colour.</td></tr>
<tr><td>2</td><td><b>Libraries</b></td><td>The loaded libraries (micro:STEAMakers, LED Display…) and the <b>Add Library</b> button.</td></tr>
<tr><td>3</td><td><b>Palette</b></td><td>The blocks of the chosen category. Drag them into the scripting area.</td></tr>
<tr><td>4</td><td><b>Scripting area</b></td><td>This is where programs are built. Click a script to run it on the board.</td></tr>
<tr><td>5</td><td><b>Language, settings and file</b></td><td>The globe changes the language; the gear updates the firmware; the page icon opens and saves projects.</td></tr>
<tr><td>6</td><td><b>Graph</b></td><td>Shows live the values sent with {chip("out", "añade al gráfico")}. From here you can export the data to CSV.</td></tr>
<tr><td>7</td><td><b>Connect</b></td><td>Connects the board over USB. It turns green when connected.</td></tr>
<tr><td>8</td><td><b>Start and stop</b></td><td>Starts all the {chip("ctl", "al empezar")} scripts or stops them.</td></tr>
</table></div>
<h2>Which block to start with</h2>
<div class="tabla"><table>
<tr><th>Block</th><th>When it starts</th></tr>
<tr><td>{chip("ctl", "al empezar")}</td><td>When the board is switched on (on the battery too) or when you press start.</td></tr>
<tr><td>{chip("ctl", "cuando se pulse el botón A")}</td><td>When you press A, B or both together.</td></tr>
<tr><td>{chip("ctl", "cuando …")}</td><td>When something becomes true, for example when the light drops below 10.</td></tr>
<tr><td>{chip("ctl", "al recibir …")}</td><td>When another script broadcasts that message.</td></tr>
</table></div>
<h2>Tricks you will use all the time</h2>
<ul>
<li><b>Test without building anything:</b> click any block, even in the palette. The board does it straight away; if it is a round block, a bubble shows its value.</li>
<li><b>To delete</b> a block, drag it back to the palette.</li>
<li><b>Right-click</b> a block: duplicate, delete or show help.</li>
<li>The {chip("out", "di")} block shows a bubble with a value above the script: very useful for seeing what is going on.</li>
</ul>
'''

BLOQUES_HTML = f'''
<p>Almost every CanSat program is made with these blocks.</p>
<div class="dos">
<div><h3>Repeat</h3>{programa(guion(c_blk("ctl", ["repite", n(3), "veces"], [cmd("snd", "toca la nota", m("do"), "en la octava", n(1), "durante", n(200), "ms")])))}<p>Does what is inside several times.</p></div>
<div><h3>Forever</h3>{programa(guion(hat("ctl", "al empezar"), c_blk("ctl", "por siempre", [cmd("out", "añade al gráfico", rep("ms", "ms luz")), cmd("ctl", "espera", n(500), "milisegundos")])))}<p>Never ends. Good for measuring non-stop.</p></div>
<div><h3>Wait</h3>{programa(guion(cmd("ctl", "espera", n(1000), "milisegundos")))}<p>In milliseconds: 1000 is one second.</p></div>
<div><h3>Decide</h3>{programa(guion(c_blk("ctl", ["si", bool_("op", rep("ms", "ms temperatura ºC"), ">", n(30))], [cmd("led", "anima el texto", s("HOT"))], ["si no"], [cmd("led", "anima el texto", s("OK"))])))}<p>If the question is true, it goes one way; if not, the other. The arrow on the block adds the “else”.</p></div>
<div><h3>Remember</h3>{programa(guion(cmd("var", "asigna a", m("altura"), "el valor", n(0)), cmd("var", "aumenta", m("altura"), "en", n(1))))}<p>A variable stores a number. You create it in the Variables category.</p></div>
<div><h3>Wait for something to happen</h3>{programa(guion(cmd("ctl", "espera hasta que", bool_("in", "botón", m("A")))))}<p>The program stays still until the condition is true. We will use it to start recording just before launch.</p></div>
</div>
<div class="caja ciencia"><h3>Whole numbers only</h3><p>MicroBlocks does not use decimals: 7 divided by 2 is 3. If you need more precision, work in centimetres or milliseconds.</p></div>
'''

GUARDAR_HTML = '''
<p>Everything is under the <b>page</b> icon at the top left.</p>
<div class="tabla"><table>
<tr><th>Option</th><th>What it does</th></tr>
<tr><td><b>Save</b></td><td>Downloads the project as a <code>.ubp</code> file. Name it with the team and the date, for example <code>can1-telemetry-12mar</code>.</td></tr>
<tr><td><b>New</b></td><td>Starts an empty project.</td></tr>
<tr><td><b>Open</b></td><td>Opens a <code>.ubp</code> file from your computer. You can also drag it onto the window.</td></tr>
<tr><td><b>Open from board</b></td><td>Reads the program stored inside the board. Very useful if someone forgot to save.</td></tr>
<tr><td><b>Copy project URL to clipboard</b></td><td>Creates a link with the program so you can send it to someone else.</td></tr>
</table></div>
<h2>The program stays on the board</h2>
<p>While it is connected, MicroBlocks keeps saving the program <b>inside the board</b>. If you unplug it and power it from the battery, the scripts that start with <b>when started</b> run by themselves. That is how your CanSat flies without a computer.</p>
<div class="caja aviso"><h3>Careful when changing boards</h3><p>When you connect another board, MicroBlocks may ask whether you want to use the board's program or the computer's. Read the message carefully so you don't wipe another team's work.</p></div>
<div class="caja prof"><h3>A classroom tip</h3><p>Save a copy of each team's program under its name at the end of the session: it lets you carry on another day and show it to families.</p></div>
'''

MICROPYTHON_HTML = '''
<p>MicroBlocks is the main language of CanSat Explorer. But if some pupils want to move on to a written language, every challenge also has a <b>MicroPython version</b>, in a tab of the solution.</p>
<div class="caja aviso"><h3>Important</h3><ul>
<li>A board has <b>only one firmware</b>: either MicroBlocks or MicroPython. To go back to MicroBlocks you need to reinstall its firmware.</li>
<li>In MicroPython, communication uses <b>ESP-NOW</b>, the direct radio between ESP32 boards. MicroPython boards cannot talk to MicroBlocks boards: sender and receiver must use the same language.</li>
</ul></div>
<h2>Prepare the board</h2>
<ol class="pasos">
<li>Install <a href="https://thonny.org/" target="_blank" rel="noopener">Thonny</a>, a simple, free Python editor.</li>
<li>Connect the board. In Thonny, go to <b>Tools › Options › Interpreter</b>, choose <b>MicroPython (ESP32)</b> and click <b>Install or update MicroPython</b>.</li>
<li>Choose the board's port, the <b>Espressif ESP32 / WROOM</b> variant and the latest version. Click <b>Install</b>.</li>
<li>Download the helper file <a href="../micropython/cansat.py" download><code>cansat.py</code></a>, open it in Thonny and save it to the board: <b>File › Save as › MicroPython device</b>, with the same name.</li>
<li>Open a new file, write a program and press Thonny's green ▶ button.</li>
</ol>
<h2>What is in cansat.py</h2>
<p class="hint">The helper functions keep their Spanish names (the same file is used by both versions of this website).</p>
<div class="tabla"><table>
<tr><th>Function</th><th>What it does</th></tr>
<tr><td><code>pantalla('..#.. …', ROJO)</code></td><td>Draws on the 25-light display</td></tr>
<tr><td><code>cifra(7)</code> · <code>limpia()</code></td><td>Shows a digit · clears the display</td></tr>
<tr><td><code>tono(440, 200)</code></td><td>Beeps with a frequency and a duration</td></tr>
<tr><td><code>boton_a()</code> · <code>boton_b()</code></td><td>True if the button is pressed</td></tr>
<tr><td><code>temperatura()</code> · <code>humedad()</code></td><td>The board's sensor</td></tr>
<tr><td><code>luz()</code></td><td>Light from 0 to 100</td></tr>
<tr><td><code>aceleracion('z')</code></td><td>Acceleration in m/s²</td></tr>
<tr><td><code>bmp = BMP280()</code></td><td>Pressure sensor: <code>bmp.presion()</code>, <code>bmp.suelo()</code>, <code>bmp.altura_cm()</code></td></tr>
<tr><td><code>PIN[1]</code></td><td>GPIO number of pin P1 (for the DHT22)</td></tr>
<tr><td><code>radio_inicia('CAN1')</code></td><td>Turns on ESP-NOW with the team name</td></tr>
<tr><td><code>radio_envia(texto)</code> · <code>radio_recibe()</code></td><td>Sends and receives messages</td></tr>
</table></div>
<p class="hint">The DHT22 uses the <code>dht</code> module, which is built into MicroPython. For the program to start by itself on the battery, save it on the board as <code>main.py</code>.</p>
<p class="hint">If the picture comes out rotated when you use <code>pantalla()</code>, the board orders its lights differently: let us know and we will adjust <code>cansat.py</code>.</p>
'''

for _p in PAGINAS:
    if _p['slug'] == 'la-ventana':
        _p['html'] = VENTANA_HTML
    if _p['slug'] == 'guardar-y-abrir':
        _p['html'] = GUARDAR_HTML

PAGINAS.append({'slug': 'bloques-mas-usados', 'titulo': 'The most used blocks',
                'desc': 'Repeat, forever, wait, decide and remember.', 'html': BLOQUES_HTML})
PAGINAS.append({'slug': 'opcion-micropython', 'titulo': 'MicroPython option',
                'desc': 'For those who want to program with text: install MicroPython and use cansat.py.', 'html': MICROPYTHON_HTML})
