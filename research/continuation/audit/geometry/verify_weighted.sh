#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/weighted.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_weighted.py > "$dest/rational.json"
cmp weighted_checks.json "$dest/rational.json"
ruby weighted_bounds.rb > "$dest/independent.json"
./local.sh - "$dest" <<'PY'
import sys,json
from pathlib import Path
p=Path(sys.argv[1])
data=json.loads((p/'rational.json').read_text())
assert json.loads((p/'independent.json').read_text())==data['constants_1e10']
print('constant enclosures agree',data['constants_1e10'])
print(data['projections'],'pairings,',data['split_cases'],'weight tests,',len(data['count_cases']),'counts')
PY
./lean.sh -o DyadicRank.olean DyadicRank.lean > "$dest/DyadicRank.log"
./lean.sh WeightedDyadic.lean > "$dest/WeightedDyadic.log"
cat "$dest/DyadicRank.log" "$dest/WeightedDyadic.log" > "$dest/both.log"
cat "$dest/both.log"
if grep -E 'warning|error|[s]orryAx' "$dest/both.log"; then exit 1; fi
[ "$(grep -Ec "^'.*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/both.log")" -eq 6 ]
[ "$(grep -Ec "^'WeightedDyadic.pair' does not depend on any axioms$" "$dest/both.log")" -eq 1 ]
echo 'weighted dyadic checks passed'
