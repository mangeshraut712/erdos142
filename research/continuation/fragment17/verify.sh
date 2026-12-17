#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 check.py > "$tmp"
python3 geometry.py >> "$tmp"
diff -u results.txt "$tmp"
cat "$tmp"
