"""Soluciones de los retos en el formato de texto de MicroBlocks (el mismo de los .ubp).

Cada entrada: slug -> lista de (subtítulo o None, nombre del archivo, programa, descripción).
Los guiones de un mismo programa se separan con una línea «---».
"""
from mb_panel import bm

FLECHA = bm('..#..', '.###.', '#.#.#', '..#..', '..#..')
SUELO = bm('.....', '..#..', '.###.', '.....', '#####')
LUNA = bm('.##..', '..##.', '...#.', '..##.', '.##..')
SOL = bm('#.#.#', '.###.', '#####', '.###.', '#.#.#')

RED = "'CAN1' 'mision2027'"

SOLUCIONES = {
    'hola-espacio': [(None, 'reto01-hola-espacio', """whenStarted
scroll_text 'CAN-1 LISTO'""", 'Reto 1 · ¡Hola, espacio!')],

    'cuenta-atras': [(None, 'reto02-cuenta-atras', """whenStarted
cuenta = 9
repeat 10 {
  displayCharacter cuenta
  'play tone' 'nt;c' 0 100
  waitMillis 900
  cuenta += -1
}
scroll_text 'DESPEGUE'""", 'Reto 2 · Cuenta atrás')],

    'botones-de-mando': [(None, 'reto03-botones-de-mando', f"""whenButtonPressed 'A'
'[display:mbDisplay]' {FLECHA}
'play tone' 'nt;g' 1 200
---
whenButtonPressed 'B'
'[display:mbDisplay]' {SUELO}
'play tone' 'nt;c' 0 200""", 'Reto 3 · Los botones de mando')],

    'termometro': [(None, 'reto04-termometro', """whenStarted
forever {
  scroll_text ('[data:join]' (ms_temperature) 'C')
  waitMillis 1000
}""", 'Reto 4 · El termómetro de la placa')],

    'grafica-en-directo': [(None, 'reto05-grafica-en-directo', """whenStarted
forever {
  graphIt (ms_temperature) (ms_humidity)
  waitMillis 500
}""", 'Reto 5 · Gráfica en directo')],

    'sensor-de-luz': [(None, 'reto06-sol-o-sombra', f"""whenStarted
forever {{
  if ((ms_light) < 20) {{
    '[display:mbDisplay]' {LUNA}
  }} else {{
    '[display:mbDisplay]' {SOL}
  }}
  waitMillis 200
}}""", 'Reto 6 · ¿Sol o sombra?')],

    'detector-de-caida': [(None, 'reto07-detector-de-caida', """whenStarted
forever {
  graphIt (ms_accel 'z')
  waitMillis 50
}
---
whenStarted
forever {
  if ((absoluteValue (ms_accel 'z')) > 25) {
    scroll_text 'TOCADO'
    'play tone' 'nt;a' 1 500
  }
}""", 'Reto 7 · Detector de caída')],

    'sensor-dht22': [(None, 'reto08-sensor-dht22', """whenStarted
forever {
  graphIt (temperature_DHT22 1) (ms_temperature)
  waitMillis 2000
}""", 'Reto 8 · El sensor DHT22')],

    'barometro': [(None, 'reto09-barometro', """whenStarted
bmx280_setBaseAltitude 0
forever {
  graphIt (bmx280_altitudeCentimeters)
  sayIt ('[data:join]' (('bmx280 pressure') / 100) ' hPa')
  waitMillis 500
}""", 'Reto 9 · Presión y altura con el BMP280')],

    'caja-negra': [(None, 'reto10-caja-negra', """whenStarted
'[file:delete]' 'vuelo.csv'
'[file:appendLine]' 't,temp,alt' 'vuelo.csv'
scroll_text 'PULSA A'
waitUntil (buttonA)
bmx280_setBaseAltitude 0
resetTimer
repeat 300 {
  '[file:appendLine]' ('[data:join]' ((timer) / 1000) ',' (temperature_DHT22 1) ',' (bmx280_altitudeCentimeters)) 'vuelo.csv'
  waitMillis 1000
}
'[file:close]' 'vuelo.csv'
scroll_text 'FIN'""", 'Reto 10 · La caja negra')],

    'mensajes-wifi': [
        ('Estación de tierra', 'reto11-tierra', f"""whenStarted
wifiCreateHotspot {RED}
wifiRadio_setGroup 1
forever {{
  if (wifiRadio_messageReceived) {{
    scroll_text (wifiRadio_receivedString)
  }}
}}""", 'Reto 11 · Estación de tierra'),
        ('CanSat', 'reto11-cansat', f"""whenStarted
wifiConnect {RED}
wifiRadio_setGroup 1
scroll_text 'OK'
---
whenButtonPressed 'A'
wifiRadio_sendString 'HOLA TIERRA'""", 'Reto 11 · CanSat'),
    ],

    'telemetria': [
        ('CanSat (emisor)', 'reto12-cansat', f"""whenStarted
wifiConnect {RED}
wifiRadio_setGroup 1
bmx280_setBaseAltitude 0
forever {{
  wifiRadio_sendPair 'T' (temperature_DHT22 1)
  wifiRadio_sendPair 'A' (bmx280_altitudeCentimeters)
  waitMillis 1000
}}""", 'Reto 12 · CanSat (emisor)'),
        ('Estación de tierra (receptor)', 'reto12-tierra', f"""whenStarted
wifiCreateHotspot {RED}
wifiRadio_setGroup 1
forever {{
  if (wifiRadio_messageReceived) {{
    if ((wifiRadio_receivedString) == 'T') {{
      temperatura = (wifiRadio_receivedInteger)
    }}
    if ((wifiRadio_receivedString) == 'A') {{
      altura = (wifiRadio_receivedInteger)
    }}
  }}
}}
---
whenStarted
forever {{
  graphIt temperatura altura
  waitMillis 1000
}}""", 'Reto 12 · Estación de tierra (receptor)'),
    ],
}


