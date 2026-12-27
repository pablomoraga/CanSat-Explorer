from bloques import chip, programa, guion, hat, cmd, c_blk, s, n, m, rep, bool_, col, v

IDE_SVG = '''<svg viewBox="0 0 680 360" role="img" aria-label="Esquema de la ventana de MicroBlocks: barra superior con conexión USB y botones de empezar y parar, categorías a la izquierda, paleta de bloques en el centro y área de programación a la derecha">
<g font-family="system-ui,sans-serif" font-size="13" fill="#141d33">
<rect x="10" y="10" width="660" height="320" rx="10" fill="#fff" stroke="#141d33" stroke-width="2"/>
<rect x="10" y="10" width="660" height="40" rx="10" fill="#3b4250"/><rect x="10" y="40" width="660" height="10" fill="#3b4250"/>
<circle cx="40" cy="30" r="11" fill="#2fb44a"/><path d="M35 30h10M40 25v10" stroke="#fff" stroke-width="2"/>
<rect x="64" y="20" width="20" height="20" rx="4" fill="#5b6475"/><rect x="92" y="20" width="20" height="20" rx="4" fill="#5b6475"/><rect x="120" y="20" width="20" height="20" rx="4" fill="#5b6475"/>
<circle cx="610" cy="30" r="11" fill="#e8483a"/><rect x="605" y="25" width="10" height="10" fill="#fff"/>
<circle cx="640" cy="30" r="11" fill="#2fb44a"/><path d="M636 24l9 6-9 6z" fill="#fff"/>
<rect x="10" y="50" width="120" height="280" fill="#eceff3"/>
<g font-size="12">''' + ''.join(
    f'<rect x="18" y="{60+i*26}" width="104" height="20" rx="4" fill="{c}"/><text x="26" y="{74+i*26}" fill="#fff" font-weight="700">{t}</text>'
    for i, (t, c) in enumerate([('Salida', '#3A73C9'), ('Entrada', '#B9479A'), ('Pines', '#7A57B8'), ('Control', '#D18C25'),
                                ('Operadores', '#4E9E3A'), ('Variables', '#D3732A'), ('Datos', '#C8443F')])) + '''
<rect x="18" y="250" width="104" height="22" rx="4" fill="#fff" stroke="#9aa6b8"/><text x="26" y="265" font-weight="700">+ Biblioteca</text>
</g>
<rect x="130" y="50" width="190" height="280" fill="#f6f7f9"/>
<g>''' + ''.join(f'<rect x="142" y="{66+i*34}" width="{w}" height="24" rx="6" fill="#D18C25"/>' for i, w in enumerate([120, 150, 96, 140, 110, 130])) + '''</g>
<rect x="320" y="50" width="350" height="280" fill="#fbfbfc"/>
<rect x="360" y="90" width="150" height="30" rx="14" fill="#D18C25"/><text x="372" y="110" fill="#fff" font-weight="700">al empezar</text>
<rect x="360" y="122" width="200" height="28" rx="5" fill="#4852BF"/><text x="372" y="141" fill="#fff" font-weight="700">anima el texto</text><rect x="476" y="128" width="72" height="16" rx="3" fill="#fff"/>
<rect x="520" y="230" width="120" height="34" rx="17" fill="#fff" stroke="#141d33"/><text x="534" y="252">di: «23»</text>
<g font-size="12" font-weight="700" fill="#ff5a36">
<text x="30" y="352">① Conexión USB</text><text x="150" y="352">② Categorías y paleta</text><text x="360" y="352">③ Área de programación</text><text x="560" y="352">④ Parar / empezar</text>
</g>
</g></svg>'''

