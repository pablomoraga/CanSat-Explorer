(function () {
  'use strict';
  var EN = document.documentElement.lang === 'en';
  var TX = EN ? { hecho: '✓ Done', marcar: 'Mark as done', de: ' of ', copiado: 'Copied!', copiar: 'Copy', horas: ' hours', aprox: ' m (approx.)',
    dato: 'value ', pega: 'Paste your data and press “Draw”.', lectura: 'reading no.', max: 'maximum', min: 'minimum', dif: 'difference', lect: 'readings', dec: '.' }
    : { hecho: '✓ Hecho', marcar: 'Marcar como hecho', de: ' de ', copiado: '¡Copiado!', copiar: 'Copiar', horas: ' horas', aprox: ' m (aprox.)',
    dato: 'dato ', pega: 'Pega tus datos y pulsa «Dibujar».', lectura: 'lectura nº', max: 'máximo', min: 'mínimo', dif: 'diferencia', lect: 'lecturas', dec: ',' };
  var CLAVE = 'cansat-explorer-hechas';

  function leer() {
    try { return JSON.parse(localStorage.getItem(CLAVE)) || {}; } catch (e) { return {}; }
  }
  function guardar(o) {
    try { localStorage.setItem(CLAVE, JSON.stringify(o)); } catch (e) { /* sin almacenamiento */ }
  }

  // Menú móvil
  var btn = document.querySelector('.menu-btn');
  if (btn) {
    btn.addEventListener('click', function () {
      var nav = document.querySelector('.topnav');
      var side = document.querySelector('.side');
      nav && nav.classList.toggle('open');
      side && side.classList.toggle('open');
    });
  }

  // Prácticas hechas
  function pintar() {
    var h = leer();
    document.querySelectorAll('[data-id]').forEach(function (el) {
      if (el.classList.contains('hecho')) {
        var on = !!h[el.dataset.id];
        el.classList.toggle('on', on);
        el.textContent = on ? TX.hecho : TX.marcar;
      } else {
        el.classList.toggle('done', !!h[el.dataset.id]);
      }
    });
    var cont = document.querySelector('[data-progreso]');
    if (cont) {
      var total = +cont.dataset.progreso;
      var n = Object.keys(h).filter(function (k) { return h[k] && k.indexOf('p/') === 0; }).length;
      cont.textContent = cont.closest('.stats') ? String(n) : n + TX.de + total;
    }
  }
  document.querySelectorAll('.hecho').forEach(function (b) {
    b.addEventListener('click', function () {
      var h = leer();
      h[b.dataset.id] = !h[b.dataset.id];
      guardar(h);
      pintar();
    });
  });
  pintar();

  // Listas de comprobación (se recuerdan en el navegador)
  document.querySelectorAll('.lista-check[data-lista]').forEach(function (ul) {
    var k = 'cansat-explorer-lista-' + ul.dataset.lista;
    var est = {};
    try { est = JSON.parse(localStorage.getItem(k)) || {}; } catch (e) { /* nada */ }
    ul.querySelectorAll('li').forEach(function (li, i) {
      if (est[i]) li.classList.add('ok');
      li.addEventListener('click', function () {
        li.classList.toggle('ok');
        est[i] = li.classList.contains('ok');
        try { localStorage.setItem(k, JSON.stringify(est)); } catch (e) { /* nada */ }
      });
      li.style.cursor = 'pointer';
    });
  });

  // Pestañas MicroBlocks / MicroPython (se recuerda la elección)
  var TK = 'cansat-explorer-lenguaje';
  function elegir(t) {
    document.querySelectorAll('.tabs').forEach(function (tb) {
      tb.querySelectorAll('[role=tab]').forEach(function (b) { b.setAttribute('aria-selected', b.dataset.t === t ? 'true' : 'false'); });
      tb.querySelectorAll('.tab-panel').forEach(function (p) { p.classList.toggle('on', p.dataset.t === t); });
    });
  }
  document.querySelectorAll('.tab-bar [role=tab]').forEach(function (b) {
    b.addEventListener('click', function () { elegir(b.dataset.t); try { localStorage.setItem(TK, b.dataset.t); } catch (e) { /* nada */ } });
  });
  try { if (localStorage.getItem(TK) === 'py') elegir('py'); } catch (e) { /* nada */ }
  document.querySelectorAll('.copiar').forEach(function (b) {
    b.addEventListener('click', function () {
      var c = b.previousElementSibling.textContent;
      navigator.clipboard && navigator.clipboard.writeText(c).then(function () { b.textContent = TX.copiado; setTimeout(function () { b.textContent = TX.copiar; }, 1500); });
    });
  });

  // Calculadoras sencillas: <div class="calc" data-calc="velocidad">
  var CALCS = {
    velocidad: function (f) {
      var h = parseFloat(f.altura.value), t = parseFloat(f.tiempo.value);
      if (!(h > 0 && t > 0)) return '—';
      return (h / t).toFixed(1).replace('.', TX.dec) + ' m/s';
    },
    pila: function (f) {
      var mah = parseFloat(f.mah.value), ma = parseFloat(f.ma.value);
      if (!(mah > 0 && ma > 0)) return '—';
      var horas = mah / ma;
      return horas.toFixed(1).replace('.', TX.dec) + TX.horas;
    },
    altura: function (f) {
      var p0 = parseFloat(f.p0.value), p = parseFloat(f.p.value);
      if (!(p0 > 0 && p > 0)) return '—';
      return Math.round((p0 - p) * 8.3) + TX.aprox;
    }
  };
  document.querySelectorAll('.calc[data-calc]').forEach(function (c) {
    var fn = CALCS[c.dataset.calc];
    var out = c.querySelector('output');
    var campos = {};
    c.querySelectorAll('input').forEach(function (i) { campos[i.name] = i; });
    function act() { out.textContent = fn(campos); }
    c.querySelectorAll('input').forEach(function (i) { i.addEventListener('input', act); });
    act();
  });

  // Analizador de vuelo
  var an = document.querySelector('.analiza');
  if (an) {
    var ta = an.querySelector('textarea');
    var cv = an.querySelector('canvas');
    var sel = an.querySelector('select');
    var res = an.querySelector('.res');
    var datos = { cab: [], filas: [] };

    function parsear(txt) {
      var lineas = txt.split(/\r?\n/).map(function (l) { return l.trim(); }).filter(Boolean);
      if (!lineas.length) return { cab: [], filas: [] };
      var sep = lineas[0].indexOf(';') >= 0 ? ';' : ',';
      var primera = lineas[0].split(sep);
      var tieneCab = primera.some(function (x) { return isNaN(parseFloat(x)); });
      var cab = tieneCab ? primera.map(function (x) { return x.trim(); }) : primera.map(function (_, i) { return TX.dato + (i + 1); });
      var filas = (tieneCab ? lineas.slice(1) : lineas).map(function (l) {
        return l.split(sep).map(function (x) { return parseFloat(x.replace(',', '.')); });
      }).filter(function (f) { return f.length === cab.length && f.every(function (x) { return !isNaN(x); }); });
      return { cab: cab, filas: filas };
    }

    function dibujar() {
      var dpr = window.devicePixelRatio || 1;
      var W = cv.clientWidth, H = cv.clientHeight;
      cv.width = W * dpr; cv.height = H * dpr;
      var g = cv.getContext('2d');
      g.setTransform(dpr, 0, 0, dpr, 0, 0);
      g.clearRect(0, 0, W, H);
      var col = +sel.value;
      if (!datos.filas.length || isNaN(col)) {
        g.fillStyle = '#5a6478'; g.font = '14px system-ui';
        g.fillText(TX.pega, 20, 30);
        return;
      }
      var ys = datos.filas.map(function (f) { return f[col]; });
      var xs = datos.filas.map(function (f) { return f[0]; });
      var usarX = col !== 0;
      var minY = Math.min.apply(null, ys), maxY = Math.max.apply(null, ys);
      if (minY === maxY) { minY -= 1; maxY += 1; }
      var minX = usarX ? Math.min.apply(null, xs) : 0, maxX = usarX ? Math.max.apply(null, xs) : ys.length - 1;
      if (minX === maxX) maxX = minX + 1;
      var L = 56, R = 16, T = 16, B = 34;
      function px(x) { return L + (x - minX) / (maxX - minX) * (W - L - R); }
      function py(y) { return T + (1 - (y - minY) / (maxY - minY)) * (H - T - B); }
      g.strokeStyle = '#d3d9e4'; g.fillStyle = '#5a6478'; g.font = '11px ui-monospace,monospace'; g.lineWidth = 1;
      for (var i = 0; i <= 4; i++) {
        var yv = minY + (maxY - minY) * i / 4, yy = py(yv);
        g.beginPath(); g.moveTo(L, yy); g.lineTo(W - R, yy); g.stroke();
        g.fillText(fmt(maxY - minY > 20 ? Math.round(yv) : yv), 6, yy + 4);
      }
      g.fillText(usarX ? datos.cab[0] : TX.lectura, W - R - 90, H - 10);
      g.strokeStyle = '#ff5a36'; g.lineWidth = 2.2; g.beginPath();
      ys.forEach(function (y, k) {
        var x = usarX ? px(xs[k]) : px(k);
        if (k === 0) g.moveTo(x, py(y)); else g.lineTo(x, py(y));
      });
      g.stroke();
      var iMax = ys.indexOf(Math.max.apply(null, ys)), iMin = ys.indexOf(Math.min.apply(null, ys));
      res.innerHTML =
        '<div>' + TX.max + '<b>' + fmt(ys[iMax]) + '</b></div>' +
        '<div>' + TX.min + '<b>' + fmt(ys[iMin]) + '</b></div>' +
        '<div>' + TX.dif + '<b>' + fmt(ys[iMax] - ys[iMin]) + '</b></div>' +
        '<div>' + TX.lect + '<b>' + ys.length + '</b></div>';
    }
    function fmt(x) { return String(Math.round(x * 10) / 10).replace('.', ','); }

    function cargar() {
      datos = parsear(ta.value);
      sel.innerHTML = datos.cab.map(function (c, i) { return '<option value="' + i + '">' + c + '</option>'; }).join('');
      if (datos.cab.length > 1) sel.value = '1';
      dibujar();
    }
    an.querySelector('[data-accion=dibujar]').addEventListener('click', cargar);
    an.querySelector('[data-accion=ejemplo]').addEventListener('click', function () {
      ta.value = an.querySelector('script[type="text/plain"]').textContent.trim();
      cargar();
    });
    sel.addEventListener('change', dibujar);
    window.addEventListener('resize', dibujar);
    dibujar();
  }
})();

