### Joint physical disjointness with a quota for every prime direction

Use the composite $P$, heights, lift and hypotheses of the next section. At every height one can select a **single physically disjoint family** and assign each of its progressions to one prime $p\mid P$ not dividing its physical step. Simultaneously for every height and prime the assigned count is at least
$$
 (1-o(1))\frac{Pg\,\sigma\log p}{4k(k+D)}.
$$
Here $D=\binom{k}{2}(2k(k-1)-1)$. No source pair occurs twice anywhere, even between different heights. Unlike the single-direction conclusion below, a progression assigned to $p$ can vary in other prime directions too, and the quota is aggregated over residues. The two conclusions need not use the same selections.

**All subsets of directions.** Fix a height. A physical progression of step $d$ has nonempty direction set $S=\{p:p\text{ prime},\ p\mid P,\ p\nmid d\}$, since $P\mid d$ is impossible. For any nonempty set $J$ of prime factors let $u=\prod_{p\in J}p$. Progressions with $S\subseteq J$ are exactly those within individual residue rows modulo $P/u$. Every cover of them has at least
$$
 P|Y|-(P/u)r_k(un)\ge Pg(1-u^{-\sigma})-P(g-|Y|)
 \ge (1-o(1))Pg\,\sigma\sum_{p\in J}\log p
$$
sites. The error is uniform since $g-|Y|=o(g/L)$, $\log u\ge\log2$ and $\sigma\log P=o(1)$.

**Fractional quotas.** Choose a common $\epsilon=o(1)$ covering the preceding errors, and set $b_p=(1-\epsilon)Pg\sigma\log p/k$. Order primes by arbitrary nonincreasing nonnegative weights. At each prime greedily add disjoint progressions having this direction until none can be added, tagging new progressions by that prime. For each prefix $J$, the sites already used cover every progression meeting $J$ in a direction, in particular every progression with $S\subseteq J$. Hence the number selected through this prefix is at least $\sum_{p\in J}b_p$. Summation by parts proves that the weighted count dominates the same weights applied to $b$.

Consequently there are nonnegative fractional weights $x_{e,p}$ on legal tagged progressions with totals $b_p$ and physical vertex loads at most one. Indeed the convex hull of the finite matching count vectors is downward closed in the nonnegative orthant by random thinning of each tag. If $b$ lay outside it, a strictly separating linear functional could have its negative coordinates set to zero without increasing its supremum on the hull, contradicting the weighted construction. Take the matching marginals of a convex combination giving $b$. Write $x_e=\sum_p x_{e,p}$.

**Joint integral selection.** Use these marginals at all heights. Join two progressions if they meet physically at the same height or share a source pair anywhere. By the bounded-reuse argument below at most $D$ neighbors arise from pairs. The sum of $x$ over all neighbors of a vertex is at most $k+D$ by the physical loads and $x_e\le1$. Independently for each progression choose tag $p$ with probability $x_{e,p}/(2(k+D))$, otherwise leave it unchosen. Keep a chosen progression only if no neighbor is chosen. The sum of neighboring choice probabilities is at most $1/2$, so at each height the expected retained count at tag $p$ is at least $b_p/(4(k+D))$.

For clarity, this count has variance $O_k(\sum_e x_e)$ with the sum over all heights. Resampling the outcome at one progression changes the count by at most $2(k+D+1)$, because in either outcome at most $k$ retained neighbors can meet its physical sites at its own height and at most $D$ others can share pairs. There is no change unless the old or new outcome chose the progression, of probability at most $x_e/(k+D)$. Sum the mean-square changes using the independent-variable variance inequality (expose the choices successively and apply conditional Jensen to each martingale difference). Now $\sum_e x_e=n^{1+o(1)}$ and $\min_p b_p=n^{1+o(1)}$. Chebyshev with relative tolerance $1/L$ and a union bound over $n^{o(1)}$ height-prime pairs give the asserted quotas.

This exploits the rank bound at every divisor $u$ of the expansion. It excludes explanations in which all prime directions require the same small set of physical sites and no other mixed words intervene. There is no claim of disjoint source sites within a height, only physical disjointness and global source-pair disjointness. The argument still leaves room for the required packings.
