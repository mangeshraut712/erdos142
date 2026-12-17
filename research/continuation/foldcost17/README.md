# Private checkpoint foldcost17

Base 61362eb1fac09d59f0da5765848fceede614be73. Local only. No external review, publication or priority claim.

Pages 1–2 give a finite test for triples, including crossing labels. Page 3 gives a sufficient strict gap condition under an extra distribution hypothesis. Page 4 applies it to selected hypothetical cutoff matchings and gives the unresolved dependency. No unconditional proof that an appropriate target or missing shift exists. The missing shift obstruction applies up to a fixed proportion of the interval length for each fixed deletion slack and a target row with at most s/3 whole labels.

Two independent internal reviewers caught an incorrect midpoint description on page 1. The corrected weighted average gives the required containment. The identity was added to the finite replay. No Lean formalization.

Run sh verify.sh to check hashes and rerun the exact Python enumeration. It covers all nonempty induced matchings at lengths 3, 6, 9, 12 and 15, and deduplicates by target and survivor set for the shift checks. It tests all relevant shifts of magnitude at most n, the finite averaged estimate for integers 1 through floor(n/4), the trimming inequality for missing positive shifts in that range, and the strict numerical constant. The asymptotic steps are written arguments. Rebuild separately with tectonic -C note.tex and sh diagnostics/preview.sh.
