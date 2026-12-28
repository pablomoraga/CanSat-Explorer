"""Miniaturas (64×64) de cada componente y material, e ilustraciones del objetivo de los retos."""
import re

from idioma import t as tt

K = 'stroke="#0b1a3a" stroke-width="2"'


def _svg(cuerpo, vb='0 0 64 64', aria=''):
    return f'<svg viewBox="{vb}" role="img" aria-label="{aria}">{cuerpo}</svg>'


def _matriz(on, x=20, y=14, paso=5, r=1.7, color='#ff4d3d'):
    s = []
    for f in range(5):
        for c in range(5):
            encendido = (f, c) in on
            s.append(f'<circle cx="{x + c * paso}" cy="{y + f * paso}" r="{r}" fill="{color if encendido else "#e6e9ee"}"/>')
    return ''.join(s)


CORAZON = {(0, 1), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 2)}

M = {
    'placa': (tt('Placa ESP32 micro:STEAMakers', 'ESP32 micro:STEAMakers board'),
              f'<rect x="6" y="6" width="52" height="46" rx="6" fill="#1b1d21" {K}/>'
              f'<rect x="18" y="12" width="28" height="28" rx="2" fill="#0d0e10"/>'
              + _matriz(CORAZON, color='#ff3b30') +
              f'<circle cx="11" cy="28" r="3.2" fill="#222" stroke="#bbb"/><circle cx="53" cy="28" r="3.2" fill="#222" stroke="#bbb"/>'
              f'<text x="11" y="22" font-size="5" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">A</text>'
              f'<text x="53" y="22" font-size="5" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">B</text>'
              f'<rect x="6" y="46" width="52" height="12" rx="2" fill="#1b1d21" {K}/>'
              + ''.join(f'<rect x="{9 + i * 9.4}" y="48" width="7" height="9" rx="1.5" fill="#e8c24a" stroke="#9a7a1a"/>' for i in range(5))),
    'usb': (tt('Cable USB de datos', 'USB data cable'),
            f'<path d="M10 50C20 60 40 20 54 30" fill="none" stroke="#0b1a3a" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M10 50C20 60 40 20 54 30" fill="none" stroke="#3c4452" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="2" y="40" width="14" height="10" rx="2" fill="#2a2f38" {K} transform="rotate(-35 9 45)"/>'
            f'<rect x="50" y="24" width="12" height="9" rx="2" fill="#cfd6df" {K}/><rect x="58" y="26" width="5" height="5" fill="#8d96a3"/>'),
    'shield': ('Keyestudio Sensor Shield V2',
               f'<rect x="4" y="6" width="56" height="52" rx="5" fill="#1d1f23" {K}/>'
               f'<rect x="18" y="10" width="28" height="9" rx="2" fill="#0a0a0a" stroke="#555"/>'
               + ''.join(f'<rect x="{8 + c * 5}" y="{24 + r * 5}" width="4" height="4" fill="{col}"/>'
                         for r in range(6) for c, col in enumerate(('#111', '#d83a2e', '#f4c430')))
               + ''.join(f'<rect x="{41 + c * 5}" y="{24 + r * 5}" width="4" height="4" fill="{col}"/>'
                         for r in range(6) for c, col in enumerate(('#f4c430', '#d83a2e', '#111')))
               + '<rect x="27" y="28" width="10" height="6" rx="1" fill="#2fae4f"/><rect x="27" y="40" width="10" height="6" rx="1" fill="#2fae4f"/>'),
    'dht22': (tt('Sensor DHT22', 'DHT22 sensor'),
              f'<rect x="12" y="4" width="40" height="44" rx="4" fill="#f4f4f0" {K}/>'
              + ''.join(f'<rect x="{17 + c * 7}" y="{9 + r * 7}" width="4.5" height="4.5" rx="1" fill="#c9ccd1"/>' for r in range(5) for c in range(5))
              + f'<rect x="8" y="46" width="48" height="10" rx="2" fill="#1f63c6" {K}/>'
              + ''.join(f'<rect x="{19 + i * 12}" y="55" width="3" height="8" fill="#d9a72b"/>' for i in range(3))),
    'bmp280': (tt('Módulo BMP280', 'BMP280 module'),
               f'<rect x="8" y="12" width="48" height="36" rx="3" fill="#6a2fb0" {K}/>'
               f'<rect x="26" y="22" width="12" height="12" rx="1" fill="#c9cdd3" stroke="#6b7280"/><circle cx="35" cy="25" r="1.3" fill="#333"/>'
               + ''.join(f'<circle cx="{14 + i * 7.2}" cy="43" r="2.2" fill="#e8c24a" stroke="#9a7a1a"/>' for i in range(6))
               + '<circle cx="14" cy="18" r="3" fill="none" stroke="#e8c24a" stroke-width="1.5"/><circle cx="50" cy="18" r="3" fill="none" stroke="#e8c24a" stroke-width="1.5"/>'),
    'gps': (tt('Módulo GPS', 'GPS module'),
            f'<rect x="6" y="6" width="52" height="50" rx="4" fill="#1f63c6" {K}/>'
            '<rect x="16" y="11" width="32" height="26" rx="2" fill="#d8b77c" stroke="#8a6a35"/><rect x="21" y="16" width="22" height="16" rx="1" fill="#e9d2a2"/>'
            '<rect x="18" y="40" width="18" height="12" rx="1" fill="#c4ccd6" stroke="#6b7583"/><circle cx="47" cy="45" r="4" fill="#d9a93a" stroke="#8a6416"/>'
            + ''.join(f'<rect x="{12 + i * 9}" y="55" width="3" height="8" fill="#d9a72b"/>' for i in range(5))),
    'microsd': (tt('Tarjeta microSD', 'microSD card'),
                f'<path d="M16 6h26l8 8v42a3 3 0 0 1-3 3H17a3 3 0 0 1-3-3V30l2-2V18l-2-2V8a2 2 0 0 1 2-2z" fill="#1d2b4f" {K}/>'
                + ''.join(f'<rect x="{19 + i * 4}" y="9" width="2.5" height="8" fill="#d9a93a"/>' for i in range(6))
                + '<text x="32" y="44" font-family="system-ui" font-size="10" font-weight="900" text-anchor="middle" fill="#ffd34d">SD</text>'),
    'lora': (tt('Módulo LoRa', 'LoRa module'),
             f'<rect x="8" y="16" width="48" height="40" rx="3" fill="#1f7a4b" {K}/><rect x="16" y="20" width="30" height="28" rx="2" fill="#c4ccd6" stroke="#6b7583"/>'
             '<path d="M48 18V4" stroke="#2b2f36" stroke-width="2"/>' + ''.join(f'<ellipse cx="48" cy="{6 + i * 3}" rx="3" ry="1" fill="none" stroke="#9aa3ad"/>' for i in range(4))
             + ''.join(f'<rect x="{11 + i * 6}" y="55" width="2.5" height="7" fill="#d9a72b"/>' for i in range(8))),
    'cables': (tt('Cables dupont', 'Dupont wires'),
               ''.join(f'<path d="M8 {14 + i * 12}C26 {4 + i * 12} 38 {28 + i * 12} 56 {14 + i * 12}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
                       f'<rect x="2" y="{10 + i * 12}" width="8" height="8" fill="#111"/><rect x="54" y="{10 + i * 12}" width="8" height="8" fill="#111"/>'
                       for i, c in enumerate(('#d83a2e', '#111', '#f4c430', '#2f7bff')))),
    'bateria': (tt('Batería USB', 'USB battery'),
                f'<rect x="10" y="8" width="44" height="50" rx="10" fill="#2f6fd0" {K}/>'
                f'<rect x="16" y="14" width="8" height="38" rx="4" fill="#fff" opacity=".25"/>'
                f'<path d="M34 22l-6 12h6l-3 10 9-14h-6l3-8z" fill="#ffd34d" stroke="#0b1a3a" stroke-width="1.4"/>'
                f'<rect x="26" y="4" width="12" height="5" rx="1" fill="#cfd6df" {K}/>'),
    'oled': (tt('Pantalla OLED 0,96" I2C', '0.96" I2C OLED display'),
             f'<rect x="6" y="8" width="52" height="48" rx="3" fill="#1f63c6" {K}/>'
             f'<rect x="10" y="16" width="44" height="30" rx="2" fill="#050608"/>'
             f'<text x="32" y="27" font-family="monospace" font-size="7" text-anchor="middle" fill="#7fd6ff">T 21C</text>'
             f'<text x="32" y="38" font-family="monospace" font-size="7" text-anchor="middle" fill="#ffe27a">A 312m</text>'
             + ''.join(f'<circle cx="{20 + i * 8}" cy="12" r="1.8" fill="#e8c24a"/>' for i in range(4))),
    'ordenador': (tt('Ordenador', 'Computer'),
                  f'<rect x="10" y="10" width="44" height="30" rx="3" fill="#263238" {K}/><rect x="13" y="13" width="38" height="24" fill="#ECEFF1"/>'
                  f'<rect x="15" y="16" width="14" height="5" rx="1" fill="#D18C25"/><rect x="17" y="22" width="18" height="5" rx="1" fill="#3A73C9"/><rect x="17" y="28" width="12" height="5" rx="1" fill="#C8443F"/>'
                  f'<path d="M4 46h56l-4 6H8z" fill="#c4ccd6" {K}/>'),
    'microblocks': ('MicroBlocks',
                    f'<rect x="8" y="8" width="48" height="48" rx="10" fill="#263238" {K}/>'
                    '<path d="M16 22h10l2 3h8l2-3h10v10H16z" fill="#D18C25"/><path d="M16 36h10l2 3h8l2-3h10v8H16z" fill="#3A73C9"/>'),
    'lata': (tt('Bote o lata', 'Tub or can'),
             f'<ellipse cx="32" cy="12" rx="16" ry="5" fill="#dfe5ec" {K}/>'
             f'<path d="M16 12v40c0 3 7 6 16 6s16-3 16-6V12" fill="#c9d1db" {K}/>'
             '<path d="M20 14v40" stroke="#fff" stroke-width="3" opacity=".6"/><rect x="16" y="26" width="32" height="14" fill="#ff7b29" opacity=".9"/>'),
    'impresora': (tt('Impresora 3D', '3D printer'),
                  f'<rect x="8" y="8" width="48" height="48" rx="3" fill="#eceff3" {K}/><rect x="12" y="14" width="40" height="36" fill="#cfd6df"/>'
                  f'<rect x="20" y="16" width="16" height="7" fill="#ff7b29" {K}/><path d="M28 23v6" stroke="#0b1a3a" stroke-width="2"/>'
                  '<rect x="22" y="40" width="20" height="8" rx="1" fill="#2f9e55"/><rect x="14" y="48" width="36" height="3" fill="#555"/>'),
    'tela': (tt('Tela ligera (ripstop o bolsa)', 'Light fabric (ripstop or bag)'),
             f'<path d="M6 34C6 16 20 6 32 6s26 10 26 28c-5-4-9-4-13 0-4-4-9-4-13 0-4-4-9-4-13 0-4-4-9-4-13 0z" fill="#ff7b29" {K}/>'
             '<path d="M19 9C15 18 15 26 19 34M45 9c4 9 4 17 0 25M32 6v28" stroke="#fff" stroke-width="3" opacity=".8"/>'
             '<path d="M6 34L30 56M58 34L34 56M19 34l12 22M45 34l-12 22" stroke="#0b1a3a" stroke-width="1.3"/><rect x="28" y="54" width="8" height="6" fill="#2f6fd0"/>'),
    'hilo': (tt('Hilo, aguja y tijeras', 'Thread, needle and scissors'),
             f'<rect x="10" y="12" width="22" height="40" rx="3" fill="#e8483a" {K}/><rect x="8" y="8" width="26" height="6" rx="2" fill="#b98b5a" {K}/><rect x="8" y="50" width="26" height="6" rx="2" fill="#b98b5a" {K}/>'
             '<path d="M12 20h18M12 26h18M12 32h18M12 38h18M12 44h18" stroke="#9c1f14" stroke-width="1"/>'
             '<path d="M40 8l14 48" stroke="#8d96a3" stroke-width="2.5" stroke-linecap="round"/><ellipse cx="41" cy="12" rx="1.3" ry="3" fill="none" stroke="#0b1a3a" transform="rotate(-16 41 12)"/>'),
    'eva': (tt('Goma EVA, velcro y bridas', 'EVA foam, velcro and cable ties'),
            f'<rect x="6" y="10" width="34" height="26" rx="2" fill="#2fae4f" {K}/><rect x="16" y="22" width="34" height="26" rx="2" fill="#ffd34d" {K}/>'
            '<path d="M14 54c10-8 26-8 40-2" stroke="#111" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="50" y="48" width="8" height="8" rx="1" fill="#111"/>'),
    'bascula': (tt('Báscula de cocina', 'Kitchen scale'),
                f'<rect x="6" y="24" width="52" height="30" rx="6" fill="#eceff3" {K}/><rect x="16" y="32" width="32" height="12" rx="2" fill="#0f1a2e"/>'
                '<text x="32" y="42" text-anchor="middle" font-family="monospace" font-size="9" fill="#7fe07f">312g</text><rect x="10" y="18" width="44" height="7" rx="3" fill="#cfd6df" stroke="#0b1a3a" stroke-width="2"/>'),
    'metro': (tt('Cinta métrica', 'Tape measure'),
              f'<circle cx="26" cy="32" r="20" fill="#ffd34d" {K}/><circle cx="26" cy="32" r="7" fill="#0b1a3a"/>'
              '<path d="M44 42h18v8H40z" fill="#fff6b0" stroke="#0b1a3a" stroke-width="1.5"/>' + ''.join(f'<path d="M{46 + i * 3} 42v3" stroke="#0b1a3a"/>' for i in range(6))),
    'crono': (tt('Cronómetro', 'Stopwatch'),
              f'<circle cx="32" cy="36" r="22" fill="#fff" {K}/><rect x="28" y="6" width="8" height="8" rx="2" fill="#0b1a3a"/>'
              '<path d="M32 36V20M32 36l9 6" stroke="#e8483a" stroke-width="3" stroke-linecap="round"/>'),
    'cojin': (tt('Cojín o caja con papel', 'Cushion or box with paper'),
              f'<path d="M6 30c0-10 10-12 26-12s26 2 26 12-10 20-26 20S6 40 6 30z" fill="#7fb6ff" {K}/><circle cx="32" cy="32" r="3" fill="#2f6fd0"/>'),
    'vaso': (tt('Vaso con agua tibia', 'Glass of warm water'),
             f'<path d="M14 10h36l-5 46H19z" fill="#e8f4ff" {K}/><path d="M16 26h32l-4 30H19z" fill="#5aa9ff" opacity=".8"/>'
             '<path d="M26 4c-3 4 3 4 0 8M36 4c-3 4 3 4 0 8" stroke="#8d96a3" stroke-width="2" fill="none"/>'),
    'escalera': (tt('Escalera o mesa', 'Stairs or table'),
                 f'<path d="M14 58L24 6M44 58L34 6" {K} stroke-width="4"/>' + ''.join(f'<path d="M{17 + i * 1.6} {50 - i * 10}h{26 - i * 3.2}" {K} stroke-width="3"/>' for i in range(5))),
}

