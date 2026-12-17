# Entropy comparison with many children

BROAD.tex improves the exponent of TREES.tex by a logarithmic factor. Use it after that section. It relies on the simultaneous-modulus selected array proved in ROWS.tex and on the verified support and character inputs of SHANNON.tex. The tree argument for binary arity suffices for the 2/3 power without the log. The larger arity argument keeps the additive error O_k(J).

One independent set of columns tries to activate all child masks at each available node. The comparison for an individual column applies after the node mask is available. Eight copies of the deterministic array give the strong rank failure estimate. A separate group of columns with binary assignments from a bounded martingale can then serve any outstanding mask in the subtree. The overflow variable and all coin probabilities describe a recursive upper bound on expected entropy deficit. They do not change the independent assignment laws of the original row sums.

The scalar estimates and finite cases are reproducible as follows.

* sh lean_check.sh BroadColumns.lean verifies the power ratio and the two exponential moment estimates given their scalar inputs. The log is broad_columns.log.
* PYTHONDONTWRITEBYTECODE=1 python3 broad_columns_check.py checks quantities by exact arithmetic. The slot checks round the log upward using a rational upper enclosure. The capacity checks use two different parent-first orders on fixed-seed instances. Results are in broad_columns.json.
* broaddoc.tex joins the preceding entropy sections into the eleven-page inclusion preview. It compiled with no warnings. Pages 10 and 11 were checked visually.

These checks accompany the written probability and entropy proofs. The full asymptotic theorem has not been formalized in Lean.
