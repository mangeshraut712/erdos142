### Outward completions force disjoint blockers

Let $A\subset[0,n)$ be a triple-free maximum chosen to maximize the sum of sites. For each missing $z$ let $G_z$ be the graph on $A$ joining pairs that form a triple with $z$. In offsets from $z$ the only possible neighbors of $u$ are $-u,2u,u/2$ (when integral). In particular the maximum degree is at most three, and coloring by
$$
 \mathbf1_{u<0}+v_2(|u|)\pmod2
$$
makes the graph bipartite. If $z=2v-u$ with $u<v$ in $A$ and $z<n$, then
$$
 \nu(G_z)\ge2.
$$
Indeed a one-site cover would have to be $u$ or $v$. Either deletion would permit insertion of the larger $z$, contradicting the choice of maximum. Apply bipartite matching duality. This guarantees two disjoint edges, without requiring either to be the displayed edge. More precisely any missing point with matching number one has a common blocker strictly above it, by the same exchange argument.

**Application to every selected triple.** Use the global physical selection of the cube lemma for $k=3$ after the two-sided trim of $4QB$ in the midpoint argument. Write $a<c$ for the endpoint sources and $b$ for the center. Put $h=a+c-2b$, so $|h|\le4QB$. Select the following outward completion:
$$
 z=\begin{cases}2b-a=c-h,&b>a,\\
 2a-b,&b<a.
 \end{cases}
$$
In the first case $z$ lies inside the interval by trimming. In the second, $0<a-b<h/2$ since $c>a$, so $z=a+(a-b)$ also fits. Thus every selected tuple supplies an outward completion with two disjoint blockers. If $b>a$, these completions are distinct across that subfamily up to a bounded multiplicity: equality forces the same $c$, vertex and signed coefficient by the common exclusions, then the same label triple up to reversal. The site $c$ can occur in at most two endpoint rows for that label triple, and physical disjointness applies. In the other case this multiplicity argument need not hold.

**Accounting for possible collisions.** Write $Z$ for the set of resulting holes and $N_z$ for the number of tuples assigned to $z$. The designated pairs $\{a,b\}$ are distinct by global pair avoidance, so the designated subgraph of $G_z$ has $N_z$ edges and maximum degree at most three. Any cover of it needs at least $N_z/3$ vertices. Hence
$$
 \sum_{z\in Z}\nu(G_z)
 \ \ge\ \sum_{z\in Z}\max(2,\lceil N_z/3\rceil)
 \ \gg_\eta 2^M Dg .
$$
If at least half the tuples have $b>a$ then even $|Z|\gg_\eta 2^M Dg$. Otherwise at least half have $b<a$, in which case the entire source triple lies in an interval of diameter less than $h\le4QB$. This gives a localization alternative for any attempt to evade the distinct-hole conclusion.

The matchings are within individual blocker graphs. Different holes may use the same old sites, so the sum does not give a simultaneous deletion bound or resolve (259).

[Enumeration](../erdos142-binary-join/outward_block.py) · [Output](../erdos142-binary-join/outward_block.log) verify the coloring on all 59 missing sites and the disjoint pairs for all 31 outward completions on maximum-sum optimizers through length 16.
