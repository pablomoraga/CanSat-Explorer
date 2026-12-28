from html import escape  # noqa: E402
from bloques import chip, programa, guion, hat, cmd, c_blk, rep, bool_, s, n, m, v  # noqa: F401
from s_programas import AL_EMPEZAR, espera, por_siempre, T_DHT, H_DHT, ALT  # noqa: F401

CORTE_SVG = '''<svg viewBox="0 0 520 340" role="img" aria-label="Cross-section of the can: the parachute ring on top, the DHT22 next to a hole, the board in the middle held with EVA foam, the battery at the bottom and a sponge at the base">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<path d="M150 50h140v250a12 12 0 0 1-12 12H162a12 12 0 0 1-12-12z" fill="#f4f6fa" stroke="#141d33" stroke-width="2.5"/>
<ellipse cx="220" cy="50" rx="70" ry="10" fill="#dfe4ec" stroke="#141d33" stroke-width="2"/>
<path d="M220 40V14" stroke="#141d33" stroke-width="2"/><circle cx="220" cy="10" r="6" fill="none" stroke="#141d33" stroke-width="2.5"/>
<rect x="166" y="70" width="34" height="40" rx="3" fill="#fff" stroke="#141d33" stroke-width="2"/>
<g fill="#141d33"><circle cx="152" cy="80" r="3"/><circle cx="152" cy="92" r="3"/><circle cx="152" cy="104" r="3"/></g>
<rect x="170" y="125" width="100" height="80" rx="8" fill="#141d33"/>
<rect x="160" y="120" width="10" height="90" fill="#e0a82e" opacity=".8"/><rect x="270" y="120" width="10" height="90" fill="#e0a82e" opacity=".8"/>
<rect x="232" y="76" width="40" height="26" rx="3" fill="#7a57b8"/>
<rect x="172" y="220" width="96" height="50" rx="6" fill="#4e9e3a"/>
<rect x="156" y="280" width="128" height="22" rx="6" fill="#ffd166" opacity=".9"/>
<g stroke="#9aa6b8" stroke-width="1.4" stroke-dasharray="4 3" fill="none">
<path d="M228 12H330"/><path d="M146 92H70"/><path d="M200 90H120"/><path d="M272 90H330"/><path d="M270 165H330"/><path d="M165 165H120"/><path d="M268 245H330"/><path d="M284 291H330"/>
</g>
<text x="336" y="16" font-weight="700">Parachute ring</text><text x="336" y="32" font-size="11" fill="#5a6478">through the lid, firmly fixed</text>
<text x="8" y="86" font-weight="700">Holes</text><text x="8" y="100" font-size="11" fill="#5a6478">to let the air in</text>
<text x="336" y="94" font-weight="700">BMP280</text>
<text x="40" y="128" font-weight="700">DHT22</text><text x="40" y="142" font-size="11" fill="#5a6478">next to the holes</text>
<text x="336" y="160" font-weight="700">Board</text><text x="336" y="174" font-size="11" fill="#5a6478">held with EVA foam</text>
<text x="40" y="170" font-weight="700">EVA foam</text>
<text x="336" y="242" font-weight="700">Battery</text><text x="336" y="256" font-size="11" fill="#5a6478">at the bottom: weight as low as possible</text>
<text x="336" y="296" font-weight="700">Sponge</text><text x="336" y="310" font-size="11" fill="#5a6478">cushions the landing</text>
</g></svg>'''

