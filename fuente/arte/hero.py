"""Escena animada de la portada (SVG + CSS).

Geometría procedural (campos en perspectiva, nubes por capas), texturas con ruido,
dispersión atmosférica (cielo más claro y cálido junto al horizonte y al sol, bruma),
volumen (sombras y brillos) y desenfoque de movimiento en el CanSat que cae.
"""
import math
import random
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import logo  # noqa: E402
import cansat_vuelo as CV  # noqa: E402

W, H = 560, 470
HOR = 250  # horizonte


def _proy(x, z):
    return W / 2 + 330 * x / z, HOR + 330 * 0.42 / z


def suelo(r):
    cols = ['#6f9a3e', '#86a84a', '#5d8a35', '#b0a055', '#c7a462', '#93b25a', '#d1b56c', '#4f7a30', '#a8834e']
    s = []
    zs = [0.6 * 1.16 ** i for i in range(26)]
    for i in range(len(zs) - 1):
        z0, z1 = zs[i], zs[i + 1]
        x = -6.0
        while x < 6:
            w = r.uniform(.3, .8) * (1 + z0 * .05)
            p = [_proy(x, z0), _proy(x + w, z0), _proy(x + w, z1), _proy(x, z1)]
            d = 'M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p) + 'z'
            s.append(f'<path d="{d}" fill="{r.choice(cols)}" stroke="#4b5f2a" stroke-opacity=".25" stroke-width=".5"/>')
            x += w
    # río
    izq, der = [], []
    for k in range(40):
        z = .62 + k * .35
        xc = 1.6 * math.sin(z * .6) - .8
        izq.append(_proy(xc - .07, z))
        der.append(_proy(xc + .07, z))
    pts = izq + der[::-1]
    s.append('<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in pts) + 'z" fill="#4f86c6" opacity=".9"/>')
    # pueblo con colegio
    for _ in range(70):
        xb, zb = r.gauss(1.7, .3), r.gauss(2.2, .3)
        if zb < .8:
            continue
        a, b = _proy(xb, zb), _proy(xb + .07, zb + .07)
        s.append(f'<rect x="{a[0]:.1f}" y="{b[1]:.1f}" width="{max(1.5, b[0] - a[0]):.1f}" height="{max(1.2, a[1] - b[1]):.1f}" fill="{r.choice(["#e9e2d4", "#c96a4e", "#ddd7cb", "#b7553f"])}"/>')
    for _ in range(120):
        x, y = _proy(r.uniform(-6, 6), r.uniform(.7, 7))
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(.8, (y - HOR) / 26):.1f}" fill="#3e5f2f" opacity=".7"/>')
    return ''.join(s)


def nubes(r, n, y0, y1, k0, k1, op, clase):
    s = [f'<g class="{clase}">']
    for _ in range(n):
        x = r.uniform(-40, W + 40)
        y = r.uniform(y0, y1)
        k = r.uniform(k0, k1)
        s.append(f'<g opacity="{op}" filter="url(#h-nube)">{logo.nube(x, y, k)}</g>')
        s.append(f'<g opacity="{op}" filter="url(#h-nube)">{logo.nube(x + W + 80, y, k)}</g>')  # copia para el bucle
    s.append('</g>')
    return ''.join(s)


