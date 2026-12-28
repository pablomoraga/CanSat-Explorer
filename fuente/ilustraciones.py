from idioma import LANG, t as tt
"""Ilustraciones de los componentes reales (dibujos vectoriales originales hechos a partir de fotos).

Cada componente es una función que devuelve SVG en sus propias coordenadas (las de la foto de
referencia), para colocarlo con transform. Los textos de los rótulos vienen de un diccionario
por idioma (ES / EN), así la versión inglesa reutiliza los mismos dibujos.
"""

FONT = 'font-family="system-ui,-apple-system,Segoe UI,sans-serif"'
MONO = 'font-family="ui-monospace,Consolas,monospace"'


def defs(p):
    """Degradados compartidos. p = prefijo para que los id no choquen entre figuras."""
    return f'''<defs>
<linearGradient id="{p}oro" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f7d77a"/><stop offset=".5" stop-color="#d9a93a"/><stop offset="1" stop-color="#b8862a"/></linearGradient>
<linearGradient id="{p}plata" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f6f9"/><stop offset=".5" stop-color="#c4ccd6"/><stop offset="1" stop-color="#8f9aa8"/></linearGradient>
<linearGradient id="{p}pcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#23262c"/><stop offset="1" stop-color="#0e1013"/></linearGradient>
<linearGradient id="{p}morado" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#7a4cc4"/><stop offset="1" stop-color="#4b2a86"/></linearGradient>
<linearGradient id="{p}azulpcb" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2a6fc9"/><stop offset="1" stop-color="#174a8c"/></linearGradient>
<linearGradient id="{p}blanco" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#dfe3e8"/></linearGradient>
<linearGradient id="{p}negro" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#3a3d44"/><stop offset=".5" stop-color="#18191d"/><stop offset="1" stop-color="#2c2f35"/></linearGradient>
<filter id="{p}sombra" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="8" stdDeviation="9" flood-color="#0b1a3a" flood-opacity=".28"/></filter>
</defs>'''


def rotulo(x, y, texto, ax, ay, ancho=None, color='#1f63c6', lado='izq'):
    """Etiqueta con línea guía: el cuadro en (x, y) y la flecha hasta (ax, ay)."""
    w = ancho or (8.2 * len(texto) + 22)
    bx = x - w if lado == 'izq' else x
    cx = x if lado == 'izq' else x
    return (f'<g {FONT}><path d="M{cx} {y}L{ax} {ay}" stroke="{color}" stroke-width="2" fill="none"/>'
            f'<circle cx="{ax}" cy="{ay}" r="4.5" fill="{color}" stroke="#fff" stroke-width="1.5"/>'
            f'<rect x="{bx}" y="{y - 14}" width="{w}" height="28" rx="8" fill="#fff" stroke="{color}" stroke-width="2"/>'
            f'<text x="{bx + w / 2}" y="{y + 5}" text-anchor="middle" font-size="14" font-weight="700" fill="#0b1a3a">{texto}</text></g>')


# ---------------------------------------------------------------- micro:STEAMakers (cara frontal)
def placa_frontal(p, conector=True, leds=None, color="#ff3b30"):
    """Coordenadas: tarjeta de 0..330 × 0..350 (borde inferior = conector)."""
    s = [f'<g filter="url(#{p}sombra)">',
         # contorno con las muescas laterales
         '<path d="M14 0H316a14 14 0 0 1 14 14V70a12 12 0 0 0 0 24V350H0V94a12 12 0 0 0 0-24V14A14 14 0 0 1 14 0z" '
         f'fill="url(#{p}pcb)" stroke="#000" stroke-width="2"/>',
         # pistas decorativas
         '<g stroke="#2e333b" stroke-width="2" fill="none"><path d="M30 120v120l20 20M300 110v90l-20 20M120 60h90M40 300h60l15-15M290 300h-60l-15-15"/></g>']
    # botones A y B
    for x, letra in ((42, 'A'), (288, 'B')):
        s.append(f'<rect x="{x - 20}" y="10" width="40" height="40" rx="4" fill="url(#{p}plata)" stroke="#55606e" stroke-width="1.5"/>'
                 f'<circle cx="{x}" cy="30" r="12" fill="#2a2d33" stroke="#11151a" stroke-width="2"/><circle cx="{x - 3}" cy="27" r="4" fill="#5a606b"/>'
                 f'<text x="{x}" y="76" text-anchor="middle" {FONT} font-size="26" font-weight="900" fill="#f2d14b">{letra}</text>')
    # agujeros ovalados del USB de la otra cara
    s.append(''.join(f'<rect x="{x}" y="{y}" width="9" height="16" rx="4.5" fill="#f2d14b"/>' for x, y in ((140, 8), (182, 8), (140, 34), (182, 34))))
    s.append(f'<text x="80" y="84" {FONT} font-size="12" font-weight="700" fill="#f2d14b">Innova Didactic</text>'
             f'<text x="205" y="84" {FONT} font-size="12" font-weight="700" fill="#f2d14b">micro:STEAMakers</text>')
    # zona táctil (mano)
    s.append('<rect x="146" y="62" width="40" height="36" rx="4" fill="none" stroke="#f2d14b" stroke-width="1.5"/>'
             '<path d="M158 92v-14q0-4 4-4t4 4v-8q0-4 4-4t4 4v14l4-3q3-2 5 1l-8 12z" fill="#f2d14b"/>')
    # matriz 5×5 de LED RGB
    s.append('<rect x="86" y="104" width="158" height="150" rx="6" fill="#141619"/>')
    for f in range(5):
        for c in range(5):
            x, y = 96 + c * 30, 113 + f * 28.5
            if leds and (f, c) in leds:
                s.append(f'<rect x="{x - 5}" y="{y - 5}" width="28" height="28" rx="8" fill="{color}" opacity=".35"/>'
                         f'<rect x="{x}" y="{y}" width="18" height="18" rx="2.5" fill="#fff6f0" stroke="{color}" stroke-width="2"/>'
                         f'<circle cx="{x + 9}" cy="{y + 9}" r="6" fill="{color}"/><circle cx="{x + 7}" cy="{y + 7}" r="2" fill="#fff" opacity=".8"/>')
            else:
                s.append(f'<rect x="{x}" y="{y}" width="18" height="18" rx="2.5" fill="#eef1f4" stroke="#9aa3ae" stroke-width="1"/>'
                         f'<circle cx="{x + 9}" cy="{y + 9}" r="4" fill="#cfd6df"/>')
    # micrófono y sensor de luz
    s.append('<g transform="translate(40 135)"><rect x="-5" y="-14" width="10" height="16" rx="5" fill="#f2d14b"/><path d="M-9-4a9 9 0 0 0 18 0M0 5v6M-5 11h10" stroke="#f2d14b" stroke-width="2.2" fill="none"/></g>'
             '<circle cx="40" cy="180" r="15" fill="#3d4148" stroke="#f2d14b" stroke-width="2.5"/><circle cx="40" cy="180" r="7" fill="#171a1e"/>'
             '<g transform="translate(290 140)" stroke="#f2d14b" stroke-width="2.4" stroke-linecap="round"><circle r="7" fill="none"/>'
             '<path d="M0-12v-4M0 12v4M-12 0h-4M12 0h4M-8.5-8.5l-3-3M8.5 8.5l3 3M-8.5 8.5l-3 3M8.5-8.5l3-3"/></g>'
             '<rect x="281" y="174" width="18" height="10" rx="3" fill="#3aa7c9" stroke="#bfe3ff" stroke-width="1.5"/>')
    if conector:
        s.append(conector_borde(p, 270))
    s.append('</g>')
    return ''.join(s)


def conector_borde(p, y0, etiquetas=('0', '1', '2', '3V', 'GND')):
    """Conector de borde dorado: 5 anillos grandes + tira de contactos finos."""
    s = [f'<rect x="0" y="{y0}" width="330" height="80" fill="url(#{p}pcb)"/>']
    for i, x in enumerate((33, 99, 165, 231, 297)):
        s.append(f'<circle cx="{x}" cy="{y0 + 24}" r="21" fill="url(#{p}oro)" stroke="#8a6416" stroke-width="1.5"/>'
                 f'<circle cx="{x}" cy="{y0 + 24}" r="10" fill="#c8a067" stroke="#8a6416" stroke-width="1"/>')
    s.append(f'<rect x="0" y="{y0 + 50}" width="330" height="30" fill="url(#{p}oro)"/>')
    s.append(''.join(f'<rect x="{6 + k * 8.1}" y="{y0 + 52}" width="5" height="26" fill="#b8862a" opacity=".55"/>' for k in range(40)))
    for i, x in enumerate((33, 99, 165, 231, 297)):
        s.append(f'<rect x="{x - 22}" y="{y0 + 51}" width="44" height="28" fill="url(#{p}oro)"/>'
                 f'<text x="{x}" y="{y0 + 73}" text-anchor="middle" {FONT} font-size="{20 if len(etiquetas[i]) < 3 else 15}" font-weight="900" fill="#5c3f08">{etiquetas[i]}</text>')
    return ''.join(s)


