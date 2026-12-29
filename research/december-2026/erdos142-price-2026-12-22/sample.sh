#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
base=$PWD
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp *.cpp "$work"
cd "$work"
for x in frontier wide secondrank reach twoword direct; do
 clang++ -O3 -std=c++17 -fsanitize=undefined -fno-sanitize-recover=undefined "$x.cpp" -o "$x"
done
for k in 3 4 5 6 7; do
 name=long$k
 if [ "$k" = 3 ]; then name=front3; fi
 ./frontier "$k" 35 >t 2>timings
 awk '$2<=35' "$base/$name" >expect
 cmp expect t
 echo "k=$k frontier through 35 matched"
done
for pair in "wide wideranks" "secondrank ranks2" "reach reach.log" "twoword double.log"; do
 set -- $pair
 "./$1" 118 >t
 head -118 "$base/$2" >expect
 cmp expect t
 echo "$1 rank through 118 matched"
done
./direct 28 >t
awk '$2<=28' "$base/direct.txt" >expect
cmp expect t
echo "direct through 28 matched"
