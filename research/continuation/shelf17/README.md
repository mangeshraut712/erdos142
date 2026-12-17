# Private checkpoint shelf17

Revision 61362eb1fac09d59f0da5765848fceede614be73. Local only. No priority or publication claim.

The finite matching inequality on page 1 is unconditional for prime k. The density profile and application on pages 2–3 assume the precise joint17 cutoff. They supply a necessary test using completions through independently chosen rows. No failure at the required scale has been established. A transfer of replacement pairs to original crossings fails on page 4 under exact rank equality alone. The example lacks matching saturation. The fixed-factor gap, exclusion of isolated exceptions and general all-length equivalent remain open.

Two internal reviewers checked pages 1–2 and 3–4 respectively. The revision clarifies the uniform estimates, includes the reviewer's endpoint argument and limits the counting conclusion. A new finite example on page 4 was checked directly by test.py. There was no formal verification or external review. The conditional analysis takes the earlier joint17 results as inputs.

Run sh verify.sh here. The enumeration checks all free row tuples with positive lower bound in the indicated (k,b) grid. For each pair it computes minimum bipartite cover size by enumerating left subsets and counting necessary right sites. Rank is determined by enumeration of all subsets. Composite obstructions through k=100 and the exact twelve-site example are tested separately. Rebuild the PDF using tectonic -C note.tex then sh diagnostics/preview.sh.
