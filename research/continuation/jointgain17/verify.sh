#!/bin/sh
set -eu
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -f "$tmp/log"; rmdir "$tmp"' EXIT
for test in check examples shifts; do
    python3 -B "$test.py" > "$tmp/log"
    expected="$test"
    if [ "$test" = check ]; then expected=results; fi
    cmp "$tmp/log" "$expected.txt"
    tail -1 "$tmp/log"
done
