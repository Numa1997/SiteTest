/* Fold-out sections for every page of the site: the mechanism of Physik Radar (the Stelle app) and the two
   project apps, without their colour coding.

   Level 1 is a section card: a header band (number, title, one line of counts, round toggle) and a body that
   unfolds beneath it; while open, the header pins to the top of the window. Level 2 is a part inside a section:
   a smaller band that pins just under its section's header. Cards (the simulations list) keep their details
   behind More / Less. Everything starts closed; what a reader opens or closes lasts for that visit only.
   Expand all / Collapse all move as one motion. A link to anything inside a closed fold opens
   the fold first, then scrolls to the target below the pinned headers. Folding happens in place, so the
   height really animates, and the scroll is managed so that nothing on screen jumps: a section that opens
   low is brought into view; a section closed from deep inside keeps its pinned header where it is.
   Without JavaScript the pages read as before, everything open. */
(function () {
    'use strict'; var T = function (s, v) { var d = window.I18N, r = d && d[s]; if (typeof r !== 'string') r = s; return v ? r.replace(/\{(\w+)\}/g, function (m, k) { return k in v ? v[k] : m; }) : r; };   /* a page's words, from scripts/i18n/strings-<lang>.js on a translated page */

    var doc = document, root = doc.documentElement;
    var motion = function () { return !window.matchMedia('(prefers-reduced-motion: reduce)').matches; };

    /* the site's pace, read from styles/motion.css (--dur: a card opens or closes; --rise-*: its items rise in), so one place
       sets the folds (CSS), the chevrons (CSS) and the scroll that goes with them (here) */
    function ms(name, fallback) {
        var v = getComputedStyle(root).getPropertyValue(name).trim(), n = parseFloat(v);
        return isNaN(n) ? fallback : /ms$/.test(v) ? n : n * 1000;
    }
    var FOLD = { get open() { return ms('--dur', 750); }, get rise() { return ms('--rise-dur', 700) + ms('--rise-wait', 120); }, step: function () { return ms('--rise-step', 45); } };
    /* smootherstep, 6t^5 - 15t^4 + 10t^3: starts and ends at rest, with no jerk at either end; the CSS curve --ease is close to it */
    var ease = function (t) { return t * t * t * (t * (6 * t - 15) + 10); };
    /* a jump within the page starts at once and settles: ease-out, 1 - (1 - t)^3 */
    var easeOut = function (t) { return 1 - Math.pow(1 - t, 3); };
    var JUMP = 700;

    /* moves the window on the fold's own curve and clock, so scroll and height stay in step; a wheel or touch cancels it */
    var glideId = 0;
    function glide(to, ms, curve) {
        var id = ++glideId, from = window.scrollY, f = curve || ease;
        if (Math.abs(to - from) < 1) return;
        function stop() { if (id === glideId) glideId++; }
        window.addEventListener('wheel', stop, { once: true, passive: true });
        window.addEventListener('touchmove', stop, { once: true, passive: true });
        var dur = motion() ? ms : 0, t0 = null, frames = 0;
        (function step(now) {
            if (id !== glideId) return;
            frames++;
            if (!dur) { if (frames < 3) { requestAnimationFrame(step); return; } window.scrollTo({ top: to, behavior: 'instant' }); return; }
            if (t0 === null) t0 = now;
            var p = f(Math.min(1, (now - t0) / dur));
            window.scrollTo({ top: from + (to - from) * p, behavior: 'instant' });
            if (p < 1) requestAnimationFrame(step);
        })(performance.now());
    }

    /* what this reader opened or closed on this page during this visit: id -> 1 open, 0 closed. Every page arrives with its
       cards closed (Numa, 3 November 2026): nothing is carried from one visit to the next, and a card opens by itself only
       when its page asks for it (opt.defaultOpen === true), a search shows it, or the address points into it */
    var chosen = {};
    try {   /* the choices earlier versions kept in localStorage ('fold:<path>') are removed, so no page reopens them */
        var p0 = location.pathname, b0 = p0.replace(/\/index\.html$/, '/');
        [p0, b0, b0.replace(/\.html$/, '')].forEach(function (k) { localStorage.removeItem('fold:' + k); });
    } catch (e) { /* private mode */ }
    function remember(id, open) {
        if (!id) return;
        chosen[id] = open ? 1 : 0;   /* this visit only: a list that redraws (a search) keeps what the reader chose */
    }


    function el(tag, cls, text) {
        var n = doc.createElement(tag);
        if (cls) n.className = cls;
        if (text != null) n.textContent = text;
        return n;
    }
    function chev(size) {
        var NS = 'http://www.w3.org/2000/svg', svg = doc.createElementNS(NS, 'svg'), path = doc.createElementNS(NS, 'path');
        svg.setAttribute('class', 'chev'); svg.setAttribute('viewBox', '0 0 14 14');
        svg.setAttribute('width', size); svg.setAttribute('height', size); svg.setAttribute('aria-hidden', 'true');
        path.setAttribute('d', 'M3 5l4 4 4-4'); path.setAttribute('fill', 'none'); path.setAttribute('stroke', 'currentColor');
        path.setAttribute('stroke-width', '1.8'); path.setAttribute('stroke-linecap', 'round'); path.setAttribute('stroke-linejoin', 'round');
        svg.appendChild(path);
        return svg;
    }

    var foldOf = function (node) { return node && node.querySelector(':scope > .fold'); };
    var isOpen = function (node) { return node && node.getAttribute('data-collapsed') === '0'; };
    var pageEnd = function () { return root.scrollHeight - window.innerHeight; };
    var headOf = function (node) { return node && node.querySelector(':scope > .fs-head'); };
    var top0 = function () { return parseFloat(getComputedStyle(root).getPropertyValue('--fold-top')) || 0; };

    /* where a fold's header pins: a section's at the top of the window (below any page bar), a part's under its section's header */
    function pinLine(node) {
        var outer = node && node.parentElement && node.parentElement.closest('[data-fold-level]');
        if (!outer) return top0();
        return pinLine(outer) + (headOf(outer) ? headOf(outer).offsetHeight : 0);
    }

    /** Sets a fold open or closed, without animation logic: attributes, inert body, toggle label. */
    function setFold(node, open) {
        if (!node) return;
        node.setAttribute('data-collapsed', open ? '0' : '1');
        var fold = foldOf(node);
        if (fold) { fold.setAttribute('data-open', open ? '1' : '0'); if (open) fold.removeAttribute('inert'); else fold.setAttribute('inert', ''); }
        var btn = node.querySelector(':scope > .fs-head .fs-toggle');
        if (btn) {
            btn.setAttribute('aria-expanded', String(open));
            btn.setAttribute('aria-label', (open ? T('Collapse {x}', { x: btn.getAttribute('data-label') }) : T('Expand {x}', { x: btn.getAttribute('data-label') })));
        }
    }

    /* brings a fold into view when its header sits low (or above its pin line), aiming where the page will end once open */
    function reveal(node) {
        var line = pinLine(node), top = node.getBoundingClientRect().top;
        if (top >= line && top <= Math.max(line + 48, window.innerHeight * 0.4)) return;
        var fold = foldOf(node), inner = fold && fold.firstElementChild && fold.firstElementChild.firstElementChild;
        var growth = inner ? inner.offsetHeight - fold.getBoundingClientRect().height : 0;
        glide(Math.max(0, Math.min(window.scrollY + top - line - 12, pageEnd() + growth)), FOLD.open);
    }

    /* opens or closes one fold in place, managing the scroll so that nothing on screen jumps */
    function fold(node, open, bring) {
        if (!node) return;
        if (isOpen(node) !== open) {
            if (!open) {
                /* closing from deep inside: put the fold's top where its pinned header already is, so only the body folds away */
                var line = pinLine(node), top = node.getBoundingClientRect().top;
                if (top < line) window.scrollTo({ top: window.scrollY + top - line, behavior: 'instant' });
                var f = foldOf(node), end = pageEnd() - (f ? f.getBoundingClientRect().height : 0);
                if (window.scrollY > end) glide(Math.max(0, end), FOLD.open);
            }
            setFold(node, open);
            if (open) rise(foldOf(node));
        }
        if (open && bring) reveal(node);
    }

    /* the items of a fold that has just opened rise in one after another (styles/fold.css, .is-rising). Only on opening, and
       only the class changes: nothing is redrawn. Items below the window rise with the last one in view, so a long section
       never keeps the reader waiting. */
    function rise(fold) {
        if (!fold || !motion()) return;
        var body = fold.querySelector(':scope > .fold-i > *');   /* a section's .fs-body, a card's details */
        if (!body) return;
        var items = body.children, k = 0, bottom = window.innerHeight;
        for (var i = 0; i < items.length; i++) {
            items[i].style.setProperty('--i', k);
            if (items[i].getBoundingClientRect().top < bottom) k++;   /* a closed fold clips its items but still lays them out where they will sit */
        }
        clearTimeout(fold._rise);
        fold.classList.remove('is-rising'); void fold.offsetWidth;
        fold.classList.add('is-rising');
        fold._rise = setTimeout(function () {
            fold.classList.remove('is-rising');
            for (var j = 0; j < items.length; j++) items[j].style.removeProperty('--i');
        }, FOLD.rise + k * FOLD.step() + 60);
    }

    function toggle(node) {
        var open = !isOpen(node);
        remember(node.id, open);
        fold(node, open, true);
    }

    /* all at once, as one motion: each fold on screen starts --rise-step (45 ms) after the one above it (360 ms at most), so the page settles from the top down (Numa, 3 November 2026) */
    function all(open) {
        var nodes = doc.querySelectorAll('[data-fold-level]'), cards = doc.querySelectorAll('[data-card]');
        if (!nodes.length && !cards.length) return;
        if (!open && nodes.length) {
            var first = nodes[0].getBoundingClientRect().top + window.scrollY - top0() - 12;
            if (window.scrollY > first) glide(first, FOLD.open);
        }
        var k = 0, wait = 0, delay = Array.prototype.map.call(nodes, function (n) {   /* read every position first, then write */
            var r = n.getBoundingClientRect(), d = r.bottom > -200 && r.top < window.innerHeight + 200 ? Math.min(FOLD.step() * k++, 360) : 0; wait = Math.max(wait, d); return d; });
        Array.prototype.forEach.call(nodes, function (n, i) { n.style.setProperty('--fold-delay', delay[i] + 'ms'); setFold(n, open); remember(n.id, open); });
        Array.prototype.forEach.call(cards, function (c) { setCard(c, open); });
        if (Fold.onAll) Fold.onAll(open);
        setTimeout(function () { Array.prototype.forEach.call(nodes, function (n) { n.style.removeProperty('--fold-delay'); }); }, wait + FOLD.open + 60);
    }

    /**
     * Turns `node` into a fold. `head` are the nodes that go into the header band (moved, not copied), `counts` one
     * line of text under the title, `level` 1 or 2. Everything else that `node` holds becomes the body.
     */
    function make(node, opt) {
        if (!node || node.hasAttribute('data-fold-level')) return node;
        var level = opt.level || 1, id = node.id || opt.id;
        if (!node.id && id) node.id = id;
        /* a filter can show a fold open without changing what the reader chose */
        var open = opt.forceOpen ? true : id in chosen ? chosen[id] === 1 : opt.defaultOpen === true;
        var head = el('div', 'fs-head'), main = el('div', 'fs-main'), side = el('div', 'fs-side');
        (opt.head || []).forEach(function (h) { if (h) main.appendChild(h); });
        if (opt.counts) { var c = el('p', 'fs-counts'); c.textContent = opt.counts; main.appendChild(c); }
        var bodyId = (id || 'fold') + '-body';
        var btn = el('button', 'fs-toggle');
        btn.type = 'button';
        btn.setAttribute('aria-controls', bodyId);
        btn.setAttribute('data-label', opt.label || (main.textContent || '').trim().slice(0, 80));
        btn.appendChild(chev(level === 1 ? 14 : 12));
        side.appendChild(btn);
        head.appendChild(main); head.appendChild(side);
        var fold = el('div', 'fold'), inner = el('div', 'fold-i'), body = el('div', 'fs-body');
        fold.id = bodyId;
        while (node.firstChild) body.appendChild(node.firstChild);
        inner.appendChild(body); fold.appendChild(inner);
        node.appendChild(head); node.appendChild(fold);
        node.classList.add(level === 1 ? 'fsec' : 'fsub');
        node.setAttribute('data-fold-level', String(level));
        setFold(node, open);
        head.addEventListener('click', function (e) {
            if (e.target.closest('a, input, label, select, textarea, button:not(.fs-toggle)')) return;
            if (e.target.closest('.fs-toggle')) return;
            toggle(node);
        });
        btn.addEventListener('click', function (e) { e.stopPropagation(); toggle(node); });
        if (level === 1 && window.ResizeObserver) headObserver.observe(head);
        return node;
    }
    /* parts pin under their section's header, whose height varies: each section carries it as --head-h */
    var headObserver = window.ResizeObserver ? new ResizeObserver(function (entries) {
        entries.forEach(function (e) { if (e.target.parentElement) e.target.parentElement.style.setProperty('--head-h', e.target.offsetHeight + 'px'); });
    }) : null;

    /* cards: details behind More / Less (not remembered; the list redraws on every search) */
    function setCard(card, open) {
        card.setAttribute('data-collapsed', open ? '0' : '1');
        var f = card.querySelector('.fold'), b = card.querySelector('.fs-more');
        if (f) { f.setAttribute('data-open', open ? '1' : '0'); if (open) f.removeAttribute('inert'); else f.setAttribute('inert', ''); }
        if (b) {
            b.setAttribute('aria-expanded', String(open));
            b.firstChild.textContent = open ? T('Less') : T('More');
            b.setAttribute('aria-label', open ? T('Hide details') : T('Show details'));
        }
    }
    doc.addEventListener('click', function (e) {
        var b = e.target.closest('.fs-more');
        if (!b) return;
        var card = b.closest('[data-card]');
        if (card) { var open = card.getAttribute('data-collapsed') !== '0'; setCard(card, open); if (open) rise(card.querySelector('.fold')); if (Fold.onCard) Fold.onCard(card); }
    });

    /* the page's Expand all / Collapse all */
    function tools(host, where) {
        if (!host || doc.querySelector('.fold-tools')) return;
        var t = el('div', 'fold-tools');
        t.setAttribute('role', 'group');
        t.setAttribute('aria-label', T('Open or close all sections'));
        var a = el('button', 'fold-tool', T('Expand all')), b = el('button', 'fold-tool', T('Collapse all'));
        a.type = b.type = 'button';
        a.addEventListener('click', function () { all(true); });
        b.addEventListener('click', function () { all(false); });
        t.appendChild(a); t.appendChild(b);
        if (where === 'append') host.appendChild(t);
        else if (where === 'after') host.parentNode.insertBefore(t, host.nextSibling);
        else host.parentNode.insertBefore(t, host);
    }

    /* opens every fold around `target` (at once), then scrolls it into view below the pinned headers */
    function openTo(target, smooth) {
        if (!target) return;
        var chain = [], n = target.closest('[data-fold-level]');
        if (n === target) n = n.parentElement && n.parentElement.closest('[data-fold-level]');
        while (n) { chain.unshift(n); n = n.parentElement && n.parentElement.closest('[data-fold-level]'); }
        var cardFold = target.closest('[data-card]');
        root.classList.add('fold-no-anim');
        chain.forEach(function (c) { if (!isOpen(c)) { setFold(c, true); remember(c.id, true); } });
        if (target.hasAttribute('data-fold-level') && !isOpen(target)) { setFold(target, true); remember(target.id, true); }
        if (cardFold && target !== cardFold) setCard(cardFold, true);
        void root.offsetWidth;
        requestAnimationFrame(function () { root.classList.remove('fold-no-anim'); });
        var offset = top0();
        chain.forEach(function (c) { var h = headOf(c); if (h) offset += h.offsetHeight; });
        var y = target.getBoundingClientRect().top + window.scrollY - offset - 12;
        if (smooth && motion()) glide(Math.max(0, y), JUMP, easeOut); else window.scrollTo({ top: Math.max(0, y), behavior: 'instant' });
    }
    function targetOf(hash) {
        if (!hash || hash.length < 2) return null;
        try { return doc.getElementById(decodeURIComponent(hash.slice(1))); } catch (e) { return null; }
    }
    doc.addEventListener('click', function (e) {
        if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
        var a = e.target.closest('a[href^="#"]');
        if (!a) return;
        var t = targetOf(a.getAttribute('href'));
        if (!t) return;
        e.preventDefault();
        if (history.pushState) history.pushState(null, '', a.getAttribute('href'));
        if (t.closest('[data-fold-level]') || t.closest('[data-card]')) { openTo(t, true); return; }
        /* any other jump within the page glides there too, below whatever is pinned at the top */
        var y = t.getBoundingClientRect().top + window.scrollY - top0() - (parseFloat(getComputedStyle(root).scrollPaddingTop) || 12);
        if (motion()) glide(Math.max(0, Math.min(y, pageEnd())), JUMP, easeOut); else window.scrollTo({ top: Math.max(0, y), behavior: 'instant' });
        if (t.tabIndex < 0 && !/^(A|BUTTON|INPUT|SELECT|TEXTAREA)$/.test(t.tagName)) { t.setAttribute('tabindex', '-1'); }
        t.focus({ preventScroll: true });
    });
    window.addEventListener('hashchange', function () { openTo(targetOf(location.hash), false); });

    /* printing shows everything */
    var printOpen = null;
    window.addEventListener('beforeprint', function () {
        printOpen = [];
        Array.prototype.forEach.call(doc.querySelectorAll('[data-fold-level], [data-card]'), function (n) {
            printOpen.push([n, n.getAttribute('data-collapsed') === '0']);
            if (n.hasAttribute('data-card')) setCard(n, true); else setFold(n, true);
        });
    });
    window.addEventListener('afterprint', function () {
        (printOpen || []).forEach(function (p) { if (p[0].hasAttribute('data-card')) setCard(p[0], p[1]); else setFold(p[0], p[1]); });
        printOpen = null;
    });

    /* a page bar that sticks to the top of the window across its whole width (the home page index on phones) */
    function measureTop() {
        var h = 0;
        Array.prototype.forEach.call(doc.querySelectorAll('[data-fold-bar]'), function (b) {
            var cs = getComputedStyle(b);
            if ((cs.position === 'sticky' || cs.position === 'fixed') && parseFloat(cs.top) <= 1 && b.offsetWidth > window.innerWidth * 0.6) h = Math.max(h, b.offsetHeight);
        });
        root.style.setProperty('--fold-top', h + 'px');
    }
    window.addEventListener('resize', measureTop, { passive: true });
    if (window.ResizeObserver) {
        var barObserver = new ResizeObserver(measureTop);
        var watchBars = function () { Array.prototype.forEach.call(doc.querySelectorAll('[data-fold-bar]'), function (b) { barObserver.observe(b); }); };
        if (doc.readyState === 'loading') doc.addEventListener('DOMContentLoaded', watchBars); else watchBars();
    }

    var plural = function (n, one, many) { var d = window.I18N, r = d && d[many]; if (r && typeof r === 'object') { r = r[new Intl.PluralRules(root.lang).select(n)] || r.other; return r.indexOf('{n}') >= 0 ? r.replace('{n}', n) : n + ' ' + r; } return n + ' ' + (n === 1 ? one : many); };
    var count = function (scope, sel) { return scope.querySelectorAll(sel).length; };
    var join = function (parts) { return parts.filter(Boolean).join(' · '); };

    /* ---------- the site's structures ---------- */

    /* lecture notes: every section is a fold, every numbered part inside it a fold one level down. A section marked .is-story (the
       Fig. 13 story) reads open: only its parts whose heading is marked .pwork ("the working") fold, one level down */
    function papers() {
        Array.prototype.forEach.call(doc.querySelectorAll('.paper .psec'), function (sec) {
            var h3 = sec.querySelector(':scope > h3');
            if (!h3) return;
            var html = sec.innerHTML;
            var eqs = (html.match(/\\\[/g) || []).length + count(sec, '.katex-display');
            var parts = count(sec, ':scope > h4');
            var counts = join([parts && plural(parts, 'part', 'parts'), eqs && plural(eqs, 'equation', 'equations'),
                count(sec, '.pfig') && plural(count(sec, '.pfig'), 'figure', 'figures'), count(sec, '.pbox') && plural(count(sec, '.pbox'), 'box', 'boxes')]);
            /* group each h4 with what follows it, up to the next h4 */
            var h4s = sec.querySelectorAll(':scope > h4'), story = sec.classList.contains('is-story');
            Array.prototype.forEach.call(h4s, function (h4, i) {
                var part = el('section', 'ppart');
                var n = h4.querySelector('.psub__n');
                part.id = h4.id || sec.id + '-' + (n ? n.textContent.trim().replace(/\W+/g, '-') : i + 1);
                if (h4.id === part.id) h4.removeAttribute('id');
                sec.insertBefore(part, h4);
                var next = h4.nextSibling;
                part.appendChild(h4);
                while (next && !(next.nodeType === 1 && next.tagName === 'H4')) { var after = next.nextSibling; part.appendChild(next); next = after; }
                if (story && !h4.classList.contains('pwork')) return;
                make(part, { level: story ? 1 : 2, head: [h4], label: h4.textContent.trim() });
            });
            if (story) return;
            make(sec, { level: 1, head: [h3], counts: counts, label: h3.textContent.replace('★', '').trim() });
        });
        var head = doc.querySelector('.paper__head');
        if (head && doc.querySelector('.psec')) tools(head, 'append');
    }

    /* "From symbols to code": called by sim.js once the walkthrough has drawn itself */
    function walk(host) {
        if (!host || host.hasAttribute('data-fold-level')) return;
        var h2 = host.querySelector('.walk__head h2');
        var steps = count(host, '.walk__steps > li');
        make(host, { level: 1, head: [h2], counts: join([steps && plural(steps, 'step', 'steps'), T('each formula beside the code that computes it and its value now')]), label: T('From symbols to code') });
        var t = doc.querySelector('.fold-tools');
        if (!t) { var p = doc.querySelector('.paper__head'); tools(p || host, p ? 'append' : 'before'); }
        if (location.hash) openTo(targetOf(location.hash), false);
    }

    function figuresInCatalog() { var seen = {}, n = 0; (window.SIMULATIONS || []).forEach(function (x) { if (!seen[x.fig]) { seen[x.fig] = 1; n++; } }); return n; }
    /* "7 projects, 4 shown here"; without a known total, the cards on the page */
    function ofAll(shown, all, one, many) { return all ? plural(all, one, many) + (shown && shown < all ? T(', {n} shown here', { n: shown }) : '') : plural(shown, one, many); }
    function projectsLine(sec) {
        var line = sec.querySelector('.fs-counts'), shown = count(sec, 'article'); if (!line || !window.fetch || !window.DOMParser) return;
        fetch('portfolios.html').then(function (r) { if (!r.ok) throw 0; return r.text(); }).then(function (html) {
            var all = new DOMParser().parseFromString(html, 'text/html').querySelectorAll('article.proj').length;
            line.textContent = ofAll(shown, all, 'project', 'projects');
        }).catch(function () { line.textContent = ''; });
    }

    /* the home page: Positions, Education, Research, Simulations, Skills */
    function home() {
        var secs = doc.querySelectorAll('main .section[id]');
        if (!secs.length || !doc.querySelector('.layout')) return;
        var units = {
            positions: function (s) { return plural(count(s, 'article.entry'), 'role', 'roles'); },
            education: function (s) { return plural(count(s, 'h3'), 'qualification', 'qualifications'); },
            /* Projects and figures: the cards on this page are a selection, so the number comes from the list itself and the
               line says how many of them are shown here. Figures: the distinct figure numbers of the catalog (catalog.js, which
               the home page loads). Projects: the project articles of the Projects page, read once (below); until that answer
               arrives the line is empty, never a wrong number. */
            research: function () { return '\u00a0'; },
            simulations: function (s) { return ofAll(count(s, 'article'), figuresInCatalog(), 'figure', 'figures'); },
            skills: function (s) { return plural(count(s, 'dt'), 'area', 'areas'); }
        };
        Array.prototype.forEach.call(secs, function (sec, i) {
            var h2 = sec.querySelector(':scope > h2');
            if (!h2) return;
            var num = el('span', 'fs-num', String(i + 1).padStart(2, '0'));
            h2.insertBefore(num, h2.firstChild);
            var c = units[sec.id] ? units[sec.id](sec) : '';
            make(sec, { level: 1, head: [h2], counts: /^0 /.test(c) ? '' : c, label: h2.textContent.replace(/^\d+/, '').trim() });
            if (sec.id === 'research') projectsLine(sec);
        });
        tools(secs[0], 'before');
    }

    /* the Portfolios page: every project, and every numbered part inside it */
    function portfolios() {
        Array.prototype.forEach.call(doc.querySelectorAll('article.proj'), function (proj) {
            var band = proj.querySelector(':scope > .proj__band'), h2 = proj.querySelector('.proj__head h2');
            if (!band || !h2) return;
            Array.prototype.forEach.call(proj.querySelectorAll('.proj__part'), function (part, i) {
                var h3 = part.querySelector(':scope > h3');
                if (!h3) return;
                if (!part.id) part.id = proj.id + '-part-' + (i + 1);
                make(part, { level: 2, head: [h3], label: h3.textContent.trim() });
            });
            var num = band.querySelector('.proj__num'), bits = Array.prototype.map.call(band.querySelectorAll(':scope > p, :scope > span:last-child'), function (x) { return x.textContent.trim(); });
            var title = el('h2', 'fs-title');
            title.id = h2.id;
            if (num) title.appendChild(el('span', 'fs-num', num.textContent.trim()));
            title.appendChild(doc.createTextNode(h2.textContent.trim()));
            h2.remove();
            band.remove();
            make(proj, { level: 1, head: [title], counts: join(bits), label: title.textContent.replace(/^\d+/, '').trim() });
        });
        var first = doc.querySelector('article.proj');
        if (first) tools(first, 'before');
    }

    /* a reader who arrives with #target is taken there; when the mathematics is typeset the page grows, so go again
       unless the reader has started scrolling */
    var moved = false;
    ['wheel', 'touchmove', 'keydown'].forEach(function (ev) { window.addEventListener(ev, function () { moved = true; }, { once: true, passive: true }); });
    doc.addEventListener('typeset', function () { if (location.hash && !moved) openTo(targetOf(location.hash), false); });

    function boot() {
        measureTop();
        home();
        portfolios();
        papers();
        if (location.hash) openTo(targetOf(location.hash), false);
    }
    /* A page that loads this script after everything it folds (data-now on the tag) folds at once, before its first frame, and the
       reader never sees the cards open and then snap shut while the rest of the page still loads (Numa, 3 November 2026). */
    var now = doc.currentScript && doc.currentScript.hasAttribute('data-now');
    if (doc.readyState === 'loading' && !now) doc.addEventListener('DOMContentLoaded', boot); else boot();

    var Fold = window.Fold = { make: make, walk: walk, all: all, openTo: openTo, setCard: setCard, onCard: null, onAll: null, tools: tools };
})();
