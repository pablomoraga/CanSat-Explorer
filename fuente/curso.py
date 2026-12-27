"""Curso de formación de 6 horas (área de administración): tres sesiones de 2 horas.

1 · Electrónica y programación · 2 · La lata: diseño 3D con layerling y modelos · 3 · El paracaídas: cálculo, patrón y costura.
Cada tramo: (inicio, fin, título, qué hace el formador, qué hacen los participantes, material o enlace, idea clave).
Con los mismos datos se genera el guion minuto a minuto y el modo presentación (curso.js).
"""
import json
from html import escape

SESIONES = [
    {
        'n': 1, 'titulo': 'Electrónica y programación', 'color': '#1767c2', 'icono': '🔌',
        'objetivo': 'Cada pareja termina con la placa dentro de la shield, el DHT22 y el BMP280 conectados, y el programa final midiendo, guardando y enviando datos a la estación de tierra.',
        'producto': 'Electrónica del CanSat funcionando y probada con la estación de tierra.',
        'tramos': [
            (0, 10, 'Bienvenida y misión',
             'Proyecta la animación de la misión. Explica qué tendrá cada pareja al acabar las 6 horas. Reparte los kits numerados.',
             'Se sientan por parejas, abren su kit y comprueban el contenido con la lista.',
             '<a href="../desafio/que-es-un-cansat.html">¿Qué es un CanSat?</a>',
             'En 6 horas construiréis un satélite que mide, guarda, envía datos y aterriza con su paracaídas.'),
            (10, 20, 'La placa y la shield',
             'Enseña las partes de la placa: pantalla, botones, zumbador, sensor AHT20 de atrás y conector I2C. Mete la placa en la shield delante de todos y pon los puentes en 3V3.',
             'Localizan cada parte en su placa y la montan en la shield.',
             '<a href="../placa/conoce-la-placa.html">Conoce la placa</a> · <a href="../placa/shield.html">La shield</a>',
             'La placa va siempre dentro de la shield. Los puentes de la shield, en 3V3.'),
            (20, 30, 'Conectar MicroBlocks',
             'Abre microblocks.fun en Chrome o Edge, conecta por USB y añade la biblioteca micro:STEAMakers. Si una placa no conecta: cable de datos y firmware.',
             'Conectan su placa hasta ver el icono en verde.',
             '<a href="../microblocks/abrir-y-conectar.html">Abrir y conectar</a> · <a href="../microblocks/firmware.html">Firmware</a>',
             'En MicroBlocks no se descarga nada: todo pasa en directo.'),
            (30, 45, 'Retos relámpago 1, 2 y 3',
             'Da 5 minutos por reto. Quien acabe antes prueba los «¿Y si…?». Quien no tenga placa usa el simulador de la página.',
             'Hacen el nombre en la pantalla, la cuenta atrás y los botones.',
             '<a href="../microblocks/hola-espacio.html">Reto 1</a> · <a href="../microblocks/cuenta-atras.html">Reto 2</a> · <a href="../microblocks/botones-de-mando.html">Reto 3</a>',
             'Bucles, eventos y variables: con esto se programa casi todo.'),
            (45, 55, 'Los sensores de la placa',
             'Enseña la gráfica en directo y sopla sobre la placa: la humedad sube antes que la temperatura.',
             'Hacen el termómetro y su primera gráfica.',
             '<a href="../placa/termometro.html">Reto 4</a> · <a href="../placa/grafica-en-directo.html">Reto 5</a>',
             'Una gráfica cuenta una historia: hay que aprender a leerla.'),
            (55, 60, 'Pausa', 'Revisa qué parejas van retrasadas.', 'Descanso.', '', ''),
            (60, 75, 'DHT22 y BMP280 en la shield',
             'Proyecta el esquema. DHT22 al pin P1 y BMP280 al conector IIC (20 SDA, 19 SCL, V2, G). Revisa pareja por pareja antes de encender.',
             'Conectan los dos sensores y comprueban «bmp280 conectado».',
             '<a href="../placa/sensor-dht22.html">DHT22</a> · <a href="../placa/barometro.html">BMP280</a>',
             'Colores siempre iguales: rojo a V, negro a G. Se conecta con la placa apagada.'),
            (75, 90, 'Presión y altura',
             'Pon la altura de referencia a 0 y sube la placa 2 m (encima de una mesa o por la escalera). Haz la demostración de la jeringa.',
             'Miden cuánto sube la placa y lo comparan con la cinta métrica.',
             '<a href="../placa/barometro.html">Barómetro</a>',
             'La altura no se mide: se calcula con la presión (unos 8 m por cada hPa).'),
            (90, 105, 'La caja negra y el programa final',
             'Abre el programa final con «Abrir en MicroBlocks». Explica sus dos guiones y dónde se guarda vuelo.csv.',
             'Cargan el programa final, cambian el nombre de red por el de su equipo (CAN1, CAN2…) y lo prueban.',
             '<a href="../cansat/programa-final.html">Programa final</a> · <a href="../cansat/caja-negra.html">Caja negra</a>',
             'Aunque se corte la señal, la caja negra lo guarda todo.'),
            (105, 115, 'Prueba con la estación de tierra',
             'Enciende la estación (placa con OLED) antes que los CanSat. Enseña cómo llegan los datos a la pantalla y a la gráfica.',
             'Cada pareja comprueba que su contador de datos sube en la estación.',
             '<a href="../cansat/estacion-de-tierra.html">Estación de tierra</a>',
             'Primero la estación, después el CanSat.'),
            (115, 120, 'Cierre de la sesión 1',
             'Repasa la lista de comprobación de electrónica. Recuerda traer la masa de la electrónica apuntada a la sesión 2.',
             'Guardan el proyecto .ubp con el nombre del equipo y pesan la electrónica.',
             '', 'Apuntad la masa: la necesitaréis para la lata y el paracaídas.'),
        ],
        'lista': ['Placa dentro de la shield y puentes en 3V3', 'MicroBlocks conecta y tiene las bibliotecas',
                  'DHT22 en P1 y BMP280 en IIC dan valores razonables', 'Programa final cargado con el nombre de red del equipo',
                  'La estación de tierra recibe los datos', 'vuelo.csv se crea y se puede bajar', 'Proyecto .ubp guardado y masa de la electrónica apuntada'],
    },
    {
        'n': 2, 'titulo': 'La lata: diseño 3D con layerling y modelos', 'color': '#ef8a00', 'icono': '🥫',
        'objetivo': 'Cada pareja diseña la lata de su CanSat en layerling con medidas reales, prepara el archivo para imprimir y monta la electrónica en una lata ya impresa con los modelos de Pablo Moraga.',
        'producto': 'Diseño propio exportado (STL o 3MF) y CanSat montado en una lata impresa, con su masa total.',
        'tramos': [
            (0, 10, 'Qué debe cumplir la lata',
             'Enseña los tres modelos impresos de Pablo Moraga. Repasa las reglas: tamaño de lata de refresco, masa de 300 a 350 g, aire para los sensores, acceso al botón A y al USB y un anclaje fuerte.',
             'Manipulan los modelos y anotan qué les gusta de cada uno.',
             '<a href="../cansat/estructura.html">La estructura</a>',
             'Una lata buena protege, deja respirar a los sensores y se abre fácil.'),
            (10, 20, 'Medir antes de diseñar',
             'Enseña a usar el calibre. Proyecta la tabla de medidas de la página de layerling.',
             'Miden la placa en la shield, los sensores y la batería, y hacen un boceto con las cotas.',
             '<a href="../cansat/lata-layerling.html">Crea tu lata con layerling</a>',
             'Un milímetro de más y no cierra: medid dos veces.'),
            (20, 35, 'Primeros pasos en layerling',
             'Abre layerling en el proyector. Crea un cilindro de 66 × 115 mm y otro de 62 mm como orificio, súbelo 2 mm y agrúpalos.',
             'Hacen el mismo vaso de paredes de 2 mm.',
             '<a href="https://my-layerling.netlify.app" target="_blank" rel="noopener">layerling</a>',
             'Formas sólidas y orificios: sumar y restar volúmenes.'),
            (35, 55, 'Diseño propio',
             'Pasa por las mesas y pregunta: ¿por dónde entra el aire al BMP280? ¿cómo pulsarás el botón A? ¿dónde se ata el paracaídas?',
             'Añaden agujeros de ventilación, la ventana del botón A y el USB, un soporte o ranura para la shield y el anclaje.',
             '', 'Diseñar es tomar decisiones y poder explicarlas.'),
            (55, 60, 'Pausa', 'Pon a imprimir el diseño más avanzado como ejemplo.', 'Descanso.', '', ''),
            (60, 75, 'La tapa',
             'Enseña las tapas de rosca y de clic de layerling. Explica la holgura: entre 0,3 y 0,4 mm entre piezas que encajan.',
             'Diseñan la tapa con su anclaje y pasan la comprobación de impresión.',
             '', 'Las piezas que encajan necesitan holgura.'),
            (75, 85, 'Preparar la impresión',
             'Exporta en STL o 3MF y abre el laminador. Ajustes: PLA, capa de 0,2 mm, relleno del 15 % y sin soportes si se puede. Enseña los gramos y las horas que calcula.',
             'Exportan su diseño y apuntan el tiempo y los gramos previstos.',
             '', 'Una lata tarda de 2 a 4 horas: se imprime fuera de la sesión.'),
            (85, 100, 'Montaje en una lata impresa',
             'Reparte las latas preimpresas con los modelos de Pablo Moraga. Enseña cómo fijar con goma EVA y velcro, con la batería abajo.',
             'Montan la electrónica de la sesión 1 dentro de la lata y la agitan: no debe sonar nada.',
             '<a href="../cansat/estructura.html">Modelos para descargar</a>',
             'Lo pesado, abajo. Nada suelto.'),
            (100, 110, 'Pesar: el balance de masas',
             'Proyecta la calculadora de masas del curso. Si pasa de 350 g, pide ideas para aligerar.',
             'Pesan el CanSat completo sin paracaídas y apuntan la masa.',
             '', 'Cada gramo cuenta: con esta masa se calcula el paracaídas.'),
            (110, 120, 'Cierre de la sesión 2',
             'Repasa la lista de comprobación de la estructura. Recoge los archivos para imprimir.',
             'Entregan el STL o 3MF con el nombre del equipo y apuntan la masa final.',
             '', 'La masa de hoy es el dato de partida de la sesión 3.'),
        ],
        'lista': ['Medidas de la electrónica tomadas con calibre', 'Diseño en layerling con paredes de 2 mm y medidas de lata',
                  'Agujeros de ventilación junto a los sensores', 'Acceso al botón A y al USB sin desmontar',
                  'Anclaje del paracaídas que atraviesa la estructura', 'Archivo STL o 3MF exportado con el nombre del equipo',
                  'Electrónica fijada en una lata impresa: no suena al agitar', 'Masa total apuntada (objetivo: de 300 a 350 g)'],
    },
    {
        'n': 3, 'titulo': 'El paracaídas: cálculo, patrón y costura', 'color': '#d81b60', 'icono': '🪂',
        'objetivo': 'Cada pareja calcula el tamaño de su paracaídas con la masa de su CanSat, imprime el patrón de gajos, cose el paracaídas, lo prueba en una caída real y analiza el vuelo.',
        'producto': 'Paracaídas cosido y probado, con la velocidad de bajada medida en el analizador.',
        'tramos': [
            (0, 10, 'Por qué frena un paracaídas',
             'Suelta dos latas iguales, una con paracaídas. Explica el peso, la resistencia del aire y la velocidad límite.',
             'Cronometran las dos caídas y comparan.',
             '<a href="../cansat/paracaidas.html">El paracaídas</a>',
             'Cuando el empuje del aire iguala al peso, ya no acelera: velocidad límite.'),
            (10, 20, 'Calcular el tamaño',
             'Proyecta la calculadora del curso: masa de la sesión 2 y velocidad de 5 m/s.',
             'Calculan el diámetro de su paracaídas y lo apuntan.',
             '', 'El doble de masa no pide el doble de diámetro, sino unas 1,4 veces más.'),
            (20, 30, 'Patrón de gajos',
             'Genera el patrón con el diámetro calculado y 8 gajos. Imprime una plantilla por pareja, a tamaño real, en varias hojas A4.',
             'Pegan las hojas, recortan la plantilla de papel y comprueban las medidas con la regla.',
             '', 'Una cúpula se hace con gajos, como una pelota o una naranja.'),
            (30, 45, 'Cortar la tela',
             'Enseña a colocar la plantilla sin estirar la tela y a marcar con rotulador. Un adulto sella los bordes con el soldador o el mechero, o se usa líquido antideshilachante.',
             'Cortan los 8 gajos de tela ripstop.',
             '', 'Todos los gajos iguales: si uno es distinto, el paracaídas gira.'),
            (45, 55, 'Coser los primeros gajos',
             'Demuestra la costura con máquina (puntada recta de 2,5 mm) y a mano (pespunte). Se cosen derecho con derecho, por la línea del margen.',
             'Unen los gajos de dos en dos.',
             '', 'Costura pequeña y apretada: aguanta más.'),
            (55, 60, 'Pausa', 'Prepara la zona de lanzamiento (ventana, grada o escalera de 4 a 6 m).', 'Descanso.', '', ''),
            (60, 75, 'Terminar la cúpula',
             'Ayuda a unir las parejas de gajos en dos mitades y después las dos mitades.',
             'Cierran la cúpula y recortan los hilos sobrantes.',
             '', 'Pacientes en la última costura: es la más larga.'),
            (75, 85, 'Dobladillo y agujero central',
             'Enseña el dobladillo del borde y el refuerzo del agujero central.',
             'Hacen el dobladillo del borde y refuerzan el agujero central.',
             '', 'El agujero central deja escapar el aire y evita el balanceo.'),
            (85, 95, 'Cordones y emerillón',
             'Explica que cada cordón mide de 1 a 1,5 veces el diámetro. Para igualar los cordones, se cuelga el paracaídas del centro.',
             'Atan un cordón en cada costura, con un refuerzo de cinta, y los unen al emerillón y al anclaje de la lata.',
             '', 'Cordones iguales y un emerillón: el CanSat no se enreda.'),
            (95, 110, 'Prueba de caída',
             'Coordina los lanzamientos con la lista del día del lanzamiento. Recoge los vuelo.csv y ábrelos en el analizador.',
             'Lanzan, cronometran y analizan su vuelo: apogeo y velocidad de bajada.',
             '<a href="../cansat/dia-del-lanzamiento.html">Día del lanzamiento</a> · <a href="../cansat/analizador.html">Analizador</a>',
             '¿Ha bajado a menos de 5 m/s? Si no, ¿qué cambiaríais?'),
            (110, 120, 'Cierre del curso',
             'Haz el cuestionario de evaluación y la puesta en común: cómo llevar CanSat Explorer al aula.',
             'Responden el cuestionario y apuntan un plan para su centro.',
             '<a href="../docentes/temporalizacion.html">Temporalización</a>',
             'Ahora os toca a vosotros: ¡a lanzar con vuestro alumnado!'),
        ],
        'lista': ['Diámetro calculado con la masa real del CanSat', 'Plantilla impresa a tamaño real y comprobada con la regla',
                  'Todos los gajos iguales y con los bordes sellados', 'Costuras completas, sin agujeros',
                  'Dobladillo del borde y agujero central reforzado', 'Cordones iguales, de 1 a 1,5 veces el diámetro, unidos a un emerillón',
                  'Paracaídas atado al anclaje de la lata', 'Prueba de caída hecha y vuelo analizado'],
    },
]

