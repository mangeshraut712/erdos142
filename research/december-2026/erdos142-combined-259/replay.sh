#!/bin/sh
set -eu
cd "$(dirname "$0")"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
for p in cuts geometry witness exact swap switches lifts saturation audit_sample core critical exhaustive_check; do
 case "$p" in
    audit_sample) name=sample;;
    exhaustive_check) name=fullcheck;;
    *) name=$p;;
 esac
 echo "Testing $p"
 python3 "$p.py" > "$out/$name.log"
 cmp "$name.log" "$out/$name.log"
done