# ---------------------------------------------------------------- micro:STEAMakers (cara posterior)
def placa_trasera(p):
    s = [f'<g filter="url(#{p}sombra)">',
         '<path d="M14 0H316a14 14 0 0 1 14 14V70a12 12 0 0 0 0 24V350H0V94a12 12 0 0 0 0-24V14A14 14 0 0 1 14 0z" '
         f'fill="url(#{p}pcb)" stroke="#000" stroke-width="2"/>']
    # USB-C, botones, reset, conector de alimentación
    s.append(f'<rect x="132" y="-6" width="70" height="44" rx="8" fill="url(#{p}plata)" stroke="#5b6573" stroke-width="2"/><rect x="146" y="10" width="42" height="12" rx="6" fill="#30343b"/>'
             f'<rect x="214" y="4" width="48" height="36" rx="3" fill="#e9ecef" stroke="#9aa3ae"/><path d="M226 22h8M246 22h8M250 18v8" stroke="#555" stroke-width="2"/>'
             f'<rect x="88" y="6" width="22" height="18" rx="2" fill="#f1f1f1" stroke="#9aa3ae"/>')
    for x in (42, 288):
        s.append(f'<rect x="{x - 20}" y="10" width="40" height="40" rx="4" fill="url(#{p}plata)" stroke="#55606e" stroke-width="1.5"/><circle cx="{x}" cy="30" r="12" fill="#2a2d33"/>')
    # conector I2C de 4 pines con sus rótulos de colores
    for i, (t, c) in enumerate((('SCL', '#2f9e55'), ('SDA', '#2f9e55'), ('3V3', '#e4473b'), ('GND', '#4b5160'))):
        y = 62 + i * 24
        s.append(f'<rect x="4" y="{y}" width="46" height="22" rx="2" fill="{c}"/><text x="27" y="{y + 16}" text-anchor="middle" {FONT} font-size="13" font-weight="800" fill="#fff">{t}</text>'
                 f'<rect x="54" y="{y + 3}" width="16" height="16" rx="2" fill="#15171a" stroke="#d9a93a" stroke-width="1.5"/><rect x="59" y="{y + 8}" width="6" height="6" fill="#d9a93a"/>')
    # chip USB, bobina, zumbador, regulador
    s.append('<rect x="112" y="64" width="70" height="40" rx="3" fill="#1a1c20" stroke="#000"/>'
             + ''.join(f'<rect x="{116 + k * 8}" y="58" width="4" height="7" fill="#c3cad3"/><rect x="{116 + k * 8}" y="103" width="4" height="7" fill="#c3cad3"/>' for k in range(8))
             + '<rect x="190" y="112" width="52" height="52" rx="10" fill="#565b63" stroke="#2c2f35" stroke-width="2"/><circle cx="216" cy="138" r="14" fill="#3a3e45"/>'
             '<rect x="252" y="96" width="44" height="30" rx="3" fill="#1a1c20"/><rect x="300" y="146" width="18" height="18" rx="2" fill="#e8ebee"/>')
    # módulo ESP32 (antena + chapa metálica)
    s.append(f'<rect x="0" y="160" width="182" height="120" rx="4" fill="#2b2f36" stroke="#000"/>'
             '<path d="M8 172h30v12H12v12h26v12H12v12h26v12H12v12h26v12H8" fill="none" stroke="#d9a93a" stroke-width="3"/>'
             f'<rect x="50" y="168" width="126" height="104" rx="5" fill="url(#{p}plata)" stroke="#6b7583" stroke-width="2"/>'
             f'<text x="113" y="214" text-anchor="middle" {MONO} font-size="14" font-weight="800" fill="#56606e">ESP32</text>'
             f'<text x="113" y="234" text-anchor="middle" {MONO} font-size="10" fill="#6b7583">WROOM-32</text>')
    # microSD, sensor AHT20, acelerómetro MPU6050
    s.append(f'<rect x="232" y="186" width="92" height="66" rx="4" fill="url(#{p}plata)" stroke="#6b7583" stroke-width="2"/><text x="300" y="242" {FONT} font-size="12" font-weight="800" fill="#56606e">SD</text>'
             '<rect x="296" y="168" width="16" height="12" rx="2" fill="#e8ebee"/>'
             '<rect x="194" y="232" width="28" height="28" rx="3" fill="#24272c" stroke="#9aa3ae"/>')
    s.append('<text x="250" y="266" font-size="9" font-weight="800" fill="#fff" font-family="system-ui">CE ROHS</text>')
    s.append(conector_borde(p, 270, ('GND', '3V', '2', '1', '0')))
    s.append('</g>')
    return ''.join(s)


# ---------------------------------------------------------------- Keyestudio Sensor Shield V2
FILA_IZQ = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
FILA_DER = ['NC', '20', '19', '16', '15', '14', '13', '12', '11', '10']


def _pin(x, y, color):
    return (f'<rect x="{x - 21}" y="{y - 21}" width="42" height="42" rx="5" fill="{color}" stroke="#00000055" stroke-width="2"/>'
            f'<rect x="{x - 8}" y="{y - 8}" width="16" height="16" rx="2" fill="#1c1d20" opacity=".75"/><rect x="{x - 4}" y="{y - 4}" width="8" height="8" fill="#d9d9d9"/>')


def shield(p, ranura=True, puentes_3v3=True):
    """Coordenadas de la foto de referencia: placa de 260..1240 × 150..1310."""
    s = [f'<g filter="url(#{p}sombra)">',
         f'<path d="M260 150H1240V1290a20 20 0 0 1-20 20H280a20 20 0 0 1-20-20z" fill="url(#{p}pcb)" stroke="#000" stroke-width="3"/>']
    if ranura:
        s.append('<rect x="262" y="152" width="976" height="412" fill="#0b0c0e"/>'
                 '<rect x="272" y="462" width="956" height="20" fill="#2a2c30"/>'
                 + ''.join(f'<path d="M{318 + k * 22} 420v105" stroke="#d6dbe2" stroke-width="6"/><path d="M{318 + k * 22} 420v105" stroke="#8d96a3" stroke-width="2"/>' for k in range(40))
                 + '<path d="M262 565H1238" stroke="#f2d14b" stroke-width="4"/>')
    # agujeros de 3 mm
    s.append(''.join(f'<circle cx="{x}" cy="{y}" r="27" fill="#fff" stroke="#c9ced6" stroke-width="3"/>' for x, y in ((315, 610), (1190, 610), (315, 1255), (1190, 1255))))
    s.append(f'<text x="740" y="665" text-anchor="middle" {FONT} font-size="54" font-weight="700" fill="#f2d14b">Keyestudio</text>')
    # columnas izquierdas G · V1 · S (pines 0-9)
    for x, t in ((285, 'G'), (333, 'V1'), (382, 'S')):
        s.append(f'<text x="{x}" y="682" text-anchor="middle" {FONT} font-size="34" font-weight="700" fill="#f2d14b">{t}</text>')
    for i, n in enumerate(FILA_IZQ):
        y = 718 + i * 49
        s.append(_pin(285, y, '#1b1c1f') + _pin(333, y, '#e0342b') + _pin(382, y, '#f6d43c'))
        s.append(f'<text x="428" y="{y + 12}" {FONT} font-size="34" font-weight="700" fill="#f2d14b">{n}</text>')
    # fila serie
    for k, t in enumerate(('V1', 'G', 'RX0', 'TX1')):
        x = 285 + k * 48
        s.append(f'<rect x="{x - 23}" y="1140" width="46" height="40" fill="#f6d43c"/><rect x="{x - 5}" y="1155" width="10" height="10" fill="#1c1d20"/>'
                 f'<text x="{x}" y="1215" text-anchor="middle" {FONT} font-size="22" font-weight="700" fill="#f2d14b">{t}</text>')
    # reguladores, condensadores, diodo y LED de encendido
    for x in (580, 775):
        s.append(f'<rect x="{x - 40}" y="770" width="80" height="80" rx="4" fill="#25272b"/>'
                 f'<rect x="{x + 40}" y="780" width="45" height="60" rx="3" fill="url(#{p}plata)"/>'
                 + ''.join(f'<rect x="{x - 80}" y="{772 + k * 30}" width="40" height="16" rx="2" fill="url(#{p}plata)"/>' for k in range(3)))
    s.append(''.join(f'<rect x="{x}" y="{y}" width="{w}" height="40" rx="8" fill="#c9a777" stroke="#f2d14b" stroke-width="3"/>'
                     for x, y, w in ((520, 895, 60), (600, 895, 80), (705, 895, 60), (785, 895, 80), (515, 945, 90), (615, 950, 60), (700, 945, 90), (800, 950, 60))))
    s.append(f'<rect x="510" y="1030" width="110" height="45" rx="4" fill="#2a2c30" stroke="#f2d14b" stroke-width="3"/><text x="565" y="1062" text-anchor="middle" {FONT} font-size="24" fill="#9aa3ae">M7</text>'
             f'<rect x="510" y="1100" width="90" height="40" rx="4" fill="#2a2c30" stroke="#f2d14b" stroke-width="3"/>'
             '<rect x="633" y="1098" width="22" height="44" rx="3" fill="#bde8b2" stroke="#f2d14b" stroke-width="3"/>'
             f'<text x="645" y="1080" text-anchor="middle" {FONT} font-size="22" font-weight="700" fill="#f2d14b">PWR</text>')
    # jack DC y micro USB
    s.append(f'<rect x="720" y="1065" width="175" height="260" rx="8" fill="url(#{p}negro)" stroke="#000" stroke-width="2"/>'
             '<rect x="880" y="1090" width="30" height="90" rx="4" fill="#3a3d44"/><circle cx="808" cy="1090" r="40" fill="#111" opacity=".7"/>'
             f'<text x="700" y="1260" text-anchor="middle" {FONT} font-size="26" font-weight="700" fill="#f2d14b" transform="rotate(-90 700 1260)">7~9V</text>'
             f'<rect x="485" y="1220" width="170" height="120" rx="10" fill="url(#{p}plata)" stroke="#6b7583" stroke-width="3"/>'
             '<rect x="525" y="1250" width="90" height="24" rx="6" fill="#2d3138"/>')
    # columnas derechas S · V2 · G
    for x, t in ((985, 'S'), (1030, 'V2'), (1078, 'G')):
        s.append(f'<text x="{x}" y="682" text-anchor="middle" {FONT} font-size="34" font-weight="700" fill="#f2d14b">{t}</text>')
    for i, n in enumerate(FILA_DER):
        y = 718 + i * 49
        s.append(_pin(985, y, '#f6d43c') + _pin(1030, y, '#e0342b') + _pin(1078, y, '#1b1c1f'))
        s.append(f'<text x="940" y="{y + 12}" text-anchor="end" {FONT} font-size="32" font-weight="700" fill="#f2d14b">{n}</text>')
    # conectores IIC y SPI
    s.append(f'<text x="1205" y="700" text-anchor="middle" {FONT} font-size="30" font-weight="700" fill="#f2d14b">IIC</text>')
    for k, t in enumerate(('20', '19', 'V2', 'G')):
        y = 738 + k * 46
        s.append(f'<rect x="1186" y="{y - 22}" width="40" height="44" fill="#f6d43c" stroke="#00000033"/><rect x="1200" y="{y - 6}" width="12" height="12" fill="#1c1d20"/>'
                 f'<text x="1172" y="{y + 11}" text-anchor="end" {FONT} font-size="30" font-weight="700" fill="#f2d14b">{t}</text>')
    s.append(f'<text x="1205" y="935" text-anchor="middle" {FONT} font-size="30" font-weight="700" fill="#f2d14b">SPI</text>')
    for k, t in enumerate(('16', '15', '14', '13', 'V2', 'G')):
        y = 970 + k * 46
        s.append(f'<rect x="1186" y="{y - 22}" width="40" height="44" fill="#f6d43c" stroke="#00000033"/><rect x="1200" y="{y - 6}" width="12" height="12" fill="#1c1d20"/>'
                 f'<text x="1172" y="{y + 11}" text-anchor="end" {FONT} font-size="30" font-weight="700" fill="#f2d14b">{t}</text>')
    # puentes V1 y V2 (5V · 3V3)
    for y, t in ((1195, 'V2'), (1255, 'V1')):
        s.append(''.join(f'<rect x="{x - 14}" y="{y - 14}" width="28" height="28" fill="#1c1d20"/>' for x in (975, 1020, 1065)))
        jx = 1042 if puentes_3v3 else 997
        s.append(f'<rect x="{jx - 40}" y="{y - 20}" width="80" height="40" rx="5" fill="#33c38a" stroke="#0e7a52" stroke-width="3"/><rect x="{jx - 16}" y="{y - 8}" width="32" height="16" fill="#0e3d2b"/>')
    s.append(f'<text x="935" y="1238" text-anchor="middle" {FONT} font-size="26" font-weight="700" fill="#f2d14b">5V</text>'
             f'<text x="1112" y="1238" {FONT} font-size="26" font-weight="700" fill="#f2d14b">3V3</text>')
    s.append('</g>')
    return ''.join(s)


# posiciones útiles de la shield (coordenadas de la foto)
def pos_izq(n, col):
    """Centro del pin de la fila n (0-9) de la izquierda; col: 'G', 'V', 'S'."""
    return {'G': 285, 'V': 333, 'S': 382}[col], 718 + FILA_IZQ.index(str(n)) * 49


def pos_iic(t):
    return 1206, 738 + ['20', '19', 'V2', 'G'].index(t) * 46


