# cansat.py · CanSat Explorer
# Ayudas en MicroPython para la placa ESP32 micro:STEAMakers.
# Copia este archivo a la placa (con Thonny: Archivo > Guardar como > Dispositivo MicroPython).
# Licencia: CC BY-NC-ND 4.0 · Pablo Moraga

from machine import Pin, I2C, ADC, PWM
import time
import struct
import neopixel

# --- Pines -----------------------------------------------------------------
# Pines del conector de borde (P0..P20) y su número de GPIO en el ESP32
PIN = {0: 12, 1: 14, 2: 32, 3: 13, 4: 27, 5: 0, 6: 2, 7: 25, 8: 4, 9: 16, 10: 26,
       11: 17, 12: 15, 13: 18, 14: 19, 15: 23, 16: 5, 19: 22, 20: 21}

i2c = I2C(0, scl=Pin(22), sda=Pin(21), freq=100000)
_boton_a = Pin(0, Pin.IN, Pin.PULL_UP)
_boton_b = Pin(17, Pin.IN, Pin.PULL_UP)
_luz = ADC(Pin(39))
_luz.atten(ADC.ATTN_11DB)
_matriz = neopixel.NeoPixel(Pin(13), 25)
_ZUMBADOR = 33


def boton_a():
    return _boton_a.value() == 0


def boton_b():
    return _boton_b.value() == 0


def luz():
    """Luz de 0 (oscuro) a 100 (mucha luz), valor relativo."""
    return _luz.read() * 100 // 4095


# --- Pantalla de 25 LED ----------------------------------------------------
ROJO, VERDE, AZUL, AMARILLO, BLANCO = (40, 0, 0), (0, 40, 0), (0, 0, 40), (40, 30, 0), (30, 30, 30)

CIFRAS = {
    '0': '.###. #...# #...# #...# .###.', '1': '..#.. .##.. ..#.. ..#.. .###.',
    '2': '.###. ....# .###. #.... #####', '3': '####. ....# .###. ....# ####.',
    '4': '#..#. #..#. ##### ...#. ...#.', '5': '##### #.... ####. ....# ####.',
    '6': '.###. #.... ####. #...# .###.', '7': '##### ...#. ..#.. .#... .#...',
    '8': '.###. #...# .###. #...# .###.', '9': '.###. #...# .#### ....# .###.',
}


def pantalla(dibujo, color=ROJO):
    """dibujo: 25 caracteres, '#' encendido y '.' apagado (se pueden separar con espacios)."""
    d = dibujo.replace(' ', '')
    for i in range(25):
        _matriz[i] = color if i < len(d) and d[i] == '#' else (0, 0, 0)
    _matriz.write()


def limpia():
    _matriz.fill((0, 0, 0))
    _matriz.write()


def cifra(n, color=ROJO):
    """Muestra un número del 0 al 9."""
    pantalla(CIFRAS.get(str(n), '.....' * 5), color)


# --- Sonido ----------------------------------------------------------------
def tono(frecuencia, ms):
    z = PWM(Pin(_ZUMBADOR), freq=int(frecuencia), duty=512)
    time.sleep_ms(ms)
    z.deinit()


# --- Temperatura y humedad de la placa (AHT20) -----------------------------
def _aht20():
    i2c.writeto(0x38, bytes([0xAC, 0x33, 0x00]))
    time.sleep_ms(80)
    return i2c.readfrom(0x38, 6)


try:
    i2c.writeto(0x38, bytes([0xBE, 0x08, 0x00]))
    time.sleep_ms(20)
except OSError:
    pass


def temperatura():
    b = _aht20()
    raw = ((b[3] & 0x0F) << 16) | (b[4] << 8) | b[5]
    return round(raw * 200 / 1048576 - 50, 1)


def humedad():
    b = _aht20()
    raw = (b[1] << 12) | (b[2] << 4) | (b[3] >> 4)
    return round(raw * 100 / 1048576)


# --- Acelerómetro (MPU6050) ------------------------------------------------
try:
    i2c.writeto_mem(0x68, 0x6B, b'\x00')  # despertar
