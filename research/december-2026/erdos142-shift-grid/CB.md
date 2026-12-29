### CB. Many translations at each height

CA used one network per height. We can instead choose a different translation for every test in a rectangular array, with **no shared absolute second difference between tests**. This forces many distinct incidences in one common source. The construction also gives a deterministic replacement for the concentration step in CA.

#### CB.1 · Choosing the offsets

Let $q$ be an odd modulus as in BF, $m,p$ positive integers and $M=mp$. List the odd numbers $1,3,\ldots,2m-1$ each $p$ times, in any order. For an entry $a$ take $h=qa$ and choose $t=qu$ with $u$ even, $2m<u\le 2m+10M$. The sets
$$
                      \{2u,u-a,u+a\}                           \tag{381}
$$
can be made disjoint across all entries. Indeed with $j$ previous entries, equality of even values excludes at most $j$ candidates and equality of odd values at most $4j$. There are $5M$ candidates, so greedy choice works. All three values are positive and distinct.

In CA.2 use the common trimmed set $V$ with distinct residues modulo $q$, cutting off enough that $2(x+\max t)+\max h<N$ for every retained zero-based index $x$. Since $q\mid t$, $V+t$ is disjoint from $V$. In each test use the parity trial of CA.3, including its rule for selecting inactive options. Its calculation only needed $t$ even and $h$ odd. Thus every consecutive triple on a leaving arc has absolute second difference $2t$ for an ordinary progression or $t-h,t+h$ for a mixed one. The latter notation means one of the two values. These are exactly the alternatives in (381) multiplied by $q$.

#### CB.2 · A deterministic packing and a counting test

Write $b=|V|-\lfloor r_k(N)/2\rfloor$ and assume $b>0$. By (378) each test gives $b$ paths disjoint in their network indices. Mark one incident index on a leaving arc per path and choose a consecutive triple containing it, as in CA.3. Its original indices are distinct by the same modular argument. Within each test assign different unordered pairs to paths by the two-offer Hall argument of CA.4.

Across the whole array any given pair can occur in these lists in **at most three tests**. Indeed its two possible adjacent extensions and one midpoint give at most three actual triples up to reversal, by residue injectivity. Each triple determines at most one test by (381). Consequently one can retain
$$
                         \lfloor b/3\rfloor                     \tag{382}
$$
paths in every test with all assigned pairs globally distinct. Make that many copies of each test and match them to its listed pairs. Any collection involving $l$ different tests sees at least $lb/3$ pairs by incidence counting, sufficient for Hall's condition. Within a test the paths remain index-disjoint. There is no assertion of disjointness between different translations at the same height.

Here is a separate upper test that avoids computing any paths. For a positive integer $d$ let $T_d$ consist of the distinct triples of original sites from consecutive positions of active progressions of the relevant test, up to reversal, with absolute second difference $qd$. Only the indices $d$ in (381) are used. Let $P_d$ be the union of their sites. Given any common set $Z\subseteq V$, write $P_d(Z)$ for the union using only triples disjoint from $Z$. Then
$$
           M(b-|Z|)\le \sum_{d\text{ used}} |P_d(Z)|.           \tag{383}
$$
To prove this, repeat the networks on $V\setminus Z$. At least $b-|Z|$ distinct marked indices occur in each test. The active progressions after deletion were also active before deletion, and (381) makes the sum additive across tests. This argument recomputes the paths, since deleting an unmarked site can invalidate a supplying progression. One may enlarge $P_d(Z)$ to the union of all triples of the specified defect in $V\setminus Z$. In particular at $Z=\varnothing$ the actual array requires at least $Mb/3$ distinct triples, since each accounts for at most three sites and occurs at just one test.

#### CB.3 · How large can the array be?

Write $\rho=g/n$, $L=\log\log N$ and keep the B1 gap and BF density hypotheses. Take $m$ as in BF.3. For any fixed $0<\eta<1/2$ use
$$
 p=\left\lfloor\rho^{-1/2+\eta}/m\right\rfloor,\qquad
 Q=\left\lfloor n/(60M L^{1+\zeta})\right\rfloor.               \tag{384}
$$
The applicable density estimate implies $m=\rho^{-o(1)}$, so $p\to\infty$ and $M\sim\rho^{-1/2+\eta}$. Also $\rho\ge1/n$ gives $Q\to\infty$. Use (265) even just at $R=1$. The mean deleted fraction is
$$
           O_k(\rho M^2 L^{2+2\zeta})
             =O_k(\rho^{2\eta}L^{2+2\zeta})=o(\delta).
$$
Choose a good $q\in[Q,2Q)$ as there. The maximum translation plus half the maximum height is at most $13Mq$, so the common suffix costs $o(\delta g)$ by AZ.4. This choice changes the modulus scale compared with BF.3. It gives $b\ge(1-o(1))\delta g$ and thus (382) exceeds the original demand at every test. In particular (383) requires total site incidence at least $(1-o(1))\delta g\rho^{-1/2+\eta}$ before further deletions.

The arrays use separate switches. They cannot be substituted for a single genuine maximum in (259). Even the bound $|P_d|\le g$ summed over the $3M$ defects is too large to contradict (383). An arithmetic upper estimate saving this factor remains missing.