# ---------------------------------------------------------------- sensores y batería
def dht22(p):
    """Módulo DHT22 de 3 patas. Coordenadas: 0..120 × 0..200; patas abajo en x = 36, 60, 84."""
    s = [f'<g filter="url(#{p}sombra)">',
         f'<rect x="4" y="96" width="112" height="78" rx="8" fill="url(#{p}azulpcb)" stroke="#0c2b55" stroke-width="2"/>',
         '<circle cx="20" cy="160" r="7" fill="#fff" stroke="#9aa3ae"/>',
         f'<rect x="14" y="0" width="92" height="122" rx="8" fill="url(#{p}blanco)" stroke="#9aa3ae" stroke-width="2"/>']
    for f in range(6):
        for c in range(4):
            s.append(f'<rect x="{26 + c * 18 + (f % 2) * 4}" y="{12 + f * 17}" width="10" height="10" rx="2" fill="#bfc6cf"/>')
    s.append('<rect x="80" y="134" width="14" height="10" rx="2" fill="#e8ebee"/><rect x="62" y="136" width="12" height="7" fill="#1a1c20"/>')
    for x, t in ((36, '+'), (60, 'OUT'), (84, '−')):
        s.append(f'<rect x="{x - 9}" y="172" width="18" height="16" fill="#1a1c20"/><rect x="{x - 2.5}" y="186" width="5" height="22" fill="#c7cdd5"/>'
                 f'<text x="{x}" y="166" text-anchor="middle" {FONT} font-size="{12 if len(t) > 1 else 16}" font-weight="800" fill="#fff">{t}</text>')
    s.append('</g>')
    return ''.join(s)


def bmp280(p, pines=('VCC', 'GND', 'SCL', 'SDA', 'CSB', 'SDO')):
    """Módulo BMP280 morado. Coordenadas: 0..140 × 0..150; patas abajo en x = 20 + 20·k."""
    s = [f'<g filter="url(#{p}sombra)">',
         f'<rect x="0" y="0" width="140" height="122" rx="8" fill="url(#{p}morado)" stroke="#2e1757" stroke-width="2"/>',
         '<circle cx="18" cy="18" r="9" fill="#fff" stroke="#c9b6ec" stroke-width="2"/><circle cx="122" cy="18" r="9" fill="#fff" stroke="#c9b6ec" stroke-width="2"/>',
         f'<rect x="54" y="18" width="32" height="32" rx="3" fill="url(#{p}plata)" stroke="#6b7583" stroke-width="1.5"/><circle cx="62" cy="26" r="3" fill="#3a3e45"/>',
         '<rect x="30" y="56" width="14" height="8" rx="1" fill="#e9dccb"/><rect x="96" y="56" width="14" height="8" rx="1" fill="#e9dccb"/><rect x="62" y="58" width="16" height="10" rx="1" fill="#1a1c20"/>',
         f'<text x="70" y="84" text-anchor="middle" {FONT} font-size="12" font-weight="800" fill="#e8dcff">BMP280</text>']
    for k, t in enumerate(pines):
        x = 20 + k * 20
        s.append(f'<circle cx="{x}" cy="110" r="6" fill="url(#{p}oro)" stroke="#8a6416"/>'
                 f'<rect x="{x - 2.5}" y="116" width="5" height="30" fill="#c7cdd5"/>'
                 f'<text x="{x}" y="98" text-anchor="middle" {FONT} font-size="7" font-weight="800" fill="#fff">{t}</text>')
    s.append('</g>')
    return ''.join(s)


def bateria(p, texto='2000 mAh'):
    """Batería USB pequeña. Coordenadas: 0..110 × 0..200."""
    return (f'<g filter="url(#{p}sombra)"><rect x="0" y="0" width="110" height="200" rx="22" fill="#2f6fd0" stroke="#0b1a3a" stroke-width="3"/>'
            '<rect x="10" y="12" width="90" height="176" rx="16" fill="#4f8fe8" opacity=".55"/>'
            '<path d="M60 70L40 106h18l-8 32 26-42H58z" fill="#ffd23f" stroke="#0b1a3a" stroke-width="2" stroke-linejoin="round"/>'
            f'<text x="55" y="168" text-anchor="middle" {FONT} font-size="15" font-weight="800" fill="#fff">{texto}</text>'
            '<rect x="35" y="-12" width="40" height="16" rx="3" fill="#c4ccd6" stroke="#0b1a3a" stroke-width="2"/>'
            '<g fill="#bfe3ff"><circle cx="40" cy="186" r="3"/><circle cx="50" cy="186" r="3"/><circle cx="60" cy="186" r="3"/><circle cx="70" cy="186" r="3" opacity=".3"/></g></g>')


def cable(d, color, grosor=7):
    """Cable dupont: contorno oscuro + color + brillo."""
    return (f'<path d="{d}" fill="none" stroke="#0b1a3a" stroke-width="{grosor + 3}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{grosor}" stroke-linecap="round"/>'
            f'<path d="{d}" fill="none" stroke="#fff" stroke-width="1.6" stroke-linecap="round" opacity=".35"/>')


# ---------------------------------------------------------------- figuras compuestas
TEXTOS = {
    'es': {
        'frontal': 'Cara frontal', 'trasera': 'Cara posterior',
        'botonA': 'Botón A', 'botonB': 'Botón B', 'matriz': 'Pantalla 5×5 LED de colores', 'luz': 'Sensor de luz',
        'mic': 'Micrófono', 'tactil': 'Zona táctil', 'pines': 'Pines (conector de borde)', 'usb': 'USB-C',
        'i2c': 'Conector I2C', 'esp32': 'Chip ESP32 con WiFi', 'zumbador': 'Zumbador', 'aht': 'Temperatura y humedad',
        'acel': 'Acelerómetro', 'sd': 'Tarjeta microSD', 'aria_placa': 'Dibujo de la placa ESP32 micro:STEAMakers por delante y por detrás con sus partes señaladas',
        'ranura': 'Ranura para la placa', 'gvs': 'Pines 0-9: G · V · S', 'gvs2': 'Pines 10-20: S · V · G',
        'iic': 'I2C: 20 = SDA, 19 = SCL', 'puentes': 'Puentes V1 y V2 en 3V3', 'jack': 'Entrada 7-9 V', 'microusb': 'Micro USB 5 V',
        'led': 'Luz de encendido', 'serie': 'Puerto serie', 'aria_shield': 'Dibujo de la Keyestudio Sensor Shield V2 con sus partes señaladas',
        'aria_conex': 'Esquema de conexiones: la placa en la ranura de la shield, el DHT22 en la fila del pin 1 y el BMP280 en el conector I2C',
        'dht_t': 'DHT22 → fila 1', 'bmp_t': 'BMP280 → I2C', 'placa_t': 'micro:STEAMakers',
        'leyenda': [('#1b1c1f', 'G · tierra (−)'), ('#e0342b', 'V · voltaje (+)'), ('#f6d43c', 'S · señal'), ('#2f9e55', 'SDA / SCL · datos I2C')],
        'aria_dht': 'Módulo DHT22: caja blanca con rejilla y tres patas: +, OUT y −',
        'aria_bmp': 'Módulo BMP280: placa morada pequeña con el sensor metálico y seis patas',
        'aria_bat': 'Batería USB conectada al micro USB de la shield, que alimenta la placa y los sensores', 'usb_shield': 'Micro USB de la shield (5 V)',
        'sensor': 'Sensor', 'rejilla': 'Rejilla: el aire entra por aquí', 'agujero': 'Agujerito: mide la presión', 'cable_usb': 'Cable USB corto',
    },
    'en': {
        'frontal': 'Front', 'trasera': 'Back',
        'botonA': 'Button A', 'botonB': 'Button B', 'matriz': '5×5 colour LED display', 'luz': 'Light sensor',
        'mic': 'Microphone', 'tactil': 'Touch area', 'pines': 'Pins (edge connector)', 'usb': 'USB-C',
        'i2c': 'I2C connector', 'esp32': 'ESP32 chip with WiFi', 'zumbador': 'Buzzer', 'aht': 'Temperature & humidity',
        'acel': 'Accelerometer', 'sd': 'microSD card', 'aria_placa': 'Drawing of the ESP32 micro:STEAMakers board, front and back, with its parts labelled',
        'ranura': 'Slot for the board', 'gvs': 'Pins 0-9: G · V · S', 'gvs2': 'Pins 10-20: S · V · G',
        'iic': 'I2C: 20 = SDA, 19 = SCL', 'puentes': 'Jumpers V1 and V2 on 3V3', 'jack': '7-9 V input', 'microusb': 'Micro USB 5 V',
        'led': 'Power light', 'serie': 'Serial port', 'aria_shield': 'Drawing of the Keyestudio Sensor Shield V2 with its parts labelled',
        'aria_conex': 'Wiring diagram: the board in the shield slot, the DHT22 on the pin 1 row and the BMP280 on the I2C header',
        'dht_t': 'DHT22 → row 1', 'bmp_t': 'BMP280 → I2C', 'placa_t': 'micro:STEAMakers',
        'leyenda': [('#1b1c1f', 'G · ground (−)'), ('#e0342b', 'V · voltage (+)'), ('#f6d43c', 'S · signal'), ('#2f9e55', 'SDA / SCL · I2C data')],
        'aria_dht': 'DHT22 module: white grilled case with three pins: +, OUT and −',
        'aria_bmp': 'BMP280 module: small purple board with the metal sensor and six pins',
        'aria_bat': 'USB battery connected to the shield micro USB, which powers the board and the sensors', 'usb_shield': 'Shield micro USB (5 V)',
        'sensor': 'Sensor', 'rejilla': 'Grille: the air gets in here', 'agujero': 'Tiny hole: measures pressure', 'cable_usb': 'Short USB cable',
    },
}


def fig_placa(lang=LANG):
    t = TEXTOS[lang]
    p = 'pl-'
    return (f'<svg viewBox="0 0 1000 520" role="img" aria-label="{t["aria_placa"]}">' + defs(p)
            + f'<g transform="translate(170 70)">{placa_frontal(p)}</g>'
            + f'<g transform="translate(610 70)">{placa_trasera(p)}</g>'
            + f'<g {FONT} font-size="18" font-weight="800" fill="#0b1a3a" text-anchor="middle"><text x="335" y="460">{t["frontal"]}</text><text x="775" y="460">{t["trasera"]}</text></g>'
            + rotulo(150, 70, t['botonA'], 210, 100)
            + rotulo(150, 160, t['tactil'], 335, 155)
            + rotulo(150, 230, t['matriz'], 260, 230, 236)
            + rotulo(150, 290, t['mic'], 210, 250)
            + rotulo(150, 400, t['pines'], 200, 395, 210)
            + rotulo(520, 30, t['botonB'], 458, 92, lado='der')
            + rotulo(520, 215, t['luz'], 460, 250, 130, lado='der')
            + rotulo(820, 30, t['usb'], 777, 72, 70, lado='der')
            + rotulo(590, 120, t['i2c'], 640, 150, 140)
            + rotulo(590, 300, t['esp32'], 680, 290, 190)
            + rotulo(990, 140, t['zumbador'], 826, 208, 100)
            + rotulo(990, 210, t['aht'], 918, 244, 190)
            + rotulo(990, 300, t['sd'], 905, 290, 130)
            + rotulo(990, 370, t['acel'], 818, 316, 136)
            + '</svg>')


