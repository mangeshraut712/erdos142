#!/bin/sh
# Much slower optional independent replay of just the extension searches.
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
: "${CXX:=c++}"
"$CXX" -O3 -std=c++17 frontier.cpp -o "$work/frontier"
for k in 3 4; do
  if [ ! -s "additional$k" ]; then continue; fi
  start=$(tail -1 "base$k" | awk '{print $2}')
  stop=$(tail -1 "additional$k" | awk '{print $2}')
  "$work/frontier" "$k" "$stop" 0 "$start" < "base$k" > "$work/result"
  cmp "$work/result" "additional$k"
  echo "extension $k passed"
done
