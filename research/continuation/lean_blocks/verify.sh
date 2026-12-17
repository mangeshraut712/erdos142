#!/bin/sh
# Offline. The executable calculations below are separate from the kernel theorems.
set -eu
umask 077
cd "$(dirname "$0")"
mkdir -p scratch
export PYTHONDONTWRITEBYTECODE=1
unset PYTHONOPTIMIZE
check_sources() {
  shasum -a 256 -c manifest.sha256 >scratch/sources.log
}
check_sources
sh lean.sh --version
(cd ../fresh_review && shasum -a 256 -c manifest.sha256) >scratch/fresh.log
(cd ../moduli_review && shasum -a 256 -c manifest.sha256) >scratch/review.log
for p in generate support_data tables innerdata rightdata bills celldata; do
  python3 -B "$p.py"
done
python3 -B runrows.py --generate
check_sources
sh build TypeTransfer AllLengths Grid Doubling RimInput GateCore Thin Stream Lifts Paths Tower \
  Merge Terminal Mixed Cases Select Recursion Volume Planes Data Concrete Sections Band BoxVolume \
  Base Support Supports Interpolate Hinge Inclusion Credits Forced Separation
sh build Profile Numeric Ordinary Moments SignedCells Continuum Trapezoid ScalarBridge Route OneBlock \
  GateIntegral GateShape Primitive Arrays Knots Range TableIntegrals ProfileBridge Crossing
sh build Minorants InnerGrid Majorants Lowers Cost
sh lean.sh -j1 -DwarningAsError=true -o Bills.olean Bills.lean
sh build OldData RightCost RightGrid SamePlanes TriangleCover Strip FormData CellCheck SameForms Endpoint NestedCheck
sh build Simplex Solid ScaleMoments PanelCost RightIntegral Assembly
sh build Windows RealWindows OpenSlices HaarHigh TwoLift HaarLow OffsetOpen HaarOffset Translation SignedOpen HaarSigned HaarNegative
python3 -B runrows.py --fresh
sh build Final
python3 -B inspect.py
echo 'Running separate executable checks'
sh lean.sh -DwarningAsError=true --run CheckG.lean
sh checkcells.sh
check_sources
echo 'Completed. The assertion in Final.lean still has a volume hypothesis.'
