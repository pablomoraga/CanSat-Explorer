from html import escape

HERO_SVG = '''<svg viewBox="0 0 560 470" role="img" aria-label="Un CanSat baja con su paracaídas y envía por WiFi la temperatura, la presión y la altura a una estación de tierra con un portátil que dibuja la gráfica">
<defs>
<radialGradient id="cielo" cx=".5" cy=".45" r=".6"><stop offset="0" stop-color="#e3eefb"/><stop offset="1" stop-color="#e3eefb" stop-opacity="0"/></radialGradient>
<linearGradient id="lata" x1="0" x2="1"><stop offset="0" stop-color="#9aa6b8"/><stop offset=".4" stop-color="#f4f6fa"/><stop offset="1" stop-color="#7d889b"/></linearGradient>
<linearGradient id="tela" x1="0" x2="1"><stop offset="0" stop-color="#ff7a59"/><stop offset=".5" stop-color="#ff5a36"/><stop offset="1" stop-color="#d9431f"/></linearGradient>
</defs>
<rect width="560" height="470" fill="url(#cielo)"/>
<g fill="#fff" opacity=".9"><ellipse cx="92" cy="70" rx="46" ry="14"/><ellipse cx="120" cy="62" rx="30" ry="14"/><ellipse cx="470" cy="120" rx="40" ry="12"/><ellipse cx="445" cy="113" rx="24" ry="11"/></g>
<g fill="#141d33" opacity=".35"><circle cx="40" cy="160" r="1.6"/><circle cx="520" cy="40" r="1.6"/><circle cx="300" cy="22" r="1.4"/><circle cx="500" cy="230" r="1.4"/></g>
<g class="an-cae"><g class="an-vaiven">
<!-- paracaídas -->
<g transform="translate(160 24)">
<path d="M0 86C0 34 46 4 96 4s96 30 96 82c-16-12-32-12-48 0-16-12-32-12-48 0-16-12-32-12-48 0C32 74 16 74 0 86z" fill="url(#tela)" stroke="#141d33" stroke-width="2.5"/>
<path d="M48 86C50 50 70 14 96 4M144 86C142 50 122 14 96 4" fill="none" stroke="#141d33" stroke-width="1.6" opacity=".55"/>
<g stroke="#141d33" stroke-width="1.6"><path d="M2 86L80 170M48 86L86 168M144 86L106 168M190 86L112 170"/></g>
</g>
<!-- lata -->
<g transform="translate(232 186)">
<rect x="0" y="0" width="64" height="104" rx="10" fill="url(#lata)" stroke="#141d33" stroke-width="2.5"/>
<ellipse cx="32" cy="4" rx="30" ry="6" fill="#c9d1dd" stroke="#141d33" stroke-width="2"/>
<rect x="9" y="26" width="46" height="34" rx="5" fill="#141d33"/>
<g fill="#ff5a36"><circle cx="18" cy="35" r="2.4"/><circle cx="32" cy="43" r="2.4"/><circle cx="46" cy="35" r="2.4"/><circle cx="25" cy="51" r="2.4"/><circle cx="39" cy="51" r="2.4"/></g>
<rect x="9" y="70" width="46" height="9" rx="4.5" fill="#1767c2"/>
<text x="32" y="96" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" font-weight="700" fill="#141d33">CAN-1</text>
</g>
<!-- ondas -->
<g fill="none" stroke="#1767c2" stroke-width="3" stroke-linecap="round">
<path d="M312 268q14 14 0 30" opacity=".9"/><path d="M326 258q24 24 0 50" opacity=".6"/><path d="M340 248q34 34 0 70" opacity=".35"/>
</g>
</g></g>
<!-- paquetes de datos que viajan a la estación -->
<g>
<circle r="6" fill="#d3732a"><animateMotion dur="3s" repeatCount="indefinite" path="M300 270C360 300 380 330 420 360"/><animate attributeName="opacity" values="0;1;1;0" dur="3s" repeatCount="indefinite"/></circle>
<circle r="6" fill="#1f8fb0"><animateMotion dur="3s" begin="1s" repeatCount="indefinite" path="M300 270C360 300 380 330 420 360"/><animate attributeName="opacity" values="0;1;1;0" dur="3s" begin="1s" repeatCount="indefinite"/></circle>
<circle r="6" fill="#4e9e3a"><animateMotion dur="3s" begin="2s" repeatCount="indefinite" path="M300 270C360 300 380 330 420 360"/><animate attributeName="opacity" values="0;1;1;0" dur="3s" begin="2s" repeatCount="indefinite"/></circle>
</g>
<!-- etiquetas de datos -->
<g font-family="ui-monospace,monospace" font-size="13" font-weight="700">
<g class="an-dato" transform="translate(372 196)"><rect width="118" height="30" rx="15" fill="#fff" stroke="#141d33" stroke-width="2"/><text x="14" y="20" fill="#d3732a">T = 18 °C</text></g>
<g class="an-dato d2" transform="translate(396 236)"><rect width="136" height="30" rx="15" fill="#fff" stroke="#141d33" stroke-width="2"/><text x="14" y="20" fill="#1f8fb0">P = 1007 hPa</text></g>
<g class="an-dato d3" transform="translate(380 276)"><rect width="118" height="30" rx="15" fill="#fff" stroke="#141d33" stroke-width="2"/><text x="14" y="20" fill="#4e9e3a">h = 42 m</text></g>
</g>
<!-- suelo -->
<path d="M0 410C120 392 260 400 560 384V470H0z" fill="#d7ecd9"/>
<path d="M0 410C120 392 260 400 560 384" fill="none" stroke="#141d33" stroke-width="2"/>
<!-- estación de tierra -->
<g transform="translate(330 318)">
<path d="M10 70h170l14 18H-4z" fill="#c9d1dd" stroke="#141d33" stroke-width="2.5"/>
<rect x="20" y="0" width="150" height="72" rx="6" fill="#141d33"/>
<rect x="28" y="8" width="134" height="56" rx="3" fill="#fff"/>
<path d="M34 54L52 22 70 26 88 40 106 46 124 50 142 52 156 53" fill="none" stroke="#ff5a36" stroke-width="2.6" stroke-linejoin="round"/>
<path d="M34 58h122M34 14v44" stroke="#9aa6b8" stroke-width="1.2"/>
</g>
<g transform="translate(250 372)">
<rect width="66" height="50" rx="7" fill="#141d33" stroke="#141d33" stroke-width="2"/>
<g fill="#5aa9ff"><circle cx="15" cy="14" r="2"/><circle cx="25" cy="14" r="2"/><circle cx="35" cy="14" r="2"/><circle cx="45" cy="14" r="2"/><circle cx="20" cy="24" r="2"/><circle cx="40" cy="24" r="2"/></g>
<rect x="6" y="44" width="54" height="10" fill="#e0a82e"/>
<path d="M66 26C80 26 82 40 96 40" fill="none" stroke="#141d33" stroke-width="2.5"/>
<text x="33" y="72" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" font-weight="700" fill="#141d33">TIERRA</text>
</g>
<!-- niña/niño con cronómetro (silueta simple) -->
<g transform="translate(86 318)" stroke="#141d33" stroke-width="2.5" stroke-linecap="round">
<circle cx="30" cy="16" r="14" fill="#ffd9b8"/>
<path d="M16 12q14-14 28 0" fill="#141d33"/>
<path d="M14 92V44q16-10 32 0v48" fill="#1767c2"/>
<path d="M46 52l20-22" fill="none"/>
<circle cx="70" cy="24" r="9" fill="#fff"/>
<path d="M70 18v6l4 2" fill="none" stroke-width="2"/>
</g>
</svg>'''


def portada_html(secciones, n_prog):
    tarjetas = ''.join(
        f'<a class="card big" href="{s["id"]}/index.html"><span class="card-n">{s["num"]}</span>'
        f'<h3>{escape(s["titulo"])}</h3><p>{escape(s["desc"])}</p></a>' for s in secciones)
    return f'''<div class="layout home"><main id="contenido">
<section class="hero"><div class="hero-txt">
<p class="kicker">Ciencia, tecnología y espacio · Primaria (8-12 años)</p>
<h1 class="logo-h1"><img src="img/logo.svg" alt="CanSat Explorer" width="320" height="330"></h1>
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
