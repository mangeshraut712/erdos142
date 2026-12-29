### Physical deletions halve the label bound and give rounding for every length

The label argument below paid for both copies of the designated source site. One copy suffices, even before modular separation. There is also a separate fractional test that lets a physical site cover all its roles together.

Let $A\subset[0,n)$ be a maximum $k$-free set of size $g$. For odd $1\le h<2W$, $W\le n$, consider progressions in $(2A\cup(2A+h))\cap[0,2n)$. Each has odd step, since even steps stay in one free row. Mark any three consecutive terms per progression. Their endpoint sources $x,z$ have opposite parity by the odd physical step. Put $x$ even and $z$ odd, and let $y$ be the middle source. Use the three labels and costs of the next section on the marked triples only, with fractional minimum $F$. Then
$$
 2g-r_k(2n)\le r_k(W)+\frac{3F}{2W}.
$$
An integral bill $C$ gives $C/W$ in place of $3F/(2W)$. Indeed the signed defect $d=x+z-2y$ is $h$ for endpoints in the even physical row and $-h$ otherwise. The label and designated source recover $d$ by subtracting twice the source from the center label or subtracting the endpoint label from the source. Thus every charged incidence specifies a single physical vertex to delete, even when the center source repeats an endpoint. The rounding below selects a label cover of cost at most $3F/2$, so averaging the resulting physical deletions proves the bound.

In particular the dyadic argument below gives a fractional label matching of mass at least $(2/3-o(1))\Delta n$ and a disjoint label matching of size at least $(2/9-o(1))\Delta n$ for **every fixed $k$** on its selected lengths. Here the candidate-site sets have size at most $r_k(2W)$ by restriction. The factor two improvement concerns joining. For a source cover in (259) one still pays once per source, so the old sufficient threshold $3F/(2m)<s$ is unchanged.

**Separation audit.** On a source injective modulo odd $q$ with all heights multiples of $q$, every present label costs exactly one. Indeed the designated site is congruent to half the center label or to the endpoint label modulo $q$. The recovered site determines the sign and height. In particular the label program decomposes completely by height and sign on this source. It cannot by itself exploit payments shared across BF heights.

**Pooling physical roles.** Let $P_h$ be the fractional vertex cover minimum on the physical $k$-term progressions at height $h$, giving each physical vertex unit cost. Then
$$
 2g-r_k(2n)\le r_k(W)+\frac1W\min\left\{\frac32 F,\ c_k\sum_h P_h\right\},
\qquad
 c_k=\begin{cases}
 k/2&k\text{ even},\\
 k/2+1/4&k\equiv3\bmod4,\\
 k/2+3/8&k\equiv1\bmod4 .
 \end{cases}
$$
We have $\sum_h P_h\le F$ by adding the prices charged to each physical vertex. The pooled term uses all $k$ sites and can exploit a common vertex appearing in different roles.

**Rounding proof.** Assign random numbers uniform on $[0,1]$ marginally to the four physical residue classes modulo four so that their sum with multiplicity over any odd-step progression is at most $c_k$. Delete a vertex of fractional price $p$ if its class number is at most $c_kp$. Every progression is hit since its prices sum to at least one, and expected cost is at most $c_kP_h$. For even $k$ use complementary uniform numbers on even and odd sites.

For odd $k$ use the following elementary coupling. Given positive lengths with largest at most half their sum, form planar vectors of these lengths summing to zero by closing a polygon. Equivalently, the possible magnitudes of a sum of segments of lengths totaling $S$ with maximum $M$ form $[\max(0,2M-S),S]$ by adding segments one at a time and the triangle inequality. Project the vectors onto a uniform random unit vector in three dimensions. Each projection is uniform between minus and plus the corresponding length, by the equal-area formula for spherical bands. Thus one can couple uniform variables on intervals so their weighted sum is constant whenever the weighted half-widths satisfy this polygon condition, by centering and scaling the projections.

* For $k=4a+3$ randomly permute $(U,U,V,Z)$, with $U$ uniform on $[0,1/2]$ and $V,Z$ uniform on $[1/2,1]$. The largest possible sum along a progression is bounded by $(2a+1)U+(a+1)(V+Z)$ because one occurrence of the smallest class is omitted from $a+1$ full cycles. Couple this expression to its mean $2a+7/4$. The length ratios are $2a+1,a+1,a+1$.
* For $k=4a+1$, $a\ge1$, randomly permute $(U,V,Z,T)$ with the first three uniform on $[0,3/4]$ and the last uniform on $[3/4,1]$. The largest possible sum is bounded by $a(U+V+Z)+(a+1)T$. Couple it to its mean $2a+7/8$. The length ratios are $3a,3a,3a,a+1$.

Both lists satisfy the polygon condition, and the independent uniform permutations give the required uniform marginal at each residue. This proves the estimate. In particular a large joining loss forces a large fractional physical packing by duality. No estimate making either bill small on the exceptional lengths has been proved.

[Check](../erdos142-binary-join/physical_round.py) · [Output](../erdos142-binary-join/physical_round.log) verifies the physical-site rule on 8,444 triples, uniqueness on 6,494 separated labels and the length and mean calculations for odd lengths through 499. The coupling argument is analytic.
