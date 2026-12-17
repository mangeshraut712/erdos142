#!/bin/sh
# Local offline audit. Pass --full to rebuild the two profiles and Lean inputs.
set -eu
umask 077
cd "$(dirname "$0")"
a="$PWD"
p="$(cd .. && pwd)"
r="$(cd ../../.. && pwd)"
g="$p/audit/geometry"
d="$(mktemp -d "$a/replay/review.XXXXXX")"
export TMPDIR="$d"
echo "$d"
run() {
    expected=$1
    shift
    "$@" > "$d/$(basename "$expected")"
    cmp "$d/$(basename "$expected")" "$expected"
    echo "matched $expected"
}
if [ "$#" -gt 0 ]; then
    test "$1" = '--full'
    sh "$g/verify_rim.sh" > "$d/rim.log"
    grep 'rim replay OK' "$d/rim.log"
    sh "$p/certificates/gate_replay.sh" > "$d/gates.log"
    grep 'exact inequalities verified' "$d/gates.log"
    run "$p/certificates/rim_review.json" python3 -B "$p/certificates/rim_review.py"
    (
        cd "$d"
        ext="$r/.verification-runs/dec13-prize/external"
        cp "$p/lean/GateCore.lean" "$p/lean/GateClosed.lean" .
        export LEAN_NUM_THREADS=1 LEAN_PATH="$d:$(cat "$ext/mathpath.txt")"
        for name in GateCore GateClosed; do
           "$ext/lean-4.34.1-darwin_aarch64/bin/lean" -DwarningAsError=true -DautoImplicit=false -o "$name.olean" "$name.lean" > "$name.log"
        done
        cmp GateClosed.log "$a/replay/GateClosed.log"
    )
    run replay/export.log sh tests/export.sh
fi
run induction/exact_checks.json python3 -B induction/exact_checks.py
run volume/rates.json python3 -B volume/audit_rates.py
run volume/volume.json python3 -B volume/audit_volume.py
"$g/local.sh" "$a/tests/adversary.py" >"$d/attacks.json"
# Z3 models can differ between versions. Test the alternatives, not exact sample points.
python3 -B - "$d/attacks.json" <<'PY'
import sys,json
a=json.load(open(sys.argv[1]))
assert len(a)==6 and all(a.values())
PY
run replay/precision.json python3 -B tests/logs.py
run replay/intersections.log sh tests/ordinary.sh
run replay/direct.json python3 -B tests/direct.py
run replay/compare.json python3 -B tests/compare.py
echo 'Replays passed. This command does not verify the prose inductions.'
