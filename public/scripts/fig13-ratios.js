/* Fig. 13, section #ratios: how the chaos map changes with the pendulum's proportions.
   Nothing about the pendulum is computed here. The maps were computed on Kaggle by tools/fig13/kaggle_ratio_study.py and painted by
   notes/fig13/ratio-study/paint.py. The pictures and maps.json live in Cloudflare R2 and arrive through the Worker under /r2/
   (notes/fig13/ratio-study/r2_store.py); data/fig13/ratios/index.json in the repository holds each file's size and SHA-256, and every
   file is checked against it before it is used. maps.json holds every number shown (coefficients, thresholds, the streak
   angle, the chaotic share, the watch). The overlays are drawn from those stored numbers with the formulas of the lecture note:
   energy K = (B p1^2 - 2 C p1 p2 + A p2^2) / (2 (A B - C^2)), fold-through border K = (p1 + p2)^2 / (2 I_f).
   Nothing reacts to the pointer passing over the figures: only the sliders change them, and the words below a figure are
   rewritten at most four times a second. Test hook: window.__fig13ratios. */
(function () {
  'use strict';
  var root = document.getElementById('ratios'); if (!root) return;
  var INDEX = (window.I18N_ROOT || '../') + 'data/fig13/ratios/index.json', R2 = '/r2/', files = {}, pics = {};
  /* mu and lam: nine values from 1/4 to 4 in factors of sqrt 2; the file names carry them as Python's '{:g}' writes them (6 digits) */
  var GRID = [-4, -3, -2, -1, 0, 1, 2, 3, 4].map(function (k) { return Math.pow(2, k / 2); }), MID = 4, FACT = [0.5, 0.75, 1, 1.5, 2];
  var GLAB = ['1/4', '1/(2√2)', '1/2', '1/√2', '1', '√2', '2', '2√2', '4'];
  var TAU = ['half', 'default', 'x4'], OFF = ['1e-6', '1e-4'];
  var byName = {}, store = null;
  var st = { mu: MID, lam: MID, tau: 1, off: 1, m: 2, l: 2, g: 2 };
  var lastSay = 0, sayTimer = 0, shown = { nat: '', si: '' };

  function fmt(x, d) { return (Math.round(x * Math.pow(10, d)) / Math.pow(10, d)).toFixed(d); }
  function gname(x) { return String(Number(x.toPrecision(6))); }
  /* a grid ratio as the reader says it (1/√2, 2√2, ...); other numbers (the SI factors) as before */
  function frac(x) {
    for (var i = 0; i < GRID.length; i++) if (Math.abs(x / GRID[i] - 1) < 1e-5) return GLAB[i];
    return x === 0.75 ? '3/4' : String(x);
  }
  function q(fig, sel) { return fig.querySelector(sel); }

  function natName() {
    if (st.tau !== 1) return st.tau === 0 ? 'nat-tau-half' : 'nat-tau-x4';
    if (st.off !== 1) return 'nat-offset-1e-6';
    return 'nat-mu' + gname(GRID[st.mu]) + '-lam' + gname(GRID[st.lam]);
  }
  function siName() {
    if (st.m !== 2) return 'si-m' + FACT[st.m];
    if (st.l !== 2) return 'si-l' + FACT[st.l];
    if (st.g !== 2) return 'si-g' + FACT[st.g];
    return 'si-default';
  }

  /* Overlay: drawn in the 1280 x 720 box of the picture, from the stored coefficients. */
  function px(mp, x, y) { return [(x / mp.x_half + 1) * 640, (1 - y / mp.y_half) * 360]; }
  /* the two fold lines on the axes p1, p2: p1 = k p2 with (B I_f - det) k^2 - 2 (C I_f + det) k + (A I_f - det) = 0 */
  function siDirs(mp) {
    var A = mp.A, B = mp.B, C = mp.C, det = A * B - C * C, If = mp.I_f, a2 = B * If - det, a1 = -2 * (C * If + det), a0 = A * If - det,
      disc = Math.sqrt(a1 * a1 - 4 * a2 * a0);
    return [(-a1 - disc) / (2 * a2), (-a1 + disc) / (2 * a2)].map(function (kk) { var n = Math.hypot(kk, 1); return [kk / n, 1 / n]; });
  }
  function drawOverlay(fig, mp) {
    var svg = q(fig, 'svg'), out = '';
    var T = mp.thresholds, A = mp.A, B = mp.B, C = mp.C, det = A * B - C * C;
    for (var k = 0; k < 3; k++) {
      var d = '';
      for (var i = 0; i <= 180; i++) {
        var ph = i / 180 * 2 * Math.PI, c = Math.cos(ph), s = Math.sin(ph), r, xy;
        if (mp.family === 'nat') { r = Math.sqrt(T[k]); xy = px(mp, r * c, r * s); }
        else { r = Math.sqrt(2 * T[k] * det / (B * c * c - 2 * C * c * s + A * s * s)); xy = px(mp, r * c, r * s); }
        d += (i ? 'L' : 'M') + fmt(xy[0], 1) + ' ' + fmt(xy[1], 1);
      }
      out += '<path d="' + d + 'Z" fill="none" stroke="#fff6ea" stroke-width="2" stroke-dasharray="' + (k === 1 ? '8 6' : 'none') + '" opacity=".85"/>';
    }
    /* the two fold-through lines: very hard kicks fold the elbow through beyond them */
    var dirs = [];
    if (mp.family === 'nat') {
      var al = mp.alpha_deg * Math.PI / 180; dirs = [[Math.cos(al), Math.sin(al)], [Math.cos(al), -Math.sin(al)]];
    } else {
      dirs = siDirs(mp);
    }
    var R = 3 * Math.max(mp.x_half, mp.y_half);
    dirs.forEach(function (u) {
      var a = px(mp, -R * u[0], -R * u[1]), b = px(mp, R * u[0], R * u[1]);
      out += '<line x1="' + fmt(a[0], 1) + '" y1="' + fmt(a[1], 1) + '" x2="' + fmt(b[0], 1) + '" y2="' + fmt(b[1], 1) + '" stroke="#8ce6ff" stroke-width="2" opacity=".9"/>';
    });
    svg.innerHTML = out;
    svg.dataset.drawn = mp.name;
  }

  function readout(fig, rows) {
    q(fig, '.rat__read').innerHTML = rows.map(function (r) { return '<div><dt>' + r[0] + '</dt><dd>' + r[1] + '</dd></div>'; }).join('');
  }

  function sayNat(mp) {
    var mu = mp.mu, lam = mp.lam, s = '';
    if (mp.name.indexOf('nat-mu') === 0) {
      s = mu === 1 && lam === 1 ? _t('Equal rods, the pendulum of the rest of this page, drawn on spin and fold axes.') + ' ' :
        (mu === 1 ? _t('The lower rod is as heavy as the upper') : mu > 1 ? _t('The lower rod is {x} times as heavy as the upper', { x: frac(mu) }) : _t('The lower rod is {x} as heavy as the upper', { x: frac(mu) })) + ' ' +
        (lam === 1 ? _t('and as long.') : lam > 1 ? _t('and {x} times as long.', { x: frac(lam) }) : _t('and {x} as long.', { x: frac(lam) })) + ' ';
      s += _t('Folded, the pendulum keeps {p} % of its straight moment of inertia, so the lines stand at {a}°.', { p: fmt(mp.I_f / mp.I_s * 100, 1), a: fmt(mp.alpha_deg, 1) }) + ' ';
      s += _t('Of all the strikes in this window, {p} % are chaotic.', { p: fmt(mp.chaotic_share * 100, 1) });
    } else if (mp.name === 'nat-offset-1e-6') {
      s = _t('Equal rods, with the twin 100 times closer (1e-6 rad). The twins now need longer to part, so the dark ground grows at the edges of the bright band: {p} % chaotic. The chaos is the same; the measure sees less of it in the same watch.', { p: fmt(mp.chaotic_share * 100, 1) });
    } else {
      s = _t('Equal rods, watched for τ = {w} instead of 20.87.', { w: fmt(mp.watch, 2) }) + ' ' + (mp.name === 'nat-tau-x4' ? _t('A longer watch gives slow chaos time to show: {p} % chaotic.', { p: fmt(mp.chaotic_share * 100, 1) }) : _t('A shorter watch hides the slowest chaos: {p} % chaotic.', { p: fmt(mp.chaotic_share * 100, 1) }));
    }
    return s;
  }
  function saySi(mp) {
    var s;
    if (mp.name === 'si-default') s = _t('Two rods of 1 kg and 1 m under 9.8 m/s²: the sheet at the top of the page.') + ' ';
    else if (mp.name.indexOf('si-m') === 0) s = _t('Both rods weigh {m} kg. Same shape, same motion; only the push for a given motion scales with the mass.', { m: mp.m1 }) + ' ';
    else if (mp.name.indexOf('si-l') === 0) s = _t('Both rods are {l} m long. Same shape; the motion is larger, and slower by √(l/1 m).', { l: mp.l1 }) + ' ';
    else s = _t('Gravity is {g} m/s². Same shape; the pendulum\'s clock runs √(g/9.8) times as fast.', { g: fmt(mp.g, 2) }) + ' ';
    return s + _t('Watched for 6.67 s, which is {w} in the pendulum\'s own time units √(l/g); {p} % of the window is chaotic.', { w: fmt(mp.watch * Math.sqrt(mp.g / mp.l1), 2), p: fmt(mp.chaotic_share * 100, 1) });
  }

  function render(force) {
    if (!store) return;
    var nat = document.getElementById('rat-nat'), si = document.getElementById('rat-si');
    var a = byName[natName()], b = byName[siName()];
    [[nat, a, 'nat'], [si, b, 'si']].forEach(function (t) {
      var fig = t[0], mp = t[1];
      if (!mp) return;
      var img = q(fig, 'img');
      if (shown[t[2]] !== mp.name) { shown[t[2]] = mp.name; drawOverlay(fig, mp); showPic(fig, img, t[2], mp.name); }
    });
    /* the slider's coloured fill up to its thumb (sim.css reads --p; these sliders are not Sim.slider, so it is set here) */
    ['rat-mu', 'rat-lam', 'rat-tau', 'rat-off', 'rat-m', 'rat-l', 'rat-g'].forEach(function (id) {
      var el = document.getElementById(id); el.style.setProperty('--p', 100 * (el.value - el.min) / (el.max - el.min) + '%');
    });
    /* slider labels follow at once; the longer words at most four times a second */
    document.querySelector('output[for="rat-mu"]').textContent = frac(GRID[st.mu]);
    document.querySelector('output[for="rat-lam"]').textContent = frac(GRID[st.lam]);
    document.querySelector('output[for="rat-tau"]').textContent = ['10.43', '20.87', '83.48'][st.tau];
    document.querySelector('output[for="rat-off"]').textContent = OFF[st.off];
    document.querySelector('output[for="rat-m"]').textContent = FACT[st.m] + ' kg';
    document.querySelector('output[for="rat-l"]').textContent = FACT[st.l] + ' m';
    document.querySelector('output[for="rat-g"]').textContent = fmt(9.8 * FACT[st.g], 2);
    var now = performance.now();
    clearTimeout(sayTimer);
    if (force || now - lastSay >= 250) { words(a, b); lastSay = now; }
    else sayTimer = setTimeout(function () { words(a, b); lastSay = performance.now(); }, 250 - (now - lastSay));
  }
  function words(a, b) {
    var nat = document.getElementById('rat-nat'), si = document.getElementById('rat-si');
    if (a) {
      readout(nat, [['μ, λ', frac(a.mu) + ', ' + frac(a.lam)], [_t('streak angle α'), fmt(a.alpha_deg, 1) + '°'],
        [_t('energies (m₁gl₁)'), a.thresholds.map(function (x) { return fmt(x, 2); }).join(', ')], [_t('chaotic'), fmt(a.chaotic_share * 100, 1) + ' %'],
        [_t('watch τ'), fmt(a.watch, 2)], [_t('shear C/B'), fmt(a.C / a.B, 3)]]);
      q(nat, '.rat__say').textContent = sayNat(a);
    }
    if (b) {
      readout(si, [['m, l, g', b.m1 + ' kg, ' + b.l1 + ' m, ' + fmt(b.g, 2) + ' m/s²'], [_t('fold lines'), siDirs(b).map(function (u) { return fmt(Math.atan2(u[1], u[0]) * 180 / Math.PI, 1) + '°'; }).join(', ') + ' ' + _t('from p₁ (±{a}° on spin and fold axes)', { a: fmt(b.alpha_deg, 1) })],
        [_t('energies (J)'), b.thresholds.map(function (x) { return fmt(x, 1); }).join(', ')], [_t('chaotic'), fmt(b.chaotic_share * 100, 1) + ' %'],
        [_t('watch'), '6.67 s = ' + fmt(b.watch * Math.sqrt(b.g / b.l1), 2) + ' √(l/g)'], [_t('steps'), String(b.steps)]]);
      q(si, '.rat__say').textContent = saySi(b);
    }
  }

  function note(fig, text) { q(fig, '.rat__note').textContent = text; }
  function bind(id, key, fig, onMove) {
    var el = document.getElementById(id);
    el.addEventListener('input', function () { st[key] = +el.value; onMove(key); render(false); });
    /* a key press fires 'change' at every step, so 'change' keeps the four-a-second limit too; the last words follow within 250 ms */
    el.addEventListener('change', function () { render(false); });
  }
  function setVal(id, key, v) { st[key] = v; document.getElementById(id).value = v; }
  function natMove(key) {
    var fig = document.getElementById('rat-nat');
    if ((key === 'tau' && st.tau !== 1) || (key === 'off' && st.off !== 1)) {
      var moved = st.mu !== MID || st.lam !== MID || (key === 'tau' ? st.off !== 1 : st.tau !== 1);
      setVal('rat-mu', 'mu', MID); setVal('rat-lam', 'lam', MID);
      if (key === 'tau') setVal('rat-off', 'off', 1); else setVal('rat-tau', 'tau', 1);
      note(fig, moved ? _t('Other watch times and offsets were computed for equal rods only: μ and λ went back to 1.') : '');
    } else if ((key === 'mu' || key === 'lam') && (st.tau !== 1 || st.off !== 1)) {
      setVal('rat-tau', 'tau', 1); setVal('rat-off', 'off', 1);
      note(fig, _t('Other proportions were computed at the standard watch and offset: those went back to 20.87 and 1e-4.'));
    } else note(fig, '');
    var dis = st.tau !== 1 || st.off !== 1;
    q(fig, '#rat-mu').parentNode.classList.toggle('is-off', dis); q(fig, '#rat-lam').parentNode.classList.toggle('is-off', dis);
  }
  function siMove(key) {
    var fig = document.getElementById('rat-si'), others = ['m', 'l', 'g'].filter(function (k) { return k !== key && st[k] !== 2; });
    others.forEach(function (k) { setVal('rat-' + k, k, 2); });
    note(fig, others.length ? _t('One knob at a time was computed: {what} went back.', { what: others.map(function (k) { return k === 'm' ? _t('the mass') : k === 'l' ? _t('the length') : _t('gravity'); }).reduce(function (a, b) { return _t('{a} and {b}', { a: a, b: b }); }) }) : '');
  }

  /* one stored file from R2, checked against the SHA-256 and size of the index before use */
  function verified(rel) {
    var f = files[rel];
    if (!f) return Promise.reject(new Error('not in the index: ' + rel));
    return fetch(R2 + f.key).then(function (r) { if (!r.ok) throw new Error(rel + ': HTTP ' + r.status); return r.arrayBuffer(); })
      .then(function (buf) {
        if (buf.byteLength !== f.size) throw new Error(rel + ': size ' + buf.byteLength + ', index ' + f.size);
        return crypto.subtle.digest('SHA-256', buf).then(function (d) {
          var hex = Array.prototype.map.call(new Uint8Array(d), function (x) { return ('0' + x.toString(16)).slice(-2); }).join('');
          if (hex !== f.sha256) throw new Error(rel + ': SHA-256 differs from the index');
          return buf;
        });
      });
  }
  function showPic(fig, img, which, name) {
    if (!pics[name]) pics[name] = verified('pictures/' + name + '.webp').then(function (buf) {
      return URL.createObjectURL(new Blob([buf], { type: 'image/webp' }));
    });
    pics[name].then(function (u) { if (shown[which] === name) { img.src = u; img.dataset.map = name; } })
      .catch(function (err) { console.error(err); delete pics[name]; if (shown[which] === name) { img.removeAttribute('src'); delete img.dataset.map; note(fig, _t('This stored map could not be loaded or did not match its fingerprint.')); } });
  }

  function start() {
    if (store) return;
    fetch(INDEX).then(function (r) { return r.json(); }).then(function (ix) {
      ix.files.forEach(function (f) { files[f.file] = f; });
      return verified('maps.json');
    }).then(function (buf) { return JSON.parse(new TextDecoder().decode(buf)); }).then(function (j) {
      store = j; j.maps.forEach(function (m) { byName[m.name] = m; });
      bind('rat-mu', 'mu', 'nat', natMove); bind('rat-lam', 'lam', 'nat', natMove); bind('rat-tau', 'tau', 'nat', natMove); bind('rat-off', 'off', 'nat', natMove);
      bind('rat-m', 'm', 'si', siMove); bind('rat-l', 'l', 'si', siMove); bind('rat-g', 'g', 'si', siMove);
      render(true);
    }).catch(function (err) { console.error(err);
      ['rat-nat', 'rat-si'].forEach(function (id) { q(document.getElementById(id), '.rat__note').textContent = _t('The stored maps could not be loaded.'); });
    });
  }
  /* the scale under each slider: a tick at every stop, the value written at the labelled ones (static, from the lists above);
     a tap on a written value moves the slider there, as dragging would. Nothing here reacts to the pointer merely passing. */
  var SCALE = {
    'rat-mu': GLAB.map(function (t, i) { return i % 2 ? '' : t; }), 'rat-lam': GLAB.map(function (t, i) { return i % 2 ? '' : t; }),
    'rat-tau': ['10.43', '20.87', '83.48'], 'rat-off': OFF,
    'rat-m': FACT.map(function (x, i) { return i % 2 ? '' : x + ' kg'; }), 'rat-l': FACT.map(function (x, i) { return i % 2 ? '' : x + ' m'; }),
    'rat-g': FACT.map(function (x, i) { return i % 2 ? '' : fmt(9.8 * x, 2); })
  };
  Object.keys(SCALE).forEach(function (id) {
    var el = document.getElementById(id), box = el && el.parentNode.querySelector('.rat__scale'); if (!box) return;
    var L = SCALE[id], n = L.length, html = '';
    L.forEach(function (t, i) { html += '<span style="left:' + fmt(100 * i / (n - 1), 3) + '%"></span>'; });
    L.forEach(function (t, i) { if (t) html += '<b data-i="' + i + '" class="' + (i === 0 ? 'is-start' : i === n - 1 ? 'is-end' : '') + '" style="left:' + fmt(100 * i / (n - 1), 3) + '%">' + t + '</b>'; });
    box.innerHTML = html;
    box.addEventListener('click', function (e) {
      var b = e.target.closest('b'); if (!b || el.disabled) return;
      el.value = b.dataset.i; el.dispatchEvent(new Event('input', { bubbles: true })); el.dispatchEvent(new Event('change', { bubbles: true }));
    });
  });

  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) { if (es.some(function (e) { return e.isIntersecting; })) { io.disconnect(); start(); } }, { rootMargin: '600px' });
    io.observe(root);
  } else start();

  window.__fig13ratios = { state: st, files: function () { return files; }, store: function () { return store; }, shown: shown, natName: natName, siName: siName,
    set: function (k, v) { var id = 'rat-' + k; document.getElementById(id).value = v; document.getElementById(id).dispatchEvent(new Event('input')); document.getElementById(id).dispatchEvent(new Event('change')); } };
})();
