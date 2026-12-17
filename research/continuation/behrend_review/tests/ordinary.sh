#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")/.."
export TMPDIR="$PWD/replay"
python3 -B - > replay/ordinary.dat <<'PY'
import re,json
from pathlib import Path
p=Path('..')
t=(p/'audit/geometry/geometry_rim.tex').read_text()
a=[list(map(int,l.split('&')[1:])) for l in re.findall(r'1000[yz](?:&\d+)+',t)]
for x,y in zip(a[0]+a[2],a[1]+a[3]): print(x,y)
for q,f in json.loads((p/'certificates/gates.json').read_text()):
    print(q,len(f))
    for row in f:print(*row)
PY
clang++ -std=c++17 -O3 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all tests/intersections.cpp -o replay/intersections
replay/intersections <replay/ordinary.dat
