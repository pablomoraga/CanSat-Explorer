"""Website structure (English version)."""
import s_empezar
import s_material
import s_microblocks
import s_programas
import s_mision
import s_datos
import s_docentes
import posit as PO

# Todas las páginas disponibles, por slug
_TODAS = {}
for mod in (s_empezar, s_material, s_microblocks, s_mision, s_datos, s_docentes):
    for p in mod.SECCION['paginas']:
        _TODAS[p['slug']] = p
for p in s_programas.P:
    _TODAS[p['slug']] = p

# Renombrados (slug antiguo -> nuevo)
RENOMBRA = {'placa': 'conoce-la-placa', 'la-mision': 'cansat-explorer'}
for viejo, nuevo in RENOMBRA.items():
    _TODAS[nuevo] = _TODAS.pop(viejo)
    _TODAS[nuevo]['slug'] = nuevo
_TODAS['cansat-explorer']['titulo'] = 'CanSat Explorer: the primary-school mission'


# Páginas nuevas (microSD, GPS, LoRa, conexionado) y «Fuentes y créditos»: s_ampliacion.py
import s_ampliacion as _AMP  # noqa: E402
for _p in _AMP.PAGINAS_PLACA + _AMP.PAGINAS_CANSAT:
    _TODAS[_p['slug']] = dict(_p)
_TODAS['creditos'].update(_AMP.FUENTES)


def _sel(*slugs):
    return [_TODAS[s] for s in slugs]


VOLTAJE = ('Why 3.3 V and not 5 V?', '''
<p>The ESP32 chip works at <b>3.3 volts</b>. Its pins can take at most that voltage: if a sensor powered at 5 V sends back a 5 V signal, it may be damaged. With the shield selector on 3.3 V, sensors and board “speak” at the same level.</p>
<p>The DHT22 and BMP280 work perfectly at 3.3 V.</p>''', 'rosa')

MICRO = ('What is a microcontroller?', '''
<p>It is a complete computer on a single chip: processor, memory and pins to connect things. It has no screen or keyboard: it receives data from the sensors, decides according to its program and acts (switching on lights, sending data…).</p>
<p>The <b>ESP32</b> on this board runs at 240 MHz and has two cores, WiFi and Bluetooth. It is much more powerful than a micro:bit V1.</p>''', 'azul')

POSITS = {
    'desafio-esero': [PO.ESERO],
    'conoce-la-placa': [MICRO, PO.I2C],
    'termometro': [PO.AHT20, PO.CLIC],
    'grafica-en-directo': [PO.CSV],
    'sensor-de-luz': [PO.LUZ, PO.CONDICIONAL],
    'detector-de-caida': [PO.ACELEROMETRO],
    'shield': [PO.SHIELD, VOLTAJE],
    'dht22': [PO.DHT22],
    'sensor-dht22': [PO.DHT22, PO.SHIELD],
    'bmp280': [PO.BMP280, PO.PRESION, PO.I2C],
    'barometro': [PO.PRESION, PO.BMP280],
    'energia': [PO.BATERIA, PO.ALIMENTAR],
    'firmware': [PO.FIRMWARE],
    'cuenta-atras': [PO.VARIABLE, PO.BUCLE],
    'botones-de-mando': [PO.EVENTO],
    'caja-negra': [PO.CSV],
    'mensajes-wifi': [PO.WIFI],
    'telemetria': [PO.WIFI],
    'estacion-de-tierra': [PO.WIFI],
    'paracaidas': [PO.PARACAIDAS, PO.MASA],
    'hola-espacio': [PO.CLIC],
    'estructura': [PO.MASA, PO.SHIELD],
    'dia-del-lanzamiento': [PO.SEGURIDAD],
    'pruebas': [PO.SEGURIDAD],
    'lista-de-material': [PO.COMPRA, PO.SHIELD],
    'programa-final': [PO.EVENTO],
    'analizador': [PO.CSV],
}
for slug, lista in POSITS.items():
    _TODAS[slug]['posits'] = lista


SECCIONES = [
    {
        'id': 'desafio', 'num': '01', 'titulo': 'The CanSat challenge', 'corto': 'Challenge',
        'desc': 'The ESA and ESERO European competition, what a CanSat is and how we adapt it for primary school.',
        'intro': '<p>Before programming, get to know the challenge: what the ESERO CanSat challenge is, what a CanSat is, what our primary-school mission is and how the team is organised.</p>',
        'paginas': _sel('desafio-esero', 'que-es-un-cansat', 'cansat-explorer', 'el-equipo', 'seguridad'),
    },
    {
        'id': 'microblocks', 'num': '02', 'titulo': 'Learn MicroBlocks', 'corto': 'MicroBlocks',
        'desc': 'Open the editor, prepare the board, get to know the window and your first programs: messages, countdown and buttons.',
        'intro': '<p>Learn to program with blocks. Follow the pages in order: in one session you will have the board connected and obeying, and with challenges 1 to 3 you will learn sequences, variables, loops and events.</p>',
        'paginas': _sel('que-es-microblocks', 'abrir-y-conectar', 'firmware', 'la-ventana', 'bibliotecas',
                        'bloques-mas-usados', 'hola-espacio', 'cuenta-atras', 'botones-de-mando', 'guardar-y-abrir', 'problemas', 'opcion-micropython'),
    },
    {
        'id': 'placa', 'num': '03', 'titulo': 'The micro:STEAMakers board', 'corto': 'Board',
        'desc': 'Its built-in sensors, the shield, the DHT22 and BMP280 sensors and the battery, with a challenge for each.',
        'intro': '<p>Discover everything the board can measure and how to connect external sensors without soldering. Each component has its own hands-on challenge (4 to 9).</p>',
        'paginas': _sel('conoce-la-placa', 'termometro', 'grafica-en-directo', 'sensor-de-luz', 'detector-de-caida',
                        'shield', 'dht22', 'sensor-dht22', 'bmp280', 'barometro', 'energia',
                        'microsd', 'gps', 'lora'),
    },
    {
        'id': 'cansat', 'num': '04', 'titulo': 'Build your CanSat Explorer', 'corto': 'Build',
        'desc': 'Black box, WiFi communication, telemetry, structure, parachute, launch and data analysis.',
        'intro': '<p>With what you have learnt, build the satellite: first the programs it needs to fly (challenges 10 to 12), then the structure and the parachute, the tests, the launch and the data analysis.</p>',
        'paginas': _sel('lista-de-material', 'caja-negra', 'mensajes-wifi', 'telemetria', 'esp-now', 'estructura', 'lata-layerling', 'paracaidas',
                        'conexionado', 'programa-final', 'estacion-de-tierra', 'pruebas', 'dia-del-lanzamiento',
                        'analizador', 'leer-graficas', 'contar-la-mision'),
    },
    {
        'id': 'docentes', 'num': '05', 'titulo': 'For teachers', 'corto': 'Teachers',
        'desc': 'Timing, curriculum, assessment, glossary and credits.',
        'intro': s_docentes.SECCION['intro'],
        'paginas': _sel('temporalizacion', 'curriculo', 'evaluacion', 'glosario', 'creditos'),
    },
]

# Para reescribir enlaces antiguos dentro de los textos
SECCION_DE = {p['slug']: s['id'] for s in SECCIONES for p in s['paginas']}
INDICE_ANTIGUO = {'empezar': 'desafio', 'material': 'placa', 'microblocks': 'microblocks', 'programas': 'microblocks',
                  'mision': 'cansat', 'datos': 'cansat', 'docentes': 'docentes'}
N_RETOS = len(s_programas.P)
