/* Curso de 6 horas del área de administración: modo presentación con cronómetro, impresión del guion,
   balance de masas, tamaño del paracaídas, patrón de gajos a tamaño real y calculadora de materiales.
   Se activa cuando se descifra el contenido (evento «adm-abierto»). */
(function () {
  'use strict';
  var fmt = function (x, d) { return (isNaN(x) ? '–' : x.toFixed(d === undefined ? 1 : d)).replace('.', ','); };
  var num = function (raiz, n) { var e = raiz.querySelector('[name=' + n + ']'); return e ? parseFloat(String(e.value).replace(',', '.')) : NaN; };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function descarga(nombre, contenido, tipo) {
    var a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([contenido], { type: tipo }));
    a.download = nombre; document.body.appendChild(a); a.click(); a.remove();
  }

  function inicia(caja) {
    var datosEl = caja.querySelector('#cur-datos');
    if (!datosEl || caja.dataset.curso) return;
    caja.dataset.curso = '1';
    var SES = JSON.parse(datosEl.textContent);

    // ---------------------------------------------------------- navegación por las sesiones
    caja.querySelectorAll('.cur-ir').forEach(function (a) {
      a.addEventListener('click', function (e) {
        e.preventDefault();
        var d = caja.querySelectorAll('.cur-ses')[+a.dataset.ses - 1];
        d.open = true; d.scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });

    // ---------------------------------------------------------- modo presentación
    caja.querySelectorAll('.cur-presenta').forEach(function (b) {
      b.addEventListener('click', function () { presenta(SES[+b.dataset.ses - 1]); });
    });
    caja.querySelectorAll('.cur-imprime').forEach(function (b) {
      b.addEventListener('click', function () { imprimeGuion(caja.querySelectorAll('.cur-ses')[+b.dataset.ses - 1]); });
    });

    // ---------------------------------------------------------- balance de masas
    var cm = caja.querySelector('#cur-masa');
    function masas() {
      var t = 0;
      cm.querySelectorAll('input').forEach(function (i) { t += parseFloat(i.value) || 0; });
      var est = t < 300 ? ['corto', 'Le faltan ' + Math.round(300 - t) + ' g: añadid lastre abajo (arandelas, plastilina) para que baje derecho.']
        : t <= 350 ? ['ok', '¡Dentro del objetivo de 300 a 350 g!']
          : ['pasa', 'Sobran ' + Math.round(t - 350) + ' g: más agujeros en la lata, menos relleno al imprimir o una batería más ligera.'];
      cm.querySelector('.cur-res').innerHTML = '<b class="cur-' + est[0] + '">Masa total: ' + Math.round(t) + ' g</b> · ' + est[1] +
        '<span class="cur-barra"><i style="width:' + Math.min(100, t / 4) + '%"></i><em style="left:75%"></em><em style="left:87.5%"></em></span>';
    }
    cm.addEventListener('input', masas); masas();

    // ---------------------------------------------------------- tamaño del paracaídas
    var cp = caja.querySelector('#cur-para'), diam = 60;
    function para() {
      var m = num(cp, 'masa') / 1000, v = num(cp, 'vel'), cd = num(cp, 'cd');
      var A = 2 * m * 9.81 / (1.22 * cd * v * v), D = Math.sqrt(4 * A / Math.PI) * 100;
      diam = Math.round(D);
      cp.querySelector('.cur-res').innerHTML = 'Superficie que frena: <b>' + fmt(A * 10000, 0) + ' cm²</b> · diámetro de la cúpula abierta: <b>' + fmt(D, 0) + ' cm</b>' +
        ' · tardaría <b>' + fmt(10 / v, 1) + ' s</b> en bajar 10 m.';
    }
    cp.addEventListener('input', para); para();
    caja.querySelector('#cur-usar').addEventListener('click', function () {
      var g = caja.querySelector('#cur-gajos');
      g.querySelector('[name=d]').value = diam; caja.querySelector('#cur-mat [name=d]').value = diam;
      gajos(); mat(); g.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });

    // ---------------------------------------------------------- patrón de gajos
    var cg = caja.querySelector('#cur-gajos'), PAT = null;
    // contorno del gajo en mm: x = ancho a cada lado del eje, y = distancia por el eje desde el agujero central
    function patron() {
      var D = num(cg, 'd') * 10, N = +cg.querySelector('[name=n]').value, h = num(cg, 'h') * 10, mg = num(cg, 'm') * 10, forma = cg.querySelector('[name=f]').value;
      var R = D / 2, pts = [], L, s0, ancho;
      if (forma === 'semi') {
        // cúpula semiesférica: el meridiano mide π·R/2; el ancho del gajo a una distancia s del polo es (2πR/N)·sen(s/R)
        L = Math.PI * R / 2; s0 = R * Math.asin(Math.min(1, h / 2 / R));
        ancho = function (s) { return 2 * Math.PI * R / N * Math.sin(s / R); };
      } else {
        // paracaídas plano: triángulos con vértice en el centro
        L = R; s0 = h / 2;
        ancho = function (s) { return 2 * s * Math.tan(Math.PI / N); };
      }
      for (var k = 0; k <= 60; k++) { var s = s0 + (L - s0) * k / 60; pts.push([ancho(s) / 2, s - s0]); }
      return { D: D, N: N, h: h, mg: mg, L: L - s0, pts: pts, maxW: ancho(L), forma: forma, ancho: ancho, s0: s0, area: N * area(pts) };
    }
    function area(pts) { var a = 0; for (var i = 1; i < pts.length; i++) a += (pts[i][0] + pts[i - 1][0]) * (pts[i][1] - pts[i - 1][1]); return a; }
    // contorno cerrado (costura) y desplazado hacia fuera con el margen
    function contorno(P, off) {
      var der = P.pts.map(function (p, i) {
        var a = P.pts[Math.max(0, i - 1)], b = P.pts[Math.min(P.pts.length - 1, i + 1)];
        var tx = b[0] - a[0], ty = b[1] - a[1], l = Math.hypot(tx, ty) || 1;
        return [p[0] + off * ty / l, p[1] - off * tx / l];
      });
      der[0][1] = -off; der[der.length - 1][1] = P.L + off;
      var izq = der.slice().reverse().map(function (p) { return [-p[0], p[1]]; });
      return der.concat(izq);
    }
    function camino(c, dx, dy) { return 'M' + c.map(function (p) { return (p[0] + dx).toFixed(1) + ' ' + (p[1] + dy).toFixed(1); }).join('L') + 'Z'; }
    function svgPatron(P, real) {
      var ext = contorno(P, P.mg), cos = contorno(P, 0), W = P.maxW + 2 * P.mg + 20, H = P.L + 2 * P.mg + 20, cx = W / 2, cy = P.mg + 10;
      var s = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + W.toFixed(1) + ' ' + H.toFixed(1) + '"' +
        (real ? ' width="' + W.toFixed(1) + 'mm" height="' + H.toFixed(1) + 'mm"' : '') + '>' +
        '<path d="' + camino(ext, cx, cy) + '" fill="#fde7ef" stroke="#d81b60" stroke-width="' + (real ? 0.5 : 1.2) + '"/>' +
        '<path d="' + camino(cos, cx, cy) + '" fill="none" stroke="#141d33" stroke-width="' + (real ? 0.4 : 1) + '" stroke-dasharray="4 3"/>' +
        '<path d="M' + cx + ' ' + cy + 'V' + (cy + P.L) + '" stroke="#999" stroke-width="0.4" stroke-dasharray="1 2"/>' +
        '<text x="' + cx + '" y="' + (cy + P.L * 0.55) + '" font-family="sans-serif" font-size="' + Math.max(6, P.maxW / 14).toFixed(1) + '" text-anchor="middle" fill="#141d33">Gajo · cortar ' + P.N + '</text>' +
        '<text x="' + cx + '" y="' + (cy + 8) + '" font-family="sans-serif" font-size="5" text-anchor="middle" fill="#666">centro</text>' +
        '<text x="' + cx + '" y="' + (cy + P.L - 3) + '" font-family="sans-serif" font-size="5" text-anchor="middle" fill="#666">borde</text></svg>';
      return { svg: s, W: W, H: H };
    }
    function gajos() {
      var P = PAT = patron();
      if (!(P.D > 0) || P.L <= 0) return;
      cg.querySelector('.cur-svg').innerHTML = svgPatron(P, false).svg;
      var filas = '', paso = P.L > 400 ? 50 : 25;
      for (var y = 0; y <= P.L + 0.1; y += paso) filas += '<tr><td>' + fmt(y / 10, 1) + '</td><td>' + fmt(P.ancho(P.s0 + y) / 10, 1) + '</td></tr>';
      if (P.L % paso > 1) filas += '<tr><td>' + fmt(P.L / 10, 1) + '</td><td>' + fmt(P.maxW / 10, 1) + '</td></tr>';
      cg.querySelector('.cur-medidas').innerHTML =
        '<p><b>Largo del gajo:</b> ' + fmt(P.L / 10) + ' cm · <b>ancho máximo:</b> ' + fmt(P.maxW / 10) + ' cm (sin margen)</p>' +
        '<p><b>Tela:</b> ' + fmt(P.area / 1e6 * 1.35, 2) + ' m² por paracaídas (con margen y recortes) · <b>Cordones:</b> ' + P.N + ' de ' + fmt(P.D / 10 * 1.2, 0) + ' cm</p>' +
        '<table class="cur-anchos"><tr><th>Desde el centro (cm)</th><th>Ancho (cm)</th></tr>' + filas + '</table>' +
        '<p class="hint">Sin impresora: dibuja el eje en la tela y marca estos anchos (la mitad a cada lado). Después suma el margen.</p>';
    }
    cg.addEventListener('input', gajos); cg.addEventListener('change', gajos); gajos();
    caja.querySelector('#cur-svgdl').addEventListener('click', function () {
      descarga('gajo-' + Math.round(PAT.D / 10) + 'cm-' + PAT.N + 'gajos.svg', svgPatron(PAT, true).svg, 'image/svg+xml');
    });
    // impresión a tamaño real en varias hojas A4 (190 × 277 mm útiles), con regla y marcas para pegar
    caja.querySelector('#cur-a4').addEventListener('click', function () {
      var r = svgPatron(PAT, true), PW = 190, PH = 270, solape = 10;
      var cols = Math.ceil((r.W - solape) / (PW - solape)), filas = Math.ceil((r.H - solape) / (PH - solape)), hojas = '';
      var interior = r.svg.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '');
      for (var f = 0; f < filas; f++) for (var c = 0; c < cols; c++) {
        var x = c * (PW - solape), y = f * (PH - solape);
        hojas += '<section class="hoja"><svg xmlns="http://www.w3.org/2000/svg" width="' + PW + 'mm" height="' + PH + 'mm" viewBox="' + x + ' ' + y + ' ' + PW + ' ' + PH + '">' + interior +
          '<rect x="' + x + '" y="' + y + '" width="' + PW + '" height="' + PH + '" fill="none" stroke="#bbb" stroke-width=".3"/>' +
          (c ? '<rect x="' + x + '" y="' + y + '" width="' + solape + '" height="' + PH + '" fill="#000" opacity=".06"/>' : '') +
          (f ? '<rect x="' + x + '" y="' + y + '" width="' + PW + '" height="' + solape + '" fill="#000" opacity=".06"/>' : '') +
          '</svg><p>Hoja ' + (f + 1) + '-' + (c + 1) + ' de ' + filas + '×' + cols + ' · la zona gris se solapa con la hoja anterior · ' +
          '<span class="regla"></span> 5 cm</p></section>';
      }
      var w = window.open('', '_blank');
      if (!w) { alert('El navegador ha bloqueado la ventana. Permite las ventanas emergentes para esta página.'); return; }
      w.document.write('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Patrón de gajos</title><style>' +
        '@page{size:A4;margin:10mm}body{margin:0;font:11px sans-serif}.hoja{page-break-after:always;break-after:page}' +
        '.hoja svg{display:block}.hoja p{margin:2mm 0 0}.regla{display:inline-block;width:50mm;height:3mm;border:1px solid #000;border-top:0;vertical-align:middle}' +
        '</style></head><body>' + hojas + '<script>setTimeout(function(){print()},300)<\/script></body></html>');
      w.document.close();
    });

    // ---------------------------------------------------------- calculadora de materiales
    var cmat = caja.querySelector('#cur-mat'), LISTA = [];
    function mat() {
      var p = Math.max(1, num(cmat, 'p') || 1), eq = +cmat.querySelector('[name=eq]').value, e = Math.ceil(p / eq);
      var est = Math.max(1, Math.ceil(e / Math.max(1, num(cmat, 'est') || 4))), D = (num(cmat, 'd') || 60) / 100, N = num(cmat, 'n') || 8;
      var tela = e * Math.PI * D * D / 2 * 1.35 + 0.5;        // cúpula semiesférica ≈ 2πR² = πD²/2, más recortes y pruebas
      LISTA = [
        ['Sesión 1', 'Placa micro:STEAMakers', e + est + 2, 'una por equipo, una por estación de tierra y 2 de reserva'],
        ['Sesión 1', 'Keyestudio Sensor Shield V2', e + 1, 'una por equipo y 1 de reserva'],
        ['Sesión 1', 'Sensor DHT22', e + 1, ''],
        ['Sesión 1', 'Sensor BMP280 (I2C)', e + 1, ''],
        ['Sesión 1', 'Cables dupont hembra-hembra', (e + 1) * 7, '3 para el DHT22 y 4 para el BMP280'],
        ['Sesión 1', 'Cable USB de datos', e + est, 'que no sea solo de carga'],
        ['Sesión 1', 'Batería o powerbank pequeña', e, 'con botón de encendido'],
        ['Sesión 1', 'Pantalla OLED 0,96" I2C', est, 'para las estaciones de tierra'],
        ['Sesión 2', 'Lata impresa (modelos de Pablo Moraga)', e, 'unos ' + Math.round(e * 55) + ' g de PLA'],
        ['Sesión 2', 'Filamento PLA', Math.ceil(e * 55 * 2.2 / 1000 * 10) / 10 + ' kg', 'latas preimpresas y diseños propios'],
        ['Sesión 2', 'Calibre', Math.ceil(e / 2), 'uno por cada 2 equipos'],
        ['Sesión 2', 'Báscula de cocina (1 g)', Math.ceil(e / 4), ''],
        ['Sesión 2', 'Goma EVA, velcro y bridas', '1 lote', ''],
        ['Sesión 3', 'Tela ripstop de nailon (30-40 g/m²)', fmt(tela, 1) + ' m²', 'incluye recortes y pruebas'],
        ['Sesión 3', 'Cordón fino de nailon (1-2 mm)', Math.ceil(e * N * D * 1.2 * 1.15 + 5) + ' m', N + ' cordones por paracaídas'],
        ['Sesión 3', 'Hilo de poliéster', Math.ceil(e / 4) + ' bobinas', ''],
        ['Sesión 3', 'Emerillón con anilla', e + 2, ''],
        ['Sesión 3', 'Cinta de refuerzo (tipo americana o de tela)', '1 rollo', ''],
        ['Sesión 3', 'Tijeras de tela', Math.ceil(e / 2), ''],
        ['Sesión 3', 'Máquina de coser o agujas y dedales', Math.ceil(e / 3) + ' máquinas o ' + e + ' kits', ''],
        ['Sesión 3', 'Alfileres o pinzas y rotuladores', e + ' lotes', ''],
        ['Sesión 3', 'Cronómetros', Math.ceil(e / 2), 'o el móvil']
      ];
      var ses = '';
      cmat.querySelector('.cur-mat-tabla').innerHTML = '<p><b>' + e + ' equipos</b> y <b>' + est + ' estación' + (est > 1 ? 'es' : '') + ' de tierra</b>.</p>' +
        '<div class="tabla"><table><tr><th>Sesión</th><th>Material</th><th>Cantidad</th><th>Notas</th></tr>' +
        LISTA.map(function (l) {
          var c = l[0] !== ses ? l[0] : ''; ses = l[0];
          return '<tr><td>' + c + '</td><td>' + esc(l[1]) + '</td><td><b>' + l[2] + '</b></td><td>' + esc(l[3]) + '</td></tr>';
        }).join('') + '</table></div>';
    }
    cmat.addEventListener('input', mat); mat();
    caja.querySelector('#cur-mat-csv').addEventListener('click', function () {
      descarga('material-curso-cansat.csv', '\ufeffsesión;material;cantidad;notas\n' +
        LISTA.map(function (l) { return l.map(function (x) { return '"' + String(x).replace(/"/g, '""') + '"'; }).join(';'); }).join('\n'), 'text/csv');
    });
  }

  // ------------------------------------------------------------ presentación a pantalla completa
  function presenta(S) {
    var dias = [{ tipo: 'portada' }].concat(S.tramos.map(function (t) { return { tipo: 'tramo', t: t }; }));
    var i = 0, fin = 0, tic = null, pausado = true, resto = 0;
    var ov = document.createElement('div');
    ov.className = 'cur-pres'; ov.style.setProperty('--c', S.color); ov.tabIndex = -1;
    document.body.appendChild(ov);
    if (ov.requestFullscreen) ov.requestFullscreen().catch(function () { });
    function reloj() {
      var s = pausado ? resto : Math.max(0, Math.round((fin - Date.now()) / 1000));
      var e = ov.querySelector('.cur-reloj');
      if (!e) return;
      e.textContent = Math.floor(s / 60) + ':' + ('0' + s % 60).slice(-2);
      e.classList.toggle('poco', s <= 60 && s > 0); e.classList.toggle('cero', s === 0);
    }
    function pinta() {
      var d = dias[i], h;
      if (d.tipo === 'portada') {
        h = '<div class="cur-p-portada"><span class="cur-p-ico">' + S.icono + '</span><small>Sesión ' + S.n + ' · 120 minutos</small><h1>' + esc(S.titulo) + '</h1><p>' + esc(S.objetivo) + '</p>' +
          '<ol class="cur-p-orden">' + S.tramos.map(function (t) { return '<li><span>' + t.ini + '’</span>' + esc(t.titulo) + '</li>'; }).join('') + '</ol></div>';
        resto = 0;
      } else {
        var t = d.t, sig = dias[i + 1];
        resto = (t.fin - t.ini) * 60;
        h = '<div class="cur-p-tramo"><div class="cur-p-cab"><span>Minuto ' + t.ini + '–' + t.fin + '</span><span class="cur-reloj"></span></div>' +
          '<h1>' + esc(t.titulo) + '</h1>' + (t.idea ? '<p class="cur-p-idea">' + esc(t.idea) + '</p>' : '') +
          '<div class="cur-p-dos"><div><h3>Hacemos</h3><p>' + t.participantes + '</p></div><div class="cur-p-form"><h3>Notas del formador</h3><p>' + t.formador + '</p></div></div>' +
          (sig ? '<p class="cur-p-sig">Después: ' + esc(sig.t.titulo) + '</p>' : '<p class="cur-p-sig">Fin de la sesión</p>') + '</div>';
      }
      pausado = true; clearInterval(tic);
      ov.innerHTML = h + '<div class="cur-p-pie"><button data-a="ant" aria-label="Anterior">◀</button><span>' + (i + 1) + ' / ' + dias.length + '</span>' +
        '<button data-a="sig" aria-label="Siguiente">▶</button>' + (d.tipo === 'tramo' ? '<button data-a="reloj">⏱ Empezar</button>' : '') +
        '<button data-a="notas">Notas</button><button data-a="salir">✕ Salir</button></div>' +
        '<div class="cur-p-prog"><i style="width:' + (100 * i / (dias.length - 1)) + '%"></i></div>';
      reloj(); ov.focus();
    }
    function acc(a) {
      if (a === 'sig' && i < dias.length - 1) { i++; pinta(); }
      else if (a === 'ant' && i > 0) { i--; pinta(); }
      else if (a === 'salir') { clearInterval(tic); if (document.fullscreenElement) document.exitFullscreen().catch(function () { }); ov.remove(); document.removeEventListener('keydown', tecla); }
      else if (a === 'notas') ov.classList.toggle('sin-notas');
      else if (a === 'reloj') {
        var b = ov.querySelector('[data-a=reloj]');
        if (pausado) { fin = Date.now() + resto * 1000; pausado = false; tic = setInterval(reloj, 250); b.textContent = '⏸ Pausa'; }
        else { resto = Math.max(0, Math.round((fin - Date.now()) / 1000)); pausado = true; clearInterval(tic); b.textContent = '⏱ Seguir'; }
        reloj();
      }
    }
    function tecla(e) {
      if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') { e.preventDefault(); acc('sig'); }
      else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); acc('ant'); }
      else if (e.key === 'Escape') acc('salir');
      else if (e.key === 't' || e.key === 'T') acc('reloj');
      else if (e.key === 'n' || e.key === 'N') acc('notas');
    }
    ov.addEventListener('click', function (e) { var b = e.target.closest('button[data-a]'); if (b) acc(b.dataset.a); });
    document.addEventListener('keydown', tecla);
    pinta();
  }

  function imprimeGuion(det) {
    var w = window.open('', '_blank');
    if (!w) return;
    var css = Array.prototype.map.call(document.querySelectorAll('link[rel=stylesheet]'), function (l) { return '<link rel="stylesheet" href="' + l.href + '">'; }).join('');
    var c = det.cloneNode(true); c.open = true;
    c.querySelectorAll('.cur-acc').forEach(function (x) { x.remove(); });
    w.document.write('<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Guion</title>' + css +
      '<style>body{background:#fff;padding:12mm;font-size:12px}summary{list-style:none;font-size:18px}@page{size:A4 landscape;margin:10mm}</style></head><body>' +
      c.outerHTML + '<script>setTimeout(function(){print()},500)<\/script></body></html>');
    w.document.close();
  }

  document.addEventListener('adm-abierto', function (e) { inicia(e.detail); });
  var ya = document.getElementById('adm-contenido');
  if (ya && !ya.hidden) inicia(ya);
})();
