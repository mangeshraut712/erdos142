#!/bin/sh
# Local replay in a fresh Lean kernel using the frozen build. No network or prior writes.
set -eu
umask 077
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
root=$(CDPATH='' cd -- "$here/../../../.." && pwd -P)
ext="$root/.verification-runs/dec13-prize/external"
src="$root/output/erdos142_dec13/lean"
test -x "$ext/lean-4.34.1-darwin_aarch64/bin/lean"
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH"
export LEAN_NUM_THREADS=1 GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0 GIT_OPTIONAL_LOCKS=0
(cd "$ext" && sh "$src/reproduce.sh" --verify)
export LEAN_PATH="$ext/groups:$(cat "$ext/proof-build/leanpath.txt")"
cd "$here"
lean --version
nice -n 10 lean -j1 --run "$src/ReplayClosure.lean" Correspondence \
  OAI.Erdos3.manuscriptQuantitativeDensityTheorem \
  OAI.Erdos3.manuscriptReciprocalProgressionTheorem \
  PrivateAudit.extrema_equal PrivateAudit.qualitative_iff_subtype \
  PrivateAudit.erdos_3 PrivateAudit.any_log_power
