### Almost all odd heights can be saturated on one near-maximum

For triples, take the same BF.3 prime list as in the one-pivot result below, with $L=\log\log(2n)$, $g=r_3(n)$, $I=\{1,3,\ldots,2m-1\}$ and demand $1\le s=o(g)$. For each fixed $0<\epsilon<1$, all sufficiently large $n$ admit one triple-free $Y\subset[0,n)$ with
$$
 |Y|\ge g-C_\epsilon s-o_\epsilon(g/L)
$$
and at least $(1-\epsilon)m$ indices $a\in I$ with a matching of $3s$ disjoint source triples of absolute defect $aq$ on $Y$. Both combined costs are full on that sublist. In particular by diagonalization one can have $|Y|=(1-o(1))g$ and $(1-o(1))m$ successful heights simultaneously. The loss constant for fixed coverage can be very large.

**Finding a pivot in a dense set.** There is a constant $\rho=\rho(\epsilon)>0$ such that whenever $U\subset I$ has at least $\epsilon m$ members, some $j\in U$ has at least $\rho m$ distinct targets $a=2l-j$ with $j<l<a$ in $U$. To verify this, identify $I$ affinely with $[1,m]$. Choose a fixed $K\ge3$ with $r_3(K)<\epsilon K/4$ by Roth's theorem. For each step $1\le d\le\lfloor\epsilon m/(8K)\rfloor$, among all length-$K$ progressions of step $d$ in $[1,m]$ there are at least $3\epsilon mK/4$ incidences with $U$, as every site outside the two boundary strips of width $Kd$ occurs $K$ times. Hence at least $\epsilon m/2$ progressions contain a triple of $U$. A given triple occurs in at most $K^2$ such progressions over all steps, by fixing the slots of its first two terms. Averaging by the first term proves the claim with $\rho=\epsilon^2/(32K^3)$.

**Choice of thresholds.** Let $r=\lceil 2/\rho\rceil+1$, $u=\rho/1000$, and for $0\le i\le r$ set
$$
 T_i=18\max(s,g/L^2)(4/u)^{r-i}.
$$
Each threshold is $o_\epsilon(g)$. Start with a maximum cleaned for injectivity modulo $q$ and trimmed at both ends by $(r+2)2mq$. This costs $o_\epsilon(g/L)$ by the common carry construction. At stage $i$ call an index good when its current maximum disjoint matching size is at least $T_i$. If fewer than $\epsilon m$ indices have matching size below $T_i/6$, stop. All other indices already have $3s$ witnesses. Otherwise call the indices below $T_i/6$ the set $U$ and choose $j$ and targets as above.

**One improvement.** Delete the vertices of a maximum matching at $j$, fewer than $T_i/2$ vertices. This covers all $jq$ supports. Every old good matching retains at least $T_i/2$ triples. For each target the corresponding $l\in U$ also had a cover of size below $T_i/2$ before deletion. On the remaining set $E$, the absolute defect $2lq$ has cover number at least
$$
 |E|-T_i/2-r_3(n+lq)/2\ge(1/2-o_\epsilon(1))g
$$
by the two-translate argument below, since all previous losses total $o_\epsilon(g)$. Choose a matching of at least $g/13$ triples of one sign for each such input.

Apply the common map $f_j(x)=x+jq(c-\{vx/q+c\})$ with uniform phase $c$ and uniform $v$ modulo the prime $q$ except $j^{-1}$. The image stays free, injective modulo $q$ and within the reserved margins. Ask for carry zero on each old good matching, and carry equal to the sign of the input on each new matching. The latter produces absolute defect $(2l-j)q=aq$. Old matching signs need not agree for zero carry.

For clarity, the common carry tail estimate used here also holds for matching sizes $M\ge g/L^2$ at **fixed** $u$. In the phase interval of length $4u$ specified below the center count has mean $4uM$ and variance at most $4uM+M^2(4u)/q$ before excluding one multiplier. Thus the lower-tail error there is $o_\epsilon(1)$ even at this smaller size. The same bad-increment estimate gives failure probability at most $200u$ for retaining fewer than $uM$ triples. All input sizes meet this condition. Every success reaches $T_{i+1}$ since $uT_i/2\ge T_{i+1}$ and $ug/13\ge T_{i+1}$ eventually.

The old good indices and new targets are disjoint, so there are at most $m$ requests. By expectation one choice loses at most $200um$ of them. Thus the good count at the next threshold grows by at least $\rho m/2$. More than $2/\rho$ moves are impossible. The total loss in moves is at most $\sum_{i<r}T_i/2=O_\epsilon(s+g/L^2)$, proving the size claim.

**Costs and scope.** At each successful height give $3s$ disjoint witnesses weight $1/3$ each. Pair load is at most one across heights by residue injectivity and the three possible roles, and site load at each height is at most one. This certifies the sum of the caps. It also lower-bounds the full-list cost by $(1-\epsilon)ms$. The diagonal assertion follows by taking $\epsilon=1/j$ on successive sufficiently late ranges for which the relative loss is at most $1/j$. This gives no uniform $O(s)$ loss as coverage tends to one. In particular the argument changes the source and does not decide (259) on genuine optimizers.

The [finite check](../erdos142-binary-join/almost_list.py) verifies the pivot count and signed target identities for every subset through $m=14$. It does not test the asymptotic density or probability bounds. See [output](../erdos142-binary-join/almost_list.log).
