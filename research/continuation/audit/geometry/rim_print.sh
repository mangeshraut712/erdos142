#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
cp rim_summary.tex replay/
cp ../../GATE_TABLE.tex replay/
cd replay
sed 's/geometry_main/geometry_rim/' test-main.tex > test-rim.tex
tectonic --keep-logs -o . test-rim.tex 2>&1 | tail -8
grep -E 'Overfull|Warning|Undefined' test-rim.log || true
pdfinfo test-rim.pdf | head -13
pdftoppm -scale-to 850 -png test-rim.pdf rim-pages