# Programa final (página «El programa final del CanSat» y «La estación de tierra») ---------------------
FINAL_CANSAT = """whenStarted
wifiConnect 'CAN1' 'mision2027'
wifiRadio_setGroup 1
'[file:delete]' 'vuelo.csv'
'[file:appendLine]' 't,temp,hum,alt' 'vuelo.csv'
scroll_text 'PULSA A'
waitUntil (buttonA)
bmx280_setBaseAltitude 0
resetTimer
repeat 600 {
  t = ((timer) / 1000)
  temp = (temperature_DHT22 1)
  hum = (humidity_DHT22 1)
  alt = (bmx280_altitudeCentimeters)
  wifiRadio_sendPair 'T' temp
  wifiRadio_sendPair 'H' hum
  wifiRadio_sendPair 'A' alt
  '[file:appendLine]' ('[data:join]' t ',' temp ',' hum ',' alt) 'vuelo.csv'
  waitMillis 1000
}
'[file:close]' 'vuelo.csv'
---
whenStarted
waitUntil (buttonA)
waitMillis 5000
waitUntil ((absoluteValue (ms_accel 'z')) > 25)
forever {
  'play tone' 'nt;a' 1 300
  waitMillis 3000
}"""

FINAL_TIERRA = """whenStarted
OLEDInit_I2C 'OLED_0.96in' '3C' '-' false
OLEDclear
OLEDwrite 'ESTACION CAN1' 0 0 false
wifiCreateHotspot 'CAN1' 'mision2027'
wifiRadio_setGroup 1
recibidos = 0
forever {
  if (wifiRadio_messageReceived) {
    nombre = (wifiRadio_receivedString)
    if (nombre == 'T') {
      temperatura = (wifiRadio_receivedInteger)
    }
    if (nombre == 'H') {
      humedad = (wifiRadio_receivedInteger)
    }
    if (nombre == 'A') {
      altura = ((wifiRadio_receivedInteger) / 100)
      recibidos += 1
      graphIt temperatura humedad altura
      sendBroadcast 'pantalla'
    }
  }
}
---
whenBroadcastReceived 'pantalla'
OLEDfillRect 0 14 128 50 true
OLEDwrite ('[data:join]' 'Temp ' temperatura ' C') 0 16 false
OLEDwrite ('[data:join]' 'Hum  ' humedad ' %') 0 28 false
OLEDwrite ('[data:join]' 'Alt  ' altura ' m') 0 40 false
OLEDwrite ('[data:join]' 'Datos ' recibidos) 0 52 false"""


# Versiones mejoradas (archivo nuevo en cada encendido, periodo fijo, presión, GPS y línea CSV): mb_nuevos.py
from mb_nuevos import CAJA as _CAJA, FINAL_CANSAT, FINAL_TIERRA  # noqa: E402,F811
from idioma import t as _t  # noqa: E402
SOLUCIONES['caja-negra'] = [(None, 'reto10-caja-negra', _CAJA, _t('Reto 10 · La caja negra', 'Challenge 10 · The black box'))]
