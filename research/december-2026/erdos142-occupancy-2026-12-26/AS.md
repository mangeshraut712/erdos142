### AS. When row reoptimization removes a prime entirely

The comparison below uses actual occupied pairs. It proves **nonqualification** in a range and tests the approach for every real price in the finite tables. In particular a large internal edge count on the parent by itself does not yield a qualifying prime.

#### AS.1 · A finite criterion for every price

Write $G_q^*(j)$ for the minimum mean number of internal edges among distributions on subsets of mean size $j$. It is the lower convex envelope of the internal cost table $h_j$ of AM. Equivalently, mix the two bracketing vertices of its lower hull. The graph lies below the table by using individual sets, and no distribution can give a point below the hull since expectations are convex combinations. Let $(m_i,e_i)$ run through the vertices of the ordinary lower hull from the free maximum up to $N$.

For any $t\ge1$,
$$
   C_v(N)\le J_q(v/t)\ \text{for every }v>0
       \quad\Longleftrightarrow\quad
   tG_q^*(m_i)\le e_i\ \text{for every }i .                      \tag{201}
$$
For sufficiency use the distribution attaining the row minimum to match the score of each full line in expectation. For necessity, a strict reverse inequality at $m_i$ gives $G_q^*(m_i)>0$. At this point take a positive supporting slope $w$ of the row hull, possible also at the right endpoint. Then $J_q(w)=m_i-G_q^*(m_i)/w$, and the full line at $v=tw$ beats this value. The free vertex always passes by restriction. At integer $m_i$ the lower hull can genuinely require mixing, so replacing it by the raw table needs justification.

If (201) holds at $t=q$, no factor $t\le q$ can qualify the modulus, by monotonicity in row price. The property for composite moduli follows recursively from the prime versions at the parent and the appropriate shorter lengths by subdividing complete rows again.

**Example.** For triples in $[8]$, $B=\{0,1,3,4,6,7\}$ has two edges, both internal modulo three. It is optimal at price 2, as is seen by enumerating the 256 masks. The ordinary hull vertices from rank up are $(4,0),(6,2),(7,6),(8,12)$. The internal hull from rank up is the line from $(6,0)$ to $(8,2)$. Charging the original set gives $3\cdot 2=6>2$, yet the optimized row cost at size six is zero. The modulus never qualifies at $t\le3$.

#### AS.2 · All triples with at most seven sites per row

**Theorem.** For $k=3$, $2\le q\le N\le7q$ and all $v>0$ one has $C_v(N)\le J_q(v/q)$. We prove the stronger integer comparison
$$
                 e_3(B)\ge q h_m,\qquad m=|B|,                  \tag{202}
$$
where $h_m$ is the minimum internal count at size $m$.

**Two bounds from the same endpoints.** Write $b=N-m$ for the number of holes. Among pairs of selected sites of equal parity, at most $\lfloor m/2\rfloor$ can have any given missing midpoint since the pairs at that midpoint are disjoint. Balancing the two parity sizes minimizes their total number of pairs. Hence
$$
             e_3(B)\ge \lfloor m/2\rfloor(\lceil m/2\rceil-1-b).
                                                                  \tag{203}
