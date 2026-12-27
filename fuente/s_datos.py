import math
import random


def datos_ejemplo():
    """Vuelo inventado: un dron sube el CanSat a 15 m, lo suelta y baja en paracaídas."""
    rnd = random.Random(7)
    filas = ['t,temp,hum,alt']
    for t in range(0, 61):
        if t < 10:
            alt = 0
        elif t < 40:
            alt = (t - 10) * 50
        elif t < 44:
            alt = 1500
        elif t < 50:
            alt = max(0, 1500 - (t - 44) * 280)
        else:
            alt = 0
        alt += rnd.randint(-8, 8)
        temp = round(19 - alt / 1500 * 1.5 + rnd.uniform(-0.3, 0.3))
        hum = round(55 + alt / 1500 * 3 + rnd.uniform(-1, 1))
        filas.append(f'{t},{temp},{hum},{alt}')
    return '\n'.join(filas)


PAGINAS = [
    {
        'slug': 'analizador',
        'titulo': 'Analizador de vuelo',
        'desc': 'Pega tus datos CSV y obtén la gráfica, el máximo y el mínimo.',
        'html': f'''
<p>Pega aquí los datos de tu vuelo: el contenido del archivo <code>vuelo.csv</code> de la caja negra o el CSV exportado desde la gráfica de MicroBlocks. La primera columna debe ser el tiempo.</p>
<div class="analiza">
<textarea spellcheck="false" placeholder="t,temp,hum,alt&#10;0,19,55,0&#10;1,19,55,3&#10;…"></textarea>
<p><button type="button" data-accion="dibujar">Dibujar</button> <button type="button" data-accion="ejemplo">Usar datos de ejemplo</button>
<label> Columna: <select aria-label="Columna que se dibuja"></select></label></p>
<canvas aria-label="Gráfica de los datos del vuelo"></canvas>
<div class="res"></div>
<script type="text/plain">{datos_ejemplo()}</script>
</div>
<p class="hint">Los datos de ejemplo son inventados: simulan un dron que sube el CanSat a 15 m, lo suelta y este baja en paracaídas. Los datos no salen de tu ordenador: todo se calcula en el navegador.</p>
<h2>Preguntas para tu equipo</h2>
<ol>
<li>¿A qué altura máxima llegó el CanSat? (Recuerda: la altura está en centímetros).</li>
<li>¿En qué segundo se soltó? ¿Y en cuál aterrizó? ¿Cuántos segundos duró la bajada?</li>
<li>Calcula la velocidad de bajada: altura máxima en metros ÷ segundos de bajada. ¿Bajó a menos de 5 m/s?</li>
<li>¿Cambió la temperatura con la altura? ¿Y la humedad?</li>
<li>¿Hay algún dato raro? ¿Qué pudo pasar?</li>
</ol>
'''
    },
    {
        'slug': 'leer-graficas',
        'titulo': 'Leer una gráfica de vuelo',
        'desc': 'Qué cuenta cada tramo de la línea de altura.',
        'html': '''
<p>Una gráfica de altura cuenta la historia del vuelo. Aprende a leerla por tramos:</p>
<svg viewBox="0 0 620 260" role="img" aria-label="Gráfica de altura con cuatro tramos: en el suelo, subida, arriba esperando y bajada en paracaídas" style="max-width:100%;height:auto;display:block">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<path d="M50 20V220H600" stroke="#141d33" stroke-width="2" fill="none"/>
<text x="10" y="30">alt</text><text x="560" y="244">tiempo</text>
<path d="M50 215H140L330 50H390L450 215H600" fill="none" stroke="#ff5a36" stroke-width="3.5" stroke-linejoin="round"/>
<g font-weight="700"><text x="64" y="200">1 · En el suelo</text><text x="190" y="110">2 · Sube</text><text x="320" y="38">3 · Arriba</text><text x="430" y="130">4 · Baja</text></g>
<path d="M330 225h120" stroke="#1767c2" stroke-width="2"/><text x="350" y="250" fill="#1767c2">tiempo de bajada</text>
</g></svg>
<ol>
<li><b>En el suelo:</b> la línea está plana cerca de 0. Es el momento de preparar el lanzamiento.</li>
<li><b>Sube:</b> el dron o la persona sube el CanSat. Cuanto más empinada, más rápido sube.</li>
<li><b>Arriba:</b> la línea vuelve a estar plana. Su altura es la <b>altura máxima</b>.</li>
<li><b>Baja:</b> el CanSat cae con el paracaídas. Si la línea es muy empinada, ¡ha bajado muy rápido! Si es suave, el paracaídas ha funcionado bien.</li>
</ol>
<div class="caja ciencia"><h3>El ruido</h3><p>La línea nunca es perfecta: tiene pequeños dientes. Es el <b>ruido</b> del sensor, pequeñas variaciones de la presión. Los científicos aprenden a no confundir el ruido con lo que de verdad ha pasado.</p></div>
'''
    },
    {
        'slug': 'contar-la-mision',
        'titulo': 'Contar la misión',
        'desc': 'Prepara una presentación o un póster con vuestros resultados.',
        'html': '''
<p>Los equipos del desafío europeo presentan su trabajo ante un jurado. Vosotros podéis hacer un póster o una presentación corta (5 minutos) para otra clase o para las familias.</p>
<h2>Guion de la presentación</h2>
<ol class="pasos">
<li><b>Quiénes somos:</b> nombre del equipo, del CanSat y papeles.</li>
<li><b>Nuestra misión:</b> qué queríamos medir y cuál era la misión secundaria.</li>
<li><b>Cómo lo construimos:</b> fotos del montaje, el paracaídas y el programa.</li>
<li><b>El lanzamiento:</b> desde dónde, a qué altura y cuánto tardó en bajar.</li>
<li><b>Resultados:</b> las gráficas y lo que nos dicen.</li>
<li><b>Problemas y soluciones:</b> qué salió mal y cómo lo arreglamos.</li>
<li><b>Si lo repitiéramos…:</b> qué mejoraríamos.</li>
</ol>
<div class="caja prof"><h3>Para el profesorado</h3><p>La presentación es una buena ocasión para evaluar la comunicación oral y el uso del vocabulario científico. Encontrarás una rúbrica en <a href="../docentes/evaluacion.html">Evaluación</a>.</p></div>
'''
    },
]

SECCION = {
    'id': 'datos', 'num': '06', 'titulo': 'Los datos', 'corto': 'Datos',
    'desc': 'Analizador de vuelo en la web, cómo leer las gráficas y cómo presentar los resultados.',
    'intro': '<p>Un satélite sin análisis de datos es solo un bote que cae. Aquí convertiréis los números en descubrimientos.</p>',
    'paginas': PAGINAS,
}
