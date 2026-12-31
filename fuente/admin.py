"""Contenido del área de administración: kit de formación para docentes y alumnado.

Se cifra al generar la web (ver build.py y cifra.mjs). Los enlaces son relativos a /admin/.
"""

PORTADA = '''
<div class="adm-nav">
<a href="#adm-docentes">Curso de 6 h</a><a href="#adm-herramientas">Herramientas</a><a href="#adm-evaluar">Evaluación</a><a href="#adm-alumnado">Plan con alumnado</a>
<a href="#adm-estudiar">Qué estudiar</a><a href="#adm-demos">Demostraciones</a><a href="#adm-errores">Errores comunes</a><a href="#adm-preparar">Preparación</a><a href="#adm-proyectar">Guion para proyectar</a><a href="#adm-notas">Notas técnicas</a><a href="#adm-editar">Editar la web</a>
</div>
<p class="lead">Todo lo necesario para dar una formación de <b>CanSat Explorer</b>: a profesorado (curso de 6 horas: electrónica y programación, diseño 3D de la lata y costura del paracaídas) o directamente al alumnado (12 sesiones). Cada bloque indica qué enseñar, qué mostrar y qué deben hacer los participantes.</p>
'''

import curso  # noqa: E402

DOCENTES = curso.html()

ALUMNADO = '''
<h2 id="adm-alumnado">4 · Plan con alumnado (12 sesiones de 50-60 min)</h2>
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
<h2 id="adm-estudiar">5 · Qué estudiar como docente</h2>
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
<h2 id="adm-demos">6 · Demostraciones para clase</h2>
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
<h2 id="adm-errores">7 · Errores comunes y cómo resolverlos</h2>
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
<h2 id="adm-preparar">8 · Preparación (lista de comprobación)</h2>
<div class="dos">
<div><h3>Una semana antes</h3><ul class="list-check" data-lista="adm-semana">
<li><label><input type="checkbox"> Una placa micro:STEAMakers por pareja (+2 de reserva)</label></li>
<li><label><input type="checkbox"> Firmware de MicroBlocks actualizado en todas</label></li>
<li><label><input type="checkbox"> Shields, DHT22, BMP280 y cables dupont revisados</label></li>
<li><label><input type="checkbox"> Baterías cargadas y portapilas</label></li>
<li><label><input type="checkbox"> Una lata impresa por pareja con los modelos de Pablo Moraga (de 2 a 4 horas cada una)</label></li>
<li><label><input type="checkbox"> Tela ripstop, hilo de poliéster, cordón, emerillones y máquinas de coser o agujas</label></li>
<li><label><input type="checkbox"> Patrones de gajos impresos a tamaño real y comprobados con la regla</label></li>
<li><label><input type="checkbox"> Calibres, báscula de cocina y ordenadores con layerling probado</label></li>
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
<h2 id="adm-proyectar">9 · Guion para proyectar</h2>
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

CONTENIDO = PORTADA + DOCENTES + ALUMNADO + ESTUDIAR + DEMOS + ERRORES + PREPARAR + PROYECTAR

NOTAS = '''
<h2 id="adm-notas">10 · Notas técnicas (diciembre 2026)</h2>
<p class="lead">Resumen de la revisión de fuentes y de las decisiones tomadas al añadir microSD, GPS, LoRa y el conexionado. Para estudiar con calma y comprobar con el material real.</p>

