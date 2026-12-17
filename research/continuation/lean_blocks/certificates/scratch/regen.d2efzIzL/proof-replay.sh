#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
sh run.sh replay $(cat proofs)
