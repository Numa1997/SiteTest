/* Fig. 13: where an id lives (20 December 2026).
   The story is one page; the working of every chapter, the appendices and the data log are pages of their own (see tools/fig13/story_build.py).
   The text of the story still links to its equations, sections and tables as before (#eq-5-3, #s-7-2, #tab-6-1 ...). A link, or an address
   with such a #id, whose target is not on the page in view goes to the page that holds it: fig13-where.json lists the ids that are on the
   subpages, and an id that is in neither the page nor the list is on the story page. Without JavaScript such a link does nothing. */
(function () {
    'use strict';
    var me = document.currentScript, base = me && me.src ? me.src.replace(/fig13-where\.js(\?.*)?$/, '') : '../scripts/';
    var sub = document.body.hasAttribute('data-f13-sub'), here = document.body.getAttribute('data-f13page') || 'main';
    var map = null, waiting = [];
    function load(cb) {
        if (map) { cb(map); return; }
        waiting.push(cb);
        if (waiting.length > 1) return;
        fetch(base + 'fig13-where.json').then(function (r) { return r.json(); }).then(function (m) { map = m; waiting.splice(0).forEach(function (f) { f(m); }); }).catch(function () { waiting = []; });
    }
    function pageOf(id, m) { var k = m.ids[id]; return k === undefined ? 'main' : m.pages[k]; }
    function url(name, id) { return (name === 'main' ? (sub ? '../momentum-spirographs.html' : 'momentum-spirographs.html') : (sub ? '' : 'fig13/') + name + '.html') + '#' + id; }
    function decode(h) { try { return decodeURIComponent(h.replace(/^#/, '')); } catch (e) { return h.replace(/^#/, ''); } }
    function missing(id) { return id && !document.getElementById(id); }
    function go(id) {
        load(function (m) { var p = pageOf(id, m); if (p !== here) location.href = url(p, encodeURIComponent(id)); });
    }
    document.addEventListener('click', function (e) {
        if (e.defaultPrevented || e.button || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;
        var a = e.target.closest && e.target.closest('a[href^="#"]');
        if (!a) return;
        var id = decode(a.getAttribute('href'));
        if (missing(id)) { e.preventDefault(); e.stopPropagation(); go(id); }
    }, true);
    /* hover, focus or touch: give the link its real address, so that "open in a new tab" and "copy link" work */
    function fix(e) {
        var a = e.target.closest && e.target.closest('a[href^="#"]');
        if (!a) return;
        var id = decode(a.getAttribute('href'));
        if (!missing(id)) return;
        load(function (m) { var p = pageOf(id, m); if (p !== here && a.getAttribute('href').charAt(0) === '#') a.setAttribute('href', url(p, encodeURIComponent(id))); });
    }
    ['mouseover', 'focusin', 'touchstart'].forEach(function (n) { document.addEventListener(n, fix, { passive: true }); });
    function arrive() {
        var id = decode(location.hash);
        if (missing(id)) go(id);
        else if (id && sub) {        /* the page is drawn near the window only: land again once the layout above the target has settled */
            var moved = false;
            ['wheel', 'touchstart', 'keydown', 'mousedown'].forEach(function (n) { window.addEventListener(n, function () { moved = true; }, { passive: true }); });
            [350, 900, 1800].forEach(function (t) { setTimeout(function () { var e = document.getElementById(id); if (!moved && e) e.scrollIntoView(); }, t); });
        }
    }
    window.addEventListener('hashchange', arrive);
    if (document.readyState === 'complete') arrive(); else window.addEventListener('load', arrive);
})();
