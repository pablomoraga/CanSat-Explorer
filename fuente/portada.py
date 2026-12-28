from html import escape

import os as _os, sys as _sys
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'arte'))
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
<p class="kicker">Ciencia, tecnología y espacio · Primaria (8-12 años)</p>
<h1 class="logo-h1"><img src="img/logo.svg" alt="CanSat Explorer" width="320" height="334"></h1>
<p class="tagline">Un satélite en una lata</p>
<p class="lead">Construye en clase un minisatélite del tamaño de un bote de refresco con la placa <b>ESP32 micro:STEAMakers</b>, prográmalo con <b>MicroBlocks</b> y lánzalo: mide la temperatura, la presión y la altura mientras baja en paracaídas y envía los datos a tu estación de tierra.</p>
<p><a class="btn" href="desafio/index.html">Empezar la misión</a> <a class="btn2" href="microblocks/index.html">Aprender MicroBlocks</a></p>
<div class="stats"><span><b>{n_prog}</b> retos guiados</span><span><b data-progreso="{n_prog}">0</b> hechos</span><span><b>4</b> sensores</span><span><b>1</b> misión</span></div>
</div><div class="hero-img">{HERO_SVG}</div></section>

<h2 class="sec"><span class="num">00</span> Contenidos</h2>
<div class="cards">{tarjetas}</div>

<h2 class="sec"><span class="num">→</span> Cómo usar este material</h2>
<div class="uso">
<div><h3>1 · Conoce el desafío</h3><p>Qué es un CanSat, qué tiene que medir y cómo se organiza el equipo. Empieza por <a href="desafio/index.html">El desafío CanSat</a>.</p></div>
<div><h3>2 · Aprende MicroBlocks y la placa</h3><p>Doce retos de menos a más: de una cuenta atrás en la pantalla de luces a enviar datos por WiFi. Marca los que termines; tu navegador lo recuerda.</p></div>
<div><h3>3 · Construye y lanza</h3><p>Mete la placa en la lata, fabrica el paracaídas, prepara la estación de tierra y analiza tu vuelo con el <a href="cansat/analizador.html">analizador de datos</a>.</p></div>
</div>
</main></div>'''
