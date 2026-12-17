#!/bin/sh
set -eu
umask 077
G=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
R=$(CDPATH= cd -- "$G/../../../../../.." && pwd)
D="${LEAN_HOME142:-$R/.verification-runs/dec13-prize/external}"
export LEAN_PATH="$G:$(cat "$D/mathpath.txt")"
export LEAN_NUM_THREADS=1 TMPDIR="$G/replay"
cd "$G"
exec "$D/lean-4.34.1-darwin_aarch64/bin/lean" -DautoImplicit=false "$@"
