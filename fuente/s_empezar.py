from bloques import chip

LATA_SVG = '''<svg viewBox="0 0 640 250" role="img" aria-label="Partes de un CanSat: paracaídas arriba, lata con placa, sensores y batería dentro, y estación de tierra que recibe los datos">
<g font-family="system-ui,sans-serif" font-size="14" fill="#141d33">
<path d="M40 70C40 30 80 10 120 10s80 20 80 60c-13-9-27-9-40 0-13-9-27-9-40 0-13-9-27-9-40 0-13-9-27-9-40 0z" fill="#ff5a36" stroke="#141d33" stroke-width="2"/>
<path d="M42 70l60 60M198 70l-60 60M120 70v60" stroke="#141d33" stroke-width="1.5"/>
<rect x="90" y="128" width="60" height="104" rx="8" fill="#eef1f6" stroke="#141d33" stroke-width="2"/>
<rect x="98" y="140" width="44" height="30" rx="4" fill="#141d33"/>
<rect x="98" y="176" width="20" height="16" rx="3" fill="#1f8fb0"/>
<rect x="122" y="176" width="20" height="16" rx="3" fill="#d3732a"/>
<rect x="98" y="198" width="44" height="24" rx="3" fill="#4e9e3a"/>
<path d="M150 155h70M150 184h70M150 210h70M200 40h20" stroke="#9aa6b8" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="226" y="44" font-weight="700">1 · Paracaídas</text><text x="226" y="62" font-size="12" fill="#5a6478">frena la caída para aterrizar suave</text>
<text x="226" y="159" font-weight="700">2 · Cerebro: placa micro:STEAMakers</text><text x="226" y="176" font-size="12" fill="#5a6478">lee los sensores, guarda y envía</text>
<text x="226" y="194" font-weight="700">3 · Sensores</text><text x="330" y="194" font-size="12" fill="#5a6478">DHT22 y BMP280 (+ los de la placa)</text>
<text x="226" y="216" font-weight="700">4 · Energía</text><text x="314" y="216" font-size="12" fill="#5a6478">una batería pequeña</text>
<path d="M520 120q20 20 0 40M534 110q32 30 0 60" fill="none" stroke="#1767c2" stroke-width="3" stroke-linecap="round"/>
<rect x="556" y="118" width="70" height="46" rx="6" fill="#141d33"/><rect x="562" y="124" width="58" height="34" rx="3" fill="#fff"/>
<path d="M566 150l10-16 10 6 10 8 10 3 10 1" fill="none" stroke="#ff5a36" stroke-width="2"/>
<text x="546" y="190" font-weight="700">5 · Estación</text><text x="546" y="206" font-weight="700">de tierra</text>
</g></svg>'''