PAGINAS = [
    {
        'slug': 'que-es-microblocks',
        'titulo': '¿Qué es MicroBlocks?',
        'desc': 'Un lenguaje de bloques que habla en directo con la placa.',
        'html': f'''
<p><b>MicroBlocks</b> es un programa gratuito para programar placas con <b>bloques de colores</b> que encajan como piezas de puzle. Funciona en el navegador y está en español.</p>
<h2>Su superpoder: es «en directo»</h2>
<p>En otros programas escribes el programa, lo envías a la placa y esperas. En MicroBlocks no: <b>haces clic en un bloque y la placa lo hace al momento</b>. Si cambias un número mientras el programa funciona, la placa cambia enseguida. Eso permite probar ideas muy rápido, como un científico que hace experimentos.</p>
{programa(guion(cmd("led", "anima el texto", s("¡Hola!"))))}
<p class="hint">Prueba: con la placa conectada, haz clic sobre este bloque en MicroBlocks y el mensaje recorrerá la pantalla de luces.</p>
<h2>Sus cuatro ideas clave</h2>
<div class="dos">
<div class="caja"><h3>⚡ En vivo</h3><p>No hay que descargar nada: cada cambio llega a la placa al instante. Haz clic en un bloque y se ejecuta.</p></div>
<div class="caja"><h3>🧑‍🤝‍🧑 Multitarea</h3><p>Varios guiones funcionan a la vez sin estorbarse: uno mide, otro envía los datos y otro vigila el aterrizaje.</p></div>
<div class="caja"><h3>🔋 Autónomo</h3><p>El programa queda guardado en la placa y sigue funcionando con la batería, sin ordenador. ¡Justo lo que necesita un satélite!</p></div>
<div class="caja"><h3>🔁 Portátil</h3><p>Los mismos bloques sirven para la micro:bit, la CoCube, la micro:STEAMakers y muchas otras placas.</p></div>
</div>
<h2>Un ejemplo con tres guiones a la vez</h2>
<p>El primero hace parpadear un punto (el CanSat está «vivo»), el segundo escribe la temperatura al pulsar A y el tercero pita cuando tapas el sensor de luz. Funcionan a la vez:</p>
{programa(
    guion(hat("ctl", "al empezar"), c_blk("ctl", "por siempre", [cmd("ms", "ms enciende x", n(3), "y", n(3), "con", col("#2f7bff")), cmd("ctl", "espera", n(500), "milisegundos"), cmd("ms", "ms limpia la pantalla"), cmd("ctl", "espera", n(500), "milisegundos")])),
    guion(hat("ctl", "cuando se pulse el botón", m("A")), cmd("led", "anima el texto", rep("ms", "ms temperatura ºC"))),
    guion(hat("ctl", "cuando", bool_("op", rep("ms", "ms luz"), "<", n(10))), cmd("snd", "toca la nota", m("do"), "en la octava", n(1), "durante", n(200), "ms")),
    libs=["micro:STEAMakers", "Pantalla LED", "Tonos"])}
<h2>Solo números enteros</h2>
<p>MicroBlocks trabaja con números enteros: 7 dividido entre 2 da 3. Por eso medimos la altura en <b>centímetros</b> y el tiempo en <b>milisegundos</b>: así no perdemos precisión.</p>
<p class="hint">Más sobre MicroBlocks en <a href="https://pablomoraga.github.io/microbit-en-el-aula/conoce/microblocks.html" target="_blank" rel="noopener">micro:bit en el aula</a> y en <a href="https://pablomoraga.github.io/Descifrando-CoCube/microblocks/index.html" target="_blank" rel="noopener">Descifrando CoCube</a>.</p>
<div class="caja ciencia"><h3>¿Quién lo hace?</h3><p>MicroBlocks es un proyecto de código abierto creado por un equipo internacional de educadores y programadores. Puedes visitar su web en <a href="https://microblocks.fun/" target="_blank" rel="noopener">microblocks.fun</a>.</p></div>
'''
    },
    {
        'slug': 'abrir-y-conectar',
        'titulo': 'Abrir MicroBlocks y conectar la placa',
        'desc': 'Los primeros pasos: abrir el editor, ponerlo en español y conectar por USB.',
        'html': f'''
<ol class="pasos">
<li>Abre <b>Google Chrome</b> o <b>Microsoft Edge</b> (en Firefox y Safari no se puede conectar la placa).</li>
<li>Entra en <a href="https://microblocks.fun/run/microblocks.html" target="_blank" rel="noopener">microblocks.fun/run</a>. Si quieres, también puedes descargar la aplicación desde <a href="https://microblocks.fun/download" target="_blank" rel="noopener">microblocks.fun/download</a>.</li>
<li>Si está en inglés, pulsa el icono del <b>globo terráqueo</b> 🌐 de la barra superior y elige <b>Español</b>.</li>
<li>Conecta la placa al ordenador con un cable USB <b>de datos</b>.</li>
<li>Pulsa el icono <b>USB</b> de la barra superior y, en la ventana del navegador, elige el puerto de la placa y pulsa <b>Conectar</b>.</li>
<li>Cuando el icono USB se ponga <b>verde</b>, ¡la placa está conectada!</li>
</ol>
<figure>{IDE_SVG}<figcaption>Las partes de la ventana de MicroBlocks.</figcaption></figure>
<div class="caja aviso"><h3>Si no aparece ningún puerto</h3><ul>
<li>Prueba otro cable: muchos cables de cargar el móvil <b>no transmiten datos</b>.</li>
<li>En algunos ordenadores hay que instalar el controlador del chip USB de la placa (CH340). Tienes instrucciones en la <a href="https://fgcoca.github.io/ESP32-micro-STEAMakers/" target="_blank" rel="noopener">documentación de la placa</a>.</li>
<li>Cierra otras pestañas o programas que puedan estar usando la placa.</li>
</ul></div>
'''
    },
    {
        'slug': 'firmware',
        'titulo': 'Preparar la placa (firmware)',
        'desc': 'Instalar en la placa el «traductor» de MicroBlocks. Se hace solo una vez.',
        'html': '''
<p>Para que la placa entienda los bloques, necesita un pequeño programa dentro llamado <b>firmware</b>. Es como enseñarle el idioma de MicroBlocks. Se instala <b>una sola vez</b> (y cuando haya una versión nueva).</p>
<ol class="pasos">
<li>Conecta la placa por USB.</li>
<li>En MicroBlocks, pulsa el icono del <b>engranaje</b> ⚙️ de la barra superior.</li>
<li>Elige <b>actualiza firmware de la placa</b>.</li>
<li>En la lista de placas, elige <b>micro:STEAMakers</b>.</li>
<li>Espera a que termine (tarda un minuto). No desconectes el cable mientras tanto.</li>
<li>Conecta de nuevo con el icono USB. Cuando la placa esté lista, MicroBlocks cargará solo la biblioteca <span class="lib">micro:STEAMakers</span>.</li>
</ol>
<div class="caja aviso"><h3>Si la placa no aparece en la lista</h3><p>Usa la versión piloto de MicroBlocks, que incluye las placas más nuevas: <a href="https://microblocks.fun/run-pilot/microblocks.html" target="_blank" rel="noopener">microblocks.fun/run-pilot</a>.</p></div>
<div class="caja prof"><h3>Para el profesorado</h3><p>Conviene instalar el firmware en todas las placas antes de la primera sesión y comprobar que cada una se conecta. Numerad las placas y los cables con una pegatina: ahorra mucho tiempo.</p></div>
'''
    },
    {
        'slug': 'la-ventana',
        'titulo': 'Conoce la ventana de MicroBlocks',
        'desc': 'Categorías, paleta, área de programación, globos y gráficas.',
        'html': f'''
<h2>Las partes</h2>
<div class="tabla"><table>
<tr><th>Parte</th><th>Para qué sirve</th></tr>
<tr><td><b>Categorías</b> (izquierda)</td><td>Cajones de bloques ordenados por colores: Salida, Entrada, Pines, Control, Operadores, Variables, Datos… y las bibliotecas que añadas.</td></tr>
<tr><td><b>Paleta</b> (centro)</td><td>Los bloques del cajón que has elegido. Arrástralos al área de programación.</td></tr>
<tr><td><b>Área de programación</b> (derecha)</td><td>Donde construyes tus guiones encajando bloques.</td></tr>
<tr><td><b>Botones ▶ y ■</b> (arriba a la derecha)</td><td>▶ empieza todos los guiones que tienen {chip("ctl", "al empezar")}. ■ lo para todo.</td></tr>
</table></div>
<h2>Las formas de los bloques</h2>
<div class="dos">
<div>{programa(guion(hat("ctl", "al empezar")))}<p><b>Bloques de inicio</b> (con la parte de arriba redonda): deciden <i>cuándo</i> empieza un guion.</p></div>
<div>{programa(guion(cmd("led", "anima el texto", s("Hola"))))}<p><b>Bloques de orden</b>: le dicen a la placa que <i>haga</i> algo.</p></div>
<div>{programa(guion(c_blk("ctl", "por siempre", [cmd("out", "espera", n(1000), "milisegundos")])))}<p><b>Bloques en forma de C</b>: abrazan a otros bloques para repetirlos o para decidir.</p></div>
<div><div class="mb-prog">{rep("ms", "ms temperatura ºC").html}</div><p><b>Bloques redondos (reporteros)</b>: dan un valor, como la temperatura. Se meten en los huecos de otros bloques.</p></div>
</div>
<h2>Trucos que usarás todo el rato</h2>
<ul>
<li><b>Clic en un bloque</b>: la placa lo ejecuta. Si es un reportero, aparece un <b>globo</b> con su valor.</li>
<li><b>Clic en un guion</b>: se ilumina mientras funciona. Otro clic lo para.</li>
<li><b>Botón derecho</b> sobre un bloque: duplicar, borrar, ver la ayuda…</li>
<li>Para <b>borrar</b>, arrastra el bloque de vuelta a la paleta.</li>
<li>El bloque {chip("out", "di")} muestra un globo con un valor encima del guion: muy útil para ver qué está pasando.</li>
<li>El bloque {chip("out", "añade al gráfico")} dibuja valores. Para ver la gráfica, abre la ventana <b>Gráfico</b> desde la categoría <b>Salida</b>.</li>
</ul>
'''
    },
    {
        'slug': 'bibliotecas',
        'titulo': 'Añadir bibliotecas',
        'desc': 'Los cajones extra de bloques para los sensores y el WiFi.',
        'html': f'''
<p>MicroBlocks trae los bloques básicos. Para los sensores y el WiFi hay que añadir <b>bibliotecas</b>: cajones nuevos de bloques. Pulsa <b>+ Biblioteca</b> (debajo de las categorías), entra en la carpeta y elige la biblioteca.</p>
<div class="tabla"><table>
<tr><th>Biblioteca</th><th>Carpeta</th><th>Para qué</th></tr>
<tr><td><span class="lib">micro:STEAMakers</span></td><td>Kits and Boards</td><td>Sensores de la placa: temperatura, humedad, luz, sonido, acelerómetro… (suele cargarse sola)</td></tr>
<tr><td><span class="lib">Pantalla LED</span></td><td>(principal)</td><td>Mensajes y dibujos en la pantalla de luces</td></tr>
<tr><td><span class="lib">Tonos</span></td><td>(principal)</td><td>Notas con el zumbador</td></tr>
<tr><td><span class="lib">Temperature Humidity (DHT11, DHT22)</span></td><td>Sensing</td><td>El sensor DHT22</td></tr>
<tr><td><span class="lib">Barometric Pressure (BMX280)</span></td><td>Sensing</td><td>El sensor BMP280</td></tr>
<tr><td><span class="lib">WiFi Radio</span></td><td>Network</td><td>Enviar y recibir datos entre placas (carga también <span class="lib">WiFi</span>)</td></tr>
<tr><td><span class="lib">Archivos</span></td><td>Other</td><td>Guardar los datos en la memoria de la placa</td></tr>
</table></div>
<p class="hint">Los nombres de las carpetas y de algunas bibliotecas pueden aparecer en inglés. Los bloques sí salen en español.</p>
<div class="caja ciencia"><h3>¿Sabías que…?</h3><p>Las bibliotecas también son bloques: están hechas con MicroBlocks. Si haces clic derecho sobre un bloque de una biblioteca y eliges ver su definición, puedes ver cómo está programado por dentro.</p></div>
'''
    },
    {
        'slug': 'guardar-y-abrir',
        'titulo': 'Guardar y abrir proyectos',
        'desc': 'Guardar en el ordenador y entender qué se queda dentro de la placa.',
        'html': '''
<h2>Guardar en el ordenador</h2>
<ol class="pasos">
<li>Pulsa el icono de <b>archivo</b> 📄 de la barra superior.</li>
<li>Elige <b>Guardar</b>. Ponle un nombre con tu equipo y la fecha, por ejemplo <code>can1-telemetria-12mar</code>.</li>
<li>Se guarda un archivo <code>.ubp</code> en la carpeta de descargas.</li>
</ol>
<h2>Abrir un proyecto</h2>
<p>Desde el mismo menú, elige <b>Abrir</b> y busca el archivo <code>.ubp</code>. También puedes arrastrar el archivo encima de la ventana de MicroBlocks.</p>
<h2>¿Y lo que hay en la placa?</h2>
<p>Cada vez que cambias algo, MicroBlocks lo guarda <b>también en la placa</b>. Si la desconectas y la alimentas con la batería, los guiones que empiezan con <b>al empezar</b> se ponen en marcha solos. Así vuela tu CanSat sin ordenador.</p>
<div class="caja aviso"><h3>Cuidado al cambiar de placa</h3><p>Al conectar otra placa, MicroBlocks puede preguntar si quieres usar el programa de la placa o el del ordenador. Lee bien el mensaje para no borrar el trabajo de otro equipo.</p></div>
'''
    },
    {
        'slug': 'problemas',
        'titulo': 'Problemas frecuentes',
        'desc': 'Qué hacer cuando algo no funciona.',
        'html': '''
<div class="tabla"><table>
<tr><th>Pasa esto…</th><th>Prueba esto</th></tr>
<tr><td>El icono USB no se pone verde</td><td>Cambia el cable (que sea de datos), cierra otras pestañas de MicroBlocks, desconecta y vuelve a conectar.</td></tr>
<tr><td>No aparecen los bloques <b>ms…</b></td><td>Añade la biblioteca <span class="lib">micro:STEAMakers</span> o vuelve a instalar el firmware eligiendo micro:STEAMakers.</td></tr>
<tr><td>El DHT22 da 0</td><td>Revisa que la señal va a <b>S</b> de la fila <b>P1</b> y que en el bloque pone pin <b>1</b>. Espera 2 segundos entre lecturas.</td></tr>
<tr><td><b>bmp280 conectado</b> da falso</td><td>Revisa los cuatro cables. SDA y SCL se confunden mucho: prueba a cambiarlos de sitio.</td></tr>
<tr><td>La placa no arranca con la batería</td><td>¿Hay algo conectado a P0? Quítalo. ¿La batería está cargada?</td></tr>
<tr><td>No llegan datos por WiFi</td><td>Las dos placas deben usar el mismo nombre de red, contraseña y grupo. Enciende primero la estación de tierra.</td></tr>
<tr><td>Todo va raro</td><td>Pulsa ■ (parar), desconecta, cuenta hasta cinco y conecta de nuevo. Funciona más veces de lo que parece.</td></tr>
</table></div>
'''
    },
]

