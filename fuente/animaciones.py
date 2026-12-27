"""Ilustraciones animadas (SVG + CSS). Se insertan al principio de algunas páginas.

Respetan «reducir movimiento» del sistema (ver estilo.css).
"""

_LATA = ('<g><rect x="-13" y="-22" width="26" height="44" rx="5" fill="#e9eef5" stroke="#0b1a3a" stroke-width="2"/>'
         '<rect x="0" y="-22" width="13" height="44" rx="0" fill="#1f8a5a"/><rect x="-13" y="-8" width="13" height="16" fill="#1f63c6"/>'
         '<rect x="-13" y="-22" width="26" height="44" rx="5" fill="none" stroke="#0b1a3a" stroke-width="2"/>'
         '<rect x="3" y="-14" width="7" height="6" fill="#1a1d24"/><circle cx="6" cy="6" r="2" fill="#ff5a36"/></g>')

_PARACAIDAS = ('<g><path d="M-40 -40C-40 -70 -18 -84 0 -84S40 -70 40 -40c-7-5-13-5-20 0-7-5-13-5-20 0-7-5-13-5-20 0-7-5-13-5-20 0z" '
               'fill="#f07b1d" stroke="#0b1a3a" stroke-width="2"/><path d="M-20 -40C-19 -64 -8 -80 0 -84 8 -80 19 -64 20 -40c-7-5-13-5-20 0-7-5-13-5-20 0z" fill="#fff"/>'
               '<path d="M-40 -40C-40 -70 -18 -84 0 -84S40 -70 40 -40" fill="none" stroke="#0b1a3a" stroke-width="2"/>'
               '<path d="M-38 -40L-10 -22M-14 -40L-4 -22M14 -40L4 -22M38 -40L10 -22" stroke="#0b1a3a" stroke-width="1.4"/></g>')

MISION = f'''<figure class="anim"><svg viewBox="0 0 720 360" role="img" aria-label="Animación de la misión: el cohete sube, suelta el CanSat, se abre el paracaídas, baja midiendo y envía los datos a la estación de tierra">
<defs><linearGradient id="an-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f4f9e"/><stop offset=".7" stop-color="#7fb7ef"/><stop offset="1" stop-color="#cfe8ff"/></linearGradient></defs>
<rect width="720" height="360" rx="16" fill="url(#an-cielo)"/>
<g fill="#fff" opacity=".85"><ellipse cx="120" cy="70" rx="44" ry="12"/><ellipse cx="560" cy="110" rx="56" ry="13"/><ellipse cx="380" cy="190" rx="34" ry="9"/></g>
<path d="M0 310C160 290 300 300 720 284V360H0z" fill="#6f9a3e"/><path d="M0 330C200 316 420 324 720 312V360H0z" fill="#4f7a30"/>
<!-- rampa y estela -->
<g class="an-estela"><path d="M150 300C160 220 180 120 210 30" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 12"/></g>
<g class="an-cohete"><g transform="rotate(12)"><path d="M0-30C9-18 10-2 9 16H-9C-10-2-9-18 0-30z" fill="#fff" stroke="#0b1a3a" stroke-width="2"/><circle cy="-8" r="4.5" fill="#5aa9ff" stroke="#0b1a3a" stroke-width="1.6"/><path d="M-9 6L-16 20-9 16zM9 6L16 20 9 16z" fill="#e8483a" stroke="#0b1a3a" stroke-width="1.4"/><path d="M-5 16L0 34 5 16z" fill="#ffb347"/></g></g>
<!-- CanSat bajando -->
<g class="an-baja"><g class="an-vaiven">
<g class="an-abre">{_PARACAIDAS}</g>
{_LATA}
<g class="an-onda" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"><path d="M20 -4q8 8 0 18"/><path d="M28 -10q14 14 0 30" opacity=".6"/></g>
</g></g>
<!-- estación de tierra -->
<g transform="translate(560 252)"><rect x="0" y="0" width="96" height="58" rx="5" fill="#0b1a3a"/><rect x="6" y="6" width="84" height="44" rx="2" fill="#fff"/>
<path class="an-graf" d="M12 16L26 34 40 40 54 43 68 45 84 46" fill="none" stroke="#e8483a" stroke-width="2.4" pathLength="100"/>
<path d="M-6 58h108l8 10H-14z" fill="#c9d1dd" stroke="#0b1a3a" stroke-width="2"/></g>
<text x="608" y="340" text-anchor="middle" font-family="ui-monospace,monospace" font-size="12" font-weight="700" fill="#fff">ESTACIÓN DE TIERRA</text>
<!-- rótulos de fases -->
<g font-family="system-ui,sans-serif" font-size="15" font-weight="800" fill="#fff" text-anchor="start">
<text class="an-f f1" x="24" y="34">1 · El cohete sube</text>
<text class="an-f f2" x="24" y="34">2 · Suelta el CanSat</text>
<text class="an-f f3" x="24" y="34">3 · Se abre el paracaídas</text>
<text class="an-f f4" x="24" y="34">4 · Mide y envía los datos</text>
</g>
</svg><figcaption>Una misión CanSat en 12 segundos.</figcaption></figure>'''

