### Exact deletion cost and an unbounded gap for the crossing graph

For a free $Y\subset[0,H)$ let $\tau$ be the unrestricted physical deletion cost on $Y\cup(Y+H)$. Assign to each physical progression any one pair consisting of one of its sites on each side of the cut. Let $G_f$ be the bipartite graph of assigned pairs, ignoring multiplicity. Then
$$
 \tau=\min_f \nu(G_f).
$$
Indeed a vertex cover of any assigned graph destroys every progression. Conversely take a minimum physical deletion set. For each progression use a deleted site and any site on the opposite side. The deletion set covers the resulting graph, so bipartite matching duality gives equality. In particular the lower bound from the dyadic gap applies to **every** assignment, including assignments chosen separately at each height.

One can optimize over subsets of just the left side. For $S\subseteq Y$ retained on the left let $\mathcal R(S)$ consist of the right portions of progressions whose left portions lie in $S$. Write $\tau_R$ for the transversal number of those right portions. Then
$$
 \tau=\min_{S\subseteq Y}(|Y|-|S|+\tau_R(\mathcal R(S))).
$$
This follows by fixing the surviving left sites. For triples first pay every singleton right portion, then solve vertex cover on the remaining right pairs disjoint from those payments. For general $k$ this is a smaller-edge-size transversal problem.

**A large gap even for sets of size comparable to rank.** Let $M\ge1$, $n=130M+1$, and take a triple-free $T\subset[0,M)$ of size $r_3(M)$. Use
$$
 Y=\{0\}\cup\{X_t=80M+1+t:t\in T\}
       \cup\{Z_t=30M+1+2t:t\in T\}.
$$
Thus $|Y|\ge 2r_3(n)/131$ by subdivision. For every $|H-n|\le2M$ this lies in $[0,H)$. It is triple-free and **every** physical triple in the two copies uses a copy of zero.

To check this, write each site as $10M c+e$ with $c\in\{0,3,8\}$ and $0\le e\le2M$. A source second difference in $\{0,\pm H\}$ requires the corresponding label difference to be $0$ or $\pm13$, since the error including the height shift is at most $6M+1<10M$. The zero case requires all labels equal, where freeness follows from $T$. The only nonzero cases are $(0,8,3)$ and its reversal, both of difference $-13$. In a physical triple the source difference is $0$ or $\pm H$ because the row indicator changes exactly once for a crossing. The nonzero case therefore requires $2X_t-Z_u=H$, or $H=n+2(t-u)$. The physical triples are precisely
$$
 (0,X_t,H+Z_u),\qquad (Z_u,X_t,H).
$$
For $H=n+2d$ let $N_d=|T\cap(T+d)|$. The crossing graph has matching number exactly $N_d$: all edges start at the corresponding $X_t$ and the edges to $H+Z_u$ form a matching. Yet $\tau=\min(2,N_d)$, since both zero copies suffice, the involved centers suffice, and for two distinct centers one can take the first displayed triple at one and the second at the other disjointly.

At $H=n$ the gap ratio is $|T|/2$ for $|T|\ge2$. Summed over the stated height interval the matching numbers total $|T|^2$ whereas total deletion cost is at most $2(2M-1)$. Even this aggregate ratio diverges by the usual digit lower bound. On the narrower interval $|H-n|\le w$ for $4\le w\le M$, partition $[0,M)$ into blocks of length $\lfloor w/2\rfloor$. Ordered pairs within blocks give a matching sum at least $|T|^2/\lceil M/\lfloor w/2\rfloor\rceil$ by Cauchy–Schwarz. The total cost is at most $2(2w+1)$, so the disparity persists on the previous logarithmically narrowed scale.

These sets are not claimed to be maxima. They rule out a uniform constant-factor comparison from freeness and constant-factor size alone. The remaining question is whether an assignment exploiting interior sites can save enough on a genuine optimizer.

[Exhaustive check](../erdos142-binary-join/interior_cover.py) · [Results](../erdos142-binary-join/interior_cover.log) compare the triples and physical costs for all free T through M=7 across 3,726 set and height cases.
