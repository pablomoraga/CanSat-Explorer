"""Miniaturas (64×64) de cada componente y material, e ilustraciones del objetivo de los retos."""
import re

K = 'stroke="#0b1a3a" stroke-width="2"'


def _svg(cuerpo, vb='0 0 64 64', aria=''):
    return f'<svg viewBox="{vb}" role="img" aria-label="{aria}">{cuerpo}</svg>'


def _matriz(on, x=20, y=14, paso=5, r=1.7, color='#ff4d3d'):
    s = []
    for f in range(5):
        for c in range(5):
            encendido = (f, c) in on
            s.append(f'<circle cx="{x + c * paso}" cy="{y + f * paso}" r="{r}" fill="{color if encendido else "#3a2a6a"}"/>')
    return ''.join(s)


CORAZON = {(0, 1), (0, 3), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 2)}

M = {
    'placa': ('Placa ESP32 micro:STEAMakers',
              f'<rect x="6" y="6" width="52" height="46" rx="6" fill="#5b2a86" {K}/>'
              f'<rect x="8" y="8" width="48" height="6" rx="3" fill="#7a3fb0"/>'
              + _matriz(CORAZON) +
              f'<circle cx="11" cy="28" r="3.2" fill="#222" stroke="#bbb"/><circle cx="53" cy="28" r="3.2" fill="#222" stroke="#bbb"/>'
              f'<text x="11" y="22" font-size="5" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">A</text>'
              f'<text x="53" y="22" font-size="5" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">B</text>'
              f'<rect x="6" y="46" width="52" height="12" rx="2" fill="#5b2a86" {K}/>'
              + ''.join(f'<rect x="{9 + i * 9.4}" y="48" width="7" height="9" rx="1.5" fill="#e8c24a" stroke="#9a7a1a"/>' for i in range(5))),
    'usb': ('Cable USB de datos',
            f'<path d="M10 50C20 60 40 20 54 30" fill="none" stroke="#0b1a3a" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M10 50C20 60 40 20 54 30" fill="none" stroke="#3c4452" stroke-width="4" stroke-linecap="round"/>'
            f'<rect x="2" y="40" width="14" height="10" rx="2" fill="#2a2f38" {K} transform="rotate(-35 9 45)"/>'
            f'<rect x="50" y="24" width="12" height="9" rx="2" fill="#cfd6df" {K}/><rect x="58" y="26" width="5" height="5" fill="#8d96a3"/>'),
    'shield': ('Keyestudio Sensor Shield V2',
               f'<rect x="4" y="6" width="56" height="52" rx="5" fill="#1d1f23" {K}/>'
               f'<rect x="18" y="10" width="28" height="9" rx="2" fill="#0a0a0a" stroke="#555"/>'
               + ''.join(f'<rect x="{8 + c * 5}" y="{24 + r * 5}" width="4" height="4" fill="{col}"/>'
                         for r in range(6) for c, col in enumerate(('#111', '#d83a2e', '#f4c430')))
               + ''.join(f'<rect x="{41 + c * 5}" y="{24 + r * 5}" width="4" height="4" fill="{col}"/>'
                         for r in range(6) for c, col in enumerate(('#f4c430', '#d83a2e', '#111')))
               + '<rect x="27" y="28" width="10" height="6" rx="1" fill="#2fae4f"/><rect x="27" y="40" width="10" height="6" rx="1" fill="#2fae4f"/>'),
    'dht22': ('Sensor DHT22',
              f'<rect x="12" y="4" width="40" height="44" rx="4" fill="#f4f4f0" {K}/>'
              + ''.join(f'<rect x="{17 + c * 7}" y="{9 + r * 7}" width="4.5" height="4.5" rx="1" fill="#c9ccd1"/>' for r in range(5) for c in range(5))
              + f'<rect x="8" y="46" width="48" height="10" rx="2" fill="#1f63c6" {K}/>'
              + ''.join(f'<rect x="{19 + i * 12}" y="55" width="3" height="8" fill="#d9a72b"/>' for i in range(3))),
    'bmp280': ('Módulo BMP280',
               f'<rect x="8" y="12" width="48" height="36" rx="3" fill="#6a2fb0" {K}/>'
               f'<rect x="26" y="22" width="12" height="12" rx="1" fill="#c9cdd3" stroke="#6b7280"/><circle cx="35" cy="25" r="1.3" fill="#333"/>'
               + ''.join(f'<circle cx="{14 + i * 7.2}" cy="43" r="2.2" fill="#e8c24a" stroke="#9a7a1a"/>' for i in range(6))
               + '<circle cx="14" cy="18" r="3" fill="none" stroke="#e8c24a" stroke-width="1.5"/><circle cx="50" cy="18" r="3" fill="none" stroke="#e8c24a" stroke-width="1.5"/>'),
    'cables': ('Cables dupont',
               ''.join(f'<path d="M8 {14 + i * 12}C26 {4 + i * 12} 38 {28 + i * 12} 56 {14 + i * 12}" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'
                       f'<rect x="2" y="{10 + i * 12}" width="8" height="8" fill="#111"/><rect x="54" y="{10 + i * 12}" width="8" height="8" fill="#111"/>'
                       for i, c in enumerate(('#d83a2e', '#111', '#f4c430', '#2f7bff')))),
    'bateria': ('Batería USB',
                f'<rect x="10" y="8" width="44" height="50" rx="10" fill="#2f6fd0" {K}/>'
                f'<rect x="16" y="14" width="8" height="38" rx="4" fill="#fff" opacity=".25"/>'
                f'<path d="M34 22l-6 12h6l-3 10 9-14h-6l3-8z" fill="#ffd34d" stroke="#0b1a3a" stroke-width="1.4"/>'
                f'<rect x="26" y="4" width="12" height="5" rx="1" fill="#cfd6df" {K}/>'),
    'oled': ('Pantalla OLED 0,96" I2C',
             f'<rect x="6" y="8" width="52" height="48" rx="3" fill="#1f63c6" {K}/>'
             f'<rect x="10" y="16" width="44" height="30" rx="2" fill="#050608"/>'
             f'<text x="32" y="27" font-family="monospace" font-size="7" text-anchor="middle" fill="#7fd6ff">T 21C</text>'
             f'<text x="32" y="38" font-family="monospace" font-size="7" text-anchor="middle" fill="#ffe27a">A 312m</text>'
             + ''.join(f'<circle cx="{20 + i * 8}" cy="12" r="1.8" fill="#e8c24a"/>' for i in range(4))),
    'ordenador': ('Ordenador',
                  f'<rect x="10" y="10" width="44" height="30" rx="3" fill="#263238" {K}/><rect x="13" y="13" width="38" height="24" fill="#ECEFF1"/>'
                  f'<rect x="15" y="16" width="14" height="5" rx="1" fill="#D18C25"/><rect x="17" y="22" width="18" height="5" rx="1" fill="#3A73C9"/><rect x="17" y="28" width="12" height="5" rx="1" fill="#C8443F"/>'
                  f'<path d="M4 46h56l-4 6H8z" fill="#c4ccd6" {K}/>'),
    'microblocks': ('MicroBlocks',
                    f'<rect x="8" y="8" width="48" height="48" rx="10" fill="#263238" {K}/>'
                    '<path d="M16 22h10l2 3h8l2-3h10v10H16z" fill="#D18C25"/><path d="M16 36h10l2 3h8l2-3h10v8H16z" fill="#3A73C9"/>'),
    'lata': ('Bote o lata',
             f'<ellipse cx="32" cy="12" rx="16" ry="5" fill="#dfe5ec" {K}/>'
             f'<path d="M16 12v40c0 3 7 6 16 6s16-3 16-6V12" fill="#c9d1db" {K}/>'
             '<path d="M20 14v40" stroke="#fff" stroke-width="3" opacity=".6"/><rect x="16" y="26" width="32" height="14" fill="#ff7b29" opacity=".9"/>'),
    'impresora': ('Impresora 3D',
                  f'<rect x="8" y="8" width="48" height="48" rx="3" fill="#eceff3" {K}/><rect x="12" y="14" width="40" height="36" fill="#cfd6df"/>'
                  f'<rect x="20" y="16" width="16" height="7" fill="#ff7b29" {K}/><path d="M28 23v6" stroke="#0b1a3a" stroke-width="2"/>'
                  '<rect x="22" y="40" width="20" height="8" rx="1" fill="#2f9e55"/><rect x="14" y="48" width="36" height="3" fill="#555"/>'),
    'tela': ('Tela ligera (ripstop o bolsa)',
             f'<path d="M6 34C6 16 20 6 32 6s26 10 26 28c-5-4-9-4-13 0-4-4-9-4-13 0-4-4-9-4-13 0-4-4-9-4-13 0z" fill="#ff7b29" {K}/>'
             '<path d="M19 9C15 18 15 26 19 34M45 9c4 9 4 17 0 25M32 6v28" stroke="#fff" stroke-width="3" opacity=".8"/>'
             '<path d="M6 34L30 56M58 34L34 56M19 34l12 22M45 34l-12 22" stroke="#0b1a3a" stroke-width="1.3"/><rect x="28" y="54" width="8" height="6" fill="#2f6fd0"/>'),
    'hilo': ('Hilo, aguja y tijeras',
             f'<rect x="10" y="12" width="22" height="40" rx="3" fill="#e8483a" {K}/><rect x="8" y="8" width="26" height="6" rx="2" fill="#b98b5a" {K}/><rect x="8" y="50" width="26" height="6" rx="2" fill="#b98b5a" {K}/>'
             '<path d="M12 20h18M12 26h18M12 32h18M12 38h18M12 44h18" stroke="#9c1f14" stroke-width="1"/>'
             '<path d="M40 8l14 48" stroke="#8d96a3" stroke-width="2.5" stroke-linecap="round"/><ellipse cx="41" cy="12" rx="1.3" ry="3" fill="none" stroke="#0b1a3a" transform="rotate(-16 41 12)"/>'),
    'eva': ('Goma EVA, velcro y bridas',
            f'<rect x="6" y="10" width="34" height="26" rx="2" fill="#2fae4f" {K}/><rect x="16" y="22" width="34" height="26" rx="2" fill="#ffd34d" {K}/>'
            '<path d="M14 54c10-8 26-8 40-2" stroke="#111" stroke-width="3" fill="none" stroke-linecap="round"/><rect x="50" y="48" width="8" height="8" rx="1" fill="#111"/>'),
    'bascula': ('Báscula de cocina',
                f'<rect x="6" y="24" width="52" height="30" rx="6" fill="#eceff3" {K}/><rect x="16" y="32" width="32" height="12" rx="2" fill="#0f1a2e"/>'
                '<text x="32" y="42" text-anchor="middle" font-family="monospace" font-size="9" fill="#7fe07f">312g</text><rect x="10" y="18" width="44" height="7" rx="3" fill="#cfd6df" stroke="#0b1a3a" stroke-width="2"/>'),
    'metro': ('Cinta métrica',
              f'<circle cx="26" cy="32" r="20" fill="#ffd34d" {K}/><circle cx="26" cy="32" r="7" fill="#0b1a3a"/>'
              '<path d="M44 42h18v8H40z" fill="#fff6b0" stroke="#0b1a3a" stroke-width="1.5"/>' + ''.join(f'<path d="M{46 + i * 3} 42v3" stroke="#0b1a3a"/>' for i in range(6))),
    'crono': ('Cronómetro',
              f'<circle cx="32" cy="36" r="22" fill="#fff" {K}/><rect x="28" y="6" width="8" height="8" rx="2" fill="#0b1a3a"/>'
              '<path d="M32 36V20M32 36l9 6" stroke="#e8483a" stroke-width="3" stroke-linecap="round"/>'),
    'cojin': ('Cojín o caja con papel',
              f'<path d="M6 30c0-10 10-12 26-12s26 2 26 12-10 20-26 20S6 40 6 30z" fill="#7fb6ff" {K}/><circle cx="32" cy="32" r="3" fill="#2f6fd0"/>'),
    'vaso': ('Vaso con agua tibia',
             f'<path d="M14 10h36l-5 46H19z" fill="#e8f4ff" {K}/><path d="M16 26h32l-4 30H19z" fill="#5aa9ff" opacity=".8"/>'
             '<path d="M26 4c-3 4 3 4 0 8M36 4c-3 4 3 4 0 8" stroke="#8d96a3" stroke-width="2" fill="none"/>'),
    'escalera': ('Escalera o mesa',
                 f'<path d="M14 58L24 6M44 58L34 6" {K} stroke-width="4"/>' + ''.join(f'<path d="M{17 + i * 1.6} {50 - i * 10}h{26 - i * 3.2}" {K} stroke-width="3"/>' for i in range(5))),
}

