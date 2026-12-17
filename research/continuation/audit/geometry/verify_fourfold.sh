#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/fourfold.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_four_fold.py > "$dest/rational.json"
cmp four_checks.json "$dest/rational.json"
ruby four_bounds.rb > "$dest/independent.json"
./local.sh - "$dest" <<'PY'
import sys,json
from pathlib import Path
p=Path(sys.argv[1])
data=json.loads((p/'rational.json').read_text())
assert json.loads((p/'independent.json').read_text())==data['bounds']
print('constant enclosures agree',data['bounds'])
print(data['lift_tests'],'lift tests and',sum(data['prime_tests']),'prime tests')
PY
./lean.sh -o DyadicRank.olean DyadicRank.lean > "$dest/DyadicRank.log"
./lean.sh FourFoldRank.lean > "$dest/FourFoldRank.log"
cat "$dest/DyadicRank.log" "$dest/FourFoldRank.log" >"$dest/both.log"
cat "$dest/both.log"
if grep -E 'warning|error|[s]orryAx' "$dest/both.log"; then exit 1; fi
[ "$(grep -Ec "^'.*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/both.log")" -eq 5 ]
echo 'four-fold checks passed'