def _shield_en(p, x, y, esc, **kw):
    return f'<g transform="translate({x} {y}) scale({esc}) translate(-260 -150)">{shield(p, **kw)}</g>'


def fig_shield(lang=LANG):
    t = TEXTOS[lang]
    p = 'sh-'
    e = 0.34
    X, Y = 320, 20

    def q(px, py):  # foto → figura
        return X + (px - 260) * e, Y + (py - 150) * e
    a = q(740, 350)
    return (f'<svg viewBox="0 0 980 440" role="img" aria-label="{t["aria_shield"]}">' + defs(p) + _shield_en(p, X, Y, e)
            + rotulo(300, 80, t['ranura'], *a, 190)
            + rotulo(300, 230, t['gvs'], *q(333, 760), 190)
            + rotulo(300, 330, t['serie'], *q(350, 1160), 130)
            + rotulo(300, 400, t['microusb'], *q(570, 1280), 150)
            + rotulo(680, 60, t['led'], *q(645, 1110), 170, lado='der')
            + rotulo(680, 410, t['jack'], *q(808, 1250), 150, lado='der')
            + rotulo(700, 170, t['gvs2'], *q(1030, 860), 200, lado='der')
            + rotulo(700, 120, t['iic'], *q(1206, 760), 220, lado='der')
            + rotulo(700, 360, t['puentes'], *q(1042, 1225), 220, lado='der')
            + '</svg>')


def montaje(p, leds=None, color='#ff3b30'):
    """Placa metida en la shield (así va siempre dentro del CanSat).
    Coordenadas: la shield ocupa 0..353 × 0..418; la placa asoma por arriba hasta y = -72."""
    e = 0.36
    return (f'<g transform="scale({e}) translate(-260 -150)">{shield(p)}</g>'
            f'<g transform="translate({(750 - 260) * e - 124} -72) scale(.75)">{placa_frontal(p, conector=False, leds=leds, color=color)}</g>')


def fig_conexiones(lang=LANG):
    t = TEXTOS[lang]
    p = 'cx-'
    e = 0.36
    X, Y = 300, 200

    def q(px, py):
        return X + (px - 260) * e, Y + (py - 150) * e
    s = [f'<svg viewBox="0 0 1000 680" role="img" aria-label="{t["aria_conex"]}">', defs(p), _shield_en(p, X, Y, e)]
    # placa metida en la ranura: asoma por encima de la shield
    s.append(f'<g transform="translate({X + (750 - 260) * e - 124} {Y - 72}) scale(.75)">{placa_frontal(p, conector=False)}</g>')
    # DHT22 a la izquierda, fila del pin 1
    dx, dy = 60, 380
    s.append(f'<g transform="translate({dx} {dy})">{dht22(p)}</g>')
    gx, gy = q(*pos_izq(1, 'G'))
    vx, vy = q(*pos_izq(1, 'V'))
    sx, sy = q(*pos_izq(1, 'S'))
    s.append(cable(f'M{dx + 36} {dy + 208}C{dx + 36} {dy + 260} {vx - 40} {vy + 80} {vx} {vy}', '#e0342b'))
    s.append(cable(f'M{dx + 60} {dy + 208}C{dx + 60} {dy + 280} {sx - 30} {sy + 110} {sx} {sy}', '#f6b93c'))
    s.append(cable(f'M{dx + 84} {dy + 208}C{dx + 84} {dy + 240} {gx - 50} {gy + 60} {gx} {gy}', '#2b2d33'))
    # BMP280 a la derecha, conector IIC
    bx, by = 810, 400
    s.append(f'<g transform="translate({bx} {by})">{bmp280(p)}</g>')
    destinos = {'VCC': 'V2', 'GND': 'G', 'SCL': '19', 'SDA': '20'}
    colores = {'VCC': '#e0342b', 'GND': '#2b2d33', 'SCL': '#2f7be0', 'SDA': '#2f9e55'}
    for k, pin in enumerate(('VCC', 'GND', 'SCL', 'SDA')):
        x0, y0 = bx + 20 + k * 20, by + 146
        x1, y1 = q(*pos_iic(destinos[pin]))
        s.append(cable(f'M{x0} {y0}C{x0} {y0 + 50} {x1 + 120 + k * 10} {y1 + 30} {x1} {y1}', colores[pin], 6))
    # títulos y leyenda
    s.append(f'<g {FONT} font-weight="800" font-size="17" fill="#0b1a3a"><text x="{dx + 60}" y="{dy - 14}" text-anchor="middle">{t["dht_t"]}</text>'
             f'<text x="{bx + 70}" y="{by - 14}" text-anchor="middle">{t["bmp_t"]}</text></g>')
    for i, (c, txt) in enumerate(t['leyenda']):
        s.append(f'<g transform="translate(24 {40 + i * 28})"><rect width="18" height="18" rx="4" fill="{c}" stroke="#0b1a3a" stroke-width="1.5"/>'
                 f'<text x="26" y="14" {FONT} font-size="14" font-weight="700" fill="#0b1a3a">{txt}</text></g>')
    s.append(rotulo(980, 650, t['puentes'], *q(1042, 1225), 210))
    s.append('</svg>')
    return ''.join(s)


def _pata(x, y, texto, color):
    return (f'<g {FONT}><path d="M{x} {y}v26" stroke="{color}" stroke-width="3"/>'
            f'<rect x="{x - 46}" y="{y + 26}" width="92" height="28" rx="8" fill="#fff" stroke="{color}" stroke-width="2"/>'
            f'<text x="{x}" y="{y + 45}" text-anchor="middle" font-size="13" font-weight="800" fill="#0b1a3a">{texto}</text></g>')


def fig_dht22(lang=LANG):
    t = TEXTOS[lang]
    p = 'dh-'
    # patas del módulo (escala 1.2, origen 220,20): x = 220 + 1.2·(36|60|84), punta en y = 20 + 1.2·208
    xs = [220 + 1.2 * x for x in (36, 60, 84)]
    yb = 20 + 1.2 * 208
    return (f'<svg viewBox="0 0 640 360" role="img" aria-label="{t["aria_dht"]}">' + defs(p)
            + f'<g transform="translate(220 20) scale(1.2)">{dht22(p)}</g>'
            + rotulo(190, 70, t['rejilla'], 270, 80, 230)
            + _pata(xs[0] - 60, yb, '+ → V', '#e0342b') + f'<path d="M{xs[0]} {yb}L{xs[0] - 60} {yb}" stroke="#e0342b" stroke-width="3"/>'
            + _pata(xs[1], yb + 34, 'OUT → S', '#c98a12') + f'<path d="M{xs[1]} {yb}v34" stroke="#c98a12" stroke-width="3"/>'
            + _pata(xs[2] + 60, yb, '− → G', '#2b2d33') + f'<path d="M{xs[2]} {yb}L{xs[2] + 60} {yb}" stroke="#2b2d33" stroke-width="3"/>'
            + '</svg>')


def fig_bmp280(lang=LANG):
    t = TEXTOS[lang]
    p = 'bm-'
    # escala 1.3, origen 230,30: patas en x = 230 + 1.3·(20 + 20k), punta en y = 30 + 1.3·146
    xs = [230 + 1.3 * (20 + 20 * k) for k in range(4)]
    yb = 30 + 1.3 * 146
    dest = [('3V3', '#e0342b'), ('G', '#2b2d33'), ('19', '#2f7be0'), ('20', '#2f9e55')]
    s = [f'<svg viewBox="0 0 640 330" role="img" aria-label="{t["aria_bmp"]}">', defs(p),
         f'<g transform="translate(230 30) scale(1.3)">{bmp280(p)}</g>',
         rotulo(210, 70, t['agujero'], 320, 70, 230)]
    for k, (d, c) in enumerate(dest):
        x0 = xs[k]
        x1 = 150 + k * 112
        s.append(f'<path d="M{x0} {yb}C{x0} {yb + 30} {x1} {yb + 20} {x1} {yb + 50}" stroke="{c}" stroke-width="3" fill="none"/>'
                 f'<rect x="{x1 - 50}" y="{yb + 50}" width="100" height="30" rx="8" fill="#fff" stroke="{c}" stroke-width="2"/>'
                 f'<text x="{x1}" y="{yb + 70}" text-anchor="middle" {FONT} font-size="13" font-weight="800" fill="#0b1a3a">{["VCC", "GND", "SCL", "SDA"][k]} → {d}</text>')
    s.append('</svg>')
    return ''.join(s)


def fig_bateria(lang=LANG):
    t = TEXTOS[lang]
    p = 'bt-'
    # el micro USB de la shield (foto 570, 1340) queda en (421, 312) con este montaje
    return (f'<svg viewBox="0 -10 640 390" role="img" aria-label="{t["aria_bat"]}">' + defs(p)
            + f'<g transform="translate(360 82) scale(.55)">{montaje(p)}</g>'
            + f'<g transform="translate(60 90)">{bateria(p)}</g>'
            + cable('M115 78C115 0 290 10 300 170C310 330 421 380 421 318', '#3b4048', 9)
            + rotulo(250, 30, t['cable_usb'], 222, 40, 150)
            + rotulo(630, 360, t['usb_shield'], 430, 322, 220)
            + '</svg>')


# ---------------------------------------------------------------- estación de tierra
def oled(p, lineas=None):
    """Módulo OLED 0,96" I2C. Coordenadas: 0..200 × 0..190; pines arriba en x = 55, 85, 115, 145 (GND VCC SCL SDA)."""
    lineas = lineas or (tt('ESTACION CAN1', 'STATION CAN1'), 'Temp 18 C', 'Hum  61 %', 'Alt  31 m', tt('Datos 42', 'Data 42'))
    s = [f'<g filter="url(#{p}sombra)">',
         f'<rect x="0" y="0" width="200" height="190" rx="10" fill="url(#{p}azulpcb)" stroke="#0c2b55" stroke-width="2"/>']
    for x in (14, 186):
        for y in (14, 176):
            s.append(f'<circle cx="{x}" cy="{y}" r="7" fill="#0c2b55" stroke="#d9a93a" stroke-width="2"/>')
    for i, t in enumerate(('GND', 'VCC', 'SCL', 'SDA')):
        x = 55 + i * 30
        s.append(f'<rect x="{x - 9}" y="4" width="18" height="18" rx="2" fill="#15171a"/><rect x="{x - 3}" y="-14" width="6" height="22" fill="#d9a93a"/>'
                 f'<text x="{x}" y="36" text-anchor="middle" {FONT} font-size="11" font-weight="800" fill="#fff">{t}</text>')
    s.append('<rect x="10" y="44" width="180" height="112" rx="4" fill="#0a0b0d" stroke="#2a2d33" stroke-width="2"/>'
             '<rect x="18" y="52" width="164" height="94" fill="#000"/>')
    for i, t in enumerate(lineas):
        col = '#ffe27a' if i == 0 else '#7fd6ff'
        s.append(f'<text x="24" y="{68 + i * 18}" {MONO} font-size="13" font-weight="700" fill="{col}">{t}</text>')
    s.append('<path d="M18 74h164" stroke="#ffe27a" stroke-width="1" opacity=".5"/><rect x="60" y="160" width="80" height="12" rx="2" fill="#15171a"/></g>')
    return ''.join(s)