<h3>Mapa de pines de la micro:STEAMakers (comprobado)</h3>
<div class="tabla"><table><tr><th>Pin</th><th>GPIO</th><th>Uso</th></tr>
<tr><td>P0</td><td>12</td><td>Strapping del ESP32: evitar</td></tr>
<tr><td>P1</td><td>14</td><td>DHT22</td></tr>
<tr><td>P2</td><td>32</td><td>Libre (ADC1, el único analógico libre)</td></tr>
<tr><td>P3</td><td>13</td><td>Matriz 5×5 (datos WS2812)</td></tr>
<tr><td>P4</td><td>27</td><td>Táctil de la placa</td></tr>
<tr><td>P5 · P11</td><td>0 · 17</td><td>Botones A y B. P11 es además el TX del puerto serie en MicroBlocks</td></tr>
<tr><td>P6</td><td>2</td><td>Strapping: evitar</td></tr>
<tr><td>P7 · P8 · P10 · P12</td><td>25 · 4 · 26 · 15</td><td>Libres (P10 y P12 reservados para LoRa RST y NSS)</td></tr>
<tr><td>P9</td><td>16</td><td>RX del puerto serie de MicroBlocks: GPS</td></tr>
<tr><td>P13-P16</td><td>18 · 19 · 23 · 5</td><td>SPI de la microSD (SCK, MISO, MOSI, CS) = conector SPI de la shield</td></tr>
<tr><td>P19 · P20</td><td>22 · 21</td><td>I2C (BMP280, OLED, AHT20 y MPU6050 internos)</td></tr>
<tr><td>—</td><td>33 · 35 · 36 · 39</td><td>Zumbador, micrófono, medidor de energía, luz (34-39 solo entrada)</td></tr>
</table></div>
<p class="hint">Fuentes: código del firmware de MicroBlocks (<code>vm/ioPrims.cpp</code>: «UART: edge connector pins 9 (RX) and 11 (TX)» para micro:STEAMakers), documentación de Federico Coca (pines y microSD) y <code>cansat.py</code>.</p>

<h3>microSD</h3>
<ul>
<li><b>MicroBlocks no tiene soporte de tarjeta SD.</b> La biblioteca Files dice textualmente que trabaja con LittleFS en ESP8266/ESP32, y en <code>vm/filePrims.cpp</code> no hay llamadas a SD. La caja negra en MicroBlocks sigue en la memoria flash interna. Democratizando CanSat graba en microSD con steamakersblocks/ArduinoBlocks (C++) y su ESP32 STEAMakers.</li>
<li><b>MicroPython sí:</b> <code>machine.SDCard(slot=2, sck=18, miso=19, mosi=23, cs=5)</code> y <code>os.mount(..., '/sd')</code>. Añadidas <code>sd_monta()</code> y <code>nuevo_archivo()</code> a <code>cansat.py</code>. <b>Por probar con la placa real.</b></li>
<li>Tarjeta ≤ 32 GB en FAT32. Introducir y sacar con la placa apagada. <code>f.flush()</code> tras cada línea.</li>
</ul>

<h3>GPS Keyestudio KS0319</h3>
<ul>
<li>NEO-7M, 3,3-5 V, 40 mA, UART 9600 baudios, 1 Hz, NMEA, antena cerámica + SMA, ~2,5 m, solo exterior. Patas VCC, GND, TXD, RXD, PPS.</li>
<li>Conexión: VCC→V, GND→G, TXD→S en la fila 9. RXD sin conectar (solo escuchamos). Con el puerto serie abierto, el botón B (P11 = TX) no se debe pulsar.</li>
<li>No hay biblioteca GPS oficial en MicroBlocks (sí la «GPS-NEO7M» que cita Democratizando, no publicada en el repositorio oficial). Se ha programado con bloques básicos: <code>serial open</code>, <code>serial read</code>, <code>convert … to string</code>, <code>find</code>, <code>copy … from … to</code>, <code>split … by</code>. Se busca la frase GGA y se guardan latitud y longitud como texto (MicroBlocks no tiene decimales). <b>Por probar con el módulo real</b>: comprobar que el módulo envía <code>$GPGGA</code> o <code>$GNGGA</code> (el código acepta los dos) y que el búfer no se desborda.</li>
<li>MicroPython: clase <code>GPS</code> en <code>cansat.py</code> con <code>UART(2, 9600, rx=16, tx=4)</code>; tx en P8 sin cable para no chocar con el botón B.</li>
</ul>

<h3>LoRa</h3>
<ul>
<li>Viable en hardware: SX1276/RFM95 868 MHz a 3,3 V. SCK/MISO/MOSI compartidos con la microSD (bus SPI), NSS→P12, RST→P10, DIO0 sin conectar (o P7).</li>
<li>Software: biblioteca de MicroBlocks de Toni Hortal (CC BY-NC-SA 4.0, en catalán), pensada para la ESP32 STEAMakers con su módulo enchufable (usa IO27 e IO14 en esa placa). <b>Pendiente:</b> ver si permite elegir NSS y RST; si no, adaptar la biblioteca. Probar alcance en el patio.</li>
<li>Recomendación: WiFi en Primaria; LoRa como ampliación de club o Secundaria (enlazar con CanSat IoT de Democratizando: LoRa + MQTT en HiveMQ + panel web).</li>
</ul>

