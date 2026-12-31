"""Panel de cada programa de MicroBlocks: bloques (o su imagen PNG con el programa dentro),
descarga del proyecto .ubp y enlace para abrirlo directamente en microblocks.fun.

Igual que en «micro:bit en el aula»: el programa se escribe en el formato de texto de MicroBlocks
(el de los .ubp); mbk.py lo dibuja con los nombres oficiales en español y genera el .ubp con las
bibliotecas que usa. herramientas/renderizar_microblocks.py crea las imágenes PNG.
"""
import os
import re
import urllib.parse
from html import escape as e

import mbk
from idioma import EN, LANG, t

SITE_URL = 'https://pablomoraga.github.io/CanSat-Explorer/'
AQUI = os.path.dirname(os.path.abspath(__file__))
PNG_DIR = os.path.join(AQUI, 'estatico', 'img', 'microblocks', 'en') if EN else os.path.join(AQUI, 'estatico', 'img', 'microblocks')
IMG = 'img/microblocks/en/' if EN else 'img/microblocks/'
UBP = {}      # nombre -> texto del .ubp
PNG = {}      # nombre -> {html, text} (trabajos pendientes para el renderizador)

NOMBRE_LIB = {'microSTEAMakers': 'micro:STEAMakers'} if EN else {'microSTEAMakers': 'micro:STEAMakers', 'LED Display': 'Pantalla LED', 'Tone': 'Tonos',
              'Files': 'Archivos', 'WiFi Radio': 'WiFi Radio', 'WiFi': 'WiFi'}


def bm(*filas):
    """Dibujo de la pantalla 5×5 (5 cadenas con # y .) -> número del bloque «pantalla»."""
    n = 0
    for f, fila in enumerate(filas):
        for c, ch in enumerate(fila.replace(' ', '')):
            if ch == '#':
                n |= 1 << (f * 5 + c)
    return n


def bloques(src):
    """HTML de los bloques, con la variable --c que usan las muescas del CSS."""
    html = mbk.render(src)
    return re.sub(r'style="background:(#[0-9A-Fa-f]{6})"', r'style="background:\1;--c:\1"', html)


def _png_size(path):
    b = open(path, 'rb').read(24)
    return int.from_bytes(b[16:20], 'big'), int.from_bytes(b[20:24], 'big')


def panel(nombre, src, desc, prefijo='../', editor='run'):
    """editor='run-pilot' abre la versión pilot de MicroBlocks (bibliotecas que aún no están en la normal)."""
    UBP[nombre] = mbk.ubp(src, desc)
    html = bloques(src)
    PNG[nombre] = dict(html=html, text=mbk.script_text(src))
    libs = mbk.used_libraries(src)
    png = os.path.join(PNG_DIR, nombre + '.png')
    if os.path.exists(png):
        w, h = _png_size(png)
        vista = (f'<figure class="mb-png"><img src="{prefijo}{IMG}{nombre}.png" width="{w // 2}" height="{h // 2}" '
                 f'alt="{t("Programa de MicroBlocks", "MicroBlocks program")}: {e(desc)}" draggable="true" loading="lazy">'
                 + t('<figcaption><b>Arrastra esta imagen</b> al área de programación de MicroBlocks y aparecerán los bloques '
                     '(también puedes guardarla y soltarla después).</figcaption></figure>',
                     '<figcaption><b>Drag this picture</b> onto the MicroBlocks scripting area and the blocks will appear '
                     '(you can also save it and drop it in later).</figcaption></figure>'))
    else:
        vista = f'<div class="mb-solo">{html}</div>'
    lib_txt = ''
    if libs:
        lib_txt = (t('<p class="ext"><b>Bibliotecas:</b> ', '<p class="ext"><b>Libraries:</b> ')
                   + ', '.join(f'<span class="lib">{e(NOMBRE_LIB.get(l, l))}</span>' for l in libs)
                   + t('. Al abrir el proyecto se cargan solas.</p>', '. They load by themselves when you open the project.</p>'))
    abrir = (f'https://microblocks.fun/{editor}/microblocks.html?lang={LANG}&project='
             + urllib.parse.quote(SITE_URL + ('en/' if EN else '') + 'programas/microblocks/' + nombre + '.ubp', safe=''))
    png_btn = (f' <a class="btn-sec" href="{prefijo}{IMG}{nombre}.png" download>⬇ {t("Guardar la imagen", "Save the picture")}</a>'
               if os.path.exists(png) else '')
    return (f'{vista}{lib_txt}<p class="acciones"><a class="btn-sec" href="{e(abrir)}" target="_blank" rel="noopener">↗ {t("Abrir en MicroBlocks", "Open in MicroBlocks")}</a> '
            f'<a class="btn-sec" href="{prefijo}programas/microblocks/{nombre}.ubp" download>⬇ {t("Descargar .ubp", "Download .ubp")}</a>{png_btn}</p>')


def escribe(docs):
    """Guarda los .ubp en docs/programas/microblocks y la lista de imágenes pendientes."""
    import json
    d = os.path.join(docs, 'programas', 'microblocks')
    os.makedirs(d, exist_ok=True)
    for nombre, texto in UBP.items():
        with open(os.path.join(d, nombre + '.ubp'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(texto)
    sal = os.path.join(AQUI, '_salida')
    os.makedirs(sal, exist_ok=True)
    with open(os.path.join(sal, 'microblocks-pendientes-en.json' if EN else 'microblocks-pendientes.json'), 'w', encoding='utf-8') as f:
        json.dump([dict(id=k, **v) for k, v in PNG.items()], f, ensure_ascii=False)
