#!/bin/sh
set -eu
umask 077
export TMPDIR="$PWD/replay"
./local.sh rim_cert.py --parameters >replay/rim_params
clang++ -O3 -std=c++17 -Wall -Wextra -Werror rim_expl.cpp -o replay/rim_expl
for v in "$@"; do
 set -- $v
 "$TMPDIR/rim_expl" "$1" "${2:-1003000000}" save <replay/rim_params >replay/rim_result
 grep -vE '^(density |nested )' replay/rim_result
done 
