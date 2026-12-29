#!/bin/sh
# Expensive searches. Results are compared without replacing archived data.
set -eu
umask 077
export LC_ALL=C
cd "$(dirname "$0")"
root=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp *.cpp *.py front3 "$tmp"
cd "$tmp"
for t in ties direct binary stress;do
  clang++ -std=c++17 -O3 "$t.cpp" -o "$t"
done
end=$(tail -1 "$root/history" | awk '{print $1}')
./direct 39 <front3 >independent
cmp independent "$root/independent"
./ties 3 "$end" <front3 >spans 2>history
cmp spans "$root/spans"
python3 cases.py 3 47 >early
python3 cases.py 48 48 >late
(./binary <early; ./binary <late) >binary.log
cmp binary.log "$root/binary.log"
(./stress 9 3; ./stress 11 4; ./stress 12 5; ./stress 14 6) >stress.log
cmp stress.log "$root/stress.log"
echo 'Reproduced complete spans, independent masks, binary and charge tests.'

