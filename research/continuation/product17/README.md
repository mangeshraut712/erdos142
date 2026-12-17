# Private checkpoint for the all-length question

17 December 2026, checkout 61362eb1fac09d59f0da5765848fceede614be73, branch codex/sparse-counts-142. Prior work in pressure17 and the separate all-moduli project has been left intact. No external submission or sharing is authorized.

## What changed

The [six-page note](note.pdf) retains the induced progression penalty instead of replacing each set by its size. Equation (1) approximates log weighted count by the optimum over product distributions with additive error O_k(r t^(-1/(400(k-1)^2))). This means the correlation error is negligible relative to r at the proposed growing scales. The product optimum itself may still be too large.

Page 4 separates the pressure test from the linear score test on abstract hypergraphs of pair degree one, even at growing scale. It does not refute the interval claim. Pages 5 and 6 give an alternative rational short-list statistic A_N. The interval test in [the earlier ledger](../BRIDGE_LEDGER.md) is equivalent to A_N/r tending to one since A_N/C_H tends to one unconditionally. This uses the ledger's equivalence to the linear profile. No claim is made that this profile is necessary for Erdős 142.

## Exact missing step

Bound every final-prefix trial score by (1+o(1))r uniformly along all lengths, or construct a fixed positive excess along an unbounded sequence. The direct test uses only the counts of links in a short list T to construct site weights. The final score charges actual interval progressions. An upper bound must exploit the arithmetic structure. The pressure test is sufficient, with a stricter numerical demand on edge counts. An isolated finite computation does not settle either test.

## Evidence and limitations

* Run `sh verify.sh` here for source checksums, Lean 4.34.1 compilation, kernel replay and finite checks. A cached PDF build uses `tectonic -C note.tex`. The manuscript inputs are in manifest.sha256.
* [Reveal.lean](Reveal.lean) covers weighted regression given two cancellation identities and moment bounds, selection of a round given telescoping increments, the safe upper estimate and the last prefix cap inequality. The derivation of the probabilistic assumptions, entropy arguments, container inputs, asymptotics and full theorem are on paper.
* [check.py](check.py) enumerates a dependent distribution with fresh masks and tests exact rational identities in 49,128 joint cases. It also checks the inverse interpolation endpoints and nine small finite-field examples. These examples use finite slopes to check the construction. The unbounded sequence is proved separately.
* [trials.py](trials.py) implements the rational statistic. Its tests use 1,536 synthetic list and parameter choices to exercise the reconstruction and compare against exhaustive set scores, plus a trivial fallback. The asymptotic enumeration is far too expensive for direct testing at its natural scales.
* Two internal reviewers checked the localization and correlation steps separately. The first stopping suggestion could underestimate the cap by relying on a poor current trial. Successive prefixes at the same parameters fix that defect. An independent reading of the completed note checked the corrected induction, the exponents and the abstract construction. These are internal assessments. Priority is unassessed. The full-sequence comparison and Erdős 142 remain open in this work.
