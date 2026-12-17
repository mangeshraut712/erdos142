#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
mkdir -p scratch
shasum -a 256 -c manifest.sha256 >scratch/input.log
(cd .. && shasum -a 256 -c manifest.sha256 && shasum -a 256 -c evidence.sha256 && python3 -B inspect.py && python3 -B validate.py) >scratch/parent.log
if [ "${1:-}" = rebuild ]; then
  prooflogs=$(mktemp -d "$PWD/scratch/rebuild.XXXXXXXX")
  for m in $(cat modules); do
    echo "Building $m"
    sh run.sh "$m" >"$prooflogs/$m.log" 2>&1 || { cat "$prooflogs/$m.log"; exit 1; }
  done
  sh replay.sh >"$prooflogs/kernel.log" 2>&1
  sh run.sh replay SeedMass SeedLift OrdinarySeed FirstCredits BoxWindows SeedPaths >"$prooflogs/initialKernel.log" 2>&1
  (cd .. && sh lean.sh -DwarningAsError=true --run CheckG.lean) >"$prooflogs/executable.log" 2>&1
  (cd "$prooflogs" && shasum -a 256 -c ../../evidence.sha256)
fi
shasum -a 256 -c evidence.sha256 >scratch/transcripts.log
python3 -B audit.py
