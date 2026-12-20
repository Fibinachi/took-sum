Sums every value in the exact byte sequence took=<1-30 digits>ms. Case
sensitive; no spaces, signs or separators; took=007ms is 7; 31 digits or more
adds nothing, nor does took= 12ms, took=12 ms, took=1.5ms, took=12s, took=ms,
took: or took_ms=. The sum is exact past 2^64 (Python int).

Reads the one file in $MAKEFUN_INPUT_DIR (default /input) and writes its
decimal sum to $MAKEFUN_OUTPUT_DIR/<id>.out (default /output).

Run: MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
