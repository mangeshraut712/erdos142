#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the local path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
export LC_ALL=C
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R src *.py "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
python3 gen.py >intervals
python3 -c 'from pathlib import Path;assert Path("src/Rows.antt").read_bytes().endswith(Path("intervals").read_bytes())'
antt check --no-cache src
antt print --no-cache --standalone src/Rows.antt > Rows.full
python3 replay.py Rows.full Rows.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Rows.core.antt
if [ -n "${EXPORT_PROOF:-}" ]; then cp Rows.core.antt "$EXPORT_PROOF"; fi
python3 mutate.py
