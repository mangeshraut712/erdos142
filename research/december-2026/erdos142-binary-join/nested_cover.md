### An upper bound with no multiplier on the cap cost

Use any feasible fractional cover (579) of the actual labelled rows, with $0\le c_h\le1$, nonnegative local site prices $x_{hu}$ and global pair prices $p_e$. Let $X=\sum x_{hu}$, $P=\sum p_e$, and $U_s$ denote the integral combined cost. For triple supports on the BF injective list,
$$
 U_s\le s\sum_h c_h+3X+\frac{89}{35}P.
$$
In particular a sufficient condition for (259) with full right side is
$$
 3X+\frac{89}{35}P<s\sum_h(1-c_h).
$$
This test uses the original rows without enlarging the common deletion. It is not established for the required optimizers.

**Nested residual rows.** In fact for supports of size at most $k$, take one uniform $u\in[0,1]$. Buy cap $h$ if $u\le c_h$. Otherwise buy every local site with $c_h+kx_{hu'}\ge u$ (here $u'$ denotes the site). Expected site and cap cost is exactly
$$
 s\sum_h c_h+\sum_{h,x}\min(1-c_h,kx_{hx}).
$$
A row $W$ at height $h$ is unpaid on a final interval of length
$$
 r_W=(1-c_h-k\max_{x\in W}x_{hx})_+\le\sum_{e\subset W}p_e,
$$
where pair sums always run over two-element subsets. In particular rows with no paid pair have zero residual. The use of the same threshold at all heights makes the intervals nested.

**Grouping triples.** Assign each positive-residual triple to the earliest of its three pairs in a uniformly random global ordering, independent of $u$. Include zero-price pairs in this ordering. Buy a pair once if any assigned row is unpaid. For each pair $e$ order its incident positive-residual rows by decreasing $r_W$, breaking ties arbitrarily. A row saves its individual unit payment if assigned to $e$ together with any preceding row at $e$ and unpaid. Each such row is counted only once since it has one assigned pair. Two distinct triples at a pair have no other common pair. Here the same three sites cannot realize two centers, since subtracting midpoint equations modulo $q$ would give three times a nonzero residue difference equal to zero. Thus the probability that two specified incident rows choose $e$ is $1/5$, and for three it is $1/7$. By inclusion-exclusion the second row saves with probability $1/5$ conditional on being unpaid, and the third with probability $2/5-1/7=9/35$. For $d_e\le3$ positive-residual rows at $e$, the expected total cost is therefore at most the displayed site and cap cost plus
$$
 \sum_W r_W-\sum_e\left(\tfrac15 r_{e,2}+\tfrac9{35}r_{e,3}\right),
$$
where absent ranks have residual zero. This is an instance-dependent upper bound. For fixed ordering the expected pair cost over $u$ is the sum over pairs of the maximum residual assigned, hence monotone in all residuals. To get a coefficient bound, replace $r_W$ by $\sum_{e\subset W}p_e$ on its positive support only. Each replaced residual at $e$ is at least $p_e$, so the coefficient for $d_e=1,2,3$ is at most $1,9/5,89/35$ respectively. Pairs of degree zero cost nothing. This proves the bound. A realization no more costly than the expectation exists since the choices yield finitely many covers.

**Comparison.** For $k=3$ and three rows per pair, the capped uniform multiplier (581) exceeds three. Here the uniform multiplier is at most three and the cap term is exact in expectation. Even without grouping, the nested threshold gives $s\sum c_h+kX+\sum_e d_ep_e$ for all $k$ by buying a pair for each unpaid row. For large pair multiplicities the harmonic estimate in DY can still be better. The reduction DZ allows a weaker hypothesis if one can modify the source. None of these rounding bounds establishes a fractional saving.

The [finite check](../erdos142-binary-join/nested_cover.py) enumerates the pair orders at one shared pair of degrees one through three and verifies the threshold identities on a six-step grid. See [output](../erdos142-binary-join/nested_cover.log).
