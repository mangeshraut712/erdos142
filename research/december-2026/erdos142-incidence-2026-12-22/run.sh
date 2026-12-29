#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the absolute path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R src check.py replay.py mutate.py contact.cpp contact.txt "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
antt check --no-cache src
antt print --no-cache --standalone src/Incidence.antt > Incidence.full
python3 replay.py Incidence.full Incidence.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Incidence.core.antt
if [ -n "${EXPORT_PROOF:-}" ]; then cp Incidence.core.antt "$EXPORT_PROOF"; fi
python3 mutate.py
python3 check.py
c++ -std=c++17 -O3 contact.cpp -o contact
./contact 23 >recheck.txt
cmp contact.txt recheck.txt
echo "first-price search matched saved table"