SECCION = {
    'id': 'microblocks', 'num': '03', 'titulo': 'MicroBlocks', 'corto': 'MicroBlocks',
    'desc': 'Abrir el editor, preparar la placa, conocer la ventana, añadir bibliotecas y resolver problemas.',
    'intro': '<p>MicroBlocks es el lenguaje con el que daremos instrucciones al CanSat. Sigue estas páginas en orden la primera vez: en una sesión tendrás la placa conectada y obedeciendo.</p>',
    'paginas': PAGINAS,
}


# --- Ampliaciones (a partir del material de micro:bit en el aula y Descifrando CoCube) ---

def _badge(x, y, k):
    return (f'<g><circle cx="{x}" cy="{y}" r="12" fill="#1f63c6" stroke="#fff" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 4.5}" text-anchor="middle" font-size="13" font-weight="800" fill="#fff">{k}</text></g>')


VENTANA_SVG = ('<svg viewBox="0 0 720 400" role="img" aria-label="Ventana de MicroBlocks con ocho zonas numeradas">'
    '<defs><filter id="sv" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#0b1a3a" flood-opacity=".25"/></filter></defs>'
    '<g font-family="system-ui,sans-serif" font-size="12" fill="#101a2c">'
    '<rect x="10" y="10" width="700" height="370" rx="14" fill="#fff" stroke="#0b1a3a" stroke-width="2" filter="url(#sv)"/>'
    '<path d="M10 24a14 14 0 0 1 14-14h672a14 14 0 0 1 14 14v30H10z" fill="#2d3442"/>'
    '<circle cx="34" cy="32" r="11" fill="#2fb44a"/><path d="M29 32h10M34 27v10" stroke="#fff" stroke-width="2.2"/>'
    '<g fill="#c9d1dd"><circle cx="70" cy="32" r="9" fill="none" stroke="#c9d1dd" stroke-width="2"/><path d="M61 32h18M70 23c-4 5-4 13 0 18M70 23c4 5 4 13 0 18" stroke="#c9d1dd" stroke-width="1.5" fill="none"/>'
    '<rect x="92" y="23" width="14" height="18" rx="2"/><circle cx="128" cy="32" r="8" fill="none" stroke="#c9d1dd" stroke-width="3" stroke-dasharray="4 2"/></g>'
    '<rect x="520" y="22" width="56" height="20" rx="4" fill="#3c4556"/><path d="M528 37l8-9 8 6 8-8 8 4" stroke="#5aa9ff" stroke-width="2" fill="none"/>'
    '<circle cx="636" cy="32" r="12" fill="#e8483a"/><rect x="631" y="27" width="10" height="10" rx="1" fill="#fff"/>'
    '<circle cx="672" cy="32" r="12" fill="#2fb44a"/><path d="M668 26l9 6-9 6z" fill="#fff"/>'
    '<rect x="10" y="54" width="130" height="326" fill="#eef1f5"/>'
    + ''.join(f'<rect x="20" y="{66 + i * 27}" width="110" height="21" rx="5" fill="{c}"/><text x="30" y="{81 + i * 27}" fill="#fff" font-weight="700">{t}</text>'
              for i, (t, c) in enumerate([('Salida', '#3A73C9'), ('Entrada', '#B9479A'), ('Pines', '#7A57B8'), ('Control', '#D18C25'),
                                          ('Operadores', '#4E9E3A'), ('Variables', '#D3732A'), ('Datos', '#C8443F')]))
    + '<line x1="20" y1="260" x2="130" y2="260" stroke="#c9d1dd"/>'
    '<rect x="20" y="268" width="110" height="21" rx="5" fill="#2E8C83"/><text x="30" y="283" fill="#fff" font-weight="700">micro:STEAM…</text>'
    '<rect x="20" y="295" width="110" height="21" rx="5" fill="#4852BF"/><text x="30" y="310" fill="#fff" font-weight="700">Pantalla LED</text>'
    '<rect x="20" y="330" width="110" height="24" rx="5" fill="#fff" stroke="#9aa6b8"/><text x="30" y="346" font-weight="700">+ Añadir biblioteca</text>'
    '<rect x="140" y="54" width="200" height="326" fill="#f6f7f9"/>'
    + ''.join(f'<rect x="152" y="{70 + i * 38}" width="{w}" height="26" rx="6" fill="#D18C25"/><rect x="152" y="{70 + i * 38}" width="{w}" height="4" rx="2" fill="#fff" opacity=".18"/>'
              for i, w in enumerate([118, 160, 98, 150, 120, 136, 104, 140]))
    + '<rect x="340" y="54" width="370" height="326" fill="#fbfcfd"/>'
    '<g transform="translate(380 92)"><rect width="120" height="30" rx="14" fill="#D18C25"/><text x="12" y="20" fill="#fff" font-weight="700">al empezar</text>'
    '<rect y="32" width="230" height="30" rx="5" fill="#4852BF"/><text x="12" y="52" fill="#fff" font-weight="700">anima el texto</text><rect x="110" y="38" width="108" height="18" rx="3" fill="#fff"/><text x="118" y="51" font-weight="600">CAN-1 LISTO</text>'
    '<rect y="64" width="190" height="30" rx="5" fill="#D18C25"/><text x="12" y="84" fill="#fff" font-weight="700">por siempre</text><rect y="94" width="16" height="44" fill="#D18C25"/>'
    '<rect x="16" y="96" width="200" height="30" rx="5" fill="#3A73C9"/><text x="28" y="116" fill="#fff" font-weight="700">añade al gráfico</text><rect x="138" y="102" width="70" height="18" rx="9" fill="#2E8C83"/>'
    '<rect y="136" width="190" height="12" rx="4" fill="#D18C25"/></g>'
    '<g transform="translate(560 270)"><rect width="128" height="40" rx="18" fill="#fff" stroke="#0b1a3a" stroke-width="1.5"/><path d="M24 40l-6 12 18-12" fill="#fff" stroke="#0b1a3a" stroke-width="1.5"/><text x="20" y="25" font-size="14">di: 23 ºC</text></g>'
    + _badge(150, 80, 1) + _badge(132, 342, 2) + _badge(348, 76, 3) + _badge(380, 86, 4)
    + _badge(96, 54, 5) + _badge(548, 54, 6) + _badge(34, 54, 7) + _badge(654, 54, 8)
    + '</g></svg>')