def portatil(p):
    """Portátil con MicroBlocks (gráfica) y el panel web. Coordenadas: 0..380 × 0..270."""
    s = [f'<g filter="url(#{p}sombra)">',
         '<rect x="20" y="0" width="340" height="220" rx="12" fill="#1d2430" stroke="#0b1a3a" stroke-width="3"/>',
         '<rect x="32" y="12" width="316" height="196" rx="3" fill="#ECEFF1"/>',
         # ventana de MicroBlocks con la gráfica
         '<rect x="32" y="12" width="316" height="18" fill="#263238"/><rect x="38" y="16" width="10" height="10" rx="2" fill="#ffb300"/>',
         f'<text x="56" y="25" {FONT} font-size="10" font-weight="700" fill="#cfd8dc">MicroBlocks</text>',
         '<rect x="40" y="38" width="150" height="160" rx="4" fill="#fff" stroke="#b0bec5"/>',
         '<path d="M50 186V48M50 186h132" stroke="#90a4ae"/>',
         '<path d="M52 180C70 178 80 60 96 56s40 40 60 80 20 44 24 44" fill="none" stroke="#2f7bff" stroke-width="2.5"/>',
         '<path d="M52 120C80 118 110 112 130 108s40-4 50-4" fill="none" stroke="#e8483a" stroke-width="2.5"/>',
         '<path d="M52 90C80 92 110 100 130 96s40-8 50-6" fill="none" stroke="#2f9e55" stroke-width="2.5"/>',
         # panel web
         '<rect x="198" y="38" width="144" height="160" rx="4" fill="#0f1a2e"/>',
         f'<text x="206" y="54" {FONT} font-size="9" font-weight="800" fill="#7fd6ff">{tt("PANEL DE LA MISIÓN", "MISSION PANEL")}</text>']
    for i, (t, v, c) in enumerate(((tt('ALTURA', 'ALTITUDE'), '31 m', '#2f7bff'), ('TEMP.', '18 ºC', '#e8483a'), (tt('BAJADA', 'DESCENT'), tt('4,1 m/s', '4.1 m/s'), '#ffb300'))):
        y = 62 + i * 30
        s.append(f'<rect x="206" y="{y}" width="128" height="24" rx="4" fill="#16243d" stroke="{c}"/>'
                 f'<text x="212" y="{y + 16}" {FONT} font-size="9" font-weight="700" fill="#9fb3d1">{t}</text>'
                 f'<text x="328" y="{y + 17}" text-anchor="end" {MONO} font-size="12" font-weight="800" fill="{c}">{v}</text>')
    s.append('<path d="M208 188C230 186 240 160 254 158s30 18 46 26 30 4 36 4" fill="none" stroke="#2f7bff" stroke-width="2"/>')
    s.append('<path d="M0 222h380l-18 22H18z" fill="#c4ccd6" stroke="#0b1a3a" stroke-width="3"/><rect x="160" y="226" width="60" height="6" rx="3" fill="#9aa3ad"/></g>')
    return ''.join(s)


def fig_estacion(lang=LANG):
    p = 'et-'
    bx, by, be = 300, 150, .8
    s = [f'<svg viewBox="0 0 1000 560" role="img" aria-label="' + tt('Estación de tierra: placa receptora con pantalla OLED en su conector I2C, conectada por USB al portátil con MicroBlocks y el panel web', 'Ground station: receiver board with an OLED display on its I2C connector, plugged by USB into the laptop running MicroBlocks and the web panel') + '">',
         defs(p), f'<g transform="translate({bx} {by}) scale({be})">{placa_trasera(p)}</g>',
         f'<g transform="translate(30 200)">{oled(p)}</g>']
    # cables OLED -> conector I2C de la placa (SCL, SDA, 3V3, GND en y = 73, 97, 121, 145)
    pin_y = {'SCL': 73, 'SDA': 97, '3V3': 121, 'GND': 145}
    for i, (pin, dest, col) in enumerate((('GND', 'GND', '#2b2d33'), ('VCC', '3V3', '#e0342b'), ('SCL', 'SCL', '#2f7be0'), ('SDA', 'SDA', '#2f9e55'))):
        x0, y0 = 30 + 55 + i * 30, 200 - 14
        x1, y1 = bx + 62 * be, by + pin_y[dest] * be
        s.append(cable(f'M{x0} {y0}C{x0} {120 - i * 14} {x1 - 60 - i * 6} {y1} {x1} {y1}', col, 6))
    # USB-C de la placa al portátil
    ux, uy = bx + 167 * be, by - 4
    s.append(cable(f'M{ux} {uy}C{ux} 40 620 40 640 300', '#3b4048', 9))
    s.append(f'<g transform="translate(600 210)">{portatil(p)}</g>')
    s.append(f'<g {FONT} font-weight="800" fill="#0b1a3a" font-size="19">'
             f'<text x="130" y="430" text-anchor="middle">{tt("Pantalla OLED 0,96", "0.96 OLED display")}"</text>'
             f'<text x="430" y="460" text-anchor="middle">{tt("Placa receptora (por detrás)", "Receiver board (back)")}</text>'
             f'<text x="790" y="520" text-anchor="middle">{tt("Ordenador: MicroBlocks + panel web", "Computer: MicroBlocks + web panel")}</text></g>'
             f'<g {FONT} font-size="14" fill="#4a5a75"><text x="130" y="452" text-anchor="middle">{tt("al conector I2C de la placa", "to the board's I2C connector")}</text>'
             f'<text x="430" y="482" text-anchor="middle">{tt("crea la WiFi CAN1 y recibe los datos", "creates the CAN1 WiFi and receives the data")}</text>'
             f'<text x="790" y="542" text-anchor="middle">{tt("gráfica en directo y repetición del vuelo", "live graph and flight replay")}</text></g>')
    s.append('</svg>')
    return ''.join(s)


# ---------------------------------------------------------------- placa para los simuladores
def placa_sim(p='sim-'):
    """Placa frontal con los 25 LED encendibles (clase sim-led, orden fila*5+columna) y botones A y B pulsables."""
    s = [f'<svg viewBox="-12 -12 354 374" class="sim-placa" role="img" aria-label="' + tt('Placa micro:STEAMakers simulada', 'Simulated micro:STEAMakers board') + '">',
         defs(p), placa_frontal(p, conector=False)]
    for f in range(5):
        for c in range(5):
            x, y = 96 + c * 30, 113 + f * 28.5
            s.append(f'<g class="sim-led"><rect x="{x - 5}" y="{y - 5}" width="28" height="28" rx="8" class="halo"/>'
                     f'<rect x="{x}" y="{y}" width="18" height="18" rx="2.5" fill="#fff6f0" class="cuerpo"/>'
                     f'<circle cx="{x + 9}" cy="{y + 9}" r="6" class="luz"/><circle cx="{x + 7}" cy="{y + 7}" r="2" fill="#fff" opacity=".8"/></g>')
    for x, b in ((42, 'A'), (288, 'B')):
        s.append(f'<g class="sim-btn" data-b="{b}" tabindex="0" role="button" aria-label="{tt("Botón", "Button")} {b}">'
                 f'<circle cx="{x}" cy="30" r="24" fill="transparent"/><circle cx="{x}" cy="30" r="12" class="pulsa"/></g>')
    s.append('<g class="sim-zumb" transform="translate(290 220)" opacity="0"><path d="M-6-6h5l7-7v26l-7-7h-5z" fill="#ffd54a"/>'
             '<path d="M10-8q6 8 0 16M14-12q10 12 0 24" stroke="#ffd54a" stroke-width="2.5" fill="none" stroke-linecap="round"/></g>')
    s.append('</svg>')
    return ''.join(s)


# ---------------------------------------------------------------- corte de la lata (página «La estructura»)
def _perfs(cx, r, ry, y0, y1, ventana, color='#0b2350'):
    """Agujeros del cuerpo impreso, escorzados según el ángulo del cilindro."""
    import math
    s = []
    fila = 0
    y = y0
    while y < y1:
        for k in range(-6, 7):
            phi = math.radians(k * 13 + (6.5 if fila % 2 else 0))
            if abs(phi) > math.radians(80):
                continue
            x = cx + r * math.sin(phi)
            yy = y + ry * math.cos(phi)
            x0, x1, v0, v1 = ventana
            if x0 - 6 < x < x1 + 6 and v0 - 6 < yy < v1 + 6:
                continue
            c = math.cos(phi)
            s.append(f'<ellipse cx="{x:.1f}" cy="{yy:.1f}" rx="{5.5 * c:.2f}" ry="5.5" fill="{color}"/>'
                     f'<ellipse cx="{x + .8 * c:.1f}" cy="{yy + 1.2:.1f}" rx="{4 * c:.2f}" ry="3.6" fill="#000" opacity=".35"/>')
        fila += 1
        y += 21
    return ''.join(s)


