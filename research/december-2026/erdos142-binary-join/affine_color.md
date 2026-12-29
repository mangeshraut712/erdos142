### A matching upper bound when the active fixed sites have low additive dimension

In the four-class test below remove the individually forbidden variables from $X,Y$, paying $f$ sites. Form the graph $G$ on the surviving physical sites using all remaining internal and cross edges. Let $v=|V(G)|$, and write $\nu$ for its maximum matching size. The exact group loss is $h=f+\tau(G)-m_X-m_Y$, where $\tau$ denotes minimum vertex cover. For each edge choose one fixed physical site witnessing its triple, and call the chosen sites $A$. The following estimate uses only those labels, not all sites in the fixed classes.

Suppose every $a\in A$ is a sum $\sum_{i=1}^d c_i b_i$ with fixed integers $b_i$ and integer coefficients $|c_i|\le M$. For $R\ge3$, put $H=2^{R+1}M$, and choose an integer $B>H$. Then
$$
 0\le h-(f+\nu-m_X-m_Y)
 \le 4R^2(4B+1)^d+
 v\left(\frac4{R+2}+\frac{4dH}{2B+1}\right).
$$
The error can also be bounded by first paying any chosen variable sites to remove edges and applying the estimate to the rest, adding the number paid. The original matching number still bounds that of the remaining graph.

**Arithmetic coloring.** For physical sites $x,y$ of an internal edge the fixed site is the midpoint, so $y=-x+2a$. Across the two classes the fixed site is an endpoint, so $y=2x-a$ or $y=(x+a)/2$. For each nonnegative integer $l$ put
$$
 T_l=\{\textstyle\sum_i t_i b_i: t_i\in\mathbb Z,\ |t_i|\le l\}.
$$
Give independent continuous priorities to all values in the finite sets
$$
 S_x=\{s2^j x+t:s=\pm1,\ 1\le j\le R,\ t\in T_B\}.
$$
Discard sites where two different slopes give the same value. There are at most $4R^2|T_{2B}|$ such sites, since fixing two slopes and a translation difference determines $x$. At each remaining site take the sign $s$ of its minimum-priority value, reversing the color in the second variable class.

For a site $x$ and all its remaining neighbors, the union of their sets (including $S_x$) lies in the enlarged set with exponents $0,\ldots,R+1$ and translations $T_{B+H}$ based at $x$. Their intersection contains all values based at $x$ with exponents $2,\ldots,R-1$ and translations $T_{B-H}$. Indeed substituting any of the three formulas for $y$ shifts the exponent by at most one and each translation coefficient by at most $H$. The inverse formulas belong to the same list. A common value from this interior has opposite signs across an internal edge and equal signs across a cross edge, by substitution and uniqueness of the slope. Thus if the minimum on the union lies in this interior, all incident edges are properly colored.

The probability of that event is at least
$$
 \frac{R-2}{R+2}\frac{|T_{B-H}|}{|T_{B+H}|}.
$$
The numerator uses the absence of collisions at $x$. For the size ratio shrink one coefficient interval at a time. On each residue class modulo a nonzero $|b_i|$, varying this coefficient gives a union of integer intervals in stride units. The union length for interval length $l$ is $l+\sum_j\min(l,g_j)$ for the successive gaps $g_j$ between sorted centers. Shrinking therefore keeps at least the ratio of the lengths, even with overlapping representations. Zero generators cause no loss. Consequently the size ratio is at least $((2B-2H+1)/(2B+2H+1))^d$. The failure probability is at most the displayed error per vertex. Delete all failures for an ordering of at most average cost. The remaining bipartite graph has a cover of size at most $\nu$, proving the bound.

**Scope at the joining scale.** For $g=r_3(n)$ and $L=\log\log(2n)$ take $R=\lceil L^2\rceil$ and $B=\lceil H(d+1)L^2\rceil$ with $M\ge1$. Since $v\le2g$, the error is $o(g/L)$ if $d(L^2+\log(M+1)+\log(d+1))=o(\log g)$. This gives an upper test when the row deficits and $f+\nu-m_X-m_Y$ are also small. The hypothesis forces $|A|\le g^{o(1)}$. There is no reason yet to expect this for general optimizers. In fact deleting all these fixed sites directly also costs $o(g/L)$ and clears all labeled edges. The distinct benefit of the coloring is that it preserves every fixed site, which matters for prescribed rows. It does not on its own improve the unrestricted joining estimate.

[Finite check](../erdos142-binary-join/affine_color.py) · [Output](../erdos142-binary-join/affine_color.log) tests sign transport and inclusion under all three maps for three small generating systems. The probability estimate is analytic.

