"""Mini motor para dibujar bloques de MicroBlocks en HTML/CSS.

Uso:
    guion(hat('ctl', 'al empezar'), cmd('led', 'anima el texto', s('Hola')), ...)
    c_blk('ctl', 'por siempre', [cmd(...), ...])
"""
from html import escape

from idioma import EN

# En inglés, los textos de los bloques dibujados en HTML se cambian por los de MicroBlocks en inglés
_EN = {
    'anima el texto': 'scroll text', 'ms energía mW': 'ms energy mW', 'ms tocando?': 'ms touching ?', 'al empezar': 'when started', 'por siempre': 'forever', 'ms temperatura ºC': 'ms temperature ºC',
    'ms luz': 'ms light', 'milisegundos': 'millisecs', 'espera': 'wait', 'cuando se pulse el botón A': 'when button A pressed',
    'cuando se pulse el botón B': 'when button B pressed', 'cuando se pulse el botón': 'when button', 'añade al gráfico': 'graph',
    'toca la nota': 'play note', 'en la octava': 'octave', 'durante': 'for', 'temperatura (ºC) del DHT22 en pin 1': 'temperature (Celsius) DHT22 pin 1',
    'temperatura (ºC) del DHT22 en pin': 'temperature (Celsius) DHT22 pin', 'humedad del DHT22 en pin': 'humidity DHT22 pin',
    'presión del bmx280': 'bmx280 pressure', 'ms humedad %': 'ms humidity %', 'ms aceleración z m/s²': 'ms accel z m/s2', 'ms aceleración': 'ms accel', 'm/s²': 'm/s2',
    'espera hasta que': 'wait until', 'bmx280 establecer altitud de referencia 0 metros': 'bmx280 set base altitude 0 meters',
    'bmx280 establecer altitud de referencia': 'bmx280 set base altitude', 'metros': 'meters',
    'bmx280 altitud (cm)': 'bmx280 altitude (cm)', 'bmp280 conectado': 'bmp280 connected', 'último texto recibido por wifi': 'wifi last string',
    'último número recibido por wifi': 'wifi last number', 'veces': '', 'valor absoluto de': 'abs', 'une': 'join',
    'toca la nota … en la octava … durante … ms': 'play note … octave … for … ms', 'toca la nota do en la octava 0 durante 100 ms': 'play note C octave 0 for 100 ms',
    'temperatura del bmx280': 'bmx280 temperature', 'si … si no': 'if … else', 'si no': 'else', 'si': 'if', 'repite 10 veces': 'repeat 10',
    'repite': 'repeat', 'pantalla': 'display', 'muestra carácter': 'display character', 'ms sonido': 'ms sound', 'ms limpia la pantalla': 'ms clear display',
    'ms enciende x': 'ms plot x', 'humedad del DHT22 en pin 1': 'humidity DHT22 pin 1', 'espera 900 milisegundos': 'wait 900 millisecs',
    'envía par … = … por wifi': 'wifi send pair … = …', 'envía par T = … por wifi': 'wifi send pair T = …', 'envía par A = … por wifi': 'wifi send pair A = …',
    'envía par': 'wifi send pair', 'por wifi': '', 'en': 'by', 'el valor': 'to', 'di': 'say', 'cuando …': 'when …', 'cuando': 'when', 'cronómetro': 'timer',
    'con': 'color', 'botón A': 'button A', 'botón': 'button', 'borra archivo vuelo.csv': 'delete file vuelo.csv', 'aumenta cuenta en -1': 'change count by -1',
    'aumenta': 'change', 'asigna a cuenta el valor 9': 'set count to 9', 'asigna a': 'set', 'al recibir …': 'when … received', 'al recibir': 'when received',
    'bloques': 'blocks', 'do': 'C', 're': 'D', 'mi': 'E', 'fa': 'F', 'sol': 'G', 'la': 'A', 'resta': 'minus', 'ms': 'ms',
    'reinicia el cronómetro': 'reset timer', 'no': 'not', 'o': 'or', 'pausa': 'pause', 'muestra': 'display', 'borra la pantalla': 'clear display',
    'escribe la línea': 'append line', 'en el archivo': 'to file', 'abre el archivo': 'open file', 'cierra el archivo': 'close file',
}

_LIB = {'Pantalla LED': 'LED Display', 'Tonos': 'Tone', 'Archivos': 'Files', 'Temperatura y humedad (DHT11, DHT22)': 'Temperature Humidity (DHT11, DHT22)'}


def _tx(texto):
    return _EN.get(texto, texto) if EN else texto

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
if EN:
    NOMBRE_CAT.update({'out': 'Output', 'in': 'Input', 'pin': 'Pins', 'op': 'Operators', 'dat': 'Data',
                       'led': 'LED Display', 'sen': 'Sensors', 'fil': 'Files', 'snd': 'Tone'})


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
    return Input(f'<span class="mb-menu">{escape(_tx(str(v)) if str(v) in ("do", "re", "mi", "fa", "sol", "la") else str(v))} ▾</span>')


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
        elif _tx(str(p)):
            out.append(f'<span class="mb-t">{escape(_tx(str(p)))}</span>')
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
            '<span class="mb-ico">▤</span><span class="mb-fill"></span>'
            + ('<span class="mb-usb" title="Board connected"></span><span class="mb-stop" title="Stop"></span><span class="mb-go" title="Start"></span></div>' if EN else
               '<span class="mb-usb" title="Placa conectada"></span><span class="mb-stop" title="Parar"></span><span class="mb-go" title="Empezar"></span></div>')
            + 
            f'<div class="mb-body"><div class="mb-side">{cats}</div><div class="mb-prog">{cuerpo}</div></div></div>')
    if libs:
        html += (('<p class="ext"><b>Libraries:</b> ' if EN else '<p class="ext"><b>Bibliotecas:</b> ') + ', '.join(f'<span class="lib">{escape(_LIB.get(l, l) if EN else l)}</span>' for l in libs)
                 + ('. Add them with the <b>+</b> button in the palette.</p>' if EN else '. Añádelas con el botón <b>+</b> de la paleta.</p>'))
    return html


def chip(cat, text):
    """Bloque pequeño dentro de un párrafo."""
    return f'<span class="bq" style="--c:{COL[cat]}" title="MicroBlocks · {NOMBRE_CAT[cat]}">{escape(_tx(text))}</span>'
