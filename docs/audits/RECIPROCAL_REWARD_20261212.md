# The separate $5,000 question

12 December 2026 · Offline evidence and mathematical scope

## What the amount refers to

The supplied screenshot lists $10,000 for an asymptotic formula for $r_k(N)$. Its commentary mentions $5,000 separately, with a cross-reference to problem 3. The comparison concerns essentially the estimate

$$
r_k(N)=o_k(N/\log N)\qquad\text{for each fixed }k\ge3.
$$

There is no indication of a halfway payment for problem 142. The word “essentially” matters. A related formulation says that every set of positive integers with divergent reciprocal sum contains arbitrarily long arithmetic progressions. This implies the displayed bound. The displayed rate alone does not give a summable majorant for the reciprocal series.

The screenshot agrees with lines 38–43 of the earlier local Git copy. From the repository root this read-only command retrieves the passage.

```sh
git show cc3251f1cf2af4e9161b459270e0618f489dd9cb:docs/literature/OFFICIAL_142.md | sed -n '34,48p'
```

The [October audit](VACUITY_OF_FULL_GROUP_OPEN_20261002.md#L91) records the cross-reference. The [December audit](LOCAL_TARGET_20261211.md) supersedes its assessment of the mathematical status. The [local award notes](../literature/OFFICIAL_142.md) record priority and peer-reviewed publication requirements. The original wording of the $5,000 offer, the live problem status, any payment and current eligibility have not been established in this offline check. No claim was submitted.

## What was already in the archive

The December audit attributes a stronger bound for all fixed lengths to Theorem 1.1 of OpenAI’s September 2026 preprint *Quasipolynomial Bounds for Arithmetic Progressions*, pinned there at revision `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. If that input holds, then for some positive constants $C_k,c_k,\epsilon_k$,

$$
\frac{r_k(N)\log N}{N}
\le C_k\exp(\log\log N-c_k(\log N)^{\epsilon_k})\longrightarrow0.
$$

The audit also records the reciprocal-sum result as Corollary 1.2. Neither upstream proof was rebuilt here. Both deductions rely on earlier work and give no evidence for a first-solution prize. For $k=3$ alone the [project's proof of K1](../../output/tex/forecast.tex) also gives the displayed limit directly, since $(\log N/\log\log N)^{1/4}/\log\log N\to\infty$. A result restricted to three terms does not cover every fixed length.

## Work completed in this continuation

**Conditional Lean theorem.** The [integer proof](../../formalization/lean/Erdos142/ReciprocalBridge.lean) defines the true finite maximum, proves interval splitting and monotonicity, chooses extremizers and combines them into one progression-free set using [separated blocks](../../formalization/lean/Erdos142/SeparatedBlocks.lean). Only pointwise reciprocal convergence on each free set is assumed. The starting cutoff may depend on the set. The proof checks the missing passage from the reciprocal tails of the glued set to the tails of the series of extremal densities. For every integer $q$ it concludes, for all sufficiently large $j$ and every $4^j\le N<4^{j+1}$,

$$
q(j+1)r_k(N)\le N.
$$

Since $\log N\le(j+1)\log 4$ and $q$ is arbitrary, this gives the logarithmic estimate. In the integer Cauchy condition, multiply reciprocals by a common scale $B$ and round down. On a finite interval, choosing $B$ divisible by every positive integer there removes the rounding. This interpretation and the final real-log conversion are written arguments. Lean 4.8.0 verified the integer implication. [Reproduction steps](../../formalization/lean/README.md)

**Comparison theorem.** The [four-page note](../../output/pdf/reciprocal_tails.pdf) and [LaTeX source](../../output/tex/reciprocal_tails.tex) give an elementary construction without the external convergence input. For each $k$ a single free set $A_k$ works for every cutoff $M$. With $S_k(M)=\sum_{n\ge M}r_k(n)/(n(n+1))$, its reciprocal tail lies between $\theta_k S_k(M)$ and $S_k(M)$, where $\theta_k>0$ and $1-\theta_k=O(1/k)$. Every free set satisfies the upper bound. Equation (9) handles all nonnegative nondecreasing weights at once. The construction does not by itself prove that $S_k(1)$ is finite.

**Relevance to problem 142.** Under the archived finite upper bound, equation (11) shows that the log of the inverse reciprocal tail tracks $\log(M/r_k(M))$ with error $O_k(\log\log M)$. A relative asymptotic formula requires an error tending to zero in the logarithm after accounting for any explicit correction. This gap is still open here. No novelty or peer review is claimed for the comparison.

The [exact finite checks](../../verification/scripts/verify_reciprocal_tails.py) include the boundary triple $(2,5,8)$, which invalidates a one-unit shorter gap for $k=3$. The corrected construction passes 10,290 interval separation tests. Finite checks test the construction and arithmetic. Only the conditional base-four argument is formalized.
