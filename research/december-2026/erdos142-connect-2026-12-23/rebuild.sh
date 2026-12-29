#!/bin/sh
# Optional long rebuild of all four enumerations. No clock cutoffs.
set -eu
umask 077
cd "$(dirname "$0")"
base=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp *.cpp ranks2 "$work"
cd "$work"
stop=$(awk 'END{print $1}' "$base/otherhistory")
for file in maxima other orient direct;do
  "${CXX:-clang++}" -std=c++17 -O3 "$file.cpp" -o "$file"
done
./maxima 1 128 <ranks2 >maxdata 2>maxhistory
./other 1 "$stop" <ranks2 >otherdata 2>otherhistory
./orient 99 "$(awk 'END{print $1}' "$base/orienthistory")" <ranks2 >orientdata 2>orienthistory
./direct 35 >directdata 2>directhistory
for file in maxdata otherdata orientdata directdata;do cmp "$file" "$base/$file";done
cmp directhistory "$base/directhistory"
for file in maxhistory otherhistory orienthistory;do
  cut -d' ' -f1-3 "$file" >fresh
  cut -d' ' -f1-3 "$base/$file" >saved
  cmp fresh saved
done
echo "All complete enumerations match."