REGLAS = [
    (r'oled', 'oled'), (r'impresora|3d|printer', 'impresora'), (r'dht22', 'dht22'), (r'bmp280|bme280|bmx280', 'bmp280'),
    (r'shield', 'shield'), (r'bater|power ?bank', 'bateria'), (r'cable usb|cables usb', 'usb'), (r'cables? dupont|dupont wires?|jumper wires?|\d cables|\d wires', 'cables'),
    (r'ordenador|portátil|computer|laptop', 'ordenador'), (r'placa|board', 'placa'), (r'microblocks|biblioteca|librar', 'microblocks'),
    (r'tela|paracaídas|fabric|parachute', 'tela'), (r'hilo|aguja|costura|thread|needle|sewing', 'hilo'), (r'eva|velcro|brida|cable ties?', 'eva'), (r'bote|lata|tubo|\bcan\b|\btub\b|tube', 'lata'),
    (r'báscula|scale', 'bascula'), (r'cinta métrica|metro\b|tape measure', 'metro'), (r'cronómetro|stopwatch', 'crono'), (r'cojín|cushion', 'cojin'),
    (r'vaso|glass', 'vaso'), (r'escalera|mesa|stairs|table', 'escalera'),
]


def clave(texto):
    t = re.sub('<[^>]+>', '', texto).lower()
    for patron, k in REGLAS:
        if re.search(patron, t):
            return k
    return None


