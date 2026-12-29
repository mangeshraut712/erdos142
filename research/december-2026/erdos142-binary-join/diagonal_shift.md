### Synchronizing nearby moduli from just one starting modulus

The window estimate below has a simultaneous variant with a loss depending on the number of indices. It requires matchings at only one modulus and uses no B1 assumption, freeness or maximality.

Let $A\subset[0,n)$ and let $l_1,\ldots,l_r$ be distinct positive odd indices. At an odd $q_0$ suppose each absolute defect $l_i q_0$ has a matching of $2b$ triples in $A$. Let $W\ge2$ be integral with $6W\max_i l_i\le n$. Set
$$
 \alpha=(b/(2n))^r,\quad a=\lfloor\alpha b/2\rfloor,\quad
 J=\lfloor\alpha W/(16r)\rfloor,\quad
 H=\lfloor Ja^2/(400n^2)\rfloor,\quad B=\lfloor Ja^4/(10000n^3)\rfloor .
$$
Assume $\alpha W\ge32r$ and $B\ge n$. For at least $\alpha W/8$ distinct $q=q_0+6d$, $1\le d<W$, **every** index has a matching of size $a$ and more than $B$ distinct three-site supports of defect $l_iq$ even after any $H$ forbidden sites for the support count. The matchings of size $a$ are before forbidding sites. Masks may depend on index and modulus.

**Diagonal shift.** At each index choose $b$ disjoint ordered triples of the same sign $\sigma_i$, so $x-2y+z=\sigma_i l_iq_0$. Let $X_i$ be their first endpoints, $X=\prod_i X_i$, and $v_i=6\sigma_i l_i$. The $W$ translates $X+uv$ for $0\le u<W$ lie in a box with at most $(2n)^r$ integer points. Counting coincidences by Cauchy–Schwarz gives
$$
 \sum_{u,u'=0}^{W-1}\prod_i |X_i\cap(X_i+(u-u')v_i)|
 \ge W^2 b^{2r}/(2n)^r=\alpha W^2 b^r.
$$
At least $\alpha W^2/2$ ordered pairs contribute at least $\alpha b^r/2$ each, since no contribution exceeds $b^r$. Remove the diagonal, use symmetry and note that each positive difference occurs at most $W$ times. There are at least $\alpha W/8$ good positive differences, and in fact at least $\alpha W/4-1/2$. Each factor for such a difference is at least $\alpha b/2$. Replace $x$ by $x+dv_i$ whenever it remains in $X_i$. The replacement is injective and stays disjoint from the other two slot pools. The new defect is exactly $\sigma_i l_i(q_0+6d)$.

**Amplification.** At a given index fewer than $J$ good differences can have a mask of size $H$ leaving at most $B$ supports. To apply the adaptive exchange lemma one must have lists avoiding the masks. Start instead with the unmasked lists of size $a$ and shorten them to $a' = a-H$ after discarding masked triples. Then $J\le n$, $a'\ge0.99a$ and the adaptive lemma applies at $J$ distinct heights, since $H\le J(a')^2/(100n^2)$. Its lower bound contradicts $B+n\le2B<J(a')^4/(384n^3)$. Excluding the bad differences over all $r$ indices costs at most $\alpha W/16$, leaving the claimed number.

**Range.** For $b,W=n^{1-o(1)}$ and $r\log(2n/b)=o(\log n)$ the number of moduli, the matching size and the mask budget are $n^{1-o(1)}$ and the support bound is $n^{2-o(1)}$. For example at the triple B1 scales the digit estimate allows $r=o(\sqrt{\log n})$ with $W$ a sufficiently small constant fraction of $Q$ and a starting modulus away from the right boundary. To interpret these supports as actual lifted progressions take a common trim covering the whole window. Separation is not asserted. Unlike the prime argument, this implication also applies when there is no information about any other starting modulus. The factor $\alpha$ prevents extending this calculation to the full BF list.

[Finite check](../erdos142-binary-join/diagonal_shift.py) · [Output](../erdos142-binary-join/diagonal_shift.log) verifies 72 coincidence identities and checks disjointness and defects of 3,258 transferred triples. It uses step two instead of six and tests the translation argument, not the asymptotic thresholds.
