#!/bin/sh
set -eu
cd "$(dirname "$0")"
: "${LEAN:=lean}"
"$LEAN" --version
"$LEAN" Fibers.lean > lean.log
test "$(grep -c 'depends on axioms' lean.log)" -eq 12
if grep -q sorryAx lean.log; then exit 1; fi
python3 mutations.py
if "$LEAN" Mutated.lean > rejected.log 2>&1; then exit 1; fi
python3 - <<'PY'
from pathlib import Path
import re
lines=Path('Mutated.lean').read_text().splitlines()
errors=[int(x) for x in re.findall(r'Mutated.lean:(\d+):\d+: error:',Path('rejected.log').read_text())]
labels=[next(s.split()[1] for s in reversed(lines[:i]) if s.startswith('theorem ')) for i in errors]
assert len(set(labels))==12 and all(s.startswith('bad_') for s in labels),labels
print('Rejected:',*labels)
PY
python3 verify.py > verification.txt
cat verification.txt