def mini(k, extra=''):
    if k not in M:
        return ''
    nombre, cuerpo = M[k]
    return f'<span class="mini{extra}" title="{nombre}">{_svg(cuerpo, aria=nombre)}</span>'


def claves(texto, maximo=3):
    t = re.sub('<[^>]+>', '', texto).lower()
    hall = []
    for patron, k in REGLAS:
        m = re.search(patron, t)
        if m and k not in [x for _, x in hall]:
            hall.append((m.start(), k))
    out = [k for _, k in sorted(hall)]
    if 'bateria' in out and 'usb' in out:
        out.remove('usb')
    return out[:maximo]


def mini_para(texto):
    ks = claves(texto)
    return '<span class="minis">' + ''.join(mini(k) for k in ks) + '</span>' if ks else '<span class="minis"></span>'



# ---------------------------------------------------------------- objetivo de los retos
# Dibujos realistas (los mismos componentes que en las páginas de la placa). Cuando hay sensores,
# la placa va siempre metida en la shield, como dentro del CanSat.
import ilustraciones as IL  # noqa: E402

_C = {(f, 0) for f in range(5)} | {(0, 1), (0, 2), (0, 3), (4, 1), (4, 2), (4, 3)}
_TRES = {(0, 0), (0, 1), (0, 2), (0, 3), (1, 3), (2, 1), (2, 2), (2, 3), (3, 3), (4, 0), (4, 1), (4, 2), (4, 3)}
_FLECHA = {(0, 2), (1, 1), (1, 2), (1, 3), (2, 0), (2, 2), (2, 4), (3, 2), (4, 2)}
_SOL = {(0, 2), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 2)}
_LUNA = {(0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1), (4, 1), (4, 2)}
_TERMO = {(0, 2), (1, 2), (2, 2), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (4, 3)}
_CORAZON = CORAZON