$$
For a parity class of size $a$, order the sites and consider its triangular array of pairs $i<j$. Take the first row followed by the last column, counting their common entry once. Repeat with both outer sites removed. The $l$-th path has $2a-4l+1$ entries when positive and strictly increasing midpoints. At most $b$ are missing. If the two class sizes are $a,a'$ this proves
$$
 e_3(B)\ge\sum_{u\in\{a,a'\}\ {\rm with\ multiplicity}}\,
           \sum_{l\ge1}(2u-4l+1-b)_+
       \ge\frac{(2m-N-1)^2}{4}-1 \quad(2m\ge N+1).                \tag{204}
$$
For the last inequality keep the first $j$ terms in each class without taking positive parts to get $2j(2m-N-1-2j)$. Round $(2m-N-1)/4$ to the nearest integer. The expression loses at most one. The first sum is minimized by the balanced parity split by convexity.

**Row costs.** For lengths 2 through 7 the following table gives the free rank and successive cost increments above it. They follow by checking at most 128 subsets, also reproducible by the exact count in the companion check.

| Length | Rank | Increments |
|---|---|---|
| 2 | 2 | none |
| 3 | 2 | 1 |
| 4 | 3 | 2 |
| 5 | 4 | 4 |
| 6 | 4 | 2, 4 |
| 7 | 4 | 1, 3, 5 |

All increments on each row are nondecreasing. To minimize the sum, first fill to the row ranks and then take the smallest available increments, in increasing order. Below the summed rank there is nothing to prove. We now assume $d=m-R_q>0$.

* If $N\le2q$ all rows are free. For $2q<N\le3q$, $m=2q+d$, $b\le q-d$ and $h_m=d$. The two factors in (203) are at least $q$ and $d$.
* If $N=3q+r$, $1\le r\le q$, then $m=2q+r+d$, $b=q-d$ and $h_m=d+(r+d-q)_+$. The second factor of (203) is $d+\lceil(r+d)/2\rceil-1$, at least $h_m$ when $r+d\le2q-1$. The first factor is at least $q$. At $r+d=2q$ the set is full, with $2q(2q-1)\ge2q^2$ edges.
* If $N=4q+r$, $1\le r\le q$, then $m=3q+r+d$, $b=q-d$, $1\le d\le q$, and $h_m=2d+2(r+d-q)_+$. For $r+d\le q$ the second factor of (203) is $d+\lceil(q+r+d)/2\rceil-1\ge2d$ since $q+r>d$. Otherwise the first factor is at least $2q$ and the second at least $d+q$.
* If $N=5q+r$, $1\le r\le q$, then $m=4q+d$, $b=q+r-d$ and $h_m=2d+2(d-r)_+$. For $d\le2q-1$ the second factor is $d+q-r+\lceil d/2\rceil-1\ge d+(d-r)_+$ since $r\le q$ and $\lfloor d/2\rfloor\le q-1$. The first factor is at least $2q$. At $d=2q$ the full set has $3q(3q-1)\ge6q^2$ edges.

Finally let $N=6q+r$, $1\le r\le q$. Here $m=4q+d$, $S=2m-N=2q-r+2d$ and
$$
       h_m=d+(d-r)_++(d-q)_++(d-q-r)_++(d-2q)_+ .
$$
For $q=2$, subtracting $qh_m$ from the balanced path sum in (204) gives, in order of increasing positive $d$, the lists $(2,2,4,4,6)$ at $r=1$ and $(0,2,2,4,4,6)$ at $r=2$. For $q\ge3$ compare $(S-1)^2/4-1$ with $qh_m$.

| Range | Comparison |
|---|---|
| $d\le r$ | $S\ge q+2d$ and $h_m=d$. The difference is at least $(q-1)^2/4-1+d(d-1)\ge0$. |
| $r<d\le q$ | $S-1\ge2q+d$ and $h_m\le2d$. The difference is at least $(q-d/2)^2-1\ge0$. |
| $q<d\le q+r$ | $S\ge q+2d$ and $h_m=3d-r-q\le2d$. The difference is at least $(d-(q+1)/2)^2-q-1\ge0$. |
| $q+r<d\le2q$ | $h_m=2S-6q$. Completing the square gives a difference at least $2q^2-2q-1$. |
| $2q<d\le2q+r$ | $h_m=2S-8q+d\le2S-5q$. The difference is at least $q^2-2q-1$. |

This proves (202). These are large moduli. The argument supplies no such result for arbitrary polylogarithmic moduli, the scale relevant to B1.

#### AS.3 · What changes under full reoptimization in the finite tables

At $t=q$ all 83,075 comparisons on positive-cost hull vertices passed (201) on the [recorded tables](../erdos142-occupancy-2026-12-26/scaling.log). For 969 of those same comparisons, charging the actual internal edges of the stored parent optimizer would instead give $q e_q>e$. For instance at $k=3$, $N=48$, $q=15$, the stored 17-site witness has one edge, which is internal. Optimizing the rows at the same size has zero cost. The conclusion for the listed tables holds at every real price by (201). Beyond the small exhaustive cases it depends on the correctness of the minima tables. It gives no general $t=q$ theorem.
