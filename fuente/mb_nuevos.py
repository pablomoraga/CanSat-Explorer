# -*- coding: utf-8 -*-
"""Programas de MicroBlocks mejorados (caja negra, GPS, programa final y estación de tierra), en los dos idiomas.

Mejoras respecto a la primera versión (ver «Notas técnicas» en el área de administración):
- Un archivo nuevo en cada encendido (vuelo1.csv, vuelo2.csv…): si la placa se reinicia en pleno vuelo, no se borra nada.
- Periodo fijo de 1 s con «espera hasta que cronómetro ≥ siguiente» (leer los sensores tarda: con «espera 1000 ms» el ritmo se retrasa).
- Presión en la caja negra (la misión primaria del desafío CanSat pide temperatura y presión).
- El CanSat envía cada medida en una sola línea CSV: lo que llega a tierra y lo que se guarda son exactamente los mismos números.
- La estación de tierra también lo guarda en su memoria.
- GPS por el puerto serie (pin P9), leyendo la frase $GPGGA.
"""
from idioma import t

ARCH = t('archivo', 'file')
SIG = t('siguiente', 'next')
LIN = t('linea', 'line')
FIN = t('fin', 'end')
CAMPOS = t('campos', 'fields')
SATS = t('satelites', 'satellites')
VUELO = t('vuelo', 'flight')
TIERRA = t('tierra', 'ground')


def _nuevo_archivo(base, cabecera):
    return (f"{ARCH} = ('[data:join]' '{base}' ((size ('file names')) + 1) '.csv')\n"
            f"'[file:appendLine]' '{cabecera}' {ARCH}")


def _espera_periodo():
    return (f"  {SIG} += 1000\n"
            f"  waitUntil ((timer) >= {SIG})")


CAJA = f"""whenStarted
{_nuevo_archivo(VUELO, 't,temp,pres,alt')}
scroll_text '{t('PULSA A', 'PRESS A')}'
waitUntil (buttonA)
bmx280_setBaseAltitude 0
resetTimer
{SIG} = 0
repeat 300 {{
  '[file:appendLine]' ('[data:join]' ((timer) / 1000) ',' (temperature_DHT22 1) ',' ('bmx280 pressure') ',' (bmx280_altitudeCentimeters)) {ARCH}
{_espera_periodo()}
}}
'[file:close]' {ARCH}
scroll_text '{t('FIN', 'END')}'"""

# Lector de GPS: junta lo que llega por el puerto serie, separa las frases por el salto de línea
# y, de la frase GGA, saca latitud, longitud y número de satélites.
GPS_LECTOR = f"""whenStarted
'[serial:open]' 9600
gps = ''
lat = ''
lon = ''
{SATS} = 0
forever {{
  gps = ('[data:join]' gps ('[data:convertType]' ('[serial:read]') 'string'))
  {FIN} = ('[data:find]' ('[data:unicodeString]' 10) gps)
  if ({FIN} > 0) {{
    {LIN} = ('[data:copyFromTo]' gps 1 {FIN})
    gps = ('[data:copyFromTo]' gps ({FIN} + 1))
    if (('[data:find]' 'GGA' {LIN}) == 4) {{
      {CAMPOS} = ('[data:split]' {LIN} ',')
      lat = ('[data:join]' (at 3 {CAMPOS}) (at 4 {CAMPOS}))
      lon = ('[data:join]' (at 5 {CAMPOS}) (at 6 {CAMPOS}))
      {SATS} = (at 8 {CAMPOS})
    }}
  }}
  if ((size gps) > 300) {{
    gps = ''
  }}
  waitMillis 20
}}"""

GPS_PRUEBA = GPS_LECTOR + f"""
---
whenStarted
forever {{
  sayIt lat lon {SATS}
  waitMillis 1000
}}
---
whenButtonPressed 'A'
scroll_text ('[data:join]' 'SAT ' {SATS})"""

FINAL_CANSAT = f"""whenStarted
wifiConnect 'CAN1' 'mision2027'
wifiRadio_setGroup 1
{_nuevo_archivo(VUELO, 't,temp,hum,pres,alt,lat,lon')}
scroll_text '{t('PULSA A', 'PRESS A')}'
waitUntil (buttonA)
bmx280_setBaseAltitude 0
resetTimer
{SIG} = 0
repeat 600 {{
  {LIN} = ('[data:join]' ((timer) / 1000) ',' (temperature_DHT22 1) ',' (humidity_DHT22 1) ',' ('bmx280 pressure') ',' (bmx280_altitudeCentimeters) ',' lat ',' lon)
  wifiRadio_sendString {LIN}
  '[file:appendLine]' {LIN} {ARCH}
{_espera_periodo()}
}}
'[file:close]' {ARCH}
---
{GPS_LECTOR}
---
whenStarted
waitUntil (buttonA)
waitMillis 5000
waitUntil ((absoluteValue (ms_accel 'z')) > 25)
forever {{
  'play tone' 'nt;a' 1 300
  waitMillis 3000
}}"""