except OSError:
    pass


def aceleracion(eje='z'):
    """Aceleración en m/s² en el eje 'x', 'y' o 'z'."""
    d = i2c.readfrom_mem(0x68, 0x3B, 6)
    x, y, z = struct.unpack('>hhh', d)
    v = {'x': -x, 'y': y, 'z': z}[eje]
    return round(v / 16384 * 9.81, 1)


# --- Presión y altura (BMP280 / BME280) ------------------------------------
class BMP280:
    def __init__(self):
        dirs = [a for a in (0x76, 0x77) if a in i2c.scan()]
        if not dirs:
            raise OSError('No encuentro el BMP280: revisa los cables')
        self.a = dirs[0]
        c = i2c.readfrom_mem(self.a, 0x88, 24)
        (self.T1, self.T2, self.T3, self.P1, self.P2, self.P3, self.P4,
         self.P5, self.P6, self.P7, self.P8, self.P9) = struct.unpack('<HhhHhhhhhhhh', c)
        i2c.writeto_mem(self.a, 0xF5, b'\x10')  # filtro suave
        i2c.writeto_mem(self.a, 0xF4, b'\x57')  # temperatura x2, presión x16, modo normal
        time.sleep_ms(100)
        self.p0 = self.presion()

    def _leer(self):
        d = i2c.readfrom_mem(self.a, 0xF7, 6)
        adc_p = (d[0] << 12) | (d[1] << 4) | (d[2] >> 4)
        adc_t = (d[3] << 12) | (d[4] << 4) | (d[5] >> 4)
        v1 = (adc_t / 16384 - self.T1 / 1024) * self.T2
        v2 = ((adc_t / 131072 - self.T1 / 8192) ** 2) * self.T3
        t_fine = v1 + v2
        temp = t_fine / 5120
        v1 = t_fine / 2 - 64000
        v2 = v1 * v1 * self.P6 / 32768 + v1 * self.P5 * 2
        v2 = v2 / 4 + self.P4 * 65536
        v1 = (self.P3 * v1 * v1 / 524288 + self.P2 * v1) / 524288
        v1 = (1 + v1 / 32768) * self.P1
        if v1 == 0:
            return temp, 0
        p = (1048576 - adc_p - v2 / 4096) * 6250 / v1
        p += (self.P9 * p * p / 2147483648 + p * self.P8 / 32768 + self.P7) / 16
        return temp, p

    def temperatura(self):
        return round(self._leer()[0], 1)

    def presion(self):
        """Presión en hectopascales (hPa)."""
        return round(self._leer()[1] / 100, 2)

    def suelo(self):
        """Toma la presión actual como altura 0."""
        self.p0 = self.presion()

    def altura_cm(self):
        p = self.presion()
        return round(4433000 * (1 - (p / self.p0) ** (1 / 5.255)))


# --- Comunicación por radio (ESP-NOW) --------------------------------------
# ESP-NOW es la radio directa entre placas ESP32: no hace falta red WiFi ni contraseña.
# Enviamos «a todos» (dirección ff:ff:ff:ff:ff:ff) y cada mensaje lleva delante el nombre
# del equipo, así varias parejas pueden usar el mismo canal sin mezclar sus datos.
# Ojo: estas placas NO se entienden con las que usan WiFi Radio de MicroBlocks.
_e = None
_EQUIPO = 'CAN1'
_TODOS = b'\xff' * 6
_ultimo = None        # dirección de la última placa que nos envió algo


def radio_inicia(equipo='CAN1', canal=1, largo_alcance=False):
    """Activa ESP-NOW. El CanSat y su estación usan el mismo equipo y el mismo canal (1 a 13).
    largo_alcance=True activa el modo LR de Espressif (más alcance, más lento): las dos placas igual."""
    global _e, _EQUIPO
    import network
    import espnow
    _EQUIPO = equipo
    w = network.WLAN(network.STA_IF)
    w.active(True)
    try:
        w.disconnect()               # no debe estar conectada a ninguna red WiFi
    except OSError:
        pass
    w.config(channel=canal)
    if largo_alcance:
        try:
            w.config(protocol=network.MODE_LR)
        except (AttributeError, ValueError, OSError):
            print('Este firmware no tiene modo de largo alcance')
    _e = espnow.ESPNow()
    _e.active(True)
    try:
        _e.add_peer(_TODOS)
    except OSError:
        pass                         # ya estaba añadido