PARA_SVG = '''<svg viewBox="0 0 560 220" role="img" aria-label="How to make a parachute: cut out a hexagon, make a hole in the centre, tie six equal lines to the corners and join them in a knot">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<g transform="translate(20 20)"><polygon points="60,0 112,30 112,90 60,120 8,90 8,30" fill="#ffb199" stroke="#141d33" stroke-width="2"/><text x="60" y="150" text-anchor="middle" font-weight="700">1 · Cut out</text><text x="60" y="166" text-anchor="middle" font-size="11" fill="#5a6478">a hexagon</text></g>
<g transform="translate(160 20)"><polygon points="60,0 112,30 112,90 60,120 8,90 8,30" fill="#ffb199" stroke="#141d33" stroke-width="2"/><circle cx="60" cy="60" r="7" fill="#fff" stroke="#141d33" stroke-width="2"/><text x="60" y="150" text-anchor="middle" font-weight="700">2 · Hole</text><text x="60" y="166" text-anchor="middle" font-size="11" fill="#5a6478">small, in the centre</text></g>
<g transform="translate(300 20)"><polygon points="60,0 112,30 112,90 60,120 8,90 8,30" fill="#ffb199" stroke="#141d33" stroke-width="2"/><g fill="#141d33"><circle cx="60" cy="4" r="4"/><circle cx="108" cy="32" r="4"/><circle cx="108" cy="88" r="4"/><circle cx="60" cy="116" r="4"/><circle cx="12" cy="88" r="4"/><circle cx="12" cy="32" r="4"/></g><text x="60" y="150" text-anchor="middle" font-weight="700">3 · Reinforce</text><text x="60" y="166" text-anchor="middle" font-size="11" fill="#5a6478">the corners with tape</text></g>
<g transform="translate(440 10)"><path d="M0 40C0 15 25 2 50 2s50 13 50 38z" fill="#ffb199" stroke="#141d33" stroke-width="2"/><path d="M2 40L50 120M98 40L50 120M30 40L50 120M70 40L50 120" stroke="#141d33" stroke-width="1.5"/><circle cx="50" cy="124" r="5" fill="none" stroke="#141d33" stroke-width="2"/><text x="50" y="160" text-anchor="middle" font-weight="700">4 · Tie</text><text x="50" y="176" text-anchor="middle" font-size="11" fill="#5a6478">equal lines</text></g>
</g></svg>'''

from mb_panel import panel as _panel  # noqa: E402
from mb_retos import FINAL_CANSAT as _FC, FINAL_TIERRA as _FT  # noqa: E402
from ilustraciones import fig_estacion  # noqa: E402

FINAL_EMISOR = _panel('final-cansat', _FC, 'Final CanSat program: measures, sends, stores and beeps on landing')
FINAL_TIERRA = _panel('final-estacion-oled', _FT, 'Ground station with OLED display and graph')

PROMPT_PANEL = """Create a web page in a single HTML file (with its CSS and JavaScript inside, no external libraries and no internet) that is the "mission panel" of a school CanSat for pupils aged 10 to 12.

Input data:
- A CSV file that can be opened with a button, dropped onto the page or pasted into a text box.
- It can come from two places: (1) the MicroBlocks graph exported to CSV, with 3 columns and no header: temperature (ºC), humidity (%) and altitude (m), one row per second; (2) the board's vuelo.csv file, with the header t,temp,hum,alt, time in seconds and altitude in centimetres.
- Detect the format automatically and convert altitude to metres.

What it must show:
- Four big readouts: altitude, temperature, humidity and vertical speed (calculated from the smoothed slope of the altitude).
- A graph on a canvas with the three series, the altitude axis on the left and temperature on the right, the background coloured by flight phase and a label at the highest point (apogee).
- The flight phase detected automatically: on the ground, climbing, descending and landed.
- A simple drawing of the can going up and down, with the parachute open only during the descent.
- A summary: number of readings, duration, apogee and when, descent time, mean descent speed and minimum and maximum temperature.
- A player to replay the flight: play/pause button, a slider to move through it and speed ×1, ×2, ×5, ×10.
- A "Sample flight" button that generates realistic data: a drone lifts the CanSat to 40 m and releases it.

Style: the look of a space mission control centre, dark blue background, light text, numbers in a monospaced font, everything in English and working well on small screens. Comment the code in English so teachers can understand and change it."""


