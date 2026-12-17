#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
sh audit.sh Windows RealWindows OpenSlices HaarHigh TwoLift HaarLow
sh audit.sh OffsetOpen HaarOffset Translation SignedOpen HaarSigned
sh audit.sh HaarNegative
