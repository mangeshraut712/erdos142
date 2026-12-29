### CA. Switching a single maximum by translation

BZ starts with two genuine maxima. Here one maximum suffices. Sites near the boundary can stay fixed even if their translates leave the interval. We first retain all ordinary constraints to get an upper test for (259). We then remove the fixed sites altogether to obtain a stronger necessary path condition under the rank gap. The two versions use different budgets.

#### CA.1 · A finite test retaining the exact rank

Let $A$ be maximum of size $g$ in $[n]$. Fix $t>0$ and $V\subseteq A$ with $V+t\subseteq[n]\setminus A$. Write $F=A\setminus V$. A choice $S\subseteq V$ gives
$$
                  Y(S)=(A\setminus S)\cup(S+t).                \tag{376}
$$
This always has size $g$. In the potential source $A\cup(V+t)$ every ordinary progression uses both a shifted and an old site, since each part is free. Project it to a shifted site $x+t$ and an old site $y$. Require $x\to y$ if $y\in V$, and forbid $x$ if $y\in F$. An arrow means membership of $x$ in $S$ implies membership of $y$. A closed choice avoiding the forbidden indices makes (376) a genuine maximum. Conversely for every free choice one can project using a missing site on each progression, pairing it with any site of the opposite type. This includes $S=\varnothing$, which satisfies every projection.

Filter out $F$ from the mixed rows only. Use the clipped potential rows on $V\cup(V+t)$ at all heights of interest, with the resources of BZ.1. Choose one site per row as witness. An old witness $x$ demands $x\in S$ to dispose of the row, and a shifted witness $y+t$ demands $y\notin S$. Use reflexive reachability. Require payment

* on each row whose old witness reaches a forbidden index,
* on at least one of each two rows whose old witness reaches the index of the other's shifted witness.

With $Q_t$ the least cost of those payments for the chosen data,
$$
 \min_{\substack{S\subseteq V\\Y(S)\ {\rm free}}}
       U_s(Y(S)\setminus F)=\min_{\pi,w} Q_t .                 \tag{377}
$$
Indeed take the closure of all unpaid old demands. The two requirements keep it away from the forbidden indices and the unpaid shifted demands. Conversely project for an optimal switch as above, choosing a missing site on each unpaid row. This proves both inequalities, including when the directed graph has loops. As in (370) a global pair must occur within a single row.

For a common modulus $q$ from BF.3 take $V$ from $A\setminus S_q$, cutting off the last $t$ sites of the interval, and let $t$ be a positive multiple of $q$. **Also freeze any $x$ with $x+t\in A$**. This last precaution costs nothing because both ends of such a pair were in $S_q$ by BF.1. The switched sites have exactly the original distinct residues. For $t\le 4n/(\log\log N)^{1+\zeta}$, the boundary costs $o(\delta g)$ by AZ.4, absorbing the factor four by reducing $\zeta$. Thus $|F|=o(\delta g)$ under the BF hypotheses and the multiplicity bound applies to every filtered outcome, even though it need not apply to the entire union. A strict certificate in (377) below $ms\theta$ gives (259) with this common deletion. For the unfiltered cost one may add at most $m|F|$ by paying those sites locally. In (377) use the **same** $t$ at all heights.

#### CA.2 · A path condition surviving removal of the boundary

For one height $h$ discard $F$ entirely, including from the ordinary constraints. Use the same projections on $V\cup(V+t)$, with no forbidden indices. Make a directed network on $V$ with two extra vertices $\sigma,\omega$. Keep the ordinary arrows. For each potential mixed row add $\sigma\to x$ for an old witness $x$, or $y\to\omega$ for a shifted witness $y+t$. Keep the supplying progressions on all arcs. Let $\lambda$ be the minimum number of indices separating $\sigma$ from $\omega$. If $b$ bounds the number of clipped target sites for any switched subset, then
$$
               \lambda\ge |V|-(r_k(N)+b)/2 .                    \tag{378}
$$
Indeed delete a separating set of indices, removing both options at each. On surviving indices choose the shifted option exactly where reachable from $\sigma$. Any progression involving a deleted index is absent, and every other ordinary arrow or mixed demand is respected. The chosen source is free and its two target copies have no mixed progression. Their size after clipping is at least $2(|V|-\lambda)-b$, proving (378). The source need no longer be maximum. This lower bound does not assume closure persists after restoring $F$.

There are $\lambda$ paths disjoint in their indices. To see this, split each index into an input and an output with unit capacity between them, and give other arcs capacity $|V|+1$. The minimum cut uses only split arcs since deleting every index suffices. Augment along residual paths by integral units until none remain. The reachable cut then has the flow value, and removing cycles and extracting unit paths gives the assertion. The disjointness concerns chosen indices along paths, not every site in the supplying progressions.

#### CA.3 · Three possible absolute second differences

At each $h\in H_q$ now use $t=4h$ in its own network. Use one common $V$ by cutting off the maximum translation and the further suffix needed for the odd copy, so $b=0$. More precisely use zero-based coordinates and keep only $x$ with $2(x+4h_{\max})+h_{\max}<N$, where $h_{\max}=\max H_q$. This still costs $o(\delta g)$ by the preceding boundary estimate. The rank gap gives $\lambda\ge(1-o(1))\delta g$ uniformly, or $(7/8-o(1))\delta g$ after a further common deletion of at most $\delta g/8$.

