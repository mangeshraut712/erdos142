### BU. Replacing one row and keeping the other flexible

BS identifies a difficulty with taking two copies of a shorter priced optimizer. Its deficit after omissions can approach half the full rank gap, so using it twice spends almost the whole gap. We can instead use a genuine free maximum in one row. This preserves about half the gap for repairs in the near-equality case. The result is a one-height test against the rank gap, distinct from an estimate of $U_s$ on two identical copies.

#### BU.1 · Exact splitting and the available margin

Set $n=\lceil N/2\rceil$, $g=r_k(n)$, $r=r_k(N)$ and $G=2g-r$. Let $Y\subseteq[N]$ have $p$ pairwise disjoint ordinary progressions and no others. Write $d=r-|Y|+p$. Split it into its parity rows $Y_0,Y_1$ in source coordinates, padding the shorter interval with an empty site if necessary. Let $p_i$ count the progressions inside row $i$, $d_i=g-|Y_i|+p_i$, and $c$ count odd-step progressions of $Y$. Then
$$
 d_0+d_1=G+d-c,\qquad
 G-\min(d_0,d_1)\ge(G-d+c)/2.                                  \tag{337}
$$
Indeed $p_0+p_1=p-c$, and one omission per internal edge leaves a free row. The same accounting applies to the consecutive halves with their own crossing count.

Choose either row $V=Y_i$ to keep, with deficit $d_i$. Use an arbitrary free maximum $A\subseteq[n]$ in the other row. The two copies can be placed as $2V,2A+h$ or $2A,2V+h$ at positive odd $h$, with clipping to $[N]$. The row identities need agree with the old parity positions only when we explicitly use the old crossings below. Let $b_h$ count all clipped target sites before omissions. Choose one site to omit per ordinary edge of $V$. If $u$ further deletions in the two rows suffice to hit all surviving mixed progressions, then
$$
                        G\le d_i+b_h+u.                         \tag{338}
$$
This follows by counting the free remainder, even if some deletions overlap clipping. In particular the better row in (337) gives a sufficient contradiction test $b_h+u<(G-d+c)/2$.

In the near-equality case of BS take the parent optimizer at the parameter $z$ of (324). Then **both** rows satisfy
$$
 p_i=(1-o(1))g/(k-1),\qquad d_i=G/2+o(G).                      \tag{339}
$$
Indeed $p_i\le g/(k-1)$ and their sum is $p-c=(2-o(1))g/(k-1)$ by (322), $c=o(G)$ and $r\sim2g$. The restriction score $g-d_i+zp_i$ differs from $F_n(z)=g+o(G)$ by at most $S(z)=o(G)$. Now $zp_i\sim G/2$. Thus either row has many independent omissions and, after replacing the other row, a remaining margin $G/2+o(G)$. At height one with $A$ in the even positions and $Y_1$ in the odd positions there is no clipping. This avoids the requirement in (320) that two copies of a deficient source fit simultaneously.

#### BU.2 · A matching formula with one free row fixed

