from html import escape  # noqa: E402
from bloques import chip, programa, guion, hat, cmd, c_blk, rep, bool_, s, n, m, v
from s_programas import AL_EMPEZAR, espera, por_siempre, T_DHT, H_DHT, ALT

CORTE_SVG = '''<svg viewBox="0 0 520 340" role="img" aria-label="Corte de la lata: arriba la anilla del paracaídas, el DHT22 junto a un agujero, la placa en el centro sujeta con goma EVA, la batería abajo y una esponja en la base">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<path d="M150 50h140v250a12 12 0 0 1-12 12H162a12 12 0 0 1-12-12z" fill="#f4f6fa" stroke="#141d33" stroke-width="2.5"/>
<ellipse cx="220" cy="50" rx="70" ry="10" fill="#dfe4ec" stroke="#141d33" stroke-width="2"/>
<path d="M220 40V14" stroke="#141d33" stroke-width="2"/><circle cx="220" cy="10" r="6" fill="none" stroke="#141d33" stroke-width="2.5"/>
<rect x="166" y="70" width="34" height="40" rx="3" fill="#fff" stroke="#141d33" stroke-width="2"/>
<g fill="#141d33"><circle cx="152" cy="80" r="3"/><circle cx="152" cy="92" r="3"/><circle cx="152" cy="104" r="3"/></g>
<rect x="170" y="125" width="100" height="80" rx="8" fill="#141d33"/>
<rect x="160" y="120" width="10" height="90" fill="#e0a82e" opacity=".8"/><rect x="270" y="120" width="10" height="90" fill="#e0a82e" opacity=".8"/>
<rect x="232" y="76" width="40" height="26" rx="3" fill="#7a57b8"/>
<rect x="172" y="220" width="96" height="50" rx="6" fill="#4e9e3a"/>
<rect x="156" y="280" width="128" height="22" rx="6" fill="#ffd166" opacity=".9"/>
<g stroke="#9aa6b8" stroke-width="1.4" stroke-dasharray="4 3" fill="none">
<path d="M228 12H330"/><path d="M146 92H70"/><path d="M200 90H120"/><path d="M272 90H330"/><path d="M270 165H330"/><path d="M165 165H120"/><path d="M268 245H330"/><path d="M284 291H330"/>
</g>
<text x="336" y="16" font-weight="700">Anilla del paracaídas</text><text x="336" y="32" font-size="11" fill="#5a6478">atravesando la tapa, bien sujeta</text>
<text x="8" y="86" font-weight="700">Agujeros</text><text x="8" y="100" font-size="11" fill="#5a6478">para que entre el aire</text>
<text x="336" y="94" font-weight="700">BMP280</text>
<text x="40" y="128" font-weight="700">DHT22</text><text x="40" y="142" font-size="11" fill="#5a6478">junto a los agujeros</text>
<text x="336" y="160" font-weight="700">Placa</text><text x="336" y="174" font-size="11" fill="#5a6478">sujeta con goma EVA</text>
<text x="40" y="170" font-weight="700">Goma EVA</text>
<text x="336" y="242" font-weight="700">Batería</text><text x="336" y="256" font-size="11" fill="#5a6478">abajo: el peso, cuanto más bajo, mejor</text>
<text x="336" y="296" font-weight="700">Esponja</text><text x="336" y="310" font-size="11" fill="#5a6478">amortigua el aterrizaje</text>
</g></svg>'''

