#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
EXTERNAL="${LEAN_HOME142:-$(cd ../../.. && pwd)/.verification-runs/dec13-prize/external}"
export LEAN_PATH="$PWD:$(cat "$EXTERNAL/mathpath.txt")"
export LEAN_NUM_THREADS=1
exec "$EXTERNAL/lean-4.34.1-darwin_aarch64/bin/lean" -DautoImplicit=false -DwarningAsError=true "$@"