DESAFIO = {
    'slug': 'desafio-esero',
    'titulo': 'El desafío CanSat de ESERO',
    'desc': 'Qué es el concurso europeo, cuáles son sus misiones y cómo se organiza el curso 2026-2027.',
    'html': '''
<p>El <b>desafío CanSat</b> es un concurso educativo de la <b>Agencia Espacial Europea (ESA)</b> que en España organiza <b>ESERO España</b>. Equipos de estudiantes de <b>14 a 19 años</b> diseñan, construyen y lanzan un satélite del tamaño de una lata de refresco. Es la forma más cercana de vivir una misión espacial real desde el instituto.</p>
<h2>Las dos misiones</h2>
<div class="dos">
<div class="caja"><h3>🎯 Misión primaria</h3><p>La misma para todos los equipos de Europa: <b>medir la presión del aire y la temperatura</b> durante la caída, enviar los datos a la estación de tierra y <b>aterrizar de forma segura</b> con paracaídas.</p></div>
<div class="caja"><h3>🚀 Misión secundaria</h3><p>La diseña cada equipo: un experimento científico, una prueba tecnológica, fotos aéreas, un prototipo de misión espacial… Aquí es donde más se nota la creatividad.</p></div>
</div>
<h2>Cómo es un CanSat de competición</h2>
<ul>
<li>Todo (sensores, placa, radio y batería) cabe en un cilindro del tamaño de una lata de 33 cl.</li>
<li>Se lanza a unos <b>1000 metros</b> de altura con un cohete, un dron u otro medio autorizado, y transmite datos mientras baja.</li>
<li>El presupuesto máximo es de <b>500 euros</b>.</li>
<li>Las medidas, el peso y la velocidad de descenso exactos se fijan en las <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">bases oficiales de cada curso</a>.</li>
</ul>
<h2>Las fases del desafío</h2>
<div class="esero-fases">
<div><b>1 · Diseño</b>Idea de la misión y documento de diseño preliminar (PDR).</div>
<div><b>2 · Construcción</b>Montaje, programación, pruebas y documento de diseño crítico (CDR).</div>
<div><b>3 · Lanzamiento</b>Final autonómica: lanzamiento, análisis de datos y defensa ante un jurado.</div>
<div><b>4 · Final nacional</b>Los mejores equipos compiten en la final de España.</div>
<div><b>5 · Europa</b>El equipo ganador viaja al encuentro europeo de la ESA.</div>
</div>
<h2>Calendario 2026-2027</h2>
<div class="tabla"><table>
<tr><th>Cuándo</th><th>Qué</th></tr>
<tr><td>24 sep – 30 nov 2026</td><td>Inscripción de equipos (cerrada)</td></tr>
<tr><td>27 oct – 15 dic 2026</td><td>Formación para docentes en YouTube, los martes por la tarde</td></tr>
<tr><td>Hasta el 18 dic 2026</td><td>Entrega del diseño preliminar (PDR)</td></tr>
<tr><td>Marzo – abril 2027</td><td>Finales autonómicas</td></tr>
<tr><td>12 y 13 de mayo de 2027</td><td>Final nacional en Granada</td></tr>
<tr><td>30 jun – 2 jul 2027</td><td>Encuentro europeo CanSat en ESTEC (Noordwijk, Países Bajos), para el equipo ganador</td></tr>
</table></div>
<p class="hint">Fechas tomadas de la web de ESERO España a 27 de diciembre de 2026. Consulta siempre la <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">página oficial</a>.</p>
<h2>¿Y en Primaria?</h2>
<p>El desafío oficial es para ESO, Bachillerato y FP, pero sus ideas (medir, comunicar, aterrizar y contar los resultados) se pueden trabajar mucho antes. <b>CanSat Explorer</b> adapta el reto a alumnado de 8 a 12 años: menos altura, programación por bloques y conexiones sin soldar. Quien empiece aquí llegará al instituto con media misión aprendida.</p>
'''
}

