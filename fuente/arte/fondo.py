"""Genera img/fondo.svg: vista aérea desde poca altura (lo que vería el CanSat al caer).

    python fuente/arte/fondo.py
"""
import math
import os
import random

W, H = 1600, 1000
HORIZONTE = 300          # y del horizonte en pantalla
F = 520                  # focal
ALTURA = 1.0             # altura de la cámara (unidades del mundo)
R = random.Random(2027)

CAMPOS = ['#6f9a3e', '#86a84a', '#5d8a35', '#b0a055', '#c7a462', '#8f7444', '#93b25a', '#d1b56c', '#4f7a30', '#a8834e', '#7aa04a']


def proy(x, z):
    """Mundo (x lateral, z profundidad) -> pantalla."""
    return W / 2 + F * x / z, HORIZONTE + F * ALTURA / z


def poly(pts, fill, extra=''):
    d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


def main():
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice">',
           '<defs>',
           '<linearGradient id="cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1a3a"/><stop offset=".12" stop-color="#173c82"/><stop offset=".24" stop-color="#4f8fdc"/><stop offset=".31" stop-color="#cfe8ff"/><stop offset="1" stop-color="#cfe8ff"/></linearGradient>',
           '<linearGradient id="bruma" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e3f1ff" stop-opacity=".95"/><stop offset=".08" stop-color="#b8d8f6" stop-opacity=".55"/><stop offset=".3" stop-color="#8fbbe8" stop-opacity=".18"/><stop offset="1" stop-color="#1f63c6" stop-opacity=".08"/></linearGradient>',
           '<radialGradient id="nube"><stop offset="0" stop-color="#fff"/><stop offset=".7" stop-color="#f4f9ff"/><stop offset="1" stop-color="#e3eefb" stop-opacity="0"/></radialGradient>',
           '<radialGradient id="sombra"><stop offset="0" stop-color="#0b1a3a" stop-opacity=".35"/><stop offset="1" stop-color="#0b1a3a" stop-opacity="0"/></radialGradient>',
           '<filter id="suave"><feGaussianBlur stdDeviation="1.2"/></filter>',
           '</defs>']
    out.append(f'<rect width="{W}" height="{H}" fill="url(#cielo)"/>')
    # todo el suelo se inclina un poco, como en una foto tomada desde el aire
    out.append(f'<g transform="rotate(-7 {W / 2} {HORIZONTE + 200})">')
    out.append(f'<rect x="-400" y="{HORIZONTE - 2}" width="{W + 800}" height="{H + 600}" fill="#6f8a4c"/>')

    # parcelas en perspectiva
    zs = [0.55 * (1.13 ** i) for i in range(34)]
    for i in range(len(zs) - 1):
        z0, z1 = zs[i], zs[i + 1]
        x = -9.0
        while x < 9.0:
            w = R.uniform(0.25, 0.75) * (1 + z0 * 0.08)
            c = R.choice(CAMPOS)
            pts = [proy(x, z0), proy(x + w, z0), proy(x + w, z1), proy(x, z1)]
            out.append(poly(pts, c, ' stroke="#5b6b3c" stroke-opacity=".35" stroke-width=".6"'))
            # surcos en algunos campos cercanos
            if z0 < 2.2 and R.random() < .35:
                for k in range(1, 5):
                    xx = x + w * k / 5
                    a, b = proy(xx, z0), proy(xx, z1)
                    out.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#000" stroke-opacity=".08" stroke-width="1"/>')
            x += w

    # río
    pts_izq, pts_der = [], []
    for k in range(60):
        z = 0.6 + k * 0.25
        xc = 2.2 * math.sin(z * 0.55) - 1.5
        pts_izq.append(proy(xc - 0.09, z))
        pts_der.append(proy(xc + 0.09, z))
    out.append(poly(pts_izq + pts_der[::-1], '#4f86c6', ' opacity=".9"'))

    # carreteras
    for xr in (1.6, -4.5):
        a, b, c, d = proy(xr - .04, .55), proy(xr + .04, .55), proy(xr + .04, 40), proy(xr - .04, 40)
        out.append(poly([a, b, c, d], '#d8d2c2', ' opacity=".9"'))
    a, b, c, d = proy(-9, 1.9), proy(9, 1.9), proy(9, 1.97), proy(-9, 1.97)
    out.append(poly([a, b, c, d], '#d8d2c2', ' opacity=".85"'))

    # pueblo con colegio
    for _ in range(140):
        xb = R.gauss(2.6, .45)
        zb = R.gauss(2.6, .35)
        if zb < .8:
            continue
        s = R.uniform(.05, .11)
        p = [proy(xb, zb), proy(xb + s, zb), proy(xb + s, zb + s), proy(xb, zb + s)]
        out.append(poly(p, R.choice(['#e9e2d4', '#cfc6b6', '#b7553f', '#c96a4e', '#ddd7cb'])))
    # el colegio y su pista
    p = [proy(1.95, 1.45), proy(2.35, 1.45), proy(2.35, 1.62), proy(1.95, 1.62)]
    out.append(poly(p, '#c9573f', ' stroke="#7a2e20" stroke-width="1"'))
    p = [proy(1.95, 1.25), proy(2.45, 1.25), proy(2.45, 1.42), proy(1.95, 1.42)]
    out.append(poly(p, '#3f8f6a'))
    p = [proy(2.0, 1.28), proy(2.4, 1.28), proy(2.4, 1.39), proy(2.0, 1.39)]
    out.append(poly(p, 'none', ' stroke="#fff" stroke-width="1.6" stroke-opacity=".8"'))

    # arboledas
    for _ in range(260):
        xt, zt = R.uniform(-8, 8), R.uniform(.7, 8)
        x, y = proy(xt, zt)
        r = max(1.2, 9 / zt)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="#3e5f2f" opacity=".75"/>')

    # bruma de la atmósfera sobre el suelo
    out.append(f'<rect x="-400" y="{HORIZONTE - 2}" width="{W + 800}" height="{H + 600}" fill="url(#bruma)"/>')
    out.append('</g>')

    # nubes bajas (con su sombra)
    for _ in range(16):
        x = R.uniform(-50, W + 50)
        y = R.uniform(HORIZONTE + 30, H - 40)
        esc = 0.25 + (y - HORIZONTE) / (H - HORIZONTE) * 1.4
        out.append(f'<ellipse cx="{x + 40 * esc:.0f}" cy="{y + 70 * esc:.0f}" rx="{90 * esc:.0f}" ry="{26 * esc:.0f}" fill="url(#sombra)"/>')
        g = [f'<g transform="translate({x:.0f} {y:.0f}) scale({esc:.2f})" opacity=".95">']
        for _ in range(7):
            g.append(f'<ellipse cx="{R.uniform(-70, 70):.0f}" cy="{R.uniform(-14, 12):.0f}" rx="{R.uniform(30, 60):.0f}" ry="{R.uniform(16, 30):.0f}" fill="url(#nube)"/>')
        g.append('</g>')
        out.append(''.join(g))
    # nubes del horizonte
    for _ in range(40):
        x = R.uniform(-50, W + 50)
        y = HORIZONTE - 10 + (x - W / 2) * math.tan(math.radians(7)) * -1 + R.uniform(-6, 18)
        out.append(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(20, 55):.0f}" ry="{R.uniform(5, 10):.0f}" fill="#fff" opacity=".8" filter="url(#suave)"/>')
    out.append('</svg>')
    ruta = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'estatico', 'img', 'fondo.svg')
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    print('fondo.svg', os.path.getsize(ruta) // 1024, 'KB')


if __name__ == '__main__':
    main()
