"""Contenido del área de administración: kit de formación para docentes y alumnado.

Se cifra al generar la web (ver build.py y cifra.mjs). Los enlaces son relativos a /admin/.
"""

PORTADA = '''
<div class="adm-nav">
<a href="#adm-docentes">Formación docente</a><a href="#adm-alumnado">Plan con alumnado</a><a href="#adm-estudiar">Qué estudiar</a>
<a href="#adm-demos">Demostraciones</a><a href="#adm-errores">Errores comunes</a><a href="#adm-preparar">Preparación</a>
<a href="#adm-proyectar">Guion para proyectar</a><a href="#adm-evaluar">Evaluar la formación</a>
</div>
<p class="lead">Todo lo necesario para dar una formación de <b>CanSat Explorer</b>: a profesorado (3 sesiones, 6 horas) o directamente al alumnado (12 sesiones). Cada bloque indica qué enseñar, qué mostrar y qué deben hacer los participantes.</p>
'''

DOCENTES = '''
<h2 id="adm-docentes">1 · Formación para docentes (3 sesiones × 2 h)</h2>
<p>Pensada para profesorado de Primaria sin experiencia en programación. Se trabaja por parejas, con una placa por pareja. Al final cada pareja tiene un CanSat que mide, guarda y envía datos.</p>

<details class="adm-ses" open><summary><b>Sesión 1 · MicroBlocks y la placa</b> <span>120 min</span></summary>
<div class="tabla"><table><tr><th>Min</th><th>Qué se hace</th><th>Qué muestra el formador</th></tr>
<tr><td>0-15</td><td>Bienvenida. ¿Qué es un CanSat? Vídeo o animación de la misión.</td><td><a href="../desafio/que-es-un-cansat.html">¿Qué es un CanSat?</a> y <a href="../desafio/desafio-esero.html">El desafío ESERO</a></td></tr>
<tr><td>15-30</td><td>Abrir MicroBlocks, conectar la placa, actualizar firmware si hace falta.</td><td><a href="../microblocks/abrir-y-conectar.html">Abrir y conectar</a> · <a href="../microblocks/firmware.html">Firmware</a></td></tr>
<tr><td>30-45</td><td>Recorrido por la ventana. Clic en bloques sueltos para ver qué pasa.</td><td><a href="../microblocks/la-ventana.html">La ventana</a></td></tr>
<tr><td>45-90</td><td>Retos 1, 2 y 3 (hola, cuenta atrás, botones).</td><td>Proyectar la solución solo cuando la mayoría lo intente.</td></tr>
<tr><td>90-110</td><td>Reto 4: el termómetro. Primera gráfica.</td><td>Calentar el sensor con los dedos y ver subir la línea.</td></tr>
<tr><td>110-120</td><td>Guardar el proyecto (.ubp). Dudas.</td><td><a href="../microblocks/guardar-y-abrir.html">Guardar y abrir</a></td></tr>
</table></div>
<p><b>Mensaje clave:</b> en MicroBlocks no hay que «descargar»; todo pasa en vivo y el programa se queda en la placa.</p>
</details>

<details class="adm-ses"><summary><b>Sesión 2 · Sensores, datos y la shield</b> <span>120 min</span></summary>
<div class="tabla"><table><tr><th>Min</th><th>Qué se hace</th><th>Qué muestra el formador</th></tr>
<tr><td>0-15</td><td>Repaso: variables, bucles, eventos. Pósits de conceptos.</td><td><a href="../microblocks/bloques-mas-usados.html">Los bloques que más se usan</a></td></tr>
<tr><td>15-40</td><td>Sensor de luz y detector de caída (acelerómetro).</td><td>Dejar caer la placa sobre un cojín y ver el pico en la gráfica.</td></tr>
<tr><td>40-70</td><td>Montar la shield, conectar DHT22 (P1) y BMP280 (I2C).</td><td><a href="../placa/shield.html">Shield</a> · esquema de conexiones proyectado</td></tr>
<tr><td>70-100</td><td>Barómetro: presión y altura. Subir y bajar la placa por la escalera.</td><td>Demostración de la jeringa (ver demostraciones).</td></tr>
<tr><td>100-120</td><td>Caja negra: guardar datos en un archivo y exportarlos a CSV.</td><td>Abrir el CSV en una hoja de cálculo.</td></tr>
</table></div>
<p><b>Mensaje clave:</b> la altura no se mide directamente; se calcula a partir de la presión (unos 8 m por cada hPa cerca del suelo).</p>
</details>

<details class="adm-ses"><summary><b>Sesión 3 · Construir, comunicar y lanzar</b> <span>120 min</span></summary>
<div class="tabla"><table><tr><th>Min</th><th>Qué se hace</th><th>Qué muestra el formador</th></tr>
<tr><td>0-25</td><td>Mensajes WiFi entre dos placas (punto de acceso + grupo).</td><td><a href="../cansat/mensajes-wifi.html">Mensajes WiFi</a>. Cambiar el nombre de red por pareja.</td></tr>
<tr><td>25-45</td><td>Telemetría: enviar temperatura y altura a la estación de tierra.</td><td><a href="../cansat/telemetria.html">Telemetría</a></td></tr>
<tr><td>45-75</td><td>Meter todo en la lata, fabricar el paracaídas.</td><td><a href="../cansat/estructura.html">Estructura</a> · <a href="../cansat/paracaidas.html">Paracaídas</a></td></tr>
<tr><td>75-100</td><td>Lanzamiento simulado: soltar desde una ventana o grada (≥ 4 m).</td><td>Lista de comprobación del día del lanzamiento.</td></tr>
<tr><td>100-120</td><td>Analizar el vuelo y contar la misión. Cómo llevarlo al aula.</td><td><a href="../cansat/analizador.html">Analizador</a> · <a href="../docentes/temporalizacion.html">Temporalización</a></td></tr>
</table></div>
</details>
'''