Consider the trial choice that shifts exactly the odd indices. Call an option active if the trial chooses it. On an ordinary progression project through an inactive site whenever available, and on a mixed row choose an inactive witness whenever possible. A path must leave the set consisting of $\sigma$ and the odd indices. On a leaving ordinary arc the shifted tail and old head are both active. On a leaving initial or final arc the witness is active. Thus the entire supplying progression uses active options. Mark one such arc and an incident path index $x$ in that progression.

Write $u_j$ for the original indices of the active word in progression order, $e_j=u_j\bmod2$ and $v_j=u_j+4he_j$. Each word has distinct original indices. For ordinary words this follows from activity and distinct entries. For mixed words $v_j$ form a modular progression modulo $q$ by the target equation. A zero step would make all $u_j$ equal by injectivity, impossible for a mixed progression of length at least three using only two target copies of one site. Nonzero step gives distinct residues since all positive index distances below $k$ are units.

Write $\Delta^2 u_j=u_j-2u_{j+1}+u_{j+2}$. For every consecutive triple of the marked word,
$$
 |\Delta^2 u_j|=
 \begin{cases}
  8h&\text{ordinary},\\
  3h\text{ or }5h&\text{mixed}.
 \end{cases}                                                    \tag{379}
$$
An ordinary progression of $v_j$ cannot have even step since then all $e_j$ would coincide and the $u_j$ would form a progression in $A$. Hence $\Delta^2 e_j=\pm2$. For mixed progressions $\Delta^2 v_j=\pm h$ by alternating the two target copies. Since $h$ is odd, $e_j$ and $e_{j+2}$ differ, giving $\Delta^2 e_j=\pm1$. Subtraction of $4h\Delta^2 e_j$ proves (379). In particular constant translates of original mixed words cannot supply a marked crossing.

#### CA.4 · Marking distinct pairs at every prescribed height

Take a consecutive triple containing the marked path index on each path. Offer either pair joining that index to one of the other two sites. At each height a given pair is offered by at most two paths since marked indices are distinct. Every path offers two different pairs. Counting incidences gives Hall's condition for distinct representatives, so choose a different pair for each path at that height.

A given pair can be used at **at most nine heights**. Orient its triple so the first member of the ordered pair precedes the second. If adjacent, there are just two possible third residues extending the pair. If at distance two, the midpoint residue is unique since $q$ is odd. Each residue fixes the actual third site in $V$. In each of these three positions the absolute second difference is fixed, giving at most three heights by (379).

Truncate to equal list sizes $b_*$, the smallest path count. Join paths at different heights with the same chosen pair. The maximum degree is eight. Applying (355) to these lists of marked pairs gives at least
$$
                   (1-o(1))b_*/9                               \tag{380}
$$
paths per height with no marked pair repeated anywhere. Here only distinctness of the pairs within each list is needed in the degree calculation. The priority and concentration proof of (355) uses just that degree bound and $\log m=o(b_*)$. Equivalently select one uniformly random path independently within each class of equal pairs. At a fixed height the indicators are independent with means at least $1/9$, so the Bernoulli estimate of BW.3 and a union bound give (380).

Even with the further deletion, $(7/8)/9>1/(16k)$, leaving room for rounding at the original demand for every fixed $k\ge3$. These are paths with distinct **marked** pairs. They need not have disjoint full labels, and their marked triples may be ordinary. This does not give the original mixed-word packing at every height or the strict upper estimate in (259). An upper bound on the separators below (378) for even one translated instance would contradict the gap. A direct test on genuine maxima instead uses (377), retaining the boundary constraints.

#### CA.5 · A switch without preliminary deletions

To keep $F$ in the mixed rows too, use witnesses only outside $F$ and require payment on every row contained in $F$. The proof of (377) now gives the exact minimum of $U_s(Y(S))$ itself. In particular frozen sites need not be charged indiscriminately.

For triples in zero-based coordinates use $n=12$, $N=24$, $H=\{1,3,5\}$ and $s=2$. Take
$$
 A=\{0,1,3,7,8,10\},\quad t=4,\quad S=\{7\},\quad
 Y=\{0,1,3,8,10,11\}.
$$
Both are free and maximum. The finite check excludes all seven-site subsets by testing consecutive gaps on every triple. At each height both sources have local hitting number two. Nevertheless $U_2(A)=6$ and $U_2(Y)=5$. For the latter pay the cap at 1, local site 3 at 3 and 5, and the global pair $\{8,11\}$. At height 3 the only word missing site 3 is $(8,8,11)$, and at 5 it is $(10,8,11)$. To verify the exact costs, attach the resource list of BZ.1 to every actual mixed word. On a nonempty family choose any list and minimize, over its resources, the resource cost plus the recursively computed cost after dropping every list containing that resource. The empty cost is zero and each cover must pay some resource on the chosen list, proving the recurrence. The example uses finite demand two and no injectivity assumption. It illustrates the exact switch test, not the asymptotic path estimate.
