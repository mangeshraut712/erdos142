# Private checkpoint scale17

Base 61362eb1fac09d59f0da5765848fceede614be73. No publication, external review or priority claim.

The note proves a large pairing deficit for growing moduli with sparse normalized rows. It proves a separate unrestricted gap somewhere in each sufficiently wide logarithmic interval using the earlier density variation and divisor methods. Neither proves a gap on fixed-factor bands. The missing step is a deficit comparable to the total number of sites at the near-tight row capacities of hall17, or another argument excluding saturation on those bands. The lower bound on row length on page 2 shows why the two estimates do not directly combine.

Two independent internal reviews covered pages 1–2 and 3–4 respectively. The final version adds the finite parity example and a quantitative corollary suggested by the second reviewer. No Lean verification of this note. The asymptotic arguments use qualitative Szemerédi and the bipartite matching theorem. No reliance on the conditional cutoff for the two positive results.

Run sh verify.sh. The script checks hashes and repeats exact Python tests. It enumerates subsets through length 19 for k=3,4,5, including smaller intervals by zero padding. It checks the block inequality and the rank bound there, the central binomial divisibility through 500, mixed conflict counts on all pairs of free rows of length seven for shifts zero through six and all designations for the eight-site parity example. Finite tests cannot establish any limiting claim. Rebuild separately using tectonic -C note.tex and sh diagnostics/preview.sh.
