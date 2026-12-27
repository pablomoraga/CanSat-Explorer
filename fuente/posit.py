"""Pósits desplegables («Tip») con explicaciones y trucos."""
from html import escape

COLORES = ('amarillo', 'azul', 'verde', 'rosa')


def posit(titulo, html, color='amarillo'):
    color = color if color in COLORES else 'amarillo'
    return (f'<details class="posit posit-{color}"><summary><span class="posit-chincheta" aria-hidden="true"></span>'
            f'<span class="posit-et">Tip</span> {escape(titulo)}</summary>'
            f'<div class="posit-txt">{html}</div></details>')


def posits(*items):
    """Varios pósits en fila: posits(('Título', 'html', 'azul'), ...)"""
    return '<div class="posits">' + ''.join(posit(*it) for it in items) + '</div>'


# Pósits reutilizables -------------------------------------------------------

PRESION = ('¿Qué es la presión atmosférica?', '''
<p>El aire tiene masa y la gravedad lo atrae hacia la Tierra. La <b>presión atmosférica</b> es la fuerza con la que ese aire empuja sobre cada trozo de superficie. Al nivel del mar es de unos <b>1013 hPa</b> (hectopascales), lo mismo que si tuviéramos una columna de 10 metros de agua encima.</p>
<p><b>Por qué baja al subir:</b> cuanto más alto estamos, menos aire queda por encima y menos pesa. Cerca del suelo, la presión baja aproximadamente <b>1 hPa cada 8 metros</b>.</p>
<p><b>Analogía para el aula:</b> una pila de colchonetas. La de abajo está muy aplastada (mucha presión); la de arriba, casi nada.</p>
<p><b>Unidades:</b> el BMP280 da la presión en pascales (Pa). 100 Pa = 1 hPa. En el parte del tiempo se usan hPa o milibares (son lo mismo).</p>''', 'azul')

BMP280 = ('Sensor BMP280: qué mide', '''
<p>El BMP280 (de Bosch) es un <b>barómetro digital</b>: mide la <b>presión del aire</b> y la <b>temperatura</b>. Dentro tiene una membrana diminuta que se deforma con la presión; un circuito convierte esa deformación en un número.</p>
<ul><li><b>Presión:</b> de 300 a 1100 hPa, con una resolución que permite notar cambios de altura de unos pocos centímetros.</li>
<li><b>Altura:</b> no la mide directamente: la <b>calcula</b> a partir de la presión, comparándola con la presión de un punto de referencia (el suelo).</li>
<li><b>Temperatura:</b> la usa sobre todo para corregir la medida de presión.</li></ul>
<p><b>Limitación:</b> si cambia el tiempo (llega una borrasca), la presión cambia aunque no nos movamos. Por eso se fija la altitud de referencia justo antes de cada lanzamiento.</p>''', 'azul')

DHT22 = ('Sensor DHT22: temperatura y humedad', '''
<p>El DHT22 (también llamado AM2302) mide la <b>temperatura</b> del aire (de −40 a 80 °C, con un error de unos ±0,5 °C) y la <b>humedad relativa</b> (de 0 a 100 %).</p>
<p><b>Humedad relativa:</b> indica cuánto vapor de agua tiene el aire comparado con el máximo que podría tener a esa temperatura. Al 100 % el aire está «lleno» y aparecen la niebla o el rocío.</p>
<p><b>Por qué tarda:</b> el sensor solo da una lectura nueva cada 2 segundos. Si se le pregunta más rápido, devuelve el último valor.</p>
<p><b>Por qué usarlo además del de la placa:</b> el chip ESP32 se calienta al trabajar y el sensor de la placa nota ese calor. El DHT22, separado, mide mejor el aire exterior.</p>''', 'verde')

ACELEROMETRO = ('El acelerómetro y la caída libre', '''
<p>Un <b>acelerómetro</b> mide la aceleración: lo rápido que cambia la velocidad. Quieto sobre la mesa marca unos <b>9,8 m/s²</b> en el eje vertical: es la gravedad que lo «sujeta» contra la mesa.</p>
<p><b>En caída libre</b> marca casi 0: el sensor cae junto con la placa y no nota ningún apoyo (es la sensación de ingravidez de los astronautas, que están en caída libre continua alrededor de la Tierra).</p>
<p><b>Con el paracaídas abierto</b> el CanSat alcanza enseguida una velocidad constante (velocidad límite). Como la velocidad ya no cambia, el sensor vuelve a marcar unos 9,8 m/s².</p>
<p><b>En el aterrizaje</b> la velocidad cambia de golpe y aparece un pico muy alto. Así detectamos el impacto.</p>''', 'rosa')

