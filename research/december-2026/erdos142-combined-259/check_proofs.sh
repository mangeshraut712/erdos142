#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for p in conditional selection switches swap exact geometry cuts saturation witness lifts core; do
 python3 "$p.py" >"$tmp/$p.log"
 cmp "$tmp/$p.log" "$p.log"
 echo "$p passed"
done
python3 audit.py
