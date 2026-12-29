### Simultaneous changes in both parity rows via four residue classes

For triples write a candidate in $[0,2n)$ using source sets $E,F,O,P$ in residues $0,1,2,3$ respectively, so a source $x$ in residue $i$ gives $4x+i$. All four source sets must be triple-free and fit their ranges. Fix $E,F$ as retained sites and allow **both** $O,P$ to shrink from free pools. There is no requirement that either parity row initially be free.

First remove every $o$ with $2o+1\in E+E$ and every $p$ with $2p+1\in F+F$. Call the survivors $X,Y$. Construct two internal graphs on these sets, joining distinct vertices by
$$
 o+o'+1\in2\cdot E,\qquad p+p'+1\in2\cdot F,
$$
where the dot denotes dilation. Both graphs are bipartite by parity of the source. Take maximum matchings of sizes $m_X,m_Y$. Put $g=r_3(n)$ and
$$
 d_0=g-|E|-|X|+m_X,\qquad d_1=g-|F|-|Y|+m_Y.
$$
These are nonnegative. Indeed the first removals and internal edges describe exactly the constraints inside each parity row, by taking the two possible types of endpoint residues. Bipartite matching gives the maximum retained sizes.

Now forbid individual vertices and pairs by the following tests:
$$
 \begin{array}{ll}
 o\text{ forbidden}&(E+o)\cap(2\cdot F)\ne\varnothing,\\
 p\text{ forbidden}&(F+p+1)\cap(2\cdot E)\ne\varnothing,\\
 (o,p)\text{ forbidden}&2p+1-o\in E\ \text{or}\ 2o-p\in F.
 \end{array}
$$
An odd-step triple has endpoints in residues zero and two, or one and three. Their physical midpoint is respectively $2(e+o)+1$ or $2(f+p+1)$. Resolving that midpoint into its two possible classes gives precisely the displayed tests. Even-step triples were already covered by the internal tests and pool freeness.

**Exact surplus over the two separate row optima.** Make one group per matched edge with its two alternative vertices, and a singleton group per unmatched vertex. Choose one vertex per group, except that whole groups can be discarded. The minimum number $h$ of discarded groups allowing a choice free of all internal edges and new prohibitions satisfies
$$
 2g-\max |\text{retained union}|=d_0+d_1+h .
$$
Indeed any valid set takes at most one vertex per matched edge, and conversely every such choice obeying the tests is free. Thus $2g-r_3(2n)$ is the minimum of this expression over the four input sets. Every global optimum is included by using its own four slices. For an upper bound any one choice suffices. After specifying discarded groups the decision problem is a two-literal satisfiability problem, with one variable per remaining two-site group. Each forbidden pair rules out a conjunction of two choices. Singletons are constants. In particular an upper certificate can change the chosen endpoints of arbitrarily many matched edges in both rows without paying for those changes. Only abandoned groups and the two row deficits are charged.

**Finite boundary.** At $n=14$ the preceding obstruction to fixing either full row is avoided even with four maximum quarter pools. For example the retained slices
$$
 E=\{0,2\},\quad F=\{0,5,6\},\quad O=\{2,4,5\},\quad P=\{0,1,6\}
$$
give eleven sites. At $n=18$ neither of the two full optimizers has all four slices extendible to maximum quarter sets. One must allow nonmaximum pools in general. The asymptotic problem is to construct inputs with small $d_0+d_1$ and small simultaneous discard cost. The identity alone does not establish such a choice.

[Direct graph check](../erdos142-binary-join/quarter_graph.py) · [Output](../erdos142-binary-join/quarter_graph.log) compares the rules with direct freeness on 311,075 quadruples. [Quarter extension search](../erdos142-binary-join/quarter.py) · [Output](../erdos142-binary-join/quarter.log) enumerates full optimizers and checks each slice against every maximum pool at its length.

