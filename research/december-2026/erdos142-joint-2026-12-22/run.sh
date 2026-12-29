#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the absolute path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R src check.py replay.py mutate.py search.py program.py paths.py anchors.py flows.py switch.py contact.py extract.py "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
antt check --no-cache src
antt print --no-cache --standalone src/Joint.antt > Joint.full
python3 replay.py Joint.full Joint.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Joint.core.antt
if [ -n "${EXPORT_PROOF:-}" ]; then cp Joint.core.antt "$EXPORT_PROOF"; fi
python3 mutate.py
python3 check.py
python3 flows.py
python3 switch.py
python3 contact.py
python3 extract.py
