"""Genera la web estática de CanSat Explorer en la carpeta ../docs

    python fuente/build.py
"""
import hashlib
import os
import shutil
import sys
from html import escape

AQUI = os.path.dirname(os.path.abspath(__file__))
LANG = 'en' if 'en' in sys.argv[1:] else 'es'
sys.path.insert(0, AQUI)
if LANG == 'en':
    # los módulos de contenido en inglés (misma estructura) tienen prioridad
    sys.path.insert(0, os.path.join(AQUI, 'en'))

import re  # noqa: E402
from secciones import SECCIONES, SECCION_DE, INDICE_ANTIGUO, N_RETOS  # noqa: E402
from posit import posit  # noqa: E402
from mp_programas import MP, MP_NOTA
from animaciones import ANIM
from miniaturas import OBJ, mini_para
import json, subprocess, tempfile
import admin as ADMIN  # noqa: E402
from portada import portada_html  # noqa: E402

RAIZ = os.path.dirname(AQUI)
SALIDA = os.path.join(RAIZ, 'docs', 'en') if LANG == 'en' else os.path.join(RAIZ, 'docs')
ESTATICO = os.path.join(AQUI, 'estatico')

SITIO = 'CanSat Explorer'

_T = {
    'es': {
        'menu': 'Abrir el menú', 'buscar': 'Buscar en la web', 'otra': 'English', 'otra_t': 'Read this page in English', 'otra_l': 'en',
        'pie1': 'Contenidos con licencia', 'lic': 'https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es', 'adm': 'Administración',
        'pie2': 'Material educativo independiente inspirado en el desafío CanSat de ESA y ESERO España. '
                'MicroBlocks es un proyecto de código abierto; sus bibliotecas se distribuyen con licencia MPL 2.0. '
                'ESP32 micro:STEAMakers es un producto de Keyestudio / Innovadidactic. Este material no está vinculado a ninguna de estas organizaciones.',
        'hint_mb': 'Así se ven los bloques en MicroBlocks. Constrúyelos tú arrastrándolos desde la paleta: los colores te dicen en qué categoría buscar cada uno.',
        'copiar': 'Copiar', 'opcional': 'opcional', 'inicio': 'Inicio', 'presentacion': 'Presentación', 'reto': 'Reto', 'RETO': 'RETO',
        'nivel': 'Nivel', 'objetivo': 'Objetivo', 'necesitas': 'Necesitas', 'pasos': 'Paso a paso', 'pistas': 'Ayuda: pistas',
        'solucion': 'Una solución posible', 'ciencia': '¿Qué está pasando?', 'ysi': '¿Y si…?', 'hecho': 'Marcar como hecho',
        'adm_t': 'Área de administración',
        'adm_p': 'Material para dar la formación de CanSat Explorer a docentes y alumnado. Introduce el usuario y la contraseña.',
        'usuario': 'Usuario', 'clave': 'Contraseña', 'entrar': 'Entrar', 'adm_err': 'Usuario o contraseña incorrectos.', 'salir': 'Cerrar sesión',
        'home_t': 'Un satélite en una lata para Primaria',
        'home_d': 'Proyecto CanSat para Primaria con la placa ESP32 micro:STEAMakers y MicroBlocks: construye un minisatélite, '
                  'mide temperatura, presión y altura, y envía los datos a tu estación de tierra.',
    },
    'en': {
        'menu': 'Open the menu', 'buscar': 'Search the site', 'otra': 'Español', 'otra_t': 'Leer esta página en español', 'otra_l': 'es',
        'pie1': 'Content licensed under', 'lic': 'https://creativecommons.org/licenses/by-nc-nd/4.0/', 'adm': 'Admin',
        'pie2': 'Independent educational material inspired by the ESA and ESERO Spain CanSat challenge. '
                'MicroBlocks is an open-source project; its libraries are distributed under the MPL 2.0 licence. '
                'ESP32 micro:STEAMakers is a Keyestudio / Innovadidactic product. This material is not affiliated with any of these organisations.',
        'hint_mb': 'This is how the blocks look in MicroBlocks. Build them yourself by dragging them from the palette: the colours tell you which category to look in.',
        'copiar': 'Copy', 'opcional': 'optional', 'inicio': 'Home', 'presentacion': 'Overview', 'reto': 'Challenge', 'RETO': 'CHALLENGE',
        'nivel': 'Level', 'objetivo': 'Goal', 'necesitas': 'You need', 'pasos': 'Step by step', 'pistas': 'Help: hints',
        'solucion': 'One possible solution', 'ciencia': "What's going on?", 'ysi': 'What if…?', 'hecho': 'Mark as done',
        'adm_t': 'Admin area',
        'adm_p': 'Material for running CanSat Explorer training for teachers and pupils. Enter the username and password.',
        'usuario': 'Username', 'clave': 'Password', 'entrar': 'Log in', 'adm_err': 'Wrong username or password.', 'salir': 'Log out',
        'home_t': 'A satellite in a can for primary school',
        'home_d': 'A CanSat project for primary school with the ESP32 micro:STEAMakers board and MicroBlocks: build a mini-satellite, '
                  'measure temperature, pressure and altitude, and send the data to your ground station.',
    },
}
T = _T[LANG]


