#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
unset PYTHONOPTIMIZE
mkdir -p scratch
(cd ../nested && sh verify.sh) >scratch/parent-check.log
shasum -a 256 -c manifest.sha256 >scratch/source-check.log
shasum -a 256 -c evidence.sha256 >scratch/evidence-check.log
python3 -B audit.py
if [ "${1:-}" = rebuild ]; then
  sh rebuild.sh
fi
