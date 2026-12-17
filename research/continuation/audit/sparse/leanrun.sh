#!/bin/sh
set -eu
umask 077
P=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
R=$(CDPATH= cd -- "$P/../../../.." && pwd)
D="${LEAN_HOME142:-$R/.verification-runs/dec13-prize/external}"
export LEAN_PATH="$P:$(cat "$D/mathpath.txt")"
export LEAN_NUM_THREADS=2
cd "$P"
exec "$D/lean-4.34.1-darwin_aarch64/bin/lean" -DautoImplicit=false "$@"
