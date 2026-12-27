"""Mini motor para dibujar bloques de MicroBlocks en HTML/CSS.

Uso:
    guion(hat('ctl', 'al empezar'), cmd('led', 'anima el texto', s('Hola')), ...)
    c_blk('ctl', 'por siempre', [cmd(...), ...])
"""
from html import escape

# Colores aproximados de las categorías de MicroBlocks
COL = {
    'ctl': '#D18C25',   # Control
    'out': '#3A73C9',   # Salida
    'in':  '#B9479A',   # Entrada
    'pin': '#7A57B8',   # Pines
    'op':  '#4E9E3A',   # Operadores
    'var': '#D3732A',   # Variables
    'dat': '#C8443F',   # Datos / listas
    'led': '#4852BF',   # Pantalla LED
    'ms':  '#2E8C83',   # Biblioteca micro:STEAMakers
    'sen': '#1F8FB0',   # Bibliotecas de sensores (DHT22, BMP280)
    'wifi': '#C2512E',  # WiFi y WiFi Radio
    'fil': '#6F7A86',   # Archivos
    'snd': '#8B5DC8',   # Tonos
}

NOMBRE_CAT = {
    'ctl': 'Control', 'out': 'Salida', 'in': 'Entrada', 'pin': 'Pines',
    'op': 'Operadores', 'var': 'Variables', 'dat': 'Datos', 'led': 'Pantalla LED',
    'ms': 'micro:STEAMakers', 'sen': 'Sensores', 'wifi': 'WiFi Radio',
    'fil': 'Archivos', 'snd': 'Tonos',
}


class Input:
    def __init__(self, html):
        self.html = html


def n(v):
    """Hueco numérico."""
    return Input(f'<span class="mb-num">{escape(str(v))}</span>')


def s(v):
    """Hueco de texto."""
    return Input(f'<span class="mb-str">{escape(str(v))}</span>')


def m(v):
    """Menú desplegable."""
    return Input(f'<span class="mb-menu">{escape(str(v))} ▾</span>')


def col(color):
    """Muestra de color (como el selector de color de MicroBlocks)."""
    return Input(f'<span class="mb-col" style="background:{color}"></span>')


def grid(dibujo):
    """Pantalla 5x5: cadena de 25 caracteres, '#' = encendido."""
    celdas = ''.join('<i class="on"></i>' if ch == '#' else '<i></i>' for ch in dibujo.replace(' ', '')[:25])
    return Input(f'<span class="mb-grid">{celdas}</span>')


def v(name):
    """Variable (reportero naranja)."""
    return rep('var', name)


def rep(cat, *parts, hexa=False):
    """Reportero redondo (o hexagonal si es booleano)."""
    cls = 'mb-rep mb-hex' if hexa else 'mb-rep'
    return Input(f'<span class="{cls}" style="--c:{COL[cat]}">{_parts(parts)}</span>')


def bool_(cat, *parts):
    return rep(cat, *parts, hexa=True)


def _parts(parts):
    out = []
    for p in parts:
        if isinstance(p, Input):
            out.append(p.html)
        else:
            out.append(f'<span class="mb-t">{escape(str(p))}</span>')
    return ''.join(out)


class Block:
    def __init__(self, html):
        self.html = html


def hat(cat, *parts, body=None):
    inner = _body(body) if body is not None else ''
    return Block(f'<div class="mb-blk mb-hat" style="--c:{COL[cat]}">'
                 f'<div class="mb-line">{_parts(parts)}</div></div>' + inner)


def cmd(cat, *parts):
    return Block(f'<div class="mb-blk" style="--c:{COL[cat]}"><div class="mb-line">{_parts(parts)}</div></div>')


def c_blk(cat, *segments):
    """Bloque en forma de C. segments alterna cabecera y cuerpo:
    c_blk('ctl', ['si', cond], [cuerpo...], ['si no'], [cuerpo...])"""
    html = [f'<div class="mb-blk mb-c" style="--c:{COL[cat]}">']
    for i in range(0, len(segments), 2):
        head = segments[i]
        body = segments[i + 1] if i + 1 < len(segments) else []
        if not isinstance(head, (list, tuple)):
            head = [head]
        html.append(f'<div class="mb-line">{_parts(head)}</div>')
        html.append('<div class="mb-in">' + ''.join(b.html for b in body) + '</div>')
    html.append('<div class="mb-end"></div></div>')
    return Block(''.join(html))


def _body(blocks):
    return ''.join(b.html for b in blocks)


def guion(*blocks):
    return '<div class="mb-script">' + ''.join(b.html for b in blocks) + '</div>'


def _cats_usadas(html):
    import re
    usadas = []
    for c in re.findall(r'--c:(#[0-9A-Fa-f]{6})', html):
        if c not in usadas:
            usadas.append(c)
    inv = {v: k for k, v in COL.items()}
    return [inv[c] for c in usadas if c in inv]


def programa(*guiones, libs=None):
    """Varios guiones en paralelo dentro de una ventana con el aspecto de MicroBlocks."""
    cuerpo = ''.join(guiones)
    cats = ''.join(f'<span class="mb-cat" style="--c:{COL[c]}">{NOMBRE_CAT[c]}</span>' for c in _cats_usadas(cuerpo))
    html = ('<div class="mb-win"><div class="mb-bar"><span class="mb-logo"></span><span class="mb-ico">⚙</span><span class="mb-ico">🌐</span>'
            '<span class="mb-ico">▤</span><span class="mb-fill"></span><span class="mb-usb" title="Placa conectada"></span>'
            '<span class="mb-stop" title="Parar"></span><span class="mb-go" title="Empezar"></span></div>'
            f'<div class="mb-body"><div class="mb-side">{cats}</div><div class="mb-prog">{cuerpo}</div></div></div>')
    if libs:
        html += ('<p class="ext"><b>Bibliotecas:</b> ' + ', '.join(f'<span class="lib">{escape(l)}</span>' for l in libs)
                 + '. Añádelas con el botón <b>+</b> de la paleta.</p>')
    return html


def chip(cat, text):
    """Bloque pequeño dentro de un párrafo."""
    return f'<span class="bq" style="--c:{COL[cat]}" title="MicroBlocks · {NOMBRE_CAT[cat]}">{escape(text)}</span>'