def estacion():
    """Mesa con portátil (MicroBlocks + panel web) y placa receptora con pantalla OLED."""
    return '''<g transform="translate(325 318)">
<ellipse cx="100" cy="98" rx="140" ry="10" fill="#0b1a3a" opacity=".25"/>
<path d="M-20 70h250l-10 14H-10z" fill="#b98b5a" stroke="#5b3d1f" stroke-width="2"/>
<rect x="-12" y="84" width="10" height="20" fill="#8a6038"/><rect x="208" y="84" width="10" height="20" fill="#8a6038"/>
<g transform="translate(60 0)">
<path d="M-6 64h150l12 8H-18z" fill="#c4ccd6" stroke="#0b1a3a" stroke-width="2"/>
<rect x="0" y="0" width="140" height="66" rx="5" fill="#1d2430" stroke="#0b1a3a" stroke-width="2"/>
<rect x="6" y="6" width="128" height="54" rx="2" fill="#0f1a2e"/>
<rect x="6" y="6" width="128" height="9" fill="#263238"/><circle cx="12" cy="10.5" r="2.5" fill="#ffb300"/>
<rect x="10" y="20" width="36" height="16" rx="3" fill="#1f63c6"/><text x="28" y="31" text-anchor="middle" font-family="ui-monospace,monospace" font-size="7" font-weight="700" fill="#fff">312 m</text>
<rect x="10" y="40" width="36" height="16" rx="3" fill="#d3732a"/><text x="28" y="51" text-anchor="middle" font-family="ui-monospace,monospace" font-size="7" font-weight="700" fill="#fff">18 ºC</text>
<path d="M52 54V20M52 54h78" stroke="#4a5a75" stroke-width=".8"/>
<path class="an-graf2" d="M54 24L66 26 76 30 86 36 96 42 106 47 116 51 128 53" fill="none" stroke="#5aa9ff" stroke-width="2" pathLength="100"/>
</g>
<g transform="translate(-6 30)">
<rect x="0" y="0" width="52" height="40" rx="4" fill="#15171a" stroke="#0b1a3a" stroke-width="2"/>
<rect x="4" y="4" width="44" height="32" rx="2" fill="#050608"/>
<text x="26" y="16" text-anchor="middle" font-family="ui-monospace,monospace" font-size="7" fill="#7fd6ff">CAN-1</text>
<text class="an-oled" x="26" y="28" text-anchor="middle" font-family="ui-monospace,monospace" font-size="8" font-weight="700" fill="#bfe9ff">h 312m</text>
<path d="M52 20C64 20 64 40 76 40" stroke="#0b1a3a" stroke-width="2.5" fill="none"/>
</g>
<text x="100" y="124" text-anchor="middle" font-family="ui-monospace,monospace" font-size="11" font-weight="800" fill="#fff" stroke="#0b1a3a" stroke-width="3" paint-order="stroke">ESTACIÓN DE TIERRA</text>
</g>'''


def cansat(p='hv'):
    """CanSat realista colgado del paracaídas (ver cansat_vuelo.py)."""
    return CV.cansat(p)


def defs_extra():
    i = hero_tpl.index('<linearGradient id="h-cielo"')
    j = hero_tpl.index('<clipPath id="h-marco">')
    return hero_tpl[i:j]


def fondo(seed=2027, viento=True):
    """Cielo, sol, nubes, campos y bruma (para reutilizar en otras animaciones)."""
    r = random.Random(seed)
    rays = ''.join(
        f'<path d="M455 70L{455 + 300 * math.cos(math.radians(a - 3)):.0f} {70 + 300 * math.sin(math.radians(a - 3)):.0f}'
        f'L{455 + 300 * math.cos(math.radians(a + 3)):.0f} {70 + 300 * math.sin(math.radians(a + 3)):.0f}z" fill="url(#h-rayo)"/>'
        for a in range(90, 230, 18))
    return (f'<rect width="{W}" height="{H}" fill="url(#h-cielo)"/><rect width="{W}" height="{H}" fill="url(#h-sol)"/>'
            f'<g opacity=".8">{rays}</g><circle cx="455" cy="70" r="24" fill="url(#g-sol)"/>'
            + nubes(r, 6, 40, 140, .35, .6, .55, 'an-nubes-lejos')
            + f'<g filter="url(#h-grano)">{suelo(r)}</g><rect y="{HOR - 6}" width="{W}" height="{H - HOR}" fill="url(#h-bruma)"/>'
            + nubes(r, 4, 170, 300, .7, 1.1, .9, 'an-nubes-cerca'))


hero_tpl = ''