ALUMNADO = '''
<h2 id="adm-alumnado">2 · Plan con alumnado (12 sesiones de 50-60 min)</h2>
<div class="tabla"><table><tr><th>Sesión</th><th>Contenido</th><th>Producto final</th><th>Roles</th></tr>
<tr><td>1</td><td>El desafío CanSat. Formar equipos y elegir nombre.</td><td>Misión del equipo escrita</td><td>Asignar roles (programador/a, ingeniero/a, científico/a, comunicador/a)</td></tr>
<tr><td>2</td><td>Conocer MicroBlocks. Retos 1-2.</td><td>Nombre del equipo en la pantalla</td><td>Rotar el teclado cada 10 min</td></tr>
<tr><td>3</td><td>Retos 3-4: botones y termómetro.</td><td>Termómetro que avisa del calor</td><td></td></tr>
<tr><td>4</td><td>Gráficas en directo y sensor de luz.</td><td>Captura de una gráfica explicada</td><td></td></tr>
<tr><td>5</td><td>Detector de caída.</td><td>Alarma de caída</td><td></td></tr>
<tr><td>6</td><td>Shield y DHT22.</td><td>Tabla de humedad del aula</td><td>Ingeniería conecta, ciencia anota</td></tr>
<tr><td>7</td><td>BMP280 y altura.</td><td>Altura de la escalera medida</td><td></td></tr>
<tr><td>8</td><td>Caja negra (archivo CSV).</td><td>Datos en hoja de cálculo</td><td></td></tr>
<tr><td>9</td><td>Mensajes WiFi y telemetría.</td><td>Estación de tierra recibiendo</td><td></td></tr>
<tr><td>10</td><td>Estructura y paracaídas.</td><td>CanSat montado y pesado</td><td>Ingeniería lidera</td></tr>
<tr><td>11</td><td>Pruebas y lanzamiento.</td><td>Datos del vuelo</td><td>Lista de comprobación en voz alta</td></tr>
<tr><td>12</td><td>Análisis y presentación.</td><td>Póster o presentación de 3 min</td><td>Comunicación lidera</td></tr>
</table></div>
<p class="hint">Si hay menos tiempo, junta las sesiones 4-5 y 6-7. Lo imprescindible: termómetro, barómetro, caja negra, paracaídas y lanzamiento.</p>
'''