VENTANA_HTML = f'''
<figure>{VENTANA_SVG}<figcaption>Las ocho zonas de la ventana de MicroBlocks.</figcaption></figure>
<div class="tabla"><table>
<tr><th>Nº</th><th>Zona</th><th>Para qué sirve</th></tr>
<tr><td>1</td><td><b>Categorías</b></td><td>Salida, Entrada, Pines, Control, Operadores, Variables, Datos y Mis bloques, cada una con su color.</td></tr>
<tr><td>2</td><td><b>Bibliotecas</b></td><td>Las bibliotecas cargadas (micro:STEAMakers, Pantalla LED…) y el botón <b>Añadir biblioteca</b>.</td></tr>
<tr><td>3</td><td><b>Paleta</b></td><td>Los bloques de la categoría elegida. Se arrastran al área de guiones.</td></tr>
<tr><td>4</td><td><b>Área de guiones</b></td><td>Aquí se montan los programas. Haz clic en un guion para ejecutarlo en la placa.</td></tr>
<tr><td>5</td><td><b>Idioma, ajustes y archivo</b></td><td>El globo cambia el idioma; el engranaje actualiza el firmware; la hoja abre y guarda proyectos.</td></tr>
<tr><td>6</td><td><b>Gráfica</b></td><td>Muestra en directo los valores enviados con {chip("out", "añade al gráfico")}. Desde ella se exportan los datos a CSV.</td></tr>
<tr><td>7</td><td><b>Conecta</b></td><td>Conecta la placa por USB. Se pone verde al conectar.</td></tr>
<tr><td>8</td><td><b>Iniciar y parar</b></td><td>Pone en marcha todos los guiones {chip("ctl", "al empezar")} o los detiene.</td></tr>
</table></div>
<h2>Con qué bloque empezar</h2>
<div class="tabla"><table>
<tr><th>Bloque</th><th>Cuándo se pone en marcha</th></tr>
<tr><td>{chip("ctl", "al empezar")}</td><td>Al encender la placa (también con la batería) o al pulsar iniciar.</td></tr>
<tr><td>{chip("ctl", "cuando se pulse el botón A")}</td><td>Al pulsar A, B o los dos a la vez.</td></tr>
<tr><td>{chip("ctl", "cuando …")}</td><td>Cuando algo se hace verdad, por ejemplo cuando la luz baja de 10.</td></tr>
<tr><td>{chip("ctl", "al recibir …")}</td><td>Cuando otro guion envía ese mensaje.</td></tr>
</table></div>
<h2>Trucos que usarás todo el rato</h2>
<ul>
<li><b>Prueba sin montar nada:</b> haz clic en cualquier bloque, incluso dentro de la paleta. La placa lo hace al momento; si es un bloque redondo, aparece un globo con su valor.</li>
<li><b>Para borrar</b> un bloque, arrástralo de vuelta a la paleta.</li>
<li><b>Botón derecho</b> sobre un bloque: duplicar, borrar o ver la ayuda.</li>
<li>El bloque {chip("out", "di")} muestra un globo con un valor encima del guion: muy útil para ver qué está pasando.</li>
</ul>
'''