def hero():
    global hero_tpl
    r = random.Random(2027)
    rays = ''.join(
        f'<path d="M455 70L{455 + 300 * math.cos(math.radians(a - 3)):.0f} {70 + 300 * math.sin(math.radians(a - 3)):.0f}'
        f'L{455 + 300 * math.cos(math.radians(a + 3)):.0f} {70 + 300 * math.sin(math.radians(a + 3)):.0f}z" fill="url(#h-rayo)"/>'
        for a in range(90, 230, 18))
    viento = ''.join(f'<path d="M{x} {y}v{r.randint(18, 40)}" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".55"/>'
                     for x, y in ((r.randint(150, 330), r.randint(20, 320)) for _ in range(16)))
    out = f'''<svg viewBox="0 0 {W} {H}" role="img" aria-label="Un CanSat baja en paracaídas sobre campos y un pueblo y envía la temperatura y la altura a una estación de tierra con una placa con pantalla OLED y un portátil">
{logo.DEFS.replace('</defs>', '')}
<linearGradient id="h-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f3a85"/><stop offset=".35" stop-color="#2f74d0"/><stop offset=".48" stop-color="#8cc4f5"/><stop offset=".54" stop-color="#f3efe0"/></linearGradient>
<radialGradient id="h-sol" cx="455" cy="70" r="260" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff6d0" stop-opacity=".9"/><stop offset=".25" stop-color="#ffe9a8" stop-opacity=".35"/><stop offset="1" stop-color="#ffe9a8" stop-opacity="0"/></radialGradient>
<radialGradient id="h-rayo" cx="455" cy="70" r="300" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff7c8" stop-opacity=".45"/><stop offset="1" stop-color="#fff7c8" stop-opacity="0"/></radialGradient>
<linearGradient id="h-bruma" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef6ff" stop-opacity=".95"/><stop offset=".25" stop-color="#cfe6ff" stop-opacity=".55"/><stop offset=".7" stop-color="#9fc8f2" stop-opacity=".12"/><stop offset="1" stop-color="#1f63c6" stop-opacity=".1"/></linearGradient>
<filter id="h-nube" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".04" numOctaves="4" seed="3" result="r"/><feDisplacementMap in="SourceGraphic" in2="r" scale="16" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="1"/></filter>
<filter id="h-mov" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="0 10"/></filter>
<filter id="h-grano" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.2" numOctaves="2" seed="8" result="r"/><feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .18 0" result="a"/><feComposite in="a" in2="SourceGraphic" operator="in" result="g"/><feBlend in="SourceGraphic" in2="g" mode="multiply"/></filter>
<clipPath id="h-marco"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#h-marco)">
<rect width="{W}" height="{H}" fill="url(#h-cielo)"/>
<rect width="{W}" height="{H}" fill="url(#h-sol)"/>
<g opacity=".8">{rays}</g>
<circle cx="455" cy="70" r="24" fill="url(#g-sol)"/>
{nubes(r, 6, 40, 140, .35, .6, .55, 'an-nubes-lejos')}
<g filter="url(#h-grano)">{suelo(r)}</g>
<rect y="{HOR - 6}" width="{W}" height="{H - HOR}" fill="url(#h-bruma)"/>
{nubes(r, 4, 170, 300, .7, 1.1, .9, 'an-nubes-cerca')}
<g class="an-viento">{viento}</g>
<!-- datos que viajan del CanSat a la estación -->
<path d="M262 240C330 250 380 290 412 330" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="3 7" opacity=".8"/>
<g font-family="ui-monospace,monospace" font-size="10" font-weight="800">
<g><rect x="-26" y="-10" width="52" height="20" rx="10" fill="#fff" stroke="#d3732a" stroke-width="2"/><text text-anchor="middle" y="4" fill="#d3732a">T=18</text>
<animateMotion dur="3.6s" repeatCount="indefinite" path="M262 240C330 250 380 290 412 330"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="3.6s" repeatCount="indefinite"/></g>
<g opacity="0"><rect x="-28" y="-10" width="56" height="20" rx="10" fill="#fff" stroke="#1f63c6" stroke-width="2"/><text text-anchor="middle" y="4" fill="#1f63c6">A=312</text>
<animateMotion dur="3.6s" begin="1.2s" repeatCount="indefinite" path="M262 240C330 250 380 290 412 330"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="3.6s" begin="1.2s" repeatCount="indefinite"/></g>
<g opacity="0"><rect x="-26" y="-10" width="52" height="20" rx="10" fill="#fff" stroke="#2f9e55" stroke-width="2"/><text text-anchor="middle" y="4" fill="#2f9e55">H=61</text>
<animateMotion dur="3.6s" begin="2.4s" repeatCount="indefinite" path="M262 240C330 250 380 290 412 330"/><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.15;.85;1" dur="3.6s" begin="2.4s" repeatCount="indefinite"/></g>
</g>
<!-- CanSat: copia desenfocada (estela de movimiento) y CanSat nítido -->
<defs>{CV.defs('hv')}</defs>
<g class="an-cae2">
<g transform="translate(250 205) scale(.56)">
<g opacity=".3" filter="url(#h-mov)" transform="translate(0 -40)">{cansat()}</g>
{cansat()}
</g>
</g>
{estacion()}
</g>
</svg>'''
    hero_tpl = out
    return out


if __name__ == '__main__':
    print(len(hero()))
