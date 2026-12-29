### Opposite defects and large degrees within a subpower of log of the maximum

Fix $P>0$. For all large $N$ there is a triple-free $A\subset[0,N)$ with
$$
 |A|\ge r_3(N)\exp(-O_P(\sqrt{\log\log N})).
$$
For some $h=\exp(\Theta_P(\sqrt{\log\log N}))$ every site participates in at least $h/10$ signed defects among $\pm1,\pm3,\ldots,\pm(2h-1)$. At each retained site-defect incidence there are at least $(\log N)^P$ triples, all within the retained families. At least a quarter of the sites are centers for both signs of at least $h/2$ magnitudes. A triple with center $b$ has defect $a+c-2b$.

**Directions.** Put $l=\lceil\sqrt{(P+2)\log\log N}\rceil$, $H=\lceil e^l\rceil$, $h=2^l$. Among $[1,H]^l$ choose a common squared norm $R$ with multiplicity $K\ge H^l/(lH^2)$. Append $3(l+1)$ coordinates. Every integer from zero to $2h$ is a sum of squares in those slots by writing in base four and using three copies of $2^i$ at position $i$. Fix one encoding per integer. For $u=1,\ldots,2h$ this gives $K$ distinct directions $z$ of squared norm $R+u$ in dimension $d=4l+3$, with coordinates bounded by $H$.

**Three copies of a box.** Put $M=1000dH$, $B=4M$, $F=10dM^2$. For $x\in[0,M)^d$ integral and $s=-1,0,1$ encode
$$
 E(s,x)=F\left((s+1)B^d+\sum_{i=0}^{d-1}x_i B^i\right)+\|x\|^2+c_s,
 \qquad (c_{-1},c_0,c_1)=(0,0,-2R-2h-1).
$$
The low part has absolute value below $F/4$. Thus encoding is injective and exact midpoint equations hold separately in the low part, the tag and each digit, by successive reduction. Equal tags force equal vectors by strict convexity. Distinct tags force an odd low discrepancy since the squared norm discrepancy is twice a squared length. Hence there are no nonconstant exact triples. Translate into $[0,W)$ with $W=5FB^d$.

Use the triples with tags in increasing order and vectors $x-z,x,x+z$ in the box. The defect is $2u-2h-1$. For each defect each site occurs at most $K$ times, since its tag fixes its slot. At least $0.998 M^d K$ triples occur per defect by restricting centers to the box with margin $H$ on every side and applying Bernoulli's inequality.

**Pruning.** Iteratively erase a site's remaining triples for a defect when their number is positive and below $K/1000$, and delete any site with fewer than $h/10$ remaining defects together with all its triples. For $m=M^d$ and $X$ deleted sites, the first rule costs at most $6hmK/1000$ triples and the second at most $XhK/10$. Counting surviving incidences over the three slots gives
$$
 3(1.990m-X/10)hK\le (3m-X)2hK.
$$
Hence $X<0.018m$. At least $1.988mhK$ triples remain. As each center has capacity $2hK$, at most $0.024m$ original centers can lack one or both signs on more than half the magnitudes. This proves the claimed fraction. Also $K/1000\ge(\log N)^P$ eventually.

**Comparison with the maximum.** Take translates of this pruned gadget by $2Wy$ for $y$ in a maximum triple-free subset of $[0,\lfloor N/(2W)\rfloor)$. Low discrepancies have magnitude less than $2W$, so every exact triple would lie within one copy. Subdivision gives $r_3(N)\le 4W r_3(\lfloor N/(2W)\rfloor)$ eventually. Since $W/m=5F4^d=\exp(O(l))$, the claimed size follows. All designated triples survive independently in every copy.

This construction rules out a contradiction based solely on those incidence lower bounds and size within the displayed factor. The factor grows, and the proof supplies neither a fixed fraction of the maximum nor uniform control across all dilations. The score and rank optimizer questions remain open.

A [small check](../erdos142-binary-join/dense_signed.py) verifies the encoding and signed discrepancy identity in two dimensions with tag offset $-5$. It does not test the asymptotic estimates. See [output](../erdos142-binary-join/dense_signed.log).
