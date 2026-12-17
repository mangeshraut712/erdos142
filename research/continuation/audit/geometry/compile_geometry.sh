#!/bin/sh
# Compile in a fresh mirror so all paths agree with the parent manuscript.
set -eu
umask 077
G="$(CDPATH='' cd -- "$(dirname "$0")" && pwd)"
P="$(CDPATH='' cd -- "$G/../.." && pwd)"
D="$(mktemp -d "$G/replay/geometry-volume.XXXXXX")"
echo "$D"
mkdir -p "$D/audit/geometry"
cp "$G"/*.tex "$D/audit/geometry/"
for name in GATE_TABLE DISCRETE_JETS JET_VALUATIONS EXACT_TORSION LOWER_BOUND_RESEARCH; do
    cp "$P/$name.tex" "$D/$name.tex"
done
cd "$D"
cp audit/geometry/GEOMETRY_VOLUME.tex .
cat > GEOMETRY_SUPPLEMENT.tex <<'TEX'
\input{audit/geometry/GEOMETRY_PREAMBLE.tex}
\begin{document}
\input{audit/geometry/GEOMETRY_HISTORY.tex}
\end{document}
TEX
for target in GEOMETRY_VOLUME GEOMETRY_SUPPLEMENT; do
   tectonic --keep-logs --keep-intermediates "$target.tex"
   grep -nE 'Error|Warning|Underfull|Overfull' "$target.log" || true
   pdfinfo "$target.pdf" | grep -E '^Pages:'
done
