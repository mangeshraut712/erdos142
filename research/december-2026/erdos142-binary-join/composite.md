### Every prime direction of one composite expansion, for all fixed k

This necessary condition for A1 failure uses the [Leng–Sah–Sawhney bound](https://arxiv.org/abs/2402.17995) in place of AG.2. Use the two-sided rank maximum below with $b=1$, $L=\log\log n$, $g=r_k(n)$ and exponent $1-\sigma$, so $\sigma\asymp1/L$. For $k\ge3$ take $c>0$ small enough that $g/n\ll\exp(-L^c)$, using the published result at $\max(5,k)$ and monotonicity in progression length. Fix $0<\beta<\min(c,1)$ and put
$$
 P=\prod_{p\le L^\beta,\ p\ {\rm prime}}p,\qquad T=P^{22}.
$$
Then $\log P\asymp L^\beta$ by the elementary prime weight estimates below, and $P\le V$ eventually.

For every maximum $A$ at $n$ there are a common subset $Y$ losing $o(g/L)$ sites and $\gg T/\log T$ heights $h$ such that the following holds. In the lift $\{Px+h b_i:x\in Y,0\le i<P\}\subset[0,Pn)$, for **each** $p\mid P$ prime and **each** residue modulo $P/p$, select
$$
 \gg pg\,\sigma\log p
$$
physical $k$-progressions in that residue, disjoint in physical sites within this group. Every word has distinct sources. No source pair is reused across any groups or heights. This yields $\gg Pg\,\sigma\log P$ progressions per height. Physical disjointness across different prime directions is not asserted.

**Encoding.** Set $B=4P^4$ and $b_i=i+3P\sum_{r=1}^4 i^r B^{r-1}$. For three consecutive labels $x,y,z$ of a nonconstant modular progression modulo $P$, the integer $l=(b_x-2b_y+b_z)/P$ has $0<|l|<P^{20}$ for large $P$. Indeed reduction modulo three recovers the carry in $\{-1,0,1\}$. After removing it and dividing by three, balanced base-$B$ digits recover the four differences $x^r-2y^r+z^r$, each of magnitude strictly below $B/2$. If a second triple has the same data, the multisets $\{x,z,y',y'\}$ and $\{x',z',y,y\}$ have equal first four power sums, hence coincide by Newton's identities. Since $y$ differs from both neighbors, necessarily $y'=y$, and the endpoint pairs agree up to order. Comparison with a constant triple also excludes zero. The size bound follows from the displayed polynomial. The argument allows $x=z$.

**Common deletion.** Take $Q=\lfloor n/(T P^{22}L^4)\rfloor$ and choose $q_0\in[Q,2Q)$ congruent to one modulo $P(k-1)!$. There are $\gg_k Q/P$ candidates. A given nonzero source difference is divisible by at most $n/Q$ candidates by counting quotients. Hence deleting the sites in collisions modulo a suitable $q_0$ costs $O_k(Pg^2n/Q^2)=o(g/L)$ by $\beta<c$. Trim the last $\lceil n/L^4\rceil$ positions at cost $o(g/L)$ by the rank bound. Use $h=q_0t$ for every prime $T/16<t\le T$. The lifts fit since $\max b_i<P^{21}$ eventually, and labels are recovered modulo $P$ by coprimality.

**Forcing each group.** A residue modulo $P/p$ contains exactly $p$ labels and $p|Y|$ physical sites. Its ambient row has length exactly $pn$. Its free rank is at most $gp^{1-\sigma}$. The difference is $\gg pg\,\sigma\log p$ uniformly, since $\sigma\log P=o(1)$. A maximal disjoint family of progressions has at least this order by deleting its sites. A physical progression cannot occur in two groups: two different prime directions force its step divisible by $P$, which would make all labels equal and yield a forbidden progression in $Y$.

**Simultaneous pair restriction.** Source second differences are $-hl$. Modulo $q_0$ the sources are an arithmetic progression of nonzero step by injectivity and $l\ne0$. Its sites are distinct since all index distances are units. Given a pair of sources in assigned slots, interpolation and injectivity recover the entire ordered source word. The first absolute second difference divided by $q_0$ recovers $t$ as its unique prime factor above $P^{20}$. Thus $h$ and the signed $l$ are known. Label recovery gives at most two oriented label sequences. Hence each unordered pair belongs to at most $2k(k-1)$ physical progressions overall. As in the next section, retain local minima of independent priorities in the graph of shared pairs. The degree is bounded in terms of $k$ and the survivor variance per group is at most a constant times its size. There are only $n^{o(1)}$ groups and each has $n^{1-o(1)}$ words, so a constant fraction survives simultaneously in each group.

[Encoding check](../erdos142-binary-join/composite.py) · [Output](../erdos142-binary-join/composite.log) tests every nonconstant modular label triple at five composite moduli. The smaller expansion scale removes the additional density hypothesis in the next result, at the cost of a smaller volume guarantee. It still does not force an upper bound at a single odd defect.
