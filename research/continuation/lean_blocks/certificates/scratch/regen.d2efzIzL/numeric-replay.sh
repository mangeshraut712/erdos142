#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
set -- Fast Residues Sums CoeffData
for f in Group*.lean; do set -- "$@" "${f%.lean}"; done
sh run.sh replay "$@"