def fig_corte(p='cz'):
    """La lata cortada por delante: todo lo que va dentro y dónde."""
    import math
    CX, R, RY = 410, 150, 26
    TOP, BOT = 112, 600
    VX0, VX1, VY0, VY1 = 292, 528, 150, 580
    k = math.sqrt(1 - ((VX1 - CX) / R) ** 2) * RY
    s = [f'<svg viewBox="0 0 820 660" role="img" aria-label="{tt("Corte de la lata: arriba la tapa de rosca con la argolla del paracaídas; dentro, el DHT22 y el BMP280 junto a los agujeros, la placa metida en la shield sujeta con goma EVA, la batería abajo y una esponja en la base", "Cutaway of the can: on top the screw lid with the parachute eyebolt; inside, the DHT22 and the BMP280 next to the holes, the board plugged into the shield held with EVA foam, the battery at the bottom and a sponge at the base")}">',
         defs(p),
         f'''<defs>
<linearGradient id="{p}pla" x1="0" x2="1"><stop offset="0" stop-color="#0f3c86"/><stop offset=".22" stop-color="#3f86e6"/><stop offset=".32" stop-color="#8cc0ff"/><stop offset=".42" stop-color="#3a80df"/><stop offset=".85" stop-color="#1b56b3"/><stop offset="1" stop-color="#0d3274"/></linearGradient>
<linearGradient id="{p}fondo" x1="0" x2="1"><stop offset="0" stop-color="#0f2f66"/><stop offset=".5" stop-color="#1d4e9c"/><stop offset="1" stop-color="#0c2858"/></linearGradient>
<linearGradient id="{p}tapa" x1="0" x2="1"><stop offset="0" stop-color="#1c1f24"/><stop offset=".3" stop-color="#5b626d"/><stop offset=".4" stop-color="#3b4049"/><stop offset="1" stop-color="#15171b"/></linearGradient>
<pattern id="{p}capas" width="8" height="3" patternUnits="userSpaceOnUse"><rect width="8" height="1.2" fill="#fff" opacity=".10"/></pattern>
<pattern id="{p}esponja" width="14" height="12" patternUnits="userSpaceOnUse"><rect width="14" height="12" fill="#f6c94a"/><circle cx="3" cy="3" r="1.8" fill="#d79f1d"/><circle cx="10" cy="8" r="2.3" fill="#d79f1d"/><circle cx="9" cy="2" r="1" fill="#c48a12"/><circle cx="4" cy="9.5" r="1.2" fill="#c48a12"/></pattern>
<pattern id="{p}eva" width="10" height="10" patternUnits="userSpaceOnUse"><rect width="10" height="10" fill="#ffd34d"/><circle cx="3" cy="4" r=".9" fill="#e0ac22"/><circle cx="8" cy="8" r=".8" fill="#e0ac22"/></pattern>
<clipPath id="{p}cil"><path d="M{CX - R} {TOP}V{BOT}A{R} {RY} 0 0 0 {CX + R} {BOT}V{TOP}z"/></clipPath>
</defs>''']
    # sombra en el suelo
    s.append(f'<ellipse cx="{CX}" cy="{BOT + 30}" rx="{R + 40}" ry="20" fill="#0b1a3a" opacity=".18"/>')
    # cordones hacia el paracaídas
    for x in (300, 370, 450, 520):
        s.append(f'<path d="M{CX} 54L{x} -2" stroke="#2b2f36" stroke-width="1.6" opacity=".85"/>')
    # cuerpo impreso: superficie exterior
    s.append(f'<g clip-path="url(#{p}cil)"><rect x="{CX - R}" y="{TOP - 30}" width="{2 * R}" height="{BOT - TOP + 60}" fill="url(#{p}pla)"/>'
             f'<rect x="{CX - R}" y="{TOP - 30}" width="{2 * R}" height="{BOT - TOP + 60}" fill="url(#{p}capas)"/>'
             + _perfs(CX, R, RY, TOP + 12, BOT - 6, (VX0, VX1, VY0, VY1 + k)) + '</g>')
    # ventana del corte: pared del fondo por dentro
    ventana = f'M{VX0} {VY0 + k:.1f}A{R} {RY} 0 0 0 {VX1} {VY0 + k:.1f}V{VY1 + k:.1f}A{R} {RY} 0 0 1 {VX0} {VY1 + k:.1f}z'
    s.append(f'<path d="{ventana}" fill="url(#{p}fondo)"/>')
    s.append(f'<clipPath id="{p}ven"><path d="{ventana}"/></clipPath><g clip-path="url(#{p}ven)">')
    # agujeros vistos por dentro (entra luz)
    for fila in range(int((VY1 - VY0) / 21) + 1):
        for c in range(-3, 4):
            x = CX + c * 34 + (17 if fila % 2 else 0)
            y = VY0 + 20 + fila * 21
            if VX0 + 6 < x < VX1 - 6:
                s.append(f'<ellipse cx="{x}" cy="{y}" rx="4.5" ry="4.2" fill="#bfe0ff" opacity=".55"/>')
    s.append('<rect x="0" y="0" width="820" height="660" fill="url(#' + p + 'capas)" opacity=".6"/>')
    # sensores junto a los agujeros
    dx, dy, kd = 302, 160, .45
    bx, by, kb = 452, 172, .45
    s.append(f'<g transform="translate({dx} {dy}) scale({kd})">{dht22(p)}</g>')
    s.append(f'<g transform="translate({bx} {by}) scale({kb})">{bmp280(p)}</g>')
    # placa metida en la shield, con goma EVA a los lados
    km, ox, oy = .5, CX - 353 * .25, 300
    s.append(f'<rect x="{VX0}" y="{oy + 10}" width="{ox - VX0 + 4}" height="190" rx="4" fill="url(#{p}eva)" stroke="#c9901a"/>'
             f'<rect x="{ox + 353 * km - 4}" y="{oy + 10}" width="{VX1 - (ox + 353 * km) + 4}" height="190" rx="4" fill="url(#{p}eva)" stroke="#c9901a"/>')
    s.append(f'<g transform="translate({ox} {oy}) scale({km})">{montaje(p)}</g>')

    def sh(xy):
        return ox + km * .36 * (xy[0] - 260), oy + km * .36 * (xy[1] - 150)
    # cables del DHT22 a la fila 1 y del BMP280 al conector IIC
    for col, xp, color in (('V', 36, '#e0342b'), ('S', 60, '#f6b93c'), ('G', 84, '#2b2d33')):
        x0, y0 = dx + xp * kd, dy + 205 * kd
        x1, y1 = sh(pos_izq(1, col))
        s.append(cable(f'M{x0:.1f} {y0:.1f}C{x0:.1f} {y0 + 40:.1f} {x1 - 30:.1f} {y1 - 10:.1f} {x1:.1f} {y1:.1f}', color, 2.4))
    for j, (t, color) in enumerate((('V2', '#e0342b'), ('G', '#2b2d33'), ('19', '#2f7be0'), ('20', '#2f9e55'))):
        x0, y0 = bx + (20 + 20 * j) * kb, by + 145 * kb
        x1, y1 = sh(pos_iic(t))
        s.append(cable(f'M{x0:.1f} {y0:.1f}C{x0:.1f} {y0 + 40:.1f} {x1 + 25:.1f} {y1 - 20:.1f} {x1:.1f} {y1:.1f}', color, 2.4))
    # batería tumbada con su cinta de velcro, y cable corto al USB de la shield
    s.append(f'<g transform="translate({CX + 50} 508) rotate(90) scale(.5)">{bateria(p)}</g>'
             + ''.join(f'<rect x="{x}" y="503" width="12" height="62" rx="2" fill="#2b2f36" opacity=".9"/><path d="M{x + 2} 506v56M{x + 6} 506v56M{x + 10} 506v56" stroke="#4a505a" stroke-width="1"/>'
                       for x in (CX - 36, CX + 22)))
    ux, uy = sh((570, 1335))
    s.append(cable(f'M{CX - 50} 536C{CX - 70} 540 {ux - 30} {uy + 20} {ux:.1f} {uy:.1f}', '#3a3f47', 3))
    # esponja en la base
    s.append(f'<rect x="{VX0}" y="562" width="{VX1 - VX0}" height="60" fill="url(#{p}esponja)"/></g>')
    # canto del corte (grosor de la pared) y esponja del borde
    s.append(f'<path d="{ventana}" fill="none" stroke="#7fb4ff" stroke-width="5"/><path d="{ventana}" fill="none" stroke="#0b2350" stroke-width="1"/>')
    # tapa de rosca y argolla
    s.append(f'<path d="M{CX - R - 4} {TOP - 26}V{TOP + 2}A{R + 4} {RY + 1} 0 0 0 {CX + R + 4} {TOP + 2}V{TOP - 26}z" fill="url(#{p}tapa)"/>'
             + ''.join(f'<path d="M{CX + (R + 4) * math.sin(math.radians(a)):.1f} {TOP - 24 + RY * math.cos(math.radians(a)):.1f}v24" stroke="#000" stroke-width="2" opacity=".35"/>'
                       for a in range(-80, 81, 8))
             + f'<ellipse cx="{CX}" cy="{TOP - 26}" rx="{R + 4}" ry="{RY + 1}" fill="#3d434c" stroke="#15171b" stroke-width="2"/>'
             f'<ellipse cx="{CX - 20}" cy="{TOP - 30}" rx="{R - 40}" ry="{RY - 10}" fill="#4d545e"/>'
             f'<ellipse cx="{CX}" cy="{TOP - 30}" rx="22" ry="7" fill="#9aa3ad" stroke="#3a414b" stroke-width="1.5"/>'
             f'<path d="M{CX - 4} {TOP - 32}V64h8V{TOP - 32}z" fill="url(#{p}plata)" stroke="#3a414b"/>'
             f'<ellipse cx="{CX}" cy="54" rx="13" ry="11" fill="none" stroke="#3a414b" stroke-width="7"/><ellipse cx="{CX}" cy="54" rx="13" ry="11" fill="none" stroke="#c4ccd6" stroke-width="4"/>')
    # contorno exterior
    s.append(f'<path d="M{CX - R} {TOP}V{BOT}A{R} {RY} 0 0 0 {CX + R} {BOT}V{TOP}" fill="none" stroke="#0b1a3a" stroke-width="2.5"/>')
    # rótulos
    s.append(rotulo(240, 40, tt('Argolla del paracaídas', 'Parachute eyebolt'), CX - 12, 54, 200))
    s.append(rotulo(240, 100, tt('Tapa de rosca', 'Screw lid'), CX - R - 2, 96, 140))
    s.append(rotulo(240, 182, tt('Agujeros: entra el aire', 'Holes: air gets in'), CX - R + 8, 230, 200))
    s.append(rotulo(240, 250, tt('DHT22 junto a los agujeros', 'DHT22 next to the holes'), dx + 20, dy + 40, 220))
    s.append(rotulo(240, 330, tt('Goma EVA', 'EVA foam'), VX0 + 10, 360, 120))
    s.append(rotulo(240, 540, tt('Batería abajo', 'Battery at the bottom'), CX - 30, 538, 180))
    s.append(rotulo(590, 150, 'BMP280', bx + 50, by + 20, 110, lado='der'))
    s.append(rotulo(590, 300, tt('Placa metida en la shield', 'Board in the shield'), ox + 150, oy + 40, 215, lado='der'))
    s.append(rotulo(590, 420, tt('Cables dupont', 'Dupont wires'), bx + 22, by + 105, 140, lado='der'))
    s.append(rotulo(590, 600, tt('Esponja: amortigua', 'Sponge: cushions'), CX + 60, 590, 175, lado='der'))
    s.append('</svg>')
    return ''.join(s)


# ---------------------------------------------------------------- pasos del paracaídas (página «El paracaídas»)
def _hexagono(cx, cy, r, rot=0):
    import math
    return [(cx + r * math.cos(math.radians(60 * k + rot)), cy + r * math.sin(math.radians(60 * k + rot))) for k in range(6)]


def _tijeras(p):
    """Tijeras abiertas; la punta en (0, 0) y los mangos hacia +x."""
    return (f'<g filter="url(#{p}sombra)">'
            f'<path d="M0 0L52 -7L56 -1L4 2z" fill="url(#{p}plata)" stroke="#5f6874" stroke-width="1"/>'
            f'<path d="M0 0L52 9L55 3L3 -1z" fill="url(#{p}plata)" stroke="#5f6874" stroke-width="1"/>'
            '<circle cx="53" cy="1" r="3.2" fill="#8f9aa8" stroke="#3a414b"/>'
            '<path d="M56 -3C66 -10 72 -20 84 -20c10 0 14 10 6 16-6 5-18 3-34 4z" fill="#e0342b" stroke="#8a1a14" stroke-width="1.5"/>'
            '<ellipse cx="80" cy="-11" rx="7" ry="4.5" fill="#2f6b4f"/>'
            '<path d="M56 5C66 12 72 24 84 24c10 0 14-10 6-16-6-5-18-3-34-4z" fill="#e0342b" stroke="#8a1a14" stroke-width="1.5"/>'
            '<ellipse cx="80" cy="15" rx="7" ry="4.5" fill="#2f6b4f"/></g>')


