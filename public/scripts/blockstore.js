/* Numa Koudsie · blocks of a stored pack (Figs. 9 and 10; docs/scripts/blockstore.md)
   A pack is many small zlib blocks in one file in R2; beside it an index lists offset, length and SHA-256 of each.
   The index is one file of the run, checked by simdata.js; a block is fetched by byte range and checked against it
   before it is unpacked. Needs simdata.js. No physics here.

     var store = Sim.blocks('wind_turbine', host);
     store.get('wt_c01.pack', 'wt_c01.idx', [k, ...]).then(function (buffers) { ... });
     store.run()      the address of the run the numbers come from ('' before the first answer) */
(function () {
    'use strict';
    var Sim = window.Sim || (window.Sim = {});
    function hex(buf) {
        return Array.prototype.map.call(new Uint8Array(buf), function (b) { return (b < 16 ? '0' : '') + b.toString(16); }).join('');
    }
    Sim.blocks = function (sim, host) {
        var opened = null, indexes = {}, blocks = {}, address = '';
        function open() {
            return opened || (opened = window.SimData.open(sim, { format: 1, host: host }).then(function (gen) { address = gen.url(''); return gen; }));
        }
        function index(gen, name) {
            return indexes[name] || (indexes[name] = gen.file(name));
        }
        function block(gen, pack, table, k) {
            var key = pack + '#' + k;
            if (blocks[key]) return blocks[key];
            var view = new DataView(table, 40 * k, 40), from = view.getUint32(0, true), size = view.getUint32(4, true), want = hex(table.slice(40 * k + 8, 40 * k + 40));
            blocks[key] = fetch(gen.url(pack), { headers: { Range: 'bytes=' + from + '-' + (from + size - 1) } }).then(function (res) {
                if (res.status !== 206) throw new Error(pack + ': HTTP ' + res.status);
                return res.arrayBuffer();
            }).then(function (buf) {
                if (buf.byteLength !== size) throw new Error(pack + ': expected ' + size + ' bytes, got ' + buf.byteLength);
                return window.crypto.subtle.digest('SHA-256', buf).then(function (digest) {
                    if (hex(digest) !== want) throw new Error(pack + ': SHA-256 of block ' + k + ' differs from its index');
                    return new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer();
                });
            });
            blocks[key].catch(function () { delete blocks[key]; });
            return blocks[key];
        }
        return {
            get: function (pack, idx, ks) {
                return open().then(function (gen) {
                    return index(gen, idx).then(function (table) { return Promise.all(ks.map(function (k) { return block(gen, pack, table, k); })); });
                });
            },
            file: function (name) { return open().then(function (gen) { return index(gen, name); }); },   // a whole file of the run, checked
            run: function () { return address; },
            fail: function (err) { window.SimData.fail(host, err.message); }
        };
    };
})();