def version():
    h = hashlib.sha1()
    for carpeta, _, archivos in os.walk(AQUI):
        for a in sorted(archivos):
            if a.endswith(('.py', '.css', '.js', '.svg')):
                with open(os.path.join(carpeta, a), 'rb') as f:
                    h.update(f.read())
    return h.hexdigest()[:8]


V = version()

ICO = {
    'obj': '<svg class="ico" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.3" fill="currentColor"/></svg>',
    'pista': '<svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 18h6M10 21h4"/><path d="M12 3a6 6 0 0 0-3.5 10.9c.6.5 1 1.2 1 2.1h5c0-.9.4-1.6 1-2.1A6 6 0 0 0 12 3z"/></svg>',
    'sol': '<svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M8 12.5l2.7 2.7L16 9.8"/></svg>',
    'cohete': '<svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 2c3 2.5 4.5 6 4.5 10l-2 4h-5l-2-4C7.5 8 9 4.5 12 2z"/><circle cx="12" cy="9" r="1.6"/><path d="M9.5 16L7 19l3-.5M14.5 16L17 19l-3-.5M11 19.5l1 2.5 1-2.5"/></svg>',
    'ojo': '<svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3l9 16H3z"/><path d="M12 10v4M12 17v.5"/></svg>',
    'reloj': '<svg class="ico" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
    'caja': '<svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7l9-4 9 4-9 4z"/><path d="M3 7v10l9 4 9-4V7M12 11v10"/></svg>',
    'aprende': '<svg class="ico" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 8l10-5 10 5-10 5z"/><path d="M6 10v5c0 1.7 2.7 3 6 3s6-1.3 6-3v-5"/></svg>',
}


def cabecera(prefijo, activa=None, ruta='index.html'):
    nav = ''.join(
        f'<a href="{prefijo}{s["id"]}/index.html" title="{escape(s["titulo"])}"'
        f'{" class=\"on\"" if s["id"] == activa else ""}>{escape(s["corto"])}</a>'
        for s in SECCIONES)
    return (f'<header class="top"><a class="brand" href="{prefijo}index.html">'
            f'<img src="{prefijo}img/icono.svg?v={V}" alt="" width="42" height="42">'
            f'<span class="brand-t">CanSat <em class="lapiz">Explorer</em></span></a>'
            + (f'<a class="idioma" href="{prefijo}{"en/" if LANG == "es" else "../"}{ruta}" hreflang="{T["otra_l"]}" lang="{T["otra_l"]}" title="{T["otra_t"]}"><span class="l-largo">{T["otra"]}</span><span class="l-corto">{T["otra_l"].upper()}</span></a>'
               if os.path.isdir(os.path.join(AQUI, 'en')) else '') +
            f'<button class="buscar-btn" type="button" aria-label="{T["buscar"]}" title="{T["buscar"]} (/)">'
            '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.6"/>'
            '<path d="M15.5 15.5L21 21" stroke="currentColor" stroke-width="2.8" stroke-linecap="round"/></svg></button>'
            f'<button class="menu-btn" type="button" aria-label="{T["menu"]}">☰</button>'
            f'<nav class="topnav">{nav}</nav></header>')


def pie(prefijo):
    return (f'<footer class="pie"><p>© Club Robótica Granada · {T["pie1"]} '
            f'<a href="{T["lic"]}" rel="license noopener" target="_blank">CC BY-NC-ND 4.0</a>'
            f' · <a href="https://github.com/pablomoraga" target="_blank" rel="noopener">github.com/pablomoraga</a>'
            f' · <a href="{prefijo}admin/index.html">🔒 {T["adm"]}</a></p>'
            f'<p class="pie-s">{T["pie2"]}</p></footer>')


