# The logarithmic bound for four-term progression-free sets

11 December 2026. Let `r_k(N)` be the largest size of a subset of the integers from 1 to $N$ containing no arithmetic progression of length $k$ with positive common difference. The notebook's target follows from OpenAI's September 2026 preprint for every fixed $k\ge3$, including $k=4$. Official Erdős #142 still asks for an asymptotic equivalent of $r_k(N)$. [Official question](https://www.erdosproblems.com/142) · [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean)

## From the finite upper bound

Theorem 1.1 gives $r_k(N)\le C_k N\exp(-c_k(\log N)^{\varepsilon_k})$ with all three constants positive for each fixed $k\ge3$. Given any fixed $B>0$, put $x=\log N$. Then

$$
0\le \frac{r_k(N)(\log N)^B}{N}
\le C_k\exp\!\left(B\log x-c_k x^{\varepsilon_k}\right)\longrightarrow 0.
$$

Indeed, $x^{\varepsilon_k}/\log x\to\infty$. Taking $k=4$ and $B=1$ gives the requested little-o. [OpenAI, *Quasipolynomial Bounds for Arithmetic Progressions*, Theorem 1.1](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf)

## From the reciprocal-sum theorem alone

There is also a proof of the notebook's exact target using only Corollary 1.2 of the preprint. Fix $k\ge3$. The input is that every set of positive integers with divergent reciprocal sum contains a progression of length $k$. The bridge is the summability criterion in Tao and Vu, Exercise 10.0.6. Here is a base-four proof including the final passage to all integers $N$. [Corollary 1.2](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) · [Tao and Vu, *Additive Combinatorics*, Exercise 10.0.6](https://www.cs.umd.edu/~gasarch/COURSES/752/S25/BOOKS/AddComb.pdf#page=392)

1. **Separate the intervals.** For each $j\ge0$, set $L=4^j$, choose a $k$-progression-free extremizer $A_j\subseteq[1,L]$, and translate it by $3L$. The translated set lies in $[3L+1,4L]$. All earlier blocks end at or below $L$. If $x<y<z$ form a three-term progression in the union and $z$ lies in this block, then $y=(x+z)/2>L$, so $y\ge3L+1$. Thus $x=2y-z\ge 2L+2>L$, putting all three in this block. Consecutive triples in any longer progression overlap. The entire progression would lie in one block, whose selected subset is $k$-progression-free.
2. **Sum over scales.** Apply the reciprocal-sum theorem to this one $k$-progression-free union. Each point of its $j$th block contributes at least $1/(4L)$. It follows that $\sum_{j\ge0} b_j<\infty$, where $b_j=r_k(4^j)/4^j$. Conversely, each shell $[4^j,4^{j+1})$ splits into three intervals of length $4^j$. Its contribution to the reciprocal sum of any $k$-progression-free set is at most $3b_j$.
3. **Recover the pointwise rate.** Partitioning $[1,4^{j+1}]$ into four intervals gives $b_{j+1}\le b_j$. For $j\ge1$,

   $$
   0\le j b_j\le 2\sum_{i=\lfloor j/2\rfloor}^{j}b_i\longrightarrow 0.
   $$

   For $4^j\le N<4^{j+1}$, monotonicity of $r_k$ gives $r_k(N)/N\le4b_{j+1}$. Multiplying by $\log N\le (j+1)\log 4$ proves the assertion.

This deduction uses the reciprocal-sum statement that the upstream Lean comparator selects. The upstream source also declares a separate quantitative bound with exponent $-c(\log\log N)^{1+\eta}$. That weaker saving itself dominates any fixed power of $1/\log N$, since for $t=\log\log N\to\infty$, $Bt-ct^{1+\eta}\to-\infty$. We checked the definitions of a progression, the interval extremum, and these theorem statements at the pinned revision. This is a source check. [Lean scope](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/docs/159.md) · [Definitions](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Model.lean) · [Theorems](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean)

Lean 4.8.0 checked the separated-block theorem for every $k\ge3$ and arbitrary progression-free subsets of the integer blocks. It also checked the passage from vanishing tails of the geometric density sum to the integer smallness criterion on every interval between successive powers of four, assuming monotonicity and interval splitting. The reciprocal-sum theorem supplies summability through the written argument above. A separate finite verifier checked all 17,306 triples in the first five complete blocks and glued exact extremizers at lengths 1, 4 and 16. The upstream proof was not rebuilt here. [Lean module](../../formalization/lean/Erdos142/SeparatedBlocks.lean) · [Finite verifier](../../verification/scripts/verify_separated_blocks_20261211.py)

## What survives of the independent approach

- The all-pair identity and the frame triangle inequality survive. A counting-norm bound shows that the certificate obtained by applying that triangle inequality to the full chirp frame is uniformly too small at logarithmic density. For real witnesses, selecting the best complete basis of a single nonzero curvature still gives too small a certificate. An interval construction also refutes the claimed universal coefficient estimate CR7. The construction contains four-term progressions. [Cubic residual audit](CR26_CANONICAL_CEILING_20261211.md)
- Once a phase with correlation `δ` has been selected, some semicircle has density discrepancy at least `δ/2` on every finite host. More generally an arc of length `1/m` captures at least `δ/m` for every integer `m ≥ 2`, with a sharp constant. This proves a density increase on a cell. Iterating on the resulting host still needs geometric control. The November terminal Lean statement takes both terminal bounds as hypotheses. [Geometry and recurrence audit](GEOMETRY_20261211.md)
- The original endpoint completion count is positive in the rank and size regime specified in the proof, using a quantitative three-term theorem. The estimate permits small positive completion mean. A separate transfer using the external four-term bound excludes logarithmic-density progression-free examples on sufficiently large T5 hosts. [Mixed-host sampling proof](LOW_MEAN_FOURIER_20261211.md)

The notebook’s independent iteration still needs a phase-selection argument on those hosts. The open question for official #142 is to obtain matching asymptotics, including a lower bound of the same leading size.
