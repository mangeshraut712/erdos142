### Matching shared midpoints at lengths nine and ten

For $k=9,10$ let $R$ range over maximal physical runs of length $k+t_R\ge k$ at positive strides and listed heights. In the ordinary lifts $0\le t_R\le k-2$. With $S=2k-8$ and $V,\tau$ as below,
$$
 S\tau\le V+2\sum_R(t_R-4)_+.
$$
In particular the sharp coefficient $1/S$ holds whenever all runs have length at most $k+4$. For $4\le k\le6$ the same coefficient (with $S=k-2$) holds without restriction since only consecutive triples occur and they belong to unique runs at their own stride.

**Proof.** At lengths nine and ten the allowed index gaps are one and three. A run contributes $S+2t_R$ triples before deduplication. A physical triple of step $T$ belongs to at most two runs, one at $T$ and one at $T/3$, since the starting site fixes the stride row and its maximal occupied interval. Join the two runs for every duplicate whose midpoint is in both cores. The core consists of indices $t_R$ through $k-1$, common to every length-$k$ window. This graph is bipartite by parity of the exponent of three in the stride. Retain parallel edges for counting.

Take a maximum matching of size $m$. One deletion at the indicated midpoint covers both matched runs. One core deletion suffices per remaining run, giving $\tau\le \#\{R\}-m$. There is a vertex cover of size $m$ by the bipartite matching theorem. Explicitly, follow alternating paths from unmatched left vertices, using unmatched edges forward and matched edges backward. The unreached left and reached right vertices cover every edge and select exactly one endpoint per matched edge, since no unmatched right vertex is reached.

Charge all duplicates incident to this cover to a covering vertex, including duplicates omitted from the graph. These charges total at most $Sm+2\sum_{R\ {\rm in\ cover}}t_R$. Each remaining duplicate misses the core at some endpoint. Charge it there. At gap $a$ the possible midpoint indices range from $a$ to $k+t_R-1-a$, so at most $2(t_R-a)_+$ lie outside the core. Hence a vertex outside the cover receives at most
$$
 2(t_R-1)_++2(t_R-3)_+\le 2t_R+2(t_R-4)_+.
$$
Subtracting the charges from the triple count with multiplicities proves the bound.

[Matching check](../erdos142-binary-join/core.py) · [Output](../erdos142-binary-join/core.log) checks 266 synthetic families of runs filtered to the allowed lengths, with 3,155 duplicate triples including 1,805 missing a core. These families test the combinatorial argument independently of optimizer status. The long-run error remains, and the estimate supplies no uniform optimizer upper bound on $V$.