ESTUDIAR = '''
<h2 id="adm-estudiar">3 · Qué estudiar como docente</h2>
<div class="dos">
<div class="caja"><h3>Presión y altura</h3><p>El aire pesa. Al subir hay menos aire encima y la presión baja: unos 12 hPa cada 100 m cerca del suelo (≈ 8,3 m por hPa). A nivel del mar ≈ 1013 hPa. El BMP280 da la presión en pascales (1 hPa = 100 Pa).</p></div>
<div class="caja"><h3>Temperatura y humedad</h3><p>El DHT22 mide la temperatura del aire y la humedad relativa (% de vapor respecto al máximo posible a esa temperatura). Es lento: una lectura cada 2 s como mucho.</p></div>
<div class="caja"><h3>Velocidad de caída</h3><p>Con paracaídas el CanSat alcanza enseguida una velocidad constante (velocidad límite). Velocidad = altura perdida ÷ tiempo. Buscamos entre 1 y 11 m/s en el desafío; en el aula, unos 3-5 m/s.</p></div>
<div class="caja"><h3>I2C y pines</h3><p>El BMP280 usa dos cables de datos (SDA y SCL) compartidos con los sensores de la placa: se conecta a los pines I2C de la shield. El DHT22 usa un solo pin digital (P1).</p></div>
<div class="caja"><h3>WiFi en MicroBlocks</h3><p>La estación de tierra crea un punto de acceso; el CanSat se conecta y envía mensajes cortos (pares «letra = número») con la biblioteca WiFi Radio. Cada equipo usa su propio nombre de red y grupo para no mezclarse.</p></div>
<div class="caja"><h3>Datos y CSV</h3><p>Un CSV es una tabla en texto: cada línea una medida, separadas por comas. Se abre con cualquier hoja de cálculo para hacer gráficas.</p></div>
</div>
<h3>Preguntas que suele hacer el alumnado</h3>
<div class="tabla"><table><tr><th>Pregunta</th><th>Respuesta sencilla</th></tr>
<tr><td>¿Por qué no llega al espacio?</td><td>Es un satélite de práctica: hace lo mismo que uno real pero en un vuelo corto y seguro.</td></tr>
<tr><td>¿Por qué la altura sale negativa?</td><td>Porque está por debajo del punto donde pusimos la altura de referencia (cero).</td></tr>
<tr><td>¿Por qué cambia la altura si no muevo la placa?</td><td>La presión del aire cambia un poco con el tiempo y con las corrientes: el sensor es muy sensible.</td></tr>
<tr><td>¿Por qué no hay decimales?</td><td>MicroBlocks usa números enteros; por eso medimos en centímetros y milisegundos.</td></tr>
<tr><td>¿Se puede usar con el móvil?</td><td>La estación de tierra necesita un ordenador con Chrome o Edge.</td></tr>
</table></div>
'''

DEMOS = '''
<h2 id="adm-demos">4 · Demostraciones para clase</h2>
<div class="dos">
<div class="caja"><h3>🧪 La jeringa</h3><p>Mete la placa con el BMP280 en un bote hermético con una jeringa grande conectada por un tubo. Tira del émbolo: la presión baja y la «altura» sube. Empuja: baja.</p></div>
<div class="caja"><h3>🏢 La escalera</h3><p>Pon la altura de referencia en la planta baja y sube un piso con la placa conectada a un portátil. Cada planta son unos 3 m: compáralo con la medida.</p></div>
<div class="caja"><h3>🪂 Con y sin paracaídas</h3><p>Suelta dos latas iguales desde la misma altura, una con paracaídas. Cronometrad la caída y calculad la velocidad.</p></div>
<div class="caja"><h3>🌡️ El aliento</h3><p>Echa el aliento sobre el DHT22: la humedad y la temperatura suben en segundos. Ideal para la primera gráfica.</p></div>
<div class="caja"><h3>📡 La red humana</h3><p>Sin ordenador: el alumnado hace de CanSat y estación de tierra pasándose tarjetas «T=18», «A=420». ¿Qué pasa si dos equipos usan el mismo grupo?</p></div>
<div class="caja"><h3>💥 El huevo</h3><p>Reto extra: proteger un huevo dentro de la lata al caer. Introduce el diseño de la estructura.</p></div>
</div>
'''

ERRORES = '''
<h2 id="adm-errores">5 · Errores comunes y cómo resolverlos</h2>
<div class="tabla"><table><tr><th>Síntoma</th><th>Causa probable</th><th>Solución</th></tr>
<tr><td>No conecta (el botón no se pone verde)</td><td>Cable solo de carga, navegador no compatible o falta driver</td><td>Usar cable de datos, Chrome/Edge, instalar driver CH340/CP210x</td></tr>
<tr><td>Faltan bloques</td><td>Biblioteca sin cargar</td><td>Añadir biblioteca (micro:STEAMakers, DHT, BMX280, WiFi Radio)</td></tr>
<tr><td>«bmp280 conectado» es falso</td><td>Cables SDA/SCL cruzados o sin alimentación</td><td>Revisar SDA con SDA, SCL con SCL, 3V3 y GND</td></tr>
<tr><td>El DHT22 da 0</td><td>Pin equivocado o leer demasiado rápido</td><td>Usar P1 y esperar 2 s entre lecturas</td></tr>
<tr><td>La estación no recibe</td><td>Distinto grupo WiFi o el CanSat no se conectó</td><td>Mismo nombre de red, contraseña (≥ 8 caracteres) y grupo</td></tr>
<tr><td>Con batería no hace nada</td><td>Batería baja o guion sin «al empezar»</td><td>Cargar, comprobar el interruptor, usar «al empezar»</td></tr>
<tr><td>El archivo CSV está vacío</td><td>No se cerró el archivo o se apagó antes</td><td>Esperar al pitido de aterrizaje antes de apagar</td></tr>
<tr><td>Se borró el programa de otro equipo</td><td>Se cambió de placa con el proyecto abierto</td><td>Guardar .ubp con el nombre del equipo; «Recupera proyecto de la placa»</td></tr>
</table></div>
'''