PARA_SVG = '''<svg viewBox="0 0 560 220" role="img" aria-label="Cómo fabricar un paracaídas: recortar un hexágono, hacer un agujero en el centro, atar seis cuerdas iguales a las puntas y unirlas en un nudo">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<g transform="translate(20 20)"><polygon points="60,0 112,30 112,90 60,120 8,90 8,30" fill="#ffb199" stroke="#141d33" stroke-width="2"/><text x="60" y="150" text-anchor="middle" font-weight="700">1 · Recorta</text><text x="60" y="166" text-anchor="middle" font-size="11" fill="#5a6478">un hexágono</text></g>
<g transform="translate(160 20)"><polygon points="60,0 112,30 112,90 60,120 8,90 8,30" fill="#ffb199" stroke="#141d33" stroke-width="2"/><circle cx="60" cy="60" r="7" fill="#fff" stroke="#141d33" stroke-width="2"/><text x="60" y="150" text-anchor="middle" font-weight="700">2 · Agujero</text><text x="60" y="166" text-anchor="middle" font-size="11" fill="#5a6478">pequeño en el centro</text></g>
<g transform="translate(300 20)"><polygon points="60,0 112,30 112,90 60,120 8,90 8,30" fill="#ffb199" stroke="#141d33" stroke-width="2"/><g fill="#141d33"><circle cx="60" cy="4" r="4"/><circle cx="108" cy="32" r="4"/><circle cx="108" cy="88" r="4"/><circle cx="60" cy="116" r="4"/><circle cx="12" cy="88" r="4"/><circle cx="12" cy="32" r="4"/></g><text x="60" y="150" text-anchor="middle" font-weight="700">3 · Refuerza</text><text x="60" y="166" text-anchor="middle" font-size="11" fill="#5a6478">las puntas con cinta</text></g>
<g transform="translate(440 10)"><path d="M0 40C0 15 25 2 50 2s50 13 50 38z" fill="#ffb199" stroke="#141d33" stroke-width="2"/><path d="M2 40L50 120M98 40L50 120M30 40L50 120M70 40L50 120" stroke="#141d33" stroke-width="1.5"/><circle cx="50" cy="124" r="5" fill="none" stroke="#141d33" stroke-width="2"/><text x="50" y="160" text-anchor="middle" font-weight="700">4 · Ata</text><text x="50" y="176" text-anchor="middle" font-size="11" fill="#5a6478">cuerdas iguales</text></g>
</g></svg>'''

from mb_panel import panel as _panel  # noqa: E402
from mb_retos import FINAL_CANSAT as _FC, FINAL_TIERRA as _FT  # noqa: E402
from ilustraciones import fig_estacion  # noqa: E402

FINAL_EMISOR = _panel('final-cansat', _FC, 'Programa final del CanSat: mide, envía, guarda y pita al aterrizar')
FINAL_TIERRA = _panel('final-estacion-oled', _FT, 'Estación de tierra con pantalla OLED y gráfica')

PROMPT_PANEL = """Crea una página web en un solo archivo HTML (con su CSS y JavaScript dentro, sin bibliotecas externas ni internet) que sea el «panel de la misión» de un CanSat escolar para alumnado de 10 a 12 años.

Datos de entrada:
- Un archivo CSV que se puede abrir con un botón, soltar sobre la página o pegar en un cuadro de texto.
- Puede venir de dos sitios: (1) la gráfica de MicroBlocks exportada a CSV, con 3 columnas sin cabecera: temperatura (ºC), humedad (%) y altura (m), una fila por segundo; (2) el archivo vuelo.csv de la placa, con cabecera t,temp,hum,alt, el tiempo en segundos y la altura en centímetros.
- Detecta el formato solo y pasa la altura a metros.

Lo que debe mostrar:
- Cuatro marcadores grandes: altura, temperatura, humedad y velocidad vertical (calculada con la pendiente suavizada de la altura).
- Una gráfica en un canvas con las tres series, eje de altura a la izquierda y de temperatura a la derecha, el fondo coloreado según la fase y una etiqueta en el punto más alto (apogeo).
- La fase del vuelo detectada automáticamente: en tierra, subida, bajada y aterrizado.
- Un dibujo sencillo de la lata que sube y baja, con el paracaídas abierto solo durante la bajada.
- Un resumen: número de medidas, duración, apogeo y cuándo, tiempo de bajada, velocidad media de bajada y temperatura mínima y máxima.
- Un reproductor para repetir el vuelo: botón play/pausa, barra para moverse y velocidad ×1, ×2, ×5, ×10.
- Un botón «Vuelo de ejemplo» que genere datos realistas: un dron sube el CanSat a 40 m y lo suelta.

Estilo: aspecto de centro de control espacial, fondo azul oscuro, letras claras, números en tipografía monoespaciada, todo en español y que funcione bien en pantallas pequeñas. Comenta el código en español para que el profesorado pueda entenderlo y cambiarlo."""


