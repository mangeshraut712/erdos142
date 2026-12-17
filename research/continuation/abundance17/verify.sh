#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
shasum -a 256 -c manifest.sha256
python3 test.py >replay.log
diff -u tests.log replay.log
python3 cut_test.py >cut-replay.log
diff -u cut.log cut-replay.log
