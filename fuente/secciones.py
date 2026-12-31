"""Organización de la web en bloques: desafío, MicroBlocks, placa, CanSat y profesorado."""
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
_TODAS['cansat-explorer']['titulo'] = 'CanSat Explorer: la misión en Primaria'


# Páginas nuevas (microSD, GPS, LoRa, conexionado) y «Fuentes y créditos»: s_ampliacion.py
import s_ampliacion as _AMP  # noqa: E402
for _p in _AMP.PAGINAS_PLACA + _AMP.PAGINAS_CANSAT:
    _TODAS[_p['slug']] = dict(_p)
_TODAS['creditos'].update(_AMP.FUENTES)


def _sel(*slugs):
    return [_TODAS[s] for s in slugs]


VOLTAJE = ('¿Por qué 3,3 V y no 5 V?', '''
<p>El chip ESP32 trabaja a <b>3,3 voltios</b>. Sus patas soportan como mucho esa tensión: si un sensor alimentado a 5 V le devuelve una señal de 5 V, puede dañarse. Con el selector de la shield en 3,3 V, sensores y placa «hablan» al mismo nivel.</p>
<p>El DHT22 y el BMP280 funcionan perfectamente a 3,3 V.</p>''', 'rosa')

MICRO = ('¿Qué es un microcontrolador?', '''
<p>Es un ordenador completo en un solo chip: procesador, memoria y patas para conectar cosas. No tiene pantalla ni teclado: recibe datos de los sensores, decide según su programa y actúa (encender luces, enviar datos…).</p>
<p>El <b>ESP32</b> de esta placa funciona a 240 MHz, tiene dos núcleos, WiFi y Bluetooth. Es mucho más potente que el de una micro:bit V1.</p>''', 'azul')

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
        'id': 'desafio', 'num': '01', 'titulo': 'El desafío CanSat', 'corto': 'Desafío',
        'desc': 'El concurso europeo de ESA y ESERO, qué es un CanSat y cómo lo adaptamos a Primaria.',
        'intro': '<p>Antes de programar, conoce el reto: qué es el desafío CanSat de ESERO, qué es un CanSat, cuál es nuestra misión en Primaria y cómo se organiza el equipo.</p>',
        'paginas': _sel('desafio-esero', 'que-es-un-cansat', 'cansat-explorer', 'el-equipo', 'seguridad'),
    },
    {
        'id': 'microblocks', 'num': '02', 'titulo': 'Aprende MicroBlocks', 'corto': 'MicroBlocks',
        'desc': 'Abrir el editor, preparar la placa, conocer la ventana y tus primeros programas: mensajes, cuenta atrás y botones.',
        'intro': '<p>Aprende a programar con bloques. Sigue las páginas en orden: en una sesión tendrás la placa conectada y obedeciendo, y con los retos 1 a 3 aprenderás secuencias, variables, bucles y eventos.</p>',
        'paginas': _sel('que-es-microblocks', 'abrir-y-conectar', 'firmware', 'la-ventana', 'bibliotecas',
                        'bloques-mas-usados', 'hola-espacio', 'cuenta-atras', 'botones-de-mando', 'guardar-y-abrir', 'problemas', 'opcion-micropython'),
    },
    {
        'id': 'placa', 'num': '03', 'titulo': 'La placa micro:STEAMakers', 'corto': 'Placa',
        'desc': 'Sus sensores integrados, la shield, los sensores DHT22 y BMP280 y la batería, con retos para cada uno.',
        'intro': '<p>Descubre todo lo que sabe medir la placa y cómo conectarle sensores externos sin soldar. Cada componente tiene su reto práctico (del 4 al 9).</p>',
        'paginas': _sel('conoce-la-placa', 'termometro', 'grafica-en-directo', 'sensor-de-luz', 'detector-de-caida',
                        'shield', 'dht22', 'sensor-dht22', 'bmp280', 'barometro', 'energia',
                        'microsd', 'gps', 'lora'),
    },
    {
        'id': 'cansat', 'num': '04', 'titulo': 'Construye tu CanSat Explorer', 'corto': 'Construye',
        'desc': 'Caja negra, comunicación WiFi, telemetría, estructura, paracaídas, lanzamiento y análisis de datos.',
        'intro': '<p>Con lo aprendido, construid el satélite: primero los programas que necesita para volar (retos 10 a 12), después la estructura y el paracaídas, las pruebas, el lanzamiento y el análisis de los datos.</p>',
        'paginas': _sel('lista-de-material', 'caja-negra', 'mensajes-wifi', 'telemetria', 'esp-now', 'estructura', 'lata-layerling', 'paracaidas',
                        'conexionado', 'programa-final', 'estacion-de-tierra', 'pruebas', 'dia-del-lanzamiento',
                        'analizador', 'leer-graficas', 'contar-la-mision'),
    },
    {
        'id': 'docentes', 'num': '05', 'titulo': 'Para el profesorado', 'corto': 'Profesorado',
        'desc': 'Temporalización, currículo, evaluación, glosario y créditos.',
        'intro': s_docentes.SECCION['intro'],
        'paginas': _sel('temporalizacion', 'curriculo', 'evaluacion', 'glosario', 'creditos'),
    },
]

# Para reescribir enlaces antiguos dentro de los textos
SECCION_DE = {p['slug']: s['id'] for s in SECCIONES for p in s['paginas']}
INDICE_ANTIGUO = {'empezar': 'desafio', 'material': 'placa', 'microblocks': 'microblocks', 'programas': 'microblocks',
                  'mision': 'cansat', 'datos': 'cansat', 'docentes': 'docentes'}
N_RETOS = len(s_programas.P)
