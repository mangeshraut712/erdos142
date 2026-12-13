# What small free sets tell us about Erdős 142

13 December 2026 · Internal working note · [Paper](small_sets.pdf) · [Source](small_sets.tex) · [21 earlier papers](../erdos142_dec13/README.md)

**The all-length equivalent remains open here.** The [formal problem statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean) asks for a ratio tending to one as the interval length tends to infinity. A set of logarithmic density one can still omit infinitely many lengths. The [previous proof review](../../docs/audits/REVIEW_21.md) addresses the correctness of individual steps. This note asks how far the resulting statements can take us toward that limit.

## A different input to the estimate

For a fixed progression length $k\ge3$, count the free sets with exactly $j$ elements in an interval of length $N$. Denote this count by $a_j$. Put $g=\lceil\log_2(2N)\rceil^4$ and stop at the first $t\ge1$ satisfying

$$
t!\,a_t\le (gt)^t.
$$

Use $F(N)=(g+1)t$. The rule never requests $r_k(N)$, sets larger than $t$, or an example of a maximizing set. Its small-input behavior is poor. At $N=16$, $g=625$ and it stops immediately. The finite tests are for proof steps, not a fit to a numerical trend.

- **All lengths.** The stopping value strictly bounds $r_k(N)$ from above. Eventually the last size counted is at most $r_k(N)(\log N)^{-4+o(1)}$. Counting it can still take enormous time. Section 6 also derives a lower comparison from a second evaluation, with an unspecified asymptotic error constant.
- **Most lengths in logarithmic measure.** Theorem 1 gives a bound on the total logarithmic error inside any prescribed window. It implies $F(N)/r_k(N)\to1$ on one set of logarithmic density one common to all fixed $k$.
- **Lengths chosen from counts alone.** Section 7 compares consecutive estimates on a finite geometric sequence starting at $T$. The smallest ratio picks a length in $[T,T\exp(O_k((\log\log T)^3))]$ where the relative error is $O_k((\log\log T)^{-1/2})$. The choice can depend on $k$.
- **Positive moments.** Section 9 bounds the mean number of sites under an order-$t$ positive moment relaxation by the same estimate. The argument uses Boolean identities and nonnegativity on squares. It does not assume a global probability distribution.
- **A failed shortcut.** For $g=N^a$ with $1/(k-1)<a<1$, the altered rule gives $(1+o(1))N$. Even the bound obtained from disjoint blocks of length $k$ rules out that prediction.