def fig_paracaidas(p='pz'):
    import math
    import os
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte'))
    import cansat_vuelo as CV
    W = 225
    s = [f'<svg viewBox="0 0 900 330" role="img" aria-label="{tt("Cómo fabricar el paracaídas: recortar un hexágono de tela, hacer un agujero pequeño en el centro, reforzar las seis puntas con cinta y atar seis cordones iguales que se unen en una argolla", "How to make the parachute: cut a fabric hexagon, make a small hole in the centre, reinforce the six corners with tape and tie six equal lines that meet at a ring")}">',
         defs(p),
         f'''<defs>{CV.defs(p)}
<pattern id="{p}rip" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#ff6a1f"/><path d="M0 .5H8M.5 0V8" stroke="#d94f0c" stroke-width=".9" opacity=".7"/></pattern>
<pattern id="{p}mat" width="20" height="20" patternUnits="userSpaceOnUse"><rect width="20" height="20" fill="#2f6b4f"/><path d="M0 .5H20M.5 0V20" stroke="#8fc4a6" stroke-width=".7" opacity=".55"/></pattern>
<radialGradient id="{p}arruga" cx=".35" cy=".3" r=".9"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient>
<linearGradient id="{p}cielo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5aa0ea"/><stop offset="1" stop-color="#cfe6fb"/></linearGradient>
</defs>''']

    def tarjeta(i, cielo=False):
        x = i * W + 10
        return f'<rect x="{x}" y="8" width="{W - 20}" height="226" rx="16" fill="url(#{p}{"cielo" if cielo else "mat"})" stroke="#0b1a3a" stroke-opacity=".25" stroke-width="2"/>'

    def pie(i, t1, t2):
        cx = i * W + W / 2
        return (f'<text x="{cx}" y="266" text-anchor="middle" {FONT} font-size="17" font-weight="800" fill="#0b1a3a">{t1}</text>'
                f'<text x="{cx}" y="290" text-anchor="middle" {FONT} font-size="13.5" fill="#4a5a75">{t2}</text>')

    def tela(pts, extra=''):
        d = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts) + 'z'
        return (f'<g filter="url(#{p}sombra)"><path d="{d}" fill="url(#{p}rip)" stroke="#b8440c" stroke-width="1.2"/>'
                f'<path d="{d}" fill="url(#{p}arruga)"/>{extra}</g>')

    # 1 · Recorta: tela cuadrada con el hexágono marcado y las tijeras
    cx, cy = 112, 120
    cuad = [(cx - 78, cy - 74), (cx + 76, cy - 80), (cx + 80, cy + 76), (cx - 74, cy + 80)]
    hx = _hexagono(cx, cy, 64, 0)
    marca = 'M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in hx) + 'z'
    s.append(tarjeta(0) + tela(cuad, f'<path d="{marca}" fill="none" stroke="#14161a" stroke-width="2" stroke-dasharray="7 5"/>'
                               f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="#14161a"/>')
             + f'<g transform="translate({hx[0][0] - 4:.1f} {hx[0][1] + 6:.1f}) rotate(28) scale(.48)">{_tijeras(p)}</g>')
    s.append(pie(0, tt('1 · Recorta', '1 · Cut out'), tt('un hexágono de tela', 'a fabric hexagon')))
    # 2 · Agujero en el centro, del tamaño de una moneda
    cx = W + 112
    hx = _hexagono(cx, cy, 78, 0)
    def pliegues(cx, hx):
        return ''.join(f'<path d="M{cx} {cy}L{x:.1f} {y:.1f}" stroke="#fff" stroke-width="3" opacity=".18"/>' for x, y in hx)
    s.append(tarjeta(1) + tela(hx, pliegues(cx, hx) + f'<circle cx="{cx}" cy="{cy}" r="9" fill="url(#{p}mat)" stroke="#8f3a0a" stroke-width="2"/>')
             + f'<g transform="translate({cx + 62} {cy + 82})"><circle r="13" fill="url(#{p}oro)" stroke="#8a6416" stroke-width="2"/><circle r="9" fill="none" stroke="#8a6416" stroke-width="1"/></g>')
    s.append(pie(1, tt('2 · Agujero', '2 · Hole'), tt('pequeño, en el centro', 'small, in the centre')))
    # 3 · Refuerza las puntas con cinta y hazles un agujerito
    cx = 2 * W + 112
    hx = _hexagono(cx, cy, 78, 0)
    cintas = ''.join(f'<g transform="translate({x:.1f} {y:.1f}) rotate({60 * k + 45})"><rect x="-13" y="-13" width="26" height="26" rx="2" fill="#f3ead0" opacity=".88" stroke="#c9b98a"/>'
                     f'<circle cx="0" cy="0" r="4" fill="url(#{p}mat)" stroke="#5a4a20" stroke-width="1.5"/></g>'
                     for k, (x, y) in enumerate(_hexagono(cx, cy, 66, 0)))
    s.append(tarjeta(2) + tela(hx, pliegues(cx, hx) + f'<circle cx="{cx}" cy="{cy}" r="9" fill="url(#{p}mat)" stroke="#8f3a0a" stroke-width="2"/>' + cintas)
             + f'<g transform="translate({cx + 70} {cy + 88})" filter="url(#{p}sombra)"><circle r="18" fill="#efe3bf" stroke="#b9a670" stroke-width="2"/><circle r="10" fill="url(#{p}mat)" stroke="#b9a670" stroke-width="2"/></g>')
    s.append(pie(2, tt('3 · Refuerza', '3 · Reinforce'), tt('las puntas con cinta', 'the corners with tape')))
    # 4 · Ata seis cordones iguales: el paracaídas hinchado con la lata
    cx, yc, R, HD, E = 3 * W + 112, 68, 74, 34, .2

    def q(t, phi):
        t, phi = math.radians(t), math.radians(phi)
        return cx + R * math.sin(t) * math.sin(phi), yc - HD * math.cos(t) - E * R * math.sin(t) * math.cos(phi)
    nudo = (cx, 160)
    s.append(tarjeta(3, cielo=True))
    gajos = []
    for k in range(6):
        f0, f1 = k * 60 - 30, k * 60 + 30
        fm = math.radians(k * 60)
        frente = math.cos(fm) > -0.01
        sem0 = [q(t, f0) for t in range(0, 91, 10)]
        sem1 = [q(t, f1) for t in range(90, -1, -10)]
        a, b = sem0[-1], sem1[0]
        ctrl = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - 9)
        d = ('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in sem0) + f'Q{ctrl[0]:.1f} {ctrl[1]:.1f} {b[0]:.1f} {b[1]:.1f}'
             + 'L' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in sem1[1:]) + 'z')
        luz = .55 + .45 * max(0, math.cos(fm - math.radians(-40)))
        gajos.append((math.cos(fm), d, luz, frente))
    for c, d, luz, frente in sorted(gajos):
        if not frente:
            s.append(f'<path d="{d}" fill="#7a2c0a"/>')
    for f in (150, 210):
        x, y = q(90, f)
        s.append(f'<path d="M{x:.1f} {y:.1f}L{nudo[0]} {nudo[1]}" stroke="#2b2f36" stroke-width="1.1" opacity=".55"/>')
    for c, d, luz, frente in sorted(gajos):
        if frente:
            s.append(f'<path d="{d}" fill="url(#{p}rip)" stroke="#a63c08" stroke-width="1.2"/>'
                     f'<path d="{d}" fill="#000" opacity="{(1 - luz) * .55:.2f}"/><path d="{d}" fill="#fff" opacity="{max(0, luz - .8) * .9:.2f}"/>')
    s.append(f'<ellipse cx="{cx}" cy="{yc - HD - 1}" rx="5" ry="1.6" fill="#5a2a10"/>')
    for f in (-30, 30, 90, 270):
        x, y = q(90, f)
        s.append(f'<path d="M{x:.1f} {y:.1f}L{nudo[0]} {nudo[1]}" stroke="#2b2f36" stroke-width="1.2" opacity=".9"/>'
                 f'<rect x="{x - 4:.1f}" y="{y - 4:.1f}" width="8" height="8" rx="1" fill="#f3ead0" opacity=".9" transform="rotate(45 {x:.1f} {y:.1f})"/>')
    s.append(f'<circle cx="{nudo[0]}" cy="{nudo[1]}" r="4" fill="none" stroke="#8f9aa8" stroke-width="2.5"/>'
             f'<path d="M{nudo[0]} {nudo[1] + 4}V174" stroke="#1d2b4f" stroke-width="2"/>'
             f'<g transform="translate({nudo[0]} 176) scale(.62)">{CV._lata(p)}</g>')
    s.append(pie(3, tt('4 · Ata', '4 · Tie'), tt('seis cordones iguales', 'six equal lines')))
    s.append('</svg>')
    return ''.join(s)


# ---------------------------------------------------------------- GPS, LoRa, microSD y montaje completo
def pos_der(n, col):
    """Centro del pin de la fila n de la derecha (10-20); col: 'S', 'V', 'G'."""
    return {'S': 985, 'V': 1030, 'G': 1078}[col], 718 + FILA_DER.index(str(n)) * 49


def pos_spi(t):
    return 1206, 970 + ['16', '15', '14', '13', 'V2', 'G'].index(t) * 46


def gps(p):
    """Módulo GPS Keyestudio KS0319 (NEO-7M). Coordenadas 0..150 × 0..200; patas abajo en x = 25 + 25·k:
    VCC, GND, TXD, RXD, PPS."""
    s = [f'<g filter="url(#{p}sombra)">',
         f'<rect x="0" y="0" width="150" height="172" rx="8" fill="url(#{p}azulpcb)" stroke="#0c2b55" stroke-width="2"/>',
         '<circle cx="14" cy="14" r="6" fill="#fff" stroke="#9aa3ae"/><circle cx="136" cy="14" r="6" fill="#fff" stroke="#9aa3ae"/>',
         # antena cerámica
         '<rect x="34" y="14" width="82" height="70" rx="5" fill="#d8b77c" stroke="#8a6a35" stroke-width="2"/>',
         '<rect x="46" y="26" width="58" height="46" rx="3" fill="#e9d2a2" stroke="#b99558"/>',
         '<circle cx="85" cy="40" r="4" fill="#c9a36a" stroke="#8a6a35"/>',
         # módulo NEO-7M
         f'<rect x="38" y="94" width="58" height="50" rx="3" fill="url(#{p}plata)" stroke="#5f6874" stroke-width="1.5"/>',
         f'<text x="67" y="116" text-anchor="middle" {MONO} font-size="8.5" font-weight="800" fill="#4a5568">u-blox</text>',
         f'<text x="67" y="130" text-anchor="middle" {MONO} font-size="8.5" font-weight="800" fill="#4a5568">NEO-7M</text>',
         # conector SMA, micro USB y LED
         f'<rect x="112" y="96" width="30" height="26" rx="3" fill="url(#{p}oro)" stroke="#8a6416"/><circle cx="127" cy="109" r="6" fill="#b8862a" stroke="#6b4c10"/>',
         f'<rect x="108" y="130" width="34" height="16" rx="3" fill="url(#{p}plata)" stroke="#5f6874"/>',
         '<circle cx="20" cy="104" r="5" fill="#ff4d3a" stroke="#7a1d14"/><circle cx="20" cy="104" r="9" fill="#ff4d3a" opacity=".25"/>']
    for k, t in enumerate(('VCC', 'GND', 'TXD', 'RXD', 'PPS')):
        x = 25 + k * 25
        s.append(f'<rect x="{x - 8}" y="160" width="16" height="16" fill="#1a1c20"/><rect x="{x - 2.5}" y="174" width="5" height="26" fill="#c7cdd5"/>'
                 f'<text x="{x}" y="156" text-anchor="middle" {FONT} font-size="9" font-weight="800" fill="#fff">{t}</text>')
    s.append('</g>')
    return ''.join(s)


