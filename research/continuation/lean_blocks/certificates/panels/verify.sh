#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p scratch
(cd .. && sh verify.sh) >scratch/parent
shasum -a 256 -c manifest.sha256 >scratch/inputs
shasum -a 256 -c evidence.sha256 >scratch/transcripts
python3 -B audit.py
python3 -B limits.py >scratch/limits
cmp scratch/limits logs/limits
if [ "${1:-}" = rebuild ]; then
  target=$(mktemp -d ../panels-rebuild.XXXXXXXX)
  cp *.lean *.sh *.py modules README.md manifest.sha256 "$target/"
  echo "Private copy $target"
  cd "$target"
  mkdir logs
  shasum -a 256 -c manifest.sha256 >logs/sourcecheck
  sh build.sh $(cat modules)
  sh run.sh replay $(cat modules) >logs/replay 2>&1
  python3 -B audit.py
fi