def documento(titulo, cuerpo, prefijo, activa=None, descripcion='', ruta='index.html'):
    return (f'<!DOCTYPE html><html lang="{LANG}"><head><meta charset="utf-8">'
            f'<meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{escape(titulo)}</title>'
            f'<meta name="description" content="{escape(descripcion)}">'
            f'<link rel="icon" href="{prefijo}img/icono.svg?v={V}">'
            f'<link rel="stylesheet" href="{prefijo}css/estilo.css?v={V}"></head><body>'
            f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="lapiz" x="-5%" y="-10%" width="110%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="2" seed="7" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2"/></filter></svg>'
            f'{cabecera(prefijo, activa, ruta)}{cuerpo}{pie(prefijo)}'
            f'<script src="{prefijo}js/app.js?v={V}"></script></body></html>')


def did(s, p):
    return f'p/{p["slug"]}' if p.get('practica') else f'{s["id"]}/{p["slug"]}'


def solucion_tabs(p):
    mb = p['solucion'] + f'<p class="hint">{T["hint_mb"]}</p>'
    code = MP.get(p['slug'])
    if not code:
        return mb
    py = (f'<p class="hint">{MP_NOTA}</p><pre class="code"><code>{escape(code.strip())}</code></pre>'
          f'<button class="copiar" type="button">{T["copiar"]}</button>')
    return ('<div class="tabs"><div class="tab-bar" role="tablist">'
            '<button type="button" role="tab" data-t="mb" aria-selected="true">MicroBlocks</button>'
            f'<button type="button" role="tab" data-t="py" aria-selected="false">MicroPython <small>({T["opcional"]})</small></button></div>'
            f'<div class="tab-panel on" data-t="mb">{mb}</div><div class="tab-panel" data-t="py">{py}</div></div>')


def bloque_posits(p):
    if not p.get('posits'):
        return ''
    return '<div class="posits">' + ''.join(posit(*x) for x in p['posits']) + '</div>'


def remapea(html):
    def r(mt):
        sec, slug = mt.group(1), mt.group(2)
        slug = {'placa': 'conoce-la-placa', 'la-mision': 'cansat-explorer'}.get(slug, slug)
        if slug == 'index':
            return f'../{INDICE_ANTIGUO.get(sec, sec)}/index.html'
        return f'../{SECCION_DE.get(slug, sec)}/{slug}.html'
    return re.sub(r'\.\./(empezar|material|microblocks|programas|mision|datos|docentes|desafio|placa|cansat)/([\w-]+)\.html', r, html)


def lateral(seccion_activa, pagina_activa):
    partes = [f'<aside class="side"><a class="side-home" href="../index.html">← {T["inicio"]}</a>']
    for s in SECCIONES:
        abierto = ' open' if s['id'] == seccion_activa else ''
        partes.append(f'<details{abierto}><summary><span class="num">{s["num"]}</span> {escape(s["titulo"])}</summary><ul>')
        partes.append(f'<li><a href="../{s["id"]}/index.html"{" class=\"on\"" if (s["id"] == seccion_activa and pagina_activa is None) else ""}>{T["presentacion"]}</a></li>')
        for i, p in enumerate(s['paginas'], 1):
            on = s['id'] == seccion_activa and p['slug'] == pagina_activa
            etiqueta = (f'<b class="reto-n">{T["reto"]} {p["n"]}</b> · {escape(p["titulo"])}' if p.get('practica')
                        else escape(p['titulo']))
            partes.append(f'<li><a href="../{s["id"]}/{p["slug"]}.html" data-id="{did(s, p)}"'
                          f'{" class=\"on\"" if on else ""}>{etiqueta}</a></li>')
        partes.append('</ul></details>')
    partes.append('</aside>')
    return ''.join(partes)


