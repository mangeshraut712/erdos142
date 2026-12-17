#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p replay
dest="$(mktemp -d "$PWD/replay/dyadic.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
./local.sh check_dyadic.py > "$dest/rational.json"
cmp dyadic_checks.json "$dest/rational.json"
ruby dyadic_bounds.rb > "$dest/integral.txt"
./local.sh - "$dest" <<'PY'
import sys,json
from pathlib import Path
p=Path(sys.argv[1])
data=json.loads((p/'rational.json').read_text())['bounds']
assert [json.loads(t) for t in (p/'integral.txt').read_text().splitlines()]==[data['rank_upper_1e10'],data['coefficient_1e6']]
print('rational and integer bounds agree',data)
PY
./lean.sh -o DyadicRank.olean DyadicRank.lean > "$dest/DyadicRank.log"
cat "$dest/DyadicRank.log"
if grep -E 'warning|error|[s]orryAx' "$dest/DyadicRank.log"; then exit 1; fi
[ "$(grep -Ec "^'DyadicRank\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/DyadicRank.log")" -eq 2 ]
./lean.sh -o DyadicPerturb.olean DyadicPerturb.lean > "$dest/DyadicPerturb.log"
cat "$dest/DyadicPerturb.log"
if grep -E 'warning|error|[s]orryAx' "$dest/DyadicPerturb.log"; then exit 1; fi
[ "$(grep -Ec "^'DyadicPerturb\..*' depends on axioms: \[propext, Classical.choice, Quot.sound\]$" "$dest/DyadicPerturb.log")" -eq 3 ]
echo 'dyadic rank checks passed'
