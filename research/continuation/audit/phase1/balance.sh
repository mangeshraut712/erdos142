#!/bin/sh
# Private offline build against the Dec 13 pinned public proof closure.
set -eu
umask 077
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
root=$(CDPATH='' cd -- "$here/../../../.." && pwd -P)
ext="$root/.verification-runs/dec13-prize/external"
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH"
export LEAN_NUM_THREADS=1
cd "$here"
mkdir -p tmp
lean --version
compile_module () {
  nice -n 9 lean -j1 -DautoImplicit=false -DwarningAsError=true -o "tmp/$1.olean" "$1.lean"
}
case "${1:-all}" in
  core|all)
    export LEAN_PATH="$here/tmp:$(cat "$ext/mathpath.txt")"
    compile_module BalanceCore
    ;;
esac
case "${1:-all}" in
  public|all)
    export LEAN_PATH="$here/tmp:$ext/groups:$(cat "$ext/proof-build/leanpath.txt")"
    compile_module BalanceOAI
    ;;
  core) ;;
  *) exit 2 ;;
esac