WIFI = f'''<figure class="anim"><svg viewBox="0 0 720 260" role="img" aria-label="Animación: el CanSat envía mensajes por WiFi al portátil de la estación de tierra, que crea el punto de acceso">
<rect width="720" height="260" rx="16" fill="#eaf3ff"/>
<g transform="translate(130 120)"><g class="an-vaiven">{_PARACAIDAS}{_LATA}</g></g>
<text x="130" y="190" text-anchor="middle" font-family="ui-monospace,monospace" font-size="13" font-weight="800" fill="#0b1a3a">CanSat (emisor)</text>
<g transform="translate(520 70)"><rect x="0" y="0" width="120" height="74" rx="6" fill="#0b1a3a"/><rect x="7" y="7" width="106" height="60" rx="3" fill="#fff"/>
<text x="60" y="32" text-anchor="middle" font-family="ui-monospace,monospace" font-size="12" font-weight="800" fill="#1f63c6">CAN1</text>
<text x="60" y="52" text-anchor="middle" font-family="ui-monospace,monospace" font-size="10" fill="#4a5a75">punto de acceso</text>
<path d="M-8 74h136l10 12H-18z" fill="#c9d1dd" stroke="#0b1a3a" stroke-width="2"/></g>
<text x="580" y="190" text-anchor="middle" font-family="ui-monospace,monospace" font-size="13" font-weight="800" fill="#0b1a3a">Estación de tierra (receptor)</text>
<path d="M170 110C280 60 400 60 510 100" fill="none" stroke="#9fbfe8" stroke-width="2" stroke-dasharray="6 6"/>
<g font-family="ui-monospace,monospace" font-size="12" font-weight="800">
<g><rect x="-34" y="-12" width="68" height="24" rx="12" fill="#fff" stroke="#d3732a" stroke-width="2"/><text text-anchor="middle" y="4" fill="#d3732a">T = 18</text>
<animateMotion dur="4.5s" repeatCount="indefinite" path="M170 110C280 60 400 60 510 100"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="4.5s" repeatCount="indefinite"/></g>
<g opacity="0"><rect x="-34" y="-12" width="68" height="24" rx="12" fill="#fff" stroke="#4e9e3a" stroke-width="2"/><text text-anchor="middle" y="4" fill="#4e9e3a">A = 420</text>
<animateMotion dur="4.5s" begin="1.5s" repeatCount="indefinite" path="M170 110C280 60 400 60 510 100"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="4.5s" begin="1.5s" repeatCount="indefinite"/></g>
<g opacity="0"><rect x="-34" y="-12" width="68" height="24" rx="12" fill="#fff" stroke="#1f8fb0" stroke-width="2"/><text text-anchor="middle" y="4" fill="#1f8fb0">H = 60</text>
<animateMotion dur="4.5s" begin="3s" repeatCount="indefinite" path="M170 110C280 60 400 60 510 100"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.85;1" dur="4.5s" begin="3s" repeatCount="indefinite"/></g>
</g>
<text x="360" y="236" text-anchor="middle" font-family="system-ui,sans-serif" font-size="14" fill="#4a5a75">Cada mensaje lleva una letra (qué medimos) y un número (cuánto).</text>
</svg><figcaption>Los mensajes viajan por WiFi del CanSat a la estación de tierra.</figcaption></figure>'''

# página -> animación (va justo después del título y los pósits)
ANIM = {
    'que-es-un-cansat': MISION,
    'desafio-esero': MISION,
    'mensajes-wifi': WIFI,
    'telemetria': WIFI,
    'estacion-de-tierra': WIFI,
    'paracaidas': MISION,
}
