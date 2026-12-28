import math
import random


def datos_ejemplo(semilla=7, altura=30, v_baja=3.2, suelta=40, duracion=80, cabecera=True):
    """Vuelo inventado: un dron sube el CanSat, espera arriba, lo suelta y baja en paracaídas.
    Formato de la caja negra: t (s), temp (ºC), hum (%), alt (cm). Incluye ruido y un dato raro."""
    rnd = random.Random(semilla)
    filas = ['t,temp,hum,alt'] if cabecera else []
    sube0, sube1 = 8, 8 + altura / 1.5
    for t in range(0, duracion + 1):
        if t < sube0:
            alt = 0
        elif t < sube1:
            alt = (t - sube0) * 1.5
        elif t < suelta:
            alt = altura
        else:
            alt = max(0, altura - (t - suelta) * v_baja)
        alt_cm = round(alt * 100 + rnd.gauss(0, 18))
        temp = 19.4 - alt * 0.025 + rnd.gauss(0, 0.12)
        hum = 56 + alt * 0.09 + rnd.gauss(0, 0.5)
        if t == suelta - 6:
            alt_cm += 700           # dato raro: un golpe de viento o un fallo del sensor
        filas.append(f'{t},{temp:.1f},{hum:.0f},{alt_cm}')
    return '\n'.join(filas)