// Área de administración: descifra el contenido con usuario y contraseña (AES-GCM + PBKDF2)
(function () {
  var form = document.getElementById('adm-login');
  if (!form) return;
  var datos = JSON.parse(document.getElementById('adm-datos').textContent);
  var caja = document.getElementById('adm-contenido');
  var salir = document.getElementById('adm-salir');
  var SK = 'cansat-explorer-admin';
  function b(s) { return Uint8Array.from(atob(s), function (c) { return c.charCodeAt(0); }); }
  function abre(clave) {
    var enc = new TextEncoder();
    return crypto.subtle.importKey('raw', enc.encode(clave), 'PBKDF2', false, ['deriveKey']).then(function (k) {
      return crypto.subtle.deriveKey({ name: 'PBKDF2', salt: b(datos.s), iterations: datos.it, hash: 'SHA-256' }, k,
        { name: 'AES-GCM', length: 256 }, false, ['decrypt']);
    }).then(function (key) {
      return crypto.subtle.decrypt({ name: 'AES-GCM', iv: b(datos.iv) }, key, b(datos.ct));
    }).then(function (buf) {
      caja.innerHTML = new TextDecoder().decode(buf);
      caja.hidden = false; salir.hidden = false; form.hidden = true;
      try { sessionStorage.setItem(SK, clave); } catch (e) { /* nada */ }
      // listas de comprobación del contenido descifrado
      caja.querySelectorAll('.list-check').forEach(function (ul) {
        var key = 'cansat-explorer-lista-' + ul.dataset.lista, g = {};
        try { g = JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) { /* nada */ }
        ul.querySelectorAll('input').forEach(function (inp, i) {
          inp.checked = !!g[i];
          inp.addEventListener('change', function () { g[i] = inp.checked; localStorage.setItem(key, JSON.stringify(g)); });
        });
      });
    });
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = form.querySelector('.adm-err'); err.hidden = true;
    abre(form.u.value.trim() + ':' + form.c.value).catch(function () { err.hidden = false; });
  });
  salir.querySelector('button').addEventListener('click', function () {
    try { sessionStorage.removeItem(SK); } catch (e) { /* nada */ }
    caja.innerHTML = ''; caja.hidden = true; salir.hidden = true; form.hidden = false; form.reset();
  });
  var guardada = null;
  try { guardada = sessionStorage.getItem(SK); } catch (e) { /* nada */ }
  if (guardada) abre(guardada).catch(function () { /* nada */ });
})();
