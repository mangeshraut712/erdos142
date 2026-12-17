#!/bin/sh
set -eu
cd "$(dirname "$0")"
umask 077
mkdir -p tmp
export TMPDIR="$PWD/tmp"
export PYTHONDONTWRITEBYTECODE=1
python3 gates.py
sh witness.sh
clang++ -Wall -Wextra -Werror -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=all cells.cpp -o tmp/cells
tmp/cells <tmp/inputs
python3 debits.py
python3 endpoint.py
python3 errors.py
python3 probe.py