BLOQUES_HTML = f'''
<p>Con estos bloques se hacen casi todos los programas del CanSat.</p>
<div class="dos">
<div><h3>Repetir</h3>{programa(guion(c_blk("ctl", ["repite", n(3), "veces"], [cmd("snd", "toca la nota", m("do"), "en la octava", n(1), "durante", n(200), "ms")])))}<p>Hace varias veces lo que hay dentro.</p></div>
<div><h3>Por siempre</h3>{programa(guion(hat("ctl", "al empezar"), c_blk("ctl", "por siempre", [cmd("out", "añade al gráfico", rep("ms", "ms luz")), cmd("ctl", "espera", n(500), "milisegundos")])))}<p>No termina nunca. Sirve para medir sin parar.</p></div>
<div><h3>Esperar</h3>{programa(guion(cmd("ctl", "espera", n(1000), "milisegundos")))}<p>En milisegundos: 1000 son un segundo.</p></div>
<div><h3>Decidir</h3>{programa(guion(c_blk("ctl", ["si", bool_("op", rep("ms", "ms temperatura ºC"), ">", n(30))], [cmd("led", "anima el texto", s("CALOR"))], ["si no"], [cmd("led", "anima el texto", s("OK"))])))}<p>Si la pregunta es verdad, va por un camino; si no, por el otro. La flecha del bloque añade el «si no».</p></div>
<div><h3>Recordar</h3>{programa(guion(cmd("var", "asigna a", m("altura"), "el valor", n(0)), cmd("var", "aumenta", m("altura"), "en", n(1))))}<p>Una variable guarda un número. Se crea en la categoría Variables.</p></div>
<div><h3>Esperar a que pase algo</h3>{programa(guion(cmd("ctl", "espera hasta que", bool_("in", "botón", m("A")))))}<p>El programa se queda quieto hasta que la condición es verdad. Lo usaremos para empezar a grabar justo antes del lanzamiento.</p></div>
</div>
<div class="caja ciencia"><h3>Solo números enteros</h3><p>MicroBlocks no usa decimales: 7 dividido entre 2 es 3. Si necesitas más precisión, trabaja en centímetros o en milisegundos.</p></div>
'''

