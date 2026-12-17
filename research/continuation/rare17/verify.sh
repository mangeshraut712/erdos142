#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
file=$(mktemp)
trap 'rm -f "$file"' EXIT
python3 test.py >"$file"
python3 search.py >>"$file"
diff -u results.txt "$file"
cat "$file"
