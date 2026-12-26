# finder.js: the data finder

[`public/scripts/finder.js`](../../public/scripts/finder.js), with [`public/styles/finder.css`](../../public/styles/finder.css), since
26 December 2026. [player.js](player.md) calls it from a figure's play sheet, so no figure needs code of its own.

## What it does, in plain words

A reader chooses a range for each setting of a figure and, if wanted, a range for one result. The finder says how many stored rows
match, lists them 25 at a time, downloads them as a CSV file, and sets the figure to a row that is clicked (or chosen with Enter).
It downloads nothing until a button needs it. It reads only the figure's stored files, through [simdata.js](simdata.md), which checks
each file's SHA-256.

## How a page uses it

`Sim.finder(options)`; the options are listed in the comment at the top of the file. In short:

| Option | Meaning |
|---|---|
| `after` | element the finder is placed after |
| `file` | base name of the CSV |
| `store` | promise of the `SimData` generation (run address, hashes) |
| `outer` | the parameter whose value picks the files |
| `files`, `open` | names of the files of one outer value; load them as tables |
| `params` | the settings: key, symbol, unit, min, max, step, current value |
| `columns` | the results: `stored` names the file a number is read from, or `how` gives the formula of a derived one |
| `pick` | set the figure to a chosen row |

## Rules it keeps

- The count is shown before anything is listed. Without a result filter it is the product of the ranges; with one, the files are read one
  outer value at a time, and changing the form cancels the count.
- A CSV holds at most 200 000 rows. Its comment lines give the title, the run address, the SHA-256 of every file read, the unit of every
  column, whether it was read or derived, the number of rows and the filter.
- The page says below the form which columns are read directly and which are derived.
- Words go through `T()`, so `finder.js` is in the `SCRIPTS` list of `tools/i18n/build.py`. The stylesheet uses logical properties, so
  Arabic pages need no mirrored copy. Below 560 px the form stacks and the table scrolls sideways.
