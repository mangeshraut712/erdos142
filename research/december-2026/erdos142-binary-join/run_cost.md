### Terminal progressions control the cost of overlapping words

Use the common trimmed BF.1 source $Y$ and a list of $M$ distinct odd heights divisible by its separating modulus $q_0$. Write $e_l$ for the number of increasing ordinary $l$-term progressions in $Y$, and $b_l=e_l-e_{l+1}$. Thus $b_l$ counts maximal ordinary runs of at least $l$ sites, summed over positive strides. Assume the BF cutoff exceeds $3k$ and $q_0$ is coprime to six (for the alternating result only oddness is needed).

**Ordinary two-copy lift, $k\ge4$.** Summed over heights, at most $b_{\lfloor k/2\rfloor}$ physical deletions suffice. In particular at a B1 gap with total source trim $o(\delta g)$,
$$
 b_{\lfloor k/2\rfloor}\ \ge\ (2-o(1))M\delta g .
$$
This counts a long ordinary run only once at its stride, regardless of how many windows it contains.

**Terminal injection.** For $q=2,3$ consider source words of $L\ge2q$ sites with gaps repeating a nonconstant binary block of period $q$ on the values $d,d+h$. Require the word to lie in $Y$, without requiring a physical lift. Count up to reversal across all heights, writing $T_{q,L}$ for the count. Each stride over $q$ indices is the same signed integer $D$. It is nonzero since the modular step is nonzero by injectivity, and $q$ is invertible. In particular no word has more than $q(k-1)$ sites by freeness.

An oriented word fails to extend periodically on the right exactly when $x_{L-q}+D$ is absent from $Y$. Its last column ending at $x_{L-q}$ contains $\lfloor L/q\rfloor$ sites spaced by $D$ (indices congruent to $L$ modulo $q$). The resulting directed terminal progression determines the word. Indeed its signed stride divided by $q$ modulo $q_0$ recovers the modular step, the terminal site fixes the origin, injectivity recovers each site and the two gap values determine $h$. There are two directions per maximal ordinary run. Each oriented extendible word has exactly one continuation, so counting both orientations gives
$$
 T_{q,L}-T_{q,L+1}\le b_{\lfloor L/q\rfloor},\qquad
 T_{q,L}\le e_{\lceil L/q\rceil}.
$$
The second bound uses the same recovery from the column starting at index zero, again cancelling the two orientations.

In the ordinary lift $2Y\cup(2Y+h)$ all target progressions of length at least $k$ have odd step by freeness. Every alternating source word lifts uniquely up to reversal by alternating offsets, with signed step $2d+h$. Thus the number of maximal target runs of length at least $k$ is $T_{2,k}-T_{2,k+1}$ summed over heights. Their lengths are at most $2(k-1)$, so the $k$th site of each hits every window. This proves the ordinary claim.

**Random phase lift, $k\ge9$.** For each $q=2,3$ the expected cost of hitting all period-$q$ windows summed over heights is at most
$$
 \sum_{j=1}^{q-1}\left[
 \frac{2 b_{\lfloor L/q\rfloor}}{q^2(L-2q+1)}
 +\frac{2 e_{\lceil (L+1)/q\rceil}}{q(L-2q+1)^2}
 \right]_{L=jk}+o(T_{q,k}).
$$
Here the uniform error is for fixed $k$ as the BF cutoff tends to infinity. One may take the smaller of this and the individual window bill. Other periods still need separate payment.

For each positive physical stride and residue row group consecutive starts of period-$q$ windows. Adjacent starts share at least $q$ gaps, so the patterns agree throughout their union. A group spanning $R$ physical sites costs $\lfloor R/k\rfloor$ deletions by taking every $k$th site. If $C_L$ counts physical period-$q$ windows of length $L\ge k$, the group contributes $(R-L+1)_+$ to $C_L$. Thus the bill is exactly $\sum_{j=1}^{q-1}(C_{jk}-C_{jk+1})$ since $R\le q(k-1)$.

Average by the CM interval calculation below for each length. Pair each oriented extension with its prefix and divide by two, allowing either physical sign. Unextended prefixes cost at most $2/[q^2(L-2q+1)]$ in area by the triangle formulas below. For an extension, the extreme residue classes at the peak stay fixed. Each denominator in the two reciprocal terms stays unchanged or increases by $q$ as its last index advances. Both start at least $L-2q+1$, so the area loss is at most $2/[q(L-2q+1)^2]$. Apply the terminal injection to unextended prefixes and the first-column count to extensions. All errors sum as claimed by prefix monotonicity.

[Arithmetic checks](../erdos142-binary-join/run_cost.py) · [Results](../erdos142-binary-join/run_cost.log) cover the run identity and reciprocal estimates for $9\le k\le80$. The remaining issue even for the ordinary lift is an upper bound on the terminals admitting the prescribed interleaved columns. The unrestricted $b_l$ can be too large for the desired contradiction. This does not establish (259).

