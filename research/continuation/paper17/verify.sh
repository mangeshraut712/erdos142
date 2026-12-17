#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
work=$(mktemp -d "${TMPDIR:-/tmp}/torus.XXXXXXXX")
trap 'rm -rf "$work"' EXIT
cp certificate/*.py certificate/*.cpp certificate/profile.txt.gz additions.tex deletion.tex "$work"
cd "$work"
mkdir tmp
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
python3 unpack.py
python3 gates.py
python3 comparisons.py
python3 deletions.py
"${CXX:-clang++}" -O3 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all -std=c++17 cells.cpp -o tmp/cells
tmp/cells < tmp/inputs
python3 endpoints.py
echo "All finite comparisons passed."
