#!/bin/sh
set -eu
umask 077
cd "$(dirname "$0")"
ext=$(cd ../../dec13-prize/external && pwd)
bin="$ext/lean-4.34.1-darwin_aarch64/bin"
export PATH="$bin:$PATH" TMPDIR="$PWD/scratch"
mkdir -p scratch
sh lean.sh -DwarningAsError=true --run ExportX.lean >scratch/points
for i in FormData CellCheck CheckCells; do
  sh lean.sh -DwarningAsError=true -c "scratch/$i.c" "$i.lean"
  "$bin/leanc" -O3 -c "scratch/$i.c" -o "scratch/$i.o"
done
"$bin/leanc" -O3 -o scratch/cells scratch/FormData.o scratch/CellCheck.o scratch/CheckCells.o
time scratch/cells <scratch/points