MATERIAL_SESION = {
    1: 'Por pareja: placa micro:STEAMakers, shield, DHT22, BMP280, cables, cable USB de datos y batería. Por grupo: una estación de tierra con OLED. Proyector, cinta métrica y la demostración de la jeringa.',
    2: 'Ordenadores con navegador, calibres, báscula de cocina, las latas preimpresas con los modelos de Pablo Moraga (una por pareja), goma EVA, velcro, bridas e impresora 3D con PLA.',
    3: 'Tela ripstop de nailon, plantillas impresas, tijeras, rotuladores, alfileres o pinzas, máquinas de coser o agujas, hilo de poliéster, cordón fino, emerillones, cinta de refuerzo, soldador o mechero (solo los adultos) y cronómetros.',
}


def _guion(s):
    filas = []
    for ini, fin, tit, form, part, enl, idea in s['tramos']:
        pausa = ' class="pausa"' if tit == 'Pausa' else ''
        filas.append(f'<tr{pausa}><td class="min">{ini}–{fin}</td><td><b>{tit}</b>{f"<br><small>{enl}</small>" if enl else ""}</td>'
                     f'<td>{form}</td><td>{part}</td></tr>')
    lista = ''.join(f'<li><label><input type="checkbox"> {x}</label></li>' for x in s['lista'])
    return f'''
<details class="adm-ses cur-ses" style="--c:{s["color"]}"{" open" if s["n"] == 1 else ""}>
<summary><b>{s["icono"]} Sesión {s["n"]} · {s["titulo"]}</b> <span>120 min</span></summary>
<p class="cur-obj"><b>Objetivo:</b> {s["objetivo"]}</p>
<p class="cur-acc"><button type="button" class="btn cur-presenta" data-ses="{s["n"]}">▶ Modo presentación</button>
<button type="button" class="btn2 cur-imprime" data-ses="{s["n"]}">🖨 Imprimir el guion</button></p>
<p><b>Material:</b> {MATERIAL_SESION[s["n"]]}</p>
<div class="tabla"><table class="cur-tabla"><tr><th>Min</th><th>Tramo</th><th>Qué hace el formador</th><th>Qué hacen los participantes</th></tr>
{"".join(filas)}</table></div>
<p><b>Producto de la sesión:</b> {s["producto"]}</p>
<h4>Lista de comprobación al terminar</h4>
<ul class="list-check" data-lista="curso-s{s["n"]}">{lista}</ul>
</details>'''


