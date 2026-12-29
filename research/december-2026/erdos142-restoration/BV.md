### BV. Restoring old sites along directed paths

The probability test (343) pays for all $s$ old sites absent from the proposed maximum. We can instead restore old sites whenever the new ones that displaced them are dropped. This gives an exact finite optimization with the odd row fixed. In the BS near-equality case it forces short paths to conflicting sites even if the maximum has poor overlap with the old row.

#### BV.1 · Two free rows and one matching

Use BU.3 at height one. Pay the $c$ old crossing sites in the odd row and choose one omission per internal odd edge. Call the resulting odd source $B$. Fix any even-row maximum $A$ of size $g$, and put $K=A\cap Y_0$, $X=A\setminus K$. Choose a free completion $C$ of $K$ inside $Y_0$ by omitting one site outside $K$ per internal even edge. This is possible since $K$ is free and the edges are disjoint. Write $W=C\setminus K$. Thus
$$
 |C|=g-d_0,\quad |W|=s,\quad |X|=s+d_0,\qquad
 |C|+|B|=r-d .
$$
Here $2C\cup(2B+1)$ is free and $2A$ is free. The letter $W$ denotes sites, not a price function. The following optimization keeps $K$ and $B$ fixed and allows the even row to vary inside $A\cup C$.

Project each ordinary progression in $A\cup C$ to one pair $xw$ with $x\in X$, $w\in W$ lying on that progression. Both ends exist by freeness. The graph of these pairs has a matching saturating $W$. Indeed for $U\subseteq W$, inserting $U$ into $A$ and removing its neighbors leaves a free set, so $|N(U)|\ge |U|$ by maximal size. The alternating-path argument of BD.1 gives the matching. Fix one, denoting the mate of $w$ by $m(w)\in X$.

Next take every mixed progression in $2(A\cup C)\cup(2B+1)$. Its even sources include an $x\in X$ by freeness of the old union. Choose either a single such $x$ to forbid, a pair $xw$ with $w\in W$, or a pair $xx'$ with another $x'\in X$, using only even sources present on that progression. A singleton is allowed as a sufficient payment even when there are other choices. Call the forbidden vertices pins and the $xx'$ pairs conflicts. Let $H$ be the union of **all** chosen $X$–$W$ pairs, including the ordinary ones. This includes the matching. We do not require any two projected pairs to come from disjoint progressions.

#### BV.2 · An exact deletion formula

On vertex set $X$ put the arcs $x\to m(w)$ for $xw\in H$. Let $R=X\setminus m(W)$ be the $d_0$ roots. For $Z\subseteq X$ delete the vertices in $Z$ and all arcs touching them, and take the vertices reachable from $R\setminus Z$, counting paths of length zero. Let $\kappa$ be the least $|Z|$ for which the reachable set contains neither a pin nor both endpoints of any conflict. Then for fixed projections the largest union obeying their constraints and retaining $K,B$ has size
$$
                 r-d+d_0-\kappa .                               \tag{344}
$$
In particular $\kappa\ge d_0-d$. Minimizing $\kappa$ over projections gives the exact largest free size in the specified family via (344).

**Proof.** For any kept set $T\subseteq X$ avoiding pins and conflicts, retain exactly $W\setminus N_H(T)$ of the old optional sites. This maximizes size for that $T$. The gain over $r-d$ is $|T|-|N_H(T)|$. The matched image of the neighborhood is the union of $T\setminus R$ and the outgoing neighbors outside $T$, denoted by $\partial T$. This follows from the matching arcs, including self-loops. Hence
$$
 |T|-|N_H(T)|=d_0-|R\setminus T|-|\partial T| .                 \tag{345}
$$
Deleting $(R\setminus T)\cup\partial T$ suffices because all surviving paths from roots stay in $T$. The two charges are disjoint since no arc points into $R$. Conversely from any successful $Z$ take $T$ to be the reachable set. Then $R\setminus T$ and $\partial T$ are disjoint subsets of $Z$. This proves (344), and the free rank bounds it by $r$.

For exactness over projections, take a largest free outcome in the specified family. Each ordinary progression has an omitted site in $X$ or $W$. Pair it with a site on the other side of that progression. For a mixed progression, some even source outside $K$ is omitted because $B$ is fixed. If the omitted source is in $X$, use a pin there. If it is in $W$, pair it with any $X$ source on that progression. All constraints respect the outcome. This proves the reverse bound. The matching itself can be arbitrary once the ordinary projection has been chosen.

