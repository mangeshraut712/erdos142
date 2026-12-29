### How tightly B1 lengths must cluster

**Result.** The earlier AH.4 bound can be sharpened. Fix $k\ge3$ and $\delta>0$. Among $J\le j<2J$, at most
$$
                   O_{k,\delta}(\sqrt J\log J)
$$
blocks $[2^j,2^{j+1})$ contain even one $N$ with $C_{H(N)}(N)\ge(1+\delta)r_k(N)$. They can be covered by $O_{k,\delta}(\sqrt J)$ intervals of $O_k(\log J)$ consecutive block indices. This applies both to original excesses and to B1 selected lengths by taking $1+\delta<\sqrt{a_0}$.

**Proof.** Let $X_j$ be the largest log score ratio in block $j$. Take $P=J^{4k-2}$, $h=\lceil2\log_2 J\rceil$, $w=h+\lceil\log_2 P\rceil$. Apply (146) using all primes up to $P$. There are $\gg P/\log P$ primes by AG.2, each step has at most $2J$ distinct prime divisors, and $H(N)=O_k(J^{4k-4})$. The progression term is therefore nonpositive for large $J$. Partition each shorter interval into pieces of length at most $2^{j-w}$ and the interval of length $2^{j+h}$ into pieces of length at most $N$. The two rounding factors are each at most $1+2^{1-h}$, giving
$$
 X_j\le\log(d_{j-w}/d_{j+h})+2^{2-h}.
$$
Each consecutive drop appears at most $h+w$ times. Equation (152) bounds their total over the union by $O(\sqrt J)$. Thus $\sum X_j=O_k(\sqrt J\log J)$, and each counted block contributes at least $\log(1+\delta)$. If indices are separated by at least $h+w$, their drops are disjoint and each contributes at least $\tfrac12\log(1+\delta)$ for large $J$. Taking a maximal such subfamily proves the covering assertion.

**Why this still allows every selected length to be exceptional.** B1 itself forces, along its selected sequence,
$$
 \liminf(\log\log N)\frac{J_k(N)}{r_k(N)}
 \ge\frac{\log a_0\,\log2}{2(4k-3)}>0 .
$$
By (154), every sufficiently late selected length must therefore lie in a discarded block. Proving that this cannot happen would exclude the assumed unbounded fixed-excess sequence and establish A1. A vanishing proportion of exceptional blocks is compatible with this concentration.

**Test of the method.** [AI.2–AI.3](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) construct an artificial integer rank and score model attaining $\Omega(\sqrt J\log J)$ selected blocks. It obeys the stated subadditivity and product tests, uses one integer step profile for every aggregate row test, and makes the displayed B1 minimization select the starting length itself on those blocks. This shows that those numerical conditions alone cannot prove the desired exclusion. The model has no established realization by actual subsets of $[N]$. The remaining step is to exploit a constraint that requires the same sites to realize the progression incidences across the different rows, or another property absent from the model.
