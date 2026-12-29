### A size barrier for forcing cancellation by a common set of shifts

For the pruned three-box pattern $G$ put $\mathcal C=-(G+G-2G)$, where $2G$ here denotes dilation. An index progression with shift discrepancy in $\mathcal C$ gives an exact physical triple. One possible rank argument would restrict to shifts in a set $E\subset[0,W)$ such that
$$
 E+E-2E\subseteq\mathcal C.
$$
Then the retained indices in a triple-free construction must themselves be triple-free. The following bound concerns this sufficient test, including repeated shift values.

**Claim.** Every such $E$ has at most $40M^d$ elements. More generally any $E$ misses at least
$$
 \frac12\left(\frac{|E|}{40M^d}-1\right)
$$
distinct positive magnitudes, in the sense that for each magnitude some signed discrepancy from $E+E-2E$ is outside $\mathcal C$.

**Proof.** Write each shift uniquely as
$$
 e=r+F\left(jB^d+\sum_{i=0}^{d-1}z_i B^i\right),
 \quad 0\le r<F,\quad 0\le j<5,\quad 0\le z_i<B=4M .
$$
Group by $j$, by $\lfloor8r/F\rfloor$, and by each $z_i\bmod M$. Take two distinct shifts in a group with difference $a$. The four values $\pm a,\pm2a$ are available discrepancies. At least one is outside $\mathcal C$.

Indeed, in the unpruned box any discrepancy has low part of absolute value below $F/2$ (the individual low entries are below $F/4$ in absolute value). Its high digit coefficients before carrying lie between $-2M+2$ and $2M-2$. If any $z_i$ differ, use the first differing position starting from the least significant. The difference there is $\pm M,\pm2M$ or $\pm3M$. Multiply by one or two to get $2M$ modulo $B$. The multiplied low difference has magnitude below $F/4$, so comparison with a pattern discrepancy forces equal low parts. The preceding high coefficients must then vanish successively modulo $B$, and no allowed coefficient at the chosen position equals $2M$ modulo $B$. This excludes both signs.

If all $z_i$ agree, both $\pm2a$ are small nonzero even integers. A pattern discrepancy of this size has zero high part, hence coordinatewise midpoint digits and midpoint tags. Equal tags give nonnegative low discrepancy by convexity, while distinct tags give odd discrepancy by the offset $-2R-2h-1$ in the box construction. Thus the unnegated pattern cannot give the negative even value. This proves the pair assertion for either sign convention. Translation and pruning cannot introduce a new discrepancy.

For the quantitative bound take a largest group of size $b$. Relative to its smallest element the $b-1$ positive differences are distinct. Each yields a missed magnitude equal to itself or twice itself, hence at least $(b-1)/2$ magnitudes.

**Application to affine filtering.** In the rank setting of the divisibility bound below, retain block $i$ when $u_i+ai+c\bmod 4W$ lies in $E$, with arbitrary integral $a$ and uniform integral $c$ modulo $4W$. On a retained index triple the shift discrepancy equals the discrepancy of the three representatives because both have absolute value strictly below $2W$ and they agree modulo $4W$. Thus the full containment test would give
$$
 s|E|/(4W)\le r_3(\lceil N/(4W)\rceil)\le 2r_3(N)/r_3(2W).
$$
To contradict the outer comparison at $sg=\alpha r_3(N)$ would require $|E|>8Wg/(\alpha r_3(2W))$. This exceeds $40M^d$ eventually since $g\ge2M^d$ and $r_3(2W)=o(W)$ by Roth's theorem. Hence this particular uniform cancellation test cannot reach the required threshold. This does not bound filters using different sets at different indices, or requiring cancellation only for realized triples.

The [finite check](../erdos142-binary-join/shift_palette.py) tests 607,752 pairs in a two-digit variant with tag offset $-7$, covering the first low interval and all digit residue classes at one tag. It also confirms that dropping the grouping restriction fails. See [output](../erdos142-binary-join/shift_palette.log).
