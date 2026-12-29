### A finite logarithmic improvement of the two-sided midpoint bound

In the setting of the chain argument below, with $t\ge1$ and $d=r_3(n)-t$, there are absolute constants $c,C>0$ such that
$$
 W\ge 2t+\frac{ct}{1+\log n}-Cd.
$$
In particular the improvement above two is effective for $d=o(t/\log n)$. No near-equality hypothesis is needed. The endpoint hypothesis is still required.

**Linear control of exceptions.** Use the full endpoint graphs on both sides, one edge for each pair with midpoint on the other side. Put $e=W-2t$, let $u$ count sites with no midpoint representation across both sides, and let $m_*$ count sites with at least two. The total surplus of representations above one on represented sites is $e+u$, so $m_*\le e+u$. Write $E$ for the sum of $|\deg-2|$ in the two endpoint graphs and $h$ for the number of sites with endpoint degree above $K=100$. Then $h\le E/(K-2)$. Among the unrepresented sites of degree at most $K$ on either side an independent subset can be inserted into the other side. Greedy coloring gives
$$
 u\le h+2(K+1)d.
$$

In each graph retain only edges whose midpoint is uniquely represented and has endpoint degree at most $K$ on its own side. Further select a maximal family of exchanges as follows. Each exchange consists of two retained incident edges with labels nonadjacent in the opposite full graph. Across the family all selected labels are distinct and independent. **The common vertices of the exchanges may repeat.** Deleting those vertices and inserting the selected labels gains at least one per exchange by uniqueness and independence. Select separately for each direction, obtaining at most $d$ exchanges per direction. Delete from the retained graphs every edge labeled by a selected label or its neighbor in the corresponding opposite graph. This loses at most $4(K+1)d$ edges in total, by uniqueness of the retained labels.

Let $f$ be the total remaining edge count. Then
$$
 f\ge 2t-u-m_*-h-4(K+1)d.
$$
Every remaining incident edge pair now has adjacent labels by maximality, so the sum of the two wedge counts is at most $W$. For the remaining degrees $r_x$ we have
$$
 E\le \sum_x(r_x-2)^2+2(W-f)\le 4W+8t-8f
 \le 12e+24h+64(K+1)d.
$$
The first inequality uses integrality and the second uses $\sum_x r_x=2f$. Absorption gives $E=O(e_++d)$ where $e_+=\max(e,0)$. Also $u,m_*,W-f=O(e_++d)$. The negative part of $e$ is $O(d)$ by the same displayed inequality after moving the $h$ term to the left.

**Counting chain starts.** Put $B=e_++d$. Sites of full degree different from two have total degree and count $O(B)$ by the bound on $E$. Nonunique and missing centers have total representation count $O(B)$ by the surplus estimate. Thus sites where either regularity fails have total incidence $O(B)$, counting endpoint and center roles together. Mark them and the sites on the $W-f$ deleted edges, including labels. Every fixed-radius enlargement in the site-progression incidence graph still marks $O(B)$ sites, since outside the irregular sites the incidence degree is three.

The local argument below now loses only $O(B)$ additional sites. In detail, outside a fixed neighborhood every incident pair has adjacent labels, and its opposite midpoint $z_x$ is unique as a represented center with a single representing pair. On good vertices the map $x\mapsto z_x$ is injective. The three-for-two exchanges in the chain proof use only sites within bounded distance of their roots. After excluding the irregular neighborhoods, greedily taking roots at mutual incidence distance greater than 20 allows simultaneous exchanges, as no progression meets inserted sites from different exchanges. Each selection rules out only an absolute bounded number of roots (start outside radius 30 of the marked set). Thus at most $O(d)$ roots admit such exchanges. Mark those and their fixed neighborhoods too. The four-cycle and triangle arguments below are both of bounded radius. Consequently outside $O(B)$ exceptions on $C$, $z_x$ is a neighbor and mutual pairs are excluded.

Direct an arrow from each remaining vertex to its other neighbor. On the induced good set indegree is at most one, since an incoming arrow from $x$ to $y$ forces $z_y=x$ by exclusion of mutual pairs for the $z$ map. Whenever two consecutive arrows occur the gaps multiply by $-3$. Cycles are impossible. Every path has at most $2+\log_3 n$ vertices since its nonzero integer gaps have magnitude below $n$. The last vertex of each path points outside the good set, and there are only $O(B)$ such boundary edges by degree control. Hence $t\ll B(1+\log n)$. Combining this with $e\ge-O(d)$ proves the claim.

**Additional constraint for translates.** For $D=C+h_0$, the residue histograms of $C$ and $C+h_0$ modulo $3^j$ differ in $\ell^1$ by $O((j+1)B)$ for every integer $j\ge1$. Indeed all but $O((j+1)B)$ vertices have an outgoing good edge after at least $j$ preceding arrows. Its gap is divisible by $3^j$, so the label has the same residue as the initial vertex of that edge. These labels are distinct by uniqueness of the representing pair and absence of reversed arrows. This gives the required partial bijection. If $3\nmid h_0$, averaging all powers of the shift and using the triangle inequality bounds the distance to the uniform histogram by $O(3^j(j+1)B)$.

The term $Cd$ can dominate at the B1 deletion scale. These are lower bounds for even representations and a necessary residue condition, not the upper bound in (259).

The [finite check](../erdos142-binary-join/midpoint_gap.py) verifies the degree inequality for a greedy subgraph satisfying the wedge condition on 8,020 eligible pairs through length 13. None had $d=0$, so this enumeration gives no direct evidence for the exact-rank gap. See [output](../erdos142-binary-join/midpoint_gap.log).