WIFI = ('¿Cómo viajan los datos por WiFi?', '''
<p>El WiFi usa <b>ondas de radio</b> de 2,4 GHz: invisibles, a la velocidad de la luz. La placa del CanSat las emite con una pequeña antena dibujada en la propia placa.</p>
<p><b>Punto de acceso:</b> la estación de tierra crea su propia red WiFi (como un móvil que comparte datos). No hace falta router ni internet.</p>
<p><b>Alcance:</b> en campo abierto, de unas decenas de metros a más de cien. El metal, el agua y los cuerpos lo reducen mucho: una lata de aluminio cerrada o una persona delante pueden cortar la señal.</p>
<p><b>Por qué no ESP-NOW ni LoRa:</b> el firmware oficial de MicroBlocks para esta placa no incluye ESP-NOW, y LoRa exige un módulo extra y más cableado. La biblioteca WiFi Radio es oficial y suficiente para lanzamientos desde poca altura.</p>''', 'azul')

I2C = ('¿Qué es I2C?', '''
<p>I2C es un «idioma» para que la placa hable con varios sensores usando solo <b>dos cables de datos</b>: <b>SDA</b> (los datos) y <b>SCL</b> (el reloj que marca el ritmo), más alimentación y GND.</p>
<p>Cada sensor tiene una <b>dirección</b>, como un número de casa. En la micro:STEAMakers ya hay dos sensores en ese bus (el de temperatura y humedad y el acelerómetro) y el BMP280 se une a ellos sin molestar.</p>''', 'amarillo')

VARIABLE = ('Variables', '''
<p>Una variable es un espacio de la memoria con nombre donde el programa guarda un dato que puede cambiar. Analogía: una caja con una etiqueta. Se puede <b>mirar</b> lo que hay dentro, <b>cambiarlo</b> o <b>sumarle</b> algo.</p>
<p>Error frecuente: olvidar darle un valor inicial al empezar el programa.</p>''')

BUCLE = ('Bucles', '''
<p>Un bucle repite un grupo de instrucciones. <b>repite N veces</b> se usa cuando sabemos cuántas veces; <b>por siempre</b>, para tareas que no acaban nunca (como medir sin parar).</p>
<p>Idea para el aula: escribir en la pizarra las instrucciones de la cuenta atrás sin bucle y con bucle, y comparar.</p>''')

EVENTO = ('Eventos', '''
<p>Un evento es algo que ocurre (pulsar un botón, recibir un mensaje) y que pone en marcha un guion. En MicroBlocks cada guion con un bloque de inicio funciona a la vez que los demás: es <b>programación concurrente</b>, como varias personas trabajando en paralelo.</p>''')

CONDICIONAL = ('Condicionales', '''
<p>Un condicional (<b>si… si no</b>) elige entre dos caminos según una pregunta que solo puede responderse con verdadero o falso. Por eso el hueco tiene forma de hexágono: ahí solo encajan bloques de verdadero/falso.</p>
<p>El <b>umbral</b> es el valor frontera. Encontrarlo midiendo (y no inventándolo) es parte del método científico.</p>''')

CSV = ('Datos en formato CSV', '''
<p>CSV (valores separados por comas) es un formato de texto: cada línea es una medida y cada valor va separado por una coma. La primera línea suele llevar los nombres de las columnas.</p>
<pre class="code">t,temp,alt
0,19,0
1,19,52</pre>
<p>Se abre con cualquier hoja de cálculo (LibreOffice Calc, Excel, Hojas de cálculo de Google) para hacer gráficas y medias.</p>''', 'verde')

PARACAIDAS = ('La física del paracaídas', '''
<p>Al caer actúan dos fuerzas: el <b>peso</b> (hacia abajo) y la <b>resistencia del aire</b> (hacia arriba), que crece cuanto más rápido se cae y cuanto mayor es la superficie.</p>
<p>Al principio el objeto acelera; la resistencia aumenta hasta igualar al peso y, a partir de ahí, baja a <b>velocidad constante</b> (velocidad límite). Un paracaídas más grande consigue ese equilibrio a menor velocidad.</p>
<p><b>Variables del experimento:</b> cambiamos solo el tamaño (variable independiente), medimos el tiempo (variable dependiente) y mantenemos igual la altura y el peso (variables controladas).</p>''', 'rosa')

BATERIA = ('Capacidad de una batería (mAh)', '''
<p>Los <b>miliamperios hora (mAh)</b> indican cuánta carga guarda una batería. Una batería de 2000 mAh podría dar 2000 mA durante una hora, o 200 mA durante 10 horas.</p>
<p>Duración aproximada = capacidad (mAh) ÷ consumo (mA). En la práctica es algo menor por las pérdidas al convertir el voltaje.</p>''', 'amarillo')

