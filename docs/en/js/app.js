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
      document.dispatchEvent(new CustomEvent('adm-abierto', { detail: caja }));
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

// Móvil: los dibujos anchos mantienen un tamaño legible y se desplazan de lado
(function () {
  var en = document.documentElement.lang === 'en';
  document.querySelectorAll('main figure').forEach(function (f) {
    var s = f.querySelector(':scope > svg[viewBox]');
    if (!s || !s.viewBox || s.viewBox.baseVal.width < 560) return;
    if (s.closest('.an, .anim') || f.querySelector('.mb-png')) return;
    var w = document.createElement('div');
    w.className = 'fig-desliza';
    w.setAttribute('data-aviso', en ? '↔ Swipe to see the whole drawing' : '↔ Desliza para ver el dibujo entero');
    s.parentNode.insertBefore(w, s);
    w.appendChild(s);
  });
})();

// Buscador: se abre con la lupa o con la tecla «/»; busca sin tener en cuenta tildes ni mayúsculas
(function () {
  var btn = document.querySelector('.buscar-btn');
  if (!btn) return;
  var en = document.documentElement.lang === 'en';
  var L = en ? { ph: 'What are you looking for? (GPS, battery, parachute…)', nada: 'Nothing found. Try another word.', cerrar: 'Close', ayuda: 'Type at least 2 letters.', n: ' results', n1: ' result' }
             : { ph: '¿Qué buscas? (GPS, batería, paracaídas…)', nada: 'No hay resultados. Prueba con otra palabra.', cerrar: 'Cerrar', ayuda: 'Escribe al menos 2 letras.', n: ' resultados', n1: ' resultado' };
  var src = (document.querySelector('script[src*="js/app.js"]') || {}).src || '';
  var base = src.replace(/js\/app\.js.*$/, '');
  var caja, entrada, lista, estado, indice = null, cargando = false;

  function norm(s) { return (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase(); }
  function esc(s) { return s.replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function marca(txt, terms) {
    // resalta los términos en el texto original (comparando sin tildes)
    var n = norm(txt), out = '', i = 0;
    var re = new RegExp(terms.map(function (t) { return t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|'), 'g'), m;
    while ((m = re.exec(n))) { out += esc(txt.slice(i, m.index)) + '<mark>' + esc(txt.slice(m.index, m.index + m[0].length)) + '</mark>'; i = m.index + m[0].length; if (!m[0].length) re.lastIndex++; }
    return out + esc(txt.slice(i));
  }
  function fragmento(x, terms) {
    var n = norm(x), p = -1;
    terms.forEach(function (t) { var k = n.indexOf(t); if (k >= 0 && (p < 0 || k < p)) p = k; });
    if (p < 0) return '';
    var a = Math.max(0, p - 60), b = Math.min(x.length, p + 110);
    while (a > 0 && x[a] !== ' ') a--;
    return (a > 0 ? '… ' : '') + x.slice(a, b).trim() + (b < x.length ? ' …' : '');
  }
  function busca() {
    var q = norm(entrada.value).trim();
    var terms = q.split(/\s+/).filter(function (t) { return t.length > 1; });
    if (!terms.length) { lista.innerHTML = ''; estado.textContent = L.ayuda; return; }
    if (!indice) { estado.textContent = '…'; return; }
    var res = [];
    indice.forEach(function (p) {
      var t = norm(p.t), d = norm(p.d), x = norm(p.x), s = norm(p.s), pts = 0;
      for (var i = 0; i < terms.length; i++) {
        var w = terms[i], e = 0;
        if (t.indexOf(w) >= 0) e += 20 + (new RegExp('(^|\\W)' + w).test(t) ? 10 : 0);
        if (d.indexOf(w) >= 0) e += 6;
        if (s.indexOf(w) >= 0) e += 2;
        var c = x.split(w).length - 1; if (c) e += 3 + Math.min(c, 8);
        if (!e) return;      // todas las palabras tienen que aparecer
        pts += e;
      }
      res.push([pts, p]);
    });
    res.sort(function (a, b) { return b[0] - a[0]; });
    res = res.slice(0, 25);
    estado.textContent = res.length ? res.length + (res.length === 1 ? L.n1 : L.n) : L.nada;
    lista.innerHTML = res.map(function (r) {
      var p = r[1], f = fragmento(p.x, terms) || p.d;
      return '<li><a href="' + base + p.u + '"><span class="bs-sec">' + esc(p.s) + '</span><b>' + marca(p.t, terms) + '</b>'
        + (f ? '<span class="bs-txt">' + marca(f, terms) + '</span>' : '') + '</a></li>';
    }).join('');
  }
  function carga() {
    if (indice || cargando) return;
    cargando = true;
    var s = document.createElement('script');
    s.src = base + 'js/indice-busqueda.js?v=' + (src.split('v=')[1] || '');
    s.onload = function () { indice = window.INDICE_BUSQUEDA || []; busca(); };
    document.head.appendChild(s);
  }
  function abre() {
    if (!caja) {
      caja = document.createElement('div');
      caja.className = 'buscador';
      caja.setAttribute('role', 'dialog');
      caja.setAttribute('aria-modal', 'true');
      caja.setAttribute('aria-label', btn.getAttribute('aria-label'));
      caja.innerHTML = '<div class="bs-panel"><div class="bs-fila"><input type="search" autocomplete="off" enterkeyhint="search" aria-label="' + esc(btn.getAttribute('aria-label')) + '" placeholder="' + esc(L.ph) + '">'
        + '<button type="button" class="bs-cerrar" aria-label="' + L.cerrar + '">✕</button></div>'
        + '<p class="bs-estado" aria-live="polite"></p><ol class="bs-lista"></ol></div>';
      document.body.appendChild(caja);
      entrada = caja.querySelector('input'); lista = caja.querySelector('.bs-lista'); estado = caja.querySelector('.bs-estado');
      entrada.addEventListener('input', busca);
      entrada.addEventListener('keydown', function (e) {
        if (e.key === 'Enter') { var a = lista.querySelector('a'); if (a) location.href = a.href; }
        if (e.key === 'ArrowDown') { var a2 = lista.querySelector('a'); if (a2) { e.preventDefault(); a2.focus(); } }
      });
      lista.addEventListener('keydown', function (e) {
        var li = e.target.closest('li'); if (!li) return;
        if (e.key === 'ArrowDown' && li.nextElementSibling) { e.preventDefault(); li.nextElementSibling.querySelector('a').focus(); }
        if (e.key === 'ArrowUp') { e.preventDefault(); (li.previousElementSibling ? li.previousElementSibling.querySelector('a') : entrada).focus(); }
      });
      caja.querySelector('.bs-cerrar').addEventListener('click', cierra);
      caja.addEventListener('click', function (e) { if (e.target === caja) cierra(); });
    }
    caja.hidden = false;
    document.documentElement.classList.add('bs-abierto');
    carga();
    entrada.focus(); entrada.select();
    busca();
  }
  function cierra() { if (caja) caja.hidden = true; document.documentElement.classList.remove('bs-abierto'); btn.focus(); }
  btn.addEventListener('click', abre);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && caja && !caja.hidden) cierra();
    if (e.key === '/' && !/input|textarea|select/i.test((document.activeElement || {}).tagName || '') && !document.activeElement.isContentEditable) { e.preventDefault(); abre(); }
  });
})();