REGLAS = [
    (r'oled', 'oled'), (r'impresora|3d', 'impresora'), (r'dht22', 'dht22'), (r'bmp280|bme280|bmx280', 'bmp280'),
    (r'shield', 'shield'), (r'bater', 'bateria'), (r'cable usb|cables usb', 'usb'), (r'cables? dupont|\d cables', 'cables'),
    (r'ordenador|portátil', 'ordenador'), (r'placa', 'placa'), (r'microblocks|biblioteca', 'microblocks'),
    (r'tela|paracaídas', 'tela'), (r'hilo|aguja|costura', 'hilo'), (r'eva|velcro|brida', 'eva'), (r'bote|lata|tubo', 'lata'),
    (r'báscula', 'bascula'), (r'cinta métrica|metro\b', 'metro'), (r'cronómetro', 'crono'), (r'cojín', 'cojin'),
    (r'vaso', 'vaso'), (r'escalera|mesa', 'escalera'),
]


def clave(texto):
    t = re.sub('<[^>]+>', '', texto).lower()
    for patron, k in REGLAS:
        if re.search(patron, t):
            return k
    return None


def mini(k, extra=''):
    if k not in M:
        return ''
    nombre, cuerpo = M[k]
    return f'<span class="mini{extra}" title="{nombre}">{_svg(cuerpo, aria=nombre)}</span>'