LUZ = ('El sensor de luz', '''
<p>La placa lleva un <b>fototransistor</b>: un componente que deja pasar más corriente cuanta más luz recibe. MicroBlocks lo traduce a un número. No es una unidad física (como los lux), sino un valor relativo: sirve para comparar «más luz» o «menos luz».</p>''', 'amarillo')

FIRMWARE = ('¿Qué es el firmware?', '''
<p>El firmware es el programa interno de la placa. El de MicroBlocks es una «máquina virtual»: un intérprete que ejecuta los bloques al momento. Por eso no hay que compilar y la placa responde en directo.</p>
<p>Se instala una vez. Si se cambia la placa a otro entorno (Arduino, ArduinoBlocks…), hay que volver a instalarlo.</p>''')

ESERO = ('¿Qué es ESERO?', '''
<p>ESERO (European Space Education Resource Office) es la oficina de recursos educativos de la Agencia Espacial Europea (ESA). En España la coordina el Parque de las Ciencias de Granada y ofrece formación, materiales y desafíos para docentes y alumnado: CanSat, Mission X, Astro Pi, Climate Detectives…</p>''', 'azul')

AHT20 = ('El sensor de temperatura de la placa', '''
<p>La micro:STEAMakers lleva en su cara de atrás un pequeño sensor (un <b>AHT20</b>) que mide la <b>temperatura</b> y la <b>humedad relativa</b> del aire. No hay que conectar nada: basta con la biblioteca <b>micro:STEAMakers</b>.</p>
<p><b>Ojo:</b> está muy cerca del chip ESP32, que se calienta al trabajar, sobre todo con el WiFi encendido. Suele marcar 1 o 2 grados de más. Por eso en el CanSat usamos además el <b>DHT22</b>, que va separado de la placa.</p>
<p><b>Experimento rápido:</b> mide en clase, después echa el aliento cerca del sensor y vuelve a medir. La humedad sube enseguida; la temperatura, mucho menos.</p>''', 'verde')

SHIELD = ('¿Por qué montamos el CanSat con la shield?', '''
<p>La placa tiene un conector de borde con pines muy finos. La <b>shield</b> convierte cada pin en una fila de tres patas (<b>G</b> tierra, <b>V</b> alimentación y <b>S</b> señal), así que los sensores se conectan con cables dupont <b>sin soldar</b> y sin protoboard.</p>
<p>Además tiene un conector <b>IIC</b> listo para el BMP280 y puentes para elegir 3,3 V o 5 V. Todo queda firme dentro de la lata y se puede desmontar para reutilizarlo.</p>''', 'azul')

CLIC = ('Probar un bloque haciendo clic', '''
<p>En MicroBlocks cualquier bloque o guion se ejecuta <b>al hacer clic sobre él</b>, sin descargar nada: la placa responde al momento. Es la mejor forma de explorar: haz clic en un bloque de sensor y verás un globo con su valor.</p>
<p>El guion que se está ejecutando se ilumina. Para pararlo todo, botón rojo de arriba a la derecha.</p>''')

ALIMENTAR = ('Una batería que se pueda apagar desde fuera', '''
<p>Elegid una batería USB pequeña que tenga <b>pulsador de encendido</b> y que no se apague sola cuando la placa consume poco. Así se enciende el CanSat justo antes del lanzamiento sin abrir la lata.</p>
<p>Para comparar baterías, pasad de mAh a <b>vatios hora</b>: Wh = voltios × amperios hora. Una de 2500 mAh a 3,7 V guarda unos 9,25 Wh.</p>''', 'amarillo')

MASA = ('Masa y velocidad de bajada', '''
<p>En el concurso CanSat la lata no puede pasar de <b>350 g</b> y debe bajar a una velocidad de entre 6 y 12 m/s (mejor de 8 a 11). En el patio, desde mucha menos altura, nos basta con que baje despacio y aterrice entera.</p>
<p>Pesad el CanSat montado <b>con la batería</b>: es la pieza que más pesa.</p>''', 'rosa')

SEGURIDAD = ('Antes de cada lanzamiento', '''
<p>Comprobad en este orden: batería cargada y encendida, datos llegando a la estación de tierra, altitud de referencia puesta a cero en el suelo, paracaídas plegado sin cordones enredados y zona de caída despejada.</p>''', 'rosa')

COMPRA = ('Comprar el material para la clase', '''
<p>Comprad <b>un 10 % más</b> de cables y sensores: alguno llegará defectuoso o se perderá. Probad cada sensor nada más recibirlo, con el programa de su reto.</p>
<p>Los cables USB baratos a veces <b>solo cargan</b>: comprobad que MicroBlocks reconoce la placa con cada cable y marcad los buenos con cinta de color.</p>''', 'amarillo')
