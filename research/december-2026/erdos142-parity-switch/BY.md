### BY. Splitting the new sites by parity

The obstruction in BX can involve arbitrarily many blockers in the abstract omission problem. Here we fix the odd choices separately for two tests. This gives witnesses of at most **two** progressions even when the overlap loss $s$ is large. For triples and four terms every two-progression witness needs an ordinary progression. For longer words one can instead identify an old site of specified parity or a progression inside a single residue class modulo four.

#### BY.1 · Two simultaneous tests

Use physical coordinates in $[N]$, with $r=r_k(N)$. Take free even sets $A,C$ and odd sets $B_0,B_1$ such that $C\cup B_i$ is free. Write
$$
 K=A\cap C,\quad X=A\setminus C,\quad W=C\setminus A,\qquad
 d_i'=r-|C|-|B_i|,\quad J=|A|-|C|-d_0'-d_1'.
$$
Color an even site $2a$ by $a\bmod 2$, and use subscripts for the two color classes of $X,W,K$. Test $i$ starts with $U_i=C\cup B_i\cup X_i$. Tag each of its sites by $i$, so a common physical site can be deleted in just one test. Every progression in $U_i$ meets $X_i$. Call one missing $W$ a terminal. It must be mixed since the even part outside $W$ lies in $A$.

On each nonterminal progression mark **one** of its $W$ sites arbitrarily. Form a family of tagged sets as follows.

* Include each terminal.
* Include the union of any two progressions from different tests marking the same physical site. Keep both tags even at their common site.

Let $D_i\subseteq W$ be the sites marked in test $i$, $I=W\setminus(D_0\cup D_1)$, and let $\tau$ denote minimum hitting size. Then for the resulting family $\mathcal F$,
$$
             \tau(\mathcal F)\ \ge\ J+|I|.                     \tag{361}
$$
Indeed, delete a tagged cover. All surviving progressions have marks, and no mark is now used in both tests. Delete the remaining marks where used, costing at most $|W|-|I|$ across both tests. The two remaining sets are free. The original total size was $2r-d_0'-d_1'+|X|=2r+J+|W|$. Comparison with $2r$ proves (361). The marking can be chosen after seeing both odd sets.

Consequently a maximal disjoint tagged family contains at least $(J+|I|)/(2k)$ witnesses, since its union hits the rest. If disjointness is required on physical sites, collapsing tags gives hitting size at least $(J+|I|)/2$ by lifting both copies of each paid site. Each collapsed witness has at most $2k-1$ sites. Hence there are at least
$$
                 \frac{J+|I|}{2(2k-1)}                          \tag{362}
$$
physically disjoint witnesses. Neither this bound nor (361) divides by a path length.

Let $a_i$ be the minimum cost to hit the terminals in test $i$. Paying for their covers and one tagged copy of each doubly used mark gives
$$
           a_0+a_1+|D_0\cap D_1|\ge J+|I|.                     \tag{363}
$$
In particular counting a mark once in each test overstates its net cost if other sites of $W$ have no mark. One can also use (361) directly to pay for many pairs with a single site away from their marks.

#### BY.2 · The arithmetic of the shared mark

In a mixed progression the step is odd. Consecutive even entries have opposite colors because their physical difference is twice that step. For $k=3,4$ a mixed progression containing a marked $w$ and a new site has exactly two even entries. Thus $w$ has color $1-i$ in test $i$. Two mixed progressions in different tests cannot mark the same $w$. More precisely at a shared mark of color $i$, the progression in test $i$ must be ordinary and contains both a new site and an old optional site of color $i$.

There is a useful one-progression test for every $k$. Delete $W_{1-i}$ in test $i$ at the outset. Together these deletions cost exactly $|W|$. Write $\mathcal R_i$ for the progressions remaining in
$$
                      K\cup W_i\cup X_i\cup B_i.
$$
Then
$$
                \tau(\mathcal R_0)+\tau(\mathcal R_1)\ge J.      \tag{364}
$$
This follows from the same size comparison, with the two covers chosen independently. For each color let $P_i$ be the set of sites of $K_{1-i}$ used by members of $\mathcal R_i$, let $\mathcal E_i$ consist of its ordinary progressions contained in the residue $2i\bmod 4$, and let $T_i$ consist of new sites that are centers of triples with both endpoints in $B_i$ when $k=3$, empty otherwise. We have
$$
          J\le\sum_{i=0}^1\bigl(|P_i|+\tau(\mathcal E_i)+|T_i|\bigr).
                                                                    \tag{365}
$$
In fact an ordinary progression in $\mathcal R_i$ avoiding $P_i$ has all entries of color $i$, and it must meet both $X_i$ and $W_i$ by freeness of $C$ and $A$. A mixed one avoiding $P_i$ can have only one even entry, which must be new. This is precisely the triple case counted by $T_i$. In (365) one may replace $|P_i|$ by the cost of any cover of the progressions meeting $P_i$. In particular opposite-color sites need only be paid where they actually participate.

#### BY.3 · The optimizer scale

