#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -f "$tmp/results" "$tmp/paid"; rmdir "$tmp"' EXIT
python3 check.py > "$tmp/results"
cmp results.txt "$tmp/results"
python3 paid.py > "$tmp/paid"
cmp paid.txt "$tmp/paid"
echo 'Both finite checks reproduced.'