PAGINAS = [
    DESAFIO,
    {
        'slug': 'que-es-un-cansat',
        'titulo': '¿Qué es un CanSat?',
        'desc': 'Un satélite de verdad, pero que cabe en un bote. Qué hace y por qué lo vamos a construir.',
        'html': f'''
<p>Un <b>satélite</b> es una máquina que se lanza al espacio para observar la Tierra, medir el tiempo atmosférico, ayudarnos a orientarnos con el GPS o enviar señales de televisión. Tiene un ordenador pequeño, sensores, una batería y una radio para hablar con la Tierra.</p>
<p>Un <b>CanSat</b> («can» significa lata en inglés) es un <b>satélite en miniatura</b> que hace lo mismo, pero en pequeño: cabe en un bote del tamaño de una lata de refresco. No llega al espacio: se suelta desde lo alto y, mientras baja con su paracaídas, mide lo que pasa a su alrededor y envía los datos a una <b>estación de tierra</b>.</p>
<figure>{LATA_SVG}<figcaption>Las cinco partes de nuestro CanSat.</figcaption></figure>
<h2>Un reto de verdad… en versión Primaria</h2>
<p>La Agencia Espacial Europea (ESA) y ESERO España organizan cada curso el <a href="https://esero.es/desafios/cansat/" target="_blank" rel="noopener">desafío CanSat</a> para estudiantes de 14 a 19 años. Los equipos diseñan su satélite, lo lanzan desde unos 1000 metros y presentan sus resultados ante un jurado.</p>
<p><b>CanSat Explorer</b> es una versión pensada para Primaria. Cambiamos algunas cosas para que sea posible en el colegio:</p>
<div class="tabla"><table>
<tr><th></th><th>Desafío CanSat (ESO y Bachillerato)</th><th>CanSat Explorer (Primaria)</th></tr>
<tr><td><b>Altura de lanzamiento</b></td><td>Unos 1000 m (cohete o dron)</td><td>De 5 a 20 m: una ventana alta, una grada o un dron manejado por una persona adulta</td></tr>
<tr><td><b>Programación</b></td><td>Arduino, C++, bloques…</td><td>MicroBlocks: bloques que se ejecutan al momento</td></tr>
<tr><td><b>Comunicación</b></td><td>Radio de largo alcance</td><td>WiFi entre dos placas (alcance de decenas de metros)</td></tr>
<tr><td><b>Conexiones</b></td><td>Soldaduras o placas impresas</td><td>Sin soldar: shield con conectores y cables con clavija</td></tr>
<tr><td><b>Análisis</b></td><td>Hoja de cálculo y gráficas avanzadas</td><td>La gráfica de MicroBlocks y el analizador de esta web</td></tr>
</table></div>
<div class="caja ciencia"><h3>¿Sabías que…?</h3><p>Los satélites reales también se prueban primero en la Tierra: se dejan caer, se agitan y se meten en cámaras frías y calientes antes de lanzarlos. ¡Tú vas a hacer lo mismo con el tuyo!</p></div>
'''
    },
    {
        'slug': 'la-mision',
        'titulo': 'La misión',
        'desc': 'Misión principal (temperatura, presión y altura) y misión secundaria que elige tu equipo.',
        'html': f'''
<p>Toda misión espacial tiene unos <b>objetivos</b>. El nuestro se divide en dos partes.</p>
<h2>Misión principal: medir y contarlo</h2>
<p>Igual que en el desafío europeo, tu CanSat debe:</p>
<ol>
<li><b>Medir la temperatura</b> del aire durante la caída.</li>
<li><b>Medir la presión del aire</b> y, con ella, calcular <b>a qué altura</b> está.</li>
<li><b>Enviar</b> esos datos a la estación de tierra mientras baja.</li>
<li><b>Aterrizar sin romperse</b>, gracias al paracaídas.</li>
</ol>
<p>Para la temperatura usaremos el sensor <b>DHT22</b> (y el que trae la placa, para comparar). Para la presión y la altura, el sensor <b>BMP280</b>.</p>
<h2>Misión secundaria: la elegís vosotros</h2>
<p>Cada equipo inventa una misión extra. Algunas ideas que se pueden hacer con lo que ya tiene la placa:</p>
<div class="dos">
<div class="caja"><h3>💧 Humedad</h3><p>¿Hay más humedad cerca del suelo? Usa la humedad del DHT22.</p></div>
<div class="caja"><h3>☀️ Luz</h3><p>¿Cambia la luz al bajar? ¿Detecta la placa cuándo se abre el paracaídas o cuándo da la sombra?</p></div>
<div class="caja"><h3>💥 Aterrizaje</h3><p>Con el acelerómetro, detecta el golpe al tocar el suelo y haz que la placa pite para encontrarla.</p></div>
<div class="caja"><h3>🌀 Giros</h3><p>¿Da vueltas el CanSat mientras baja? Mídelo con el giroscopio.</p></div>
<div class="caja"><h3>🔊 Sonido</h3><p>Mide el ruido del lugar de lanzamiento con el micrófono.</p></div>
<div class="caja"><h3>⏱️ Velocidad</h3><p>Calcula a qué velocidad baja con distintos paracaídas.</p></div>
</div>
<h2>Las reglas de CanSat Explorer</h2>
<p>Te proponemos estas reglas para la clase. El profesorado puede adaptarlas.</p>
<ul class="lista-check" data-lista="reglas">
<li>Todo el satélite (placa, sensores y batería) va dentro de un bote cilíndrico. Una lata de 33 cl mide unos 6,6 cm de ancho y 11,5 cm de alto; si la placa con la shield no cabe, usad un bote de hasta 9 cm de ancho.</li>
<li>Pesa entre 150 y 350 gramos (pésalo con la báscula de cocina).</li>
<li>Lleva un paracaídas que se abre solo al soltarlo.</li>
<li>No tiene piezas cortantes ni que se puedan soltar en el aire.</li>
<li>Funciona con batería al menos 20 minutos.</li>
<li>Envía como mínimo la temperatura y la altura cada segundo.</li>
<li>Guarda los datos en su memoria por si falla la comunicación (la «caja negra»).</li>
</ul>
<p class="hint">Puedes ir marcando las reglas que cumple tu CanSat: la web lo recuerda.</p>
'''
    },
    {
        'slug': 'el-equipo',
        'titulo': 'El equipo de misión',
        'desc': 'Roles para trabajar en grupos de 4 o 5 y el diario de misión.',
        'html': '''
<p>En una agencia espacial nadie trabaja solo. Formad equipos de <b>4 o 5 personas</b> y repartid los papeles. Cada semana podéis rotar para que todo el mundo pruebe todo.</p>
<div class="tabla"><table>
<tr><th>Papel</th><th>Qué hace</th></tr>
<tr><td>🧑‍🚀 <b>Dirección de misión</b></td><td>Organiza al equipo, vigila el tiempo y comprueba la lista de lanzamiento.</td></tr>
<tr><td>💻 <b>Programación</b></td><td>Construye los programas en MicroBlocks y los prueba.</td></tr>
<tr><td>🔧 <b>Ingeniería</b></td><td>Conecta los sensores, monta la lata y fabrica el paracaídas.</td></tr>
<tr><td>📡 <b>Estación de tierra</b></td><td>Prepara la placa receptora y el portátil, y vigila que lleguen los datos.</td></tr>
<tr><td>📊 <b>Ciencia y datos</b></td><td>Apunta las mediciones, hace las gráficas y saca conclusiones.</td></tr>
</table></div>
<h2>El diario de misión</h2>
<p>Cada equipo lleva un cuaderno (o un documento compartido) donde apunta, en cada sesión:</p>
<ul>
<li>La fecha y quién ha hecho cada papel.</li>
<li>Qué queríamos conseguir y qué ha pasado de verdad.</li>
<li>Los <b>errores</b> que hemos encontrado y cómo los hemos arreglado (¡los ingenieros también se equivocan!).</li>
<li>Fotos o dibujos del montaje.</li>
<li>Una pregunta para la próxima sesión.</li>
</ul>
<div class="caja prof"><h3>Para el profesorado</h3><p>El diario es el mejor instrumento de evaluación del proceso. En <a href="../docentes/evaluacion.html">Evaluación</a> tienes una rúbrica sencilla basada en él.</p></div>
'''
    },
    {
        'slug': 'seguridad',
        'titulo': 'Seguridad ante todo',
        'desc': 'Normas para trabajar con electrónica, baterías y lanzamientos.',
        'html': '''
<div class="caja aviso"><h3>Normas del equipo</h3>
<ul>
<li>Los <b>lanzamientos</b> los hace siempre una persona adulta. Nadie se asoma a ventanas ni sube a sitios altos.</li>
<li>Debajo de la zona de caída <b>no hay nadie</b>. Marcad la zona con conos o cinta.</li>
<li>Conecta y desconecta los cables <b>con la placa apagada</b> (sin USB ni batería).</li>
<li>La <b>batería</b> no se pincha, no se dobla y no se deja al sol. Si se calienta o se hincha, avisa a tu profesor o profesora.</li>
<li>Si algo huele a quemado o se calienta mucho, desconéctalo enseguida.</li>
<li>Nada de agua ni bebidas cerca de la electrónica.</li>
<li>Los cables y herramientas vuelven a su caja al terminar.</li>
</ul></div>
<h2>¿Por qué usamos 3,3 voltios?</h2>
<p>La placa funciona a <b>3,3 V</b>. Algunos sensores también aceptan 5 V, pero si por error llega más voltaje del que soporta la placa a una de sus patas, se puede estropear. Por eso, en la shield dejamos siempre el selector en <b>3,3 V</b> (lo verás en <a href="../material/shield.html">La shield</a>).</p>
'''
    },
]

SECCION = {
    'id': 'empezar', 'num': '01', 'titulo': 'Para empezar', 'corto': 'Empezar',
    'desc': 'Qué es un CanSat, cuál es la misión, cómo se organiza el equipo y las normas de seguridad.',
    'intro': f'<p>Antes de tocar cables, conoce el reto. En esta sección descubrirás qué es un CanSat, qué tiene que conseguir el tuyo y cómo vais a trabajar en equipo. Programaremos con {chip("ctl", "bloques")} de MicroBlocks.</p>',
    'paginas': PAGINAS,
}