Use the even completion $C$ of BV.1 with $A$ a genuine maximum on the even row. In each odd test pay one odd site per original crossing and choose one omission per internal odd label. The choices can differ between tests. The old unions are free and have size $r-d$ in the notation of BU, since the original edges are disjoint. Thus $d_i'=d$, $|A|-|C|=d_0$, and
$$
                   J=d_0-2d=(1/2+o(1))G                         \tag{366}
$$
in BS near equality. For $N$ odd use the longer parity row for $A$, renaming the coordinates by translation of the origin if needed. Equivalently take coordinates $0,\ldots,N-1$ throughout, so even sites have length $\lceil N/2\rceil$.

For example, if the two terminal costs sum to $o(G)$, (363) forces at least $(1/2-o(1))G+|I|$ shared marks for **every** marking. For $k=3,4$ each must have an ordinary witness in its own color test. More strongly, removing the terminal covers from the tagged problem leaves hitting cost at least $J+|I|-a_0-a_1$ for the pairs avoiding those covers, so the disjointness argument of (362) still applies with that numerator. Two ordinary progressions may form a pair. Thus this test cannot by itself certify that many mixed progressions occur among the pairs.

A small cover in (361) or (364) for one choice of rows would contradict near equality. The bounds are conditional necessities. They do not supply that cover, exclude larger halving losses, or establish (259) for identical copies.

#### BY.4 · Free choice of colors and odd cycles

Now take $B_0=B_1=B$. Keep $K\cup B$ in both tests and allow each optional site of $V=X\cup W$ to appear in either test or be discarded. The total size before discards is $2r+J$. For every progression in $A\cup C\cup B$ project as follows, keeping the whole progression as a label.

* An ordinary progression gives an $X,W$ pair.
* A mixed progression with only one optional site gives a compulsory deletion of that site, called a pin.
* Any other mixed progression gives any two of its optional sites.

Every progression has an $X$ site. Ordinary ones also have a $W$ site. There are no ordinary odd progressions. For a projection let $P$ denote its pinned sites and $\Gamma$ its graph of pairs. Write $\operatorname{oct}$ for the fewest vertices to delete to leave a bipartite graph. Then
$$
 J\le \min_\pi \bigl(|P|+\operatorname{oct}(\Gamma-P)\bigr)
    =\text{minimum optional discards permitting two free tests}. \tag{367}
$$
Indeed after these graph deletions color the remaining graph properly and put each site in the test of its color. Every progression loses a site or has two colors, proving feasibility and the lower bound by the rank comparison. Conversely a feasible assignment allows projecting to a discarded optional site whenever there is one, and otherwise to a pair of different colors. For an ordinary progression with both colors some cross pair between $X$ and $W$ has different colors, since the full bipartite graph on its two nonempty parts is connected. Thus the stipulated restriction on ordinary pairs preserves exactness.

For $k=3,4$ every mixed pair consists of even sites of opposite source parity. In a labelled odd cycle there are an odd number of edges within $X$, since there are no $W,W$ edges and the number of transitions between parts is even. Each such edge is a mixed terminal. There are also an odd number of edges joining equal source parities since the number of parity changes is even. Each such edge is ordinary. Thus **every odd cycle uses both a mixed terminal and an ordinary progression containing an equal-parity $X,W$ pair**. At a triple pin the new site can be a center between two odd endpoints. Otherwise for these two lengths a pin requires an even site of $K$ of opposite source parity. For general $k$ the same cycle restrictions hold for a sufficient projection rule that uses a mixed pair from $X$ to an opposite-color optional site whenever possible, and otherwise pins a new site. These extra pins only give an upper test for the discard cost. If there are at least two even entries and no such pair then an even neighbor of the chosen new site in the even subsequence belongs to $K$.

#### BY.5 · Short cycles with physical disjointness

For any of the sufficient rules above give optional sites weight one and common sites of $K\cup B$ weight two. Let $L$ hit the full labels of the pins and the unions of full labels of all simple odd cycles of length at most $2R+1$, $R\ge1$. With $m=|V|\ge1$,
$$
     J\le |L\cap V|+2|L\cap(K\cup B)|+m(m^{1/R}-1).              \tag{368}
$$
Delete the paid sites wherever used and discard every constraint whose label is hit. This leaves no pins or short odd cycles. Apply the ball argument of M.1 to the remaining optional graph. Each radius-$R$ ball is bipartite by the breadth-first tree test. A layer among the first $R$ has size at most $m^{1/R}-1$ times the preceding ball by multiplying the growth ratios. Keep that ball, discard the layer, and repeat in the remaining graph. This separates the retained balls at the cost of the last term. A proper coloring now supplies the two free tests as before. If all odd cycles are hit, the last term can be omitted.

In particular for $J>0$ take $R=\max(1,\lceil\log m/\log(1+J/(4m))\rceil)$. If some set of weight at most $J/4$ hits all pin labels, then there are at least
$$
                     J/(4k(2R+1))                               \tag{369}
$$
short odd cycles disjoint on **all** physical sites and avoiding that set. Indeed add the full unions from a maximal such family to the pin cover in (368). Each costs at most $2k(2R+1)$, and the layer term is at most $J/4$. In BS near equality $m\le2g$, so $R=O((1+g/G)\log(2g))$. The pin alternative matters even if the pair graph has no edges. A proof that both the pins and the cycles admit sufficiently cheap covers for a suitable choice of rows is still missing.