def _datos_json():
    d = [{'n': s['n'], 'titulo': s['titulo'], 'color': s['color'], 'icono': s['icono'], 'objetivo': s['objetivo'],
          'tramos': [{'ini': a, 'fin': b, 'titulo': t, 'formador': f, 'participantes': p, 'idea': i} for a, b, t, f, p, _, i in s['tramos']]}
         for s in SESIONES]
    return json.dumps(d, ensure_ascii=False).replace('</', '<\\/')


CALCULADORAS = '''
<h2 id="adm-herramientas">2 · Herramientas del curso</h2>

<div class="cur-herr" id="cur-masa">
<h3>⚖️ Balance de masas</h3>
<p>Apunta la masa de cada pieza (en gramos). El objetivo del desafío es un CanSat de 300 a 350 g.</p>
<div class="cur-masas">
<label>Placa y shield <input type="number" name="m1" value="38"></label>
<label>Sensores y cables <input type="number" name="m2" value="18"></label>
<label>Batería <input type="number" name="m3" value="120"></label>
<label>Lata y tapas <input type="number" name="m4" value="75"></label>
<label>Sujeciones y lastre <input type="number" name="m5" value="30"></label>
<label>Paracaídas y cordones <input type="number" name="m6" value="25"></label>
</div>
<p class="cur-res" role="status"></p>
</div>

<div class="cur-herr" id="cur-para">
<h3>🪂 Tamaño del paracaídas</h3>
<p>Fórmula: el paracaídas frena con una fuerza igual al peso cuando <i>A = 2·m·g ÷ (ρ·C<sub>d</sub>·v²)</i>, con la densidad del aire ρ = 1,22 kg/m³ y C<sub>d</sub> ≈ 0,62 para una cúpula de tela.</p>
<div class="cur-masas">
<label>Masa del CanSat (g) <input type="number" name="masa" value="320"></label>
<label>Velocidad de bajada (m/s) <input type="number" name="vel" value="5" step="0.5"></label>
<label>Coeficiente C<sub>d</sub> <input type="number" name="cd" value="0.62" step="0.01"></label>
</div>
<p class="cur-res" role="status"></p>
<p><button type="button" class="btn2" id="cur-usar">Usar este diámetro en el patrón ↓</button></p>
</div>

<div class="cur-herr" id="cur-gajos">
<h3>✂️ Patrón de gajos</h3>
<p>Una cúpula semiesférica se hace con gajos iguales. Elige el diámetro de la cúpula ya abierta, el número de gajos, el agujero central y el margen de costura. La plantilla incluye el margen: la línea discontinua es por donde se cose.</p>
<div class="cur-masas">
<label>Diámetro (cm) <input type="number" name="d" value="60"></label>
<label>Número de gajos <select name="n"><option>6</option><option selected>8</option><option>10</option><option>12</option></select></label>
<label>Agujero central (cm) <input type="number" name="h" value="6"></label>
<label>Margen de costura (cm) <input type="number" name="m" value="1" step="0.5"></label>
<label>Forma <select name="f"><option value="semi">Semiesférica (cúpula)</option><option value="plano">Plana (cónica)</option></select></label>
</div>
<div class="cur-patron"><div class="cur-svg"></div><div class="cur-medidas"></div></div>
<p class="cur-acc"><button type="button" class="btn" id="cur-a4">🖨 Imprimir a tamaño real en A4</button>
<button type="button" class="btn2" id="cur-svgdl">⬇ Descargar SVG a tamaño real</button></p>
<p class="hint">Al imprimir, elige «Tamaño real» o «Escala 100 %», nunca «Ajustar a la página». Cada hoja lleva una regla de 5 cm para comprobarlo.</p>
</div>

<div class="cur-herr" id="cur-mat">
<h3>📦 Calculadora de materiales</h3>
<div class="cur-masas">
<label>Participantes <input type="number" name="p" value="20"></label>
<label>Por equipo <select name="eq"><option value="2" selected>parejas</option><option value="3">tríos</option><option value="1">individual</option></select></label>
<label>Equipos por estación de tierra <input type="number" name="est" value="4"></label>
<label>Diámetro del paracaídas (cm) <input type="number" name="d" value="60"></label>
<label>Gajos <input type="number" name="n" value="8"></label>
</div>
<div class="cur-mat-tabla"></div>
<p class="cur-acc"><button type="button" class="btn2" id="cur-mat-csv">⬇ Descargar la lista (CSV)</button></p>
</div>
'''

