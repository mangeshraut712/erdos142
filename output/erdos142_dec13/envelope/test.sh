#!/bin/sh
set -eu
umask 077
dest=$1
p=$2
cd "$(dirname "$0")"
"$p" -B geometry.py > "$dest/mixed.json"
"$p" -B lower.py > "$dest/price.json"
"${CXX:-clang++}" -std=c++17 -Wall -Wextra -Werror -O3 -fsanitize=undefined \
  -fno-sanitize-recover=all lower.cpp -o "$dest/region"
"$dest/region" > "$dest/replay.json"
"$p" -B constants.py
"$p" -B - "$dest" <<'PY'
import json
from pathlib import Path
from sys import argv
assert __debug__
def read(file):
    return json.loads(Path(file).read_bytes())
dest = Path(argv[1])
g = read("counts.json")
assert read(dest/"mixed.json")==g and sum(g.values())==512 and g["empty"]+g["possible"]==256
print("Checked linear implications",g)
w = read("witness.json")
assert read(dest/"price.json")==read(dest/"replay.json")==w
print("Both envelope programs match",w)
article = Path("../envelopes.tex").read_text()
table = []
for row in article.split("p&A&B&C&p&A&B&C")[1].split(r"\end{array}")[0].splitlines()[1:]:
    data = row.strip().rstrip("\\").split("&")
    if len(data)!=8:continue
    table.append(tuple(map(int,data[:4])))
    if data[4]:table.append(tuple(map(int,data[4:])))
assert sorted(table)==sorted((p,*line) for p,group in read("planes.json") for line in group)
for name in ["R","M","rate","strip_sum","removal","extra_margin_term","extension_cost"]:
    assert str(w[name]) in article,name
for name in ["extra_cell_count","extension_cells"]:
    assert format(w[name],",").replace(",","{,}") in article
assert r"\qquad ".join(str(x)+("," if i<2 else "") for i,x in enumerate(w["node_margins"])) in article
print("The manuscript agrees with the witness counts, rates, gaps and planes.")
PY
