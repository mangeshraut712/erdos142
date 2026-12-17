#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT
for paper in band17 fixed17 tile17; do
    cp -R "$paper" "$scratch/$paper"
    (cd "$scratch/$paper" && sh verify.sh)
done