LORA_PINES = ('GND', '3.3V', 'SCK', 'MISO', 'MOSI', 'NSS', 'RST', 'DIO0')


def lora(p):
    """Módulo LoRa SX1276 / RFM95 en su placa adaptadora. Coordenadas 0..160 × 0..200; patas abajo en x = 17 + 18·k."""
    s = [f'<g filter="url(#{p}sombra)">',
         '<path d="M128 40C128 20 150 22 146 6" stroke="#2b2f36" stroke-width="3" fill="none"/>'
         + ''.join(f'<ellipse cx="{128 + (k % 2) * 2}" cy="{38 - k * 4}" rx="6" ry="2" fill="none" stroke="#c7cdd5" stroke-width="2"/>' for k in range(8)),
         '<rect x="0" y="40" width="160" height="136" rx="8" fill="#1f7a4b" stroke="#0c3f25" stroke-width="2"/>',
         f'<rect x="28" y="52" width="104" height="96" rx="4" fill="url(#{p}plata)" stroke="#5f6874" stroke-width="1.5"/>',
         f'<text x="80" y="94" text-anchor="middle" {MONO} font-size="11" font-weight="800" fill="#4a5568">RFM95</text>',
         f'<text x="80" y="110" text-anchor="middle" {MONO} font-size="9" fill="#5f6874">SX1276 · 868</text>',
         f'<rect x="120" y="44" width="16" height="12" rx="2" fill="url(#{p}oro)" stroke="#8a6416"/>']
    for k, t in enumerate(LORA_PINES):
        x = 17 + k * 18
        s.append(f'<rect x="{x - 7}" y="164" width="14" height="14" fill="#1a1c20"/><rect x="{x - 2.5}" y="176" width="5" height="24" fill="#c7cdd5"/>'
                 f'<text x="{x}" y="160" text-anchor="middle" {FONT} font-size="6.5" font-weight="800" fill="#fff">{t}</text>')
    s.append('</g>')
    return ''.join(s)


def microsd(p):
    """Tarjeta microSD vista de frente. Coordenadas 0..60 × 0..80."""
    return (f'<g filter="url(#{p}sombra)"><path d="M0 4a4 4 0 0 1 4-4H44l16 16V76a4 4 0 0 1-4 4H4a4 4 0 0 1-4-4V40l4-4V20L0 16z" fill="#1d2b4f" stroke="#0b1a3a" stroke-width="2"/>'
            + ''.join(f'<rect x="{6 + k * 6}" y="4" width="4" height="12" rx="1" fill="url(#{p}oro)"/>' for k in range(7))
            + f'<text x="30" y="46" text-anchor="middle" {FONT} font-size="11" font-weight="900" fill="#fff">micro</text>'
            f'<text x="30" y="60" text-anchor="middle" {FONT} font-size="14" font-weight="900" fill="#ffd34d">SD</text></g>')


def _conex(p, partes, alto=700):
    """Montaje (placa en la shield) con los módulos que se indiquen: 'dht', 'bmp', 'gps', 'lora', 'bat'."""
    e = 0.36
    X, Y = 330, 210

    def q(px, py):
        return X + (px - 260) * e, Y + (py - 150) * e
    s = [defs(p), _shield_en(p, X, Y, e),
         f'<g transform="translate({X + (750 - 260) * e - 124} {Y - 72}) scale(.75)">{placa_frontal(p, conector=False)}</g>']
    tit = []
    if 'dht' in partes:
        dx, dy = 70, alto - 250
        s.append(f'<g transform="translate({dx} {dy})">{dht22(p)}</g>')
        for xp, col, c in ((36, 'V', '#e0342b'), (60, 'S', '#f6b93c'), (84, 'G', '#2b2d33')):
            x1, y1 = q(*pos_izq(1, col))
            s.append(cable(f'M{dx + xp} {dy + 208}C{dx + xp} {dy + 270} {x1 - 60} {y1 + 40} {x1} {y1}', c))
        tit.append((dx + 60, dy - 14, tt('DHT22 → fila 1', 'DHT22 → row 1')))
    if 'gps' in partes:
        gx, gy = 120, 150
        s.append(f'<g transform="translate({gx} {gy})">{gps(p)}</g>')
        for k, col, c in ((0, 'V', '#e0342b'), (1, 'G', '#2b2d33'), (2, 'S', '#f6b93c')):
            x0, y0 = gx + 25 + k * 25, gy + 200
            x1, y1 = q(*pos_izq(9, col))
            s.append(cable(f'M{x0} {y0}C{x0} {y0 + 90} {x1 - 50} {y1 + 10} {x1} {y1}', c))
        tit.append((gx + 75, gy - 14, tt('GPS → fila 9 (TXD a S)', 'GPS → row 9 (TXD to S)')))
    if 'bmp' in partes:
        bx, by = 840, 420
        s.append(f'<g transform="translate({bx} {by})">{bmp280(p)}</g>')
        destinos = {'VCC': 'V2', 'GND': 'G', 'SCL': '19', 'SDA': '20'}
        colores = {'VCC': '#e0342b', 'GND': '#2b2d33', 'SCL': '#2f7be0', 'SDA': '#2f9e55'}
        for k, pin in enumerate(('VCC', 'GND', 'SCL', 'SDA')):
            x0, y0 = bx + 20 + k * 20, by + 146
            x1, y1 = q(*pos_iic(destinos[pin]))
            s.append(cable(f'M{x0} {y0}C{x0} {y0 + 50} {x1 + 120 + k * 10} {y1 + 30} {x1} {y1}', colores[pin], 6))
        tit.append((bx + 70, by - 14, tt('BMP280 → I2C', 'BMP280 → I2C')))
    if 'lora' in partes:
        lx, ly = 800, 110
        s.append(f'<g transform="translate({lx} {ly})">{lora(p)}</g>')
        dest = {'GND': q(*pos_spi('G')), '3.3V': q(*pos_spi('V2')), 'SCK': q(*pos_spi('13')), 'MISO': q(*pos_spi('14')),
                'MOSI': q(*pos_spi('15')), 'NSS': q(*pos_der(12, 'S')), 'RST': q(*pos_der(10, 'S'))}
        colores = {'GND': '#2b2d33', '3.3V': '#e0342b', 'SCK': '#2f7be0', 'MISO': '#8e44ad', 'MOSI': '#2f9e55',
                   'NSS': '#f6b93c', 'RST': '#e67e22', 'DIO0': '#16a3b5'}
        for k, pin in enumerate(LORA_PINES):
            if pin not in dest:
                continue   # DIO0 no hace falta: la biblioteca pregunta al módulo si ha llegado algo
            x0, y0 = lx + 17 + k * 18, ly + 200
            x1, y1 = dest[pin]
            d = f'M{x0} {y0}C{x0} {y0 + 60} {x1 + 60 + k * 9} {y1 - 30} {x1} {y1}'
            s.append(cable(d, colores[pin], 4.5))
        tit.append((lx + 80, ly - 14, tt('LoRa → SPI + pines 10 y 12', 'LoRa → SPI + pins 10 and 12')))
    s.append(f'<g {FONT} font-weight="800" font-size="16" fill="#0b1a3a" text-anchor="middle">'
             + ''.join(f'<text x="{x}" y="{y}">{txt}</text>' for x, y, txt in tit) + '</g>')
    leyenda = [('#1b1c1f', tt('G · tierra (−)', 'G · ground (−)')), ('#e0342b', tt('V · voltaje (+)', 'V · voltage (+)')),
               ('#f6d43c', tt('S · señal', 'S · signal')), ('#2f9e55', tt('SDA / SCL · datos I2C', 'SDA / SCL · I2C data'))]
    for i, (c, txt) in enumerate(leyenda):
        s.append(f'<g transform="translate({24 if alto <= 700 else 760} {alto - 120 + i * 26 - (0 if alto <= 700 else 90)})"><rect width="18" height="18" rx="4" fill="{c}" stroke="#0b1a3a" stroke-width="1.5"/>'
                 f'<text x="26" y="14" {FONT} font-size="14" font-weight="700" fill="#0b1a3a">{txt}</text></g>')
    s.append(rotulo(990, alto - 24, tt('Puentes V1 y V2 en 3V3', 'Jumpers V1 and V2 on 3V3'), *q(1042, 1225), 220))
    return ''.join(s)


def fig_gps():
    return (f'<svg viewBox="0 0 1000 700" role="img" aria-label="{tt("Conexión del GPS: VCC a V, GND a G y TXD a S en la fila del pin 9 de la shield; RXD y PPS no se conectan", "GPS wiring: VCC to V, GND to G and TXD to S on the pin 9 row of the shield; RXD and PPS are not connected")}">'
            + _conex('gp-', ('gps',)) + '</svg>')


def fig_lora():
    return (f'<svg viewBox="0 0 1000 700" role="img" aria-label="{tt("Conexión del módulo LoRa: SCK, MISO y MOSI al conector SPI (13, 14 y 15), 3,3 V y GND al mismo conector, NSS a la fila 12 y RST a la fila 10; DIO0 no se conecta", "LoRa module wiring: SCK, MISO and MOSI to the SPI header (13, 14 and 15), 3.3 V and GND to the same header, NSS to row 12 and RST to row 10; DIO0 is not connected")}">'
            + _conex('lo-', ('lora',)) + '</svg>')


def fig_final():
    return (f'<svg viewBox="0 0 1000 860" role="img" aria-label="{tt("Conexionado completo del CanSat Explorer: DHT22 en la fila 1, GPS en la fila 9 y BMP280 en el conector I2C, con la placa metida en la shield", "Complete CanSat Explorer wiring: DHT22 on row 1, GPS on row 9 and BMP280 on the I2C header, with the board plugged into the shield")}">'
            + _conex('fi-', ('dht', 'gps', 'bmp'), alto=860) + '</svg>')


def fig_microsd():
    p = 'sd-'
    return (f'<svg viewBox="0 0 640 360" role="img" aria-label="{tt("La tarjeta microSD entra en la ranura de la parte de atrás de la placa, con los contactos dorados hacia la placa", "The microSD card goes into the slot on the back of the board, with the gold contacts facing the board")}">'
            + defs(p) + f'<g transform="translate(40 10)">{placa_trasera(p)}</g>'
            + f'<g transform="translate(470 150) rotate(-90)">{microsd(p)}</g>'
            + '<path d="M462 120H400" stroke="#1f63c6" stroke-width="4" marker-end="url(#sd-flecha)" stroke-linecap="round"/>'
            + '<defs><marker id="sd-flecha" markerWidth="8" markerHeight="8" refX="4" refY="4" orient="auto"><path d="M0 0L8 4L0 8z" fill="#1f63c6"/></marker></defs>'
            + rotulo(620, 220, tt('Ranura microSD', 'microSD slot'), 360, 225, 160, lado='izq')
            + rotulo(620, 300, tt('Hasta 32 GB · FAT32', 'Up to 32 GB · FAT32'), 500, 170, 190, lado='izq')
            + '</svg>')
