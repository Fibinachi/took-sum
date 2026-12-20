# Smallest Log Timing Extractor

Entry for the make.fun "Smallest Log Timing Extractor" code competition
(python3.13).

## Task

Sum every millisecond value in a log, where a value is marked by the exact byte
sequence `took=<digits>ms`:

- the digits (1 to 30 of them) sit immediately after `took=`; a run of 31 or
  more digits followed by `ms` counts for nothing
- `ms` sits immediately after the digits
- matching is case sensitive, so `Took=` and `TOOK=` count for nothing
- near misses count for nothing: `took:`, `took `, `took_ms=`, `took_total=`,
  `tooks=`, `took=12s`, `took=12sec`, `took=1.5ms`, `took=1e3ms`, `took=-5ms`,
  `took=+5ms`, `took= 12ms`, `took=12 ms`, `took=ms`
- `mytook=7ms` counts 7 (no word boundary is required before `took=`)
- values may have leading zeros (`took=007ms` is 7) and run to 30 digits, so
  sums pass 2^64; Python's arbitrary precision `int` keeps them exact

## Grading protocol

- input: one file at `$MAKEFUN_INPUT_DIR/<id>.in` (default `/input`)
- output: the answer at `$MAKEFUN_OUTPUT_DIR/<id>.out` (default `/output`)
- the answer is the decimal sum, zero when nothing counts, with no leading zero,
  no sign, no separators
- outputs are compared line by line, trailing whitespace and a final newline are
  not judged

## How it works

`main.py` finds the single `*.in` file, reads it as bytes, sums every match of
the byte regex `took=(\d{1,30})ms` across the whole file, and writes the total.
The `{1,30}` bound is required: with a plain `\d+` a 31-digit run before `ms`
would match and be added wrongly.

One regex pass over the bytes keeps it linear in the input size, which is far
inside the 4 second cap for 20,000 lines of 500 characters (measured 0.14 s on a
10 MB input). Reading bytes rather than text means LF and CRLF line endings and
a missing final line end need no special case, and blank-only input naturally
sums to 0.

The number is written with no trailing newline; the grader accepts an optional
newline or CR before it. The output directory is created by the grader
(`grader/program.ts` mkdirs `/output` mode 0777 before each run), so the program
does not create it. The source is deliberately golfed, since the competition
scores the smallest compressed code among entries that pass every test.

## Run

    MAKEFUN_INPUT_DIR=./in MAKEFUN_OUTPUT_DIR=./out python3 -P -s main.py

## License

MIT. See LICENSE.