T_ = 'font-family="ui-monospace,monospace" font-weight="800"'
F_ = 'font-family="system-ui,Segoe UI,sans-serif" font-weight="800"'


def _fig(pre, cuerpo, vb, aria):
    return f'<figure class="obj-fig"><svg viewBox="{vb}" role="img" aria-label="{aria}">{IL.defs(pre)}{cuerpo}</svg></figure>'


def _placa(pre, x, y, esc, leds=None, color='#ff3b30'):
    return f'<g transform="translate({x} {y}) scale({esc})">{IL.placa_frontal(pre, conector=True, leds=leds, color=color)}</g>'


def _montaje(pre, x, y, esc, leds=None, color='#ff3b30'):
    return f'<g transform="translate({x} {y + 72 * esc}) scale({esc})">{IL.montaje(pre, leds, color)}</g>'


def _texto(x, y, txt, color='#0b1a3a', tam=20, anc='start', fuente=None):
    return f'<text x="{x}" y="{y}" text-anchor="{anc}" {fuente or F_} font-size="{tam}" fill="{color}">{txt}</text>'


def _flecha(x1, y1, x2, y2, color='#1f63c6'):
    import math
    a = math.atan2(y2 - y1, x2 - x1)
    p1 = (x2 - 12 * math.cos(a - .45), y2 - 12 * math.sin(a - .45))
    p2 = (x2 - 12 * math.cos(a + .45), y2 - 12 * math.sin(a + .45))
    return (f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{color}" stroke-width="4" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}z" fill="{color}"/>')


def _cohete(x, y, esc=1):
    return (f'<g transform="translate({x} {y}) rotate(25) scale({esc})"><path d="M0 -44c18 16 20 44 13 76H-13c-7-32-5-60 13-76z" fill="#eef2f7" stroke="#0b1a3a" stroke-width="3"/>'
            '<circle cy="-4" r="9" fill="#2f7bff" stroke="#0b1a3a" stroke-width="3"/><path d="M-13 18l-12 18 12-4zM13 18l12 18-12-4z" fill="#e8483a" stroke="#0b1a3a" stroke-width="2"/>'
            '<path d="M-9 34l9 26 9-26z" fill="#ffb02e"/></g>')


def _grafica(x, y, w, h, series, etiquetas=()):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="#c8d3e3" stroke-width="2"/>',
         f'<path d="M{x + 30} {y + h - 24}V{y + 16}M{x + 30} {y + h - 24}H{x + w - 14}" stroke="#8d96a3" stroke-width="1.5"/>']
    for d, c in series:
        s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round"/>')
    for tx, ty, txt, c in etiquetas:
        s.append(_texto(tx, ty, txt, c, 15, fuente=T_))
    return ''.join(s)


