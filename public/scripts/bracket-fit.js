/* Brackets that fit their content (Fig. 13, 16 December 2026; docs/scripts/bracket-fit.md).
   Numa saw pieces of formulas and words stick out of their brackets. This file is the one place that makes a bracket and what it
   holds fit each other, and the one place that measures whether they do:

   BracketFit.tex(tex)   before KaTeX sets a formula: every plain bracket pair ( ), [ ], \{ \}, \langle \rangle, \lvert \rvert whose
                         content holds something tall (a fraction, a sum, an integral, a matrix, a binomial, a stacked symbol, a sized
                         bracket) is written \left … \right, so the bracket grows with what it holds. Brackets already sized are left
                         alone; brackets inside \text{…} are words, not mathematics, and are left alone.
   BracketFit.check(root) after typesetting: measures every typeset bracket pair (KaTeX's .mopen … .mclose) and every formula, and
                         returns what does not fit: 'split' (the pair broken over two lines), 'tall' (the content reaches more than
                         0.15 of a letter height above or below its bracket), 'escape' (content left of its opening or right of its
                         closing bracket), 'wide' (a formula wider than the box it sits in, so part of it is cut off or must be
                         scrolled), 'tag' (an equation's number laid over the equation).
   BracketFit.labels(root) every boxed label (a button, a pill, a chip, a badge: anything with a border or its own background, at most
                         120 px tall) whose words run outside its box.
   BracketFit.fit(root)  measures the formulas in root and mends what does not fit: a formula with a 'tall' pair is set again with all
                         its pairs sized; a formula wider than its box is scaled down to fit, to no less than 70 % of its size, and only
                         then may it scroll sideways inside its own box (it is never cut and never broken inside a bracket).
   tools/fig13/bracket_scan.cjs runs check() and labels() on every formula and label of a page and fails if any is left. */
