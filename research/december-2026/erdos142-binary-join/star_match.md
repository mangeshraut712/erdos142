### Arithmetic obstruction to calibrating from low penalties alone

The pooled comparison below has an exact calibration if one knows more of the score curve. It also has a sharp obstruction on fixed free row pairs. This distinction matters when deciding which information about genuine optimizers is needed.

**Calibration.** Use the pooled setup below but allow any nonnegative budget $B$ in place of $cJ(a)$. The infimum of the mean crossing count is
$$
 R(B)=\max_{t\ge a}\frac{\int_a^t J(v)\,dv/v+J(a)-B}{t}.
$$
The same duality proof applies. Equivalently one can minimize $\int_0^1 e(W_u)\,du$ over allowed sets with
$$
 \int_0^1 (2g-|W_u|)\,\frac{du}{u}
 \le B+\int_0^a J(v)\,\frac{dv}{v}-J(a).
$$
Indeed put $W_u=Z_{au}$ and integrate $2g-|Y_p|=J(p)-pJ'(p)$. Thus changing the cutoff only changes the absolute budget in this unrestricted optimization.

For $a\le b\le1$ put $B_b=J(a)+\int_a^b J(v)\,dv/v$. If $G>0$ and $b\ge1/e$, then
$$
 R(B_b)=\frac{G}{e}\exp\left(\frac1G\int_b^1 J(v)\,\frac{dv}{v}\right).
$$
The maximizing endpoint in the dual is $t=\exp(1-G^{-1}\int_b^1 J(v)\,dv/v)\ge1$. In fact the derivative of the quotient has sign given by $J(t)-\int_b^t J(v)\,dv/v$, nonincreasing because $tJ'(t)\le J(t)$, and this expression vanishes at the displayed endpoint. At $b=1$ this recovers $G=eR(B_1)$ exactly but uses the entire curve. At $b=1/2$, $eR(B_b)$ is between $G$ and $2G$. This latter comparison alone cannot improve the elementary $J(b)\le G\le J(b)/b$.

**Fixed free pairs with identical low scores.** Now restrict allowed sets to subsets of a given pair of free parity rows. Replace $2g$ by their combined size and $G$ by their crossing cover number. For every fixed $k\ge3$ and integer $m\ge2$ there are two such pairs in a common interval of length $m^{1+o(1)}$ as $m\to\infty$, with identical row sizes and profiles
$$
 J_{\rm star}(v)=\min(mv,1),\qquad J_{\rm match}(v)=m\min(v,1).
$$
So even their whole profiles through $1/m$ agree, although their cover numbers are one and $m$.

Choose $m$ distinct nonnegative integers $U$ below $P=m^{1+o(1)}$ such that $au+bv=(a+b)w$ in $U$ for $1\le a,b\le k$ forces equality of the three entries. For a direct construction take $d=\lceil\sqrt{\log m}\rceil+3$ digits from $0,\ldots,h-1$ in base $4kh+1$, with $h=\lceil(2dm)^{1/(d-2)}\rceil$. A squared norm class contains at least $h^d/(dh^2+1)\ge m$ vectors. There are no carries in the equations, and a strict convex combination of distinct vectors on that sphere has smaller norm. Take $P=(4kh+1)^d$.

For the first pair take all $j(C+2u)$ with $u\in U$, $0\le j<k$ and odd $C=8kP+1$. Every midpoint equation forces an exact midpoint equation among the layer indices $j$, as the perturbation is smaller than $C$. A triple in a single positive layer is constant by the property of $U$. Thus an increasing $k$-term progression traverses layers zero through $k-1$ in order. Layers zero, one and two force equal parameters in layers one and two, and the entire progression is then determined. These $m$ progressions meet at zero. Add $m-1$ even isolated sites $T+2u$ using all but one member of $U$, where $T$ is even and exceeds $4(\max_j\max_u j(C+2u)+2P)$. No midpoint triple crosses this gap since the gap exceeds either cluster's diameter. Take the smallest such even $T$.

For the second pair use $2ku+j$ with $u\in U$ and $0\le j<k$. Each midpoint equation forces equality of the three high digits since the low second difference has magnitude below $2k$. The progressions are exactly the $m$ disjoint blocks. In both constructions all steps of full progressions are odd and there are $m\lceil k/2\rceil$ even and $m\lfloor k/2\rfloor$ odd sites. The profiles follow by either retaining or hitting the common center or each separate block.

For the earlier budget $cJ(a)$, take $m$ nearest to $1/(ac)$ as $a\to0$. Then $a<1/m$, and the first pair attains a mean-to-loss ratio $m\exp(-acm)\sim1/(eac)$, realizing the large abstract factor arithmetically. Any estimate based only on the shared low profile and row sizes that upper-bounds both fixed-pair losses must overestimate the smaller by at least $m$. Neither pair is asserted to be maximum in its rows. A proof for unrestricted joining can switch pairs and must exploit information beyond this fixed-pair comparison.

[Enumeration](../erdos142-binary-join/star_match.py) · [Output](../erdos142-binary-join/star_match.log) verifies the exact progression lists and parity counts for $m=12$ and $3\le k\le8$ using a smaller digit sphere.