PREPARAR = '''
<h2 id="adm-preparar">6 · Preparación (lista de comprobación)</h2>
<div class="dos">
<div><h3>Una semana antes</h3><ul class="list-check" data-lista="adm-semana">
<li><label><input type="checkbox"> Una placa micro:STEAMakers por pareja (+2 de reserva)</label></li>
<li><label><input type="checkbox"> Firmware de MicroBlocks actualizado en todas</label></li>
<li><label><input type="checkbox"> Shields, DHT22, BMP280 y cables dupont revisados</label></li>
<li><label><input type="checkbox"> Baterías cargadas y portapilas</label></li>
<li><label><input type="checkbox"> Latas, cartulina, bolsas de plástico, hilo y cinta para paracaídas</label></li>
<li><label><input type="checkbox"> Ordenadores con Chrome o Edge y acceso a microblocks.fun</label></li>
<li><label><input type="checkbox"> Permiso para usar una ventana, grada o escalera para el lanzamiento</label></li>
</ul></div>
<div><h3>El día de la sesión</h3><ul class="list-check" data-lista="adm-dia">
<li><label><input type="checkbox"> Placas numeradas y etiquetadas por pareja</label></li>
<li><label><input type="checkbox"> Nombres de red WiFi asignados (CAN1, CAN2…) en la pizarra</label></li>
<li><label><input type="checkbox"> Proyector con esta web abierta</label></li>
<li><label><input type="checkbox"> Kit de demostraciones (jeringa, bote, cronómetro)</label></li>
<li><label><input type="checkbox"> Hoja de cálculo preparada para el CSV</label></li>
</ul></div>
</div>
'''

PROYECTAR = '''
<h2 id="adm-proyectar">7 · Guion para proyectar</h2>
<p>Páginas en el orden en que conviene mostrarlas. Pulsa <b>F11</b> para pantalla completa.</p>
<ol class="pasos">
<li><a href="../index.html">Portada</a> · <a href="../desafio/que-es-un-cansat.html">¿Qué es un CanSat?</a> (animación de la misión)</li>
<li><a href="../desafio/desafio-esero.html">El desafío ESERO</a> · <a href="../desafio/el-equipo.html">El equipo</a></li>
<li><a href="../microblocks/que-es-microblocks.html">¿Qué es MicroBlocks?</a> · <a href="../microblocks/la-ventana.html">La ventana</a></li>
<li><a href="../placa/conoce-la-placa.html">Conoce la placa</a> · <a href="../placa/shield.html">La shield</a></li>
<li><a href="../placa/bmp280.html">BMP280</a> (abrir los pósits) · <a href="../placa/dht22.html">DHT22</a></li>
<li><a href="../cansat/mensajes-wifi.html">Mensajes WiFi</a> (animación) · <a href="../cansat/telemetria.html">Telemetría</a></li>
<li><a href="../cansat/paracaidas.html">Paracaídas</a> (calculadora) · <a href="../cansat/dia-del-lanzamiento.html">Día del lanzamiento</a></li>
<li><a href="../cansat/analizador.html">Analizador</a> con los datos de ejemplo</li>
</ol>
'''

EVALUAR = '''
<h2 id="adm-evaluar">8 · Evaluar la formación</h2>
<p>Preguntas para el cuestionario final (escala 1-4 y una abierta):</p>
<ol>
<li>Sé conectar la placa y cargar las bibliotecas sin ayuda.</li>
<li>Puedo explicar a mi alumnado qué mide el BMP280 y cómo se calcula la altura.</li>
<li>Sé guardar datos en un archivo y abrirlos en una hoja de cálculo.</li>
<li>Me veo capaz de hacer un lanzamiento con mi clase.</li>
<li>¿Qué necesitarías para llevar CanSat Explorer a tu centro?</li>
</ol>
<p>Para evaluar al alumnado usa la <a href="../docentes/evaluacion.html">rúbrica de evaluación</a>.</p>
'''

CONTENIDO = PORTADA + DOCENTES + ALUMNADO + ESTUDIAR + DEMOS + ERRORES + PREPARAR + PROYECTAR + EVALUAR