PAGINAS = [
    {
        'slug': 'estructura',
        'titulo': 'La estructura',
        'desc': 'Cómo meter todo dentro del bote para que aguante el aterrizaje.',
        'html': f'''
<p>La estructura protege la electrónica y la mantiene en su sitio. Puede ser una lata limpia, un bote de plástico o un tubo de cartón grueso. Si tenéis impresora 3D, podéis imprimir uno de los modelos de esta página o diseñar vuestra propia lata.</p>
<figure>{CORTE_SVG}<figcaption>Cómo colocar las piezas dentro del bote.</figcaption></figure>
<h2>Consejos de ingeniería</h2>
<ul>
<li><b>Lo pesado, abajo.</b> La batería en el fondo hace que el CanSat baje derecho y no dé vueltas.</li>
<li><b>Nada suelto.</b> Sujeta cada pieza con goma EVA, velcro o bridas. Agítalo: no debe sonar nada.</li>
<li><b>Agujeros para el aire.</b> El DHT22 y el BMP280 necesitan notar el aire de fuera. Haz unos agujeros pequeños junto a ellos.</li>
<li><b>Acceso fácil.</b> Tienes que poder pulsar el botón A y conectar el USB sin desmontarlo todo (una tapa que se abra, o un agujero frente al botón).</li>
<li><b>Anclaje fuerte.</b> El paracaídas tira mucho al abrirse. Átalo a algo que atraviese la estructura, no solo pegado con cinta.</li>
<li><b>Ponle nombre.</b> Escribe el nombre del equipo y del colegio por fuera.</li>
</ul>
<h2>Opción con impresora 3D: los modelos de Pablo Moraga</h2>
<p>Si en el centro hay impresora 3D, podéis imprimir uno de estos cuerpos de CanSat diseñados por Pablo Moraga con Tinkercad para el proyecto Democratizando CanSat. Son cilindros perforados (el aire llega a los sensores), con tapas roscadas o de clic y un anclaje para las cuerdas del paracaídas en la tapa de arriba.</p>
<div class="modelos">
<div class="modelo"><img src="../modelos/captura01.png" alt="Cuerpo perforado verde de la estructura 1" loading="lazy">
<h3>Estructura 1</h3><p>Cuerpo perforado con hueco para el botón de la batería, tapas roscadas y tapa superior con sitio para una antena GPS y las cuerdas del paracaídas.</p>
<p class="descargas"><a href="../modelos/estructuracansat.stl" download>Cuerpo</a> <a href="../modelos/tapacansatgps.stl" download>Tapa superior GPS</a> <a href="../modelos/tapacansatgps_2.stl" download>Tapa GPS (Keyestudio)</a> <a href="../modelos/tapacansatplana.stl" download>Tapa inferior</a></p></div>
<div class="modelo"><img src="../modelos/cansat_25_a.png" alt="Cuerpo perforado amarillo de la estructura 2" loading="lazy">
<h3>Estructura 2</h3><p>Como la anterior, con alojamiento para una batería recargable de formato 9 V y un microinterruptor en la tapa inferior.</p>
<p class="descargas"><a href="../modelos/cansat_25.stl" download>Cuerpo</a> <a href="../modelos/cansat_25_tapa9v.stl" download>Tapa inferior 9 V</a> <a href="../modelos/cansat_25_tapagps.stl" download>Tapa superior</a></p></div>
<div class="modelo"><img src="../modelos/latacansat.png" alt="Cuerpo perforado azul de la estructura 3" loading="lazy">
<h3>Estructura 3</h3><p>Tapa inferior de cierre rápido con pestañas, sitio para batería de 9 V y microinterruptor. La tapa superior cierra con rosca y lleva el GPS y las cuerdas del paracaídas.</p>
<p class="descargas"><a href="../modelos/latacansat.stl" download>Cuerpo</a> <a href="../modelos/tapaclic_9v_mpu5060.stl" download>Tapa inferior de clic</a> <a href="../modelos/taparosca_gps_led.stl" download>Tapa superior de rosca</a></p></div>
</div>
<p class="hint">Modelos de Pablo Moraga, publicados también en <a href="https://democratizandocansat.es/html/estructura-3d-pablo-moraga.html" target="_blank" rel="noopener">Democratizando CanSat</a>. Están pensados para la placa y la batería del proyecto original: comprobad que la micro:STEAMakers, los sensores y vuestra batería caben antes de imprimir. ¿Queréis diseñar vuestra propia lata? Mirad <a href="../cansat/lata-layerling.html">Crea tu lata con layerling</a>.</p>
<div class="caja aviso"><h3>Latas metálicas y WiFi</h3><p>El metal frena las ondas WiFi. Si usáis una lata de aluminio, comprobad el alcance con la lata cerrada. Un bote de plástico o cartón da menos problemas.</p></div>
<h2>Pesar y medir</h2>
<p>Pesa el CanSat completo con la báscula de cocina y anótalo en el diario. Si pesa más de 350 g, busca qué pieza se puede aligerar.</p>
'''
    },
    {
        'slug': 'paracaidas',
        'titulo': 'El paracaídas',
        'desc': 'Fabrica un paracaídas y descubre experimentando qué tamaño necesitas.',
        'html': f'''
<p>El paracaídas frena la caída porque empuja mucho aire. Cuanto <b>más grande</b>, más aire empuja y <b>más despacio</b> baja. Pero si es enorme, el viento se lo llevará lejos. ¡Hay que encontrar el tamaño justo!</p>
<figure>{PARA_SVG}</figure>
<h2>Fabrícalo</h2>
<ol class="pasos">
<li>Usa una bolsa de plástico resistente o tela de nailon ligera. Dibuja un hexágono con la ayuda de un círculo y un compás.</li>
<li>Haz un agujero pequeño en el centro (del tamaño de una moneda): deja escapar un poco de aire y evita que el paracaídas se balancee.</li>
<li>Refuerza las seis puntas con cinta adhesiva y haz un agujerito en cada una.</li>
<li>Corta seis cuerdas <b>iguales</b> (aproximadamente tan largas como el ancho del paracaídas). Átalas a las puntas y únelas abajo en un nudo o una anilla.</li>
<li>Ata la anilla al anclaje del CanSat.</li>
</ol>
<h2>Experimento: ¿qué tamaño es el mejor?</h2>
<p>Fabricad tres paracaídas de distinto tamaño (por ejemplo, de 30, 45 y 60 cm de ancho). Soltad el CanSat (o un bote con el mismo peso) desde la misma altura y cronometrad cuánto tarda en llegar al suelo. Repetid tres veces cada uno y haced la media.</p>
<div class="tabla"><table>
<tr><th>Paracaídas</th><th>Intento 1 (s)</th><th>Intento 2 (s)</th><th>Intento 3 (s)</th><th>Media (s)</th></tr>
<tr><td>30 cm</td><td></td><td></td><td></td><td></td></tr>
<tr><td>45 cm</td><td></td><td></td><td></td><td></td></tr>
<tr><td>60 cm</td><td></td><td></td><td></td><td></td></tr>
</table></div>
<h3>Calcula la velocidad de bajada</h3>
<p>La velocidad es la distancia recorrida dividida entre el tiempo que tarda: <b>velocidad = altura ÷ tiempo</b>.</p>
<div class="calc" data-calc="velocidad"><label>Altura (m)<input name="altura" type="number" value="10" step="0.1"></label><label>Tiempo (s)<input name="tiempo" type="number" value="4" step="0.1"></label><label>Velocidad<output></output></label></div>
<div class="caja ciencia"><h3>¿Qué velocidad buscamos?</h3><p>Para que la electrónica no sufra, intentad que baje a <b>menos de 5 metros por segundo</b>. Como comparación: andando vamos a algo más de 1 m/s y corriendo a unos 4 m/s. Los equipos del desafío europeo, que caen desde 1000 m, buscan entre 8 y 11 m/s para no alejarse demasiado.</p></div>
'''
    },
    {
        'slug': 'programa-final',
        'titulo': 'El programa final del CanSat',
        'desc': 'Medir, enviar y guardar a la vez, y pitar al aterrizar.',
        'html': f'''
<p>Este es el programa que vuela. Junta todo lo aprendido en los programas 7, 10 y 12:</p>
<ul>
<li>Al encenderse, se conecta a la estación de tierra y prepara la caja negra.</li>
<li>Espera a que se pulse el <b>botón A</b> (justo antes del lanzamiento).</li>
<li>Cada segundo, durante 10 minutos: mide temperatura, humedad y altura, las <b>envía</b> por WiFi y las <b>guarda</b> en el archivo.</li>
<li>Un segundo guion detecta el golpe del aterrizaje y hace pitar el CanSat cada 3 segundos para encontrarlo.</li>
</ul>
<h2>CanSat (emisor)</h2>
{FINAL_EMISOR}
<p class="hint">Crea antes las variables <code>t</code>, <code>temp</code>, <code>hum</code> y <code>alt</code>. Guardamos cada medida en una variable para que lo enviado y lo guardado sean exactamente los mismos números.</p>
<div class="caja ciencia"><h3>¿Por qué espera 5 segundos el guion del pitido?</h3><p>Al pulsar el botón A y meter el CanSat en el lanzador puede haber golpes. Esperamos un poco antes de empezar a vigilar el aterrizaje para no confundirlos.</p></div>
<div class="caja retos"><h3>Para vuestra misión secundaria</h3><p>Añadid una columna más al archivo y un par más al envío (por ejemplo <code>L</code> para la luz). ¡No olvidéis añadirla también en la estación de tierra!</p></div>
'''
    },
    {
        'slug': 'estacion-de-tierra',
        'titulo': 'La estación de tierra',
        'desc': 'Placa receptora con pantalla OLED, MicroBlocks en el ordenador y un panel web de la misión hecho con IA.',
        'html': f'''
<p>La estación de tierra es el <b>centro de control</b> de la misión. Tiene tres partes que trabajan juntas:</p>
<ol class="pasos">
<li><b>La placa receptora.</b> Es otra micro:STEAMakers. Crea la red WiFi <code>CAN1</code>, recibe los datos del CanSat y los enseña en una <b>pantalla OLED</b>, así se ven aunque no haya ordenador.</li>
<li><b>El ordenador con MicroBlocks.</b> El mismo con el que programamos: la placa va conectada por USB y MicroBlocks dibuja la <b>gráfica en directo</b>.</li>
<li><b>El panel web de la misión.</b> Una página hecha con inteligencia artificial que carga los datos del vuelo, los repite como una película y calcula el apogeo, la velocidad de bajada y las fases.</li>
</ol>
<figure class="fig">{fig_estacion()}<figcaption>La OLED va al conector I2C de la parte de atrás de la placa receptora: esta placa no necesita la shield.</figcaption></figure>

<h2>1 · Conectar la pantalla OLED</h2>
<div class="tabla"><table><tr><th>Pin de la OLED</th><th>Conector I2C de la placa</th><th>Cable</th></tr>
<tr><td><b>GND</b></td><td>GND</td><td>negro</td></tr>
<tr><td><b>VCC</b></td><td>3V3</td><td>rojo</td></tr>
<tr><td><b>SCL</b></td><td>SCL</td><td>azul</td></tr>
<tr><td><b>SDA</b></td><td>SDA</td><td>verde</td></tr></table></div>
<p>Es una pantalla de 0,96" y 128 × 64 puntos con dirección I2C <code>3C</code>. En MicroBlocks se usa la biblioteca <span class="lib">OLED Graphics</span>: se inicializa una vez y después se escribe con <b>mostrar … en x … y …</b> (la <i>y</i> va de 0 a 63; cada línea de letras ocupa unos 12 puntos).</p>

<h2>2 · Programa de la estación de tierra</h2>
<p>Recibe la temperatura (<code>T</code>), la humedad (<code>H</code>) y la altura (<code>A</code>). Cuando llega la altura, que es el último dato de cada envío, dibuja la gráfica y avisa al segundo guion para que actualice la OLED.</p>
{FINAL_TIERRA}
<div class="caja aviso"><h3>Encender en orden</h3><p>Primero la estación de tierra (crea la WiFi) y después el CanSat (se conecta a ella). Si el CanSat se enciende antes, reinícialo.</p></div>

<h2>3 · El panel web de la misión</h2>
<p>Al terminar el vuelo, en MicroBlocks pulsa con el <b>botón derecho sobre la gráfica</b> y elige <b>exportar datos a archivo CSV</b>. Abre el panel y suelta el archivo. También acepta el <code>vuelo.csv</code> de la caja negra.</p>
<p class="acciones"><a class="btn" href="../estacion/panel.html" target="_blank" rel="noopener">Abrir el panel de la misión</a> <a class="btn-sec" href="../estacion/panel.html" download="panel-mision.html">⬇ Descargar el panel (un solo archivo)</a></p>
<p class="hint">¿Sin datos todavía? Pulsa <b>Vuelo de ejemplo</b> dentro del panel.</p>

<h3>El prompt con el que se hizo</h3>
<p>Este panel lo ha escrito una inteligencia artificial a partir de este encargo. Podéis copiarlo en cualquier asistente (Claude, ChatGPT, Gemini…), cambiar lo que queráis (otro color, otra variable, un aviso si la temperatura baja de 10 ºC…) y comparar los resultados. Es una buena actividad para hablar de cómo se le pide algo a una IA: cuanto más claro el encargo, mejor el resultado.</p>
<pre class="code prompt"><code>{escape(PROMPT_PANEL)}</code></pre><button class="copiar" type="button">Copiar el prompt</button>

<h2>Durante el vuelo</h2>
<ol class="pasos">
<li>Enciende la estación de tierra <b>antes</b> que el CanSat. En la OLED debe salir <b>ESTACION CAN1</b>.</li>
<li>Abre la ventana <b>Gráfico</b> en MicroBlocks y comprueba que llegan datos con el CanSat en la mano: el contador <b>Datos</b> de la OLED sube cada segundo.</li>
<li>Colócate en un sitio desde el que veas la zona de caída, sin paredes en medio.</li>
<li>Al terminar, exporta la gráfica a CSV. ¡No cierres MicroBlocks antes!</li>
</ol>
<div class="caja aviso"><h3>Si se corta la señal</h3><p>No pasa nada: la caja negra del CanSat lo ha guardado todo. Al recogerlo, conéctalo y usa <b>bajar archivo de la placa</b> en el menú del engranaje. Ese <code>vuelo.csv</code> también se abre en el panel.</p></div>
'''
    },
    {
        'slug': 'pruebas',
        'titulo': 'Pruebas antes de volar',
        'desc': 'Los ensayos que hacen los ingenieros antes de cada lanzamiento.',
        'html': '''
<p>Ningún satélite se lanza sin probarlo. Haced estas pruebas y apuntad los resultados en el diario. Marcad las que superéis.</p>
<ul class="lista-check" data-lista="pruebas">
<li><b>Prueba de encendido:</b> con la batería, el CanSat arranca solo y muestra «PULSA A».</li>
<li><b>Prueba de datos:</b> en la estación de tierra llegan temperatura, humedad y altura.</li>
<li><b>Prueba de altura:</b> subiendo el CanSat 1 metro, la altura aumenta unos 100 cm.</li>
<li><b>Prueba de caja negra:</b> después de 2 minutos grabando, se puede bajar el archivo <code>vuelo.csv</code> y tiene datos.</li>
<li><b>Prueba de batería:</b> el CanSat funciona 20 minutos seguidos sin apagarse.</li>
<li><b>Prueba de alcance:</b> en el patio, los datos llegan a la distancia del lanzamiento.</li>
<li><b>Prueba de agitado:</b> al agitarlo no se suelta nada ni se reinicia la placa.</li>
<li><b>Prueba de caída:</b> soltado desde 2 metros con el paracaídas, aterriza entero y pita.</li>
<li><b>Prueba de peso:</b> pesa entre 150 y 350 g.</li>
</ul>
'''
    },
    {
        'slug': 'dia-del-lanzamiento',
        'titulo': 'El día del lanzamiento',
        'desc': 'La lista de comprobación y la cuenta atrás.',
        'html': '''
<h2>Lista de comprobación</h2>
<ul class="lista-check" data-lista="lanzamiento">
<li>Batería del CanSat cargada.</li>
<li>Portátil cargado, MicroBlocks abierto y placa de tierra conectada.</li>
<li>Estación de tierra encendida y creando su red.</li>
<li>CanSat encendido: muestra «PULSA A».</li>
<li>Datos llegando a la gráfica.</li>
<li>Paracaídas plegado sin enredos y bien atado.</li>
<li>Zona de caída despejada y vigilada por un adulto.</li>
<li>Cronometrador preparado.</li>
<li>Diario de misión y lápiz a mano.</li>
</ul>
<h2>La cuenta atrás</h2>
<ol class="pasos">
<li><b>T − 2 min:</b> la dirección de misión pregunta a cada puesto: «¿Estación de tierra?», «¿Lista!», «¿Cronómetro?», «¡Listo!»…</li>
<li><b>T − 30 s:</b> pulsad el botón A. El CanSat empieza a grabar y enviar.</li>
<li><b>T − 10 s:</b> toda la clase cuenta hacia atrás.</li>
<li><b>T = 0:</b> el adulto suelta el CanSat. ¡Cronómetro en marcha!</li>
<li><b>Aterrizaje:</b> parad el cronómetro. Esperad a que el adulto dé permiso para recogerlo (seguid el pitido).</li>
<li><b>Después:</b> exportad los datos de la gráfica y bajad la caja negra.</li>
</ol>
<div class="caja ciencia"><h3>Después del vuelo</h3><p>Ahora empieza el trabajo científico: <a href="../cansat/index.html">analizar los datos</a> y contar lo que habéis descubierto.</p></div>
'''
    },
]


