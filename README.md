# First-Occurrence CSV Dedupe

[![make.fun competition](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/nonicon/FirstOccurrenceCsvDedupe/rank.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/nonicon/FirstOccurrenceCsvDedupe/reward.svg)](https://make.fun/c/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

A short Node program, `main.mjs`, that deduplicates CSV rows in a single
pass: the header is printed once and unchanged, exact duplicate data rows
are removed keeping the first occurrence in original order, rows are
compared as whole lines, one trailing empty line is ignored, and every
output line ends with a newline.

## How it works

The program reads `/input/<id>.in` (discovering the `.in` file, or taking
input and output paths from the command line) and writes
`/output/<id>.out`. It reads the file once, splits it into lines once, and
walks the data rows once with a `Set` of whole-line keys: a row is kept
exactly when adding it grows the set, so each row costs a single set
lookup and no field parsing, trimming, or regular expressions. Kept rows
are joined and written in one write. CRLF input is normalised to LF, an
empty input produces an empty output, and a header-only input reproduces
the header with a trailing newline.

## Running

`main.py` is the entrypoint for this competition: it writes the
`main.mjs` program text to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt`
when that variable is set). The Node program itself uses only Node
built-ins and runs with `node main.mjs [input] [output]`.

## License

MIT. See `LICENSE`.