def ficha_practica(p):
    """Bloques fijos de una práctica guiada."""
    h = []
    meta = [f'<span class="chip chip-num">{T["reto"]} {p["n"]:02d}</span>']
    if p.get('nivel'):
        meta.append(f'<span class="chip">{T["nivel"]} {"★" * p["nivel"]}{"☆" * (3 - p["nivel"])}</span>')
    if p.get('tiempo'):
        meta.append(f'<span class="chip">{ICO["reloj"]} {p["tiempo"]}</span>')
    for c in p.get('conceptos', []):
        meta.append(f'<span class="chip chip-c">{escape(c)}</span>')
    h.append('<p class="meta">' + ' '.join(meta) + '</p>')
    fig = OBJ.get(p['slug'], '')
    h.append(f'<div class="caja obj{" con-fig" if fig else ""}"><div><h3>{ICO["obj"]} {T["objetivo"]}</h3><p>{p["objetivo"]}</p></div>{fig}</div>')
    if p.get('material'):
        h.append(f'<div class="caja mat"><h3>{ICO["caja"]} {T["necesitas"]}</h3><ul class="nec">' +
                 ''.join(f'<li>{mini_para(x)}<span>{x}</span></li>' for x in p['material']) + '</ul></div>')
    if p.get('antes'):
        h.append(p['antes'])
    h.append(f'<h2>{T["pasos"]}</h2><ol class="pasos">' + ''.join(f'<li>{x}</li>' for x in p['pasos']) + '</ol>')
    if p.get('sim'):
        h.append(p['sim'])
    if p.get('pistas'):
        h.append(f'<details class="ayuda"><summary>{ICO["pista"]} {T["pistas"]}</summary><ul>' +
                 ''.join(f'<li>{x}</li>' for x in p['pistas']) + '</ul></details>')
    h.append(f'<details class="ayuda sol"><summary>{ICO["sol"]} {T["solucion"]}</summary>{solucion_tabs(p)}</details>')
    if p.get('ciencia'):
        h.append(f'<div class="caja ciencia"><h3>{ICO["aprende"]} {T["ciencia"]}</h3>{p["ciencia"]}</div>')
    if p.get('retos'):
        h.append(f'<div class="caja retos"><h3>{ICO["cohete"]} {T["ysi"]}</h3><ul>' +
                 ''.join(f'<li>{x}</li>' for x in p['retos']) + '</ul></div>')
    return ''.join(h)


def pagina_interior(s, idx, p):
    pags = s['paginas']
    ant = pags[idx - 1] if idx > 0 else None
    sig = pags[idx + 1] if idx + 1 < len(pags) else None
    nav = '<nav class="prevnext">'
    nav += (f'<a href="{ant["slug"]}.html">« {escape(ant["titulo"])}</a>' if ant else
            f'<a href="index.html">« {escape(s["titulo"])}</a>')
    if sig:
        nav += f'<a href="{sig["slug"]}.html">{escape(sig["titulo"])} »</a>'
    else:
        i = SECCIONES.index(s)
        if i + 1 < len(SECCIONES):
            ns = SECCIONES[i + 1]
            nav += f'<a href="../{ns["id"]}/index.html">{ns["num"]} · {escape(ns["titulo"])} »</a>'
    nav += '</nav>'

    contenido = ficha_practica(p) if p.get('practica') else p['html']
    hecho = (f'<p><button class="hecho" type="button" data-id="{did(s, p)}">{T["hecho"]}</button></p>'
             if p.get('practica') else '')
    cuerpo = (f'<div class="layout with-side">{lateral(s["id"], p["slug"])}<main id="contenido">'
              f'<p class="crumbs"><a href="../index.html">{T["inicio"]}</a> › <a href="index.html">{escape(s["titulo"])}</a></p>'
              f'<h1>{escape(p["titulo"])}</h1>{bloque_posits(p)}{ANIM.get(p["slug"], "")}{contenido}{hecho}{nav}</main></div>')
    return remapea(documento(f'{p["titulo"]} · {SITIO}', cuerpo, '../', s['id'], p.get('desc', s['desc']), f'{s["id"]}/{p["slug"]}.html'))


def indice_seccion(s):
    tarjetas = []
    for i, p in enumerate(s['paginas'], 1):
        num = f'<span class="card-n">{T["RETO"]} {p["n"]:02d}</span>' if p.get('practica') else ''
        tarjetas.append(f'<a class="card{" reto" if p.get("practica") else ""}" href="{p["slug"]}.html" data-id="{did(s, p)}">{num}'
                        f'<h3>{escape(p["titulo"])}</h3><p>{p.get("desc", "")}</p></a>')
    cuerpo = (f'<div class="layout with-side">{lateral(s["id"], None)}<main id="contenido">'
              f'<p class="crumbs"><a href="../index.html">{T["inicio"]}</a> › {escape(s["titulo"])}</p>'
              f'<p class="kicker"><span class="num">{s["num"]}</span></p><h1>{escape(s["titulo"])}</h1>'
              f'{s.get("intro", "")}<div class="cards">{"".join(tarjetas)}</div></main></div>')
    return remapea(documento(f'{s["titulo"]} · {SITIO}', cuerpo, '../', s['id'], s['desc'], f'{s["id"]}/index.html'))