PAGINAS = [
    {
        'slug': 'estructura',
        'titulo': 'The structure',
        'desc': 'How to fit everything inside the container so it survives the landing.',
        'html': f'''
<p>The structure protects the electronics and keeps it in place. It can be a clean can, a plastic tub or a thick cardboard tube. If you have a 3D printer, you can print one of the models on this page or design your own can.</p>
<figure>{CORTE_SVG}<figcaption>How to place the parts inside the container.</figcaption></figure>
<h2>Engineering tips</h2>
<ul>
<li><b>Heavy things at the bottom.</b> The battery at the bottom makes the CanSat fall straight without spinning.</li>
<li><b>Nothing loose.</b> Fix each part with EVA foam, velcro or cable ties. Shake it: nothing should rattle.</li>
<li><b>Holes for the air.</b> The DHT22 and the BMP280 need to feel the outside air. Make a few small holes next to them.</li>
<li><b>Easy access.</b> You must be able to press button A and plug in the USB without taking everything apart (a lid that opens, or a hole in front of the button).</li>
<li><b>Strong anchor.</b> The parachute pulls hard when it opens. Tie it to something that goes through the structure, not just taped on.</li>
<li><b>Name it.</b> Write the team's and the school's name on the outside.</li>
</ul>
<h2>3D printer option: Pablo Moraga's models</h2>
<p>If your school has a 3D printer, you can print one of these CanSat bodies designed by Pablo Moraga with Tinkercad for the Democratizando CanSat project. They are perforated cylinders (the air reaches the sensors), with screw-on or snap-on lids and an anchor for the parachute lines on the top lid.</p>
<div class="modelos">
<div class="modelo"><img src="../modelos/captura01.png" alt="Green perforated body of structure 1" loading="lazy">
<h3>Structure 1</h3><p>Perforated body with a gap for the battery button, screw-on lids and a top lid with room for a GPS antenna and the parachute lines.</p>
<p class="descargas"><a href="../modelos/estructuracansat.stl" download>Body</a> <a href="../modelos/tapacansatgps.stl" download>GPS top lid</a> <a href="../modelos/tapacansatgps_2.stl" download>GPS lid (Keyestudio)</a> <a href="../modelos/tapacansatplana.stl" download>Bottom lid</a></p></div>
<div class="modelo"><img src="../modelos/cansat_25_a.png" alt="Yellow perforated body of structure 2" loading="lazy">
<h3>Structure 2</h3><p>Like the previous one, with a holder for a rechargeable 9 V-format battery and a micro switch on the bottom lid.</p>
<p class="descargas"><a href="../modelos/cansat_25.stl" download>Body</a> <a href="../modelos/cansat_25_tapa9v.stl" download>9 V bottom lid</a> <a href="../modelos/cansat_25_tapagps.stl" download>Top lid</a></p></div>
<div class="modelo"><img src="../modelos/latacansat.png" alt="Blue perforated body of structure 3" loading="lazy">
<h3>Structure 3</h3><p>Quick-release bottom lid with tabs, room for a 9 V battery and a micro switch. The top lid screws on and holds the GPS and the parachute lines.</p>
<p class="descargas"><a href="../modelos/latacansat.stl" download>Body</a> <a href="../modelos/tapaclic_9v_mpu5060.stl" download>Snap-on bottom lid</a> <a href="../modelos/taparosca_gps_led.stl" download>Screw-on top lid</a></p></div>
</div>
<p class="hint">Models by Pablo Moraga, also published on <a href="https://democratizandocansat.es/html/estructura-3d-pablo-moraga.html" target="_blank" rel="noopener">Democratizando CanSat</a>. They were designed for the original project's board and battery: check that the micro:STEAMakers, the sensors and your battery fit before printing. Want to design your own can? See <a href="../cansat/lata-layerling.html">Make your can with layerling</a>.</p>
<div class="caja aviso"><h3>Metal cans and WiFi</h3><p>Metal blocks WiFi waves. If you use an aluminium can, check the range with the can closed. A plastic or cardboard container causes fewer problems.</p></div>
<h2>Weigh and measure</h2>
<p>Weigh the complete CanSat on the kitchen scale and write it in the log. If it weighs more than 350 g, look for a part that can be made lighter.</p>
'''
    },
    {
        'slug': 'paracaidas',
        'titulo': 'The parachute',
        'desc': 'Make a parachute and find out by experimenting what size you need.',
        'html': f'''
<p>The parachute slows the fall because it pushes against a lot of air. The <b>bigger</b> it is, the more air it pushes and the <b>slower</b> it falls. But if it is huge, the wind will carry it far away. You have to find just the right size!</p>
<figure>{PARA_SVG}</figure>
<h2>Make it</h2>
<ol class="pasos">
<li>Use a strong plastic bag or light nylon fabric. Draw a hexagon with the help of a circle and a compass.</li>
<li>Make a small hole in the centre (the size of a coin): it lets a little air escape and stops the parachute swinging.</li>
<li>Reinforce the six corners with sticky tape and make a small hole in each.</li>
<li>Cut six <b>equal</b> lines (about as long as the parachute is wide). Tie them to the corners and join them at the bottom with a knot or a ring.</li>
<li>Tie the ring to the CanSat's anchor.</li>
</ol>
<h2>Experiment: which size is best?</h2>
<p>Make three parachutes of different sizes (for example 30, 45 and 60 cm across). Drop the CanSat (or a container of the same weight) from the same height and time how long it takes to reach the ground. Repeat three times for each one and work out the mean.</p>
<div class="tabla"><table>
<tr><th>Parachute</th><th>Try 1 (s)</th><th>Try 2 (s)</th><th>Try 3 (s)</th><th>Mean (s)</th></tr>
<tr><td>30 cm</td><td></td><td></td><td></td><td></td></tr>
<tr><td>45 cm</td><td></td><td></td><td></td><td></td></tr>
<tr><td>60 cm</td><td></td><td></td><td></td><td></td></tr>
</table></div>
<h3>Work out the descent speed</h3>
<p>Speed is the distance travelled divided by the time it takes: <b>speed = height ÷ time</b>.</p>
<div class="calc" data-calc="velocidad"><label>Height (m)<input name="altura" type="number" value="10" step="0.1"></label><label>Time (s)<input name="tiempo" type="number" value="4" step="0.1"></label><label>Speed<output></output></label></div>
<div class="caja ciencia"><h3>What speed are we aiming for?</h3><p>To keep the electronics safe, try to make it fall at <b>less than 5 metres per second</b>. For comparison: we walk at a little over 1 m/s and run at about 4 m/s. Teams in the European challenge, falling from 1000 m, aim for 8 to 11 m/s so they do not drift too far.</p></div>
'''
    },
    {
        'slug': 'programa-final',
        'titulo': 'The final CanSat program',
        'desc': 'Measure, send and store at the same time, and beep on landing.',
        'html': f'''
<p>This is the program that flies. It brings together everything learnt in programs 7, 10 and 12:</p>
<ul>
<li>When it switches on, it connects to the ground station and prepares the black box.</li>
<li>It waits for <b>button A</b> to be pressed (just before launch).</li>
<li>Every second, for 10 minutes: it measures temperature, humidity and altitude, <b>sends</b> them over WiFi and <b>stores</b> them in the file.</li>
<li>A second script detects the landing bump and makes the CanSat beep every 3 seconds so you can find it.</li>
</ul>
<h2>CanSat (sender)</h2>
{FINAL_EMISOR}
<p class="hint">Create the variables <code>t</code>, <code>temp</code>, <code>hum</code> and <code>alt</code> first. We keep each reading in a variable so that what is sent and what is stored are exactly the same numbers.</p>
<div class="caja ciencia"><h3>Why does the beep script wait 5 seconds?</h3><p>When you press button A and put the CanSat in the launcher there may be bumps. We wait a little before starting to watch for the landing so we don't confuse them.</p></div>
<div class="caja retos"><h3>For your secondary mission</h3><p>Add one more column to the file and one more pair to what is sent (for example <code>L</code> for light). Don't forget to add it to the ground station too!</p></div>
'''
    },
    {
        'slug': 'estacion-de-tierra',
        'titulo': 'The ground station',
        'desc': 'A receiver board with an OLED display, MicroBlocks on the computer and a mission web panel made with AI.',
        'html': f'''
<p>The ground station is the mission's <b>control centre</b>. It has three parts that work together:</p>
<ol class="pasos">
<li><b>The receiver board.</b> Another micro:STEAMakers. It creates the <code>CAN1</code> WiFi network, receives the CanSat's data and shows it on an <b>OLED display</b>, so you can see it even without a computer.</li>
<li><b>The computer with MicroBlocks.</b> The same one we program with: the board is connected over USB and MicroBlocks draws the <b>live graph</b>.</li>
<li><b>The mission web panel.</b> A page made with artificial intelligence that loads the flight data, replays it like a film and works out the apogee, descent speed and phases.</li>
</ol>
<figure class="fig">{fig_estacion()}<figcaption>The OLED goes on the I2C header on the back of the receiver board: this board does not need the shield.</figcaption></figure>

<h2>1 · Connect the OLED display</h2>
<div class="tabla"><table><tr><th>OLED pin</th><th>Board I2C header</th><th>Wire</th></tr>
<tr><td><b>GND</b></td><td>GND</td><td>black</td></tr>
<tr><td><b>VCC</b></td><td>3V3</td><td>red</td></tr>
<tr><td><b>SCL</b></td><td>SCL</td><td>blue</td></tr>
<tr><td><b>SDA</b></td><td>SDA</td><td>green</td></tr></table></div>
<p>It is a 0.96", 128 × 64 pixel display with I2C address <code>3C</code>. MicroBlocks uses the <span class="lib">OLED Graphics</span> library: you initialise it once and then write with <b>write … at x … y …</b> (<i>y</i> goes from 0 to 63; each line of text takes about 12 pixels).</p>

<h2>2 · Ground station program</h2>
<p>It receives temperature (<code>T</code>), humidity (<code>H</code>) and altitude (<code>A</code>). When the altitude arrives, which is the last value in each batch, it draws the graph and tells the second script to update the OLED.</p>
{FINAL_TIERRA}
<div class="caja aviso"><h3>Switch on in order</h3><p>First the ground station (it creates the WiFi) and then the CanSat (it connects to it). If the CanSat is switched on first, restart it.</p></div>

<h2>3 · The mission web panel</h2>
<p>When the flight is over, in MicroBlocks <b>right-click the graph</b> and choose <b>export data to CSV file</b>. Open the panel and drop the file onto it. It also accepts the black box's <code>vuelo.csv</code>.</p>
<p class="acciones"><a class="btn" href="../estacion/panel.html" target="_blank" rel="noopener">Open the mission panel</a> <a class="btn-sec" href="../estacion/panel.html" download="mission-panel.html">⬇ Download the panel (a single file)</a></p>
<p class="hint">No data yet? Click <b>Sample flight</b> inside the panel.</p>

<h3>The prompt it was made with</h3>
<p>This panel was written by an artificial intelligence from this brief. You can paste it into any assistant (Claude, ChatGPT, Gemini…), change whatever you like (another colour, another variable, a warning if the temperature drops below 10 ºC…) and compare the results. It is a good activity for talking about how to ask an AI for something: the clearer the brief, the better the result.</p>
<pre class="code prompt"><code>{escape(PROMPT_PANEL)}</code></pre><button class="copiar" type="button">Copy the prompt</button>

<h2>During the flight</h2>
<ol class="pasos">
<li>Switch on the ground station <b>before</b> the CanSat. The OLED should show <b>STATION CAN1</b>.</li>
<li>Open the <b>Graph</b> window in MicroBlocks and check that data arrives with the CanSat in your hand: the <b>Data</b> counter on the OLED goes up every second.</li>
<li>Stand somewhere you can see the landing area from, with no walls in between.</li>
<li>When it is over, export the graph to CSV. Don't close MicroBlocks first!</li>
</ol>
<div class="caja aviso"><h3>If the signal drops</h3><p>No problem: the CanSat's black box has stored everything. When you pick it up, connect it and use <b>get file from board</b> in the gear menu. That <code>vuelo.csv</code> also opens in the panel.</p></div>
'''
    },
    {
        'slug': 'pruebas',
        'titulo': 'Tests before flying',
        'desc': 'The trials engineers carry out before every launch.',
        'html': '''
<p>No satellite is launched without testing. Carry out these tests and write the results in the log. Tick the ones you pass.</p>
<ul class="lista-check" data-lista="pruebas">
<li><b>Power-on test:</b> on the battery, the CanSat starts by itself and shows “PRESS A”.</li>
<li><b>Data test:</b> temperature, humidity and altitude arrive at the ground station.</li>
<li><b>Altitude test:</b> lifting the CanSat 1 metre, the altitude rises by about 100 cm.</li>
<li><b>Black box test:</b> after recording for 2 minutes, you can download the <code>vuelo.csv</code> file and it has data.</li>
<li><b>Battery test:</b> the CanSat runs for 20 minutes without switching off.</li>
<li><b>Range test:</b> in the playground, the data reaches the launch distance.</li>
<li><b>Shake test:</b> when shaken, nothing comes loose and the board does not restart.</li>
<li><b>Drop test:</b> dropped from 2 metres with the parachute, it lands in one piece and beeps.</li>
<li><b>Weight test:</b> it weighs between 150 and 350 g.</li>
</ul>
'''
    },
    {
        'slug': 'dia-del-lanzamiento',
        'titulo': 'Launch day',
        'desc': 'The checklist and the countdown.',
        'html': '''
<h2>Checklist</h2>
<ul class="lista-check" data-lista="lanzamiento">
<li>CanSat battery charged.</li>
<li>Laptop charged, MicroBlocks open and ground board connected.</li>
<li>Ground station on and creating its network.</li>
<li>CanSat on: it shows “PRESS A”.</li>
<li>Data arriving on the graph.</li>
<li>Parachute folded without tangles and firmly tied.</li>
<li>Landing area clear and watched by an adult.</li>
<li>Timekeeper ready.</li>
<li>Mission log and pencil at hand.</li>
</ul>
<h2>The countdown</h2>
<ol class="pasos">
<li><b>T − 2 min:</b> the mission director asks each station: “Ground station?”, “Ready!”, “Stopwatch?”, “Ready!”…</li>
<li><b>T − 30 s:</b> press button A. The CanSat starts recording and sending.</li>
<li><b>T − 10 s:</b> the whole class counts down.</li>
<li><b>T = 0:</b> the adult releases the CanSat. Stopwatch running!</li>
<li><b>Landing:</b> stop the stopwatch. Wait for the adult to give permission to pick it up (follow the beep).</li>
<li><b>Afterwards:</b> export the graph data and download the black box.</li>
</ol>
<div class="caja ciencia"><h3>After the flight</h3><p>Now the scientific work begins: <a href="../cansat/index.html">analyse the data</a> and tell everyone what you discovered.</p></div>
'''
    },
]


