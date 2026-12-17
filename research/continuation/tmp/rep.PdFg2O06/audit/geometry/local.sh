#!/bin/sh
set -eu
umask 077
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1
export G="$(CDPATH='' cd -- "$(dirname "$0")" && pwd)"
export R="$(CDPATH='' cd -- "$G/../../../../../.." && pwd)"
export E="$R/output/erdos142_dec13/envelope"
export TMPDIR="$G/replay" PYTHONPATH="$R/.verification-runs/dec13-prize/math-wheels:$E"
cd "$G"
exec "$R/.venv/bin/python" -B "$@"