def mini_para(texto):
    return mini(clave(texto) or '')


# ---------------------------------------------------------------- objetivo de los retos

def _placa_grande(on, x=0, y=0, esc=1.0, color='#ff4d3d', texto=''):
    return (f'<g transform="translate({x} {y}) scale({esc})">'
            f'<rect x="0" y="0" width="120" height="104" rx="12" fill="#5b2a86" {K}/>'
            + _matriz(on, 40, 26, 10, 3.6, color) +
            '<circle cx="18" cy="52" r="7" fill="#222" stroke="#bbb" stroke-width="1.5"/><circle cx="102" cy="52" r="7" fill="#222" stroke="#bbb" stroke-width="1.5"/>'
            '<text x="18" y="38" font-size="10" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">A</text>'
            '<text x="102" y="38" font-size="10" text-anchor="middle" fill="#fff" font-family="Arial" font-weight="700">B</text>'
            f'{texto}</g>')


def _fig(cuerpo, vb, aria):
    return f'<figure class="obj-fig">{_svg(cuerpo, vb, aria)}</figure>'


_C = {(f, c) for f in range(5) for c in (0,)} | {(0, 1), (0, 2), (4, 1), (4, 2)}
_TRES = {(0, 0), (0, 1), (0, 2), (1, 3), (2, 1), (2, 2), (3, 3), (4, 0), (4, 1), (4, 2)}
_FLECHA = {(0, 2), (1, 1), (1, 2), (1, 3), (2, 0), (2, 2), (2, 4), (3, 2), (4, 2)}
_SOL = {(0, 2), (1, 1), (1, 2), (1, 3), (2, 0), (2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 2)}
_LUNA = {(0, 1), (0, 2), (1, 0), (1, 1), (2, 0), (2, 1), (3, 0), (3, 1), (4, 1), (4, 2)}

