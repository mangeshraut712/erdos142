#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p scratch
(cd .. && sh verify.sh) >scratch/parent
shasum -a 256 -c manifest.sha256 >scratch/inputs
shasum -a 256 -c evidence.sha256 >scratch/transcripts
python3 -B audit.py
root=$PWD
regen=$(mktemp -d scratch/regen.XXXXXXXX)
cp make_roofs.py "$regen/"
(cd "$regen" && python3 -B make_roofs.py && cmp Roofs.lean "$root/Roofs.lean" && cmp Tally.lean "$root/Tally.lean")
if [ "${1:-}" = rebuild ]; then
  target=$(mktemp -d ../lower-rebuild.XXXXXXXX)
  cp *.lean *.sh *.py modules README.md manifest.sha256 "$target/"
  echo "Private copy $target"
  cd "$target"
  mkdir logs scratch checker diagnostics
  cp "$root"/checker/*.lean checker/
  cp "$root"/diagnostics/* diagnostics/
  shasum -a 256 -c manifest.sha256 >scratch/sourcecheck
  sh build.sh $(cat modules)
  for i in $(cat modules); do
    sh run.sh replay "$i" >"logs/replay-$i" 2>&1
  done
  sh run.sh sequential >logs/sequential 2>&1
  python3 -B audit.py
fi
