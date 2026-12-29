### BM. A directed cut bound over genuine optimizers

The switching argument near the start of the notebook allows whole connected components to change sides. We can instead select a directed cut. This can give a strict combined upper bound even when **both** starting maximum sets pay the full cap.

#### BM.1 · Project ordinary progressions first

Let $A,B\subseteq[n]$ be maximum free sets, $C=A\cap B$, $L=A\setminus B$, $R=B\setminus A$. Each ordinary progression in $A\cup B$ meets both $L$ and $R$. Choose one such opposing pair per progression, giving a bipartite graph $G$ on $L,R$. Every independent set of $G$, together with $C$, is free. In particular for $T\subseteq R$, adding $T$ to $A$ after removing its neighbors shows $|N_G(T)|\ge|T|$. Thus $G$ has a perfect matching by the alternating path argument of BD.1 and $|L|=|R|$.

Write the matched pairs as $(l_i,r_i)$. Use one binary choice $x_i$ per pair, keeping $r_i$ if $x_i=1$ and $l_i$ otherwise. Add the implication $x_j\le x_i$ whenever $l_i r_j$ is an edge. Every feasible choice gives a free set of size $g$ containing $C$. Conversely **every** maximum $Y$ with $C\subseteq Y\subseteq A\cup B$ is obtained from some projection. For each ordinary progression choose an omitted site outside $C$ and an opposing site. This makes $Y\setminus C$ independent. It must select exactly one member of each matched pair, by size.

#### BM.2 · Charge resources only when needed

Use a directed graph with source $\sigma$, sink $\omega$ and one node per matched pair. Being on the source side means $x_i=1$. Give the implications $j\to i$ capacity $ms+1$. Choose a set $J$ of retained heights and pay $s(m-|J|)$ separately. Form all potential clipped mixed rows of $A\cup B$ on $J$. Assign each row to a resource hitting it, either a local site or a pair. For each row choose a tail from $\sigma$ or the indices of its $R$ sites, and a head from $\omega$ or the indices of its $L$ sites. If this row is present, its tail is on the source side and its head on the sink side.

For each assigned resource $p$ create nodes $p^-,p^+$ with arc $p^-\to p^+$ of capacity one. Link every assigned tail to $p^-$ and $p^+$ to every assigned head with capacity $ms+1$. Let $\kappa$ be the minimum directed cut value. For a fixed choice of graph data with $\kappa\le ms$ we have
$$
 \min_{\substack{Y\ {\rm maximum}\\ C\subseteq Y\subseteq A\cup B}} U_s(Y)
                  \le s(m-|J|)+\kappa .                         \tag{288}
$$
Indeed no expensive arc is cut. The selected source is maximum by BM.1. Each present row forces its resource arc across the cut. Multiple rows sharing a resource cost at most one. Mixing the tail of one row and the head of another can produce an extra charge, which is harmless for this upper bound. For a fixed graph, any exhibited cut avoiding expensive arcs also gives an upper certificate.

There is an exact version if one allows each row its own group, and more generally allows several groups for one resource, charged separately. Minimize the right side of (288) over the projections, $J$, assignments, groups and endpoint choices. The result equals the left side. To prove the reverse bound, start with an optimal $Y$ and project ordinary progressions as in BM.1. Use the optimum of (260). Group the present rows by a paying resource and use endpoints $\sigma,\omega$. Give each absent row its own group and choose an endpoint witnessing absence, either an omitted $R$ site as tail or an omitted $L$ site as head. Such a site exists since $C$ is always present. This group can be placed entirely on one side at zero cost. Thus there is no overcharge. The minimization over projections and groups is not asserted to be efficient.

#### BM.3 · A strict finite test requiring a change of source

At $n=18$, $N=36$, $q=3$ take $C=\{0,1,6,13,14,17\}$ and
$$
 A=C\cup\{4,16\},\qquad B=C\cup\{5,8\}.
$$
The ordinary triples in the union are $(0,4,8),(0,8,16),(4,5,6),(4,6,8)$. Their opposing pairs give the connected graph with edges $(4,8),(16,8),(4,5)$. Match 4 with 5 and 16 with 8. The nontrivial implication is that selecting 8 requires selecting 5. The converse need not hold. Thus $Y=C\cup\{5,16\}$ is a legal switch despite connectedness.

For $H=\{3,9,15\}$ and test demand two, the exact uncapped costs on nonempty subsets are as follows.

| Source | 3 | 9 | 15 | 3 and 9 | 3 and 15 | 9 and 15 | All | $U_2$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $A$ | 3 | 2 | 2 | 5 | 5 | 4 | 7 | 6 |
| $B$ | 3 | 3 | 3 | 6 | 6 | 5 | 8 | 6 |
| $Y$ | 3 | 2 | 2 | 5 | 5 | 3 | 6 | 5 |

The [exact check](../erdos142-combined-259/switches.py) verifies the maximum size by excluding nine-site free sets and computes the table by the BH.2 recurrence. The [output](../erdos142-combined-259/switches.log) records the supports. Pay two at height 3, site 5 at height 9, site 1 at height 15 and the global pair $\{6,13\}$. This gives $5<6$ on $Y$. Every single height costs at least two even on $Y$. Thus both a directed switch and sharing across heights are used to pass the test in this example.

**A check with a nonzero probability of an ordinary triple.** Apply BL.2 with independent lists $a\in\{4,5\}$ and $b\in\{8,16\}$, taking $\Pr(a=4)=\Pr(b=8)=1/4$. The only bad event is $(a,b)=(4,8)$, of probability $1/16$. Use $z=1/16$ in (286). Pay the cap at height 3, site $a$ at height 9, site 1 at height 15 and the global pair $\{6,13\}$. Add site 4 at height 15 if $a=4$, and add site 8 at heights 9 and 15 if $b=8$. The [rational check](../erdos142-combined-259/conditional.py) verifies coverage on every free assignment. Then (287) gives $5+3(1/4)/(1-1/16)=29/5<6$, with [actual conditional mean](../erdos142-combined-259/conditional.log) $28/5$.

For a B1 application one would need a cut below $ms\theta$ **including the height payments**, with $s$ at the original scale and $D$ valid for the switched source. Using an injective projection bound from only one parent would not justify that choice of $D$. The finite example establishes no such asymptotic estimate.

#### BM.4 · A checkable obstruction for a fixed directed graph

For fixed parents, projections and groups let $b_0=s(m-|J|)$, and assume $0<ms\theta-b_0\le ms$. Set $p=\lceil ms\theta-b_0\rceil$. The graph fails to give a strict upper certificate exactly when there are $p$ directed source-to-sink paths, counted with multiplicity, with no unit-capacity group arc shared. All implication and linking arcs may be shared. A path records a dependence of the chosen payments. It need not correspond to an actual mixed word.

Indeed any cut of value below $p$ avoids cutting expensive arcs and could not intercept these paths. Conversely start with zero integral flow. Increase by one along any source-to-sink residual path, using reverse arcs to cancel earlier flow if necessary. If the process stops before $p$, the set reachable from the source has all outgoing arcs saturated and all incoming flows zero. Its cut costs the flow value, less than $p$. If the process reaches $p$, remove cycles and extract paths one at a time from the integral flow. This proves the criterion. The strict integer rounding matters when $ms\theta-b_0$ is integral.

Under B1 failure, (258) requires such paths for **every** choice of graph data whenever the same bound on $D$ and the clipping and deletion estimates apply to every switched source. The path criterion is a finite test of the proposed graph. It does not establish a universal path obstruction independently of the B1 gap.
