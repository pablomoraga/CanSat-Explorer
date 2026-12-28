"""Ilustraciones animadas (SVG + CSS) con el mismo motor visual que la portada.

Respetan «reducir movimiento» del sistema (ver estilo.css).
"""
from idioma import t as tt
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'arte'))
import hero as H  # noqa: E402
import logo as L  # noqa: E402
import cansat_vuelo as CV  # noqa: E402

H.hero()  # prepara las definiciones compartidas
_DEFS = L.DEFS.replace('</defs>', '') + H.defs_extra() + '</defs>'
_FONDO = H.fondo(seed=11)


def _cansat(p, abre=False):
    return f'<defs>{CV.defs(p)}</defs>' + CV.cansat(p, abre=abre)


def _estacion(x, y, esc=1.0):
    return f'<g transform="translate({x} {y}) scale({esc})">{H.estacion().replace("translate(325 318)", "translate(0 0)")}</g>'


def _paquetes(path, etiquetas, dur=3.6):
    s = ['<g font-family="ui-monospace,monospace" font-size="11" font-weight="800">']
    for i, (txt, col) in enumerate(etiquetas):
        b = i * dur / len(etiquetas)
        w = 9 * len(txt) + 14
        s.append(f'<g opacity="0"><rect x="{-w / 2}" y="-11" width="{w}" height="22" rx="11" fill="#fff" stroke="{col}" stroke-width="2"/>'
                 f'<text text-anchor="middle" y="4" fill="{col}">{txt}</text>'
                 f'<animateMotion dur="{dur}s" begin="{b:.2f}s" repeatCount="indefinite" path="{path}"/>'
                 f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.12;.85;1" dur="{dur}s" begin="{b:.2f}s" repeatCount="indefinite"/></g>')
    s.append('</g>')
    return ''.join(s)


MISION = f'''<figure class="anim"><svg viewBox="0 0 560 330" role="img" aria-label="{tt('Animación de la misión: el cohete sube, suelta el CanSat, se abre el paracaídas, baja midiendo y envía los datos a la estación de tierra', 'Mission animation: the rocket climbs, releases the CanSat, the parachute opens and it comes down measuring and sending data to the ground station')}">
{_DEFS}<clipPath id="m-marco"><rect width="560" height="330" rx="16"/></clipPath>
<g clip-path="url(#m-marco)">
<g transform="translate(0 -110)">{_FONDO}</g>
<!-- estela de humo y cohete con desenfoque de movimiento -->
<g class="am-estela"><path d="M70 330C90 240 130 140 170 20" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" opacity=".55" filter="url(#f-humo)"/></g>
<g class="am-cohete"><g transform="scale(.55) rotate(18)">
<g opacity=".45" filter="url(#f-mov)" transform="rotate(-90) translate(30 0) rotate(90)">{L.cohete().replace('translate(128 150) rotate(38)', 'translate(0 0)')}</g>
{L.cohete().replace('translate(128 150) rotate(38)', 'translate(0 0)')}</g></g>
<!-- CanSat: copia desenfocada + CanSat nítido -->
<g class="am-baja"><g transform="translate(0 92) scale(.3)">
<g opacity=".3" filter="url(#h-mov)" transform="translate(0 -40)">{_cansat('mv', abre=True)}</g>
{_cansat('mv', abre=True)}</g>
<g class="am-onda" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round"><path d="M14 96q8 8 0 18"/><path d="M22 90q14 14 0 30" opacity=".6"/></g></g>
<g class="am-datos">{_paquetes("M230 190C300 180 380 200 420 240", [("T=18", "#d3732a"), ("A=312", "#1f63c6"), ("P=978", "#2f9e55")])}</g>
{_estacion(330, 214, .9)}
<g font-family="system-ui,sans-serif" font-size="16" font-weight="800" fill="#fff" stroke="#0b1a3a" stroke-width="4" paint-order="stroke">
<text class="am-f f1" x="20" y="32">{tt("1 · El cohete sube", "1 · The rocket climbs")}</text>
<text class="am-f f2" x="20" y="32">{tt("2 · Suelta el CanSat", "2 · It releases the CanSat")}</text>
<text class="am-f f3" x="20" y="32">{tt("3 · Se abre el paracaídas", "3 · The parachute opens")}</text>
<text class="am-f f4" x="20" y="32">{tt("4 · Mide y envía los datos", "4 · It measures and sends data")}</text>
<text class="am-f f5" x="20" y="32">{tt("5 · ¡Aterrizaje! Pitido para encontrarlo", "5 · Landing! A beep to find it")}</text>
</g></g>
</svg><figcaption>{tt("Una misión CanSat en 14 segundos.", "A CanSat mission in 14 seconds.")}</figcaption></figure>'''

WIFI = f'''<figure class="anim"><svg viewBox="0 0 560 300" role="img" aria-label="{tt('Animación: el CanSat envía mensajes por WiFi a la estación de tierra: una placa receptora con pantalla OLED conectada al portátil con MicroBlocks y un panel web', 'Animation: the CanSat sends WiFi messages to the ground station, a receiver board with an OLED display plugged into a laptop running MicroBlocks and a web panel')}">
{_DEFS}<clipPath id="w-marco"><rect width="560" height="300" rx="16"/></clipPath>
<g clip-path="url(#w-marco)">
<g transform="translate(0 -140)">{_FONDO}</g>
<g transform="translate(120 150) scale(.36)"><g opacity=".25" filter="url(#h-mov)" transform="translate(0 -30)">{_cansat('wv')}</g>{_cansat('wv')}</g>
<g transform="translate(140 118)" fill="none" stroke="#fff" stroke-width="2.5" stroke-linecap="round" class="am-onda2"><path d="M10 -6q10 10 0 22"/><path d="M20 -14q18 18 0 38" opacity=".6"/><path d="M30 -22q26 26 0 54" opacity=".35"/></g>
<path d="M160 110C260 70 360 110 400 190" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="3 7" opacity=".8"/>
{_paquetes("M160 110C260 70 360 110 400 190", [("T=18", "#d3732a"), ("A=312", "#1f63c6"), ("H=61", "#2f9e55")], 4.2)}
{_estacion(330, 190, .95)}
<g font-family="system-ui,sans-serif" font-size="13" font-weight="800" fill="#fff" stroke="#0b1a3a" stroke-width="4" paint-order="stroke">
<text x="120" y="290" text-anchor="middle">{tt("CanSat (emisor)", "CanSat (sender)")}</text>
<text x="20" y="28">{tt("Cada mensaje: una letra (qué medimos) = un número (cuánto)", "Each message: a letter (what we measure) = a number (how much)")}</text>
</g></g>
</svg><figcaption>{tt("Los mensajes viajan por WiFi del CanSat a la estación de tierra: la placa con OLED los muestra y el portátil los dibuja.", "Messages travel over WiFi from the CanSat to the ground station: the OLED board shows them and the laptop plots them.")}</figcaption></figure>'''

# página -> animación (va justo después del título y los pósits)
ANIM = {
    'que-es-un-cansat': MISION,
    'desafio-esero': MISION,
    'mensajes-wifi': WIFI,
    'telemetria': WIFI,
    'estacion-de-tierra': WIFI,
    'paracaidas': MISION,
}
