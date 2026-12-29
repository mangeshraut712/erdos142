### An upper test for joining triples using three integer values

Let $A\subset[0,n)$ be a triple-free maximum of size $g$, and take $1\le W\le n$. Use **all** ordered triples $x,y,z\in A$ with $x$ even, $z$ odd and $h=|x+z-2y|<2W$, allowing $y=x$ or $y=z$. Give each row three labels, in separate parts.
$$
 (0,x+z),\qquad(1,2y-z),\qquad(2,2y-x).
$$
For each label $e$, charge $c_e$ equal to the number of distinct pairs (height, site) on its rows, using site $y,x,z$ respectively in the three parts. Then $c_e\le R=r_3(2W)$. Indeed a site and its label determine $h$. The possible sites for a sum $a$ are $(a\pm h)/2$, a consecutive interval of length $2W$. For either other label $a$ they are $a\pm h$, a progression of length $2W$ and step two. Restriction and rescaling prove the claim, including at the boundary.

Let $F$ minimize $\sum_e c_e p_e$ over nonnegative label prices with the three prices on each row summing to at least one. Then
$$
 2g-r_3(2n)\le r_3(W)+3F/W .
$$
With an integral label cover costing $C$ the last term improves to $2C/W$.

**Proof.** For integral choices delete each purchased label's designated sites at their indicated heights. The total local cost is at most $C$. Thus some height uses at most $C/W$ sites. Delete these from both copies in $2A\cup(2A+h)$ and clip to $[0,2n)$. Clipping costs at most $r_3(W)$ by restriction to the final $W$ source sites. An even-step progression was already excluded by freeness. Odd steps put the two endpoints in the same copy and give exactly one of the two defect signs. Their source parities differ, so they are represented even if the source center repeats an endpoint.

For fractional prices draw $u$ uniformly on $[0,1/2]$ and randomly permute $u,u+1/2,1-2u$. Each coordinate is uniform on $[0,1]$ by the mixture of the two half intervals and the full interval. Multiply by $2/3$ to obtain three thresholds summing to one. In each part buy all labels at or above its threshold. This covers every row with expected bill at most $3F/2$, proving the estimate.

**A necessary packing using the same source across heights.** By finite linear programming duality one can weight the rows with total mass $F$ and load at each label at most $c_e$. Dividing by $R$ gives unit loads. For the dyadic obstruction with $L=\log\log n$, $W$ a dyadic length of order $n/L^2$, the shorter-scale bounds give $R=(1+o(1))2Wg/n$ and $r_3(W)=o(g/L)$. Write $\Delta=1-r_3(2n)/(2g)\gg1/L$. The fractional matching therefore has mass at least
$$
 F/R\ge(1-o(1))\Delta n/3.
$$
A maximal collection disjoint in all three labels has size at least $F/(3R)$ since its labels meet every row. This forces $\gg n/L$ simultaneous rows with no repeated label in any part. Rows with repeated source sites contribute at most $2g$ to such a collection, since $y=x$ fixes the third label to $x$ and $y=z$ fixes the second to $z$. This is negligible by the triple density bound. In contrast to site-disjoint packing, the required count exceeds the size of the source.

The upper test also applies directly to a single-height version of (259). If $3F/(2W)<s$, some height has a source cover of cost below $s$ before any separation. For a BF list $h=(2j+1)q$, $0\le j<m$, use only those rows, replace $W$ in the denominator by $m$, and use $r_3(2m)$ for the label cap since the two candidate sets now have steps $q$ and $2q$. The clipping bound becomes $r_3(mq)$ when $mq\le n$. On that list the strict test implies (259) in BF.4 after restricting to the separated source. No estimate that makes the test strict for genuine exceptional maxima has been established.

[Check](../erdos142-binary-join/value_cover.py) · [Output](../erdos142-binary-join/value_cover.log) verifies the label-site counts and candidate progressions on 693 free sources and 4,412 odd-defect rows.
