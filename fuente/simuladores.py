"""Simuladores de los primeros retos: la placa dibujada + los valores de los bloques que se pueden cambiar.
El comportamiento está en estatico/js/simulador.js; aquí solo el HTML de cada uno."""
from html import escape
from ilustraciones import placa_sim

SONIDO = '<label class="sim-chk"><input type="checkbox" class="sim-sonido" checked> sonido</label>'


def _rango(nombre, etiqueta, mn, mx, v, unidad=''):
    return (f'<label class="sim-rango">{etiqueta} <input type="range" id="sim-{nombre}" name="{nombre}" min="{mn}" max="{mx}" value="{v}"> '
            f'<span class="sim-val"><output for="sim-{nombre}">{v}</output>{unidad}</span></label>')


def _campo(nombre, etiqueta, v, ancho=6):
    return f'<label class="sim-campo">{etiqueta} <input name="{nombre}" value="{escape(str(v))}" size="{ancho}"></label>'


def _sim(reto, intro, controles, grafica=None, extra_botones=''):
    graf = ''
    if grafica:
        mn, mx, leyenda = grafica
        graf = (f'<div class="sim-ventana"><div class="sim-barra">Gráfico</div>'
                f'<canvas class="sim-graf" data-min="{mn}" data-max="{mx}" aria-label="Gráfica"></canvas>'
                f'<div class="sim-leyenda">{leyenda}</div></div>')
    return f'''<section class="sim" data-reto="{reto}" tabindex="-1">
<h2>▶ Pruébalo sin placa</h2>
<p class="sim-intro">{intro}</p>
<div class="sim-cuerpo">
 <div class="sim-izq">{placa_sim()}</div>
 <div class="sim-der">
  <div class="sim-ctrl">{controles}</div>
  {graf}
  <div class="sim-botones"><button type="button" class="sim-run">▶ Ejecutar</button><button type="button" class="sim-stop">■ Parar</button>{extra_botones}{SONIDO}</div>
  <p class="sim-estado" role="status">Pulsa <b>▶ Ejecutar</b> para encender la placa.</p>
 </div>
</div>
<p class="sim-nota">Es una simulación para ensayar: la placa de verdad y MicroBlocks son los que mandan.</p>
</section>'''


SIMS = {
    'hola-espacio': _sim('hola-espacio',
        'Escribe el texto del bloque <b>anima el texto</b> y ejecuta. ¿Caben las letras en la pantalla?',
        _campo('texto', 'anima el texto', 'CAN-1 LISTO', 16)),
    'cuenta-atras': _sim('cuenta-atras',
        'Cambia los números de los bloques y mira qué pasa. ¿Qué número tienes que poner en <b>repite</b> si empiezas en 5?',
        _campo('desde', 'asigna a cuenta el valor', 9, 3) + _campo('veces', 'repite … veces', 10, 3) + _campo('espera', 'espera (milisegundos)', 900, 5) +
        _campo('final', 'mensaje final', 'DESPEGUE', 10)),
    'botones-de-mando': _sim('botones-de-mando',
        'Ejecuta y pulsa los botones <b>A</b> y <b>B</b> de la placa (o las teclas A y B). Toca las casillas para cambiar los dibujos: '
        'el número es el que guarda el bloque de la pantalla.',
        '<div class="sim-editores">'
        '<div><b>Botón A</b><div class="sim-editor" data-b="A" data-mask="4347332"></div><code class="sim-codigo" data-b="A">4347332</code></div>'
        '<div><b>Botón B</b><div class="sim-editor" data-b="B" data-mask="32520320"></div><code class="sim-codigo" data-b="B">32520320</code></div>'
        '</div>'),
    'termometro': _sim('termometro',
        'Mueve el control para cambiar la temperatura del aula o pulsa <b>Soplar</b>: tu aliento está más caliente que el aire.',
        _rango('temp', 'Temperatura del aire', 0, 40, 21, ' ºC'),
        extra_botones='<button type="button" class="sim-soplar">💨 Soplar</button>'),
    'grafica-en-directo': _sim('grafica-en-directo',
        'La ventana <b>Gráfico</b> de MicroBlocks dibuja una línea por cada valor. Pulsa <b>Soplar</b>: ¿qué sube más rápido, la temperatura o la humedad?',
        _rango('temp', 'Temperatura', 0, 40, 21, ' ºC') + _rango('hum', 'Humedad', 0, 100, 50, ' %'),
        grafica=(0, 100, '<span style="color:#1f77d0">━ temperatura</span> <span style="color:#e8483a">━ humedad</span>'),
        extra_botones='<button type="button" class="sim-soplar">💨 Soplar</button>'),
    'sensor-de-luz': _sim('sensor-de-luz',
        'Mueve la luz y cambia el número del bloque <b>si luz &lt; …</b>. ¿Con qué número la luna sale solo al tapar el sensor?',
        _rango('luz', 'Luz que llega al sensor', 0, 100, 60) + _campo('umbral', 'si luz &lt;', 20, 3)),
    'detector-de-caida': _sim('detector-de-caida',
        'Pulsa <b>Soltar la placa</b> y mira la gráfica de la aceleración: ¿qué pasa mientras cae? ¿Y al llegar al suelo? '
        'Cambia el número del bloque <b>si |aceleración z| &gt; …</b>.',
        _rango('altura', 'Altura de la caída (m)', 1, 10, 1) + _campo('umbral', 'si |aceleración z| &gt;', 25, 3),
        grafica=(-10, 60, '<span style="color:#1f77d0">━ aceleración z</span>'),
        extra_botones='<button type="button" class="sim-soltar">⬇ Soltar la placa</button>'),
}
SCRIPT = '<script src="../js/simulador.js?v=1" defer></script>'
