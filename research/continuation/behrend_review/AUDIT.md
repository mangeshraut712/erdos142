# Private audit of the three-term Behrend construction

15 December 2026 · Internal research review · No external submission

## Decision

**The bound survives this audit with a precision correction. It is not a world record.** The audited conclusion for integers is

\[
 r_3(N)\ \ge\ N\,2^{-2.578437\sqrt{\log_2 N}}
\]

for every sufficiently large integer \(N\). Here \(r_3(N)\) counts the maximum size of a subset of \(\{1,\ldots,N\}\) free of three distinct terms in arithmetic progression. The six decimals can be taken literally by the argument below. The [original manuscript](../audit/geometry/geometry_rim.tex) states a natural-log bound, which passes unchanged. Its direct base-two conversion alone would give a slightly larger coefficient.

A public preprint by Zachary J. Lewis dated 13 December 2026 gives every fixed coefficient above \(2.505337947579\ldots\), in particular \(2.505338\), for the same problem, logarithm and length quantifier. See [the pinned theorem](https://github.com/ZachL111/erdos-142/blob/dc667f61a2e989ef78614d9cdd39870755c26dce/signed-tower/manuscript.md) and [our independent comparison](PUBLIC_COMPARISON.md). The earlier comparison against [the 4c catalogue](https://teorth.github.io/optimizationproblems/constants/4c.html) was incomplete. The smaller coefficient gives larger sets. Establishing this one stronger comparator is sufficient to reject a record claim. No claim about the exact current leader or originality of the private method follows.

## Corrected rate proof

In lines 507–1155 of the original, keep \(\lambda=0.562123\), the iteration, the selected comparison profiles, all floor rules, and their certificates fixed. In the induction and integer transfer use
\[
 \mu'=0.562123040,\qquad x=\mu'-\lambda=40/10^9,\qquad S=10^9.
\]
The original theorem rate and original internal rate \(0.562123001\) yield base-two coefficients in \((2.578437121989,2.578437121990)\) and \((2.578437118007,2.578437118008)\), respectively. Both exceed the literal proposed endpoint. The new rate gives
\[
  2.578436962729 <\sqrt{8\log_2(1/\mu')}<2.578436962730.
\]
Two independent logarithm enclosures use a positive power series with geometric remainder and the odd series for the logarithm of a ratio. See [the direct calculation](tests/logs.py) and [the separate audit](volume/audit_rates.py).

To justify this change, \(M=1427683562=\lfloor R/\lambda\rfloor\), \(R=802533767\). The proved profile and scalar margins at the old rate are 743, 830 and 902. The corner debit is already included. After interpolation, quadrature and the offset trim, the least remaining allowance is
\[
 \min\{743-6475/16-1/2,\ 902-270\}=5405/16.
\]
The following charges are simultaneous upper bounds in those same units.

| Change | Bound | Charge below or equal to |
|---|---|---:|
| Free inputs after exchange | \(M-R/\mu'\le Mx/\mu'\), total coefficient at most one | 102 |
| Two ordinary additional cell types | \(6Sx/(64\lambda\mu')\) | 12 |
| Increased target | \(2Sx\) | 80 |
| Lost bands and small gaps | \(20(2\cdot10^{-12})2S\cdot8\) | 1 |
| Extra allowance retained from the arithmetic verifier | \(2Sx/(8\lambda\mu')\) | 32 |

The sum is at most 227, leaving \(1773/16>110\). The free coefficient bound follows from total width at most two before dividing by four, and the exchange only reduces free width. The scalar uses two circle factors. Use the unrounded reciprocal difference for the additional cell integrals before comparing to the old floored credit. The old removal charges use the larger reciprocal and remain safe. Also \(R/(S\mu')>1.420\), \(4(\mu')^3>0.710\), \(R/S>4(\mu')^2(0.230)\) and \(\mu'<0.563\). Thus the signed input minorants, restricted positive comparisons and density charges still apply. This proof charges the rate change **after** interpolating the original comparison. It does not need a new convergence or derivative assumption.

For clarity in the low potential of line 306 take \(h=2-c(v,w)\) on the negative outer coordinates as well, with offset indicator zero there. This makes the claimed affine midpoint identity explicit. At dimensions two and three use the decreasing linear correction of [CE, section 4](../../../output/erdos142_dec13/envelopes.tex), where the clipped cut can have defect \(-2\). Later offset intervals have a different sign test.

## What was attacked

**Geometry.** The [independent induction review](induction/INDUCTION_AUDIT.md) traces the initial blocks, the real-index condition on every projection, signed representatives, the potential and both terminal hinges. The original 31 planes enter the deletion. The 49 replacement planes enter the additions. Interpolation of their maxima is essential. The [gate table](../GATE_TABLE.tex) was checked against the certificate. At the right edge of the mixed \(Q'\) test the sum can approach four. The strict ceiling gives \(3+0.563999+2(0.218)=3.999999\), so the unwanted modular alternative cannot occur.

**Adversarial tests.** [The exact solver](tests/adversary.py) looks for violations of the carry descent using a relaxation of the branch conditions. It checks that the premises are satisfiable before excluding bad conclusions on the successive lower-lift branches. It also challenges the upper lift, the \(Q'\) edge and the short offset cells. It found no countermodel for those implications. There are [six positive controls](replay/adversary.json) for modified local tests. Dropping either edge trim, the plane, the last cap or the short-cell trim, or loosening the \(Q'\) ceiling, permits a bad local configuration. For example the relaxed ceiling allows \(\sigma_x=.564001,\ s_z=2.999999,\ \sigma_y=-.218\), with \(s_z+\sigma_x-2\sigma_y=4\). Such controls test the sensitivity of a proof step. They have not been lifted to full recursive points.

**Continuous volume.** [The volume review](volume/AUDIT.md) checks both normalization factors and directions of rounding. Removal is charged against the prescribed integrands on surviving subintervals. A lower bound on an entire slice would be insufficient. The signed high credit is 233250 and the low credit is 88045 per lift for seven lifts. The restricted version keeps four of the low lifts. Reintegrating the deleted material by a degree-three triangle rule and a separate one-variable quadrature gives 119848 and 16795. For interpolation the ordinary derivative jumps are downward except for the additional signed term at \(W=1\). Every rectangle crossing that locus pays an undivided 460000 at all its corners. The divided debit 115000 covers the bound 112500. The negative inputs start at \(P_9\), then \(Z_{10}\), then the signed terminal use at \(F_{11}\). No profile is used to establish itself in the same dimension.

**Final witness.** The [original replay](replay/rim.log) compared Python and C++ with undefined-behavior sanitization. In addition, [the separate cell integration](tests/intersections.cpp) scanned 22,095,093 rectangles and used exact midpoint prefixes. It recovered 39,530,464,547 and 1,746,591,941 contributing cells and combined credit 663671 at both rates. [Direct substitution](tests/direct.py) reads the full exported grid as a candidate, without using its iteration rule. It recomputes every row of \(X\), checks the equality of all rows of \(Z\), uses all 443 density charges and the independent checks of the 886 signed entries, and evaluates the scalar. [The resulting floored margins](replay/direct.json) are \(743,830,902\) at the original rate and \(732,815,866\) at the adjusted rate. This is a cross-check on the conservative error ledger above, not an extra margin to add to it.

**Integer conclusion.** With \(L=\log N,\ a=\log(1/\mu')\), choose \(d=\lfloor L^{1/4}\rfloor\), \(q\) the closest integer to \(\sqrt{2L/a}/d\), and \(n=qd\). On the length-four circles, each forbidden step has probability \((N^{-1/n}/2)^n\) of being close to zero in all coordinates after doubling. The union bound over \(1\le h<N\) is strictly below one. Fix a good vector and use a uniform translation. A potential band of width \(N^{-2/n}/3\) forces endpoint separation too small for an integer progression. The measured product and potential bounds then give
\[
 \log(N/r_3(N))\le an+2L/n+O(q+d+\log q)=\sqrt{8aL}+O(L^{1/4}).
\]
Indeed the rounding cost in the leading expression is \(a(n-\sqrt{2L/a})^2/n=O(1)\). The base-two coefficient is \(\sqrt{8a/\log 2}\). Its strict gap below 2.578437 absorbs the lower-order error eventually, without a specified numerical onset.

## Verification boundary and reproduction

The 198 local geometry checks and 918 gate implications concern finite linear claims. [Lean's gate proof](replay/GateClosed.log) and the 27 local Lean results in the original replay use only the standard axioms listed there. The recursive classification, integrals, interpolation and transfer are written proofs. This is an internal review with separate agent and code checks, not external peer review or full formal verification.

From this directory run `sh recheck.sh` for the independent checks on the stored tables. Use `sh recheck.sh --full` to regenerate the grid and replay the original local certificates as well. These are offline checks in the existing project environment. The supporting gate script also reproduces a historical scalar at a different rate. Only its gate certificate is needed here. The original drafts remain unchanged. This note records the correction separately.
