# public/scripts/blockstore.js: blocks of a stored pack

Used by Fig. 10 (and Fig. 9). A *pack* is one file in R2 that holds many small zlib blocks one after another. Its *index* holds
40 bytes per block: the block's start and length (two 32-bit integers, little-endian) and its SHA-256.

`Sim.blocks(sim, host)` returns a small store. `get(pack, idx, [k, …])` opens the newest run through `simdata.js`, reads the index
(checked by `simdata.js` against the run's list of fingerprints), fetches each block with an HTTP byte-range request, compares its
SHA-256 with the index and unpacks it with the browser's `DecompressionStream`. A block that differs is refused with an error and is
not kept. Blocks already read are kept in memory. `file(name)` gives a whole checked file of the run. `run()` gives the address of the run, `fail(err)` shows the error on the page.
It computes no physics.

A failed request is not remembered: the next `get` or `file` asks again, and an answer that passes its checks removes the
failure notice. `fail` and a later success are also written into `window.__simData`, which the live check reads.
