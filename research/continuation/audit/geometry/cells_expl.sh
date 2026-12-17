#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export TMPDIR="$PWD/replay"
./local.sh revise_cells.py
clang++ -O3 -std=c++17 -Wall -Wextra cells_expl.cpp -o replay/cells_exp
./local.sh - <<'PY' > replay/cell_parameters
from seven_cert import KNOTS,NEW
for r,g in KNOTS: print(r,g)
for p,rows in NEW:
    print(p,len(rows))
    for row in rows:print(*row)
print(118900,16670,199700)
PY
./replay/cells_exp "$1" "${2:-1003000000}" go < replay/cell_parameters > replay/cell_temp
grep -vE '^(density |nested )' replay/cell_temp
