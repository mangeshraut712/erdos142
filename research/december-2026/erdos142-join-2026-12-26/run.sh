#!/bin/sh
set -eu
cd "$(dirname "$0")"
"${LEAN:-lean}" Join.lean > lean.log
test "$(grep -c 'depends on axioms' lean.log)" -eq 5
if grep -Eq 'sorryAx|error:|warning:' lean.log; then exit 1; fi
python3 check.py > verification.txt
cat lean.log verification.txt
