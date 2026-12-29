### Separating the row deficits from the matching error

The four-class construction has two potential losses even before estimating it asymptotically. The following test distinguishes them. Use the notation of the four-class section. Let $G=2g-r_3(2n)$. For an integer budget $b\ge0$ minimize the joining loss subject to $d_0+d_1\le b$, calling the result $C_b$. Let $M_b$ be the same minimum with the final vertex cover number replaced by the matching number after individual prohibitions. Thus $M_b\le C_b$ and $G\le C_b$. There is no deduction $G\le M_b$ from these inequalities.

**Exact threshold for the row constraint.** In either source row choose the parity $i$ to retain as fixed. For a free source row $S$ write $K$ for this slice and $B=S\setminus K$ for the other, in original source coordinates. Put
$$
 \sigma_i(S)=g-|K|-\max\{|Y|:Y\subset[0,n),\
 Y\text{ of parity }1-i,\ K\cup Y\text{ and }B\cup Y\text{ free}\}.
$$
For fixed choices $i,j$ in the two rows, the smallest $b$ giving $C_b=G$ is exactly
$$
 \min_{2A\cup(2B'+1)\ \text{globally maximum free}}
       (\sigma_i(A)+\sigma_j(B')).
$$
Indeed a pool supporting the retained row must contain its variable slice. Its best separate row completion gives an admissible $Y$ because the whole variable pool is free. Conversely take $B\cup Y$ as variable pool. The completion remains available and one can return to $B$ for the actual join. This proves equality independently in each row. Other choices of fixed parity use the same construction with the physical residue labels changed.

**Search reduction.** One may extend each free variable pool to any inclusion-maximal free pool. This can only improve its separate row optimum and cannot remove a feasible join. For the matching relaxation, each newly available vertex increases matching size by at most one, canceled by the additional available site. A forbidden new site changes neither quantity after prohibitions. Thus the same reduction applies to $M_b$. Requiring maximum cardinality instead of inclusion maximality is unjustified.

**Finite tests for triples.** With fixed parities $(0,0)$ the [matching search](../erdos142-binary-join/surplus.py) · [output](../erdos142-binary-join/surplus.log) gives $M_0=C_0$ for $6\le n\le34$. At $n=23$ a single graph consists of two disjoint triangles, with cover size four and matching size two, so the equality concerns the optimized values only. The search takes the fixed slice of each maximum row and extends its other slice to all inclusion-maximal free pools. This exhausts zero deficit by the definition of separate row capacity. The matching recursion leaves a chosen vertex unmatched or matches it to each possible neighbor. The cover recursion pays either endpoint of an edge.

The [budget search](../erdos142-binary-join/slack.py) · [output](../erdos142-binary-join/slack.log) gives the following selected values. The last column comes independently from the [threshold calculation](../erdos142-binary-join/anchor_slack.py) · [output](../erdos142-binary-join/anchor_slack.log) using full optimizers.

| $n$ | $G$ | $C_0$ | $C_1$ | $C_2$ | least $b$ at $(0,0)$ |
|---:|---:|---:|---:|---:|---:|
|13|3|4|4|3|2|
|14|5|7|6|5|2|
|15|4|5|5|5|4|
|16|3|4|3|3|1|
|17|3|4|3|3|1|
|18|2|3|2|2|1|

In these cases $M_b=C_b$ for all three tested budgets. At $n=15$ the four threshold values in order $00,01,10,11$ are $4,3,3,2$. Thus even allowing either parity in each row need not eliminate the separate deficits. In particular improving the coloring alone cannot reach rank for those zero-deficit examples. No uniform equality of matching and cover minima or asymptotic estimate of these deficits follows.

