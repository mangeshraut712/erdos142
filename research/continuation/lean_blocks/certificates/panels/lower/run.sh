#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
ext=$(cd ../../../../../dec13-prize/external && pwd)
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH" LEAN_PATH="$PWD:$(cd .. && pwd):$(cd ../.. && pwd):$(cd ../../.. && pwd):$(cd ../../.. && pwd)/nested:$(cat "$ext/mathpath.txt")" LEAN_NUM_THREADS=2 TMPDIR=$PWD
if [ "$1" = sequential ]; then exec lean -j1 -DautoImplicit=false -DwarningAsError=true checker/Replay.lean; fi
if [ "$1" = replay ]; then shift; exec leanchecker -v "$@"; fi
for f in "$@"; do
  echo "checking $f"
  lean -DautoImplicit=false -DwarningAsError=true -o "$f.olean" "$f.lean"
done
