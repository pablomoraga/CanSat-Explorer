/* Simuladores de los primeros retos de CanSat Explorer.
   Una placa micro:STEAMakers dibujada: pantalla de 5×5 luces, botones A y B, zumbador,
   sensores con controles deslizantes y una gráfica como la de MicroBlocks.
   Cada reto ejecuta el mismo programa que su solución; los valores de los bloques se pueden cambiar. */
(function () {
  'use strict';
  var EN = document.documentElement.lang === 'en';
  var L = function (es, en) { return EN ? en : es; };

  // ------------------------------------------------------------ letras de 5 filas (diseño propio)
  var F = {
    'A': ['.##.', '#..#', '####', '#..#', '#..#'], 'B': ['###.', '#..#', '###.', '#..#', '###.'],
    'C': ['.###', '#...', '#...', '#...', '.###'], 'D': ['###.', '#..#', '#..#', '#..#', '###.'],
    'E': ['####', '#...', '###.', '#...', '####'], 'F': ['####', '#...', '###.', '#...', '#...'],
    'G': ['.###', '#...', '#.##', '#..#', '.###'], 'H': ['#..#', '#..#', '####', '#..#', '#..#'],
    'I': ['###', '.#.', '.#.', '.#.', '###'], 'J': ['..##', '...#', '...#', '#..#', '.##.'],
    'K': ['#..#', '#.#.', '##..', '#.#.', '#..#'], 'L': ['#...', '#...', '#...', '#...', '####'],
    'M': ['#...#', '##.##', '#.#.#', '#...#', '#...#'], 'N': ['#...#', '##..#', '#.#.#', '#..##', '#...#'],
    'O': ['.##.', '#..#', '#..#', '#..#', '.##.'], 'P': ['###.', '#..#', '###.', '#...', '#...'],
    'Q': ['.##.', '#..#', '#..#', '#.#.', '.#.#'], 'R': ['###.', '#..#', '###.', '#.#.', '#..#'],
    'S': ['.###', '#...', '.##.', '...#', '###.'], 'T': ['#####', '..#..', '..#..', '..#..', '..#..'],
    'U': ['#..#', '#..#', '#..#', '#..#', '.##.'], 'V': ['#...#', '#...#', '#...#', '.#.#.', '..#..'],
    'W': ['#...#', '#...#', '#.#.#', '##.##', '#...#'], 'X': ['#...#', '.#.#.', '..#..', '.#.#.', '#...#'],
    'Y': ['#...#', '.#.#.', '..#..', '..#..', '..#..'], 'Z': ['####', '...#', '.##.', '#...', '####'],
    'Ñ': ['####', '....', '##.#', '#.##', '#..#'],
    '0': ['.##.', '#.##', '##.#', '#..#', '.##.'], '1': ['.#.', '##.', '.#.', '.#.', '###'],
    '2': ['###.', '...#', '.##.', '#...', '####'], '3': ['###.', '...#', '.##.', '...#', '###.'],
    '4': ['#..#', '#..#', '####', '...#', '...#'], '5': ['####', '#...', '###.', '...#', '###.'],
    '6': ['.##.', '#...', '###.', '#..#', '.##.'], '7': ['####', '...#', '..#.', '.#..', '.#..'],
    '8': ['.##.', '#..#', '.##.', '#..#', '.##.'], '9': ['.##.', '#..#', '.###', '...#', '.##.'],
    ' ': ['..', '..', '..', '..', '..'], '-': ['...', '...', '###', '...', '...'], '.': ['.', '.', '.', '.', '#'],
    ',': ['..', '..', '..', '.#', '#.'], ':': ['.', '#', '.', '#', '.'], '!': ['#', '#', '#', '.', '#'],
    '?': ['###.', '...#', '.##.', '....', '.#..'], '%': ['#..#', '..#.', '.#..', '#...', '#..#'],
    'º': ['###', '#.#', '###', '...', '...'], '+': ['...', '.#.', '###', '.#.', '...'], '/': ['...#', '..#.', '.#..', '#...', '....']
  };
  function glifo(ch) {
    ch = ch.toUpperCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
    if (ch === 'N\u0303') ch = 'Ñ';
    return F[ch] || F['?'];
  }
  // columnas de un texto, con una columna vacía entre letras
  function columnas(txt) {
    var cols = [];
    String(txt).split('').forEach(function (ch) {
      var g = glifo(ch), w = g[0].length;
      for (var c = 0; c < w; c++) cols.push(g.map(function (fila) { return fila[c] === '#'; }));
      cols.push([false, false, false, false, false]);
    });
    return cols;
  }

  // ------------------------------------------------------------ sonido
  var ctx = null;
  var NOTAS = { c: 0, d: 2, e: 4, f: 5, g: 7, a: 9, b: 11 };
  function tono(nota, octava, ms, raiz) {
    var z = raiz.querySelector('.sim-zumb');
    if (z) { z.setAttribute('opacity', '1'); setTimeout(function () { z.setAttribute('opacity', '0'); }, ms); }
    if (!raiz.querySelector('.sim-sonido') || !raiz.querySelector('.sim-sonido').checked) return;
    try {
      ctx = ctx || new (window.AudioContext || window.webkitAudioContext)();
      var semis = NOTAS[nota] + 12 * (octava + 4) - 57;   // la4 = 440 Hz
      var o = ctx.createOscillator(), gn = ctx.createGain();
      o.type = 'square'; o.frequency.value = 440 * Math.pow(2, semis / 12);
      gn.gain.value = 0.06; o.connect(gn); gn.connect(ctx.destination);
      o.start(); o.stop(ctx.currentTime + ms / 1000);
    } catch (e) { /* sin sonido */ }
  }

  // ------------------------------------------------------------ gráfica como la de MicroBlocks
  function Grafica(cv) {
    this.cv = cv; this.datos = []; this.max = 140;
  }
  Grafica.prototype.add = function (vals) { this.datos.push(vals); if (this.datos.length > this.max) this.datos.shift(); this.dibuja(); };
  Grafica.prototype.borra = function () { this.datos = []; this.dibuja(); };
  Grafica.prototype.dibuja = function () {
    var cv = this.cv, dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    var g = cv.getContext('2d'); g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.fillStyle = '#fff'; g.fillRect(0, 0, W, H);
    var lo = +cv.dataset.min, hi = +cv.dataset.max, m = 34;
    var Y = function (v) { return 8 + (1 - (v - lo) / (hi - lo)) * (H - 16); };
    g.strokeStyle = '#e6e6e6'; g.lineWidth = 1; g.fillStyle = '#888'; g.font = '10px ui-monospace,monospace'; g.textAlign = 'right';
    for (var k = 0; k <= 4; k++) { var v = lo + (hi - lo) * k / 4, y = Y(v); g.beginPath(); g.moveTo(m, y); g.lineTo(W, y); g.stroke(); g.fillText(Math.round(v), m - 4, y + 3); }
    var cols = ['#1f77d0', '#e8483a', '#2f9e55'], dx = (W - m) / this.max, d = this.datos;
    if (!d.length) return;
    for (var s = 0; s < d[0].length; s++) {
      g.strokeStyle = cols[s]; g.lineWidth = 2; g.beginPath();
      d.forEach(function (p, i) { var x = m + i * dx, y = Y(Math.max(lo, Math.min(hi, p[s]))); if (i) g.lineTo(x, y); else g.moveTo(x, y); });
      g.stroke();
    }
  };

  // ------------------------------------------------------------ una placa simulada
  function Sim(raiz) {
    var self = this;
    this.raiz = raiz;
    this.leds = Array.prototype.slice.call(raiz.querySelectorAll('.sim-led'));
    this.vivo = 0;
    this.botones = {};
    var cv = raiz.querySelector('canvas.sim-graf');
    this.graf = cv ? new Grafica(cv) : null;
    if (this.graf) this.graf.dibuja();
    raiz.querySelectorAll('.sim-btn').forEach(function (b) {
      var pulsa = function (e) { e.preventDefault(); b.classList.add('on'); self.evento(b.dataset.b); setTimeout(function () { b.classList.remove('on'); }, 160); };
      b.addEventListener('click', pulsa);
      b.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') pulsa(e); });
    });
    raiz.addEventListener('keydown', function (e) {
      var k = e.key.toUpperCase();
      if ((k === 'A' || k === 'B') && e.target.tagName !== 'INPUT') { var b = raiz.querySelector('.sim-btn[data-b=' + k + ']'); if (b) b.dispatchEvent(new Event('click')); }
    });
  }
  Sim.prototype.val = function (n) { var e = this.raiz.querySelector('[name=' + n + ']'); return e ? e.value : ''; };
  Sim.prototype.num = function (n) { return parseFloat(String(this.val(n)).replace(',', '.')) || 0; };
  Sim.prototype.pinta = function (m) {   // m: array de 25 booleanos
    this.leds.forEach(function (l, i) { l.classList.toggle('on', !!m[i]); });
  };
  Sim.prototype.mascara = function (n) { var m = []; for (var i = 0; i < 25; i++) m.push(!!(n >> i & 1)); this.pinta(m); };
  Sim.prototype.borra = function () { this.pinta([]); };
  Sim.prototype.espera = function (ms, id) {
    var self = this;
    return new Promise(function (ok, mal) { setTimeout(function () { if (self.vivo !== id) mal('parado'); else ok(); }, ms); });
  };
  Sim.prototype.ventana = function (cols, desde) {
    var m = [];
    for (var f = 0; f < 5; f++) for (var c = 0; c < 5; c++) { var col = cols[desde + c]; m.push(!!(col && col[f])); }
    this.pinta(m);
  };
  // «anima el texto»: entra por la derecha y sale por la izquierda, una columna cada 100 ms
  Sim.prototype.anima = function (txt, id) {
    var self = this, cols = columnas(txt), pasos = cols.length + 5, k = 0;
    var vacio = [[], [], [], [], []].map(function () { return [false, false, false, false, false]; });
    cols = vacio.concat(cols);
    return new Promise(function (ok, mal) {
      (function paso() {
        if (self.vivo !== id) return mal('parado');
        self.ventana(cols, k);
        if (++k > pasos) { self.borra(); return ok(); }
        setTimeout(paso, 100);
      })();
    });
  };
  // «muestra el carácter»: una sola letra o número, centrado
  Sim.prototype.caracter = function (ch) {
    var g = glifo(String(ch)), w = g[0].length, x0 = Math.floor((5 - w) / 2), m = [];
    for (var f = 0; f < 5; f++) for (var c = 0; c < 5; c++) m.push(g[f][c - x0] === '#');
    this.pinta(m);
  };
  Sim.prototype.tono = function (n, o, ms) { tono(n, o, ms, this.raiz); };
  Sim.prototype.estado = function (t) { var e = this.raiz.querySelector('.sim-estado'); if (e) e.innerHTML = t; };
  Sim.prototype.arranca = function () {
    var self = this, id = ++this.vivo;
    this.raiz.classList.add('encendida');
    this.borra(); if (this.graf) this.graf.borra();
    var r = RETOS[this.raiz.dataset.reto];
    if (r && r.empezar) r.empezar(this, id).catch(function () { /* parado */ });
    this.lazos(id);
  };
  // varios guiones a la vez (como en MicroBlocks): cada reto puede tener tareas en paralelo
  Sim.prototype.lazos = function (id) {
    var r = RETOS[this.raiz.dataset.reto];
    if (r && r.tareas) r.tareas.forEach(function (t) { t(this, id).catch(function () { }); }, this);
  };
  Sim.prototype.para = function () { this.vivo++; this.borra(); this.raiz.classList.remove('encendida'); this.estado(L('Placa parada.', 'Board stopped.')); };
  Sim.prototype.evento = function (b) {
    if (!this.raiz.classList.contains('encendida')) { this.estado(L('Primero pulsa <b>▶ Ejecutar</b>.', 'First press <b>▶ Run</b>.')); return; }
    var r = RETOS[this.raiz.dataset.reto];
    if (r && r.boton) r.boton(this, b, this.vivo).catch(function () { });
  };

  // ------------------------------------------------------------ sensores simulados que cambian poco a poco
  function sensor(s, nombre, ruido) {
    var e = s.raiz.querySelector('[name=' + nombre + ']');
    var v = parseFloat(e.value);
    // al soplar, el aliento calienta y humedece el sensor: sube en 1,5 s y se recupera poco a poco
    if (s.raiz.dataset.soplo) {
      var d = (Date.now() - +s.raiz.dataset.soplo) / 1000;
      var k = d < 1.5 ? d / 1.5 : Math.exp(-(d - 1.5) / 3);
      if (k > 0.01) { if (nombre === 'temp') v += 5 * k; if (nombre === 'hum') v += 30 * k; }
    }
    return Math.round((v + (Math.random() - 0.5) * (ruido || 0)) * 10) / 10;
  }

  // ------------------------------------------------------------ los retos
  var RETOS = {
    'hola-espacio': {
      empezar: function (s, id) {
        s.estado(L('Al empezar → <b>anima el texto</b> «', 'When started → <b>scroll text</b> “') + s.val('texto') + L('»', '”'));
        return s.anima(s.val('texto') || ' ', id).then(function () { s.estado(L('Programa terminado. La pantalla se queda apagada.', 'Program finished. The display stays off.')); });
      }
    },
    'cuenta-atras': {
      empezar: function (s, id) {
        var n = Math.round(s.num('desde')), ms = Math.max(50, s.num('espera')), cuenta = n, veces = Math.min(99, Math.max(0, Math.round(s.num('veces'))));
        var paso = function (i) {
          if (i >= veces) {
            s.estado(L('Fin de la repetición → <b>anima el texto</b> «', 'End of the repeat → <b>scroll text</b> “') + s.val('final') + L('»', '”'));
            return s.anima(s.val('final'), id).then(function () { s.estado(L('¡Despegue! Programa terminado.', 'Lift-off! Program finished.')); });
          }
          s.caracter(cuenta); s.tono('c', 0, 100);
          s.estado(L('Vuelta ', 'Loop ') + (i + 1) + L(' de ', ' of ') + veces + L(': cuenta = <b>', ': count = <b>') + cuenta + '</b>');
          return s.espera(ms, id).then(function () { cuenta -= 1; return paso(i + 1); });
        };
        return paso(0);
      }
    },
    'botones-de-mando': {
      empezar: function (s) { s.estado(L('Esperando a que pulses el botón <b>A</b> o el <b>B</b> (en la placa o con el teclado).', 'Waiting for you to press button <b>A</b> or <b>B</b> (on the board or with the keyboard).')); return Promise.resolve(); },
      boton: function (s, b) {
        s.mascara(editorMascara(s.raiz, b));
        if (b === 'A') s.tono('g', 1, 200); else s.tono('c', 0, 200);
        s.estado(L('Al pulsar el botón <b>', 'When button <b>') + b + L('</b> → muestra su dibujo y pita.', '</b> is pressed → show its picture and beep.'));
        return Promise.resolve();
      }
    },
    'termometro': {
      empezar: function (s, id) {
        var vuelta = function () {
          var t = Math.round(sensor(s, 'temp', 0.6));
          s.estado(L('temperatura (ºC) = <b>', 'temperature (°C) = <b>') + t + L('</b> → anima el texto «', '</b> → scroll text “') + t + 'C»');
          return s.anima(t + 'C', id).then(function () { return s.espera(1000, id); }).then(vuelta);
        };
        return vuelta();
      }
    },
    'grafica-en-directo': {
      empezar: function (s, id) {
        var vuelta = function () {
          var t = sensor(s, 'temp', 0.3), h = sensor(s, 'hum', 1);
          s.graf.add([t, h]);
          s.estado(L('añade al gráfico: temperatura <b style="color:#1f77d0">', 'graph: temperature <b style="color:#1f77d0">') + t.toFixed(1) + L('</b> y humedad <b style="color:#e8483a">', '</b> and humidity <b style="color:#e8483a">') + h.toFixed(0) + '</b>');
          return s.espera(500, id).then(vuelta);
        };
        return vuelta();
      }
    },
    'sensor-de-luz': {
      empezar: function (s, id) {
        var vuelta = function () {
          var l = Math.round(sensor(s, 'luz', 2)), u = s.num('umbral'), oscuro = l < u;
          s.mascara(oscuro ? 6693254 : 22511061);
          s.estado(L('luz = <b>', 'light = <b>') + l + L('</b> · ¿', '</b> · ') + l + ' &lt; ' + u + '? <b>' + (oscuro ? L('sí', 'yes') : 'no') + '</b> → ' + (oscuro ? L('luna 🌙', 'moon 🌙') : L('si no: sol ☀️', 'else: sun ☀️')));
          return s.espera(200, id).then(vuelta);
        };
        return vuelta();
      }
    },
    'detector-de-caida': {
      tareas: [
        function (s, id) {   // guion 1: la gráfica
          var vuelta = function () { s.graf.add([acel(s)]); return s.espera(50, id).then(vuelta); };
          s.estado(L('Placa en reposo: el acelerómetro marca unos 10 (la gravedad). Pulsa <b>Soltar la placa</b>.', 'Board at rest: the accelerometer reads about 10 (gravity). Press <b>Drop the board</b>.'));
          return vuelta();
        },
        function (s, id) {   // guion 2: si |aceleración z| > umbral → TOCADO
          var vuelta = function () {
            var z = acel(s);
            if (Math.abs(z) > s.num('umbral')) {
              s.estado(L('|aceleración z| = <b>', '|acceleration z| = <b>') + Math.abs(z).toFixed(0) + '</b> &gt; ' + s.num('umbral') + L(' → ¡aterrizaje! <b>TOCADO</b>', ' → landing! <b>LANDED</b>'));
              return s.anima(L('TOCADO', 'LANDED'), id).then(function () { s.tono('a', 1, 500); return s.espera(500, id); }).then(vuelta);
            }
            return s.espera(20, id).then(vuelta);
          };
          return vuelta();
        }
      ]
    }
  };

  // aceleración z simulada: reposo ≈ 9,8 · caída libre ≈ 0 · golpe al aterrizar: pico grande y rebotes
  function acel(s) {
    var t0 = +s.raiz.dataset.caida || 0, t = (Date.now() - t0) / 1000, alto = s.num('altura') || 1;
    var tc = Math.sqrt(2 * alto / 9.8), base = 9.8 + (Math.random() - 0.5) * 0.6;
    if (!t0 || t > tc + 0.8) return base;
    if (t < tc) return (Math.random() - 0.5) * 0.8;                               // cayendo
    var d = t - tc, A = 30 * Math.sqrt(alto);                                       // golpe: más fuerte cuanto más alto
    if (d < 0.15) return 9.8 + A * Math.sin(Math.PI * d / 0.15);                    // el choque dura unas centésimas
    return 9.8 + A * 0.35 * Math.exp(-(d - 0.15) * 6) * Math.sin((d - 0.15) * 30) + (Math.random() - 0.5);   // rebotes
  }

  // editor de dibujos de 5×5 (reto de los botones)
  function editorMascara(raiz, b) {
    var n = 0;
    raiz.querySelectorAll('.sim-editor[data-b=' + b + '] button').forEach(function (c, i) { if (c.classList.contains('on')) n |= 1 << i; });
    return n;
  }

  // ------------------------------------------------------------ arranque
  document.querySelectorAll('.sim[data-reto]').forEach(function (raiz) {
    var s = new Sim(raiz);
    raiz.querySelector('.sim-run').addEventListener('click', function () { s.arranca(); });
    raiz.querySelector('.sim-stop').addEventListener('click', function () { s.para(); });
    raiz.querySelectorAll('.sim-editor').forEach(function (ed) {
      var n = +ed.dataset.mask, h = '';
      for (var i = 0; i < 25; i++) h += L('<button type="button" aria-label="Luz ', '<button type="button" aria-label="LED ') + (i + 1) + '"' + (n >> i & 1 ? ' class="on"' : '') + '></button>';
      ed.innerHTML = h;
      ed.addEventListener('click', function (e) {
        if (e.target.tagName !== 'BUTTON') return;
        e.target.classList.toggle('on');
        var b = ed.dataset.b, cod = raiz.querySelector('.sim-codigo[data-b=' + b + ']');
        if (cod) cod.textContent = editorMascara(raiz, b);
      });
    });
    var soplar = raiz.querySelector('.sim-soplar');
    if (soplar) soplar.addEventListener('click', function () { raiz.dataset.soplo = Date.now(); });
    var soltar = raiz.querySelector('.sim-soltar');
    if (soltar) soltar.addEventListener('click', function () {
      if (!raiz.classList.contains('encendida')) s.arranca();
      raiz.dataset.caida = Date.now();
      raiz.querySelector('.sim-placa').classList.remove('cae'); void raiz.offsetWidth; raiz.querySelector('.sim-placa').classList.add('cae');
    });
    raiz.querySelectorAll('input[type=range]').forEach(function (r) {
      var o = raiz.querySelector('output[for=' + r.id + ']');
      var act = function () { if (o) o.textContent = r.value; };
      r.addEventListener('input', act); act();
    });
    window.addEventListener('resize', function () { if (s.graf) s.graf.dibuja(); });
  });
})();