PAGINAS.append({
    'slug': 'lata-layerling',
    'titulo': 'Make your can with layerling',
    'desc': 'Design and 3D print your CanSat body with layerling, in the browser.',
    'html': '''
<p><b>layerling</b> is a free 3D design program that runs in the browser, with no account and nothing to install. If you have used Tinkercad, you will feel at home: you drag shapes, turn them into holes and group them. It also has threads, lids that fit and a check before printing.</p>
<p><a class="btn" href="https://my-layerling.netlify.app" target="_blank" rel="noopener">Open layerling</a></p>
<div class="caja aviso"><h3>Work in progress</h3><p>We are adding options to layerling for creating CanSat cans directly. In the meantime, you can design one with the usual shapes by following these steps. This page will be updated when they are ready.</p></div>
<h2>The measurements it must meet</h2>
<div class="tabla"><table>
<tr><th>Measurement</th><th>Value</th><th>Why</th></tr>
<tr><td>Outside diameter</td><td>66 mm at most (drinks can)</td><td>It is the challenge rule; for primary school up to about 90 mm is fine if you use the shield</td></tr>
<tr><td>Height</td><td>115 mm at most</td><td>Not counting the parachute</td></tr>
<tr><td>Wall thickness</td><td>2 mm</td><td>Strong and light</td></tr>
<tr><td>Inside space</td><td>Room for the board (52 × 42 mm), the sensors and the battery</td><td>Measure it with a calliper before designing</td></tr>
</table></div>
<h2>Step by step</h2>
<ol class="pasos">
<li>Open layerling and click <b>Create new 3D design</b>.</li>
<li>Drag a <b>cylinder</b> onto the workplane and type its size: 66 mm across and 115 mm tall.</li>
<li>Drag another cylinder 62 mm across, turn it into a <b>hole</b>, raise it 2 mm and group it with the first: now you have a cup with 2 mm walls.</li>
<li>Add small holes in the wall, next to where the DHT22 and BMP280 will go, so the air reaches them.</li>
<li>Make a gap in front of button A and the board's USB, so you can press it and charge without opening the can.</li>
<li>Design a <b>lid</b> that fits (layerling has screw-on and snap-on lids) with a ring or a hole to tie the parachute to.</li>
<li>Use the <b>print check</b> to find walls that are too thin and export the <b>STL</b> or <b>3MF</b> file for your printer.</li>
</ol>
<div class="caja ciencia"><h3>Real engineering</h3><p>Weigh the printed can. Every gram counts: if the complete CanSat goes over 350 g, try more holes or less infill on the printer.</p></div>
<p class="hint">If you prefer to start from a ready-made design, you have <a href="../cansat/estructura.html">Pablo Moraga's models</a> on the structure page.</p>
'''
})

SECCION = {
    'id': 'mision', 'num': '05', 'titulo': 'The mission', 'corto': 'Mission',
    'desc': 'Structure, parachute, final program, ground station, tests and launch day.',
    'intro': '<p>With the programs learnt, it is time to build the complete satellite, test it and launch it.</p>',
    'paginas': PAGINAS,
}
