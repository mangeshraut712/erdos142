#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
base="$(pwd)"
mkdir -p "$base/replay"
dest="$(mktemp -d "$base/replay/arc.XXXXXX")"
export TMPDIR="$dest"
echo "$dest"
python3 -B arc_certificate.py >"$dest/arc_python.txt"
cmp "$dest/arc_python.txt" arc_witness.txt
echo 'arc Python witness OK'
"${CXX:-clang++}" -std=c++17 -O2 -Wall -Wextra -Werror -fsanitize=undefined -fno-sanitize-recover=all arc_independent.cpp -o "$dest/replay"
"$dest/replay" >"$dest/arc_cpp.txt"
cmp "$dest/arc_cpp.txt" arc_witness.txt
echo 'arc C++17 UBSan witness OK'
python3 -B parity_check.py >"$dest/parity.txt"
cmp "$dest/parity.txt" parity_witness.txt
echo 'parity algebra OK'
