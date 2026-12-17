# Prescribed subtree comparisons

TREES.tex follows ROWS.tex. Its only required result from that section is the random sign estimate on one coordinate fiber, together with the notation and earlier Shannon and total variation statements. It gives D_m ≤ C_k J + C (L+J+log 8) exp(−c m^(2/3)) for each heterogeneous family on the indicated cyclic groups. The corresponding total variation and pointwise lower bound use O_k(log(2+L)^(3/2)+exp(C_k J)) summands per block under the stated character gap.

The two randomizations have distinct roles. Actual columns are drawn independently. Their binary pattern determines which rows share the fresh variable. The t-column coupling only proves an entropy comparison for the expectation over one such column, for any requested child or descendant. The selected target may therefore depend on outcomes of previous entropy comparisons, independently of the unused assignment patterns. The erasure decisions in the bounds can be counted by independent coins and may be analyzed using the nearest available success in the tree. At each step the entire source node must already have a uniform common shift. The initialization pays the one-time entropy deficit of a common scalar slot.

An earlier idea claiming a direct erasure without an available common shift would have required the invalid inequality H(Q+A)+H(Q+B) ≥ H(Q)+H(Q+A−B) with Q independent of (A,B). Taking A=0 would imply that entropy after convolution is independent of the choice of sign on B. For instance with Q,B uniform on {0,1,3} modulo 11, H(Q+B)=(log 9)−6 log(2)/9 while H(Q−B)=(log 9)−3 log(3)/9, which is larger. The current construction uses the valid scalar inequality conditionally on fibers of an already available mask.

Verification of the finite parts is reproducible.

* sh lean_check.sh TreeColumns.lean checks the conditional expectation and variance, conditioning and transition constants, preservation of integer totals, weighted domination, activation inequality, residual comparison and the exponential moment step. The successful log is tree_columns.log.
* PYTHONDONTWRITEBYTECODE=1 python3 tree_columns_check.py checks the rational martingale laws up to height nine, the integer-total coupling by explicitly enumerated interval pieces, the span inequality on small groups with rational logarithm enclosures and the exact scheduling identity across different node orders. Its output is tree_columns.json. Random choices test already checked finite laws at fixed seed 142. Additional capacities use fixed seed 819.
* treesdoc.tex is the combined preview including the prior sections. The ten-page build reported no warnings. Pages 7 to 10 were checked visually.

These checks supplement the written arguments. The complete martingale construction, entropy comparison, adaptive iteration and asymptotic bounds are not fully formalized in Lean.
