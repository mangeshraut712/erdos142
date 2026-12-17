# Private parity17 checkpoint

Base revision 61362eb1fac09d59f0da5765848fceede614be73. No external distribution. Read note.pdf or note.tex for the finite argument, the extra hypotheses in the asymptotic applications, and the remaining dense-conflict case.

The approach applies to arbitrarily many even step sizes. Dispersion in step sizes alone does not ensure that removal succeeds. The isolated-length application requires the full joint17 prime-weight cutoff hypotheses. The list-size estimate on the last page also uses the per-prime bound in compress17. No general solution or novelty claim.

Run sh verify.sh for the checks. The four Lean lemmas cover scalar bookkeeping for peeling, the k=3 link count, summing two bounds, and the last division in the step-list estimate. The combinatorial and asymptotic results are written proofs. Internal reviewers checked pages 1–4 and the step-count argument. No external peer review. The collision averaging uses the classical qualitative density theorem for fixed k.

Python recomputes target ranks on the small folded intervals. It enumerates all nonempty induced even-step triple matchings on 32 sites, with shifts -3,-1,1,3. It checks the removal rule, the actual free survivor, and scalar bounds. It also tests both explicit scaled obstruction examples from compress17 and enumerates induced pairs of even-step labels for k=4,5 on 24 sites. The finite checks cannot establish the asymptotic hypotheses. Build privately using tectonic -C note.tex and sh diagnostics/preview.sh.
