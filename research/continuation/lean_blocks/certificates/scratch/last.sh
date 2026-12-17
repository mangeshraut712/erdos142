#!/bin/sh
set -eu
umask 077
for m in "$@"; do
  sh run.sh "$m" >"logs/$m" 2>&1 || { head -c 3300 "logs/$m"; exit 1; }
  cat "logs/$m"
done
sh run.sh replay ZKnots ZComparison ZPhysical >logs/replayZ 2>&1
cat logs/replayZ