def _ondas(x, y, sentido=1, color='#1f63c6'):
    return ''.join(f'<path d="M{x + sentido * k * 12} {y - 10 - k * 8}q{sentido * (10 + k * 6)} {10 + k * 8} 0 {20 + k * 16}" fill="none" stroke="{color}" stroke-width="4" stroke-linecap="round" opacity="{1 - k * .25}"/>' for k in range(3))


_dht = lambda pre: IL.dht22(pre)  # noqa: E731
_bmp = lambda pre: IL.bmp280(pre)  # noqa: E731

OBJ = {
    'hola-espacio': _fig('o1', _placa('o1', 10, 6, .36, _C) + _flecha(150, 70, 200, 70) + _texto(210, 82, 'CAN-1', '#1f63c6', 34, fuente=T_)
                         + _texto(212, 108, tt('se desplaza por la pantalla', 'scrolls across the display'), '#4a5a75', 13),
                         '0 0 400 136', tt('La pantalla de la placa muestra el nombre del CanSat', 'The board display shows the CanSat name')),
    'cuenta-atras': _fig('o2', _placa('o2', 10, 6, .36, _TRES, '#ff9b1a') + _texto(150, 82, '3 · 2 · 1 …', '#d3732a', 30, fuente=T_)
                         + _cohete(340, 66, .9),
                         '0 0 400 136', tt('La cuenta atrás aparece en la pantalla y el cohete despega', 'The countdown appears on the display and the rocket lifts off')),
    'botones-de-mando': _fig('o3', _placa('o3', 120, 6, .36, _FLECHA, '#2fd16b')
                             + f'<circle cx="135" cy="17" r="14" fill="none" stroke="#2fd16b" stroke-width="4"/>'
                             + _texto(20, 60, tt('Pulsa A:', 'Press A:'), '#0b1a3a', 17) + _texto(20, 82, tt('flecha', 'arrow'), '#2f9e55', 17)
                             + _texto(260, 60, tt('Pulsa B:', 'Press B:'), '#0b1a3a', 17) + _texto(260, 82, tt('otro dibujo', 'another picture'), '#1f63c6', 17),
                             '0 0 400 136', tt('Al pulsar el botón A aparece una flecha y con el B otro dibujo', 'Button A shows an arrow and button B another picture')),
    'termometro': _fig('o4', _placa('o4', 6, 6, .36, _TERMO, '#ff4d2e')
                       + f'<g transform="translate(150 6) scale(.36)">{IL.placa_trasera("o4")}</g>'
                       + '<circle cx="225" cy="94.5" r="13" fill="none" stroke="#e8483a" stroke-width="3.5"/>'
                       + _flecha(240, 104, 270, 118, '#e8483a')
                       + _texto(276, 52, tt('Por detrás:', 'On the back:'), '#0b1a3a', 15) + _texto(276, 72, tt('sensor de', 'sensor for'), '#0b1a3a', 15)
                       + _texto(276, 92, tt('temperatura', 'temperature'), '#e8483a', 15) + _texto(276, 112, tt('y humedad', 'and humidity'), '#1f63c6', 15),
                       '0 0 400 136', tt('La placa tiene detrás un sensor de temperatura y humedad; la pantalla muestra el valor', 'The board has a temperature and humidity sensor on the back; the display shows the value')),
    'grafica-en-directo': _fig('o5', _grafica(6, 6, 388, 124, [('M40 96C90 92 120 70 160 72s90-34 140-30 60 8 86 4', '#e8483a'),
                                                                 ('M40 50C100 52 140 74 190 72s100 14 196 24', '#2f7bff')],
                                                (('336', '30', 'ºC', '#e8483a'), ('344', '118', '%', '#2f7bff'))),
                               '0 0 400 136', tt('Gráfica en directo de la temperatura y la humedad', 'Live graph of temperature and humidity')),
    'sensor-de-luz': _fig('o6', _placa('o6', 6, 6, .36, _SOL, '#ffc21a') + _placa('o6', 270, 6, .36, _LUNA, '#8fc2ff')
                          + '<circle cx="200" cy="40" r="20" fill="#ffd34d" stroke="#e0a400" stroke-width="3"/>'
                          + ''.join(f'<path d="M{200 + 28 * c} {40 + 28 * s}l{8 * c} {8 * s}" stroke="#e0a400" stroke-width="3" stroke-linecap="round"/>'
                                    for c, s in ((1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, .7), (.7, -.7), (-.7, -.7)))
                          + _texto(200, 104, tt('luz / sombra', 'light / shade'), '#4a5a75', 14, 'middle'),
                          '0 0 400 136', tt('Con luz se dibuja un sol y a oscuras una luna', 'In the light it draws a sun, in the dark a moon')),
    'detector-de-caida': _fig('o7', _grafica(6, 6, 388, 124, [('M40 52h96l8 52 8-52h40l8 52 6-84 8 32h152', '#1f8fb0')],
                                             ((126, 124, tt('caída', 'fall'), '#e8483a'), (186, 28, tt('¡golpe!', 'impact!'), '#e8483a'), (300, 46, '≈ 10 m/s²', '#4a5a75'))),
                              '0 0 400 136', tt('La aceleración baja casi a cero en la caída y da un pico en el golpe', 'Acceleration drops almost to zero while falling and spikes on impact')),
    'sensor-dht22': _fig('o8', _montaje('o8', 160, 6, .3)
                         + f'<g transform="translate(14 14) scale(.5)">{_dht("o8")}</g>'
                         + IL.cable('M32 118C32 150 150 150 175 120', '#e0342b', 3) + IL.cable('M44 118C44 160 165 160 180 120', '#f6b93c', 3)
                         + IL.cable('M56 118C56 140 160 140 170 120', '#2b2d33', 3)
                         + _texto(290, 60, tt('DHT22 en', 'DHT22 on'), '#0b1a3a', 15) + _texto(290, 80, tt('el pin 1', 'pin 1'), '#e8483a', 15)
                         + _texto(290, 100, tt('de la shield', 'of the shield'), '#0b1a3a', 15),
                         '0 0 400 168', tt('El DHT22 se conecta al pin 1 de la shield, con la placa metida en ella', 'The DHT22 connects to pin 1 of the shield, with the board plugged into it')),
    'barometro': _fig('o9', _montaje('o9', 150, 6, .3)
                      + f'<g transform="translate(300 20) scale(.5)">{_bmp("o9")}</g>'
                      + ''.join(IL.cable(f'M{310 + k * 10} 93C{310 + k * 10} 130 {262 + k * 3} 140 {258 + k * 3} 118', c, 3)
                                for k, c in enumerate(('#e0342b', '#2b2d33', '#2f7be0', '#2f9e55')))
                      + '<path d="M10 130h36v-24h36v-24h36v-24" fill="none" stroke="#0b1a3a" stroke-width="3"/>'
                      + _texto(10, 124, '1013 hPa', '#4a5a75', 12, fuente=T_) + _texto(84, 50, '+3 m', '#1f63c6', 14, fuente=T_),
                      '0 0 400 168', tt('El BMP280 va al conector IIC de la shield: al subir, la presión baja', 'The BMP280 goes on the shield IIC header: as it rises, pressure drops')),
    'caja-negra': _fig('o10', _montaje('o10', 10, 6, .3)
                       + _flecha(130, 70, 170, 70, '#0b1a3a')
                       + '<rect x="180" y="12" width="200" height="120" rx="8" fill="#fff" stroke="#c8d3e3" stroke-width="2"/>'
                       + '<path d="M180 12h200v24H180z" fill="#2f9e55"/>' + _texto(194, 30, tt('vuelo.csv', 'vuelo.csv'), '#fff', 14, fuente=T_)
                       + ''.join(_texto(194, 58 + i * 22, l, '#0b1a3a' if i == 0 else '#4a5a75', 14, fuente=T_)
                                 for i, l in enumerate(('t,temp,alt', '0,19,0', '1,19,52', '2,18,96'))),
                       '0 0 400 168', tt('La caja negra guarda las medidas en un archivo CSV dentro de la placa', 'The black box stores the readings in a CSV file inside the board')),
    'mensajes-wifi': _fig('o11', _montaje('o11', 10, 6, .3, _C) + _ondas(130, 70, 1)
                          + _ondas(276, 70, -1) + _placa('o11', 290, 18, .3, _C, '#2f7bff')
                          + _texto(200, 140, 'WiFi', '#1f63c6', 15, 'middle'),
                          '0 0 400 168', tt('El CanSat y la estación de tierra se envían mensajes por WiFi', 'The CanSat and the ground station send each other messages over WiFi')),
}
OBJ['telemetria'] = OBJ['mensajes-wifi']
