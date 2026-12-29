#!/bin/sh
# Optional slow rebuild. Compare each saved optimum, search witness and node
# count. The default run.sh checks the saved tables without this long search.
set -eu
umask 077
cd "$(dirname "$0")"
base=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp *.cpp "$work"
cd "$work"
for x in frontier reach twoword wide secondrank direct; do
  clang++ -O3 -std=c++17 "$x.cpp" -o "$x"
done
./direct 35 >direct.txt
cmp direct.txt "$base/direct.txt"
for k in 3 4 5 6 7; do
  name=long$k
  if [ "$k" = 3 ]; then name=front3; fi
  n=$(tail -1 "$base/$name" | awk '{print $2}')
  ./frontier "$k" "$n" >"$name"
  cmp "$name" "$base/$name"
done
for pair in "wide wideranks" "secondrank ranks2" "reach reach.log" "twoword double.log"; do
  set -- $pair
  n=$(tail -1 "$base/$2" | awk '{print $1}')
  "./$1" "$n" >"$2"
  cmp "$2" "$base/$2"
done
echo "Full table comparison passed"
