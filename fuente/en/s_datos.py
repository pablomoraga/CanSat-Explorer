import math
import random


def datos_ejemplo(semilla=7, altura=30, v_baja=3.2, suelta=40, duracion=80, cabecera=True):
    """Made-up flight: a drone lifts the CanSat, waits at the top, releases it and it comes down by parachute."""
    rnd = random.Random(semilla)
    filas = ['t,temp,hum,alt'] if cabecera else []
    sube0, sube1 = 8, 8 + altura / 1.5
    for t in range(0, duracion + 1):
        if t < sube0:
            alt = 0
        elif t < sube1:
            alt = (t - sube0) * 1.5
        elif t < suelta:
            alt = altura
        else:
            alt = max(0, altura - (t - suelta) * v_baja)
        alt_cm = round(alt * 100 + rnd.gauss(0, 18))
        temp = 19.4 - alt * 0.025 + rnd.gauss(0, 0.12)
        hum = 56 + alt * 0.09 + rnd.gauss(0, 0.5)
        if t == suelta - 6:
            alt_cm += 700           # dato raro: un golpe de viento o un fallo del sensor
        filas.append(f'{t},{temp:.1f},{hum:.0f},{alt_cm}')
    return '\n'.join(filas)


ANALIZADOR = f'''
<p>Paste, open or drop your flight data here: the black box's <code>vuelo.csv</code> file or the CSV exported from the MicroBlocks graph. The analyser detects the columns by itself, converts altitude to metres and finds the phases of the flight.</p>
<div class="anv" id="anv">
 <div class="anv-entrada">
  <textarea id="anv-txt" spellcheck="false" aria-label="Flight data in CSV" placeholder="t,temp,hum,alt&#10;0,19.4,56,3&#10;1,19.4,56,-12&#10;…"></textarea>
  <div class="anv-botones">
   <button type="button" id="anv-dibujar" class="pri">Analyse</button>
   <label class="btn-arch">Open CSV<input type="file" id="anv-archivo" accept=".csv,.txt" hidden></label>
   <span class="sep">Examples:</span>
   <button type="button" data-ejemplo="anv-ej1" data-nombre="Big parachute">Big parachute</button>
   <button type="button" data-ejemplo="anv-ej2" data-nombre="Small parachute">Small parachute</button>
  </div>
  <p class="anv-aviso" role="status">You can also drop the file onto this box.</p>
 </div>

 <div class="anv-cuerpo">
  <div class="anv-modos" role="tablist">
   <button type="button" data-modo="tiempo" class="on">📈 Flight graph</button>
   <button type="button" data-modo="xy">🌡️ Temperature against altitude</button>
   <button type="button" data-modo="comparar">⚖️ Compare flights</button>
  </div>
  <div class="anv-ctrl">
   <div data-solo="tiempo"><b>Series</b> <span class="anv-series"></span> <small>(up to 3)</small></div>
   <div data-solo="xy"><label>Horizontal axis <select id="anv-x"></select></label> <label>Vertical axis <select id="anv-y"></select></label>
    <label><input type="checkbox" id="anv-solovuelo" checked> only while flying</label></div>
   <div data-solo="tiempo xy"><label>Smooth <input type="range" id="anv-suav" min="1" max="15" step="2" value="5"></label> <span id="anv-suav-n" class="anv-dato">mean of 5 readings</span>
    <label><input type="checkbox" id="anv-suave-ver" checked> show smoothed line</label></div>
   <div data-solo="tiempo"><label><input type="checkbox" id="anv-fases" checked> colour phases</label>
    <label><input type="checkbox" id="anv-raros" checked> mark odd readings</label>
    <label><input type="checkbox" id="anv-limpia"> fix odd readings</label>
    <label><input type="checkbox" id="anv-cm"> altitude is in centimetres</label>
    <span id="anv-paso-caja" hidden><label>seconds between readings <input id="anv-paso" value="1" size="3"></label></span></div>
   <div data-solo="comparar"><ul class="anv-vuelos"></ul></div>
  </div>
  <canvas aria-label="Flight graph. Hover to see the values; drag to zoom in."></canvas>
  <div class="anv-pie">
   <span data-solo="tiempo" class="hint">Hover to see the values · drag to zoom into a section · double-click to see it all</span>
   <span class="esp"></span>
   <button type="button" id="anv-vertodo" data-solo="tiempo">Show all</button>
   <input id="anv-nombre" aria-label="Flight name" placeholder="Flight name" size="16">
   <button type="button" id="anv-guardar">＋ Add to comparison</button>
   <button type="button" id="anv-png">⬇ PNG graph</button>
   <button type="button" id="anv-csv" data-solo="tiempo xy">⬇ CSV with phases</button>
  </div>
  <p class="anv-veredicto" hidden></p>
  <p id="anv-sin-alt" class="hint" hidden>There is no altitude column (alt): the data is plotted but the phases are not worked out.</p>
  <div class="anv-res"></div>
 </div>
 <script type="text/plain" id="anv-ej1">{datos_ejemplo(7, 30, 3.2)}</script>
 <script type="text/plain" id="anv-ej2">{datos_ejemplo(11, 30, 7.4, suelta=38, duracion=60)}</script>
</div>
<script src="../js/analizador.js?v=4"></script>

<h2>How each value is calculated</h2>
<div class="tabla"><table>
<tr><th>Value</th><th>How it is calculated</th></tr>
<tr><td><b>Phases</b></td><td>It looks for the highest point (apogee). Before it, near the ground is <i>on the ground</i> and otherwise <i>climb</i>. Points at almost the same height as the apogee are <i>top</i>. After it, <i>descent</i> until it gets back near the ground: <i>landed</i>.</td></tr>
<tr><td><b>Smoothing</b></td><td>Each point is replaced by the mean of its neighbours. It removes sensor noise, but if you smooth a lot, sudden changes become rounded.</td></tr>
<tr><td><b>Descent speed</b></td><td>The straight line that best fits the altitude during the descent: how many metres it drops each second. It is also given in km/h.</td></tr>
<tr><td><b>Odd readings</b></td><td>Points that are far from the smoothed line. They may be a bump, a sensor glitch or a saving error. You can fix them (they are replaced by the mean of their neighbours).</td></tr>
<tr><td><b>Temperature and altitude</b></td><td>The slope of the line of temperature against altitude. In the real atmosphere it drops about 0.065 ºC every 10 m: over 30 m you hardly notice it!</td></tr>
</table></div>
<p class="hint">The examples are made up: a drone lifts the CanSat to 30 m and releases it, and it comes down with a big or a small parachute. They include noise and an odd reading on purpose. The data never leaves your computer: everything is calculated in the browser.</p>

<h2>Questions for your team</h2>
<ol>
<li>How high did the CanSat get? How long did it take to go up?</li>
<li>At what second was it released? How many seconds did the descent last? Check the descent speed by dividing yourself: height ÷ seconds.</li>
<li>Compare the two examples with <b>Compare flights</b>. Which parachute lands more gently? Why?</li>
<li>Move the <b>smooth</b> slider. What happens to the noise? And to the apogee?</li>
<li>Look at <b>Temperature against altitude</b>. Is it colder higher up? By a lot or a little? Could the sun on the can make a difference?</li>
<li>Are there odd readings? What do you think happened at that moment?</li>
</ol>
'''


