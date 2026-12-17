#!/bin/sh
set -eu
cd "$(dirname "$0")"
while test ! -f Arrays.olean && kill -0 35646 2>/dev/null; do sleep 3; done
test -f Arrays.olean
sh build Knots
time sh build RowTest
