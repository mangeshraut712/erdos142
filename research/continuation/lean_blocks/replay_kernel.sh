#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
sh audit.sh TypeTransfer AllLengths Grid Doubling
sh audit.sh Thin RimInput Stream Lifts
sh audit.sh Paths Tower Merge Terminal
sh audit.sh Mixed Cases Select Recursion
sh audit.sh GateCore Planes Data Volume Concrete
