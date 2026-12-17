#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -f "$tmp/test" "$tmp/build" "$tmp/dense"; rmdir "$tmp"' EXIT
python3 -B test.py > "$tmp/test" &
a=$!
python3 -B build.py > "$tmp/build" &
b=$!
python3 -B dense.py > "$tmp/dense" &
c=$!
wait "$a"
wait "$b"
wait "$c"
cmp results.txt "$tmp/test"
cmp built.txt "$tmp/build"
cmp dense.txt "$tmp/dense"
echo "All three replays matched."