EVALUACION = '''
<h2 id="adm-evaluar">3 · Evaluación del curso</h2>
<h3>Evidencias de cada sesión</h3>
<div class="tabla"><table><tr><th>Sesión</th><th>Evidencia</th><th>Cómo se comprueba</th></tr>
<tr><td>1 · Electrónica</td><td>Los datos llegan a la estación de tierra y vuelo.csv se descarga</td><td>Contador de la OLED subiendo y archivo abierto en el analizador</td></tr>
<tr><td>2 · Lata</td><td>Diseño propio exportado y CanSat montado con su masa</td><td>Archivo STL o 3MF, prueba de agitar y báscula</td></tr>
<tr><td>3 · Paracaídas</td><td>Paracaídas cosido y vuelo analizado</td><td>Velocidad de bajada en el analizador y lista de comprobación</td></tr>
</table></div>

<h3>Rúbrica para cada participante</h3>
<div class="tabla"><table class="cur-rub"><tr><th>Criterio</th><th>1 · Inicial</th><th>2 · En proceso</th><th>3 · Conseguido</th><th>4 · Experto</th></tr>
<tr><td><b>Montaje electrónico</b></td><td>Necesita ayuda para conectar</td><td>Conecta siguiendo el esquema</td><td>Conecta y comprueba cada sensor</td><td>Diagnostica y arregla fallos de otros</td></tr>
<tr><td><b>Programación</b></td><td>Carga programas hechos</td><td>Cambia valores de los bloques</td><td>Explica cada guion del programa final</td><td>Añade funciones nuevas</td></tr>
<tr><td><b>Diseño 3D</b></td><td>Copia un modelo</td><td>Hace el vaso con medidas</td><td>Diseño propio que cumple las reglas</td><td>Optimiza la masa y el montaje</td></tr>
<tr><td><b>Paracaídas</b></td><td>Necesita ayuda en cada paso</td><td>Corta y cose con la plantilla</td><td>Calcula, cose y prueba su paracaídas</td><td>Ajusta el diseño según la prueba</td></tr>
<tr><td><b>Análisis de datos</b></td><td>Abre el archivo</td><td>Lee el apogeo en la gráfica</td><td>Calcula y explica la velocidad de bajada</td><td>Compara vuelos y propone mejoras</td></tr>
<tr><td><b>Transferencia al aula</b></td><td>Sin plan</td><td>Idea general</td><td>Plan por sesiones para su grupo</td><td>Plan con adaptaciones y evaluación</td></tr>
</table></div>

<h3>Cuestionario final (de 1 a 4, más dos preguntas abiertas)</h3>
<ol class="cur-cuest">
<li>Sé montar la electrónica del CanSat y comprobar que cada sensor funciona.</li>
<li>Entiendo el programa final y sé cambiar el nombre de red y la frecuencia de medida.</li>
<li>Sé diseñar en layerling una lata que cumple las medidas y prepararla para imprimir.</li>
<li>Sé calcular el tamaño del paracaídas y fabricarlo con el patrón de gajos.</li>
<li>Sé analizar un vuelo e interpretar el apogeo y la velocidad de bajada.</li>
<li>Me veo capaz de hacer el proyecto con mi alumnado.</li>
<li><i>Abierta:</i> ¿Qué ha sido lo más útil del curso?</li>
<li><i>Abierta:</i> ¿Qué necesitas para llevar CanSat Explorer a tu centro?</li>
</ol>
<p>Para el alumnado, usa la <a href="../docentes/evaluacion.html">rúbrica de evaluación</a>.</p>
'''


