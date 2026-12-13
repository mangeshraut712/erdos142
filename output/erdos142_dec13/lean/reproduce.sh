#!/bin/sh
# Run from the external build directory with pinned dependencies as in README.md.
set -eu
umask 077
p=${PYTHON:-python3}
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
base=$(pwd -P)
export LEAN_NUM_THREADS=1 GIT_NO_LAZY_FETCH=1 GIT_TERMINAL_PROMPT=0
test -r mathpath.txt && test -r mathlib/.lake/build/lib/lean/Mathlib.olean || exit 41
if [ "${1:-}" = --verify ]; then
    exec "$p" -B "$here/audit.py" --fresh --verify --extended
fi
case "${1:-}" in
    --resume) ;;
    --build) test ! -e proof-build && test ! -e groups || exit 42 ;;
    *) echo 'Choose --build in an unused directory, --resume for a prepared build, or --verify for the recorded build.'; exit 2 ;;
esac
"$p" -B "$here/replay.py" --target OAI.Combinatorics.Progressions.Results.Basic --jobs 2
export LEAN_PATH="$(cat proof-build/leanpath.txt)"
ap=FormalConjecturesForMathlib/Combinatorics/AP/Basic
mkdir -p proof-build/lib/FormalConjecturesForMathlib/Combinatorics/AP
(cd standin && lean -j2 -o "$base/proof-build/lib/$ap.olean" "$ap.lean") >ap.log 2>&1
compile_local() {
    (cd "$here" && nice -n 5 lean -j1 -DautoImplicit=false \
      -o "$base/proof-build/lib/$1.olean" "$1.lean") >"$1.log" 2>&1
}
compile_local Bridge
(cd "$here" && lean -j1 -DautoImplicit=false CheckBridge.lean) >checkbridge.log 2>&1
compile_local FromReciprocal
"$p" -B "$here/groups.py"
test -e groups/Chapter0153.ok
sed 's/^import OAI.Combinatorics.Progressions.Results.Conclusions$/import Chapter0153/' \
  "$here/ApplyResults.lean" >groups/ApplyResults.lean
grep -qx 'import Chapter0153' groups/ApplyResults.lean
export LEAN_PATH="$base/groups:$LEAN_PATH"
(cd groups && nice -n 5 lean -j1 -DautoImplicit=false -o ApplyResults.olean ApplyResults.lean) >apply.log 2>&1
nice -n 10 lean -j1 --run "$here/ReplayClosure.lean" >fresh.log 2>&1
compile_local Universal
compile_local Correspondence
compile_local Quarter
nice -n 10 lean -j1 --run "$here/ReplayClosure.lean" Quarter \
  PrivateAudit.Quarter.four_prefix \
  PrivateAudit.Quarter.four_weighted >freshQuarter.log 2>&1
nice -n 10 lean -j1 --run "$here/ReplayClosure.lean" Correspondence \
  OAI.Erdos3.manuscriptReciprocalProgressionTheorem \
  OAI.Erdos3.manuscriptQuantitativeDensityTheorem \
  PrivateAudit.erdos_3 \
  PrivateAudit.erdos_142_logarithmic \
  PrivateAudit.erdos_142_from_qualitative \
  PrivateAudit.ternary_series \
  PrivateAudit.any_log_power \
  PrivateAudit.Witness.finite_universal \
  PrivateAudit.weighted_criterion \
  PrivateAudit.qualitative_uniform_iff \
  PrivateAudit.extrema_equal \
  PrivateAudit.qualitative_iff_subtype \
  PrivateAudit.uniform_reciprocal >fresh13.log 2>&1
"$p" -B "$here/audit.py" --fresh --extended
