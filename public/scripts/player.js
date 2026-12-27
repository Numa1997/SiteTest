/* Numa Koudsie · the shared player of stored figures
   A page plays stored data through one "play sheet" (tools/sims/<name>.play.json, turned into scripts/sheets/<name>.js by
   tools/sims/wire_page.py). The sheet says which control feeds which stored axis, which stored array supplies which quantity
   and how columns combine; this file holds no code of any one figure. docs/scripts/player.md has the whole contract.

   In the wired page:
     Sim.play.ready(redraw)     true when the files of the controls' present values are loaded; otherwise loads them and calls
                                redraw, and on a missing or altered file empties the figure and says so
     Sim.play.get(name, extra)  a quantity at the controls' present values; extra gives the free axes, e.g. { m: 2 } */
(function (root) {
    'use strict';
    var Sim = root.Sim || (root.Sim = {});

    /* one stored file: 4 bytes of label, uint32 header length, a JSON header naming the arrays, then the arrays */
    var TYPES = { float64: Float64Array, float32: Float32Array, int16: Int16Array, int32: Int32Array, uint16: Uint16Array, uint8: Uint8Array };
    function unpack(buf) {
        var n = new DataView(buf).getUint32(4, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 8, n)));
        var out = {}, off = 8 + n;
        out._head = { data: head };   /* the header's own numbers, for a page that needs them (Fig. 8) */
        /* a header without "arrays" describes the one array that follows, named by its "kind"; an "offset" counts from the first
           byte after the header (some files pad their arrays to 8 bytes), otherwise the arrays follow one another */
        (head.arrays || [{ name: head.kind, shape: head.shape, dtype: head.dtype }]).forEach(function (a) {
            var T = TYPES[a.dtype || 'float64'], len = a.shape.reduce(function (p, q) { return p * q; }, 1);
            var at = a.offset === undefined ? off : 8 + n + a.offset;
            out[a.name] = { data: new T(buf.slice(at, at + len * T.BYTES_PER_ELEMENT)), shape: a.shape, scale: a.scale || 1 };
            off = at + len * T.BYTES_PER_ELEMENT;
        });
        return out;
    }
    function fileName(pattern, state) {
        return pattern.replace(/\{(\w+)(?::(\d+))?\}/g, function (m, key, width) { var s = String(state[key]); while (width && s.length < +width) s = '0' + s; return s; });
    }
    /* keys worked out from a control, for data split into files by ranges of it: the start of the range holding the value */
    function derive(sheet, state) {
        (sheet.derive || []).forEach(function (d) {
            state[d.key] = Math.min(d.max, d.min + d.step * Math.floor((state[d.of] - d.min) / d.step + 1e-9));
        });
        return state;
    }
    function axis(sheet, key) {
        for (var i = 0; i < sheet.controls.length; i++) if (sheet.controls[i].key === key) return sheet.controls[i];
        return sheet.axes[key];
    }
    /* a quantity: the stored array, indexed by its axes in order; a periodic axis wraps */
    function lookup(sheet, tables, name, state) {
        var q = sheet.quantities[name], t = tables[fileName(sheet.files[q.file], state)][q.array], at = 0;
        for (var i = 0; i < q.index.length; i++) {
            var a = axis(sheet, q.index[i]), n = t.shape[i], k = Math.round((state[q.index[i]] - a.min) / a.step);
            if (a.periodic) k = ((k % n) + n) % n;
            if (!(k >= 0 && k < n)) throw new Error(name + ': ' + q.index[i] + ' = ' + state[q.index[i]] + ' is outside the stored grid');
            at = at * n + k;
        }
        return t.data[at] * t.scale;
    }
    /* the small fixed list of ways values combine */
    var OPS = {
        lookup: function (s, t, c, state) { return lookup(s, t, c.of, state); },
        scale: function (s, t, c, state) { return lookup(s, t, c.of, state) * Math.pow(state[c.by], c.power || 1); },
        intensity: function (s, t, c, state) { var x = Math.cos(Math.PI * lookup(s, t, c.of, state) / state[c.by]); return x * x; },
        shift: function (s, t, c, state) {
            var moved = {}; for (var k in state) moved[k] = state[k];
            moved[c.axis] = state[c.axis] - state[c.by] * (c.factor === undefined ? 1 : c.factor);
            return lookup(s, t, c.of, moved);
        },
        sum: function (s, t, c, state) {
            var a = axis(s, c.over), one = {}, total = 0; for (var k in state) one[k] = state[k];
            for (var i = 0; i < a.count; i++) { one[c.over] = a.min + i * a.step; total += lookup(s, t, c.of, one); }
            return total;
        }
    };
    function value(sheet, tables, column, state) { return OPS[column.op || 'lookup'](sheet, tables, column, state); }
    var core = { unpack: unpack, derive: derive, fileName: fileName, lookup: lookup, value: value };
    if (typeof module !== 'undefined' && module.exports) { module.exports = core; return; }

    var T = root.T || function (s) { return s; };
    var sheet = null, tables = {}, loading = {}, store = null, woken = false;

    function el(id) { return document.getElementById(id); }
    /* a control may be a slider the reader can remove (Fig. 6's wave cards): it then holds no value. A "text" control holds a name
       (Fig. 8's shape), which goes into the file name as it is */
    function state() { var s = {}; sheet.controls.forEach(function (c) { var e = el(c.input); if (e) s[c.key] = c.text ? e.value : +e.value; }); return derive(sheet, s); }
    function files(s) { return Object.keys(sheet.files).map(function (k) { return fileName(sheet.files[k], s); }); }
    function figure() { return document.querySelector(sheet.figure); }
    function load(name) {
        if (!loading[name]) loading[name] = store.then(function (gen) { return gen.file(name); }).then(function (buf) { return (tables[name] = unpack(buf)); });
        return loading[name];
    }
    /* while the files of the present settings are not here (on their way, or refused), neither the picture nor the panel may keep
       the numbers of other settings: the figure's canvases are cleared, the readouts show a dash, the panel's numbers go empty
       (the sliders themselves stay where they are). What was emptied is put back before the page draws again, so that numbers the redraw
       does not set (the clock's) are not lost. */
    var shown = false, saved = null, refused = '', waiting = 0, turn = 0;
    function empty(why) {
        if (!book) return;
        var keep = {};
        Object.keys(book.vars).forEach(function (n) {
            var v = book.vars[n];
            if (typeof v.data === 'number') { keep[n] = v.data; book.set(n, NaN); }
            else if (v.data && v.data.fill && typeof v.data[0] === 'number') { keep[n] = v.data.slice(); v.data.fill(NaN); book.touch(n); }
        });
        saved = saved || keep;
        book.set('files', why);
    }
    function restore() {
        if (!saved) return;
        Object.keys(saved).forEach(function (n) {
            var v = book.vars[n];
            if (typeof saved[n] === 'number') book.set(n, saved[n]);
            else if (v.data.length === saved[n].length) { v.data.set(saved[n]); book.touch(n); }
        });
        saved = null;
    }
    function clear(message, why) {
        shown = false;
        Array.prototype.forEach.call(figure().querySelectorAll('.stage__canvas canvas'), function (c) {
            var g = c.getContext('2d'); if (!g) return;
            g.save(); g.setTransform(1, 0, 0, 1, 0, 0); g.clearRect(0, 0, c.width, c.height); g.restore();
        });
        sheet.blank.empty.forEach(function (id) { el(id).textContent = ''; });
        sheet.blank.dash.forEach(function (id) { el(id).textContent = '—'; });
        el(sheet.blank.message).textContent = message;
        empty(why);
    }
    function blank(err, names) {
        refused = names.join();
        clear(T('No stored data: nothing is drawn.'), T('a stored file is missing or altered'));
        root.SimData.fail(figure(), err.message);
    }
    /* the data panel names the run and the files every number on the page is read from */
    var book = null;
    function group(d) {
        book = d;
        d.var('run', [], 'str', { symbol: 'run', long_name: 'the stored run the numbers of this page are read from', computed_in: 'scripts/player.js', source: 'Computed on Kaggle, stored in Cloudflare R2.' });
        d.var('files', [], 'str', { symbol: 'files', long_name: 'the stored files read for these settings, checked by SHA-256', computed_in: 'scripts/player.js', source: 'A file whose size or SHA-256 differs is refused.' });
        return { title: T('Stored data'), vars: ['run', 'files'] };
    }
    function name(names) {
        store.then(function (gen) { if (book) { book.set('run', gen.url('')); book.set('files', names.join(', ')); } });
    }

    var play = Sim.play = {
        sheet: function (s) {
            sheet = s; store = root.SimData.open(s.sim, { format: s.format, host: document.querySelector(s.figure) });
            store.catch(function () {});
            if (s.finder) play.finder();
        },
        ready: function (redraw) {
            var names = files(state());
            if (names.every(function (n) { return tables[n]; })) {
                if (refused) { refused = ''; var p = figure().querySelector('.simdata-fail'); if (p) p.remove(); }
                restore();
                shown = true;
                name(names);
                return true;
            }
            if (redraw && refused !== names.join()) {
                if (refused) { refused = ''; var q = figure().querySelector('.simdata-fail'); if (q) q.remove(); }
                /* a file that takes longer than a blink: empty the figure while it is on its way */
                var mine = turn;
                if (!waiting) waiting = setTimeout(function () {
                    waiting = 0;
                    if (!files(state()).every(function (n) { return tables[n]; }) && refused !== files(state()).join())
                        clear(T('Loading stored data…'), T('loading'));
                }, 300);
                Promise.all(names.map(load)).then(function () {
                if (mine !== turn || files(state()).join() !== names.join()) return;
                redraw();
                /* the data panel read the page before the numbers had arrived: one slider event makes it read again */
                if (!woken && el(sheet.controls[0].input)) { woken = true; el(sheet.controls[0].input).dispatchEvent(new Event('input', { bubbles: true })); }
                }, function (err) { if (mine === turn && files(state()).join() === names.join() && refused !== names.join()) blank(err, names); });
            } else if (refused && refused === names.join()) {
                /* a page's draw() may have painted something since: keep it empty */
                sheet.blank.dash.forEach(function (id) { el(id).textContent = '—'; });
            }
            return false;
        },
        /* the reader's own input takes the place of the stored one (Fig. 8's drawing): what was emptied is put back, the note of a
           refused or slow file goes, and a file still on its way may no longer clear the figure */
        own: function () {
            turn++; refused = ''; shown = true;
            clearTimeout(waiting); waiting = 0;
            restore();
            var p = sheet && figure().querySelector('.simdata-fail'); if (p) p.remove();
            if (sheet) el(sheet.blank.message).textContent = '';
        },
        /* true while the figure holds no checked data (on its way, or refused) */
        missing: function () { return !!sheet && !shown; },
        group: group,
        get: function (q, extra) {
            var s = state(); for (var k in extra || {}) s[k] = extra[k];
            return lookup(sheet, tables, q, s);
        },
        state: state,
        /* a whole stored array of the present files, for lines that index it themselves */
        table: function (file, array) { return tables[fileName(sheet.files[file], state())][array].data; },
        /* checks that compare a stored table, blended between its entries, with the direct formula: the stated error is allowed */
        loose: function (checks, tol) {
            Object.keys(tol).forEach(function (n) {
                var f = checks[n];
                checks[n] = function (i) { var r = f(i); if (r) r.tol = tol[n]; return r; };
            });
        },
        finder: function () {
            var f = sheet.finder, keys = sheet.controls.map(function (c) { return c.key; });
            function at(v) { var s = {}; keys.forEach(function (k, i) { s[k] = v[i]; }); return s; }
            function filesAt(b) { var s = state(); s[f.outer] = b; return files(s).filter(function (n) { return f.files.some(function (k) { return fileName(sheet.files[k], s) === n; }); }); }
            Sim.finder({
                after: document.querySelector(f.after), file: f.name, store: store, outer: f.outer, files: filesAt,
                open: function (b) { var s = state(); s[f.outer] = b; return Promise.all(files(s).map(load)); },
                params: sheet.controls.map(function (c) { return { key: c.key, symbol: c.symbol, unit: c.unit, min: c.min, max: c.max, step: c.step, current: function () { return +el(c.input).value; } }; }),
                columns: f.columns.map(function (c) {
                    var q = sheet.quantities[c.of], stored = (c.op || 'lookup') === 'lookup' ? sheet.files[q.file].replace(/\{(\w+):(\d+)\}/g, function (m, k, w) { return new Array(+w + 1).join('N'); }) : null;
                    return { key: c.key, symbol: c.symbol, unit: c.unit, digits: c.digits, stored: stored, how: c.how, get: function (ctx, v) { return value(sheet, tables, c, at(v)); } };
                }),
                pick: function (o) {
                    sheet.controls.forEach(function (c) { var i = el(c.input); i.value = o[c.key]; i.dispatchEvent(new Event('input', { bubbles: true })); });
                    el(sheet.finder.scroll).scrollIntoView({ behavior: 'smooth', block: 'center' });
                }
            });
        }
    };
})(typeof window !== 'undefined' ? window : globalThis);