def html():
    intro = '''
<h2 id="adm-docentes">1 · Curso para docentes: 6 horas en 3 sesiones</h2>
<p>Pensado para profesorado de Primaria sin experiencia previa, trabajando en parejas. Cada sesión tiene un guion minuto a minuto,
un <b>modo presentación</b> con cronómetro para proyectar y una lista de comprobación. Al terminar, cada pareja tiene un CanSat completo:
electrónica programada, lata diseñada en 3D y paracaídas cosido y probado.</p>
<div class="cur-mapa">''' + ''.join(
        f'<a href="#" class="cur-ir" data-ses="{s["n"]}" style="--c:{s["color"]}"><span>{s["icono"]}</span><b>Sesión {s["n"]}</b>{s["titulo"]}<small>2 h</small></a>'
        for s in SESIONES) + '''</div>
<div class="caja aviso"><h3>Antes del curso</h3><p>Imprime con antelación una lata con los modelos de Pablo Moraga para cada pareja (de 2 a 4 horas por lata) y prepara las estaciones de tierra. Usa la calculadora de materiales para hacer el pedido.</p></div>
'''
    return (intro + ''.join(_guion(s) for s in SESIONES) +
            f'<script type="application/json" id="cur-datos">{_datos_json()}</script>' + CALCULADORAS + EVALUACION)
