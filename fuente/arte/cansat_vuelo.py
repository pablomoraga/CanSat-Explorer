"""CanSat colgado de su paracaídas, dibujado como un sistema único y realista.

- Cúpula semiesférica de 12 gajos naranja/blanco proyectada en 3D (vista ligeramente
  desde abajo: se ve el interior por la boca), con sombreado por gajo, costuras y faldón festoneado.
- 12 cordones que convergen en un punto, destorcedor y cinta hasta la tapa de la lata.
- Lata de aluminio cepillado en proporción real (66 × 115 mm), tapa impresa, antena,
  etiqueta que gira lentamente y rejillas de ventilación.
- Todo el conjunto oscila como un péndulo (SMIL, en coordenadas locales, así nada se separa),
  la lata tiene un segundo balanceo alrededor del punto de unión y la cúpula «respira».

Coordenadas: punto de unión de los cordones en (0, -34); tapa de la lata en y = 0.
"""
import math

R = 112          # radio de la cúpula
HD = 84          # altura de la cúpula
E = 0.17         # inclinación de la vista (elipse de la boca)
YC = -176        # centro de la boca
C = (0, -34)     # confluencia de cordones
NG = 12          # gajos
WL, HL = 44, 77  # lata (66 × 115 mm)


def _p(t, phi):
    """Punto de la cúpula: t = 0 en el vértice, 90º en el borde; phi = azimut (0 = hacia el espectador)."""
    t, phi = math.radians(t), math.radians(phi)
    return R * math.sin(t) * math.sin(phi), YC - HD * math.cos(t) - E * R * math.sin(t) * math.cos(phi)


def _hex(c, k):
    c = c.lstrip('#')
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    f = (lambda v: min(255, int(v * k))) if k <= 1 else (lambda v: min(255, int(v + (255 - v) * (k - 1))))
    return f'#{f(r):02x}{f(g):02x}{f(b):02x}'


def _d(pts):
    return 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'z'


def defs(p):
    return f'''<linearGradient id="{p}alu" x1="0" x2="1"><stop offset="0" stop-color="#59626c"/><stop offset=".16" stop-color="#b9c2cb"/><stop offset=".3" stop-color="#f7f9fb"/><stop offset=".46" stop-color="#a7b0ba"/><stop offset=".76" stop-color="#dfe5ea"/><stop offset="1" stop-color="#4c545d"/></linearGradient>
<linearGradient id="{p}cil" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".45"/><stop offset=".2" stop-color="#000" stop-opacity="0"/><stop offset=".3" stop-color="#fff" stop-opacity=".45"/><stop offset=".38" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".5"/></linearGradient>
<linearGradient id="{p}tapa" x1="0" x2="1"><stop offset="0" stop-color="#1c1f24"/><stop offset=".35" stop-color="#4a505a"/><stop offset="1" stop-color="#16181c"/></linearGradient>
<radialGradient id="{p}luz" cx=".3" cy=".15" r=".85"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#0b1a3a" stop-opacity=".28"/></radialGradient>
<filter id="{p}cep" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.1 .02" numOctaves="2" seed="5" result="r"/><feColorMatrix in="r" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .5 -.1" result="a"/><feComposite in="a" in2="SourceGraphic" operator="in" result="g"/><feBlend in="g" in2="SourceGraphic" mode="screen"/></filter>
<clipPath id="{p}cuerpo"><path d="M{-WL / 2} 0V{HL}A{WL / 2} 5 0 0 0 {WL / 2} {HL}V0z"/></clipPath>
<clipPath id="{p}boca"><ellipse cx="0" cy="{YC}" rx="{R}" ry="{E * R}"/></clipPath>'''


