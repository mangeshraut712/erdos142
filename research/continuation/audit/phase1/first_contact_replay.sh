#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
root=$(CDPATH='' cd -- '../../../..' && pwd -P)
ext="$root/.verification-runs/dec13-prize/external"
mkdir -p first_contact
cd first_contact
export LEAN_PATH="$PWD:$(cat "$ext/mathpath.txt")" LEAN_NUM_THREADS=1
lean="$ext/lean-4.34.1-darwin_aarch64/bin/lean"
"$lean" --version
for src in LocalCuts FractionalRounding QuadraticBudget FlatBridge; do
    cp "../../../lean/$src.lean" "./$src.lean"
    shasum -a256 "$src.lean"
    nice -n 8 "$lean" -j1 -DautoImplicit=false -DwarningAsError=true -o "$src.olean" "$src.lean"
done
printf '%s\n' 'import FlatBridge' 'set_option pp.universes true in' '#check FlatBridge.flat_bridge' '#print FractionalRounding.LargeUpper' '#print FlatBridge.edges' '#print axioms FlatBridge.flat_bridge' > Scope.lean
nice -n 8 "$lean" -j1 -DautoImplicit=false -DwarningAsError=true Scope.lean
