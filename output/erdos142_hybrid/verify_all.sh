#!/bin/sh
# From the repository root, use PYTHON=.venv/bin/python sh output/erdos142_hybrid/verify_all.sh
set -eu
p=$(command -v "${PYTHON:-python3}")
case "$p" in
  /*) ;;
  *) p="$PWD/$p" ;;
esac
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
for pair in "verify_tower tower" "check_suffix suffix" "check_copy copy" "check_positive positive" "check_geometry geometry"
do
    set -- $pair
    "$p" -B "$1.py" > "$w/$2_checks.json"
    cmp "$2_checks.json" "$w/$2_checks.json"
    printf '%s replay passed\n' "$1"
done
"${CXX:-c++}" -std=c++17 -O2 -Wall -Wextra -pedantic -fsanitize=undefined \
    -fno-sanitize-recover=undefined replay.cpp -o "$w/replay"
"$w/replay" > "$w/replay.json"
cmp replay.json "$w/replay.json"
rc=0
"$w/replay" 560520 > "$w/negative_control.json" || rc=$?
test "$rc" = 1
cmp negative_control.json "$w/negative_control.json"
printf 'C++ replay and negative control passed\n'
"$p" -B check_run.py "$w" > "$w/run_checks.json"
cmp run_checks.json "$w/run_checks.json"
printf 'Margins and rational constant enclosures passed\n'
sed -n '/^~~~python$/,/^~~~$/p' upper.md | sed '1d;$d' > "$w/rank.py"
"$p" -B "$w/rank.py" > "$w/rank.txt"
grep -x '48 schedule tests passed' "$w/rank.txt"
