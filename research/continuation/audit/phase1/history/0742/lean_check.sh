#!/bin/sh
set -eu
umask 077
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
root=$(CDPATH='' cd -- "$here/../../../.." && pwd -P)
ext="$root/.verification-runs/dec13-prize/external"
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH"
export LEAN_NUM_THREADS=1 LEAN_PATH="$(cat "$ext/mathpath.txt")"
cd "$here"
lean --version
nice -n 8 lean -j1 -DautoImplicit=false -DwarningAsError=true "${1:-Gram.lean}"
