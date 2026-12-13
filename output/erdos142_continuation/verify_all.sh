#!/bin/sh
# From the project root, use PYTHON=.venv/bin/python sh output/erdos142_continuation/verify_all.sh
set -eu
umask 077
p=$(command -v "${PYTHON:-python3}")
case "$p" in
  /*) ;;
  *) p="$PWD/$p" ;;
esac
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf "$w"' EXIT
rerun() {
    "$p" -B "$1.py" > "$w/$2"
    cmp "$2" "$w/$2"
    printf '%s passed\n' "$1"
}
rerun verify_family family_checks.json
"${CXX:-c++}" -std=c++17 -O2 -Wall -Wextra -fsanitize=undefined \
    -fno-sanitize-recover=undefined family.cpp -o "$w/replay"
"$w/replay" > "$w/family_cpp.json"
cmp family_cpp.json "$w/family_cpp.json"
cmp "$w/family_checks.json" "$w/family_cpp.json"
"$p" -B verify_limits.py "$w" > "$w/limit_checks.json"
cmp limit_checks.json "$w/limit_checks.json"
printf 'C++ replay and rational error bounds passed\n'
# Change only the nominal rate in a disposable copy and require a margin failure.
sed 's/^RATE = 560583$/RATE = 560595/' verify_family.py > "$w/negative.py"
status=0
"$p" -B "$w/negative.py" > "$w/negative.txt" 2>&1 || status=$?
test "$status" -eq 1
grep -Fq 'assert min(gaps)>=1000, gaps' "$w/negative.txt"
grep -Fxq 'AssertionError: [-10550, -10549, -6006]' "$w/negative.txt"
printf 'Trial rate 0.560595 failed the certificate as expected\n'
rerun family_geometry geometry_checks.json
rerun shift_check shift_checks.json
rerun span_check span_checks.json
rerun reverse_check reverse_checks.json
rerun filters_check filters_checks.json
rerun lifts_check lifts_checks.json
rerun cost_check cost_checks.json
rerun upper_schedule upper_checks.txt
