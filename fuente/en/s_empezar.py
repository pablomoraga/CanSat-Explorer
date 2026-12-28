from bloques import chip

LATA_SVG = '''<svg viewBox="0 0 640 250" role="img" aria-label="Parts of a CanSat: parachute on top, can with the board, sensors and battery inside, and the ground station receiving the data">
<g font-family="system-ui,sans-serif" font-size="14" fill="#141d33">
<path d="M40 70C40 30 80 10 120 10s80 20 80 60c-13-9-27-9-40 0-13-9-27-9-40 0-13-9-27-9-40 0-13-9-27-9-40 0z" fill="#ff5a36" stroke="#141d33" stroke-width="2"/>
<path d="M42 70l60 60M198 70l-60 60M120 70v60" stroke="#141d33" stroke-width="1.5"/>
<rect x="90" y="128" width="60" height="104" rx="8" fill="#eef1f6" stroke="#141d33" stroke-width="2"/>
<rect x="98" y="140" width="44" height="30" rx="4" fill="#141d33"/>
<rect x="98" y="176" width="20" height="16" rx="3" fill="#1f8fb0"/>
<rect x="122" y="176" width="20" height="16" rx="3" fill="#d3732a"/>
<rect x="98" y="198" width="44" height="24" rx="3" fill="#4e9e3a"/>
<path d="M150 155h70M150 184h70M150 210h70M200 40h20" stroke="#9aa6b8" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="226" y="44" font-weight="700">1 · Parachute</text><text x="226" y="62" font-size="12" fill="#5a6478">slows the fall for a soft landing</text>
<text x="226" y="159" font-weight="700">2 · Brain: micro:STEAMakers board</text><text x="226" y="176" font-size="12" fill="#5a6478">reads the sensors, stores and sends</text>
<text x="226" y="194" font-weight="700">3 · Sensors</text><text x="318" y="194" font-size="12" fill="#5a6478">DHT22 and BMP280 (+ the board's own)</text>
<text x="226" y="216" font-weight="700">4 · Power</text><text x="300" y="216" font-size="12" fill="#5a6478">a small battery</text>
<path d="M520 120q20 20 0 40M534 110q32 30 0 60" fill="none" stroke="#1767c2" stroke-width="3" stroke-linecap="round"/>
<rect x="556" y="118" width="70" height="46" rx="6" fill="#141d33"/><rect x="562" y="124" width="58" height="34" rx="3" fill="#fff"/>
<path d="M566 150l10-16 10 6 10 8 10 3 10 1" fill="none" stroke="#ff5a36" stroke-width="2"/>
<text x="546" y="190" font-weight="700">5 · Ground</text><text x="546" y="206" font-weight="700">station</text>
</g></svg>'''


DESAFIO = {
    'slug': 'desafio-esero',
    'titulo': 'The ESERO CanSat challenge',
    'desc': 'What the European competition is, its missions and how the 2026-2027 school year is organised.',
    'html': '''
<p>The <b>CanSat challenge</b> is an educational competition run by the <b>European Space Agency (ESA)</b> and organised in Spain by <b>ESERO Spain</b>. Teams of students aged <b>14 to 19</b> design, build and launch a satellite the size of a drinks can. It is the closest a school can get to a real space mission.</p>
<h2>The two missions</h2>
<div class="dos">
<div class="caja"><h3>🎯 Primary mission</h3><p>The same for every team in Europe: <b>measure air pressure and temperature</b> during the descent, send the data to the ground station and <b>land safely</b> by parachute.</p></div>
<div class="caja"><h3>🚀 Secondary mission</h3><p>Each team designs its own: a science experiment, a technology test, aerial photos, a space mission prototype… This is where creativity really shows.</p></div>
</div>
<h2>What a competition CanSat is like</h2>
<ul>
<li>Everything (sensors, board, radio and battery) fits inside a cylinder the size of a 330 ml can.</li>
<li>It is launched to about <b>1000 metres</b> by rocket, drone or another authorised means, and sends data on the way down.</li>
<li>The maximum budget is <b>500 euros</b>.</li>
<li>The exact size, mass and descent speed are set in the <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">official rules for each year</a>.</li>
</ul>
<h2>The phases of the challenge</h2>
<div class="esero-fases">
<div><b>1 · Design</b>Mission idea and preliminary design review (PDR).</div>
<div><b>2 · Build</b>Assembly, programming, testing and critical design review (CDR).</div>
<div><b>3 · Launch</b>Regional final: launch, data analysis and presentation to a jury.</div>
<div><b>4 · National final</b>The best teams compete in the Spanish final.</div>
<div><b>5 · Europe</b>The winning team travels to the ESA European event.</div>
</div>
<h2>2026-2027 calendar</h2>
<div class="tabla"><table>
<tr><th>When</th><th>What</th></tr>
<tr><td>24 Sep – 30 Nov 2026</td><td>Team registration (closed)</td></tr>
<tr><td>27 Oct – 15 Dec 2026</td><td>Teacher training on YouTube, Tuesday afternoons</td></tr>
<tr><td>By 18 Dec 2026</td><td>Preliminary design review (PDR) due</td></tr>
<tr><td>March – April 2027</td><td>Regional finals</td></tr>
<tr><td>12 and 13 May 2027</td><td>National final in Granada</td></tr>
<tr><td>30 Jun – 2 Jul 2027</td><td>European CanSat event at ESTEC (Noordwijk, Netherlands), for the winning team</td></tr>
</table></div>
<p class="hint">Dates taken from the ESERO Spain website on 27 December 2026. Always check the <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">official page</a>.</p>
<h2>And in primary school?</h2>
<p>The official challenge is for secondary school and vocational training, but its ideas (measure, communicate, land and report the results) can be worked on much earlier. <b>CanSat Explorer</b> adapts the challenge for pupils aged 8 to 12: lower heights, block programming and solder-free connections. Anyone who starts here will reach secondary school with half the mission already learnt.</p>
'''
}

