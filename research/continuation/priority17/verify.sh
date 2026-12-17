#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
shasum -a 256 -c SHA256SUMS
tmp=$(mktemp -d ./check.XXXXXXXX)
trap 'rm -f "$tmp/audit" "$tmp/lean" "$tmp/replay" "$tmp/compare" "$tmp/torsion"; rmdir "$tmp"' EXIT
python3 -B audit.py > "$tmp/audit"
cmp "$tmp/audit" audit.log
sh ../lean_blocks/certificates/panels/lower/verify.sh > "$tmp/lean"
cmp "$tmp/lean" lean.log
sh ../fresh_review/replay.sh > "$tmp/replay"
cmp "$tmp/replay" replay.log
python3 -B ../behrend_review/tests/compare.py > "$tmp/compare"
cmp "$tmp/compare" comparison.log
python3 -B ../certificates/exact_torsion.py > "$tmp/torsion"
cmp "$tmp/torsion" torsion.json