T_ = 'font-family="ui-monospace,monospace" font-weight="800"'

OBJ = {
    'hola-espacio': _fig(_placa_grande(_C, 20, 10) +
                         f'<path d="M150 62h40" stroke="#1f63c6" stroke-width="3" stroke-dasharray="4 5"/><text x="210" y="70" {T_} font-size="26" fill="#1f63c6">CAN·1</text>',
                         '0 0 320 124', 'La pantalla de la placa muestra el nombre del CanSat'),
    'cuenta-atras': _fig(_placa_grande(_TRES, 10, 10) +
                         f'<text x="150" y="70" {T_} font-size="30" fill="#d3732a">3·2·1</text>'
                         '<g transform="translate(270 20) rotate(30) scale(.5)"><path d="M0 -40c16 14 18 40 12 70H-12c-6-30-4-56 12-70z" fill="#eef2f7" stroke="#0b1a3a" stroke-width="4"/><circle cy="-2" r="8" fill="#2f7bff" stroke="#0b1a3a" stroke-width="3"/><path d="M-10 32l10 26 10-26z" fill="#ff7b29"/></g>',
                         '0 0 330 124', 'Cuenta atrás en la pantalla y despegue'),
    'botones-de-mando': _fig(_placa_grande(_FLECHA, 100, 10, color='#2fd16b') +
                             f'<circle cx="60" cy="72" r="20" fill="#fff" {K}/><text x="60" y="79" text-anchor="middle" {T_} font-size="20">A</text>'
                             f'<circle cx="270" cy="72" r="20" fill="#fff" {K}/><text x="270" y="79" text-anchor="middle" {T_} font-size="20">B</text>'
                             '<path d="M82 70h26M248 70h-26" stroke="#1f63c6" stroke-width="3"/>',
                             '0 0 330 124', 'Los botones A y B cambian el dibujo de la pantalla'),
    'termometro': _fig(_placa_grande(set(), 10, 10, texto=f'<text x="60" y="64" text-anchor="middle" {T_} font-size="22" fill="#ffd34d">21ºC</text>') +
                       f'<g transform="translate(170 8)"><rect x="18" y="0" width="22" height="90" rx="11" fill="#fff" {K}/><rect x="24" y="30" width="10" height="60" fill="#e8483a"/>'
                       f'<circle cx="29" cy="96" r="18" fill="#e8483a" {K}/></g><text x="230" y="60" {T_} font-size="14" fill="#0b1a3a">temperatura</text><text x="230" y="80" {T_} font-size="14" fill="#2f6fd0">humedad</text>',
                       '0 0 340 124', 'La placa mide la temperatura y la humedad'),
    'grafica-en-directo': _fig(f'<rect x="10" y="8" width="300" height="108" rx="8" fill="#fff" {K}/><path d="M30 96V20M30 96h264" stroke="#8d96a3"/>'
                               '<path d="M30 80C70 78 90 60 120 62s60-30 90-28 50 10 84 6" fill="none" stroke="#e8483a" stroke-width="3"/>'
                               '<path d="M30 50C80 52 110 70 150 68s80 10 144 20" fill="none" stroke="#2f7bff" stroke-width="3"/>'
                               f'<text x="250" y="28" {T_} font-size="12" fill="#e8483a">ºC</text><text x="250" y="110" {T_} font-size="12" fill="#2f7bff">%</text>',
                               '0 0 320 124', 'Gráfica en directo de la temperatura y la humedad'),
    'sensor-de-luz': _fig(_placa_grande(_SOL, 10, 10, color='#ffd34d') + _placa_grande(_LUNA, 200, 10, color='#9fc8ff')
                          + '<circle cx="160" cy="28" r="12" fill="#ffd34d" stroke="#0b1a3a" stroke-width="2"/><path d="M150 82h20" stroke="#0b1a3a" stroke-width="3"/>',
                          '0 0 330 124', 'Con luz se dibuja un sol y a oscuras una luna'),
    'detector-de-caida': _fig(f'<rect x="10" y="8" width="300" height="108" rx="8" fill="#fff" {K}/><path d="M30 96V20M30 96h264" stroke="#8d96a3"/>'
                              '<path d="M30 46h70l6 46 6-46h40l6 46 4-70 6 24h120" fill="none" stroke="#1f8fb0" stroke-width="3" stroke-linejoin="round"/>'
                              f'<text x="102" y="110" {T_} font-size="11" fill="#e8483a">caída</text><text x="160" y="20" {T_} font-size="11" fill="#e8483a">¡golpe!</text>',
                              '0 0 320 124', 'La aceleración baja a cero en la caída y da un pico en el golpe'),
    'sensor-dht22': _fig(f'<g transform="translate(20 0) scale(1.8)">{M["dht22"][1]}</g>'
                         f'<text x="160" y="50" {T_} font-size="20" fill="#e8483a">22,4 ºC</text><text x="160" y="84" {T_} font-size="20" fill="#2f6fd0">58 %</text>',
                         '0 0 320 124', 'El DHT22 mide temperatura y humedad'),
    'barometro': _fig(f'<g transform="translate(10 10) scale(1.6)">{M["bmp280"][1]}</g>'
                      '<path d="M130 110h40v-22h40v-22h40v-22h40" fill="none" stroke="#0b1a3a" stroke-width="3"/>'
                      f'<text x="140" y="104" {T_} font-size="11">1013 hPa</text><text x="250" y="40" {T_} font-size="11" fill="#1f63c6">+3 m</text>',
                      '0 0 320 124', 'Al subir, la presión baja y el BMP280 calcula la altura'),
    'caja-negra': _fig(f'<rect x="20" y="16" width="80" height="92" rx="6" fill="#0b1a3a" {K}/><text x="60" y="66" text-anchor="middle" {T_} font-size="14" fill="#ffd34d">CSV</text>'
                       f'<rect x="130" y="10" width="180" height="104" rx="6" fill="#fff" {K}/>'
                       f'<text x="142" y="34" {T_} font-size="13">t,temp,alt</text><text x="142" y="56" {T_} font-size="13" fill="#555">0,19,0</text>'
                       f'<text x="142" y="78" {T_} font-size="13" fill="#555">1,19,52</text><text x="142" y="100" {T_} font-size="13" fill="#555">2,18,96</text>',
                       '0 0 320 124', 'La caja negra guarda las medidas en un archivo CSV'),
    'mensajes-wifi': _fig(_placa_grande(_C, 10, 10, .9) + _placa_grande(_C, 210, 10, .9)
                          + '<g fill="none" stroke="#1f63c6" stroke-width="3" stroke-linecap="round"><path d="M130 50q8 12 0 24"/><path d="M142 42q14 20 0 40"/><path d="M200 50q-8 12 0 24"/><path d="M188 42q-14 20 0 40"/></g>',
                          '0 0 330 124', 'Dos placas se envían mensajes por WiFi'),
}
OBJ['telemetria'] = OBJ['mensajes-wifi']
