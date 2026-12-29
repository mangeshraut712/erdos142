### A block drop forces a spread of independent defect vectors for all k

Fix $k\ge3$, $d=k-2$, and $\alpha>0$. If A1 fails, there are infinitely many $n$ with a row count $D\to\infty$, $B=D^{d+5}\le(\log n)^\alpha$ and a fixed $\eta>0$ such that
$$
 r_k(Dn)\le(1-\eta)Dg,\qquad g=r_k(n),\qquad \gcd(D,k!)=1.
$$
Fix any maximum $A\subset[0,n)$ and any $1\le q\le n/(B\log\log n)$ coprime to $D$, including $q=1$. For each signed vector $t\in[-2B,2B]^d\cap\mathbb Z^d$ let $\tau(t)$ be the minimum site cover of all ordered source tuples in $A$ with consecutive second differences $qt_i$, allowing repeated entries. Call $t$ admissible if
$$
 a\cdot t\ne0\quad\text{for all }0\ne a\in[-D,D]^d\cap\mathbb Z^d .
$$
Even after excluding an arbitrary set $F$ of at most $\eta B^d/(8D)$ vectors,
$$
 \sum_{t\ {\rm admissible},\ t\notin F}\tau(t)
 \ \ge\ \frac{\eta B^d g}{2kD}.
$$
In particular at least $\lfloor\eta B^d/(8D)\rfloor$ admissible vectors each have disjoint source matchings of size at least $\eta g/(2k^2 5^d D)$. These matchings are separate, without a disjointness claim between vectors.

**Row count.** Apply the shortened mesh argument below with $\beta=\alpha/(2d+12)$ to get a power of two $D_0$ and a fixed positive relative loss. Increase $D_0$ to the next integer $D\equiv1\bmod k!$ (allow equality). Subdivision adds at most $k!g$ to the rank, so at least half the relative loss remains eventually. This proves the first assertion.

**Random rows.** Trim $A$ to $Y=A\cap[0,n-qB)$ losing $o(g)$ uniformly as below. Independently take $b_i=i+Dz_i$ with $z_i$ uniform in $[0,B)\cap\mathbb Z$ for each $0\le i<D$. Form the $D$ disjoint rows $Dx+qb_i$ for $x\in Y$. No freeness assumption on the representatives is required. Every physical progression has a label sequence $u_s=u+sv\bmod D$ with $v\ne0$, because a constant row is free. The $k$ labels are distinct since every positive slot distance is a unit modulo $D$.

For each of the $D(D-1)$ sequences set $t_s=-\nabla^2 b_{u_s}/D$, using differences along the sequence. Every vector has probability at most $B^{-d}$: after the first two variables are fixed, the recursion specifies each remaining variable uniquely. For each nonzero integer $a$ the probability of $a\cdot t=0$ is at most $1/B$ by conditioning on all variables except the variable two slots beyond the last nonzero coefficient. Therefore the expected number of sequences with inadmissible vector is at most $D^2(2D+1)^d/B=o(1)$. The expected number with vector in $F$ is at most $\eta D/8$.

**Paying for excluded sequences.** For each inadmissible or excluded sequence remove its entire first row at cost at most $g$. For each other sequence remove copies of a minimum cover of its source tuples in all $k$ indicated rows. The physical union remaining is free since physical second differences vanish precisely when the source differences satisfy the prescribed equations. Comparing expected cost with the necessary $D(|Y|-(1-\eta)g)$ gives
$$
 (\eta-o(1))Dg\le (\eta D/8+o(1))g+
 \frac{kD^2}{B^d}\sum_{t\ {\rm admissible},\ t\notin F}\tau(t).
$$
This implies the displayed estimate. Take $F$ to contain the largest admissible costs up to the stated limit. There are at most $(5B)^d$ terms left, so their maximum is at least $\eta g/(2k5^d D)$. Every removed top term is at least as large. The union of a maximal disjoint matching covers its family, giving the claim.

The averaging works even if $F$ is chosen after seeing the optimizer and modulus. For $k\ge4$ admissibility excludes alternating, constant and all other short linear relations between coordinates. For triples it excludes only zero, so the separate ratio test below still matters. The estimate does not preclude large costs on a genuine optimizer and does not prove A1.

[Finite check](../erdos142-binary-join/vector_drop.py) · [Output](../erdos142-binary-join/vector_drop.log) verify the vector multiplicity bound on 61,304 assignments at small alphabet sizes.
