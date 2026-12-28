"""Optional MicroPython versions of the challenges (they use the cansat.py module)."""

MP_NOTA = ('Optional, for those who want to move on to text. You need the board with MicroPython and the '
           '<code>cansat.py</code> file copied onto it: we explain it in <a href="../microblocks/opcion-micropython.html">MicroPython option</a>. '
           'Text messages appear in the Thonny shell.')

MP = {
    'hola-espacio': '''
from cansat import *

print('CAN-1 READY')
pantalla('.#.#. ##### ##### .###. ..#..')   # a heart
''',
    'cuenta-atras': '''
from cansat import *
import time

count = 9
for i in range(10):
    cifra(count)
    tono(523, 100)
    time.sleep_ms(900)
    count = count - 1
print('LIFTOFF!')
pantalla('..#.. .###. #.#.# ..#.. ..#..')
''',
    'botones-de-mando': '''
from cansat import *
import time

while True:
    if boton_a():
        pantalla('..#.. .###. #.#.# ..#.. ..#..')
        tono(784, 200)
    if boton_b():
        pantalla('..... ..#.. .###. ..... #####')
        tono(262, 200)
    time.sleep_ms(50)
''',
    'termometro': '''
from cansat import *
import time

while True:
    print(temperatura(), '°C', humedad(), '%')
    time.sleep(1)
''',
    'grafica-en-directo': '''
from cansat import *
import time

# In Thonny: View > Plotter. It plots the numbers on each line.
while True:
    print(temperatura(), humedad())
    time.sleep_ms(500)
''',
    'sensor-de-luz': '''
from cansat import *
import time

UMBRAL = 20
while True:
    if luz() < UMBRAL:
        pantalla('.##.. ..##. ...#. ..##. .##..', AZUL)      # moon
    else:
        pantalla('#.#.# .###. ##### .###. #.#.#', AMARILLO)  # sun
    time.sleep_ms(200)
''',
    'detector-de-caida': '''
from cansat import *
import time

while True:
    z = aceleracion('z')
    print(z)                      # watch it in the plotter
    if abs(z) > 25:
        print('LANDED!')
        tono(880, 500)
    time.sleep_ms(50)
''',
    'sensor-dht22': '''
from cansat import *
from machine import Pin
import dht
import time

sensor = dht.DHT22(Pin(PIN[1]))   # signal on P1

while True:
    sensor.measure()
    print(sensor.temperature(), temperatura())   # DHT22 against the board
    time.sleep(2)
''',
    'barometro': '''
from cansat import *
import time

bmp = BMP280()
bmp.suelo()                       # this is altitude 0
while True:
    print(bmp.altura_cm(), 'cm  ', bmp.presion(), 'hPa')
    time.sleep_ms(500)
''',
    'caja-negra': '''
from cansat import *
from machine import Pin
import dht
import time

sensor = dht.DHT22(Pin(PIN[1]))
bmp = BMP280()
carpeta = sd_monta()              # '/sd' if there is a microSD card; otherwise the board's memory
archivo = nuevo_archivo(carpeta)  # vuelo1.csv, vuelo2.csv…: a flight is never deleted
print('Saving to', archivo)

print('Press A to start')
while not boton_a():
    time.sleep_ms(20)
bmp.suelo()
start = time.ticks_ms()
next_t = 0

with open(archivo, 'w') as f:
    f.write('t,temp,pres,alt\\n')
    for i in range(300):
        sensor.measure()
        t = time.ticks_diff(time.ticks_ms(), start) // 1000
        f.write('{},{},{},{}\\n'.format(t, sensor.temperature(), bmp.presion(), bmp.altura_cm()))
        f.flush()                 # written to the card now, even if the battery is cut
        next_t += 1000         # fixed 1 s period
        while time.ticks_diff(time.ticks_ms(), start) < next_t:
            time.sleep_ms(5)
print('END')
''',
    'mensajes-wifi': '''
# In MicroPython we use ESP-NOW: the direct radio between ESP32 boards.
# This version does NOT talk to boards running MicroBlocks.

# --- Ground station ---
from cansat import *
import time

radio_inicia('CAN1')
while True:
    m = radio_recibe()
    if m:
        print('Received:', m)
    time.sleep_ms(20)

# --- CanSat (on the other board) ---
# from cansat import *
# import time
# radio_inicia('CAN1')
# while True:
#     if boton_a():
#         radio_envia('HELLO EARTH')
#         time.sleep_ms(300)
''',
    'telemetria': '''
# --- CanSat (sender) ---
from cansat import *
from machine import Pin
import dht
import time

radio_inicia('CAN1')
sensor = dht.DHT22(Pin(PIN[1]))
bmp = BMP280()
bmp.suelo()
while True:
    sensor.measure()
    radio_envia('{},{}'.format(sensor.temperature(), bmp.altura_cm()))
    time.sleep(1)

# --- Ground station (on the other board) ---
# from cansat import *
# import time
# radio_inicia('CAN1')
# while True:
#     m = radio_recibe()
#     if m:
#         temp, alt = m.split(',')
#         print(temp, alt)          # View > Plotter in Thonny
#     time.sleep_ms(20)
''',
}