(function () {
    'use strict';
    var OPEN = /^(\(|\[|\\\{|\\langle|\\lvert|\\lVert|\\lbrace|\\lbrack|\\lceil|\\lfloor)$/,
        CLOSE = /^(\)|\]|\\\}|\\rangle|\\rvert|\\rVert|\\rbrace|\\rbrack|\\rceil|\\rfloor)$/,
        SIZER = /^\\(left|right|middle|big|Big|bigg|Bigg)[lrm]?$/,
        TEXTCMD = /^\\(text|textrm|textbf|textit|textsf|texttt|mbox|hbox|textnormal|operatorname)$/,
        TALL = /\\(d?frac|cfrac|tfrac|sum|prod|coprod|int|iint|iiint|oint|binom|dbinom|underbrace|overbrace|substack|stackrel|overset|underset|left|sqrt|bigl|Bigl|biggl|Biggl|begin\{(p|b|B|v|V)?matrix|begin\{(cases|array|aligned|gathered))/;

    function tokens(tex) {
        var out = [], i = 0;
        while (i < tex.length) {
            var c = tex[i], t;
            if (c === '\\') { var m = /^\\[a-zA-Z]+\*?|^\\./.exec(tex.slice(i)); t = m ? m[0] : c; }
            else t = c;
            out.push({ t: t, i: i });
            i += t.length;
        }
        return out;
    }
    /* KaTeX lets a line break after a top-level relation or operator; inside a bracket that would put the bracket's halves on two
       lines, so each such place inside a bracket gets \nobreak (the spacing does not change) */
    var BREAKS = /^(=|<|>|\+|-|\*|\/|\\(cdot|times|pm|mp|div|ast|star|circ|bullet|oplus|otimes|wedge|vee|cap|cup|setminus|le|ge|leq|geq|ne|neq|approx|equiv|sim|simeq|cong|propto|to|mapsto|rightarrow|Rightarrow|leftarrow|Leftarrow|longrightarrow|Longrightarrow|leftrightarrow|Leftrightarrow|iff|implies|ll|gg|in|notin|subset|subseteq|supset|perp|parallel|mid|gets|coloneqq|lessapprox|gtrsim|lesssim))$/;
    /* plain bracket pairs around tall content become \left … \right */
    function tex(src, force) {   /* force: every plain pair, whatever it holds (used after a measurement found one too small) */
        if (src.indexOf('(') < 0 && src.indexOf('[') < 0 && src.indexOf('\\{') < 0 && src.indexOf('\\l') < 0) return src;
        var ks = tokens(src), depth = 0, textDepth = -1, pendText = false, stack = [], ins = [], prev = '', open0 = 0;
        for (var n = 0; n < ks.length; n++) {
            var t = ks[n].t;
            if (t === ' ' || t === '\n' || t === '\t') continue;
            if (t === '{') { depth++; if (pendText && textDepth < 0) textDepth = depth; pendText = false; prev = t; continue; }
            if (t === '}') { if (depth === textDepth) textDepth = -1; depth--; prev = t; continue; }
            pendText = TEXTCMD.test(t) ? true : (pendText && /^\\/.test(t) ? pendText : false);
            if (textDepth >= 0) { prev = t; continue; }   /* inside \text{…}: words */
            var sized = SIZER.test(prev);
            if (depth === 0 && open0 > 0 && BREAKS.test(t) && !(ks[n + 1] && /^\\nobreak/.test(src.slice(ks[n + 1].i)))) ins.push([ks[n].i + t.length, '\\nobreak']);
            if (OPEN.test(t) && !(t === '[' && (prev === '\\sqrt' || prev === '\\\\'))) {
                stack.push({ n: n, d: depth, sized: sized }); if (depth === 0) open0++;
            } else if (CLOSE.test(t)) {
                var k = stack.length - 1;
                while (k >= 0 && stack[k].d > depth) k--;   /* an opening left inside a closed group never closes */
                if (k >= 0 && stack[k].d === depth) {
                    var o = stack[k]; stack.length = k; if (depth === 0) open0 = Math.max(0, open0 - 1);
                    if (!o.sized && !sized) {
                        var inner = src.slice(ks[o.n].i + ks[o.n].t.length, ks[n].i);
                        if (force || TALL.test(inner)) { ins.push([ks[o.n].i, '\\left']); ins.push([ks[n].i, '\\right']); }
                    }
                }
            }
            prev = t;
        }
        if (!ins.length) return src;
        ins.sort(function (a, b) { return b[0] - a[0]; });
        var out = src;
        ins.forEach(function (p) { out = out.slice(0, p[0]) + p[1] + ' ' + out.slice(p[0]); });
        return out;
    }

    function shown(el) { return el.getClientRects().length > 0 && !el.closest('[hidden]'); }
    function union(rs) {
        var u = null;
        rs.forEach(function (r) {
            if (!r || (r.width < 0.5 && r.height < 0.5)) return;
            if (!u) u = { left: r.left, right: r.right, top: r.top, bottom: r.bottom };
            else { u.left = Math.min(u.left, r.left); u.right = Math.max(u.right, r.right); u.top = Math.min(u.top, r.top); u.bottom = Math.max(u.bottom, r.bottom); }
        });
        return u;
    }
    /* ink, not boxes: a text box is as tall as its font, whatever the letters; the canvas measures the letters themselves
       (actualBoundingBoxAscent/Descent), placed on the box's baseline (fontBoundingBoxAscent below its top) */
    var ctx = null, cache = {}, unready = 0;
    function textInk(t, out) {
        var p = t.parentElement, cs = getComputedStyle(p), tr = document.createRange(); tr.selectNodeContents(t);
        var rs = tr.getClientRects(); if (!rs.length) return;
        if (!ctx) ctx = document.createElement('canvas').getContext('2d');
        var font = cs.fontStyle + ' ' + cs.fontWeight + ' ' + cs.fontSize + ' ' + cs.fontFamily, key = font + '|' + t.data, m = cache[key];
        /* a KaTeX font not loaded yet would be measured in a stand-in font: wrong ink. Ask for it and measure this formula later */
        if (!m && document.fonts && !document.fonts.check(font, t.data)) { unready++; document.fonts.load(font, t.data).catch(function () {}); return; }
        if (!m) { ctx.font = font; var mm = ctx.measureText(t.data); m = cache[key] = [mm.fontBoundingBoxAscent, mm.actualBoundingBoxAscent, mm.actualBoundingBoxDescent]; }
        Array.prototype.forEach.call(rs, function (r) {
            if (r.width < 0.5 && r.height < 0.5) return;
            var base = r.top + (isFinite(m[0]) ? m[0] : 0.8 * r.height);
            out.push({ left: r.left, right: r.right, top: base - m[1], bottom: base + m[2], width: r.width, height: m[1] + m[2] });
        });
    }
    function skipTo(w, el) {   /* an accent (a dot, a hat, a bar over a letter) sits in the letter's head room, as in print: not measured */
        var n = el; while (n && !n.nextSibling && n !== w.root) n = n.parentNode;
        w.currentNode = n && n.nextSibling ? n.nextSibling : el; if (w.currentNode !== el) w.previousNode();
    }
    function inkIn(root, out, skipA, skipB, range) {
        var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT, null), x;
        while ((x = w.nextNode())) {
            if (range && !range.intersectsNode(x)) continue;
            if ((skipA && skipA.contains(x)) || (skipB && skipB.contains(x))) continue;
            if (x.nodeType === 1 && x.classList.contains('accent-body')) { skipTo(w, x); continue; }
            if (x.nodeType === 3) { if (/\S/.test(x.data) && x.data !== '\u200b') textInk(x, out); }
            else if (x.tagName === 'svg' || (x.classList && (x.classList.contains('frac-line') || x.classList.contains('rule') || x.classList.contains('overline-line') || x.classList.contains('underline-line')))) {
                var r = x.getBoundingClientRect(); out.push(r);
            }
        }
    }
    /* what a bracket holds, as ink: its letters, its fraction bars and rules, its drawn shapes; not KaTeX's invisible struts */
    function inkBetween(a, b) {
        var r = document.createRange(); r.setStartAfter(a); r.setEndBefore(b);
        var root = r.commonAncestorContainer, rs = [];
        inkIn(root.nodeType === 3 ? root.parentNode : root, rs, a, b, r);
        return union(rs);
    }
    function delimInk(el) {
        var rs = []; inkIn(el, rs); return union(rs) || union([el.getBoundingClientRect()]);
    }
    function describe(k) {
        var a = k.querySelector('annotation');
        return a ? a.textContent.slice(0, 140) : k.textContent.slice(0, 80);
    }
    /* the equation number laid over the equation (a wide equation in a right-to-left page runs into its number on the left) */
    function tagHit(disp, html) {
        var tag = disp.querySelector('.tag');
        if (!tag || !shown(tag)) return false;
        var tR = tag.getBoundingClientRect();
        return Array.prototype.some.call(html.querySelectorAll('.base'), function (b) {
            if (tag.contains(b) || b.contains(tag)) return false;
            var bR = b.getBoundingClientRect(); return bR.width > 0 && bR.right > tR.left + 1 && bR.left < tR.right - 1 && bR.bottom > tR.top && bR.top < tR.bottom;
        });
    }
    /* one formula: its bracket pairs, and whether it fits its box */
    function checkOne(k, out) {
        var html = k.querySelector('.katex-html');
        if (!html || !shown(html)) return;
        var em = parseFloat(getComputedStyle(k).fontSize) || 16, stack = [];
        Array.prototype.forEach.call(html.querySelectorAll('.mopen, .mclose'), function (d) {
            if (d.classList.contains('nulldelimiter')) { if (d.classList.contains('mopen')) stack.push(null); else stack.pop(); return; }
            if (d.classList.contains('mopen')) { stack.push(d); return; }
            var o = stack.pop();
            if (!o) return;
            var oR = delimInk(o), cR = delimInk(d), ink = inkBetween(o, d);
            if (!oR || !cR) return;
            var lineO = Math.min(oR.bottom, cR.bottom) - Math.max(oR.top, cR.top);
            if (lineO < 0.4 * Math.min(oR.bottom - oR.top, cR.bottom - cR.top) || cR.left < oR.left) {
                out.push({ kind: 'split', tex: describe(k), el: k }); return;
            }
            if (!ink) return;
            var top = Math.min(oR.top, cR.top), bot = Math.max(oR.bottom, cR.bottom), tol = 0.15 * em;
            var over = Math.max(top - ink.top, ink.bottom - bot);
            if (over > tol) out.push({ kind: 'tall', tex: describe(k), by: +(over / em).toFixed(2), el: k });
            else if (ink.left < oR.left - 1 || ink.right > cR.right + 1) out.push({ kind: 'escape', tex: describe(k), el: k });
        });
        /* the formula in its box */
        var disp = k.closest('.katex-display'), box;
        if (disp) {
            if (disp.scrollWidth > disp.clientWidth + 1) out.push({ kind: 'wide', tex: describe(k), by: disp.scrollWidth - disp.clientWidth, el: k });
            if (tagHit(disp, html)) out.push({ kind: 'tag', tex: describe(k), el: k });
        } else {
            box = k.parentElement;
            while (box && getComputedStyle(box).display.indexOf('inline') === 0) box = box.parentElement;
            var gl = k.closest('.bf-glue');   /* a glued formula is measured with its mark, against the line */
            if (box) {
                var bR = box.getBoundingClientRect(), cs = getComputedStyle(box), kR = html.getBoundingClientRect();
                var right = bR.right - parseFloat(cs.borderRightWidth) + 1, left = bR.left + parseFloat(cs.borderLeftWidth) - 1;
                var sc = box.scrollWidth > box.clientWidth + 1 && /auto|scroll/.test(cs.overflowX);
                if (gl) kR = gl.getBoundingClientRect();
                if (!sc && (kR.right > right || kR.left < left) && cs.overflowX !== 'visible') out.push({ kind: 'wide', tex: describe(k), by: Math.round(Math.max(kR.right - right, left - kR.left)), el: k });
                else if (!sc && (kR.right > right + 2 || kR.left < left - 2)) out.push({ kind: 'wide', tex: describe(k), by: Math.round(Math.max(kR.right - right, left - kR.left)), el: k });   /* right to left, a formula runs out on the left */
            }
        }
    }
    /* fresh: only formulas not measured before (each is marked data-bf once it has been measured on screen) */
    /* out.unready counts formulas left unmeasured because a font was still loading; they keep no data-bf mark */
    function check(root, fresh) {
        var out = [], left = 0;
        Array.prototype.forEach.call((root || document).querySelectorAll(fresh ? '.katex:not([data-bf])' : '.katex'), function (k) {
            if (k.parentElement && k.parentElement.closest('.katex')) return;   /* a .katex inside a .katex (eq-rows) is measured with its row */
            var n = out.length; unready = 0;
            checkOne(k, out);
            if (unready) { out.length = n; left++; return; }
            if (fresh && shown(k)) k.setAttribute('data-bf', out.length > n ? 'mended' : 'ok');
        });
        out.unready = left;
        return out;
    }
    /* boxed labels whose words leave their box */
    function boxed(el, cs) {
        var b = ['Top', 'Right', 'Bottom', 'Left'].some(function (s) { return parseFloat(cs['border' + s + 'Width']) > 0 && !/rgba\(.*, 0\)|transparent/.test(cs['border' + s + 'Color']); });
        var bg = cs.backgroundColor && !/rgba\(.*, 0\)|transparent/.test(cs.backgroundColor);
        return b || bg;
    }
    function labels(root) {
        var out = [];
        Array.prototype.forEach.call((root || document).querySelectorAll('a, button, summary, span, b, em, li, label, code, kbd, p, div, small, time'), function (el) {
            if (!shown(el) || el.closest('.katex, svg, canvas, video, iframe, [aria-hidden="true"]')) return;
            var cs = getComputedStyle(el);
            if (!boxed(el, cs)) return;
            var r = el.getBoundingClientRect();
            if (r.height > 120 || r.width < 4 || r.width > 900) return;
            var tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null), t, rs = [];
            while ((t = tw.nextNode())) {
                if (!/\S/.test(t.data) || (t.parentElement && t.parentElement.closest('.katex'))) continue;
                var p = t.parentElement;
                if (p !== el && p.closest('a, button, summary') !== el.closest('a, button, summary') && boxed(p, getComputedStyle(p))) continue;
                var rr = document.createRange(); rr.selectNodeContents(t); Array.prototype.push.apply(rs, rr.getClientRects());
            }
            var u = union(rs);
            if (!u) return;
            if (u.left < r.left - 1 || u.right > r.right + 1 || u.top < r.top - 2 || u.bottom > r.bottom + 2 ||
                (cs.overflowX !== 'visible' && el.scrollWidth > el.clientWidth + 1 && !/auto|scroll/.test(cs.overflowX)))
                out.push({ kind: 'label', text: el.textContent.trim().replace(/\s+/g, ' ').slice(0, 80), el: el });
        });
        return out;
    }
    /* a full stop or comma never starts a line. A browser may break after any inline formula (each of KaTeX's pieces is an
       inline block). Left to right, the mark right after a formula is drawn inside the formula's last piece (span.bf-punct,
       hidden from screen readers like the rest of KaTeX's drawing) and the text mark is kept for them, out of sight (span.bf-sr).
       Right to left (Arabic) the mark stands on the formula's left, outside its left-to-right drawing: formula and mark (with the
       right-to-left mark that follows an Arabic comma) go together into one unbreakable inline box (span.bf-glue.bf-rtl, no wrap), but only when
       the formula fits on one line at 90 % of its size or more, or is set smaller anyway because one unbreakable piece of it is wider than the line
       (in a table cell the cell grows instead); a longer formula keeps its own line breaks */
    var PUNCT = /^[.,;:!?)\]\u060C\u061B\u061F\u00BB\u201D\u2019]+\u200F?/;
    var late = [], lateWait = false;   /* formulas whose gluing waits for the fonts */
    function glue(root, fresh, list) {
        /* reads first (directions, widths), then writes, so that a batch costs one layout */
        var todo = [], rtlOk = !document.fonts || document.fonts.status === 'loaded';
        Array.prototype.forEach.call(list || (root || document).querySelectorAll(fresh ? '.katex:not([data-bf])' : '.katex'), function (k) {
            if (k.__bfGlued || k.closest('.katex-display, .eq-rows, .bf-glue') || (k.parentElement && k.parentElement.closest('.katex'))) return;
            k.__bfGlued = true;
            var u = k.parentElement;   /* auto-render puts each formula in a bare <span> of its own */
            if (!(u && u.tagName === 'SPAN' && !u.className && u.childNodes.length === 1)) u = k;
            var t = u.nextSibling, m = t && t.nodeType === 3 && PUNCT.exec(t.data);
            var bases = k.querySelectorAll('.katex-html > .base'), last = bases[bases.length - 1];
            if (!m || !last) return;
            var it = { k: k, u: u, t: t, m: m, last: last };
            if (getComputedStyle(u.parentNode).direction === 'rtl') {
                if (!rtlOk) { k.__bfGlued = false; late.push(k); return; }   /* widths once the fonts are in */
                var w = 0, piece = 0, blk = u.parentElement;
                Array.prototype.forEach.call(bases, function (b) { var bw = b.getBoundingClientRect().width; w += bw; piece = Math.max(piece, bw); });
                while (blk && getComputedStyle(blk).display.indexOf('inline') === 0) blk = blk.parentElement;
                if (!blk || !w || !blk.clientWidth) { k.__bfGlued = false; return; }   /* not laid out yet (a closed fold): next time */
                var bs = getComputedStyle(blk), room = blk.clientWidth - parseFloat(bs.paddingLeft) - parseFloat(bs.paddingRight) - 16;
                /* too long for its line: it keeps its own line breaks, unless 90 % of it fits (fit, 'wide', sets it that much
                   smaller) or one unbreakable piece of it is wider than the line anyway, so that fit sets it smaller in any
                   case; then it is glued if 70 % of it fits
                   (a table cell grows and its table scrolls) */
                if (w > room && w * 0.9 > room && !(piece > room && w * MIN <= room) && blk.tagName !== 'TD' && blk.tagName !== 'TH') return;
                it.rtl = true;
            }
            todo.push(it);
        });
        todo.forEach(function (it) {
            var u = it.u, t = it.t, m = it.m;
            if (it.rtl) {
                var g = document.createElement('span'); g.className = 'bf-glue bf-rtl';
                u.parentNode.insertBefore(g, u); g.appendChild(u); g.appendChild(document.createTextNode(m[0]));
                t.data = t.data.slice(m[0].length); return;
            }
            var d = document.createElement('span'); d.className = 'bf-punct'; d.textContent = m[0]; it.last.appendChild(d);
            var h = document.createElement('span'); h.className = 'bf-sr'; h.textContent = m[0];
            t.data = t.data.slice(m[0].length); u.parentNode.insertBefore(h, t);
        });
    }
    /* the check for it: an inline formula on screen whose following full stop, comma or bracket begins a later line */
    function puncts(root) {
        var out = [];
        Array.prototype.forEach.call((root || document).querySelectorAll('.katex'), function (k) {
            if (k.closest('.katex-display, .eq-rows') || (k.parentElement && k.parentElement.closest('.katex')) || !shown(k)) return;
            var u = k.parentElement;
            if (!(u && u.tagName === 'SPAN' && !u.className && u.childNodes.length === 1)) u = k;
            var t = u.nextSibling;
            if (!t || t.nodeType !== 3 || !PUNCT.test(t.data)) return;
            var r = document.createRange(); r.setStart(t, 0); r.setEnd(t, 1);
            var pR = r.getClientRects()[0], kRs = k.querySelector('.katex-html').getClientRects(), kR = kRs[kRs.length - 1];
            if (pR && kR && pR.top >= kR.bottom - 2) out.push({ kind: 'punct', tex: describe(k), el: k });
        });
        return out;
    }
    /* mend: set again with sized brackets, scale down, and only then scroll */
    var MIN = 0.7, again = false;
    function fit(root, fresh) {
        glue(root, fresh);
        if (late.length && !lateWait && document.fonts) {   /* once the fonts are in: glue those, measure them, scale the wide ones */
            lateWait = true;
            document.fonts.ready.then(function () { setTimeout(function () {
                lateWait = false;
                var ks = late.splice(0).filter(function (k) { return k.isConnected && !k.__bfGlued; }), out = [];
                glue(root, false, ks);
                ks.forEach(function (k) { if (k.closest('.bf-glue')) checkOne(k, out); });
                scale(out.filter(function (b) { return b.kind === 'wide'; }));
            }, 50); });
        }
        var bad = check(root, fresh), redo = [], reglued = [];
        if (bad.unready && !again && document.fonts) {   /* once the fonts are in, measure the rest */
            again = true; document.fonts.ready.then(function () { setTimeout(function () { again = false; fit(root, fresh); }, 50); });
        }
        bad.forEach(function (b) {
            var k = b.el;
            if ((b.kind === 'tall' || b.kind === 'split') && !k.__bfRedone && window.katex) {
                var a = k.querySelector('annotation'); if (!a) return;
                k.__bfRedone = true; redo.push(k);
                var disp = !!k.closest('.katex-display') && !k.closest('.eq-rows');
                var src = a.textContent, forced = tex(src.replace(/\\(big|Big|bigg|Bigg)[lr]?(?=[\\(\[\])|.])/g, ''), true);
                if (forced === src) return;
                var span = document.createElement('span');
                try { window.katex.render(forced, span, { displayMode: disp, throwOnError: false }); } catch (e) { return; }
                var nk = span.querySelector('.katex'); if (!nk) return;
                nk.__bfRedone = true; nk.setAttribute('data-bf', 'redone');
                k.replaceWith(nk); if (nk.closest('.bf-glue')) reglued.push(nk);
            }
        });
        /* widths: after the redraws, read every width first, then scale */
        var again2 = [];   /* a glued formula set again may now be wider than its line */
        reglued.forEach(function (k) { checkOne(k, again2); });
        var n = scale((fresh ? bad.filter(function (b) { return b.kind === 'wide' && b.el.isConnected; }) : check(root).filter(function (b) { return b.kind === 'wide'; }))
            .concat(again2.filter(function (b) { return b.kind === 'wide'; })));
        /* an equation over its number: smaller in steps of 5 % until the number stands clear (at most down to MIN) */
        var tags = bad.filter(function (b) { return b.kind === 'tag' && b.el.isConnected; });
        tags.forEach(function (b) {
            var disp = b.el.closest('.katex-display'), html = b.el.querySelector('.katex-html'); if (!disp || !html) return;
            var cur = parseFloat(disp.style.fontSize) || 1;
            while (tagHit(disp, html) && cur > MIN + 0.001) { cur = Math.max(MIN, cur - 0.05); disp.style.fontSize = cur.toFixed(3) + 'em'; }
        });
        return { redone: redo.length, scaled: n + tags.length };
    }
    function scale(wide) {
        var plan = wide.map(function (b) {
            var k = b.el, disp = k.closest('.katex-display'), box = disp || k.parentElement;
            var kw = k.getBoundingClientRect().width;
            var room = disp ? disp.clientWidth : kw - b.by - 1, need = disp ? room + b.by : kw;   /* the formula loses what overflows */
            var g = !disp && k.closest('.bf-glue');
            if (g && room / need < MIN) {   /* far too long to keep its mark on one line: let it go and keep its own line breaks */
                var u = g.firstChild, m = g.lastChild;
                g.parentNode.insertBefore(u, g); g.parentNode.insertBefore(m, g); g.parentNode.removeChild(g);
                return null;
            }
            return { k: k, s: Math.max(MIN, Math.floor(100 * room / need) / 100), disp: disp };
        }).filter(Boolean);
        plan.forEach(function (p) {
            var target = p.disp || p.k;
            var cur = parseFloat(target.style.fontSize) || 1;
            target.style.fontSize = (cur * p.s).toFixed(3) + 'em';
            if (p.s <= MIN) target.classList.add('bf-scroll');
        });
        return plan.length;
    }
    window.BracketFit = { tex: tex, check: check, labels: labels, puncts: puncts, fit: fit };
})();
