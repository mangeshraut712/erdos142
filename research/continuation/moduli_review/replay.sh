#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
a=$PWD
p=$(cd .. && pwd)
b=$p/behrend_review
g=$p/audit/geometry
d=$(mktemp -d "$a/run.XXXXXXXX")
echo "$d"
export TMPDIR=$d
sh "$g/verify_rim.sh" > "$d/rim.log"
grep 'rim replay OK' "$d/rim.log"
sh "$p/certificates/gate_replay.sh" > "$d/gates.log"
grep 'exact inequalities verified' "$d/gates.log"
python3 -B "$p/certificates/rim_review.py" > "$d/rim_review.json"
cmp "$d/rim_review.json" "$p/certificates/rim_review.json"
(
 cd "$d"
 ext=$p/../dec13-prize/external
 cp "$p/lean/GateCore.lean" "$p/lean/GateClosed.lean" .
 export LEAN_NUM_THREADS=1 LEAN_PATH="$d:$(cat "$ext/mathpath.txt")"
 for n in GateCore GateClosed; do
   "$ext/lean-4.34.1-darwin_aarch64/bin/lean" -DwarningAsError=true -DautoImplicit=false -o "$n.olean" "$n.lean" > "$n.log"
 done
 cmp GateClosed.log "$b/replay/GateClosed.log"
 cat GateClosed.log
)
for n in induction/exact_checks volume/audit_volume tests/direct; do
 python3 -B "$b/$n.py" > "$d/${n##*/}.json"
done
cmp "$d/exact_checks.json" "$b/induction/exact_checks.json"
cmp "$d/audit_volume.json" "$b/volume/volume.json"
cmp "$d/direct.json" "$b/replay/direct.json"
"$g/local.sh" "$b/tests/adversary.py" > "$d/attack.json"
python3 -B -c 'import json,sys; x=json.load(open(sys.argv[1])); assert len(x)==6 and all(x.values())' "$d/attack.json"
mkdir "$d/check" "$d/check/replay"
ln -s "$p/audit" "$d/audit"
ln -s "$p/certificates" "$d/certificates"
cp -R "$b/tests" "$d/check/"
sed 's/^cd "$g"$/cd -P "$g"/' "$b/tests/export.sh" > "$d/check/tests/export.sh"
sh "$d/check/tests/export.sh" > "$d/export.txt"
cmp "$d/export.txt" "$b/replay/export.log"
cmp "$d/check/replay/profile.txt" "$b/replay/profile.txt"
sh "$d/check/tests/ordinary.sh" > "$d/ordinary.txt"
cmp "$d/ordinary.txt" "$b/replay/intersections.log"
echo "archived geometry checks and independent arithmetic replays matched"