T_ = t('temperatura', 'temperature')
H_ = t('humedad', 'humidity')
A_ = t('altura', 'altitude')
P_ = t('presion', 'pressure')
REC = t('recibidos', 'received')
DATOS = t('datos', 'data')
PANT = t('pantalla', 'screen')

FINAL_TIERRA = f"""whenStarted
OLEDInit_I2C 'OLED_0.96in' '3C' '-' false
OLEDclear
OLEDwrite '{t('ESTACION CAN1', 'STATION CAN1')}' 0 0 false
wifiCreateHotspot 'CAN1' 'mision2027'
wifiRadio_setGroup 1
{_nuevo_archivo(TIERRA, 't,temp,hum,pres,alt,lat,lon')}
{REC} = 0
forever {{
  if (wifiRadio_messageReceived) {{
    {LIN} = (wifiRadio_receivedString)
    '[file:appendLine]' {LIN} {ARCH}
    {DATOS} = ('[data:split]' {LIN} ',' true)
    {T_} = (at 2 {DATOS})
    {H_} = (at 3 {DATOS})
    {P_} = ((at 4 {DATOS}) / 100)
    {A_} = ((at 5 {DATOS}) / 100)
    {REC} += 1
    graphIt {T_} {H_} {A_}
    sendBroadcast '{PANT}'
  }}
}}
---
whenBroadcastReceived '{PANT}'
OLEDfillRect 0 14 128 50 true
OLEDwrite ('[data:join]' 'Temp ' {T_} ' C') 0 16 false
OLEDwrite ('[data:join]' '{t('Pres ', 'Pres ')}' {P_} ' hPa') 0 28 false
OLEDwrite ('[data:join]' 'Alt  ' {A_} ' m') 0 40 false
OLEDwrite ('[data:join]' '{t('Datos ', 'Data ')}' {REC}) 0 52 false"""


# ---------------------------------------------------------------- ESP-NOW (MicroBlocks pilot, biblioteca «ESP Now»)
# Lo mismo que el programa final, pero por ESP-NOW: sin red WiFi. El grupo (0-255) separa a los equipos.
_ESPNOW_INICIO = "'[net:ESPNowSetChannel]' 1\n'[net:ESPNowSetGroup]' 1"
ESPNOW_CANSAT = (FINAL_CANSAT
                 .replace("wifiConnect 'CAN1' 'mision2027'\nwifiRadio_setGroup 1", _ESPNOW_INICIO, 1)
                 .replace(f"wifiRadio_sendString {LIN}", f"espNow_send {LIN}", 1))
ESPNOW_TIERRA = (FINAL_TIERRA
                 .replace("wifiCreateHotspot 'CAN1' 'mision2027'\nwifiRadio_setGroup 1", _ESPNOW_INICIO, 1)
                 .replace(f"  if (wifiRadio_messageReceived) {{\n    {LIN} = (wifiRadio_receivedString)",
                          f"  {LIN} = ('[net:ESPNowReceive]')\n  if ((size {LIN}) > 0) {{", 1))
assert 'wifi' not in ESPNOW_CANSAT and 'wifi' not in ESPNOW_TIERRA

_N = t('numero', 'number')
_PRI = t('primero', 'first')
_PER = t('perdidos', 'lost')
ALCANCE_CANSAT = f"""whenStarted
'[net:ESPNowSetGroup]' 1
{_N} = 0
forever {{
  espNow_send_pair 'n' {_N}
  {_N} += 1
  waitMillis 500
}}"""

ALCANCE_TIERRA = f"""whenStarted
'[net:ESPNowSetGroup]' 1
{_PRI} = -1
{REC} = 0
forever {{
  if (espNow_receive_pair) {{
    if ({_PRI} < 0) {{
      {_PRI} = (espNow_last_number)
    }}
    {REC} += 1
    {_PER} = (100 - (({REC} * 100) / (((espNow_last_number) - {_PRI}) + 1)))
    graphIt {_PER}
    sayIt ('[data:join]' {_PER} ' %')
  }}
}}"""