GUARDAR_HTML = '''
<p>Todo está en el icono de la <b>hoja</b>, arriba a la izquierda.</p>
<div class="tabla"><table>
<tr><th>Opción</th><th>Qué hace</th></tr>
<tr><td><b>Guarda</b></td><td>Descarga el proyecto en un archivo <code>.ubp</code>. Ponle el nombre del equipo y la fecha, por ejemplo <code>can1-telemetria-12mar</code>.</td></tr>
<tr><td><b>Nuevo</b></td><td>Empieza un proyecto vacío.</td></tr>
<tr><td><b>Abre</b></td><td>Abre un archivo <code>.ubp</code> de tu ordenador. También puedes arrastrarlo encima de la ventana.</td></tr>
<tr><td><b>Recupera proyecto de la placa</b></td><td>Lee el programa que hay dentro de la placa. Muy útil si alguien olvidó guardar.</td></tr>
<tr><td><b>Copia URL del proyecto al portapapeles</b></td><td>Crea un enlace con el programa para enviarlo a otra persona.</td></tr>
</table></div>
<h2>El programa se queda en la placa</h2>
<p>Mientras está conectada, MicroBlocks va guardando el programa <b>dentro de la placa</b>. Si la desconectas y la alimentas con la batería, los guiones que empiezan con <b>al empezar</b> se ponen en marcha solos. Así vuela tu CanSat sin ordenador.</p>
<div class="caja aviso"><h3>Cuidado al cambiar de placa</h3><p>Al conectar otra placa, MicroBlocks puede preguntar si quieres usar el programa de la placa o el del ordenador. Lee bien el mensaje para no borrar el trabajo de otro equipo.</p></div>
<div class="caja prof"><h3>Un truco para el aula</h3><p>Guarda una copia del programa de cada equipo con su nombre al terminar la sesión: sirve para continuar otro día y para enseñarlo a las familias.</p></div>
'''

