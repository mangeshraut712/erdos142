### Two exchanges force a quadratic exponent for triples

This supersedes the near-equality question immediately below. The $3/2$ exponent in DV for a fixed common mask can be raised to $2$, up to subpower factors, when almost the full range of moduli is used. This is a lower bound conditional on the B1 gap.

**Finite lemma.** Let $A\subset[0,n)$ be arbitrary. At each of $J\ge1$ distinct positive heights $h$ let there be a list of $b$ site-disjoint triples with $|x+z-2y|=h$. Let $N_h$ count all distinct unordered three-site supports realizing this absolute defect in $A$. Then
$$
 \boxed{\displaystyle \sum_h(N_h+n)\ \ge\ \frac{J^2b^4}{108n^3}.}
$$
No freeness or modular assumptions are needed. One fixed forbidden set may be subtracted from $A$ before applying the lemma.

Orient every list entry once. Group the $Jb$ entries by $a=2y-z$, which takes at most $3n$ values. Cauchy–Schwarz gives at least $(Jb)^2/(3n)$ ordered coincidences, including self-pairs. Fix a reference list $p$ supplying at least $Jb^2/(3n)$ first entries counted with these multiplicities.

For a reference entry $(x,y,z)$ and any coincident entry $(X,Y,Z)$ at height $h$, record the ordered pair $(X,z)$ and attach $y,h$. The records have **distinct pairs**. Indeed $z$ identifies the reference entry and $h=|X-(2y-z)|$ identifies the second list. In it $X$ identifies the second entry. Write $P$ for the resulting pair set.

For each record replace its pair by any $(u,v)\in P$ with $u+v=X+z$. The ordered output $(u,y,v)$ has absolute defect $h$. All outputs are distinct over the entire experiment. Indeed $y$ recovers the reference entry, hence $z$, and $X=u+v-z$ recovers the record. Thus the output count is the sum of squared sum-multiplicities of $P$, at least
$$
 |P|^2/(2n)\ \ge\ J^2 b^4/(18n^3).
$$
At each height there are at most $6N_h$ outputs on distinct sites and at most $6n$ others by the three possible repeated pairs and two signs. This proves the lemma.

**Applying it before and after separation.** Use DV.2 for triples with a fixed common trimmed source, $b=\lfloor\delta g/4\rfloor$, $m=n^{o(1)}$ tending to infinity and $Q=n^{1-o(1)}$. At each good modulus the B1 lists exist in the common source even if chosen after different preliminary deletions. Fix an odd index $t<2m$ and apply the lemma at $h=tq$ on just the moduli with $N_{tq}\le B$, where
$$
 B=\frac{Qb^4}{1000m^2n^3}=n^{2-o(1)} .
$$
Their number is at most $108n^3(B+n)/b^4=O(Q/m^2)$. Taking the union over indices loses $o(Q)$ moduli. Thus the near-equality hypothesis below is impossible for $J=n^{1-o(1)}$ even at a single fixed index.

For clarity, the same conclusion on support exponents survives **one common choice of representatives per modulus**. Use the good moduli of DV.2, losing only $o(Q)$, with at most $g/L^2$ nonisolated conflict sites and maximum conflict degree $D_0\le R(R+1)n/Q=n^{o(1)}$. A fixed pair has at most six completions at one height, so excluding supports containing a conflict costs $O(gD_0)=o(B)$. Give sites independent uniform priorities and keep those earlier than every neighbor. Each of the $W\ge B/2$ remaining supports survives with probability at least $\eta=[3(1+D_0)]^{-3}$ by placing its sites first in their combined closed neighborhood. Its indicator can interact only with supports containing a site at distance at most two from one of its three sites. There are at most $18g(1+D_0)^2$ such supports since fixing one site leaves at most $6g$ choices. Hence variance is at most $18Wg(1+D_0)^2$. Chebyshev and a union bound over $m$ heights give failure probability $n^{-1+o(1)}$ for keeping at least $\eta B/4$ at every height. Only nonisolated sites can be deleted. Clipping was handled by the common trim.

Even after adaptive payment of $mg$ global pairs and $\lfloor\eta B/(100g)\rfloor$ local sites per height, at least $\eta B/8$ supports remain per height for large $n$, by the same incidence bounds. This does not reach the B1 demand $s$ in general. The result strengthens support counts and does not give the upper bound (259).

[Finite check](../erdos142-binary-join/double_exchange.py) · [Output](../erdos142-binary-join/double_exchange.log) verifies both injections, the two moment bounds and support membership in 322 systems with 210 nonidentity second substitutions.
