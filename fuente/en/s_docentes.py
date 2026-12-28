PAGINAS = [
    {
        'slug': 'temporalizacion',
        'titulo': 'Timing',
        'desc': 'A plan of 12 one-hour sessions (adaptable).',
        'html': '''
<p>A plan for Years 5 and 6 (ages 10-12) in <b>12 sessions of about 60 minutes</b>. With younger pupils you can stop at sessions 1 to 7 and launch a CanSat without WiFi, with just the black box.</p>
<div class="tabla"><table>
<tr><th>Session</th><th>Content</th><th>Website material</th></tr>
<tr><td>1</td><td>What is a satellite? Introducing the challenge, teams and roles</td><td><a href="../empezar/index.html">Getting started</a></td></tr>
<tr><td>2</td><td>Open MicroBlocks, connect the board, first blocks</td><td><a href="../microblocks/index.html">MicroBlocks</a> · program 1</td></tr>
<tr><td>3</td><td>Variables, loops and events</td><td>Programs 2 and 3</td></tr>
<tr><td>4</td><td>The board's sensors and graphs</td><td>Programs 4 and 5</td></tr>
<tr><td>5</td><td>Decisions and the fall experiment</td><td>Programs 6 and 7</td></tr>
<tr><td>6</td><td>The shield and the DHT22</td><td>Program 8</td></tr>
<tr><td>7</td><td>The BMP280: we measure the height of the school</td><td>Program 9</td></tr>
<tr><td>8</td><td>The black box</td><td>Program 10</td></tr>
<tr><td>9</td><td>WiFi communication and telemetry</td><td>Programs 11 and 12</td></tr>
<tr><td>10</td><td>Structure and parachute: the size experiment</td><td><a href="../cansat/estructura.html">Structure</a> · <a href="../cansat/paracaidas.html">Parachute</a></td></tr>
<tr><td>11</td><td>Final assembly and tests</td><td><a href="../cansat/programa-final.html">Final program</a> · <a href="../cansat/pruebas.html">Tests</a></td></tr>
<tr><td>12</td><td>Launch, analysis and presentation</td><td><a href="../cansat/dia-del-lanzamiento.html">Launch</a> · <a href="../cansat/index.html">Data</a></td></tr>
</table></div>
'''
    },
    {
        'slug': 'curriculo',
        'titulo': 'Curriculum links',
        'desc': 'Subjects, competences and knowledge covered (Spanish LOMLOE curriculum).',
        'html': '''
<p>CanSat Explorer is a cross-curricular (STEAM) project that fits the competence-based approach of the Spanish primary curriculum (LOMLOE). The same links apply to most science and computing curricula.</p>
<div class="tabla"><table>
<tr><th>Subject</th><th>What is covered</th></tr>
<tr><td><b>Science and social studies</b></td><td>The atmosphere, air and its properties (temperature, humidity, pressure); forces and motion (gravity, air resistance); the scientific method (hypothesis, experiment, conclusions); technological objects, programming and computational thinking.</td></tr>
<tr><td><b>Mathematics</b></td><td>Measurement (length, mass, time); units and conversions (cm to m, Pa to hPa); speed as a quotient; the mean; reading and interpreting graphs; negative numbers.</td></tr>
<tr><td><b>Language</b></td><td>Mission log, explanatory texts, oral presentation of results.</td></tr>
<tr><td><b>Art and design</b></td><td>Designing the structure and the poster.</td></tr>
</table></div>
<h2>Key competences</h2>
<ul>
<li><b>Mathematical competence and competence in science, technology and engineering (STEM):</b> the whole project.</li>
<li><b>Digital competence:</b> block programming, responsible use of devices, handling data.</li>
<li><b>Personal, social and learning-to-learn competence:</b> teamwork with roles, dealing with mistakes.</li>
<li><b>Entrepreneurship competence:</b> designing the secondary mission and solving real problems.</li>
<li><b>Literacy competence:</b> log and final presentation.</li>
</ul>
<p class="hint">Adapt the assessment criteria to your own national or regional curriculum.</p>
'''
    },
    {
        'slug': 'evaluacion',
        'titulo': 'Assessment',
        'desc': 'A simple rubric and pupil self-assessment.',
        'html': '''
<h2>Project rubric</h2>
<div class="tabla"><table>
<tr><th>Criterion</th><th>Getting there (1)</th><th>Achieves it (2)</th><th>Expert! (3)</th></tr>
<tr><td><b>Programming</b></td><td>Builds programs by copying the solution.</td><td>Builds the programs following the steps and fixes mistakes with help.</td><td>Changes the programs and solves the “What if…?” challenges without help.</td></tr>
<tr><td><b>Assembly</b></td><td>Needs help to connect the sensors.</td><td>Connects the sensors following the diagram.</td><td>Assembles the complete CanSat, tidy and firmly fixed.</td></tr>
<tr><td><b>Scientific method</b></td><td>Carries out the experiments without recording results.</td><td>Records results and compares them.</td><td>Makes hypotheses, repeats measurements and draws conclusions.</td></tr>
<tr><td><b>Data analysis</b></td><td>Reads single values off the graph.</td><td>Identifies the sections of the flight and the maximum altitude.</td><td>Works out the descent speed and explains the odd readings.</td></tr>
<tr><td><b>Teamwork</b></td><td>Carries out their role sometimes.</td><td>Carries out their role and helps others.</td><td>Coordinates, suggests solutions and shares out the work.</td></tr>
<tr><td><b>Communication</b></td><td>The log is incomplete.</td><td>The log is complete and the presentation is clear.</td><td>Uses scientific vocabulary and explains mistakes and improvements.</td></tr>
</table></div>
<h2>Pupil self-assessment</h2>
<p>At the end of each session, every team member answers with 🙂 😐 🙁:</p>
<ul>
<li>I understood what we had to do.</li>
<li>I did my role in the team.</li>
<li>I helped a classmate.</li>
<li>I can explain what today's program does.</li>
<li>Today I learnt from a mistake.</li>
</ul>
'''
    },
    {
        'slug': 'glosario',
        'titulo': 'Glossary',
        'desc': 'The mission words explained simply.',
        'html': '''
<div class="tabla"><table>
<tr><th>Word</th><th>What it means</th></tr>
<tr><td><b>Accelerometer</b></td><td>A sensor that feels changes in speed and gravity.</td></tr>
<tr><td><b>Access point</b></td><td>A board that creates its own WiFi network for others to join.</td></tr>
<tr><td><b>Black box</b></td><td>Memory that stores the flight data.</td></tr>
<tr><td><b>CanSat</b></td><td>A miniature satellite the size of a can.</td></tr>
<tr><td><b>CSV</b></td><td>A data format with values separated by commas, one reading per line.</td></tr>
<tr><td><b>Event</b></td><td>Something that happens and that the program is waiting for, like pressing a button.</td></tr>
<tr><td><b>Firmware</b></td><td>The board's internal program that lets it understand MicroBlocks.</td></tr>
<tr><td><b>Ground station</b></td><td>The control centre that receives the satellite's data.</td></tr>
<tr><td><b>hPa (hectopascal)</b></td><td>A unit of air pressure. At sea level there are about 1013 hPa.</td></tr>
<tr><td><b>I2C</b></td><td>A way of connecting several sensors with only two data wires.</td></tr>
<tr><td><b>Library</b></td><td>A group of extra blocks added to MicroBlocks.</td></tr>
<tr><td><b>Loop</b></td><td>A block that repeats other blocks.</td></tr>
<tr><td><b>Air pressure</b></td><td>The “weight” of the air above us. It drops as you go up.</td></tr>
<tr><td><b>Noise</b></td><td>Small variations in a sensor that mean nothing.</td></tr>
<tr><td><b>Sensor</b></td><td>A component that measures something in the real world.</td></tr>
<tr><td><b>Shield</b></td><td>An expansion board for connecting sensors without soldering.</td></tr>
<tr><td><b>Telemetry</b></td><td>Sending measurements at a distance.</td></tr>
<tr><td><b>Threshold</b></td><td>A value used as a boundary to make a decision.</td></tr>
<tr><td><b>Variable</b></td><td>A named box where the program keeps a value.</td></tr>
</table></div>
'''
    },
    {
        'slug': 'creditos',
        'titulo': 'Credits and links',
        'desc': 'Licence, acknowledgements and resources to find out more.',
        'html': '''
<h2>Authorship</h2>
<p class="lead">CanSat Explorer is a <b>Club Robótica Granada</b> resource.</p>
<p>Written by Pablo Moraga. The content is published under a <a href="https://creativecommons.org/licenses/by-nc-nd/4.0/" target="_blank" rel="noopener">Creative Commons BY-NC-ND 4.0</a> licence: you may use and share it with attribution, for non-commercial purposes and without changes.</p>
<h2>Inspiration and acknowledgements</h2>
<ul>
<li>The <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">ESA and ESERO Spain CanSat challenge</a>, of which this project is a primary-school version.</li>
<li>The <a href="https://democratizandocansat.es/" target="_blank" rel="noopener">Democratizando CanSat</a> project, also by Club Robótica Granada, which brings CanSat to schools with block programming. Its secondary-school approach is the natural next step after CanSat Explorer.</li>
<li>The <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">ESP32 micro:STEAMakers documentation</a> by Federico Coca.</li>
<li><a href="https://microblocks.fun/" target="_blank" rel="noopener">MicroBlocks</a> and its community. The micro:STEAMakers library is the work of Joan Guillén.</li>
</ul>
<h2>Other resources by the author (in Spanish)</h2>
<ul>
<li><a href="https://pablomoraga.github.io/microbit-en-el-aula/" target="_blank" rel="noopener">micro:bit en el aula</a></li>
<li><a href="https://pablomoraga.github.io/Descifrando-CoCube/" target="_blank" rel="noopener">Descifrando CoCube</a></li>
</ul>
'''
    },
]

SECCION = {
    'id': 'docentes', 'num': '07', 'titulo': 'For teachers', 'corto': 'Teachers',
    'desc': 'Timing, curriculum links, assessment, glossary and credits.',
    'intro': '<p>Guidance for bringing CanSat Explorer into the classroom: how many sessions, what is learnt and how to assess it.</p>',
    'paginas': PAGINAS,
}