MICROPYTHON_HTML = '''
<p>MicroBlocks es el lenguaje principal de CanSat Explorer. Pero si en clase hay alumnado que quiere dar el salto a un lenguaje escrito, cada reto tiene también una <b>versión en MicroPython</b>, en una pestaña de la solución.</p>
<div class="caja aviso"><h3>Importante</h3><ul>
<li>Una placa tiene <b>un solo firmware</b>: o MicroBlocks o MicroPython. Para volver a MicroBlocks hay que reinstalar su firmware.</li>
<li>En MicroPython la comunicación usa <b>ESP-NOW</b>, la radio directa entre placas ESP32. Las placas con MicroPython no se entienden con las de MicroBlocks: emisor y receptor deben usar el mismo lenguaje.</li>
</ul></div>
<h2>Preparar la placa</h2>
<ol class="pasos">
<li>Instala <a href="https://thonny.org/" target="_blank" rel="noopener">Thonny</a>, un editor de Python sencillo y gratuito.</li>
<li>Conecta la placa. En Thonny, ve a <b>Herramientas › Opciones › Intérprete</b>, elige <b>MicroPython (ESP32)</b> y pulsa <b>Instalar o actualizar MicroPython</b>.</li>
<li>Elige el puerto de la placa, la variante <b>Espressif ESP32 / WROOM</b> y la última versión. Pulsa <b>Instalar</b>.</li>
<li>Descarga el archivo de ayudas <a href="../micropython/cansat.py" download><code>cansat.py</code></a>, ábrelo en Thonny y guárdalo en la placa: <b>Archivo › Guardar como › Dispositivo MicroPython</b>, con el mismo nombre.</li>
<li>Abre un archivo nuevo, escribe un programa y pulsa el botón verde ▶ de Thonny.</li>
</ol>
<h2>Qué hay en cansat.py</h2>
<div class="tabla"><table>
<tr><th>Función</th><th>Qué hace</th></tr>
<tr><td><code>pantalla('..#.. …', ROJO)</code></td><td>Dibuja en la pantalla de 25 luces</td></tr>
<tr><td><code>cifra(7)</code> · <code>limpia()</code></td><td>Muestra una cifra · apaga la pantalla</td></tr>
<tr><td><code>tono(440, 200)</code></td><td>Pita con una frecuencia y una duración</td></tr>
<tr><td><code>boton_a()</code> · <code>boton_b()</code></td><td>Verdadero si el botón está pulsado</td></tr>
<tr><td><code>temperatura()</code> · <code>humedad()</code></td><td>Sensor de la placa</td></tr>
<tr><td><code>luz()</code></td><td>Luz de 0 a 100</td></tr>
<tr><td><code>aceleracion('z')</code></td><td>Aceleración en m/s²</td></tr>
<tr><td><code>bmp = BMP280()</code></td><td>Sensor de presión: <code>bmp.presion()</code>, <code>bmp.suelo()</code>, <code>bmp.altura_cm()</code></td></tr>
<tr><td><code>PIN[1]</code></td><td>Número de GPIO del pin P1 (para el DHT22)</td></tr>
<tr><td><code>radio_inicia('CAN1')</code></td><td>Activa ESP-NOW con el nombre del equipo</td></tr>
<tr><td><code>radio_envia(texto)</code> · <code>radio_recibe()</code></td><td>Envía y recibe mensajes</td></tr>
</table></div>
<p class="hint">El DHT22 usa el módulo <code>dht</code>, que ya viene en MicroPython. Para que el programa arranque solo con la batería, guárdalo en la placa con el nombre <code>main.py</code>.</p>
<p class="hint">Si al usar <code>pantalla()</code> el dibujo sale girado, la placa ordena sus luces de otra forma: avísanos y lo ajustamos en <code>cansat.py</code>.</p>
'''

for _p in PAGINAS:
    if _p['slug'] == 'la-ventana':
        _p['html'] = VENTANA_HTML
    if _p['slug'] == 'guardar-y-abrir':
        _p['html'] = GUARDAR_HTML

PAGINAS.append({'slug': 'bloques-mas-usados', 'titulo': 'Los bloques que más se usan',
                'desc': 'Repetir, por siempre, esperar, decidir y recordar.', 'html': BLOQUES_HTML})
PAGINAS.append({'slug': 'opcion-micropython', 'titulo': 'Opción MicroPython',
                'desc': 'Para quien quiera programar con texto: instalar MicroPython y usar cansat.py.', 'html': MICROPYTHON_HTML})
