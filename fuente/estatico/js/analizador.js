/* Analizador de vuelo de CanSat Explorer.
   Lee un CSV (caja negra o gráfica de MicroBlocks), detecta las fases del vuelo, calcula el apogeo y las
   velocidades, suaviza el ruido, marca datos raros, dibuja varias series, temperatura frente a altura,
   compara vuelos y exporta la gráfica a PNG y los datos con fases a CSV. Todo en el navegador. */
(function () {
  'use strict';
  var EN = document.documentElement.lang === 'en';
  var LG = function (es, en) { return EN ? en : es; };
  var R = document.getElementById('anv');
  if (!R) return;
  var $ = function (s) { return R.querySelector(s); };
  var $$ = function (s) { return Array.prototype.slice.call(R.querySelectorAll(s)); };

  var COLORES = ['#1767c2', '#e8483a', '#2f9e55', '#8e44ad', '#ef8a00', '#00897b'];
  var VUELO_COL = ['#1767c2', '#e8483a', '#2f9e55', '#8e44ad', '#ef8a00'];
  var FASES = [
    { n: LG('En el suelo', 'On the ground'), c: 'rgba(110,120,140,.10)', t: '#5a6478' },
    { n: LG('Subida', 'Climb'), c: 'rgba(23,103,194,.10)', t: '#1767c2' },
    { n: LG('Arriba', 'At the top'), c: 'rgba(142,68,173,.12)', t: '#8e44ad' },
    { n: LG('Bajada', 'Descent'), c: 'rgba(239,138,0,.14)', t: '#c46a00' },
    { n: LG('Aterrizado', 'Landed'), c: 'rgba(47,158,85,.11)', t: '#2f9e55' }
  ];

  // Estado
  var D = null;            // datos calculados del vuelo actual
  var vuelos = [];         // vuelos guardados para comparar
  var modo = 'tiempo';     // tiempo | xy | comparar
  var zoom = null;         // [t0, t1] o null
  var raton = null;        // posición del ratón sobre la gráfica
  var arrastre = null;     // inicio del arrastre para el zoom
  var cv = $('canvas'), g = cv.getContext('2d');
  var GEO = null;          // geometría del último dibujo (para el ratón)

  var fmt = function (x, d) {
    if (x === null || x === undefined || isNaN(x)) return '–';
    var s = x.toFixed(d === undefined ? 1 : d);
    if (/^-0(\.0*)?$/.test(s)) s = s.slice(1);   // sin «-0,0»
    return EN ? s : s.replace('.', ',');
  };
  var mediana = function (a) { var b = a.slice().sort(function (x, y) { return x - y; }); return b.length ? b[b.length >> 1] : NaN; };

  // ---------------------------------------------------------------- lectura del CSV
  function leer(txt) {
    var lineas = txt.split(/\r?\n/).map(function (l) { return l.trim(); }).filter(Boolean);
    if (lineas.length < 2) return null;
    var sep = /;/.test(lineas[0]) ? ';' : (/\t/.test(lineas[0]) ? '\t' : ',');
    var primera = lineas[0].split(sep).map(function (x) { return x.trim(); });
    var conCab = primera.some(function (x) { return x !== '' && isNaN(parseFloat(x.replace(',', '.'))); });
    var filas = (conCab ? lineas.slice(1) : lineas).map(function (l) {
      return l.split(sep).map(function (x) { return parseFloat(x.trim().replace(',', '.')); });
    });
    var n = primera.length;
    filas = filas.filter(function (f) { return f.length >= n && f.slice(0, n).some(function (x) { return !isNaN(x); }); });
    var cab;
    if (conCab) cab = primera.map(function (c) { return c.toLowerCase(); });
    else if (n === 3) cab = ['temperatura', 'humedad', 'altura'];   // gráfica de la estación de tierra
    else if (n === 4) cab = ['t', 'temp', 'hum', 'alt'];             // caja negra sin cabecera
    else cab = primera.map(function (_, i) { return 'dato ' + (i + 1); });
    var cols = cab.map(function (_, j) { return filas.map(function (f) { return f[j]; }); });
    return { cab: cab, cols: cols, conCab: conCab };
  }

  function buscaCol(cab, re) { for (var i = 0; i < cab.length; i++) if (re.test(cab[i])) return i; return -1; }

  // ---------------------------------------------------------------- cálculos
  function suaviza(a, w) {
    if (w <= 1) return a.slice();
    var m = w >> 1;
    return a.map(function (_, k) {
      var s = 0, n = 0;
      for (var j = k - m; j <= k + m; j++) if (j >= 0 && j < a.length && !isNaN(a[j])) { s += a[j]; n++; }
      return n ? s / n : NaN;
    });
  }
  // mediana móvil: quita picos sueltos sin redondear las esquinas
  function medianaMovil(a, w) {
    var m = w >> 1;
    return a.map(function (_, k) {
      var v = [];
      for (var j = k - m; j <= k + m; j++) if (j >= 0 && j < a.length && !isNaN(a[j])) v.push(a[j]);
      return v.length ? mediana(v) : NaN;
    });
  }
  function regresion(xs, ys) {
    var n = 0, sx = 0, sy = 0, sxx = 0, sxy = 0;
    for (var i = 0; i < xs.length; i++) if (!isNaN(xs[i]) && !isNaN(ys[i])) { n++; sx += xs[i]; sy += ys[i]; sxx += xs[i] * xs[i]; sxy += xs[i] * ys[i]; }
    var den = n * sxx - sx * sx;
    if (n < 2 || den === 0) return null;
    var m = (n * sxy - sx * sy) / den;
    return { m: m, b: (sy - m * sx) / n, n: n };
  }
  // datos raros: se alejan mucho de la línea suavizada (más de 6 veces la desviación típica del ruido)
  function raros(a) {
    var s = medianaMovil(a, 5), res = a.map(function (x, k) { return Math.abs(x - s[k]); });
    var r = res.filter(function (x) { return !isNaN(x); });
    var mad = mediana(r) || 0, media = r.reduce(function (s, x) { return s + x; }, 0) / (r.length || 1);
    var fin = a.filter(isFinite), rango = Math.max.apply(null, fin) - Math.min.apply(null, fin);
    // el escalón más pequeño entre dos datos (si se guardan redondeados, el ruido parece cero)
    var esc = Infinity;
    for (var k = 1; k < fin.length; k++) { var dd = Math.abs(fin[k] - fin[k - 1]); if (dd > 1e-9 && dd < esc) esc = dd; }
    if (!isFinite(esc)) esc = 0;
    var lim = Math.max(6 * Math.max(mad * 1.48, media), rango * 0.12, esc * 2.5, 1e-9);
    return a.map(function (x, k) { return !isNaN(x) && res[k] > lim; });
  }

  function calcula(bruto, opciones) {
    var cab = bruto.cab, cols = bruto.cols;
    var iT = buscaCol(cab, /^(t|s|seg.*|tiempo.*|time.*)$/);
    var iA = buscaCol(cab, /^(alt|altura|altitud|altitude)/);
    var paso = opciones.paso || 1;
    var n = cols[0].length;
    var t = iT >= 0 ? cols[iT].slice() : cols[0].map(function (_, k) { return k * paso; });
    if (iT >= 0 && t.some(function (x) { return x > 1e5; })) t = t.map(function (x) { return x / 1000; }); // milisegundos
    var t0 = t[0];
    t = t.map(function (x) { return x - t0; });
    var series = [];
    cab.forEach(function (c, j) {
      if (j === iT) return;
      if (/^(lat|lon|sat|gps)/.test(c)) return;   // posición del GPS: texto, no se dibuja
      var v = cols[j].slice();
      var unidad = '';
      if (j === iA) {
        if (opciones.cm) v = v.map(function (x) { return x / 100; });
        unidad = 'm';
      } else if (/^tem/.test(c)) unidad = 'ºC';
      else if (/^hum/.test(c)) unidad = '%';
      else if (/^(pres)/.test(c)) {
        unidad = 'hPa';
        if (v.some(function (x) { return x > 2000; })) v = v.map(function (x) { return x / 100; });  // la caja negra la guarda en Pa
      }
      else if (/^(luz|light)/.test(c)) unidad = '';
      var malos = raros(v);
      if (opciones.limpia) {
        var s5 = medianaMovil(v.map(function (x, k) { return malos[k] ? NaN : x; }), 5);
        v = v.map(function (x, k) { return malos[k] ? s5[k] : x; });
      }
      series.push({
        nombre: nombreBonito(c), clave: c, unidad: unidad, esAlt: j === iA,
        bruto: v, med: medianaMovil(v.map(function (x, k) { return malos[k] ? NaN : x; }), 3), suave: suaviza(v, opciones.suav), raros: malos, color: COLORES[series.length % COLORES.length]
      });
    });
    var d = { t: t, n: n, series: series, alt: null, fase: null, info: {} };
    var alt = series.filter(function (s) { return s.esAlt; })[0];
    if (alt) { d.alt = alt; fases(d); }
    return d;
  }
  function nombreBonito(c) {
    if (/^tem/.test(c)) return LG('Temperatura', 'Temperature');
    if (/^hum/.test(c)) return LG('Humedad', 'Humidity');
    if (/^(alt|altura|altitud)/.test(c)) return LG('Altura', 'Altitude');
    if (/^pres/.test(c)) return LG('Presión', 'Pressure');
    if (/^(luz|light)/.test(c)) return LG('Luz', 'Light');
    return c.charAt(0).toUpperCase() + c.slice(1);
  }

  // Fases: en el suelo, subida, arriba (esperando), bajada, aterrizado
  function fases(d) {
    var a = d.alt.med, t = d.t, n = a.length;
    var suelo = mediana(a.slice(0, Math.min(5, n)));
    var kMax = 0;
    a.forEach(function (x, k) { if (x > a[kMax]) kMax = k; });
    var maxA = a[kMax], rango = maxA - suelo;
    var umbral = Math.max(0.5, rango * 0.08), tol = Math.max(0.4, rango * 0.04);
    var f = a.map(function (x, k) {
      if (k <= kMax) return x - suelo < umbral ? 0 : 1;
      return x - suelo < umbral ? 4 : 3;
    });
    for (var k = kMax; k >= 0 && a[k] >= maxA - tol; k--) f[k] = 2;
    for (k = kMax; k < n && a[k] >= maxA - tol; k++) f[k] = 2;
    // velocidad vertical (pendiente con ±2 medidas)
    var vel = a.map(function (_, k) {
      var i = Math.max(0, k - 2), j = Math.min(n - 1, k + 2);
      return t[j] > t[i] ? (a[j] - a[i]) / (t[j] - t[i]) : 0;
    });
    d.fase = f; d.vel = vel;
    var idx = function (p) { var r = []; f.forEach(function (x, k) { if (x === p) r.push(k); }); return r; };
    var sube = idx(1), arriba = idx(2), baja = idx(3), tierra = idx(4);
    // velocidad de bajada: la parte central de la bajada (entre el 15 % y el 85 % de la altura), sin los arranques
    var centro = baja.filter(function (k) { var h = (a[k] - suelo) / (rango || 1); return h > 0.15 && h < 0.85; });
    if (centro.length < 3) centro = baja;
    var rb = regresion(centro.map(function (k) { return t[k]; }), centro.map(function (k) { return a[k]; }));
    // bajada muy corta (pocas medidas): altura que baja ÷ segundos, de la suelta al suelo
    var kS = arriba.length ? arriba[arriba.length - 1] : kMax, kL = -1;
    for (var q = kS + 1; q < n; q++) if (a[q] - suelo < Math.max(0.3, rango * 0.03)) { kL = q; break; }
    var vMedia = kL > 0 ? (a[kS] - a[kL]) / (t[kL] - t[kS]) : NaN;
    if (centro.length < 4 && !isNaN(vMedia)) rb = { m: -vMedia };
    var rs = regresion(sube.map(function (k) { return t[k]; }), sube.map(function (k) { return d.alt.bruto[k]; }));
    var vMaxBaj = baja.length ? Math.max(-Math.min.apply(null, baja.map(function (k) { return vel[k]; })), rb ? -rb.m : 0) : NaN;
    var info = {
      suelo: suelo, apogeo: maxA - suelo, tApogeo: t[kMax], kMax: kMax,
      tSuelta: arriba.length ? t[arriba[arriba.length - 1]] : t[kMax],
      tAterriza: tierra.length ? t[tierra[0]] : NaN,
      vBaja: rb ? -rb.m : NaN, vSube: rs && sube.length > 2 ? rs.m : NaN, vMaxBaja: vMaxBaj,
      tBajada: NaN
    };
    if (!isNaN(info.tAterriza)) info.tBajada = info.tAterriza - info.tSuelta;
    // temperatura frente a altura: cuánto cambia cada 10 m
    var tem = d.series.filter(function (s) { return /^tem/.test(s.clave); })[0];
    if (tem) {
      var ks = []; f.forEach(function (x, k) { if (x >= 1 && x <= 3) ks.push(k); });
      var rt = regresion(ks.map(function (k) { return d.alt.suave[k]; }), ks.map(function (k) { return tem.suave[k]; }));
      info.gradiente = rt ? rt.m * 10 : NaN;
      var vals = tem.bruto.filter(isFinite);
      info.tMin = Math.min.apply(null, vals); info.tMax = Math.max.apply(null, vals);
    }
    d.info = info;
  }

  // ---------------------------------------------------------------- dibujo
  function lienzo() {
    var dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight;
    if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
    g.setTransform(dpr, 0, 0, dpr, 0, 0);
    g.fillStyle = '#fff'; g.fillRect(0, 0, W, H);
    return { W: W, H: H };
  }
  function rangoDe(vals, minimo) {
    vals = vals.filter(isFinite);
    var a = Math.min.apply(null, vals), b = Math.max.apply(null, vals);
    if (!vals.length) { a = 0; b = 1; }
    if (b - a < minimo) { var c = (a + b) / 2; a = c - minimo / 2; b = c + minimo / 2; }
    var p = (b - a) * 0.08;
    return [a - p, b + p];
  }
  function minimoDe(s) { return s.esAlt ? 2 : (s.unidad === 'ºC' ? 1 : (s.unidad === '%' ? 4 : 1e-6)); }
  function pasoBonito(r, n) {
    var bruto = (r[1] - r[0]) / n, e = Math.pow(10, Math.floor(Math.log10(bruto))), m = bruto / e;
    return (m < 1.5 ? 1 : m < 3.5 ? 2 : m < 7.5 ? 5 : 10) * e;
  }
  function texto(t, x, y, opt) {
    opt = opt || {};
    g.font = (opt.peso || '') + ' ' + (opt.tam || 11) + 'px ' + (opt.mono ? 'ui-monospace,Consolas,monospace' : 'system-ui,sans-serif');
    g.fillStyle = opt.color || '#5a6478'; g.textAlign = opt.alin || 'left'; g.textBaseline = opt.base || 'alphabetic';
    g.fillText(t, x, y);
  }
  function vacio(W, H, msg) { texto(msg, W / 2, H / 2, { alin: 'center', tam: 15 }); }

  function dibuja() {
    var L = lienzo(), W = L.W, H = L.H;
    GEO = null;
    if (modo === 'comparar') return dibujaComparar(W, H);
    if (!D) return vacio(W, H, LG('Pega o abre un CSV, o pulsa «Datos de ejemplo».', 'Paste or open a CSV, or press an example.'));
    if (modo === 'xy') return dibujaXY(W, H);
    dibujaTiempo(W, H);
  }

  function marcadas() {
    var s = $$('.anv-series input:checked').map(function (i) { return D.series[+i.value]; });
    // la altura siempre en el eje izquierdo
    s.sort(function (a, b) { return (b.esAlt ? 1 : 0) - (a.esAlt ? 1 : 0); });
    return s.length ? s : [D.series[0]];
  }

  function dibujaTiempo(W, H) {
    var ser = marcadas(), suave = $('#anv-suave-ver').checked;
    var m = { l: 58, r: ser.length > 1 ? 58 : 18, t: 34, b: 40 };
    var tA = zoom ? zoom[0] : D.t[0], tB = zoom ? zoom[1] : D.t[D.t.length - 1];
    if (tB <= tA) tB = tA + 1;
    var vis = D.t.map(function (x) { return x >= tA && x <= tB; });
    var X = function (t) { return m.l + (t - tA) / (tB - tA) * (W - m.l - m.r); };
    var escalas = ser.map(function (s) {
      var r = rangoDe(s.bruto.filter(function (_, k) { return vis[k]; }), minimoDe(s));
      return { r: r, Y: function (v) { return m.t + (1 - (v - r[0]) / (r[1] - r[0])) * (H - m.t - m.b); } };
    });
    // fases de fondo
    if (D.fase && $('#anv-fases').checked) {
      for (var k = 1; k < D.n; k++) {
        if (D.t[k] < tA || D.t[k - 1] > tB) continue;
        g.fillStyle = FASES[D.fase[k]].c;
        var x0 = Math.max(m.l, X(D.t[k - 1])), x1 = Math.min(W - m.r, X(D.t[k]));
        g.fillRect(x0, m.t, x1 - x0 + 0.6, H - m.t - m.b);
      }
      // nombre de cada tramo
      var ini = 0;
      for (k = 1; k <= D.n; k++) {
        if (k === D.n || D.fase[k] !== D.fase[ini]) {
          var xa = Math.max(m.l, X(D.t[ini])), xb = Math.min(W - m.r, X(D.t[k - 1]));
          if (xb - xa > 56) texto(FASES[D.fase[ini]].n, (xa + xb) / 2, H - m.b - 8, { alin: 'center', peso: '700', color: FASES[D.fase[ini]].t });
          ini = k;
        }
      }
    }
    // rejilla y ejes
    var e0 = escalas[0], paso = pasoBonito(e0.r, 5);
    g.strokeStyle = '#e3e8f0'; g.lineWidth = 1;
    for (var v = Math.ceil(e0.r[0] / paso) * paso; v <= e0.r[1]; v += paso) {
      var y = e0.Y(v); g.beginPath(); g.moveTo(m.l, y); g.lineTo(W - m.r, y); g.stroke();
      texto(fmt(v, paso < 1 ? 1 : 0), m.l - 6, y + 4, { alin: 'right', mono: true, color: ser[0].color });
    }
    if (ser[1]) {
      var e1 = escalas[1], p1 = pasoBonito(e1.r, 5);
      for (v = Math.ceil(e1.r[0] / p1) * p1; v <= e1.r[1]; v += p1) texto(fmt(v, p1 < 1 ? 1 : 0), W - m.r + 6, e1.Y(v) + 4, { mono: true, color: ser[1].color });
    }
    var pt = pasoBonito([tA, tB], 8);
    for (var tt = Math.ceil(tA / pt) * pt; tt <= tB; tt += pt) {
      var xx = X(tt);
      g.strokeStyle = '#eef1f6'; g.beginPath(); g.moveTo(xx, m.t); g.lineTo(xx, H - m.b); g.stroke();
      texto(fmt(tt, pt < 1 ? 1 : 0) + ' s', xx, H - m.b + 16, { alin: 'center', mono: true });
    }
    g.strokeStyle = '#141d33'; g.lineWidth = 1.5;
    g.beginPath(); g.moveTo(m.l, m.t); g.lineTo(m.l, H - m.b); g.lineTo(W - m.r, H - m.b); g.stroke();
    texto(LG('tiempo (segundos)', 'time (seconds)'), W - m.r, H - 6, { alin: 'right' });
    texto(ser[0].nombre + (ser[0].unidad ? ' (' + ser[0].unidad + ')' : ''), m.l, 14, { peso: '700', color: ser[0].color });
    if (ser[1]) texto(ser[1].nombre + (ser[1].unidad ? ' (' + ser[1].unidad + ')' : ''), W - m.r, 14, { alin: 'right', peso: '700', color: ser[1].color });
    if (ser[2]) texto(ser.slice(2).map(function (s) { return s.nombre; }).join(', ') + LG(': escala propia', ': own scale'), W / 2, 14, { alin: 'center', color: '#5a6478' });
    // líneas
    g.save(); g.beginPath(); g.rect(m.l, m.t - 4, W - m.l - m.r, H - m.t - m.b + 8); g.clip();
    ser.forEach(function (s, i) {
      var Y = escalas[i].Y;
      var linea = function (a, ancho, alfa) {
        g.globalAlpha = alfa; g.strokeStyle = s.color; g.lineWidth = ancho; g.lineJoin = 'round'; g.beginPath();
        var on = false;
        a.forEach(function (val, k) {
          if (isNaN(val)) { on = false; return; }
          var px = X(D.t[k]), py = Y(val);
          if (on) g.lineTo(px, py); else { g.moveTo(px, py); on = true; }
        });
        g.stroke(); g.globalAlpha = 1;
      };
      if (suave) { linea(s.bruto, 1.2, 0.35); linea(s.suave, i === 0 ? 3 : 2.4, 1); }
      else linea(s.bruto, i === 0 ? 2.6 : 2, 1);
      // datos raros
      if ($('#anv-raros').checked && !$('#anv-limpia').checked) {
        s.raros.forEach(function (r, k) {
          if (!r) return;
          g.strokeStyle = '#d32f2f'; g.lineWidth = 2; g.beginPath(); g.arc(X(D.t[k]), Y(s.bruto[k]), 7, 0, 7); g.stroke();
        });
      }
    });
    // apogeo y momentos clave
    if (D.alt) {
      var ia = ser.indexOf(D.alt);
      if (ia >= 0) {
        var Ya = escalas[ia].Y, kM = D.info.kMax, xa2 = X(D.t[kM]), ya = Ya(D.alt.suave[kM]);
        g.fillStyle = '#141d33'; g.beginPath(); g.arc(xa2, ya, 5, 0, 7); g.fill();
        texto(LG('apogeo ', 'apogee ') + fmt(D.info.apogeo) + ' m', xa2, ya - 10, { alin: 'center', peso: '800', color: '#141d33', tam: 12 });
      }
    }
    g.restore();
    // zona de zoom que se está arrastrando
    if (arrastre && raton) {
      g.fillStyle = 'rgba(23,103,194,.15)';
      g.fillRect(Math.min(arrastre, raton.x), m.t, Math.abs(raton.x - arrastre), H - m.t - m.b);
    }
    GEO = { m: m, W: W, H: H, X: X, tA: tA, tB: tB, escalas: escalas, ser: ser };
    // tooltip
    if (raton && !arrastre && raton.x >= m.l && raton.x <= W - m.r) {
      var tr = tA + (raton.x - m.l) / (W - m.l - m.r) * (tB - tA), kk = 0;
      D.t.forEach(function (x, j) { if (Math.abs(x - tr) < Math.abs(D.t[kk] - tr)) kk = j; });
      var cx = X(D.t[kk]);
      g.strokeStyle = 'rgba(20,29,51,.55)'; g.setLineDash([4, 4]); g.lineWidth = 1;
      g.beginPath(); g.moveTo(cx, m.t); g.lineTo(cx, H - m.b); g.stroke(); g.setLineDash([]);
      var lineas = [[LG('t = ', 't = ') + fmt(D.t[kk], 1) + ' s', '#141d33']];
      ser.forEach(function (s, i) {
        var val = suave ? s.suave[kk] : s.bruto[kk];
        g.fillStyle = s.color; g.beginPath(); g.arc(cx, escalas[i].Y(val), 4.5, 0, 7); g.fill();
        lineas.push([s.nombre + ': ' + fmt(val, s.esAlt ? 1 : 1) + ' ' + s.unidad, s.color]);
      });
      if (D.vel) lineas.push([LG('velocidad: ', 'speed: ') + fmt(D.vel[kk], 1) + ' m/s', '#c46a00']);
      if (D.fase) lineas.push([LG('fase: ', 'phase: ') + FASES[D.fase[kk]].n, FASES[D.fase[kk]].t]);
      caja(cx, raton.y, lineas, W, H);
    }
  }

  function caja(x, y, lineas, W, H) {
    g.font = '600 12px system-ui,sans-serif';
    var ancho = Math.max.apply(null, lineas.map(function (l) { return g.measureText(l[0]).width; })) + 20, alto = lineas.length * 17 + 10;
    var bx = x + 14 + ancho > W ? x - 14 - ancho : x + 14, by = Math.min(Math.max(8, y - alto / 2), H - alto - 8);
    g.fillStyle = 'rgba(255,255,255,.96)'; g.strokeStyle = '#141d33'; g.lineWidth = 1.2;
    g.beginPath(); if (g.roundRect) g.roundRect(bx, by, ancho, alto, 8); else g.rect(bx, by, ancho, alto); g.fill(); g.stroke();
    lineas.forEach(function (l, i) { texto(l[0], bx + 10, by + 20 + i * 17, { peso: '600', tam: 12, color: l[1] }); });
  }

  function dibujaXY(W, H) {
    var sx = D.series[+$('#anv-x').value], sy = D.series[+$('#anv-y').value];
    if (!sx || !sy) return vacio(W, H, LG('Elige qué va en cada eje.', 'Choose what goes on each axis.'));
    var m = { l: 60, r: 20, t: 30, b: 44 };
    var ks = []; for (var k = 0; k < D.n; k++) if (!D.fase || (D.fase[k] >= 1 && D.fase[k] <= 3) || !$('#anv-solovuelo').checked) ks.push(k);
    if (ks.length < 2) ks = D.t.map(function (_, j) { return j; });
    var vx = ks.map(function (j) { return sx.suave[j]; }), vy = ks.map(function (j) { return sy.suave[j]; });
    var rx = rangoDe(vx, minimoDe(sx)), ry = rangoDe(vy, minimoDe(sy));
    var X = function (v) { return m.l + (v - rx[0]) / (rx[1] - rx[0]) * (W - m.l - m.r); };
    var Y = function (v) { return m.t + (1 - (v - ry[0]) / (ry[1] - ry[0])) * (H - m.t - m.b); };
    var px = pasoBonito(rx, 6), py = pasoBonito(ry, 5);
    g.strokeStyle = '#e3e8f0'; g.lineWidth = 1;
    for (var v = Math.ceil(rx[0] / px) * px; v <= rx[1]; v += px) { g.beginPath(); g.moveTo(X(v), m.t); g.lineTo(X(v), H - m.b); g.stroke(); texto(fmt(v, px < 1 ? 1 : 0), X(v), H - m.b + 16, { alin: 'center', mono: true }); }
    for (v = Math.ceil(ry[0] / py) * py; v <= ry[1]; v += py) { g.beginPath(); g.moveTo(m.l, Y(v)); g.lineTo(W - m.r, Y(v)); g.stroke(); texto(fmt(v, py < 1 ? 1 : 0), m.l - 6, Y(v) + 4, { alin: 'right', mono: true }); }
    g.strokeStyle = '#141d33'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(m.l, m.t); g.lineTo(m.l, H - m.b); g.lineTo(W - m.r, H - m.b); g.stroke();
    texto(sx.nombre + (sx.unidad ? ' (' + sx.unidad + ')' : ''), W - m.r, H - 6, { alin: 'right', peso: '700', color: sx.color });
    texto(sy.nombre + (sy.unidad ? ' (' + sy.unidad + ')' : ''), m.l, 16, { peso: '700', color: sy.color });
    var puntos = [];
    ks.forEach(function (j) {
      var f = D.fase ? D.fase[j] : 1, col = f === 3 ? '#ef8a00' : (f === 1 ? '#1767c2' : '#8e44ad');
      var x = X(sx.suave[j]), y = Y(sy.suave[j]);
      if (!isFinite(x) || !isFinite(y)) return;
      g.fillStyle = col; g.globalAlpha = .8; g.beginPath(); g.arc(x, y, 4, 0, 7); g.fill(); g.globalAlpha = 1;
      puntos.push({ x: x, y: y, j: j });
    });
    var r = regresion(vx, vy);
    if (r) {
      g.save(); g.beginPath(); g.rect(m.l, m.t, W - m.l - m.r, H - m.t - m.b); g.clip();
      g.strokeStyle = '#141d33'; g.setLineDash([6, 5]); g.lineWidth = 1.6; g.beginPath();
      g.moveTo(X(rx[0]), Y(r.m * rx[0] + r.b)); g.lineTo(X(rx[1]), Y(r.m * rx[1] + r.b)); g.stroke(); g.setLineDash([]); g.restore();
    }
    if (D.fase) {
      texto(LG('● subida', '● climb'), m.l + 10, m.t + 14, { color: '#1767c2', peso: '700' });
      texto(LG('● arriba', '● top'), m.l + 80, m.t + 14, { color: '#8e44ad', peso: '700' });
      texto(LG('● bajada', '● descent'), m.l + 146, m.t + 14, { color: '#ef8a00', peso: '700' });
    }
    if (r) texto(LG('- - tendencia: ', '- - trend: ') + fmt(r.m, Math.abs(r.m) >= 10 ? 0 : (Math.abs(r.m) >= 1 ? 1 : 3)) + ' ' + (sy.unidad || '') + LG(' por cada ', ' per ') + (sx.unidad || LG('unidad', 'unit')), W - m.r - 4, m.t + 14, { alin: 'right', color: '#141d33' });
    GEO = { xy: true, puntos: puntos };
    if (raton) {
      var mejor = null, dmin = 400;
      puntos.forEach(function (p) { var dd = (p.x - raton.x) * (p.x - raton.x) + (p.y - raton.y) * (p.y - raton.y); if (dd < dmin) { dmin = dd; mejor = p; } });
      if (mejor) {
        g.strokeStyle = '#141d33'; g.lineWidth = 2; g.beginPath(); g.arc(mejor.x, mejor.y, 7, 0, 7); g.stroke();
        caja(mejor.x, mejor.y, [[LG('t = ', 't = ') + fmt(D.t[mejor.j], 1) + ' s', '#141d33'], [sx.nombre + ': ' + fmt(sx.suave[mejor.j]) + ' ' + sx.unidad, sx.color], [sy.nombre + ': ' + fmt(sy.suave[mejor.j]) + ' ' + sy.unidad, sy.color]], W, H);
      }
    }
  }

  function dibujaComparar(W, H) {
    if (!vuelos.length) return vacio(W, H, LG('Guarda al menos un vuelo con «Añadir a la comparación».', 'Save at least one flight with “Add to comparison”.'));
    var m = { l: 58, r: 18, t: 34, b: 40 };
    // se alinean en el momento de la suelta (t = 0)
    var tr = vuelos.map(function (v) { return v.t.map(function (x) { return x - v.tSuelta; }); });
    var ts = [].concat.apply([], tr), as = [].concat.apply([], vuelos.map(function (v) { return v.alt; }));
    var rt = [Math.min.apply(null, ts), Math.max.apply(null, ts)], ra = rangoDe(as, 2);
    var X = function (t) { return m.l + (t - rt[0]) / (rt[1] - rt[0] || 1) * (W - m.l - m.r); };
    var Y = function (v) { return m.t + (1 - (v - ra[0]) / (ra[1] - ra[0])) * (H - m.t - m.b); };
    var pa = pasoBonito(ra, 5), pt = pasoBonito(rt, 8);
    g.strokeStyle = '#e3e8f0'; g.lineWidth = 1;
    for (var v = Math.ceil(ra[0] / pa) * pa; v <= ra[1]; v += pa) { g.beginPath(); g.moveTo(m.l, Y(v)); g.lineTo(W - m.r, Y(v)); g.stroke(); texto(fmt(v, 0), m.l - 6, Y(v) + 4, { alin: 'right', mono: true }); }
    for (var t = Math.ceil(rt[0] / pt) * pt; t <= rt[1]; t += pt) texto(fmt(t, 0) + ' s', X(t), H - m.b + 16, { alin: 'center', mono: true });
    g.strokeStyle = '#141d33'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(m.l, m.t); g.lineTo(m.l, H - m.b); g.lineTo(W - m.r, H - m.b); g.stroke();
    g.setLineDash([3, 4]); g.beginPath(); g.moveTo(X(0), m.t); g.lineTo(X(0), H - m.b); g.stroke(); g.setLineDash([]);
    texto(LG('suelta', 'release'), X(0) + 4, H - m.b - 6, { peso: '700', color: '#141d33' });
    texto(LG('Altura (m)', 'Altitude (m)'), m.l, 16, { peso: '700', color: '#141d33' });
    texto(LG('segundos desde la suelta', 'seconds since release'), W - m.r, H - 6, { alin: 'right' });
    var lx = m.l + 110;
    vuelos.forEach(function (vu, i) {
      g.strokeStyle = vu.color; g.lineWidth = 2.8; g.beginPath();
      vu.alt.forEach(function (a, k) { var x = X(tr[i][k]), y = Y(a); if (k) g.lineTo(x, y); else g.moveTo(x, y); });
      g.stroke();
      var et = vu.nombre + ' · ' + fmt(vu.vBaja) + ' m/s';
      texto('— ' + et, lx, 16, { peso: '700', color: vu.color });
      g.font = '700 11px system-ui'; lx += g.measureText('— ' + et).width + 18;
    });
  }

  // ---------------------------------------------------------------- resumen
  function resumen() {
    var c = $('.anv-res'), i = D.info, h = [];
    var tarjeta = function (t, v, ex) { h.push('<div><small>' + t + '</small><b>' + v + '</b>' + (ex ? '<span>' + ex + '</span>' : '') + '</div>'); };
    tarjeta(LG('Medidas', 'Readings'), D.n, LG('durante ', 'over ') + fmt(D.t[D.n - 1], 0) + ' s');
    if (D.alt) {
      tarjeta(LG('Apogeo', 'Apogee'), fmt(i.apogeo) + ' m', LG('a los ', 'at ') + fmt(i.tApogeo, 0) + ' s');
      tarjeta(LG('Velocidad de subida', 'Climb speed'), fmt(i.vSube) + ' m/s', LG('media en la subida', 'average while climbing'));
      tarjeta(LG('Tiempo de bajada', 'Descent time'), isNaN(i.tBajada) ? '–' : fmt(i.tBajada, 0) + ' s', LG('de la suelta al suelo', 'from release to ground'));
      tarjeta(LG('Velocidad de bajada', 'Descent speed'), fmt(i.vBaja) + ' m/s', isNaN(i.vBaja) ? '' : LG('= ', '= ') + fmt(i.vBaja * 3.6, 0) + LG(' km/h · máx. ', ' km/h · max. ') + fmt(i.vMaxBaja) + ' m/s');
    }
    if (i.tMin !== undefined) {
      tarjeta(LG('Temperatura', 'Temperature'), fmt(i.tMin) + LG(' a ', ' to ') + fmt(i.tMax) + ' ºC', LG('mínima y máxima', 'minimum and maximum'));
      if (!isNaN(i.gradiente)) tarjeta(LG('Temperatura y altura', 'Temperature and altitude'), (i.gradiente > 0 ? '+' : '') + fmt(i.gradiente, 2) + ' ºC', LG('por cada 10 m que sube', 'for every 10 m it climbs'));
    }
    var nr = 0; D.series.forEach(function (s) { s.raros.forEach(function (r) { if (r) nr++; }); });
    tarjeta(LG('Datos raros', 'Odd readings'), nr, nr ? ($('#anv-limpia').checked ? LG('corregidos', 'corrected') : LG('marcados con un círculo rojo', 'marked with a red circle')) : LG('ninguno', 'none'));
    c.innerHTML = h.join('');
    // veredicto de la bajada
    var vd = $('.anv-veredicto');
    if (D.alt && !isNaN(i.vBaja)) {
      var v = i.vBaja, txt, cls;
      if (v < 2) { txt = LG('Muy lento: el paracaídas frena mucho, pero el viento lo puede llevar lejos.', 'Very slow: the parachute brakes a lot, but the wind may carry it far away.'); cls = 'ok'; }
      else if (v < 5) { txt = LG('¡Bajada suave! Por debajo de 5 m/s, el objetivo de CanSat Explorer.', 'Soft descent! Below 5 m/s, the CanSat Explorer target.'); cls = 'ok'; }
      else if (v < 8) { txt = LG('Algo rápido: prueba un paracaídas más grande o con menos agujero central.', 'A bit fast: try a bigger parachute or a smaller spill hole.'); cls = 'medio'; }
      else { txt = LG('Demasiado rápido para un vuelo corto. Los CanSat europeos, desde 1000 m, buscan 8–11 m/s.', 'Too fast for a short flight. European CanSats, dropped from 1000 m, aim for 8–11 m/s.'); cls = 'mal'; }
      vd.className = 'anv-veredicto ' + cls; vd.textContent = txt; vd.hidden = false;
    } else vd.hidden = true;
    $('#anv-sin-alt').hidden = !!D.alt;
  }

  // ---------------------------------------------------------------- controles
  var bruto = null;
  function opciones() {
    return { cm: $('#anv-cm').checked, suav: +$('#anv-suav').value, limpia: $('#anv-limpia').checked, paso: parseFloat($('#anv-paso').value.replace(',', '.')) || 1 };
  }
  function recalcula(nuevo) {
    if (!bruto) return;
    var antes = nuevo ? null : $$('.anv-series input').map(function (i) { return i.checked; });
    D = calcula(bruto, opciones());
    if (nuevo) zoom = null;
    $('#anv-suav-n').textContent = $('#anv-suav').value === '1' ? LG('sin suavizar', 'no smoothing') : LG('media de ', 'average of ') + $('#anv-suav').value + LG(' medidas', ' readings');
    // casillas de series
    $('.anv-series').innerHTML = D.series.map(function (s, k) {
      var on = antes ? antes[k] : (s.esAlt || (k === D.series.indexOf(D.alt) + 1 && /^tem/.test(s.clave)) || (!D.alt && k < 2) || (D.alt && /^tem/.test(s.clave)));
      return '<label style="--c:' + s.color + '"><input type="checkbox" value="' + k + '"' + (on ? ' checked' : '') + '> ' + s.nombre + '</label>';
    }).join('');
    var opts = D.series.map(function (s, k) { return '<option value="' + k + '">' + s.nombre + '</option>'; }).join('');
    var vx = $('#anv-x').value, vy = $('#anv-y').value;
    $('#anv-x').innerHTML = opts; $('#anv-y').innerHTML = opts;
    var it = D.series.findIndex(function (s) { return /^tem/.test(s.clave); }), ia = D.series.indexOf(D.alt);
    $('#anv-x').value = !nuevo && vx ? vx : String(it >= 0 ? it : 0);
    $('#anv-y').value = !nuevo && vy ? vy : String(ia >= 0 ? ia : Math.min(1, D.series.length - 1));
    $$('.anv-series input').forEach(function (i) { i.addEventListener('change', function () { limitaSeries(i); dibuja(); }); });
    $('#anv-paso-caja').hidden = buscaCol(bruto.cab, /^(t|s|seg.*|tiempo.*|time.*)$/) >= 0;
    R.classList.add('con-datos');
    resumen(); dibuja();
  }
  function limitaSeries(i) {
    var on = $$('.anv-series input:checked');
    if (on.length > 3) { on.filter(function (x) { return x !== i; })[0].checked = false; }
  }
  function carga(txt, nombre) {
    var b = leer(txt);
    if (!b || b.cols[0].length < 3) { aviso(LG('No encuentro datos: cada línea debe tener números separados por comas.', 'No data found: each line must have numbers separated by commas.')); return; }
    bruto = b; bruto.nombre = nombre || LG('Vuelo ', 'Flight ') + (vuelos.length + 1);
    // la caja negra guarda la altura en centímetros: se detecta sola, pero se puede cambiar
    var iA = buscaCol(b.cab, /^(alt|altura|altitud)/);
    var maxA = iA >= 0 ? Math.max.apply(null, b.cols[iA].filter(isFinite)) : 0;
    $('#anv-cm').checked = iA >= 0 && (b.cab[iA] === 'alt' || maxA > 300);
    $('#anv-nombre').value = bruto.nombre;
    aviso(b.cols[0].length + LG(' medidas y ', ' readings and ') + b.cab.length + LG(' columnas: ', ' columns: ') + b.cab.join(', ') + '.');
    if (modo === 'comparar') ponModo('tiempo');
    recalcula(true);
  }
  function aviso(t) { $('.anv-aviso').textContent = t; }
  function ponModo(m) {
    modo = m; raton = null;
    $$('.anv-modos button').forEach(function (b) { b.classList.toggle('on', b.dataset.modo === m); });
    $$('[data-solo]').forEach(function (e) { e.hidden = e.dataset.solo.split(' ').indexOf(m) < 0; });
    dibuja();
  }
  function descarga(nombre, url) {
    var a = document.createElement('a'); a.href = url; a.download = nombre; document.body.appendChild(a); a.click(); a.remove();
  }

  $('#anv-dibujar').addEventListener('click', function () { carga($('#anv-txt').value); });
  $('#anv-archivo').addEventListener('change', function (e) {
    var f = e.target.files[0]; if (!f) return;
    f.text().then(function (t) { $('#anv-txt').value = t; carga(t, f.name.replace(/\.[^.]+$/, '')); });
    e.target.value = '';
  });
  var zona = $('.anv-entrada');
  ['dragenter', 'dragover'].forEach(function (ev) { zona.addEventListener(ev, function (e) { e.preventDefault(); zona.classList.add('encima'); }); });
  ['dragleave', 'drop'].forEach(function (ev) { zona.addEventListener(ev, function () { zona.classList.remove('encima'); }); });
  zona.addEventListener('drop', function (e) {
    e.preventDefault(); var f = e.dataTransfer.files[0]; if (!f) return;
    f.text().then(function (t) { $('#anv-txt').value = t; carga(t, f.name.replace(/\.[^.]+$/, '')); });
  });
  $$('[data-ejemplo]').forEach(function (b) {
    b.addEventListener('click', function () {
      var t = document.getElementById(b.dataset.ejemplo).textContent.trim();
      $('#anv-txt').value = t; carga(t, b.dataset.nombre);
    });
  });
  ['#anv-cm', '#anv-limpia', '#anv-paso'].forEach(function (s) { $(s).addEventListener('change', function () { recalcula(false); }); });
  $('#anv-suav').addEventListener('input', function () { recalcula(false); });
  ['#anv-suave-ver', '#anv-fases', '#anv-raros', '#anv-x', '#anv-y', '#anv-solovuelo'].forEach(function (s) { $(s).addEventListener('change', dibuja); });
  $$('.anv-modos button').forEach(function (b) { b.addEventListener('click', function () { ponModo(b.dataset.modo); }); });
  $('#anv-vertodo').addEventListener('click', function () { zoom = null; dibuja(); });
  $('#anv-png').addEventListener('click', function () {
    var nombre = (bruto && bruto.nombre ? bruto.nombre : LG('vuelo', 'flight')).replace(/[^\w\-áéíóúñ ]/gi, '').trim().replace(/\s+/g, '-');
    var r = raton; raton = null; dibuja();
    descarga(LG('cansat-', 'cansat-') + nombre + (modo === 'tiempo' ? '' : '-' + modo) + '.png', cv.toDataURL('image/png'));
    raton = r;
  });
  $('#anv-csv').addEventListener('click', function () {
    if (!D) return;
    var cab = ['t'].concat(D.series.map(function (s) { return s.clave + (s.unidad ? '_' + s.unidad.replace('º', '') : ''); }));
    if (D.series.length) cab = cab.concat(D.series.map(function (s) { return s.clave + '_suave'; }));
    if (D.fase) cab.push('velocidad_m_s', 'fase');
    var filas = [cab.join(',')];
    for (var k = 0; k < D.n; k++) {
      var f = [D.t[k].toFixed(2)].concat(D.series.map(function (s) { return isNaN(s.bruto[k]) ? '' : +s.bruto[k].toFixed(2); }))
        .concat(D.series.map(function (s) { return isNaN(s.suave[k]) ? '' : +s.suave[k].toFixed(2); }));
      if (D.fase) f.push(D.vel[k].toFixed(2), FASES[D.fase[k]].n);
      filas.push(f.join(','));
    }
    descarga(LG('cansat-', 'cansat-') + (bruto.nombre || LG('vuelo', 'flight')) + LG('-con-fases.csv', '-with-phases.csv'), URL.createObjectURL(new Blob([filas.join('\n')], { type: 'text/csv' })));
  });
  $('#anv-guardar').addEventListener('click', function () {
    if (!D || !D.alt) { aviso(LG('Para comparar hace falta una columna de altura.', 'To compare you need an altitude column.')); return; }
    var nombre = $('#anv-nombre').value.trim() || LG('Vuelo ', 'Flight ') + (vuelos.length + 1);
    vuelos.push({ nombre: nombre, t: D.t.slice(), alt: D.alt.suave.map(function (a) { return a - D.info.suelo; }), tSuelta: D.info.tSuelta, vBaja: D.info.vBaja, color: VUELO_COL[vuelos.length % VUELO_COL.length] });
    if (vuelos.length > 5) vuelos.shift();
    listaVuelos(); aviso(LG('«', '“') + nombre + LG('» añadido a la comparación (', '” added to the comparison (') + vuelos.length + ').');
  });
  function listaVuelos() {
    $('.anv-vuelos').innerHTML = vuelos.length ? vuelos.map(function (v, i) {
      return '<li style="--c:' + v.color + '"><b>' + v.nombre.replace(/</g, '&lt;') + '</b> · ' + fmt(v.vBaja) + ' m/s <button type="button" data-quita="' + i + LG('" aria-label="Quitar">✕</button></li>', '" aria-label="Remove">✕</button></li>');
    }).join('') : LG('<li class="vacio">Aún no hay vuelos guardados.</li>', '<li class="vacio">No saved flights yet.</li>');
    $$('[data-quita]').forEach(function (b) { b.addEventListener('click', function () { vuelos.splice(+b.dataset.quita, 1); vuelos.forEach(function (v, i) { v.color = VUELO_COL[i]; }); listaVuelos(); dibuja(); }); });
    if (modo === 'comparar') dibuja();
  }

  // ratón: tooltip y zoom arrastrando
  function pos(e) { var r = cv.getBoundingClientRect(); var p = e.touches ? e.touches[0] : e; return { x: p.clientX - r.left, y: p.clientY - r.top }; }
  cv.addEventListener('mousemove', function (e) { raton = pos(e); dibuja(); });
  cv.addEventListener('mouseleave', function () { raton = null; arrastre = null; dibuja(); });
  cv.addEventListener('mousedown', function (e) { if (modo === 'tiempo' && GEO && GEO.X) { arrastre = pos(e).x; } });
  cv.addEventListener('mouseup', function (e) {
    if (arrastre === null || !GEO || !GEO.X) { arrastre = null; return; }
    var x = pos(e).x, a = Math.min(x, arrastre), b = Math.max(x, arrastre);
    arrastre = null;
    if (b - a > 12) {
      var m = GEO.m, inv = function (px) { return GEO.tA + (px - m.l) / (GEO.W - m.l - m.r) * (GEO.tB - GEO.tA); };
      zoom = [Math.max(D.t[0], inv(a)), Math.min(D.t[D.n - 1], inv(b))];
    }
    dibuja();
  });
  cv.addEventListener('dblclick', function () { zoom = null; dibuja(); });
  cv.addEventListener('touchstart', function (e) { raton = pos(e); dibuja(); }, { passive: true });
  cv.addEventListener('touchmove', function (e) { raton = pos(e); dibuja(); }, { passive: true });
  window.addEventListener('resize', dibuja);

  listaVuelos();
  ponModo('tiempo');
})();
