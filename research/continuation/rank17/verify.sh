#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
f=$(mktemp)
trap 'rm -f "$f"' EXIT
python3 test.py > "$f"
python3 audit.py >> "$f"
diff -u results.txt "$f"
cat "$f"
