#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
ext=$(cd ../../dec13-prize/external && pwd)
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH" LEAN_PATH="$PWD:$(cat "$ext/mathpath.txt")" LEAN_NUM_THREADS=2 TMPDIR=$PWD
leanchecker -v "$@"
