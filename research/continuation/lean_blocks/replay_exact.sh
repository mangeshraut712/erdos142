#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
sh audit.sh TriangleCover Strip Simplex Solid
sh audit.sh ScaleMoments PanelCost RightIntegral Assembly
