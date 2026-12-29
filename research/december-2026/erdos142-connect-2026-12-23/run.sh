#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
export LC_ALL=C
base=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp *.py *.cpp long4 long5 long6 long7 ranks2 front3 history spans maxdata maxhistory otherdata otherhistory directdata directhistory orientdata orienthistory "$work"
EXPORT_PROOF="$work/rebuilt.core" ./proof.sh
cmp "$work/rebuilt.core" Rows.core.antt
cd "$work"
python3 verify.py
python3 joint.py
python3 triangle.py
python3 linear.py
python3 height.py
python3 patterns.py
python3 local.py
python3 descent.py
python3 catalog.py 128 opt >list
cmp list "$base/list"
python3 -c 'import sys; assert sorted(open(sys.argv[1]))==sorted(open("opt"))' "$base/opt"
python3 agreement.py
python3 shifts.py
python3 shifts.py opt
export CXX="${CXX:-clang++}"
for file in maxima other orient direct twentythree unselected repairs;do
  "$CXX" -std=c++17 -O3 -fsanitize=undefined -fno-sanitize-recover=undefined "$file.cpp" -o "$file"
done
./twentythree >mask23
cat mask23
./unselected
python3 objective.py
python3 instances.py >instances
./repairs <instances >costs
cut -d' ' -f1-9 costs >computed
cut -d' ' -f1-9 "$base/costs" >reference
cmp computed reference
python3 dualcheck.py
for name in maxima other;do
  ./"$name" 1 60 <ranks2 > sample 2> progress
  if [ "$name" = maxima ];then source_file=maxdata;else source_file=otherdata;fi
  awk '$1<=60' "$source_file" > saved
  cmp sample saved
done
./orient 5 65 <ranks2 > sample 2> progress
sort sample > ordered
awk '$1>=5 && $1<=65' maxdata |sort > saved
cmp ordered saved
./direct 23 > sample 2> progress
awk '$1<=23' directdata >saved
cmp sample saved
echo "sample searches passed"
