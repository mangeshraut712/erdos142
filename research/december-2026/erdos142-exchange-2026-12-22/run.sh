#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
: "${ANTT:?Set ANTT to the local path to rattle/antt}"
export PATH="$ANTT/target/debug:$ANTT/target/release:$PATH"
export LC_ALL=C
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -R src *.py *.cpp front3 history spans independent directlog "$work"
cd "$work"
python3 - <<'PY'
from pathlib import Path
import os,json
lib=Path(os.environ['ANTT'])/'lib'
Path('antt-project.json').write_text(json.dumps(dict(name='erdos',mounts={'std':str(lib),'native':str(lib/'native')},**{'native-extensions':['nat']})))
PY
python3 gen.py 0 0 0 0 >intervals
python3 -c 'from pathlib import Path;assert Path("src/Exchange.antt").read_bytes().endswith(Path("intervals").read_bytes())'
antt check --no-cache src
antt print --no-cache --standalone src/Exchange.antt > Exchange.full
python3 replay.py Exchange.full Exchange.core.antt
antt-core --kernel new --allow-native-ext nat -j 1 Exchange.core.antt
if [ -n "${EXPORT_PROOF:-}" ]; then cp Exchange.core.antt "$EXPORT_PROOF"; fi
python3 mutate.py
python3 tests.py
python3 labels.py
python3 moments.py
clang++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined prices.cpp -o prices
./prices
awk '$1<=39' spans|sort >early
sort independent >subset
cmp early subset
end=$(awk 'NF==5{n=$1} END{print n}' history)
echo "Complete through $end"
python3 pairs.py "$end"
python3 cases.py 3 "$end" > allcases
python3 exact.py "$end"
python3 algebraic.py "$end"
clang++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined binary.cpp -o binary
awk '$1<=39' allcases >fast
./binary <fast
clang++ -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined stress.cpp -o stress
./stress 7 3
./stress 9 4