ANALIZADOR = f'''
<p>Pega, abre o suelta aquí los datos de tu vuelo: el archivo <code>vuelo.csv</code> de la caja negra o el CSV que exporta la gráfica de MicroBlocks. El analizador detecta solo las columnas, pasa la altura a metros y encuentra las fases del vuelo.</p>
<div class="anv" id="anv">
 <div class="anv-entrada">
  <textarea id="anv-txt" spellcheck="false" aria-label="Datos del vuelo en CSV" placeholder="t,temp,hum,alt&#10;0,19.4,56,3&#10;1,19.4,56,-12&#10;…"></textarea>
  <div class="anv-botones">
   <button type="button" id="anv-dibujar" class="pri">Analizar</button>
   <label class="btn-arch">Abrir CSV<input type="file" id="anv-archivo" accept=".csv,.txt" hidden></label>
   <span class="sep">Ejemplos:</span>
   <button type="button" data-ejemplo="anv-ej1" data-nombre="Paracaídas grande">Paracaídas grande</button>
   <button type="button" data-ejemplo="anv-ej2" data-nombre="Paracaídas pequeño">Paracaídas pequeño</button>
  </div>
  <p class="anv-aviso" role="status">También puedes soltar el archivo encima de este recuadro.</p>
 </div>

 <div class="anv-cuerpo">
  <div class="anv-modos" role="tablist">
   <button type="button" data-modo="tiempo" class="on">📈 Gráfica del vuelo</button>
   <button type="button" data-modo="xy">🌡️ Temperatura frente a altura</button>
   <button type="button" data-modo="comparar">⚖️ Comparar vuelos</button>
  </div>
  <div class="anv-ctrl">
   <div data-solo="tiempo"><b>Series</b> <span class="anv-series"></span> <small>(hasta 3)</small></div>
   <div data-solo="xy"><label>Eje horizontal <select id="anv-x"></select></label> <label>Eje vertical <select id="anv-y"></select></label>
    <label><input type="checkbox" id="anv-solovuelo" checked> solo mientras vuela</label></div>
   <div data-solo="tiempo xy"><label>Suavizar <input type="range" id="anv-suav" min="1" max="15" step="2" value="5"></label> <span id="anv-suav-n" class="anv-dato">media de 5 medidas</span>
    <label><input type="checkbox" id="anv-suave-ver" checked> ver línea suavizada</label></div>
   <div data-solo="tiempo"><label><input type="checkbox" id="anv-fases" checked> colorear fases</label>
    <label><input type="checkbox" id="anv-raros" checked> marcar datos raros</label>
    <label><input type="checkbox" id="anv-limpia"> corregir datos raros</label>
    <label><input type="checkbox" id="anv-cm"> la altura está en centímetros</label>
    <span id="anv-paso-caja" hidden><label>segundos entre medidas <input id="anv-paso" value="1" size="3"></label></span></div>
   <div data-solo="comparar"><ul class="anv-vuelos"></ul></div>
  </div>
  <canvas aria-label="Gráfica del vuelo. Pasa el ratón para ver los valores; arrastra para ampliar."></canvas>
  <div class="anv-pie">
   <span data-solo="tiempo" class="hint">Pasa el ratón para ver los valores · arrastra para ampliar un tramo · doble clic para ver todo</span>
   <span class="esp"></span>
   <button type="button" id="anv-vertodo" data-solo="tiempo">Ver todo</button>
   <input id="anv-nombre" aria-label="Nombre del vuelo" placeholder="Nombre del vuelo" size="16">
   <button type="button" id="anv-guardar">＋ Añadir a la comparación</button>
   <button type="button" id="anv-png">⬇ Gráfica PNG</button>
   <button type="button" id="anv-csv" data-solo="tiempo xy">⬇ CSV con fases</button>
  </div>
  <p class="anv-veredicto" hidden></p>
  <p id="anv-sin-alt" class="hint" hidden>No hay columna de altura (alt): se dibujan los datos pero no se calculan las fases.</p>
  <div class="anv-res"></div>
 </div>
 <script type="text/plain" id="anv-ej1">{datos_ejemplo(7, 30, 3.2)}</script>
 <script type="text/plain" id="anv-ej2">{datos_ejemplo(11, 30, 7.4, suelta=38, duracion=60)}</script>
</div>
<script src="../js/analizador.js?v=5"></script>

<h2>Cómo calcula cada cosa</h2>
<div class="tabla"><table>
<tr><th>Dato</th><th>Cómo se calcula</th></tr>
<tr><td><b>Fases</b></td><td>Busca el punto más alto (apogeo). Antes de él, si está cerca del suelo es <i>en el suelo</i> y si no, <i>subida</i>. Los puntos casi a la misma altura que el apogeo son <i>arriba</i>. Después, <i>bajada</i> hasta que vuelve cerca del suelo: <i>aterrizado</i>.</td></tr>
<tr><td><b>Suavizar</b></td><td>Cada punto se cambia por la media de sus vecinos. Quita el ruido del sensor, pero si suavizas mucho los cambios bruscos se vuelven redondeados.</td></tr>
<tr><td><b>Velocidad de bajada</b></td><td>La recta que mejor se ajusta a la altura durante la bajada: cuántos metros baja cada segundo. También se da en km/h.</td></tr>
<tr><td><b>Datos raros</b></td><td>Puntos que se alejan mucho de la línea suavizada. Pueden ser un golpe, un fallo del sensor o un error al guardar. Puedes corregirlos (se cambian por la media de sus vecinos).</td></tr>
<tr><td><b>Temperatura y altura</b></td><td>La pendiente de la recta de la temperatura frente a la altura. En la atmósfera real baja unos 0,065 ºC cada 10 m: ¡en 30 m casi no se nota!</td></tr>
</table></div>
<p class="hint">Los ejemplos son inventados: un dron sube el CanSat a 30 m, lo suelta y baja con un paracaídas grande o pequeño. Llevan ruido y un dato raro a propósito. Los datos no salen de tu ordenador: todo se calcula en el navegador.</p>

<h2>Preguntas para tu equipo</h2>
<ol>
<li>¿A qué altura llegó el CanSat? ¿Cuánto tardó en subir?</li>
<li>¿En qué segundo se soltó? ¿Cuántos segundos duró la bajada? Comprueba la velocidad de bajada dividiendo tú: altura ÷ segundos.</li>
<li>Compara los dos ejemplos con <b>Comparar vuelos</b>. ¿Qué paracaídas aterriza más suave? ¿Por qué?</li>
<li>Mueve el control de <b>suavizar</b>. ¿Qué pasa con el ruido? ¿Y con el apogeo?</li>
<li>Mira <b>Temperatura frente a altura</b>. ¿Hace más frío arriba? ¿Es mucho o poco? ¿Podría influir el sol en la lata?</li>
<li>¿Hay datos raros? ¿Qué crees que pasó en ese momento?</li>
</ol>
'''


PAGINAS = [
    {
        'slug': 'analizador',
        'titulo': 'Analizador de vuelo',
        'desc': 'Carga tu CSV: fases, apogeo, velocidad de bajada, suavizado, temperatura frente a altura, comparar vuelos y exportar.',
        'html': ANALIZADOR,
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
