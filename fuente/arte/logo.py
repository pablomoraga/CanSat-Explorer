"""Logo de CanSat Explorer (img/logo.svg) e icono (img/icono.svg).

Insignia redonda con volumen: cielo, sol, nubes, colinas; un cohete con estela de humo
y la lata CanSat colgada de su paracaídas (el mismo dibujo que la animación, quieto). Cinta con el título arriba.

    python fuente/arte/logo.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cansat_vuelo as CV  # noqa: E402
import letra_logo as LL  # noqa: E402

CX, CY, R = 200, 262, 150
SX, SY = 300, 322   # sol grande y lejano, casi en el horizonte, detrás de nubes y colinas
LATA = 1.6          # aumento de la lata respecto al paracaídas
DY = 26             # la cinta del título baja sobre la insignia
COHETE = 'translate(122 290) rotate(32) scale(.75)'   # esbelto, más centrado y al fondo (detrás de nubes y paracaídas)

DEFS = f'''<defs>
<linearGradient id="g-aro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2f6fd0"/><stop offset=".5" stop-color="#173c82"/><stop offset="1" stop-color="#0b1a3a"/></linearGradient>
<linearGradient id="g-aro2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#bcd4f2"/></linearGradient>
<linearGradient id="g-cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f5fc4"/><stop offset=".55" stop-color="#5aa4f5"/><stop offset="1" stop-color="#cde8ff"/></linearGradient>
<radialGradient id="g-sol" cx=".38" cy=".35" r=".7"><stop offset="0" stop-color="#fffbe0"/><stop offset=".45" stop-color="#ffd84a"/><stop offset="1" stop-color="#f29b1d"/></radialGradient>
<radialGradient id="g-halo"><stop offset="0" stop-color="#fff3b0" stop-opacity=".8"/><stop offset="1" stop-color="#fff3b0" stop-opacity="0"/></radialGradient>
<radialGradient id="g-nube" cx=".45" cy=".3" r=".8"><stop offset="0" stop-color="#ffffff"/><stop offset=".7" stop-color="#f1f7ff"/><stop offset="1" stop-color="#c9dcf5"/></radialGradient>
<linearGradient id="g-col1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#a6dc78"/><stop offset="1" stop-color="#5aa84a"/></linearGradient>
<linearGradient id="g-col2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6cc255"/><stop offset="1" stop-color="#2f7a36"/></linearGradient>
<linearGradient id="g-alu" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7c879b"/><stop offset=".25" stop-color="#e9eef5"/><stop offset=".45" stop-color="#ffffff"/><stop offset=".8" stop-color="#b4bfcf"/><stop offset="1" stop-color="#8a96aa"/></linearGradient>
<linearGradient id="g-etiq" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#c9520f"/><stop offset=".35" stop-color="#ff9a3c"/><stop offset=".6" stop-color="#ff8424"/><stop offset="1" stop-color="#d9600f"/></linearGradient>
<linearGradient id="g-cinta" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff6b5a"/><stop offset="1" stop-color="#c42f22"/></linearGradient>
<radialGradient id="g-pcb" cx=".3" cy=".3" r=".9"><stop offset="0" stop-color="#2fae70"/><stop offset="1" stop-color="#0d5535"/></radialGradient>
<linearGradient id="g-chapa" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f7fb"/><stop offset=".5" stop-color="#c3ccd8"/><stop offset="1" stop-color="#9aa6b8"/></linearGradient>
<linearGradient id="g-tapa" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#9aa6b8"/><stop offset=".4" stop-color="#ffffff"/><stop offset="1" stop-color="#aeb9c9"/></linearGradient>
<linearGradient id="g-tela-n" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffb35c"/><stop offset="1" stop-color="#e3620f"/></linearGradient>
<linearGradient id="g-tela-b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d6e3f3"/></linearGradient>
<linearGradient id="g-cohete" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#b9c3d2"/><stop offset=".4" stop-color="#ffffff"/><stop offset="1" stop-color="#97a3b6"/></linearGradient>
<linearGradient id="g-aleta" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5d4d"/><stop offset="1" stop-color="#b8261a"/></linearGradient>
<radialGradient id="g-ventana" cx=".35" cy=".35" r=".7"><stop offset="0" stop-color="#d6efff"/><stop offset=".5" stop-color="#5aa9ff"/><stop offset="1" stop-color="#1f4f9e"/></radialGradient>
<radialGradient id="g-fuego" cx=".5" cy=".1" r=".9"><stop offset="0" stop-color="#fff6c2"/><stop offset=".4" stop-color="#ffcc33"/><stop offset="1" stop-color="#ff6a1a"/></radialGradient>
<radialGradient id="g-humo" cx=".4" cy=".35" r=".7"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#d5e4f7"/></radialGradient>
<linearGradient id="g-banda" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b82e6"/><stop offset=".55" stop-color="#1f5fc4"/><stop offset="1" stop-color="#123d8a"/></linearGradient>
<linearGradient id="g-banda-p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a4ea8"/><stop offset="1" stop-color="#0b1a3a"/></linearGradient>
{CV.defs('lg-')}
<clipPath id="c-insignia"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath>
<clipPath id="c-lata"><rect x="-46" y="-78" width="92" height="156" rx="20"/></clipPath>
<filter id="f-sombra" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="6" stdDeviation="6" flood-color="#0b1a3a" flood-opacity=".35"/></filter>
<filter id="f-sombra-s" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="0" dy="3" stdDeviation="2.5" flood-color="#0b1a3a" flood-opacity=".35"/></filter>
<filter id="f-brillo"><feGaussianBlur stdDeviation="2"/></filter>
<path id="p-titulo" d="M50 96Q200 44 350 96"/>
<filter id="f-ruido" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="4" result="r"/><feColorMatrix in="r" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .22 0" result="a"/><feComposite in="a" in2="SourceGraphic" operator="in" result="g"/><feBlend in="SourceGraphic" in2="g" mode="multiply"/></filter>
<filter id="f-cepillado" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9 .015" numOctaves="2" seed="9" result="r"/><feColorMatrix in="r" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .35 0" result="a"/><feComposite in="a" in2="SourceGraphic" operator="in" result="g"/><feBlend in="g" in2="SourceGraphic" mode="screen"/></filter>
<filter id="f-humo" x="-40%" y="-40%" width="180%" height="180%"><feTurbulence type="fractalNoise" baseFrequency=".06" numOctaves="3" seed="2" result="r"/><feDisplacementMap in="SourceGraphic" in2="r" scale="14" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation=".8"/></filter>
<filter id="f-mov" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="9 0"/></filter>
<filter id="f-nube" x="-30%" y="-30%" width="160%" height="160%"><feTurbulence type="fractalNoise" baseFrequency=".045" numOctaves="4" seed="11" result="r"/><feDisplacementMap in="SourceGraphic" in2="r" scale="18" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="1.2"/></filter>
<radialGradient id="g-dispersion" cx=".5" cy="1" r=".9"><stop offset="0" stop-color="#fff6dd" stop-opacity=".75"/><stop offset=".35" stop-color="#cfe8ff" stop-opacity=".35"/><stop offset="1" stop-color="#cfe8ff" stop-opacity="0"/></radialGradient>
<radialGradient id="g-vineta" cx=".5" cy=".45" r=".55"><stop offset=".72" stop-color="#0b1a3a" stop-opacity="0"/><stop offset="1" stop-color="#0b1a3a" stop-opacity=".45"/></radialGradient>
<radialGradient id="g-rayo" cx="0" cy="0" r="1"><stop offset="0" stop-color="#fff7c8" stop-opacity=".55"/><stop offset="1" stop-color="#fff7c8" stop-opacity="0"/></radialGradient>
<linearGradient id="g-bruma" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e8f4ff" stop-opacity="0"/><stop offset=".6" stop-color="#e8f4ff" stop-opacity=".55"/><stop offset="1" stop-color="#e8f4ff" stop-opacity="0"/></linearGradient>
<linearGradient id="g-tela-sombra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0b1a3a" stop-opacity=".28"/></linearGradient>
<pattern id="p-tela" width="4" height="4" patternUnits="userSpaceOnUse"><path d="M0 0h4M0 2h4" stroke="#000" stroke-opacity=".06" stroke-width="1"/></pattern>
</defs>'''


def nube(x, y, k=1.0):
    bolas = [(-30, 6, 18), (-10, -8, 22), (14, -4, 20), (32, 8, 15), (0, 10, 20)]
    c = ''.join(f'<circle cx="{bx}" cy="{by}" r="{br}"/>' for bx, by, br in bolas)
    return (f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="2" cy="26" rx="44" ry="6" fill="#1f4f9e" opacity=".18"/>'
            f'<g fill="url(#g-nube)">{c}</g></g>')


def humo(x0, y0, x1, y1, n=9):
    out = []
    for i in range(n):
        t = i / (n - 1)
        # curva suave de la estela
        x = x0 + (x1 - x0) * t + 18 * math.sin(t * math.pi)
        y = y0 + (y1 - y0) * t
        r = 13 - 8.5 * t
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="url(#g-humo)" opacity="{0.95 - 0.35 * t:.2f}"/>')
    return '<g filter="url(#f-sombra-s)">' + ''.join(out) + '</g>'


def cohete():
    """Cohete esbelto, de fondo: cuerpo largo, ojiva roja, dos ventanillas y aletas en flecha."""
    return (f'<g transform="{COHETE}">'
            '<path d="M-6 44Q0 84 6 44z" fill="url(#g-fuego)"/>'
            '<path d="M-3 46Q0 66 3 46z" fill="#fffbe0"/>'
            '<path d="M-9 18L-22 44Q-23 49-17 47L-9 41z" fill="url(#g-aleta)" stroke="#0b1a3a" stroke-width="2" stroke-linejoin="round"/>'
            '<path d="M9 18L22 44Q23 49 17 47L9 41z" fill="url(#g-aleta)" stroke="#0b1a3a" stroke-width="2" stroke-linejoin="round"/>'
            '<path d="M0-74C11-58 12-30 10 42H-10C-12-30-11-58 0-74z" fill="url(#g-cohete)" stroke="#0b1a3a" stroke-width="2.4"/>'
            '<path d="M0-74C6-67 8.5-60 10-52H-10C-8.5-60-6-67 0-74z" fill="url(#g-aleta)" stroke="#0b1a3a" stroke-width="2"/>'
            '<path d="M-10.6 14H10.6" stroke="#d83a2e" stroke-width="4"/>'
            '<circle cy="-30" r="6" fill="url(#g-ventana)" stroke="#0b1a3a" stroke-width="2.2"/><circle cx="-2" cy="-32" r="1.8" fill="#fff" opacity=".9"/>'
            '<circle cy="-10" r="4.2" fill="url(#g-ventana)" stroke="#0b1a3a" stroke-width="2"/>'
            '<path d="M-5-58C-7.5-40-8-10-7 36" stroke="#fff" stroke-width="2.6" stroke-linecap="round" opacity=".7" fill="none"/>'
            '<path d="M0 18V41" stroke="#0b1a3a" stroke-width="2"/>'
            '<rect x="-10" y="38" width="20" height="7" rx="2" fill="#5b6679" stroke="#0b1a3a" stroke-width="2"/>'
            '</g>')


def paracaidas():
    # cúpula de 4 gajos, centrada en (0,0) con el borde inferior en y=0
    gajos = []
    xs = [-72, -36, 0, 36, 72]
    fills = ['url(#g-tela-n)', 'url(#g-tela-b)', 'url(#g-tela-n)', 'url(#g-tela-b)']
    for i in range(4):
        a, b = xs[i], xs[i + 1]
        # parte superior siguiendo una elipse
        def top(x):
            return -66 * math.sqrt(max(0.0, 1 - (x / 72) ** 2))
        pts = [f'{a},{0}']
        for k in range(11):
            x = a + (b - a) * k / 10
            pts.append(f'{x:.1f},{top(x):.1f}')
        d = 'M' + ' L'.join(pts) + f' L{b},0 Q{(a + b) / 2},-12 {a},0z'
        gajos.append(f'<path d="{d}" fill="{fills[i]}"/><path d="{d}" fill="url(#p-tela)"/><path d="{d}" fill="url(#g-tela-sombra)"/>')
    contorno = ('M-72 0' + ''.join(f' L{x:.1f},{-66 * math.sqrt(max(0, 1 - (x / 72) ** 2)):.1f}' for x in [-72 + 144 * k / 40 for k in range(41)])
                + ' Q54,-12 36,0 Q18,-12 0,0 Q-18,-12 -36,0 Q-54,-12 -72,0z')
    cuerdas = ''.join(f'<path d="M{x} -1L{tx} 92" />' for x, tx in ((-72, -34), (-36, -14), (36, 14), (72, 34)))
    return ('<g transform="translate(208 186) rotate(6) scale(.78)">'
            f'<g stroke="#0b1a3a" stroke-width="1.8" opacity=".75">{cuerdas}</g>'
            '<g filter="url(#f-sombra)">' + ''.join(gajos) +
            f'<path d="{contorno}" fill="none" stroke="#0b1a3a" stroke-width="2.6" stroke-linejoin="round"/>'
            '<path d="M-36 0Q-34 -40 -14 -62M36 0Q34 -40 14 -62M0 0V-66" stroke="#0b1a3a" stroke-width="1.4" opacity=".35" fill="none"/>'
            '<path d="M-50 -38Q-38 -60 -10 -64" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".55" fill="none"/>'
            '</g></g>')


def lata():
    s = ['<g transform="translate(214 314) rotate(8) scale(.78)" filter="url(#f-sombra)">']
    # cables por detrás (salen de la electrónica)
    s.append('<g fill="none" stroke-linecap="round">'
             '<path d="M40 -30C76 -40 86 -6 62 4C48 10 52 30 40 34" stroke="#0b1a3a" stroke-width="8"/>'
             '<path d="M40 -30C76 -40 86 -6 62 4C48 10 52 30 40 34" stroke="#e8483a" stroke-width="5"/>'
             '<path d="M40 10C82 14 82 54 46 56" stroke="#0b1a3a" stroke-width="8"/>'
             '<path d="M40 10C82 14 82 54 46 56" stroke="#ffd23f" stroke-width="5"/>'
             '<path d="M40 -52C70 -70 92 -40 74 -22" stroke="#0b1a3a" stroke-width="8"/>'
             '<path d="M40 -52C70 -70 92 -40 74 -22" stroke="#3a8ef0" stroke-width="5"/>'
             '</g>')
    s.append('<g clip-path="url(#c-lata)">')
    # mitad izquierda: lata de aluminio con etiqueta naranja
    s.append('<rect x="-46" y="-78" width="50" height="156" fill="url(#g-alu)" filter="url(#f-cepillado)"/>')
    s.append('<rect x="-46" y="-40" width="50" height="80" fill="url(#g-etiq)"/>')
    s.append('<path d="M-46 -40h50M-46 40h50" stroke="#8a3a08" stroke-width="2" opacity=".5"/>')
    s.append('<g fill="#fff3e0" opacity=".95"><path d="M-27 -16l4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z"/></g>')
    s.append('<text x="-21" y="28" text-anchor="middle" font-family="system-ui,sans-serif" font-size="12" font-weight="900" fill="#fff">CAN</text>')
    # mitad derecha: electrónica
    s.append('<rect x="2" y="-78" width="46" height="156" fill="url(#g-pcb)" filter="url(#f-ruido)"/>')
    s.append('<g stroke="#f2cf63" stroke-width="1.6" fill="none" opacity=".85" stroke-linecap="round">'
             '<path d="M8 -66h14v12h14M8 -6h10v-10h20M8 26h24v10M12 62h12v-8h12"/></g>'
             '<g fill="#f2cf63">' + ''.join(f'<circle cx="{x}" cy="{y}" r="2"/>' for x, y in ((36, -54), (38, -16), (32, 36), (36, 54), (8, -66), (8, -6))) + '</g>')
    # módulo ESP32 (chapa metálica)
    s.append('<rect x="10" y="-60" width="30" height="34" rx="3" fill="url(#g-chapa)" stroke="#0b1a3a" stroke-width="1.6"/>'
             '<text x="25" y="-39" text-anchor="middle" font-family="ui-monospace,monospace" font-size="7" font-weight="800" fill="#4a5568">ESP32</text>'
             '<path d="M13 -56h24" stroke="#fff" stroke-width="1.5" opacity=".8"/>')
    # sensor (placa morada)
    s.append('<rect x="12" y="-14" width="26" height="20" rx="3" fill="#7b4fd0" stroke="#0b1a3a" stroke-width="1.6"/>'
             '<rect x="20" y="-9" width="10" height="10" rx="1.5" fill="#d9dee7"/>')
    # chip negro con patas
    s.append('<rect x="14" y="16" width="22" height="16" rx="2" fill="#1a1d24"/>'
             '<g fill="#cfd7e3">' + ''.join(f'<rect x="{16 + i * 5}" y="13" width="2" height="3"/><rect x="{16 + i * 5}" y="32" width="2" height="3"/>' for i in range(4)) + '</g>')
    # LEDs encendidos
    for i, c in enumerate(('#ff5a36', '#2fdc6a', '#5aa9ff')):
        x = 14 + i * 11
        s.append(f'<circle cx="{x}" cy="48" r="6" fill="{c}" opacity=".35" filter="url(#f-brillo)"/><circle cx="{x}" cy="48" r="3.2" fill="{c}" stroke="#0b1a3a" stroke-width="1"/>')
    # borde partido entre las dos mitades (metal rasgado)
    zig = 'M4 -78' + ''.join(f' L{4 + (5 if k % 2 else -3)},{-78 + k * 9.75}' for k in range(1, 17))
    s.append(f'<path d="{zig} L-1 78 L-6 78 L-6 -78z" fill="#dfe5ee" opacity=".9"/>')
    s.append(f'<path d="{zig}" fill="none" stroke="#0b1a3a" stroke-width="2" stroke-linejoin="round"/>')
    s.append('<rect x="22" y="-78" width="26" height="156" fill="url(#g-tela-sombra)" opacity=".0"/>')
    s.append('<linearGradient id="g-cil" x1="0" x2="1"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient><rect x="-46" y="-78" width="92" height="156" fill="url(#g-cil)"/>')
    # brillo vertical del cilindro
    s.append('<rect x="-34" y="-74" width="7" height="148" rx="3.5" fill="#fff" opacity=".45"/>')
    s.append('</g>')
    # cintas rojas que rodean la lata
    for y in (-58, 58):
        s.append(f'<rect x="-49" y="{y - 6}" width="98" height="12" rx="6" fill="url(#g-cinta)" stroke="#0b1a3a" stroke-width="2"/>'
                 f'<rect x="-42" y="{y - 4}" width="60" height="3" rx="1.5" fill="#fff" opacity=".45"/>')
    # contorno y tapa
    s.append('<rect x="-46" y="-78" width="92" height="156" rx="20" fill="none" stroke="#0b1a3a" stroke-width="3"/>')
    s.append('<ellipse cx="0" cy="-76" rx="42" ry="9" fill="url(#g-tapa)" stroke="#0b1a3a" stroke-width="2.6"/>'
             '<ellipse cx="0" cy="-76" rx="28" ry="5" fill="none" stroke="#9aa6b8" stroke-width="2"/>')
    # antena
    s.append('<path d="M26 -82L36 -108" stroke="#0b1a3a" stroke-width="3" stroke-linecap="round"/><circle cx="37" cy="-110" r="5" fill="#e8483a" stroke="#0b1a3a" stroke-width="2"/>')
    s.append('</g>')
    return ''.join(s)


def _random(seed):
    import random
    return random.Random(seed)


def humo_cohete():
    return (f'<g filter="url(#f-humo)">{humo(84, 356, 104, 322, 7)}</g>'
            '<path d="M98 312L84 332M110 318L96 340M88 306L76 324" stroke="#fff" stroke-width="2" stroke-linecap="round" opacity=".45"/>')


def capas_nubes():
    """Nubes procedurales en tres profundidades: las lejanas, más pálidas y pequeñas (perspectiva aérea)."""
    r = _random(27)
    s = []
    for capa, (n, y0, y1, k0, op) in enumerate(((7, 300, 330, .35, .55), (5, 200, 300, .55, .8), (3, 150, 250, .8, .95))):
        for _ in range(n):
            x = r.uniform(60, 340)
            y = r.uniform(y0, y1)
            k = k0 * r.uniform(.8, 1.2)
            if 150 < x < 280 and y < 260 and capa == 2:
                continue  # deja libre el paracaídas
            s.append(f'<g opacity="{op}" filter="url(#f-nube)">{nube(x, y, k)}</g>')
    return ''.join(s)


def campos():
    """Parcelas procedurales en perspectiva sobre las colinas."""
    r = _random(5)
    cols = ['#7cc36a', '#9fd27a', '#c9d977', '#6aa84f', '#b7c66a', '#8fbf5a']
    s = ['<g opacity=".55">']
    for fila in range(5):
        y = 356 + fila * 9 + fila * fila * 1.5
        h = 7 + fila * 2
        x = 40
        while x < 370:
            w = r.uniform(16, 34) * (1 + fila * .35)
            s.append(f'<path d="M{x:.1f} {y:.1f}h{w:.1f}l{fila * .8:.1f} {h:.1f}h-{w:.1f}z" fill="{r.choice(cols)}" stroke="#2f7a36" stroke-opacity=".25" stroke-width=".6"/>')
            x += w
    s.append('</g>')
    return ''.join(s)


def rayos_sol():
    s = ['<g opacity=".7">']
    for a in range(0, 360, 24):
        import math
        a1, a2 = math.radians(a - 4), math.radians(a + 4)
        s.append(f'<path d="M{SX} {SY}L{SX + 140 * math.cos(a1):.1f} {SY + 140 * math.sin(a1):.1f}L{SX + 140 * math.cos(a2):.1f} {SY + 140 * math.sin(a2):.1f}z" fill="url(#g-rayo)"/>')
    s.append('</g>')
    return ''.join(s)


def _cansat_quieto():
    """El CanSat de la animación, quieto y con la etiqueta centrada de frente."""
    import re
    g = CV.cansat('lg-', oscila=False)
    g = re.sub(r'<animateTransform attributeName="transform" type="translate"[^>]*/>', '', g)
    g = re.sub(r'<animateTransform attributeName="transform" type="scale"[^>]*/>', '', g)
    # la lata, más grande que en la animación para darle protagonismo: crece desde el enganche de los cordones
    lata = CV._lata('lg-')
    lata = re.sub(r'<animateTransform attributeName="transform" type="translate"[^>]*/>', '', lata)
    lata = re.sub(r'<animateTransform attributeName="transform" type="scale"[^>]*/>', '', lata)
    assert lata in g
    g = g.replace(lata, f'<g transform="translate(0 {CV.C[1]}) scale({LATA}) translate(0 {-CV.C[1]})">{lata}</g>', 1)
    return g.replace('<g><rect x="-22.0" y="22"', '<g transform="translate(-8 0)"><rect x="-22.0" y="22"', 1)


def insignia():
    s = [f'<circle cx="{CX}" cy="{CY + 6}" r="{R + 16}" fill="#0b1a3a" opacity=".25" filter="url(#f-brillo)"/>',
         f'<circle cx="{CX}" cy="{CY}" r="{R + 16}" fill="url(#g-aro)"/>',
         f'<circle cx="{CX}" cy="{CY}" r="{R + 16}" fill="#fff" opacity=".9" filter="url(#f-ruido)" style="mix-blend-mode:overlay"/>',
         f'<circle cx="{CX}" cy="{CY}" r="{R + 8}" fill="none" stroke="url(#g-aro2)" stroke-width="4"/>',
         '<g clip-path="url(#c-insignia)">',
         f'<rect x="{CX - R}" y="{CY - R}" width="{2 * R}" height="{2 * R}" fill="url(#g-cielo)"/>',
         # dispersión atmosférica: el cielo se aclara y se calienta hacia el horizonte y el sol
         f'<rect x="{CX - R}" y="{CY - R}" width="{2 * R}" height="{2 * R}" fill="url(#g-dispersion)"/>',
         rayos_sol(),
         f'<circle cx="{SX}" cy="{SY}" r="92" fill="url(#g-halo)"/><circle cx="{SX}" cy="{SY}" r="40" fill="url(#g-sol)" opacity=".92"/>',
         # el cohete va al fondo: detrás de las nubes y velado por la bruma
         f'<g opacity=".9">{humo_cohete()}<g opacity=".45" filter="url(#f-mov)" transform="translate(-8 10)">{cohete()}</g>{cohete()}</g>',
         capas_nubes(),
         '<path d="M40 352C110 318 170 336 220 346S330 320 370 332V420H40z" fill="url(#g-col1)"/>',
         campos(),
         '<path d="M40 378C100 350 160 364 210 378S320 356 370 368V420H40z" fill="url(#g-col2)" filter="url(#f-ruido)"/>',
         '<path d="M70 360C100 348 130 348 160 356" stroke="#fff" stroke-width="3" opacity=".35" fill="none" stroke-linecap="round"/>',
         ''.join(f'<g transform="translate({x} {y})"><rect x="-2" y="0" width="4" height="9" fill="#6b4a2b"/><circle cy="-4" r="9" fill="#2f7a36"/><circle cx="-3" cy="-7" r="3.5" fill="#6cc255"/></g>'
                 for x, y in ((80, 366), (98, 372), (318, 360), (336, 366))),
         # bruma baja sobre el horizonte (perspectiva aérea)
         '<rect x="40" y="320" width="330" height="50" fill="url(#g-bruma)"/>',
         # viñeta interior: da volumen de cúpula a la insignia
         f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#g-vineta)"/>',
         f'<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="#0b1a3a" stroke-width="3"/>',
         '<path d="M90 170A150 150 0 0 1 220 113" stroke="#fff" stroke-width="6" opacity=".35" fill="none" stroke-linecap="round"/>',
         '<path d="M78 200A150 150 0 0 1 92 168" stroke="#fff" stroke-width="3" opacity=".25" fill="none" stroke-linecap="round"/>',
         '</g>',
         # protagonista: la lata y su paracaídas, grandes y fuera del recorte, asomando por el aro de abajo
         f'<g transform="translate(212 330) rotate(4) scale(.76)" filter="url(#f-sombra)">{_cansat_quieto()}</g>']
    return ''.join(s)


def _bezier(t, p0, p1, p2):
    x = (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0]
    y = (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]
    dx = 2 * (1 - t) * (p1[0] - p0[0]) + 2 * t * (p2[0] - p1[0])
    dy = 2 * (1 - t) * (p1[1] - p0[1]) + 2 * t * (p2[1] - p1[1])
    return x, y, math.degrees(math.atan2(dy, dx))


def titulo(cap=27, ancho_max=262, p0=(47, 107), p1=(200, 52), p2=(353, 107)):
    """Cada letra colocada sobre la línea central de la cinta (medida por longitud de arco),
    con las mayúsculas centradas en el alto de la banda."""
    texto = [(c, '#fff8ec') for c in 'CanSat '] + [(c, '#ffb347') for c in 'Explorer']
    unidades = sum(LL.GLIFOS[c][0] for c, _ in texto)
    k = min(cap / LL.CAP, ancho_max / unidades)
    baja = LL.CAP * k / 2   # la línea base queda media mayúscula por debajo del centro
    p0, p1, p2 = [(x, y + baja) for x, y in (p0, p1, p2)]
    ancho = unidades * k
    # tabla de longitud de arco de la curva
    pts = [_bezier(i / 400, p0, p1, p2) for i in range(401)]
    acum = [0.0]
    for a, b in zip(pts, pts[1:]):
        acum.append(acum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    s = (acum[-1] - ancho) / 2
    trazos, rellenos = [], []
    for c, col in texto:
        adv = LL.GLIFOS[c][0] * k
        centro = s + adv / 2
        i = min(range(401), key=lambda n: abs(acum[n] - centro))
        x, y, ang = pts[i]
        d = LL.GLIFOS[c][1]
        if d:
            tr = f'translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({k:.4f} {-k:.4f}) translate({-LL.GLIFOS[c][0] / 2:.0f} 0)'
            trazos.append(f'<path transform="{tr}" d="{d}"/>')
            rellenos.append(f'<path transform="{tr}" d="{d}" fill="{col}"/>')
        s += adv
    return ('<g stroke="#0b1a3a" stroke-width="{0}" stroke-linejoin="round" fill="#0b1a3a">'.format(5 / k) + ''.join(trazos) + '</g>'
            + '<g>' + ''.join(rellenos) + '</g>')


def cinta():
    return (f'<g transform="translate(0 {DY})"><g filter="url(#f-sombra)">'
            # puntas plegadas
            '<path d="M48 100L18 108 34 128 18 148 64 140z" fill="url(#g-banda-p)" stroke="#0b1a3a" stroke-width="2.4" stroke-linejoin="round"/>'
            '<path d="M352 100L382 108 366 128 382 148 336 140z" fill="url(#g-banda-p)" stroke="#0b1a3a" stroke-width="2.4" stroke-linejoin="round"/>'
            # banda curva
            '<path d="M46 78Q200 22 354 78L352 136Q200 82 48 136z" fill="url(#g-banda)" stroke="#0b1a3a" stroke-width="3" stroke-linejoin="round"/>'
            '<path d="M58 86Q200 36 342 86" stroke="#fff" stroke-width="2.5" opacity=".35" fill="none"/>'
            '</g>' + titulo() + '</g>')


def logo():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 30 400 418" role="img" '
            'aria-label="CanSat Explorer: una lata CanSat baja colgada de su paracaídas mientras un cohete cruza el cielo">'
            + DEFS + insignia() + cinta() + '</svg>')


def icono():
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{CX - R - 18} {CY - R - 18} {2 * R + 36} {2 * R + 36}">'
            + DEFS + insignia() + '</svg>')


if __name__ == '__main__':
    img = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'estatico', 'img')
    for nombre, f in (('logo.svg', logo), ('icono.svg', icono)):
        with open(os.path.join(img, nombre), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(f())
    print('logo e icono generados')
