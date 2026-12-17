#!/bin/sh
set -eu
cd "$(dirname "$0")"
ext=$(cd ../../dec13-prize/external && pwd)
export LEAN_PATH="$(cat "$ext/mathpath.txt")" LEAN_NUM_THREADS=2 TMPDIR=$PWD
exec "$ext/lean-4.34.1-darwin_aarch64/bin/lean" -DautoImplicit=false "$@"
