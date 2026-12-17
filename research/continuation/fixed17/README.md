# Private checkpoint fixed17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local only. No external review, submission or priority claim.

The mathematical argument on page 1 applies to every Q at least two and every k at least three in the given base range. Page 2 gives the subadditive limit formulation and uses band17 for equivalence to the fixed-factor gap. Page 3 lists finite computational extensions. No fixed multiplier has been proved to handle unbounded base lengths for fixed k. The isolated-cutoff and general all-length claims are open.

Two internal reviewers checked the written argument and the finite search algorithm respectively. The computational reviewer also reproduced the table from the logs. The final replay records both free and degree-one witnesses. No Lean verification or independent proof certificate for large negative searches.

Run sh verify.sh. It checks hashes, rebuilds both programs, repeats the enumerations and compares all output. bounds.cpp computes r and D for the ranges in ranges. Each row of bounds.log gives k, n, r, D, a D witness mask and a free witness mask. create.py computes suffix bounds and generates 23 threshold tests. certify.cpp writes k, n, goal and witness or zero for exhaustion. check.py validates both sets of masks, compares all subsets through length 13, runs 304 positive and negative threshold comparisons through length 19 without nontrivial suffix bounds, verifies the suffix bounds by subadditivity and recomputes all table inequalities. Logs use site zero as the least significant bit. Rebuild the PDF with tectonic -C note.tex and sh diagnostics/preview.sh.