def texto_busqueda(html_p, maximo=6000):
    """Texto plano del contenido de una página, para el buscador (sin dibujos, código ni menús)."""
    import html as H
    m = re.search(r'<main[^>]*>(.*?)</main>', html_p, re.S)
    s = m.group(1) if m else html_p
    s = re.sub(r'<(svg|script|style|nav|aside|h1)\b.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<(p|div) class="crumbs".*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<span class="posit-et">.*?</span>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    s = re.sub(r'\s+', ' ', H.unescape(s)).strip()
    return s[:maximo]


def escribir(ruta, texto):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)


ADMIN_USUARIO, ADMIN_CLAVE = 'admin', '1983'


def pagina_admin():
    """Área de administración: el contenido va cifrado y se descifra en el navegador con usuario y contraseña."""
    with tempfile.TemporaryDirectory() as d:
        ent, sal = os.path.join(d, 'a.html'), os.path.join(d, 'a.json')
        with open(ent, 'w', encoding='utf-8') as f:
            f.write(remapea(ADMIN.CONTENIDO))
        subprocess.run(['node', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cifra.mjs'),
                        ent, sal, f'{ADMIN_USUARIO}:{ADMIN_CLAVE}'], check=True)
        with open(sal, encoding='utf-8') as f:
            datos = f.read()
    cuerpo = f'''<div class="layout"><main id="contenido" class="admin">
<nav class="crumbs"><a href="../index.html">{T["inicio"]}</a> › {T["adm"]}</nav>
<h1>🔒 {T["adm_t"]}</h1>
<form id="adm-login" class="adm-login" autocomplete="off">
<p>{T["adm_p"]}</p>
<label>{T["usuario"]} <input name="u" required autocomplete="off"></label>
<label>{T["clave"]} <input name="c" type="password" required autocomplete="off"></label>
<button class="btn" type="submit">{T["entrar"]}</button>
<p class="adm-err" hidden>{T["adm_err"]}</p>
</form>
<div id="adm-contenido" hidden></div>
<p id="adm-salir" hidden><button class="btn2" type="button">{T["salir"]}</button></p>
<script type="application/json" id="adm-datos">{datos}</script>
<script src="../js/curso.js?v=1" defer></script>
</main></div>'''
    return documento(f'{T["adm"]} · {SITIO}', cuerpo, '../', ruta='admin/index.html')


def main():
    if os.path.isdir(SALIDA):
        shutil.rmtree(SALIDA)  # en español borra también docs/en: se regenera justo después
    shutil.copytree(ESTATICO, SALIDA)
    if LANG == 'en' and os.path.isdir(os.path.join(AQUI, 'en', 'estatico')):
        shutil.copytree(os.path.join(AQUI, 'en', 'estatico'), SALIDA, dirs_exist_ok=True)
    escribir(os.path.join(SALIDA, 'index.html'),
             documento(f'{SITIO} · {T["home_t"]}', portada_html(SECCIONES, N_RETOS), '', descripcion=T['home_d']))
    total = 0
    indice = []
    for s in SECCIONES:
        escribir(os.path.join(SALIDA, s['id'], 'index.html'), indice_seccion(s))
        indice.append({'t': s['titulo'], 'u': f'{s["id"]}/index.html', 's': '', 'd': s.get('desc', ''), 'x': ''})
        for i, p in enumerate(s['paginas']):
            html_p = pagina_interior(s, i, p)
            escribir(os.path.join(SALIDA, s['id'], p['slug'] + '.html'), html_p)
            indice.append({'t': p['titulo'], 'u': f'{s["id"]}/{p["slug"]}.html', 's': s['titulo'],
                           'd': p.get('desc', ''), 'x': texto_busqueda(html_p)})
            total += 1
    # índice del buscador: un archivo JS que se carga solo al abrir el buscador (funciona también sin servidor)
    import json
    escribir(os.path.join(SALIDA, 'js', 'indice-busqueda.js'),
             'window.INDICE_BUSQUEDA=' + json.dumps(indice, ensure_ascii=False, separators=(',', ':')) + ';\n')
    escribir(os.path.join(SALIDA, 'admin', 'index.html'), pagina_admin())
    escribir(os.path.join(SALIDA, '.nojekyll'), '')
    import mb_panel
    mb_panel.escribe(SALIDA)
    print(f'OK: {total} páginas + {len(SECCIONES)} índices + portada en {SALIDA}')


if __name__ == '__main__':
    main()
    if LANG == 'es' and os.path.isdir(os.path.join(AQUI, 'en')):
        subprocess.run([sys.executable, os.path.abspath(__file__), 'en'], check=True)