The literature already has results about counting **all** sizes together. See [Morris, Ortega and Rué](https://arxiv.org/abs/2607.17746) and [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21). The question studied here is how early the counting can stop. The proofs reuse the elementary shrinking argument and digit estimates in [Counting by matchings](../erdos142_dec13/counting.tex) and include those details. No claim of novelty or external peer review is made.

## Where the 21 papers leave the problem

For $L_k(N)=\log(N/r_k(N))$, an equivalent needs an additive error tending to zero in $L_k$. Each row isolates an implication that would still need proof even if the cited paper's estimates are granted.

| Paper | What remains to be shown |
| --- | --- |
| [Convex envelopes](../erdos142_dec13/envelopes.tex) | The volume witness yields a construction. A converse would have to bound arbitrary integer sets, including ones without those torus coordinates. |
| [Three lifts](../erdos142_dec13/triple_lift.tex) | The rate 0.560650 was improved to 0.560674 in the envelope paper. Either rate still leaves a loss on the square-root scale. |
| [Encoding](../erdos142_dec13/encoding.tex) | A better dependence on fixed $k$ in a limsup does not give the limiting coefficient, let alone the additive error. |
| [Repeated boxes](../erdos142_dec13/boxes.tex) | The polynomial lift controls constructed sets. An inverse theorem placing an arbitrary extremizer inside a comparable construction is missing. |
| [Equal digit counts](../erdos142_dec13/balance.tex) | The obstruction uses complete histograms. It leaves the option of taking a subset of a histogram. |
| [Convolution](../erdos142_dec13/concentration.tex) | The inverse step trades gain against added frequencies and width loss. A sharper iteration would need a global estimate on those losses. |
| [Restricted grids](../erdos142_dec13/powers.tex) | The proposed three-term lower bound on $L_3$ still has leading power $1/4$, while the construction gives an upper bound with power $1/2$. |
| [Common shifts](../erdos142_dec13/grid.tex) | Enlarging the grid improves iterated logarithms. The cost of carrying simultaneous restrictions still enters each step. |
| [Two sites](../erdos142_dec13/alignment.tex) | The estimates concern compatible laws at the two sites. Passing to actual density after removing the background weakens the increment. |
| [Prescribed moment](../erdos142_dec13/advancement.tex) | Concentration is an alternative outcome. One would need to turn that outcome into an increment with controlled costs. |
| [Two costs](../erdos142_dec13/twocost.tex) | After changing weights one must verify the next hypotheses and bound the growth of the new weight. A normalized gain can come from the earlier weight. |
| [Overlap limit](../erdos142_dec13/edge_limit.tex) | The example blocks one relaxation of the threshold. Its indicator contains progressions, so it cannot rule out a stronger argument exploiting freeness. |
| [Midpoint deletions](../erdos142_dec13/deletion.tex) | Free sets disappear in one round. Bounds for many rounds do not give a sharp one-round threshold. |
| [Positive moments](../erdos142_dec13/positivity.tex) | Finite-degree laws need not extend to a global free set. Section 9 here uses a growing degree to obtain a bound directly. |
| [Masks](../erdos142_dec13/masks.tex) | The exponential lower bound on feasible density obstructs constant-degree methods. It leaves a wide gap to the sufficient order found here. |
| [Converse for moments](../erdos142_dec13/positive_upper.tex) | The reciprocal-order and interval-size errors need not be small relative to the true density. The order in the present note is still very large. |
| [Density windows](../erdos142_dec13/window.tex) | A small doubling loss in every sufficiently late window is the missing input. Numerical countermodels are not automatically realizable by sets. |
| [Counting by matchings](../erdos142_dec13/counting.tex) | A comparison to a shorter interval leaves an unknown density ratio. Sections 6–7 here restrict the sizes counted and select lengths, but do not force regularity everywhere. |
| [Prescribed errors](../erdos142_dec13/prescribe.tex) | The strong signed matching construction has constant-factor size. Transferring it to every near-maximizer would require control of the size loss. |
| [Successive lengths](../erdos142_dec13/ratios.tex) | Recurring intervals with a single fixed length need not cover all sufficiently large integers. The endpoint examples explain why the same inequalities cannot supply that quantifier. |
| [Reciprocal sums](../erdos142_dec13/reciprocal.tex) | The weighted comparisons and convergence tests do not give the pointwise main term at each length. |

## A precise obstruction to pursue

Write $M_D(N)$ for the largest size when each retained site may lie in at most $D$ progressions inside the set. Thus $M_0=r_k(N)$. Theorem 2 locates the relevant degree around $g^{k-1}$. For the displayed rule, a sufficient condition is

$$
M_{\lceil\log_2(2N)\rceil^{8(k-1)}}(N)=(1+o(1))r_k(N).
$$

Even for fixed $D$, the assertion at all lengths remains unproved here. Section 8 shows that the family of fixed-degree statements is equivalent to requiring that every set a fixed fraction above the optimum have a number of progressions growing faster than $r_k(N)$. This condition would justify some slowly growing choice of $g$. It supplies no prescribed growth rate. An explicit evaluation of the small-set counts would still be valuable.

At $N=16$, $k=4$, exhaustive search gives $r_4(16)=10$ but $M_1(16)=11$. A witness is $\{1,2,3,5,6,8,9,10,13,14,15\}$. Thus simply replacing a degree-one set by an equally large free set fails at finite length. A limiting proof may lose a vanishing fraction.

## Reproduce the checks

Run from the repository root with Python 3.10 or newer and assertions enabled. The [checker](check_small_sets.py) uses the standard library. It enumerates all subsets separately from a combinations-based test of all 456 count layers. It compares all 48 maxima for $k=3,4,5$ and $1\le N\le16$ with the [saved interval data](../../verification/results/OFFICIAL142_CUTOFFS_20261212.json). The [results](checks.json) include rational probability and moment checks, finite label grids, overlaps in lists of recorded sites, sample deletion and residue partitions.

```sh
set -eu
p=output/erdos142_sparse_counts
scratch=$(mktemp -d)
python3 -B "$p/check_small_sets.py" > "$scratch/out.json"
cmp "$scratch/out.json" "$p/checks.json"
tectonic --untrusted -o "$scratch" "$p/small_sets.tex"
```

[Stopping.lean](Stopping.lean) uses Lean 4.34.1 and [Mathlib at d13f23b](https://github.com/leanprover-community/mathlib4/tree/d13f23b723b8a846827a245b89c10fc7d3f11612). From the root of a built Mathlib checkout run the following, substituting the actual source path.

```sh
lake env lean -DautoImplicit=false /absolute/path/to/erdos142/output/erdos142_sparse_counts/Stopping.lean
```

| Lean theorem | Scope |
| --- | --- |
| `SmallFreeSets.upper` | At a positive crossing with integer $g$, each member of a hereditary family has size strictly below $(g+1)t$. |
| `SmallFreeSets.terminates` | When $gt$ reaches the ambient size, the count crosses the threshold. |
| `SmallFreeSets.sample_bound` | If each good sample contains an eligible subset, counting its extensions gives the upper bound used in §5. |

The axiom reports list only propositional extensionality, classical choice and quotient soundness. The file treats the combinatorial implications abstractly. The random-sample hypothesis, entropy estimates, asymptotic bounds, moment relaxation and most-length conclusion still rely on the written proof. The finite computations do not verify an infinite limit.
