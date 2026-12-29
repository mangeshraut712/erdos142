#!/bin/sh
set -eu
cd "$(dirname "$0")"
"${LEAN:-lean}" Block.lean > lean.log
test "$(grep -c 'depends on axioms' lean.log)" -eq 6
if grep -Eq 'sorryAx|error:|warning:' lean.log; then exit 1; fi
python3 test.py > tests.log
cat lean.log tests.log
