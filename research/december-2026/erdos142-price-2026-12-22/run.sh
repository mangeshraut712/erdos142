#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the absolute path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R src audit.py maximal.cpp check.py replay.py mutate.py spectrum.py packing.py pressure.py propagate.py gen.py front3 long4 long5 long6 long7 direct.txt reach.log double.log ranks2 wideranks pack?.jsonl "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
python3 gen.py 0 6 >intervals
python3 -c 'from pathlib import Path;assert Path("src/Price.antt").read_bytes().endswith(Path("intervals").read_bytes())'
antt check --no-cache src
antt print --no-cache --standalone src/Price.antt > Price.full
python3 replay.py Price.full Price.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Price.core.antt
if [ -n "${EXPORT_PROOF:-}" ]; then cp Price.core.antt "$EXPORT_PROOF"; fi
python3 mutate.py
python3 check.py
python3 propagate.py
python3 packing.py
python3 audit.py
clang++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined maximal.cpp -o maximal
./maximal
