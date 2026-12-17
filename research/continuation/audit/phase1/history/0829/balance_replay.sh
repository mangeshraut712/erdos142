#!/bin/sh
# Kernel check the new schedule from a fresh environment, after balance.sh.
set -eu
umask 077
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
root=$(CDPATH='' cd -- "$here/../../../.." && pwd -P)
ext="$root/.verification-runs/dec13-prize/external"
src="$root/output/erdos142_dec13/lean"
test -x "$ext/lean-4.34.1-darwin_aarch64/bin/lean"
export PATH="$ext/lean-4.34.1-darwin_aarch64/bin:$PATH"
export LEAN_NUM_THREADS=1 GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0 GIT_OPTIONAL_LOCKS=0
cd "$here"
export LEAN_PATH="$here/tmp:$ext/groups:$(cat "$ext/proof-build/leanpath.txt")"
lean --version
nice -n 10 lean -j1 --run "$src/ReplayClosure.lean" BalanceOAI \
  BalancedReturn.all_lengths BalancedReturn.for_each_power \
  BalancedReturn.failed_invariant BalancedReturn.exact_levels \
  BalancedReturn.final_cost BalancedReturn.invert