PAGINAS = [
    {
        'slug': 'analizador',
        'titulo': 'Flight analyser',
        'desc': 'Load your CSV: phases, apogee, descent speed, smoothing, temperature against altitude, compare flights and export.',
        'html': ANALIZADOR,
    },
    {
        'slug': 'leer-graficas',
        'titulo': 'Reading a flight graph',
        'desc': 'What each section of the altitude line tells you.',
        'html': '''
<p>An altitude graph tells the story of the flight. Learn to read it section by section:</p>
<svg viewBox="0 0 620 260" role="img" aria-label="Altitude graph with four sections: on the ground, climb, waiting at the top and parachute descent" style="max-width:100%;height:auto;display:block">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<path d="M50 20V220H600" stroke="#141d33" stroke-width="2" fill="none"/>
<text x="10" y="30">alt</text><text x="570" y="244">time</text>
<path d="M50 215H140L330 50H390L450 215H600" fill="none" stroke="#ff5a36" stroke-width="3.5" stroke-linejoin="round"/>
<g font-weight="700"><text x="64" y="200">1 · On the ground</text><text x="190" y="110">2 · Climb</text><text x="320" y="38">3 · Top</text><text x="430" y="130">4 · Descent</text></g>
<path d="M330 225h120" stroke="#1767c2" stroke-width="2"/><text x="350" y="250" fill="#1767c2">descent time</text>
</g></svg>
<ol>
<li><b>On the ground:</b> the line is flat near 0. This is when the launch is prepared.</li>
<li><b>Climb:</b> the drone or a person lifts the CanSat. The steeper the line, the faster it climbs.</li>
<li><b>Top:</b> the line is flat again. Its height is the <b>maximum altitude</b>.</li>
<li><b>Descent:</b> the CanSat falls with the parachute. If the line is very steep, it came down very fast! If it is gentle, the parachute worked well.</li>
</ol>
<div class="caja ciencia"><h3>Noise</h3><p>The line is never perfect: it has little teeth. That is sensor <b>noise</b>, small variations in pressure. Scientists learn not to confuse noise with what really happened.</p></div>
'''
    },
    {
        'slug': 'contar-la-mision',
        'titulo': 'Presenting the mission',
        'desc': 'Prepare a presentation or a poster with your results.',
        'html': '''
<p>Teams in the European challenge present their work to a jury. You can make a poster or a short presentation (5 minutes) for another class or for families.</p>
<h2>Presentation outline</h2>
<ol class="pasos">
<li><b>Who we are:</b> the team's name, the CanSat's name and our roles.</li>
<li><b>Our mission:</b> what we wanted to measure and what the secondary mission was.</li>
<li><b>How we built it:</b> photos of the build, the parachute and the program.</li>
<li><b>The launch:</b> from where, how high and how long it took to come down.</li>
<li><b>Results:</b> the graphs and what they tell us.</li>
<li><b>Problems and solutions:</b> what went wrong and how we fixed it.</li>
<li><b>If we did it again…:</b> what we would improve.</li>
</ol>
<div class="caja prof"><h3>For teachers</h3><p>The presentation is a good opportunity to assess speaking skills and the use of scientific vocabulary. You will find a rubric in <a href="../docentes/evaluacion.html">Assessment</a>.</p></div>
'''
    },
]

SECCION = {
    'id': 'datos', 'num': '06', 'titulo': 'The data', 'corto': 'Data',
    'desc': 'Web flight analyser, how to read the graphs and how to present the results.',
    'intro': '<p>A satellite without data analysis is just a falling tin. Here you will turn numbers into discoveries.</p>',
    'paginas': PAGINAS,
}