def _cupula(p):
    s = []
    paso = 360 / NG
    colores = ('#ff6418', '#f3efe6')
    # interior visible por la boca (gajos del fondo, en sombra)
    s.append(f'<ellipse cx="0" cy="{YC}" rx="{R}" ry="{E * R}" fill="#5a2a10"/>')
    s.append(f'<g clip-path="url(#{p}boca)">')
    for k in range(NG):
        f0, f1 = k * paso, (k + 1) * paso
        if math.cos(math.radians((f0 + f1) / 2)) > 0.2:
            continue
        a, b = _p(90, f0), _p(90, f1)
        col = _hex(colores[k % 2], .5 if k % 2 == 0 else .42)
        s.append(f'<path d="{_d([(0, YC - HD), a, b])}" fill="{col}"/>')
    s.append('</g>')
    return ''.join(s)


def _cupula_frente(p):
    s = []
    paso = 360 / NG
    colores = ('#ff6418', '#f3efe6')
    for k in range(NG):
        f0, f1 = -90 + k * paso, -90 + (k + 1) * paso
        if f0 >= 90:
            break
        lado = [_p(t, f0) for t in range(0, 91, 6)]
        festo = []
        for i in range(1, 8):
            u = i / 8
            festo.append(_p(90 + 7 * math.sin(math.pi * u), f0 + (f1 - f0) * u))
        otro = [_p(t, f1) for t in range(90, -1, -6)]
        fm = math.radians((f0 + f1) / 2)
        luz = .62 + .5 * max(0, .75 * math.cos(fm) - .55 * math.sin(fm))
        col = _hex(colores[k % 2], min(luz, 1.12))
        d = _d(lado + festo + otro)
        s.append(f'<path d="{d}" fill="{col}" stroke="{_hex(colores[k % 2], .7)}" stroke-width=".8" stroke-linejoin="round"/>')
    # costuras y dobladillo del faldón
    for k in range(NG // 2 + 1):
        f = -90 + k * paso
        s.append('<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in (_p(t, f) for t in range(0, 91, 6)))
                 + '" fill="none" stroke="#7a2e0a" stroke-opacity=".35" stroke-width="1.2"/>')
    borde = [_p(90, f) for f in range(-90, 91, 5)]
    s.append('<path d="M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in borde) + '" fill="none" stroke="#5a2a10" stroke-opacity=".45" stroke-width="2.4"/>')
    # luz global (volumen) recortada a la silueta
    sil = [_p(t, -90) for t in range(0, 91, 6)] + [_p(90, f) for f in range(-90, 91, 5)] + [_p(t, 90) for t in range(90, -1, -6)]
    s.append(f'<path d="{_d(sil)}" fill="url(#{p}luz)"/>')
    # respiradero del vértice
    x, y = _p(0, 0)
    s.append(f'<ellipse cx="{x}" cy="{y + 3}" rx="9" ry="2.2" fill="#5a2a10" opacity=".6"/>')
    return ''.join(s)


def _cordones(delante):
    s = []
    for k in range(NG):
        f = k * 360 / NG
        if (math.cos(math.radians(f)) >= -0.01) != delante:
            continue
        x, y = _p(90, f)
        s.append(f'<path d="M{x:.1f} {y:.1f}L{C[0]} {C[1]}" stroke="#2b2f36" stroke-opacity="{.85 if delante else .5}" stroke-width="1.1"/>')
    return ''.join(s)


def _lata(p):
    s = []
    # cinta, destorcedor y argolla
    s.append(f'<path d="M0 {C[1]}V-7" stroke="#1d2b4f" stroke-width="2.4"/>'
             f'<rect x="-2.6" y="{C[1] - 3}" width="5.2" height="8" rx="2" fill="#c9d1db" stroke="#3a414b" stroke-width="1"/>'
             '<ellipse cx="0" cy="-5" rx="4" ry="3" fill="none" stroke="#9aa3ad" stroke-width="2"/>')
    # antena
    s.append('<path d="M12 -1L20 -30" stroke="#20242a" stroke-width="1.8" stroke-linecap="round"/><circle cx="20.4" cy="-31" r="2.4" fill="#e8483a" stroke="#20242a"/>')
    # cuerpo de aluminio cepillado
    s.append(f'<g clip-path="url(#{p}cuerpo)">'
             f'<rect x="{-WL / 2}" y="-2" width="{WL}" height="{HL + 8}" fill="url(#{p}alu)" filter="url(#{p}cep)"/>')
    # etiqueta que gira (dos copias seguidas para el bucle)
    et = []
    for i in range(4):
        x0 = -WL / 2 + i * 60
        et.append(f'<rect x="{x0}" y="22" width="60" height="26" fill="#1f4fa8"/>'
                  f'<rect x="{x0}" y="22" width="60" height="2.5" fill="#ff7b29"/><rect x="{x0}" y="45.5" width="60" height="2.5" fill="#ff7b29"/>'
                  f'<text x="{x0 + 30}" y="34" text-anchor="middle" font-family="Arial,sans-serif" font-weight="800" font-size="7.5" fill="#fff">CanSat</text>'
                  f'<text x="{x0 + 30}" y="43" text-anchor="middle" font-family="Arial,sans-serif" font-weight="700" font-size="6" fill="#ffd34d">EXPLORER</text>'
                  + ''.join(f'<rect x="{x0 + 10 + j * 9}" y="56" width="5" height="12" rx="2.5" fill="#2a2f36" stroke="#7b848e" stroke-width=".6"/>' for j in range(5)))
    s.append('<g>' + ''.join(et) + '<animateTransform attributeName="transform" type="translate" from="0 0" to="-120 0" dur="16s" repeatCount="indefinite"/></g>')
    # sombreado cilíndrico por encima de todo
    s.append(f'<rect x="{-WL / 2}" y="-2" width="{WL}" height="{HL + 8}" fill="url(#{p}cil)"/></g>')
    # canto inferior y tapa
    s.append(f'<path d="M{-WL / 2} {HL}A{WL / 2} 5 0 0 0 {WL / 2} {HL}" fill="none" stroke="#3a414b" stroke-width="1.2"/>'
             f'<path d="M{-WL / 2} {HL - 4}A{WL / 2} 5 0 0 0 {WL / 2} {HL - 4}" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="1"/>'
             f'<path d="M{-WL / 2 - 1} 0V5A{WL / 2 + 1} 5 0 0 0 {WL / 2 + 1} 5V0z" fill="url(#{p}tapa)"/>'
             f'<ellipse cx="0" cy="0" rx="{WL / 2 + 1}" ry="5" fill="#3a3f47" stroke="#16181c" stroke-width="1"/>'
             f'<ellipse cx="-3" cy="-.6" rx="{WL / 2 - 6}" ry="3" fill="#565c66"/>')
    s.append(f'<path d="M{-WL / 2} 0V{HL}A{WL / 2} 5 0 0 0 {WL / 2} {HL}V0" fill="none" stroke="#1d2229" stroke-width="1.4"/>')
    return ''.join(s)


def cansat(p, abre=False, oscila=True):
    """Devuelve el grupo completo. abre=True añade la clase cv-abre (para la animación de apertura)."""
    respira = ('<animateTransform attributeName="transform" type="scale" values="1 1;1.035 .975;1 1" dur="1.8s" '
               'repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/>')
    vela = (f'<g class="{"cv-abre" if abre else ""}"><g transform="translate({C[0]} {C[1]})"><g>{respira}'
            f'<g transform="translate({-C[0]} {-C[1]})">{_cordones(False)}{_cupula(p)}{_cupula_frente(p)}{_cordones(True)}</g></g></g></g>')
    lata = _lata(p)
    if oscila:
        lata = (f'<g>{lata}<animateTransform attributeName="transform" type="rotate" values="4 0 {C[1]};-4 0 {C[1]};4 0 {C[1]}" '
                f'dur="4.6s" begin="-1.1s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/></g>')
        return (f'<g>{vela}{lata}<animateTransform attributeName="transform" type="rotate" values="-5 0 -300;5 0 -300;-5 0 -300" '
                'dur="4.6s" repeatCount="indefinite" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1"/></g>')
    return f'<g>{vela}{lata}</g>'


if __name__ == '__main__':
    import sys
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-160 -290 320 400" style="background:#8cc4f5"><defs>{defs("t")}</defs>'
           f'{cansat("t")}</svg>')
    open(sys.argv[1], 'w', encoding='utf-8').write(svg)
