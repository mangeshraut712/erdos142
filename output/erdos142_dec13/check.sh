#!/bin/sh
# Run all finite arithmetic and geometry checks from an arbitrary directory.
set -eu
umask 077
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd -P)
p=$(command -v "${PYTHON:-python3}")
case "$p" in
    /*) ;;
    *) p="$PWD/$p" ;;
esac
"$p" -B -c 'import sys, numpy, z3; sys.exit(0 if __debug__ else "Enable Python assertions")'
cd "$here"
dir=$(mktemp -d)
trap 'rm -rf -- "$dir"' EXIT
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"$p" -B check_review_auxiliary.py
"$p" -B check_review_constructions.py
"$p" -B check_review_grids.py
"$p" -B check_review_moments.py
"$p" -B check_boxes.py
"$p" -B check_encoding.py > "$dir/encoding.txt"
cmp encoding_checks.txt "$dir/encoding.txt"
cat "$dir/encoding.txt"
"$p" -B check_positivity.py > "$dir/positivity.txt"
cmp positivity_checks.txt "$dir/positivity.txt"
cat "$dir/positivity.txt"
"$p" -B check_slice.py > "$dir/slice.txt"
cmp slice_checks.txt "$dir/slice.txt"
cat "$dir/slice.txt"
"$p" -B check_masks.py > "$dir/masks.txt"
cmp masks_checks.txt "$dir/masks.txt"
cat "$dir/masks.txt"
"$p" -B check_positive_upper.py > "$dir/positive_upper.txt"
cmp positive_upper_checks.txt "$dir/positive_upper.txt"
cat "$dir/positive_upper.txt"
"$p" -B check_prescribe.py > "$dir/prescribe.txt"
"${CXX:-clang++}" -std=c++17 -Wall -Wextra -Werror -O3 -fsanitize=undefined \
    -fno-sanitize-recover=all lists.cpp -o "$dir/lists"
"$dir/lists" >> "$dir/prescribe.txt"
cmp prescribe_checks.txt "$dir/prescribe.txt"
cat "$dir/prescribe.txt"
"$p" -B check_edge_limit.py > "$dir/edge_limit.txt"
cmp edge_limit_checks.txt "$dir/edge_limit.txt"
cat "$dir/edge_limit.txt"
"$p" -B check_counting.py > "$dir/counting.txt"
cmp counting_checks.txt "$dir/counting.txt"
cat "$dir/counting.txt"
"$p" -B check_concentration.py > "$dir/concentration.txt"
cmp concentration_checks.txt "$dir/concentration.txt"
cat "$dir/concentration.txt"
"$p" -B check_twocost.py > "$dir/twocost.txt"
cmp twocost_checks.txt "$dir/twocost.txt"
cat "$dir/twocost.txt"
"$p" -B check_advancement.py > "$dir/advancement.txt"
cmp advancement_checks.txt "$dir/advancement.txt"
cat "$dir/advancement.txt"
"$p" -B check_alignment.py > "$dir/alignment.txt"
cmp alignment_checks.txt "$dir/alignment.txt"
cat "$dir/alignment.txt"
"$p" -B check_grid.py > "$dir/grid.txt"
cmp grid_checks.txt "$dir/grid.txt"
cat "$dir/grid.txt"
"$p" -B check_deletion.py > "$dir/deletion.txt"
cmp deletion_checks.txt "$dir/deletion.txt"
cat "$dir/deletion.txt"
"$p" -B check_powers.py > "$dir/powers.txt"
cmp powers_checks.txt "$dir/powers.txt"
cat "$dir/powers.txt"
"$p" -B triple_geometry.py > "$dir/geometry.json"
"$p" -B triple_lift.py > "$dir/first.json"
"${CXX:-clang++}" -std=c++17 -Wall -Wextra -Werror -O3 -fsanitize=undefined \
    -fno-sanitize-recover=all triple_lift.cpp -o "$dir/replay"
"$dir/replay" > "$dir/second.json"
"$p" -B - "$dir" <<'PY'
import json
from pathlib import Path
from sys import argv
assert __debug__
def data(filename):
    return json.loads(Path(filename).read_bytes())
testdir = Path(argv[1])
counts = data(testdir / "geometry.json")
assert counts == data("geometry_counts.json")
assert sum(counts.values()) == 794 and counts["empty"]+counts["possible"] == 397
print("Linear implications", counts)
assert data(testdir/"first.json") == data(testdir/"second.json") == data("triple_witness.json")
print("Integer programs match", data("triple_witness.json"))
PY
"$p" -B check_constants.py

sh envelope/test.sh "$dir" "$p"

"$p" -B check_prices.py > "$dir/prices.txt"
"$p" -B check_prices_z3.py >> "$dir/prices.txt"
"$p" -B check_bursts.py >> "$dir/prices.txt"
cmp prices_checks.txt "$dir/prices.txt"
cat "$dir/prices.txt"
"${CXX:-clang++}" -std=c++17 -Wall -Wextra -Werror -O3 -fsanitize=undefined \
    -fno-sanitize-recover=all window.cpp -o "$dir/window"
"$dir/window" > "$dir/window.txt"
"$p" -B check_window.py "$dir/window.txt" > "$dir/window.log"
cmp window_checks.txt "$dir/window.log"
cat "$dir/window.log"

"${CXX:-clang++}" -std=c++17 -Wall -Wextra -Werror -O3 -fsanitize=undefined \
    -fno-sanitize-recover=all logarithms.cpp -o "$dir/logarithms"
"$dir/logarithms" 2 194 1200000 > "$dir/logarithms.txt"
cmp logarithms.txt "$dir/logarithms.txt"
"$p" -B check_logarithms.py > "$dir/logarithms_tests.txt"
cmp logarithms_checks.txt "$dir/logarithms_tests.txt"
cat "$dir/logarithms_tests.txt"

"$p" -B check_ratios.py > "$dir/ratios.txt"
cmp ratios_checks.txt "$dir/ratios.txt"
cat "$dir/ratios.txt"