PAGINAS.append({
    'slug': 'lata-layerling',
    'titulo': 'Crea tu lata con layerling',
    'desc': 'Diseña e imprime en 3D el cuerpo de tu CanSat con layerling, en el navegador.',
    'html': '''
<p><b>layerling</b> es un programa gratuito de diseño 3D que funciona en el navegador, sin cuenta y sin instalar nada. Si habéis usado Tinkercad, os sentiréis como en casa: se arrastran formas, se convierten en huecos y se agrupan. Además trae roscas, tapas que encajan y una comprobación antes de imprimir.</p>
<p><a class="btn" href="https://my-layerling.netlify.app" target="_blank" rel="noopener">Abrir layerling</a></p>
<div class="caja aviso"><h3>Versión en desarrollo</h3><p>Estamos añadiendo a layerling opciones para crear latas CanSat directamente. Mientras tanto, podéis diseñarla con las formas de siempre siguiendo estos pasos. Esta página se actualizará cuando estén listas.</p></div>
<h2>Las medidas que debe cumplir</h2>
<div class="tabla"><table>
<tr><th>Medida</th><th>Valor</th><th>Por qué</th></tr>
<tr><td>Diámetro exterior</td><td>66 mm como máximo (lata de refresco)</td><td>Es la regla del desafío; para Primaria se admite hasta unos 90 mm si usáis la shield</td></tr>
<tr><td>Altura</td><td>115 mm como máximo</td><td>Sin contar el paracaídas</td></tr>
<tr><td>Grosor de pared</td><td>2 mm</td><td>Resistente y ligero</td></tr>
<tr><td>Hueco interior</td><td>Que quepan la placa (52 × 42 mm), los sensores y la batería</td><td>Mídelo con un calibre antes de diseñar</td></tr>
</table></div>
<h2>Paso a paso</h2>
<ol class="pasos">
<li>Abre layerling y pulsa <b>Crear nuevo diseño 3D</b>.</li>
<li>Arrastra un <b>cilindro</b> al plano de trabajo y escribe sus medidas: 66 mm de diámetro y 115 mm de alto.</li>
<li>Arrastra otro cilindro de 62 mm de diámetro, conviértelo en <b>orificio</b>, súbelo 2 mm y agrúpalo con el primero: ya tienes un vaso con paredes de 2 mm.</li>
<li>Añade agujeros pequeños en la pared, junto a donde irán el DHT22 y el BMP280, para que les llegue el aire.</li>
<li>Haz un hueco frente al botón A y al USB de la placa, para poder pulsarlo y cargar sin abrir la lata.</li>
<li>Diseña una <b>tapa</b> que encaje (layerling tiene tapas de rosca y de clic) con una anilla o un agujero para atar el paracaídas.</li>
<li>Usa la <b>comprobación de impresión</b> para encontrar paredes demasiado finas y exporta el archivo <b>STL</b> o <b>3MF</b> para tu impresora.</li>
</ol>
<div class="caja ciencia"><h3>Ingeniería de verdad</h3><p>Pesad la lata impresa. Cada gramo cuenta: si el CanSat completo pasa de 350 g, probad con más agujeros o con menos relleno en la impresora.</p></div>
<p class="hint">Si preferís empezar de un diseño ya hecho, tenéis los <a href="../cansat/estructura.html">modelos de Pablo Moraga</a> en la página de la estructura.</p>
'''
})

SECCION = {
    'id': 'mision', 'num': '05', 'titulo': 'La misión', 'corto': 'Misión',
    'desc': 'Estructura, paracaídas, programa final, estación de tierra, pruebas y día del lanzamiento.',
    'intro': '<p>Con los programas aprendidos, llega la hora de construir el satélite completo, probarlo y lanzarlo.</p>',
    'paginas': PAGINAS,
}