<h3>Mejoras de programación aplicadas</h3>
<ol>
<li>Archivo nuevo por encendido (<code>vuelo</code> + (número de archivos + 1) + <code>.csv</code>): un reinicio en vuelo ya no borra los datos (antes se usaba «borra archivo»).</li>
<li>Periodo fijo: <code>siguiente += 1000</code> y «espera hasta que cronómetro ≥ siguiente» (idea de Democratizando).</li>
<li>Presión en la caja negra y en el programa final (misión primaria ESERO: temperatura y presión).</li>
<li>Programa final: una línea CSV por envío con <code>wifi send string</code>, en lugar de tres pares; la estación la divide con <code>split … by ,</code> y la guarda en <code>tierra1.csv…</code>.</li>
<li>El analizador ignora las columnas <code>lat</code>, <code>lon</code> y convierte la presión de Pa a hPa.</li>
</ol>

<h3>Ideas pendientes (no aplicadas)</h3>
<ul>
<li><b>ESP-NOW (enero 2027)</b>: añadida la página «Enviar con ESP-NOW» (MicroPython): programa final del CanSat, estación que guarda <code>tierra1.csv</code> y reto de alcance con RSSI. <code>radio_inicia()</code> admite <code>canal</code> y <code>largo_alcance</code>; <code>radio_senal()</code> da el RSSI. Probado solo con módulos simulados: <b>falta probar con dos placas</b>, el modo LR y el alcance real con la lata cerrada. <b>Con bloques:</b> la biblioteca oficial «ESP Now» v1.3 está en la rama dev de MicroBlocks, o sea, en la versión <b>pilot</b> (microblocks.fun/run-pilot), con firmware pilot. Programas en <code>mb_nuevos.py</code> (ESPNOW_CANSAT, ESPNOW_TIERRA, ALCANCE_*); sus paneles abren el editor pilot (<code>panel(..., editor='run-pilot')</code>). La biblioteca y sus traducciones se copiaron en <code>microblocks/bibliotecas</code> y <code>es.po</code>. Cuando pase a la versión normal, quitar <code>editor='run-pilot'</code> y los avisos. La biblioteca no da RSSI: el reto con bloques mide el porcentaje de perdidos. WiFi Radio usa UDP sobre una red WiFi.</li>
<li><b>JSON con claves cortas</b> (Democratizando y Toni Hortal): útil con LoRa y MQTT; en WiFi Radio el CSV basta y es más fácil para Primaria.</li>
<li><b>CanSat IoT</b>: la estación de tierra publicaría en MQTT (biblioteca oficial MQTT de MicroBlocks) y el panel web se suscribiría. Encaja como reto 13 de ampliación.</li>
<li><b>Comprobar si hay sensor</b> al arrancar (<code>bmp280 connected</code>) y avisar en la pantalla.</li>
<li>Guía de MicroBlocks de Federico Coca: bloques «m:s» de la biblioteca de Joan Guillén, sonidos y BLE Scanner. Nuestros retos ya usan esa biblioteca.</li>
<li>CanSat Zero (ESERO, 14-18 años): su reto del paracaídas con bolsa de basura (octógono doblado) es una alternativa barata al de tela cosida.</li>
</ul>
'''

EDITAR = '''
<h2 id="adm-editar">11 · Cómo editar la web a mano sin romper nada</h2>
<p class="lead">La web se <b>genera</b>: los textos están en la carpeta <code>fuente</code> y el programa <code>fuente/build.py</code> fabrica las páginas de <code>docs</code>, que es lo que publica GitHub Pages. Si cambias algo en <code>docs</code> a mano, se perderá la próxima vez que se genere.</p>
<h3>Dónde está cada cosa</h3>
<div class="tabla"><table><tr><th>Quiero cambiar…</th><th>Archivo</th></tr>
<tr><td>Textos de la placa, la shield, sensores y lista de material</td><td><code>fuente/s_material.py</code></td></tr>
<tr><td>Retos 1 a 12 (pasos, pistas, ciencia)</td><td><code>fuente/s_programas.py</code></td></tr>
<tr><td>Estructura, paracaídas, programa final, estación de tierra</td><td><code>fuente/s_mision.py</code></td></tr>
<tr><td>microSD, GPS, LoRa, conexionado, fuentes y créditos</td><td><code>fuente/s_ampliacion.py</code> (los dos idiomas juntos: <code>t('español', 'English')</code>)</td></tr>
<tr><td>Programas de MicroBlocks de las soluciones</td><td><code>fuente/mb_retos.py</code> y <code>fuente/mb_nuevos.py</code></td></tr>
<tr><td>Los pósits «Tip»</td><td><code>fuente/posit.py</code></td></tr>
<tr><td>Esta área de administración</td><td><code>fuente/admin.py</code> y <code>fuente/curso.py</code></td></tr>
<tr><td>La versión inglesa</td><td>Los mismos nombres dentro de <code>fuente/en/</code></td></tr>
<tr><td>Fotos e imágenes</td><td><code>fuente/estatico/img/</code></td></tr>
</table></div>
<h3>Paso a paso (con Visual Studio Code)</h3>
<ol class="pasos">
<li>Abre la carpeta del proyecto en <b>Visual Studio Code</b> (Archivo → Abrir carpeta).</li>
<li>Pulsa <b>Ctrl + Mayús + F</b> y escribe una frase de la página que quieres cambiar: te dice en qué archivo y línea está.</li>
<li>Cambia <b>solo el texto</b>. Respeta todo lo que hay alrededor: las comillas <code>'</code>, las etiquetas <code>&lt;b&gt;</code>, <code>&lt;p&gt;</code>… y las llaves <code>{ }</code>.</li>
<li>Guarda (Ctrl + S) y, en la terminal (Ver → Terminal), escribe <code>python fuente/build.py</code>. Debe terminar con «OK: … páginas».</li>
<li>Abre <code>docs/index.html</code> en el navegador y comprueba el cambio.</li>
<li>Publica con <b>GitHub Desktop</b>: escribe un resumen del cambio, <i>Commit to main</i> y <i>Push origin</i>. En un par de minutos está en la web.</li>
</ol>
<h3>Cambiar una imagen</h3>
<ol class="pasos">
<li>Busca el nombre de la imagen en la carpeta <code>fuente/estatico/img/</code>.</li>
<li>Sustitúyela por la tuya <b>con el mismo nombre y formato</b> (y, si puede ser, el mismo tamaño en píxeles).</li>
<li>Genera la web y publica como arriba.</li>
</ol>
<p class="hint">El <b>buscador</b> (la lupa de arriba, o la tecla <kbd>/</kbd>) se actualiza solo: <code>build.py</code> crea <code>js/indice-busqueda.js</code> con el texto de todas las páginas cada vez que generas la web.</p>
<p class="hint">Los dibujos de componentes (placa, sensores, conexionado) no son imágenes: son código en <code>fuente/ilustraciones.py</code>. Las imágenes de bloques de MicroBlocks se fabrican con <code>herramientas/renderizar_microblocks.py</code>.</p>
<h3>Las cuatro reglas para no romper nada</h3>
<ul>
<li><b>Apóstrofos:</b> dentro de un texto entre comillas simples, usa el apóstrofo tipográfico <code>’</code> (no <code>'</code>), sobre todo en inglés: <i>don’t</i>.</li>
<li><b>Llaves:</b> no borres nada entre <code>{</code> y <code>}</code>: ahí se meten dibujos y programas. Si necesitas escribir una llave de verdad, ponla doble: <code>{{</code>.</li>
<li><b>Los dos idiomas:</b> si cambias un texto en español, cámbialo también en <code>fuente/en/</code>.</li>
<li><b>Si algo falla:</b> el programa dice el archivo y la línea. Para deshacer todo lo que no has publicado: en GitHub Desktop, botón derecho sobre el archivo → <i>Discard changes</i>.</li>
</ul>
<h3>¿Y desde la web de GitHub?</h3>
<p>Se puede editar un archivo de <code>fuente</code> con el lápiz ✏️ de GitHub, pero después hay que generar la web en un ordenador. Se puede automatizar con una «GitHub Action» que ejecute <code>build.py</code> cada vez que cambies algo: así bastaría con editar en la web de GitHub.</p>
'''

CONTENIDO = CONTENIDO + NOTAS + EDITAR
