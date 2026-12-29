### Measuring the cost of committing to a maximum row

In the four-class setup, allow either source parity to be fixed in each row and assume separate deficits zero. Keep the fixed slices throughout. Let $C_0$ be the least joining loss using free variable pools that allow a maximum completion on each side, and $C_{\rm fixed}$ the loss if each variable pool must itself come from a completed maximum row. A solution in the first model may retain sites that are incompatible with every maximum completion inside its pool.

**Exact conversion cost.** Fix a feasible join from the first model. In either row let $H$ be the internal bipartite graph after internal single-site prohibitions, before cross prohibitions. Let $S$ be its retained independent set and $m$ its matching number. Put $d=|V(H)|-m-|S|$. With $W=|V(H)|+1$, set
$$
 b(S)=\min_{C\text{ vertex cover of }H}
 \sum_{x\in C}(W+{\bf1}_{x\in S})-Wm.
$$
This is a weighted bipartite cut: connect the source to the left side and the right side to the sink with the vertex weights, and direct each internal edge left to right at capacity exceeding their sum. A finite optimal cut pays exactly the cover on the source-excluded left and source-included right. The large base weight forces minimum cardinality, so $b(S)$ is exactly the fewest retained vertices that must be lost to fit inside a maximum completion of this pool.

Let $m_1\ge m_2\ge\cdots$ be the component matching sizes, padded with zeros. Then
$$
 b(S)\le\sum_{i=1}^{d}m_i,\qquad
 C_{\rm fixed}=\min_{\text{feasible joins with separate deficits zero}}
 \bigl(d_{\rm even}+d_{\rm odd}+b(S_{\rm even})+b(S_{\rm odd})\bigr).
$$
Indeed each component with positive deficit uses at least one of the $d$ units. On all other components retain the current maximum independent set. In a deficient component any minimum cover loses at most its cardinality. For the identity, remove the indicated sites in each row. No crossing can be created by removal, and the resulting subsets fit the two completed maxima. Conversely the restricted joins are included by taking the maximum rows themselves as pools, giving empty internal graphs. In particular with component matching sizes bounded by $B$, a join costing $d$ in total converts at cost at most $(1+B)d$. This implication requires the stated bound only on the chosen join.

**Small strict example.** For triples at $n=9$ fix the odd source coordinates of both parity rows. Take fixed slices $\{1,3,7\}$ and $\{1,5,7\}$ with variable pools $\{0,6,8\}$ and $\{0,2,8\}$ respectively, all in source coordinates. Each allows rank five. Retaining only 6 and 2 respectively from the pools gives eight physical sites and loss two. The best restricted loss is three for these fixed parity choices, even optimizing over the two maximum rows. For the other fixed parity choices the restricted cost drops to two.

**Finite scope.** [Orientation search](../erdos142-binary-join/orient.py) · [Output](../erdos142-binary-join/orient.log) and [restriction comparison](../erdos142-binary-join/restrict.py) · [Output](../erdos142-binary-join/restrict.log) cover the 120 parity cases up to reflection for $6\le n\le45$. All 29 shared cases agree with the earlier zero-deficit search. In every tested case $M_0=C_0$. The strict cases $(n,i,j,C_0,C_{\rm fixed})$ up to reflection are $(9,1,1,2,3)$, $(22,0,1,2,3)$, $(36,0,1,11,12)$ and $(39,1,1,7,8)$. Reflection reverses row order and maps a source index $x$ to $n-1-x$. The scan extends the variable slice of each maximum only by internally eligible points until inclusion maximality, using the monotonicity below. The physical odd-center test uses $2y+1-x$ for the other even source, while the even-center test uses $2x-y-1$ for the other odd source. The matching and cover minima still use the same graph recursion as the earlier search. These data do not prove equality in general or bound the separate deficits on a B1 sequence.

