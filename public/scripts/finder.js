/* Numa Koudsie · data finder
   Look up and download the stored numbers of a figure by ranges of its parameters. It reads the figure's stored files only:
   each column either takes a number straight from a file or does one stated operation on stored numbers. Nothing is fetched
   until a button needs it. docs/scripts/finder.md has the whole contract.

   Sim.finder({
     after:   element the finder is placed after
     file:    'fig3-double-slit'                     base name of the CSV
     store:   promise of a SimData generation        for the run's address and every file's SHA-256
     outer:   'b'                                    the parameter whose value picks the files (one set per value)
     files:   function (outerValue) → [file names]
     open:    function (outerValue) → promise of the loaded tables (ctx)
     params:  [{ key, symbol, name, unit, min, max, step, current: function () → number }]
     columns: [{ key, symbol, unit, digits, stored: 'geom_bNN.bin' | null, how: 'formula' for a derived one,
                 get: function (ctx, v) → number }]  v: the parameters' values in the order of params
     pick:    function ({ key: value })              a row was chosen: set the figure to it
   })
   Rows run with the outer parameter slowest, then the others in the order of params, the last fastest. */
(function () {
    'use strict';
    var Sim = window.Sim || (window.Sim = {});
    var PAGE = 25, CSV_MAX = 200000;

    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
    function grouped(n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '\u202f'); }
    function tidy(x) { return Math.round(x * 1e6) / 1e6; }
    function show(x, digits) { return isFinite(x) ? x.toFixed(digits) : '—'; }

    Sim.finder = function (opts) {
        var T = window.T || function (s, v) { return v ? s.replace(/\{(\w+)\}/g, function (m, k) { return k in v ? v[k] : m; }) : s; };
        var params = opts.params, cols = opts.columns;
        var outer = params.map(function (p) { return p.key; }).indexOf(opts.outer);
        var order = [outer].concat(params.map(function (p, i) { return i; }).filter(function (i) { return i !== outer; }));
        var query = null, token = 0, page = 0;

        /* ---------- the form ---------- */
        var box = el('section', 'finder'); box.setAttribute('aria-labelledby', 'finder-title');
        box.appendChild(el('p', 'finder__kicker', T('Stored data')));
        var h = el('h2', 'finder__title', T('Data finder')); h.id = 'finder-title'; box.appendChild(h);
        box.appendChild(el('p', 'finder__lede', T('Choose a range for each setting, count the matching rows, then list or download them. Click a row to set the figure to it.')));
        var form = el('form', 'finder__form'); box.appendChild(form);

        function num(label, min, max, step, value) {
            var i = el('input'); i.type = 'number'; i.inputMode = 'decimal'; i.min = min; i.max = max; i.step = step; if (value !== null) i.value = value;
            i.setAttribute('aria-label', label); i.dir = 'ltr'; return i;
        }
        function row(title, unit) {
            var r = el('div', 'finder__row'), k = el('span', 'finder__name');
            k.appendChild(el('span', 'finder__sym', title)); if (unit) k.appendChild(el('span', 'finder__unit', unit));
            r.appendChild(k); form.appendChild(r); return r;
        }
        function range(r, a, b) {
            var f = el('label', 'finder__bound'); f.appendChild(el('span', null, T('from'))); f.appendChild(a); r.appendChild(f);
            var t = el('label', 'finder__bound'); t.appendChild(el('span', null, T('to'))); t.appendChild(b); r.appendChild(t);
        }
        var inputs = params.map(function (p) {
            var r = row(p.symbol, p.unit), a = num(p.symbol + ' ' + T('from'), p.min, p.max, p.step, p.min), b = num(p.symbol + ' ' + T('to'), p.min, p.max, p.step, p.max);
            range(r, a, b); return [a, b];
        });
        var fr = row(T('Result'), ''), sel = el('select');
        sel.setAttribute('aria-label', T('Result to filter by'));
        var none = el('option', null, T('any')); none.value = ''; sel.appendChild(none);
        cols.forEach(function (c, i) { var o = el('option', null, c.symbol + (c.unit ? ' (' + c.unit + ')' : '')); o.value = i; sel.appendChild(o); });
        fr.appendChild(sel);
        var fa = num(T('Result') + ' ' + T('from'), '', '', 'any', null), fb = num(T('Result') + ' ' + T('to'), '', '', 'any', null);
        range(fr, fa, fb); fr.classList.add('finder__row--result');

        var bar = el('div', 'finder__bar'); form.appendChild(bar);
        function button(text, cls) { var b = el('button', 'finder__btn' + (cls ? ' ' + cls : ''), text); b.type = 'button'; bar.appendChild(b); return b; }
        var bCount = button(T('Count rows'), 'finder__btn--main'); bCount.type = 'submit';
        var bNow = button(T('Use the sliders’ values'));
        var bList = button(T('List rows')), bCsv = button(T('Download CSV'));
        var status = el('p', 'finder__status'); status.setAttribute('role', 'status'); box.appendChild(status);
        var out = el('div', 'finder__out'); box.appendChild(out);

        var derived = cols.filter(function (c) { return !c.stored; }), stored = cols.filter(function (c) { return c.stored; });
        box.appendChild(el('p', 'finder__note', T('Read directly from the stored files: {list}.', { list: stored.map(function (c) { return c.symbol + ' (' + c.stored + ')'; }).join(', ') })));
        box.appendChild(el('p', 'finder__note', T('Derived from stored numbers in your browser: {list}.', { list: derived.map(function (c) { return c.symbol + ' = ' + c.how; }).join('; ') })));
        opts.after.insertAdjacentElement('afterend', box);

        /* ---------- the selection ---------- */
        function reset() { token++; query = null; out.textContent = ''; bList.disabled = bCsv.disabled = true; status.textContent = ''; }
        form.addEventListener('input', reset);
        reset();

        function read() {
            var lo = [], hi = [], i, p, a, b, n;
            for (i = 0; i < params.length; i++) {
                p = params[i]; n = Math.round((p.max - p.min) / p.step);
                a = parseFloat(inputs[i][0].value); b = parseFloat(inputs[i][1].value);
                if (!isFinite(a)) a = p.min; if (!isFinite(b)) b = p.max;
                lo[i] = Math.max(0, Math.ceil((a - p.min) / p.step - 1e-9)); hi[i] = Math.min(n, Math.floor((b - p.min) / p.step + 1e-9));
            }
            var f = null;
            if (sel.value !== '') {
                a = parseFloat(fa.value); b = parseFloat(fb.value);
                f = { col: cols[+sel.value], lo: isFinite(a) ? a : -Infinity, hi: isFinite(b) ? b : Infinity };
            }
            var q = { lo: lo, hi: hi, filter: f, inner: 1, parts: [], counts: [], total: 0 };
            for (i = 0; i < params.length; i++) if (i !== outer) q.inner *= Math.max(0, hi[i] - lo[i] + 1);
            if (q.inner) for (i = lo[outer]; i <= hi[outer]; i++) q.parts.push(i);
            return q;
        }
        function value(i, k) { return tidy(params[i].min + k * params[i].step); }
        /* every row of one outer value, in order; fn returns false to stop */
        function walk(q, part, fn) {
            var k = q.lo.slice(), v = [], i, j;
            k[outer] = part;
            for (i = 0; i < params.length; i++) v[i] = value(i, k[i]);
            for (var n = 0; n < q.inner; n++) {
                if (fn(v) === false) return;
                for (j = order.length - 1; j > 0; j--) {
                    i = order[j];
                    if (k[i] < q.hi[i]) { k[i]++; v[i] = value(i, k[i]); break; }
                    k[i] = q.lo[i]; v[i] = value(i, k[i]);
                }
            }
        }
        function passes(q, ctx, v) { if (!q.filter) return true; var x = q.filter.col.get(ctx, v); return x >= q.filter.lo && x <= q.filter.hi; }
        function pause() { return new Promise(function (ok) { setTimeout(ok, 0); }); }
        function fail(mine, err) { if (mine === token) status.textContent = T('The stored data could not be read: {why}', { why: err.message }); }

        async function count() {
            reset(); var mine = token, q = read();
            if (!q.filter) {
                q.counts = q.parts.map(function () { return q.inner; }); q.total = q.inner * q.parts.length;
            } else {
                for (var i = 0; i < q.parts.length; i++) {
                    status.textContent = T('Counting: {i} of {n} values of {s} read…', { i: i, n: q.parts.length, s: params[outer].symbol });
                    var ctx = await opts.open(value(outer, q.parts[i])), c = 0;
                    if (mine !== token) return;
                    walk(q, q.parts[i], function (v) { if (passes(q, ctx, v)) c++; });
                    q.counts.push(c); q.total += c;
                    await pause(); if (mine !== token) return;
                }
            }
            query = q; page = 0;
            bList.disabled = !q.total; bCsv.disabled = !q.total || q.total > CSV_MAX;
            status.textContent = T('Matching rows: {n}', { n: grouped(q.total) }) + (q.total > CSV_MAX ? ' · ' + T('a CSV holds at most {max} rows; narrow the ranges to download', { max: grouped(CSV_MAX) }) : '');
        }

        async function list() {
            var q = query, mine = token; if (!q) return;
            var pages = Math.ceil(q.total / PAGE); page = Math.min(Math.max(page, 0), pages - 1);
            var skip = page * PAGE, rows = [], i = 0;
            while (i < q.parts.length && skip >= q.counts[i]) { skip -= q.counts[i]; i++; }
            for (; i < q.parts.length && rows.length < PAGE; i++) {
                if (!q.counts[i]) continue;
                var ctx = await opts.open(value(outer, q.parts[i])); if (mine !== token) return;
                walk(q, q.parts[i], function (v) {
                    if (!passes(q, ctx, v)) return true;
                    if (skip) { skip--; return true; }
                    rows.push({ v: v.slice(), c: cols.map(function (c) { return c.get(ctx, v); }) });
                    return rows.length < PAGE;
                });
                skip = 0;
            }
            table(rows, page, pages);
        }

        function table(rows, at, pages) {
            out.textContent = '';
            var wrap = el('div', 'finder__scroll'), t = el('table', 'finder__table'); t.dir = 'ltr'; wrap.tabIndex = 0;
            var head = el('tr');
            params.concat(cols).forEach(function (c, i) {
                var th = el('th'); th.scope = 'col'; th.appendChild(el('span', 'finder__sym', c.symbol)); if (c.unit) th.appendChild(el('span', 'finder__unit', c.unit));
                if (i >= params.length) th.appendChild(el('span', 'finder__from', c.stored ? T('read') : T('derived')));
                head.appendChild(th);
            });
            var th = el('thead'); th.appendChild(head); t.appendChild(th);
            var tb = el('tbody'); t.appendChild(tb);
            rows.forEach(function (r) {
                var tr = el('tr'); tr.tabIndex = 0; tr.title = T('Set the figure to this state');
                r.v.forEach(function (x) { tr.appendChild(el('td', null, String(x))); });
                r.c.forEach(function (x, i) { tr.appendChild(el('td', null, show(x, cols[i].digits))); });
                function choose() {
                    var o = {}; params.forEach(function (p, i) { o[p.key] = r.v[i]; });
                    Array.prototype.forEach.call(tb.children, function (x) { x.removeAttribute('aria-current'); });
                    tr.setAttribute('aria-current', 'true'); opts.pick(o);
                }
                tr.addEventListener('click', choose);
                tr.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); choose(); } });
                tb.appendChild(tr);
            });
            wrap.appendChild(t); out.appendChild(wrap);
            var nav = el('div', 'finder__pages');
            function go(text, to, off) { var b = el('button', 'finder__btn', text); b.type = 'button'; b.disabled = off; b.addEventListener('click', function () { page = to; list().catch(function (e) { fail(token, e); }); }); nav.appendChild(b); }
            go(T('Previous'), at - 1, at === 0);
            nav.appendChild(el('span', 'finder__page', T('Page {i} of {n}', { i: grouped(at + 1), n: grouped(pages) })));
            go(T('Next'), at + 1, at >= pages - 1);
            out.appendChild(nav);
        }

        async function csv() {
            var q = query, mine = token; if (!q || q.total > CSV_MAX) return;
            var gen = await opts.store, lines = [], body = [], used = {};
            for (var i = 0; i < q.parts.length; i++) {
                if (!q.counts[i]) continue;
                var b = value(outer, q.parts[i]), ctx = await opts.open(b); if (mine !== token) return;
                opts.files(b).forEach(function (n) { used[n] = gen.entry.files[n].sha256; });
                walk(q, q.parts[i], function (v) {
                    if (passes(q, ctx, v)) body.push(v.concat(cols.map(function (c) { return c.get(ctx, v); })).join(','));
                });
                await pause(); if (mine !== token) return;
            }
            var names = Object.keys(used), all = params.concat(cols);
            lines.push('# ' + document.title);
            lines.push('# run address: ' + new URL(gen.url(''), location.href).href);
            names.forEach(function (n) { lines.push('# sha256 ' + used[n] + '  ' + n); });
            all.forEach(function (c, i) {
                lines.push('# ' + c.key + ': ' + c.symbol + ', unit ' + (c.unit || 'none') + (i < params.length ? ', setting' : c.stored ? ', read from ' + c.stored : ', derived: ' + c.how));
            });
            lines.push('# rows: ' + body.length + (q.filter ? ', filtered by ' + q.filter.col.key + ' from ' + q.filter.lo + ' to ' + q.filter.hi : ''));
            lines.push(all.map(function (c) { return c.key; }).join(','));
            var blob = new Blob([lines.join('\n'), '\n', body.join('\n'), '\n'], { type: 'text/csv' });
            var a = el('a'); a.href = URL.createObjectURL(blob); a.download = opts.file + '.csv'; document.body.appendChild(a); a.click(); a.remove();
            setTimeout(function () { URL.revokeObjectURL(a.href); }, 30000);
        }

        form.addEventListener('submit', function (e) { e.preventDefault(); var t = token + 1; count().catch(function (err) { fail(t, err); }); });
        bList.addEventListener('click', function () { page = 0; var t = token; list().catch(function (e) { fail(t, e); }); });
        bCsv.addEventListener('click', function () { var t = token; csv().catch(function (e) { fail(t, e); }); });
        bNow.addEventListener('click', function () { params.forEach(function (p, i) { inputs[i][0].value = inputs[i][1].value = p.current(); }); reset(); });
        return { element: box };
    };
})();
