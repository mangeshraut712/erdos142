#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")/.."
P="$(pwd)"
R="$(cd ../.. && pwd)"
mkdir -p "$P/tmp"
D="$(mktemp -d "$P/tmp/gate.XXXXXXXX")"
echo "Temporary output in $D"
export TMPDIR="$D" PYTHONPATH="$R/.verification-runs/dec13-prize/math-wheels"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1
python3 -B certificates/gate_duals.py >"$D/identities.json"
cmp "$D/identities.json" certificates/gate_replay.json
python3 -B certificates/print_gates.py >"$D/table.tex"
cmp "$D/table.tex" GATE_TABLE.tex
python3 -B certificates/make_gates.py >"$D/GateClosed.lean"
cmp "$D/GateClosed.lean" lean/GateClosed.lean
"$R/.venv/bin/python" -B certificates/gate_duals.py --challenge >"$D/challenge.json"
cmp "$D/challenge.json" certificates/gate_replay.json
echo 'Gate tables and exact inequalities verified'
"$R/.venv/bin/python" -B certificates/gate_volume.py 560684 --write-cpp "$D/eval.cpp"
clang++ -O3 -std=c++17 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all "$D/eval.cpp" -o "$D/eval"
"$D/eval" >"$D/witness.json"
"$R/.venv/bin/python" -B certificates/gate_volume.py 560684 >"$D/full.json"
cmp "$D/full.json" certificates/gate_volume.json
python3 -B - "$D" <<'PY'
from pathlib import Path
import sys,json
p=Path(sys.argv[1])
a=json.loads((p/'witness.json').read_text())
b=json.loads((p/'full.json').read_text())
assert a==b['witness']
assert a['rate']==560684 and a['node_margins']==[542,630,846]
print('C++17 UBSan and Python witnesses agree. Coefficient in',b['algebra']['coefficient_times_1e10'],'in units of 1e-10')
PY