PAGINAS = [
    DESAFIO,
    {
        'slug': 'que-es-un-cansat',
        'titulo': 'What is a CanSat?',
        'desc': 'A real satellite, but one that fits in a can. What it does and why we are going to build one.',
        'html': f'''
<p>A <b>satellite</b> is a machine launched into space to observe the Earth, measure the weather, help us find our way with GPS or send TV signals. It has a small computer, sensors, a battery and a radio to talk to the Earth.</p>
<p>A <b>CanSat</b> is a <b>miniature satellite</b> that does the same, but on a small scale: it fits in a container the size of a drinks can. It does not reach space: it is dropped from high up and, as it comes down with its parachute, it measures what is going on around it and sends the data to a <b>ground station</b>.</p>
<figure>{LATA_SVG}<figcaption>The five parts of our CanSat.</figcaption></figure>
<h2>A real challenge… in a primary-school version</h2>
<p>Every school year, the European Space Agency (ESA) and ESERO Spain organise the <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">CanSat challenge</a> for students aged 14 to 19. Teams design their satellite, launch it from about 1000 metres and present their results to a jury.</p>
<p><b>CanSat Explorer</b> is a version designed for primary school. We change a few things to make it possible at school:</p>
<div class="tabla"><table>
<tr><th></th><th>CanSat challenge (secondary school)</th><th>CanSat Explorer (primary school)</th></tr>
<tr><td><b>Launch height</b></td><td>About 1000 m (rocket or drone)</td><td>5 to 20 m: a high window, a grandstand or a drone flown by an adult</td></tr>
<tr><td><b>Programming</b></td><td>Arduino, C++, blocks…</td><td>MicroBlocks: blocks that run straight away</td></tr>
<tr><td><b>Communication</b></td><td>Long-range radio</td><td>WiFi between two boards (range of tens of metres)</td></tr>
<tr><td><b>Connections</b></td><td>Soldering or printed circuit boards</td><td>No soldering: a shield with headers and plug-in wires</td></tr>
<tr><td><b>Analysis</b></td><td>Spreadsheets and advanced graphs</td><td>The MicroBlocks graph and this website's analyser</td></tr>
</table></div>
<div class="caja ciencia"><h3>Did you know…?</h3><p>Real satellites are tested on Earth first too: they are dropped, shaken and put in cold and hot chambers before launch. You are going to do the same with yours!</p></div>
'''
    },
    {
        'slug': 'la-mision',
        'titulo': 'The mission',
        'desc': 'Main mission (temperature, pressure and altitude) and a secondary mission chosen by your team.',
        'html': f'''
<p>Every space mission has <b>objectives</b>. Ours has two parts.</p>
<h2>Main mission: measure and report</h2>
<p>Just like in the European challenge, your CanSat must:</p>
<ol>
<li><b>Measure the air temperature</b> during the descent.</li>
<li><b>Measure the air pressure</b> and use it to work out <b>how high</b> it is.</li>
<li><b>Send</b> that data to the ground station on the way down.</li>
<li><b>Land without breaking</b>, thanks to the parachute.</li>
</ol>
<p>For temperature we will use the <b>DHT22</b> sensor (and the board's own sensor, to compare). For pressure and altitude, the <b>BMP280</b> sensor.</p>
<h2>Secondary mission: your choice</h2>
<p>Each team invents an extra mission. Some ideas you can do with what the board already has:</p>
<div class="dos">
<div class="caja"><h3>💧 Humidity</h3><p>Is it more humid near the ground? Use the DHT22 humidity reading.</p></div>
<div class="caja"><h3>☀️ Light</h3><p>Does the light change on the way down? Can the board detect when the parachute opens or when it is in shade?</p></div>
<div class="caja"><h3>💥 Landing</h3><p>Use the accelerometer to detect the bump on touching the ground and make the board beep so you can find it.</p></div>
<div class="caja"><h3>🌀 Spinning</h3><p>Does the CanSat spin on the way down? Measure it with the gyroscope.</p></div>
<div class="caja"><h3>🔊 Sound</h3><p>Measure the noise at the launch site with the microphone.</p></div>
<div class="caja"><h3>⏱️ Speed</h3><p>Work out how fast it falls with different parachutes.</p></div>
</div>
<h2>The CanSat Explorer rules</h2>
<p>Here are some suggested rules for the class. Teachers can adapt them.</p>
<ul class="lista-check" data-lista="reglas">
<li>The whole satellite (board, sensors and battery) goes inside a cylindrical container. A 330 ml can is about 6.6 cm wide and 11.5 cm tall; if the board with the shield does not fit, use a container up to 9 cm wide.</li>
<li>It weighs between 150 and 350 grams (weigh it on the kitchen scale).</li>
<li>It has a parachute that opens by itself when released.</li>
<li>It has no sharp parts or parts that could come loose in the air.</li>
<li>It runs on its battery for at least 20 minutes.</li>
<li>It sends at least temperature and altitude every second.</li>
<li>It stores the data in its memory in case communication fails (the “black box”).</li>
</ul>
<p class="hint">You can tick the rules your CanSat meets: the website remembers.</p>
'''
    },
    {
        'slug': 'el-equipo',
        'titulo': 'The mission team',
        'desc': 'Roles for working in groups of 4 or 5, and the mission log.',
        'html': '''
<p>Nobody works alone in a space agency. Form teams of <b>4 or 5 people</b> and share out the roles. You can rotate every week so that everyone tries everything.</p>
<div class="tabla"><table>
<tr><th>Role</th><th>What they do</th></tr>
<tr><td>🧑‍🚀 <b>Mission director</b></td><td>Organises the team, keeps an eye on the time and checks the launch list.</td></tr>
<tr><td>💻 <b>Programming</b></td><td>Builds the programs in MicroBlocks and tests them.</td></tr>
<tr><td>🔧 <b>Engineering</b></td><td>Connects the sensors, assembles the can and makes the parachute.</td></tr>
<tr><td>📡 <b>Ground station</b></td><td>Sets up the receiver board and the laptop, and checks the data is arriving.</td></tr>
<tr><td>📊 <b>Science and data</b></td><td>Records the measurements, makes the graphs and draws conclusions.</td></tr>
</table></div>
<h2>The mission log</h2>
<p>Each team keeps a notebook (or a shared document) where, in every session, they write down:</p>
<ul>
<li>The date and who took each role.</li>
<li>What we wanted to achieve and what actually happened.</li>
<li>The <b>mistakes</b> we found and how we fixed them (engineers make mistakes too!).</li>
<li>Photos or drawings of the build.</li>
<li>A question for the next session.</li>
</ul>
<div class="caja prof"><h3>For teachers</h3><p>The log is the best tool for assessing the process. In <a href="../docentes/evaluacion.html">Assessment</a> you will find a simple rubric based on it.</p></div>
'''
    },
    {
        'slug': 'seguridad',
        'titulo': 'Safety first',
        'desc': 'Rules for working with electronics, batteries and launches.',
        'html': '''
<div class="caja aviso"><h3>Team rules</h3>
<ul>
<li><b>Launches</b> are always carried out by an adult. Nobody leans out of windows or climbs up high.</li>
<li><b>Nobody</b> stands under the drop zone. Mark the area with cones or tape.</li>
<li>Connect and disconnect wires <b>with the board switched off</b> (no USB or battery).</li>
<li>The <b>battery</b> must not be pierced, bent or left in the sun. If it gets hot or swells, tell your teacher.</li>
<li>If something smells burnt or gets very hot, disconnect it at once.</li>
<li>No water or drinks near the electronics.</li>
<li>Wires and tools go back in their box at the end.</li>
</ul></div>
<h2>Why do we use 3.3 volts?</h2>
<p>The board runs at <b>3.3 V</b>. Some sensors also accept 5 V, but if by mistake one of the board's pins receives more voltage than it can take, it can be damaged. That is why we always leave the shield selector on <b>3.3 V</b> (you will see it in <a href="../material/shield.html">The shield</a>).</p>
'''
    },
]

SECCION = {
    'id': 'empezar', 'num': '01', 'titulo': 'Getting started', 'corto': 'Start',
    'desc': 'What a CanSat is, what the mission is, how the team is organised and the safety rules.',
    'intro': f'<p>Before touching any wires, get to know the challenge. In this section you will find out what a CanSat is, what yours has to achieve and how you will work as a team. We will program with MicroBlocks {chip("ctl", "blocks")}.</p>',
    'paginas': PAGINAS,
}
