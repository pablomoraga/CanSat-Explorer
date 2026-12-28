"""Simuladores de los primeros retos: la placa dibujada + los valores de los bloques que se pueden cambiar.
El comportamiento está en estatico/js/simulador.js; aquí solo el HTML de cada uno."""
from html import escape
from ilustraciones import placa_sim
from idioma import t

SONIDO = '<label class="sim-chk"><input type="checkbox" class="sim-sonido" checked> ' + t('sonido', 'sound') + '</label>'


def _rango(nombre, etiqueta, mn, mx, v, unidad=''):
    return (f'<label class="sim-rango">{etiqueta} <input type="range" id="sim-{nombre}" name="{nombre}" min="{mn}" max="{mx}" value="{v}"> '
            f'<span class="sim-val"><output for="sim-{nombre}">{v}</output>{unidad}</span></label>')


def _campo(nombre, etiqueta, v, ancho=6):
    return f'<label class="sim-campo">{etiqueta} <input name="{nombre}" value="{escape(str(v))}" size="{ancho}"></label>'


def _sim(reto, intro, controles, grafica=None, extra_botones=''):
    graf = ''
    if grafica:
        mn, mx, leyenda = grafica
        graf = (f'<div class="sim-ventana"><div class="sim-barra">{t("Gráfico", "Graph")}</div>'
                f'<canvas class="sim-graf" data-min="{mn}" data-max="{mx}" aria-label="{t("Gráfica", "Graph")}"></canvas>'
                f'<div class="sim-leyenda">{leyenda}</div></div>')
    return f'''<section class="sim" data-reto="{reto}" tabindex="-1">
<h2>▶ {t("Pruébalo sin placa", "Try it without a board")}</h2>
<p class="sim-intro">{intro}</p>
<div class="sim-cuerpo">
 <div class="sim-izq">{placa_sim()}</div>
 <div class="sim-der">
  <div class="sim-ctrl">{controles}</div>
  {graf}
  <div class="sim-botones"><button type="button" class="sim-run">▶ {t("Ejecutar", "Run")}</button><button type="button" class="sim-stop">■ {t("Parar", "Stop")}</button>{extra_botones}{SONIDO}</div>
  <p class="sim-estado" role="status">{t("Pulsa <b>▶ Ejecutar</b> para encender la placa.", "Press <b>▶ Run</b> to switch the board on.")}</p>
 </div>
</div>
<p class="sim-nota">{t("Es una simulación para ensayar: la placa de verdad y MicroBlocks son los que mandan.", "This is a simulation for practice: the real board and MicroBlocks always have the last word.")}</p>
</section>'''


SIMS = {
    'hola-espacio': _sim('hola-espacio',
        t('Escribe el texto del bloque <b>anima el texto</b> y ejecuta. ¿Caben las letras en la pantalla?',
          'Type the text for the <b>scroll text</b> block and run it. Do the letters fit on the display?'),
        _campo('texto', t('anima el texto', 'scroll text'), t('CAN-1 LISTO', 'CAN-1 READY'), 16)),
    'cuenta-atras': _sim('cuenta-atras',
        t('Cambia los números de los bloques y mira qué pasa. ¿Qué número tienes que poner en <b>repite</b> si empiezas en 5?',
          'Change the numbers in the blocks and see what happens. What number must go in <b>repeat</b> if you start at 5?'),
        _campo('desde', t('asigna a cuenta el valor', 'set count to'), 9, 3) + _campo('veces', t('repite … veces', 'repeat … times'), 10, 3) +
        _campo('espera', t('espera (milisegundos)', 'wait (milliseconds)'), 900, 5) +
        _campo('final', t('mensaje final', 'final message'), t('DESPEGUE', 'LIFTOFF'), 10)),
    'botones-de-mando': _sim('botones-de-mando',
        t('Ejecuta y pulsa los botones <b>A</b> y <b>B</b> de la placa (o las teclas A y B). Toca las casillas para cambiar los dibujos: '
          'el número es el que guarda el bloque de la pantalla.',
          'Run it and press buttons <b>A</b> and <b>B</b> on the board (or the A and B keys). Tap the squares to change the pictures: '
          'the number is what the display block stores.'),
        '<div class="sim-editores">'
        f'<div><b>{t("Botón", "Button")} A</b><div class="sim-editor" data-b="A" data-mask="4347332"></div><code class="sim-codigo" data-b="A">4347332</code></div>'
        f'<div><b>{t("Botón", "Button")} B</b><div class="sim-editor" data-b="B" data-mask="32520320"></div><code class="sim-codigo" data-b="B">32520320</code></div>'
        '</div>'),
    'termometro': _sim('termometro',
        t('Mueve el control para cambiar la temperatura del aula o pulsa <b>Soplar</b>: tu aliento está más caliente que el aire.',
          'Move the slider to change the classroom temperature or press <b>Blow</b>: your breath is warmer than the air.'),
        _rango('temp', t('Temperatura del aire', 'Air temperature'), 0, 40, 21, ' ºC'),
        extra_botones=f'<button type="button" class="sim-soplar">💨 {t("Soplar", "Blow")}</button>'),
    'grafica-en-directo': _sim('grafica-en-directo',
        t('La ventana <b>Gráfico</b> de MicroBlocks dibuja una línea por cada valor. Pulsa <b>Soplar</b>: ¿qué sube más rápido, la temperatura o la humedad?',
          'The MicroBlocks <b>Graph</b> window draws one line for each value. Press <b>Blow</b>: which rises faster, temperature or humidity?'),
        _rango('temp', t('Temperatura', 'Temperature'), 0, 40, 21, ' ºC') + _rango('hum', t('Humedad', 'Humidity'), 0, 100, 50, ' %'),
        grafica=(0, 100, f'<span style="color:#1f77d0">━ {t("temperatura", "temperature")}</span> <span style="color:#e8483a">━ {t("humedad", "humidity")}</span>'),
        extra_botones=f'<button type="button" class="sim-soplar">💨 {t("Soplar", "Blow")}</button>'),
    'sensor-de-luz': _sim('sensor-de-luz',
        t('Mueve la luz y cambia el número del bloque <b>si luz &lt; …</b>. ¿Con qué número la luna sale solo al tapar el sensor?',
          'Move the light and change the number in the <b>if light &lt; …</b> block. Which number makes the moon appear only when you cover the sensor?'),
        _rango('luz', t('Luz que llega al sensor', 'Light reaching the sensor'), 0, 100, 60) + _campo('umbral', t('si luz &lt;', 'if light &lt;'), 20, 3)),
    'detector-de-caida': _sim('detector-de-caida',
        t('Pulsa <b>Soltar la placa</b> y mira la gráfica de la aceleración: ¿qué pasa mientras cae? ¿Y al llegar al suelo? '
          'Cambia el número del bloque <b>si |aceleración z| &gt; …</b>.',
          'Press <b>Drop the board</b> and watch the acceleration graph: what happens while it falls? And when it hits the ground? '
          'Change the number in the <b>if |acceleration z| &gt; …</b> block.'),
        _rango('altura', t('Altura de la caída (m)', 'Drop height (m)'), 1, 10, 1) + _campo('umbral', t('si |aceleración z| &gt;', 'if |acceleration z| &gt;'), 25, 3),
        grafica=(-10, 60, f'<span style="color:#1f77d0">━ {t("aceleración z", "acceleration z")}</span>'),
        extra_botones=f'<button type="button" class="sim-soltar">⬇ {t("Soltar la placa", "Drop the board")}</button>'),
}
SCRIPT = '<script src="../js/simulador.js?v=1" defer></script>'
