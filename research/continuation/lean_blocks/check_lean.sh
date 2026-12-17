#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
cmp TypeTransfer.lean ../moduli_review/TypeTransfer.lean
for n in TypeTransfer AllLengths Grid Doubling; do
 sh lean.sh -DwarningAsError=true -o "$n.olean" "$n.lean"
done
