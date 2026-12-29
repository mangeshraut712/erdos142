### Stability at the two-sided midpoint lower bound

Let $C,D$ be disjoint triple-free sets in a common integer interval of length $n$, each of size $t\to\infty$, with $r_3(n)-t=d=o(t)$. Assume every progression in their union has its endpoints in one side and center in the other. Write $W$ for the total number of progressions. If $W\le(2+o(1))t$, then for each fixed $l$, all but $o(t)$ points on each side start a chain of distinct points on that side
$$
 x_0,x_1,\ldots,x_l,\qquad x_{i+2}-x_{i+1}=-3(x_{i+1}-x_i).
$$
Each consecutive pair has midpoint on the other side. In particular absence of such chains at a fixed positive fraction of points forces a fixed positive gap above the coefficient two, for fixed $l$ and $d/t$ sufficiently small.

**Unique centers.** The number $u$ of points of $D$ not centered by any pair in $C$ satisfies $u^2\le d(u+2W)$ by the independent-set insertion bound below. Indeed join two such points if their midpoint is in $C$. An independent set can be inserted into $C$ and has attainable size at least $u^2/(u+2W)$ by random ordering. Thus $u=o(t)$ on either side. Counting the $W$ progressions by center now shows that all but $o(t)$ centers on either side have exactly one representation, and the total number of representations at nonunique centers is $o(t)$.

Form the simple graph $G$ on $C$ with one edge for each uniquely represented center of $D$, labeled by that center. Let $H$ on $D$ contain every pair centered in $C$. Both graphs have $t+o(t)$ edges.

**Degree control.** For fixed large $K$, discard from $G$ every edge whose label has degree above $K$ in $H$, losing $O(t/K)$ edges. Also discard edges meeting vertices of original $G$ degree above $K$. To bound the latter loss, let $S$ be those vertices, $|S|=O(t/K)$. All labels of edges meeting $S$ become individually insertable after removing $S$ from $C$. If their number is $u'$, the same independent-set bound gives
$$
 (u')^2\le(d+|S|)(u'+2W).
$$
Hence the resulting graph $G'$ loses at most $O(t/\sqrt K)+o(t)$ edges.

A pair of incident edges of $G'$ must have adjacent labels in $H$ except for $O_K(d)$ pairs. Otherwise take such a violating pair, delete its common vertex and insert both labels. These exchanges can be combined whenever the deleted vertices are distinct and the inserted labels are distinct and independent in $H$. Greedily selecting one exchange rules out only $O_K(1)$ others, by the degree bounds and injectivity of labels. More than $d$ compatible exchanges contradict rank. Each nonviolating pair uses a distinct edge of $H$, since two distinct edges in a simple graph share at most one vertex. Consequently
$$
 \sum_x\binom{\deg_{G'}x}{2}\le t+o_K(t),
 \qquad \sum_x(\deg_{G'}x-2)^2\le O(t/\sqrt K)+o_K(t).
$$
Here the little-oh terms are for fixed $K$. Sending $K$ to infinity after taking the upper limit in $t$ gives $\sum_x|\deg_G x-2|=o(t)$ by Cauchy–Schwarz and the discarded edge bound. Interchanging sides and restoring the $o(t)$ extra edges gives the analogous assertion for $H$.

**Local structure.** Discard vertices of degree different from two, sites with nonunique or missing center representations, and incidences involving them. This affects only $o(t)$ edges by the degree estimates on both sides. At the remaining degree-two vertices the same bounded-degree exchange argument leaves only $o(t)$ violations of label adjacency. For each good vertex $x$ write $z_x\in C$ for the midpoint of its two labels. We may require $z_x$ to have a unique representation, since exceptional centers account for only $o(t)$ edges of $H$. Thus $x\mapsto z_x$ is injective on these vertices.

All subsequent local assertions may omit $o(t)$ sites at each fixed radius. Formally use the incidence graph of sites and progressions in the union. The exceptional sites have total incidence $o(t)$ by the degree and representation bounds. All remaining sites have degree three, so every fixed neighborhood of the exceptional set still has size $o(t)$.

Write $a,b$ for the neighbors of $x$ in $G$. Then $4z_x=a+2x+b$ and $z_x\ne x$ by freeness. Suppose $z_x$ is not a neighbor. Delete $x,z_x$ and insert the two labels at $x$. Their only mutual conflict is removed. Either label at $z_x$ can also be inserted unless it is adjacent in $H$ to one of the first two. The two labels at $x$ are adjacent to each other, and their only other neighbors in $H$ are the next labels beyond $a,b$ by local label adjacency. Thus if neither third insertion works, $z_x$ is adjacent to both $a,b$, forming a four-cycle. Successful three-for-two exchanges occur at only $o(t)$ roots by the same greedy argument, since all sites used lie at bounded incidence distance and degrees there are bounded. A four-cycle away from exceptions is impossible. Every vertex on it must map under $z$ to a neighbor or the opposite point of that cycle, but the largest vertex cannot be the image of any vertex by the strict averaging formula, contradicting injectivity.

Hence $z_x$ is a neighbor almost everywhere. Two adjacent vertices cannot map to each other. Indeed deleting both then permits insertion of their three incident labels, since the two consecutive conflicts are removed and the outer labels cannot be adjacent unless the label graph has a triangle. In that case the other edge at the first outer label and the other edge at the second outer label coincide. By local label adjacency the original graph also has a triangle. The two averaging equations on a triangle for a mutual pair $x,y$ give its third vertex equal to both $3y-2x$ and $3x-2y$, impossible. As above, successful exchanges cost only $o(t)$ exceptional roots.

Following the neighbor opposite to $z_x$ therefore gives $z_{x_{i+1}}=x_i$ at each step. The averaging formula gives the stated recurrence. The geometric partial sums are distinct, proving the claim.

**Application and limit.** For $C=E,D=E+h$ in the same interval, absence of absolute source defect $h$ (including repeated sites) gives disjointness and the endpoint hypothesis. The progressions counted by $W$ then come from absolute defect $2h$. Thus near equality imposes chains inside $E$ in addition to the earlier distinct-center bound. Neither the absence of these chains nor an upper bound $W\le(2+o(1))t$ is known for the optimizers relevant to (259).

A [finite check](../erdos142-binary-join/midpoint_chain.py) enumerates the three-label exchanges on abstract cycles of lengths four through eight with fixed-point-free permutations of centers, excluding the opposite four-cycle case, and checks the gap recurrence. See [output](../erdos142-binary-join/midpoint_chain.log). This tests the local argument only.