Keep $A$ intact after clipping. Write $\mathcal L$ for the $p_i$ disjoint ordinary edges of $V$ before clipping. For each actual clipped mixed progression record just its sites in $V$, in source coordinates. Let $\mathcal R$ be this family of nonempty sets. Define $u_h$ to be the smallest number of further deletions in $V$ after one omission per label in $\mathcal L$ has been chosen optimally. Then
$$
 u_h=\min_{T\text{ hits }\mathcal R}
       \left(|T|-\#\{E\in\mathcal L:E\cap T\ne\varnothing\}\right).
                                                                    \tag{340}
$$
For a cover $T$, use one of its sites as the free omission at each touched label, completing the untouched labels arbitrarily. Conversely take all the omissions together with all paid sites as $T$. Disjointness makes the accounting exact.

For each choice $O$ of one omitted site per label, discard rows meeting $O$. Let $P_O$ be the set of sites appearing in surviving singleton rows. Discard rows hit by $P_O$ as well. From each remaining row choose one opposite-parity pair of **source** sites. Let $B_{O,\pi}$ be the resulting bipartite graph for the choices $\pi$, with duplicate edges merged. Then
$$
                 u_h=\min_{O,\pi}\bigl(|P_O|+\nu(B_{O,\pi})\bigr). \tag{341}
$$
Indeed in a mixed target progression the step is odd. Consecutive appearances of the flexible row are two target steps apart, hence one odd step apart in source coordinates. Every row with at least two sites therefore has both parities, and each individual site can be paired with an opposite-parity site of that row. Singleton rows occur only for triples. After the mandatory payments the projection argument of (253) applies, by choosing pairs that include a member of a minimum cover and using equality of bipartite matching and cover sizes. For triples the remaining pairs are forced.

For example take $N=6$, $k=3$, $V=\{0,1,2\}$ in even positions and $A=\{0,1\}$ in odd positions at $h=1$. The rows are $\{0,1\},\{1\},\{1,2\}$. Omitting the middle site costs zero further payments. Omitting either endpoint costs one. This illustrates optimization of the omission, without claiming a strict contradiction.

#### BU.3 · Testing only the new sites

Here use $V=Y_1$ and place $A$ in the even row at height one. Put $X=A\setminus Y_0$ and $s=|X|-d_0$. Since $A\cap Y_0$ is free, $|A\cap Y_0|\le |Y_0|-p_0$ and $s\ge0$. Pay one odd-row site of each of the $c$ original crossing edges, leaving $V'$. Every crossing edge contains an odd site, and disjointness ensures that this removes exactly $c$ sites and no site on an internal label. The rows $V'$ and $A\cap Y_0$ have no mixed edge between them. All subsequent mixed edges must use a new even-row site.

Choose one omission in each odd-row label. For each $x\in X$ call it available if no surviving mixed edge uses exactly the new site $x$ among $X$. Form a graph on the available sites. For each surviving mixed edge using two or more new sites, all available, select any pair of its new sites as an edge. Every independent set $I$ in this graph can be retained together with $A\cap Y_0$ and the remaining odd sites. Therefore
$$
             |I|\le s+d .                                      \tag{342}
$$
Indeed the free size is $2g-|X|+|I|-d_1-c=r+|I|-s-d$ by (337). The crossing payment cancels from this expression. Charging all old crossings may overpay if some already disappeared in replacing the even row.

This gives a test with explicitly shared omission probabilities. Choose any distribution on omission choices and any rule for the pairs, including deterministic ones. Let $a_x$ be the probability of availability and $b_{xy}$ the probability that $xy$ is a graph edge, including availability of both ends. Then
$$
 \boxed{\displaystyle
 \sum_{x:a_x>0}\frac{a_x^2}{a_x+\sum_{y\ne x} b_{xy}}
 \ \le\ s+d .}                                                 \tag{343}
$$
Given the graph, order its vertices uniformly and retain those preceding all their neighbors. These form an independent set with expected size $\sum_x1/(1+\deg x)$ over available vertices. Conditional Jensen at each available $x$, or Cauchy–Schwarz, gives (343) since the conditional mean degree is $\sum_y b_{xy}/a_x$. The terms require no independence between deletion events.

In particular in BS near equality, if some genuine maximum $A$ has $s=o(G)$, then $|X|\sim G/2$ and $d=o(G)$. For any fixed $\eta>0$ and finite $D$, only $o(G)$ new sites can have $a_x\ge\eta$ and $\sum_y b_{xy}\le D a_x$ simultaneously, since each such site contributes at least $\eta/(1+D)$. Finding a maximum close in this sense with a positive proportion of such sites would exclude that branch. Alternatively, the direct upper test (341) only requires a cost below $G-d_1$, with no assumption on $s$. Neither the requisite maximum and probabilities nor the small matching bound has been proved uniformly. This does not yet settle (259) or A1.
