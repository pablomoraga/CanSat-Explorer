from html import escape

import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))), 'arte'))
from hero import hero as _hero  # noqa: E402
from idioma import EN as _EN  # noqa: E402
HERO_SVG = _hero()
if _EN:
    HERO_SVG = (HERO_SVG.replace('ESTACIÓN DE TIERRA', 'GROUND STATION').replace(
        'Un CanSat baja en paracaídas sobre campos y un pueblo y envía la temperatura y la altura a una estación de tierra con una placa con pantalla OLED y un portátil',
        'A CanSat comes down by parachute over fields and a village, sending temperature and altitude to a ground station with an OLED board and a laptop'))


def portada_html(secciones, n_prog):
    tarjetas = ''.join(
        f'<a class="card big" href="{s["id"]}/index.html"><span class="card-n">{s["num"]}</span>'
        f'<h3>{escape(s["titulo"])}</h3><p>{escape(s["desc"])}</p></a>' for s in secciones)
    return f'''<div class="layout home"><main id="contenido">
<section class="hero"><div class="hero-txt">
<p class="kicker">Science, technology and space · Primary school (ages 8-12)</p>
<h1 class="logo-h1"><img src="img/logo.svg" alt="CanSat Explorer" width="320" height="330"></h1>
<p class="tagline">A satellite in a can</p>
<p class="lead">Build a mini-satellite the size of a drinks can in class with the <b>ESP32 micro:STEAMakers</b> board, program it with <b>MicroBlocks</b> and launch it: it measures temperature, pressure and altitude as it comes down by parachute and sends the data to your ground station.</p>
<p><a class="btn" href="desafio/index.html">Start the mission</a> <a class="btn2" href="microblocks/index.html">Learn MicroBlocks</a></p>
<div class="stats"><span><b>{n_prog}</b> guided challenges</span><span><b data-progreso="{n_prog}">0</b> done</span><span><b>4</b> sensors</span><span><b>1</b> mission</span></div>
</div><div class="hero-img">{HERO_SVG}</div></section>

<h2 class="sec"><span class="num">00</span> Contents</h2>
<div class="cards">{tarjetas}</div>

<h2 class="sec"><span class="num">→</span> How to use this material</h2>
<div class="uso">
<div><h3>1 · Get to know the challenge</h3><p>What a CanSat is, what it must measure and how the team is organised. Start with <a href="desafio/index.html">The CanSat challenge</a>.</p></div>
<div><h3>2 · Learn MicroBlocks and the board</h3><p>Twelve challenges from easy to hard: from a countdown on the LED display to sending data over WiFi. Tick off the ones you finish; your browser remembers.</p></div>
<div><h3>3 · Build and launch</h3><p>Put the board in the can, make the parachute, set up the ground station and analyse your flight with the <a href="cansat/analizador.html">data analyser</a>.</p></div>
</div>
</main></div>'''
