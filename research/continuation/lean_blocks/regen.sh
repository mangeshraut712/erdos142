#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
here="$PWD"
stage=$(mktemp -d ../regen.XXXXXXXX)
cp generate.py support_data.py profile.py tables.py innerdata.py rightdata.py bills.py celldata.py runrows.py "$stage/"
(
  cd "$stage"
  for p in generate support_data tables innerdata rightdata bills celldata; do
    python3 -B "$p.py"
  done
  python3 -B runrows.py --generate
  for f in *.lean; do cmp "$f" "$here/$f"; done
  printf 'Compared %s generated Lean sources\n' "$(ls -1 *.lean | wc -l)"
)
rm "$stage"/*.lean "$stage"/*.py
rmdir "$stage"/runs "$stage"
