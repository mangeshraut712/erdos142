#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
ext=$(cd ../../../../../dec13-prize/external && pwd)
bin="$ext/lean-4.34.1-darwin_aarch64/bin"
export PATH="$bin:$PATH" TMPDIR="$PWD/scratch" LEAN_PATH="$PWD:$(cd ../../.. && pwd):$(cat "$ext/mathpath.txt")"
mkdir -p scratch
(cd ../../.. && sh lean.sh -DwarningAsError=true --run ExportX.lean) >scratch/points
for i in FormData CellCheck CellEvaluator RunFast; do
  src="$i.lean"
  if [ ! -f "$src" ]; then src="../../../$src"; fi
  lean -R "$(dirname "$src")" -DwarningAsError=true -c "scratch/$i.c" "$src"
  leanc -O3 -c "scratch/$i.c" -o "scratch/$i.o"
done
leanc -O3 -o scratch/cash scratch/FormData.o scratch/CellCheck.o scratch/CellEvaluator.o scratch/RunFast.o
ulimit -s 32768 || true
scratch/cash <scratch/points
