# Private checkpoint abundance17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local only. No novelty, external peer review or publication claim.

Read note.pdf for an unconditional obstruction to using the numerical abundance threshold for triples alone. The example exceeds 1/3 simultaneously in all three rows for any initial deletions and any extra deletion of at most n^(1/30) sites. Removing its small family instead costs o(s) and defeats persistence. The ratio 2s/r(n) is at most 3/8. This leaves the near-saturated case open. The high-coordinate digit method builds on the elementary ternary set in survive17. Two internal reviewers checked the four-page proof.

Read cut.md for an exact cover and Boolean formulation of the stronger requirement with two retained rows. The conditional input is transfer17 (3). The missing argument must make the cost small on a sufficiently large exterior set or find another contradiction. Neither the unrestricted fixed-factor gap nor the exclusion of isolated exceptions has been established.

Run sh verify.sh for hashes and exact Python replays. The finite tests check the low coordinates, all 81 adjacent pattern pairs, all six row orders, digit representations through ten ternary digits for even lengths, and 108 small tag cases. They do not instantiate the large random coloring or certify the asymptotic statements. The cut tests enumerate all nonempty induced triple matchings and exterior subsets at lengths 3, 6, 9, 12 with 1,626 target cases. They compare the cover, matching and Boolean removal formulas and three weights for the minimum. No Lean formalization. Rebuild the PDF separately with tectonic -C note.tex and sh diagnostics/preview.sh.
