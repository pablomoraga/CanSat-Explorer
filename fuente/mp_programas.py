"""Versiones opcionales en MicroPython de los retos (usan el módulo cansat.py)."""

MP_NOTA = ('Opcional, para quien quiera dar el salto al texto. Necesitas la placa con MicroPython y el archivo '
           '<code>cansat.py</code> copiado en ella: lo explicamos en <a href="../microblocks/opcion-micropython.html">Opción MicroPython</a>. '
           'Los mensajes de texto se ven en la consola de Thonny.')

MP = {
    'hola-espacio': '''
from cansat import *

print('CAN-1 LISTO')
pantalla('.#.#. ##### ##### .###. ..#..')   # un corazón
''',
    'cuenta-atras': '''
from cansat import *
import time

cuenta = 9
for i in range(10):
    cifra(cuenta)
    tono(523, 100)
    time.sleep_ms(900)
    cuenta = cuenta - 1
print('¡DESPEGUE!')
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

# En Thonny: Ver > Trazador. Dibuja los números de cada línea.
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
        pantalla('.##.. ..##. ...#. ..##. .##..', AZUL)      # luna
    else:
        pantalla('#.#.# .###. ##### .###. #.#.#', AMARILLO)  # sol
    time.sleep_ms(200)
''',
    'detector-de-caida': '''
from cansat import *
import time

while True:
    z = aceleracion('z')
    print(z)                      # míralo en el trazador
    if abs(z) > 25:
        print('¡TOCADO!')
        tono(880, 500)
    time.sleep_ms(50)
''',
    'sensor-dht22': '''
from cansat import *
from machine import Pin
import dht
import time

sensor = dht.DHT22(Pin(PIN[1]))   # señal en P1

while True:
    sensor.measure()
    print(sensor.temperature(), temperatura())   # DHT22 frente a la placa
    time.sleep(2)
''',
    'barometro': '''
from cansat import *
import time

bmp = BMP280()
bmp.suelo()                       # aquí es la altura 0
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
carpeta = sd_monta()              # '/sd' si hay tarjeta microSD; si no, la memoria de la placa
archivo = nuevo_archivo(carpeta)  # vuelo1.csv, vuelo2.csv…: nunca se borra un vuelo
print('Guardando en', archivo)

print('Pulsa A para empezar')
while not boton_a():
    time.sleep_ms(20)
bmp.suelo()
inicio = time.ticks_ms()
siguiente = 0

with open(archivo, 'w') as f:
    f.write('t,temp,pres,alt\\n')
    for i in range(300):
        sensor.measure()
        t = time.ticks_diff(time.ticks_ms(), inicio) // 1000
        f.write('{},{},{},{}\\n'.format(t, sensor.temperature(), bmp.presion(), bmp.altura_cm()))
        f.flush()                 # se escribe ya en la tarjeta, aunque se corte la batería
        siguiente += 1000         # periodo fijo de 1 s
        while time.ticks_diff(time.ticks_ms(), inicio) < siguiente:
            time.sleep_ms(5)
print('FIN')
''',
    'mensajes-wifi': '''
# En MicroPython usamos ESP-NOW: la radio directa entre placas ESP32.
# Esta versión NO se entiende con las placas que usan MicroBlocks.

# --- Estación de tierra ---
from cansat import *
import time

radio_inicia('CAN1')
while True:
    m = radio_recibe()
    if m:
        print('Recibido:', m)
    time.sleep_ms(20)

# --- CanSat (en la otra placa) ---
# from cansat import *
# import time
# radio_inicia('CAN1')
# while True:
#     if boton_a():
#         radio_envia('HOLA TIERRA')
#         time.sleep_ms(300)
''',
    'telemetria': '''
# --- CanSat (emisor) ---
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

# --- Estación de tierra (en la otra placa) ---
# from cansat import *
# import time
# radio_inicia('CAN1')
# while True:
#     m = radio_recibe()
#     if m:
#         temp, alt = m.split(',')
#         print(temp, alt)          # Ver > Trazador en Thonny
#     time.sleep_ms(20)
''',
}