def radio_envia(texto):
    """Envía un texto corto (hasta unos 240 caracteres) a las placas de tu equipo."""
    _e.send(_TODOS, (_EQUIPO + ':' + str(texto)).encode(), False)


def radio_recibe(espera_ms=0):
    """Devuelve el último texto recibido de tu equipo, o None si no ha llegado nada.
    Con espera_ms > 0 espera ese tiempo a que llegue algo."""
    global _ultimo
    mac, msg = _e.recv(espera_ms)
    if not msg:
        return None
    try:
        t = msg.decode()
    except UnicodeError:
        return None
    if t.startswith(_EQUIPO + ':'):
        _ultimo = mac
        return t[len(_EQUIPO) + 1:]
    return None


def radio_senal():
    """Intensidad (RSSI, en dBm) del último mensaje recibido de tu equipo: -40 es muy buena, -90 casi no llega."""
    if _ultimo is None:
        return None
    try:
        return _e.peers_table[_ultimo][0]
    except (KeyError, AttributeError):
        return None


# --- Tarjeta microSD ------------------------------------------------------
# La ranura está en la parte de atrás de la placa y usa el bus SPI: SCK 18 (P13), MISO 19 (P14),
# MOSI 23 (P15) y CS 5 (P16). Esos cuatro pines no se pueden usar para otra cosa si hay tarjeta.
def sd_monta():
    """Monta la microSD en /sd. Devuelve la carpeta donde guardar: '/sd' si hay tarjeta, '' si no
    (entonces se guarda en la memoria interna de la placa)."""
    import os
    from machine import SDCard
    if 'sd' in os.listdir('/'):
        return '/sd'
    try:
        os.mount(SDCard(slot=2, sck=18, miso=19, mosi=23, cs=5), '/sd')
        return '/sd'
    except OSError:
        return ''


def nuevo_archivo(carpeta='', nombre='vuelo'):
    """Nombre libre: vuelo1.csv, vuelo2.csv… Así nunca se borra un vuelo anterior."""
    import os
    n = 1
    while True:
        ruta = '{}/{}{}.csv'.format(carpeta, nombre, n) if carpeta else '{}{}.csv'.format(nombre, n)
        try:
            os.stat(ruta)
            n += 1
        except OSError:
            return ruta


# --- GPS (Keyestudio KS0319, NEO-7M) -----------------------------------------
# VCC -> V, GND -> G y TXD -> S en la fila del pin 9 de la shield (GPIO 16). RXD y PPS no se conectan.
def _grados(valor, hemisferio):
    """'3711.1234', 'N' -> 37.185390 (grados con decimales; negativo al sur y al oeste)."""
    p = valor.index('.') - 2
    g = int(valor[:p]) + float(valor[p:]) / 60
    return round(-g if hemisferio in 'SW' else g, 6)


class GPS:
    def __init__(self):
        from machine import UART
        # tx en GPIO 4 (P8), que no se conecta: el GPIO 17 es el botón B
        self.uart = UART(2, baudrate=9600, rx=16, tx=4)
        self.lat = self.lon = None
        self.satelites = 0
        self._buf = b''

    def lee(self):
        """Llámalo a menudo: lee lo que haya llegado y actualiza lat, lon y satelites."""
        d = self.uart.read()
        if d:
            self._buf += d
        while b'\n' in self._buf:
            linea, self._buf = self._buf.split(b'\n', 1)
            if linea[3:6] == b'GGA':
                c = linea.decode('ascii', 'ignore').split(',')
                if len(c) > 7:
                    self.satelites = int(c[7] or 0)
                    if c[2]:
                        self.lat = _grados(c[2], c[3])
                        self.lon = _grados(c[4], c[5])
        if len(self._buf) > 300:
            self._buf = b''
