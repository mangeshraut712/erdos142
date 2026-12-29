### Joint insertions and a distance bound for column repairs at every fixed length

Fix $k\ge3$ and $0<\alpha\le1$. There are constants $c_k>0$ and an integer $m=m(k,\alpha)$ such that the following holds for large $n$. One can choose $H(n)\le v<w\le H(n)^2$ with
$$
 w/v=\exp(c_k\sqrt{\log\log n}),\qquad C_w(n)\le2C_v(n).
$$
For every price-$v$ maximizer $A$, writing $g=|A|$, the following statements hold for every $U\subseteq A$ with $|U|\ge\alpha g$.

* At least $\Omega_{k,\alpha}(n)$ sites outside $A$ each belong to $\lfloor\sqrt{vw}\rfloor$ length-$k$ progressions with both endpoints in $U$, disjoint except at that site. The site is interior. The remaining interior positions may require up to $k-3$ additional insertions per progression.
* For all but $o(1)$ of the moduli $q\in[n/(2m),n/m]$, discard the sites of $U$ sharing a residue with another point of $A$, obtaining $U'$. Choose independently and uniformly one representative in $[0,n)$ of each residue in $U'$. With probability $1-\exp(-\Omega_{k,\alpha}(g))$, reaching any set of maximum internal progression degree at most $v$ requires removing or replacing $\Omega_{k,\alpha}(g)$ of those choices, even allowing arbitrary additions. The good moduli are independent of $U$, while the probability statement is for each fixed $U,q$.

**Prices and residues.** The earlier price selection works for every fixed $k$. In the prime-power comparison take $a=\lfloor n/(\log n)^{8k+4}\rfloor$, which gives $C_z(n)\le(1+o(1))nr_k(a)/a$ for $H(n)\le z\le H(n)^2$. The separated product with high digits triple-free bounds the log ratio to $r_k(n)$ by $O_k(\sqrt{\log\log n})$, as in the triple proof below. Averaging log steps gives the stated prices. The degree bound from deleting one site gives $g\le k C_v(n)/(k-1)=o(n)$ by the same comparison and Szemerédi's theorem. This needs no quantitative density hypothesis.

Choose $m$ fixed so $R=r_3(\lfloor m/2\rfloor)\ge 128k/\alpha$. The collision count below is $O(mg^2)$ over the moduli, so except for a vanishing fraction, at most $\alpha g/8$ sites of $A$ are lost. Write $x=qz_x+y_x$ with $0\le y_x<q$. We have $C_w(q)\le 2g/R$ by copying a winner at spacings $2q$ with high digits triple-free.

**Many disjoint completions at a single site.** Put $T=\lfloor\sqrt{vw}\rfloor$. Call a member of $U'$ bad if none of the other sites in its residue class has the first stated property with endpoints in $U'$. Partition the bad sites by $z_x\bmod(k-1)$ and project each class to its residues. Every increasing residue progression $y_0,\ldots,y_{k-1}$ lifts by using the original endpoints and interpolating the quotient digits linearly. This gives integer digits by the partition. The physical progression is nonconstant, possibly decreasing, and inside the interval. Distinct slots have distinct residues.

If no interior entry moves, the progression is in $A$, costing at most $vg/k$ such rows in total. Otherwise charge the row to one moved slot $i$ and its new site $b$. This site is outside $A$ by injectivity at the original site. At any fixed $b,i$ fewer than $T$ rows can be chosen disjoint off $b$ by badness. A maximal such collection hits every row off $b$ in at most $(k-1)T$ points. For each other point there are at most $k-1$ choices of its slot, and then the two physical values specify the whole ordered progression. Its residues recover the original sources uniquely. Thus at most $(k-1)^2T$ rows are charged per $b,i$. Each root has at most $2m+1$ representatives, so the total projected edge count is $O_{k,m}((v+T)g)=o(wg)$. Summing the projected scores bounds the bad count by $2(k-1)g/R+o(g)$. At least $\alpha g/2$ roots succeed for every good modulus. Some root therefore succeeds at $\Omega_{k,\alpha}(n)$ moduli. Each target can recur at most $2m$ times for that root by counting nonzero quotients of its difference from the root, proving the first assertion.

**A bounded-degree test for repairs.** On the projections of all of $U'$ in the same partition, take maximal families of residue progressions of maximum degree $K=\lfloor w/2\rfloor$, forbidding rows whose original sites already form a progression in residue order. On the union of unsaturated vertices the cell progression count is at most $K g/k+vg/k$ by maximality. More precisely, for $u$ unsaturated vertices the bound is $Ku/k+vg/k$. Evaluating the score as before gives
$$
 (1-K/(kw))u\le2(k-1)g/R+vg/(kw).
$$
Hence at least $\alpha g/2$ vertices are saturated and at least $\alpha gK/(2k)$ rows selected. Fix their interpolated physical progressions before choosing representatives. These progressions are distinct, since their residues determine the increasing residue row up to reversal.

Let $Z$ count selected progressions realized by the random choices. Its expectation is at least $a gK$ with $a=\alpha/(2k(2m+1)^k)$. Changing one choice affects at most $K$ rows, so the bounded differences inequality gives
$$
 \Pr(Z<agK/2)\le\exp(-a^2g/2).
$$
Removing or replacing $d$ choices kills at most $dK$ of these progressions. The surviving unchanged sites in any final set of maximum degree $v$ span at most $vg/k$ progressions, even if other sites are added. Since $v/K\to0$, we need $d\ge ag/4$ eventually.

**Limit.** The random choices range over a fixed number of alternatives per column. A highly coordinated assignment can be exceptional, as the original source itself demonstrates. The bound does not preclude a free assignment or prove A1. For $k>3$ the first statement is about joint insertions, not the cost of inserting a single hole.

The [finite check](../erdos142-binary-join/column_repairs.py) verifies both directions of interpolation and exact mean counts in small representative boxes for $3\le k\le7$. See [output](../erdos142-binary-join/column_repairs.log). The general concentration and score estimates are analytic.
