# Simultaneous sums

Use ROWS.tex after SHANNON.tex and MINORANT.tex. Keep the estimates from the parent projection and thinning argument as the input to SHANNON.tex. The new argument beyond the scalar entropy comparison uses the chain rule, binary matrix rank and entropy subadditivity. It gives a block of size O_k(log²(2+L)/log(2+log(2+L)) + exp(C_k J)) in total variation and a uniform lower bound on all representation counts. The TV assertions use the parent spectral gap or the same gap as a hypothesis. The entropy assertion itself works for all cyclic moduli of the indicated size. The proof currently leaves possible sites of very high mass.

The sign average in (ph:erase) takes the deficit of each fixed-sign law, then averages. Its upper bound compares this to two replacement laws, adding either no term or an independent uniform multiple of the column. All conditioning coordinates used here are unchanged by adding the column. The deterministic matrix can be chosen once for all moduli by first testing rank over the rationals on half the columns. The second half only has to address prime factors of a minor from the first half, independently of this minor.

For the all-positive conclusion, each row is a sum over a subset of the same m slots. Different rows may use the same random variable. Their joint entropy admits an upper bound by their marginal entropies. Changing to row differences introduces signs while leaving one conditional entropy at least that of the common independent sum. The number of rows then gives the contraction factor in one block.

The following local checks supplement the proofs.

* Run sh lean_check.sh ManyRows.lean for finite conditioning, rank decay, the complementary row identity, the one-block algebra and geometric iteration. See many_rows.log for the reported axioms.
* Run PYTHONDONTWRITEBYTECODE=1 python3 many_rows_check.py. It uses exact products of rational probabilities from shannon_check.py to compare entropies, checks simultaneous rank over small composite moduli by direct generation, and checks the exponential rank bound arithmetically. Results are in many_rows.json. The initial test writer used a short vector where zero padding was needed and an inverse-based determinant on singular matrices. Both test errors were corrected before the successful run.
* rowsdoc.tex is the seven-page inclusion preview. Tectonic in offline mode reported no warnings. Pages 5 to 7 were visually checked.

The Lean checks cover the explicitly named algebra and finite sums. The full entropy argument, existence of the deterministic matrix and asymptotic estimates are written mathematics.