In particular, any projection and a successful deletion with $|Z|<d_0-d$ would contradict the claimed parent rank. This test charges the boundary of retained choices instead of the entire overlap loss $s$. It is a one-height alternative to (259), not a bound on its identical-source cost.

#### BV.3 · Short conflicts for every overlap

For an integer $L\ge0$ consider two types of witnesses in the directed graph.

* A path of length at most $L$ from a root to a pin.
* Two paths of lengths at most $L$ from roots to the endpoints of one conflict. The roots may be different and the paths may intersect.

Count only the $X$ vertices of the paths as their support. Let $\tau_L$ be the minimum number of vertices hitting every such support. Then
$$
 \tau_L\le\kappa\le\tau_L+\left\lfloor\frac{s}{L+1}\right\rfloor .
                                                                    \tag{346}
$$
The lower bound holds because an untouched witness survives. For the upper bound first remove a minimum hitting set. No short witness remains, since deleting vertices cannot create paths. Recompute shortest directed distances from all remaining roots. The layers of distances $1,\ldots,L+1$ together contain at most $s$ vertices, as none are roots. Delete a smallest layer. All remaining reachable vertices had distance at most $L$ before this last deletion, since distance can increase by at most one per arc from a reachable vertex. They cannot include a pin or both ends of a conflict. This proves (346), including empty layers.

If $b_L$ is the size of any maximal collection of witnesses with pairwise disjoint supports, the union hits every short support. Therefore
$$
 (2L+2)b_L\ge d_0-d-\left\lfloor\frac{s}{L+1}\right\rfloor .      \tag{347}
$$
This disjointness concerns projected vertices in $X$. The underlying progressions can share other sites. The next argument charges the actual progression sites separately.

In BS near equality, (339) gives $d_0-d=G/2+o(G)$ with $G\gg g/\log\log N$. Take $L=\lceil4s/G\rceil$. For **every** choice of $A$, both sets of omissions, projections and matching, one obtains
$$
 L=O(\log\log N),\qquad
 b_L\gg \frac{G^2}{G+s}\gg \frac{g}{(\log\log N)^2}.              \tag{348}
$$
Indeed the layer charge is at most $G/4$, including $s=0$, and $s\le g$. Thus even with no closeness assumption on $A$, a projection with a hitting set of size $o(G)$ for just these short witnesses would exclude this branch. In the special case $s=0$ all roots are isolated in the directed graph, so the problem reduces exactly to hitting the pins and conflicts.

The missing input is an arithmetic construction of a cheap hitting set or a projection with too few short witnesses. The bound counts obstructions that a counterexample would require. It does not show that genuine optimizers cannot supply them.

#### BV.4 · Disjointness on actual progression sites

Keep a separate arc, pin or conflict for **each** progression giving that constraint. Ignore self-loops for paths. For a witness in BV.3 specify the actual progression for every arc and for its terminal pin or conflict. Use the union of these progression sites in $[N]$ as the new support. Ordinary progressions are placed at their even target sites. An arc $x\to m(w)$ charges its own progression through $x,w$, without adding the progression used to define the matching at $w$. This distinction is necessary because the matching will remain fixed.

For every set $D$ meeting all these short supports,
$$
 |D|+\left\lfloor\frac{s}{L+1}\right\rfloor\ge d_0-d.             \tag{349}
$$
**Proof.** Erase the constraints supplied by progressions meeting $D$, keeping all abstract variables for now. Keep the original matching pairs as extra constraints even if their supplying progressions have been erased. They add only self-loops to the directed graph. Thus no short witness survives, since a path can discard loops and each surviving nonloop arc and terminal has an untouched supplying progression. The layer proof gives a successful deletion of at most $\lfloor s/(L+1)\rfloor$ abstract vertices. The counting argument (345) now constructs a union of size at least $r-d+d_0-\lfloor s/(L+1)\rfloor$ obeying all remaining constraints. It need not yet be free. Remove the physical sites in $D$ from that union. Any progression still present would have supplied an unerased constraint and violated it. This leaves a free set and proves (349).

Each short witness charges at most $k(2L+1)$ physical sites. A maximal family disjoint on those sites therefore has at least
$$
 \frac{d_0-d-\lfloor s/(L+1)\rfloor}{k(2L+1)}                   \tag{350}
$$
members. With the choice of $L$ in (348) this again gives $\gg_k g/(\log\log N)^2$ witnesses, now disjoint on the actual supplying progressions across witnesses. This does not require those progressions to be mutually disjoint inside one witness. The matching labels used solely to route paths are not counted. Equation (349) permits a proposed repair to target old sites shared by many conflicts, including odd sites of $B$.
