### A direct upper test for joining via crossing progressions only

Fix $N=2n$, $g=r_k(n)$, $r=r_k(N)$ and $G=2g-r$. Partition into the two halves or the two parity rows. Allow sets free within each row. One may also require both conditions simultaneously **only if** the largest allowed size is still $2g$. For the individual partitions this size follows by taking independent row maxima. All globally free sets are allowed. Write $e(Y)$ for the number of progressions in an allowed set, necessarily crossing. At $0<p<1$ take any maximizing set
$$
 Y_p\in\arg\max_Y (|Y|-p e(Y)),\qquad P_p=p e(Y_p).
$$
Use measurable tie rules. For fixed $c>0$ replace $Y_p$ by any allowed $Z_p$ subject to
$$
 \int_0^1 (|Y_p|-|Z_p|)\,\frac{dp}{p}
 \le c\int_0^1 P_p\,\frac{dp}{p}.
$$
Assume absolute integrability of the size change. Pointwise loss at most $cP_p$ with no size increases is sufficient. The budget can be pooled across prices. Then
$$
 \boxed{\quad G\le e^c\int_0^1 e(Z_p)\,dp.\quad}
$$
The exponential here is the ordinary exponential function. Thus the infimum of the residual integral lies between $\exp(-c)G$ and $G$. This is the bounded-score version of the earlier high-degree deletion comparison, with a finite endpoint at zero penalty. It gives an upper test for the actual rank loss, independent of the global pair cost in (259).

**Proof.** Write $F(x)$ for the winning score at $p=\exp(-x)$. It equals $r$ for $x\le0$ by deleting one point per progression, and tends to $2g$ as $x\to\infty$. Its almost-everywhere derivative is $P_p$ by the finite envelope. Thus $\int_0^1 e(Y_p)\,dp=G$. Testing $Z_p$ at $x-c$ yields
$$
 F(x)-F(x-c)\le |Y_p|-|Z_p|-P_p+\exp(c)p e(Z_p).
$$
Integrating for $x\ge0$ gives $cG$ on the left by telescoping, and at most $(c-1)G+\exp(c)\int_0^1 e(Z_p)\,dp$ on the right. This proves the claim, including the full high-price tail.

**A version without replacement search.** For $c\ge1$ repeatedly delete a site of current degree at least $1/(cp)$ until none remains. At most $cP_p$ sites are used, since the removed edges are disjoint as batches. Let $T_c(p)$ be the minimum residual edge count over all such orders and all tied winners. This finite choice has a measurable rule. Then
$$
 \int_0^1 T_c(p)\,dp\le G\le\exp(c)\int_0^{1/c} T_c(p)\,dp.
$$
Above $1/c$ the deletion removes every edge. Also $T_c(p)\le {2g\choose2}$ by the two endpoints of each progression. Thus $p<1/(g(\log\log N)^2)$ contributes only $O(g/(\log\log N)^2)$ for fixed $c$. On a B1 sequence with $G\gg g/\log\log N$, there must be a price in the remaining interval with $pT_c(p)\gg_c G/\log g$ (with the sequence constant understood). This follows by integrating against $dp/p$. The same necessary condition holds for each partition separately, possibly at different prices.

The missing arithmetic input is an upper estimate $o(g/\log\log N)$ on the residual integral for one partition along selected lengths. The test does not license truncation at inverse polylogarithmic penalty. That would discard much of the interval still requiring control.

[Exact integration check](../erdos142-binary-join/join_integral.py) · [Output](../erdos142-binary-join/join_integral.log) enumerates both partitions for $2\le n\le7$, $3\le k\le5$, and $c=1,2,3$. It uses unrestricted allowed replacements minimizing the edge count under the pointwise size budget. All integration breakpoints and areas use rational arithmetic, with a floating comparison for the exponential factor.

