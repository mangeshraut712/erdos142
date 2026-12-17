#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
here=$PWD
work=$(mktemp -d "$here/../rebuild.XXXXXXXX")
echo "Private rebuild directory $work"
cp *.lean *.sh *.py proofs README.md POSITIVE.md manifest.sha256 "$work/"
cd "$work"
mkdir logs
python3 -B generate.py
python3 -B linking.py
shasum -a 256 -c manifest.sha256 >logs/regeneration
python3 -B direct.py >logs/direct
python3 -B positive.py >logs/positive
sh run.sh Fast Residues Sums >logs/data 2>&1
sh run.sh CoeffData >logs/CoeffData 2>&1
python3 -B batches.py --fresh >logs/batches
for m in $(cat proofs); do
  echo "Building $m"
  sh run.sh "$m" >"logs/$m" 2>&1 || { cat "logs/$m"; exit 1; }
done
sh numeric-replay.sh >logs/replayNumeric 2>&1
sh proof-replay.sh >logs/replayProof 2>&1
python3 -B audit.py
