#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")/.."
R=$(cd ../.. && pwd)
mkdir -p tmp/profile
export PYTHONPATH="${MATH_WHEELS142:-$R/.verification-runs/dec13-prize/math-wheels}"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
"${CXX:-clang++}" -std=c++17 -fno-sanitize-recover=undefined -fsanitize=undefined -O3 -Wall -Wextra -Werror certificates/interval_profile.cpp -o tmp/profile/profile
nice -n 17 tmp/profile/profile > tmp/profile/counts.txt
nice -n 17 "${PYTHON:-$R/.venv/bin/python}" -B certificates/interval_profile.py
cmp certificates/interval_profile.json tmp/profile/profile.json
