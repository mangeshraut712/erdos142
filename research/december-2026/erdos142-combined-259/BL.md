### BL. Exchanging sites while preserving genuine optimality

The models in BK leave a question about maximum sources. Can the strict test actually change between genuine optimizers with identical residue data? It can at finite test demand, even if the individual and separate covering costs are also fixed.

#### BL.1 · One exchange changes the strict test

Take $n=19$, $N=38$, $q=3$, $H=\{3,9,15\}$ and
$$
 A(x)=\{x,2,3,5,12,13,16,17\},\qquad x\in\{0,6\}.
$$
Both are maximum triple-free sets. The sorted residues modulo six are $0,0,1,2,3,4,5,5$ and the occupied clipping losses are $0,2,4$ in both cases. Use all mixed supports including repetitions. Let $B_{a,b}=B(\{a,b\})$ and take test demand three. Since $D\le3$ we may take $\theta=1$ in (260) with $\epsilon=1$.

| $x$ | Individual costs | Internal cost | Crossing cost | $B_{9,15}$ | $B_{3,15}$ | $B_{3,9}$ | $B(H)$ | $U_3$ |
|---:|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 4, 3, 3 | 5 | 5 | 5 | 6 | 6 | 8 | 8 |
| 6 | 4, 3, 3 | 5 | 5 | 6 | 6 | 7 | 9 | 9 |

Here the internal and crossing costs are on $H$. The [exact check](../erdos142-combined-259/swap.py) uses the recurrence in BH.2 on each family and checks all nine-site subsets for an ordinary triple. The [log](../erdos142-combined-259/swap.log) gives the table. In particular (260) implies the strict test succeeds only at $x=0$ among these two choices.

There is a short upper certificate. Pay the cap three at height 3. At each other height pay for sites 2 and 12, and pay once globally for the pair $\{5,16\}$. The cost so far is eight. At $x=0$ all rows are covered. At $x=6$ precisely the support $\{5,6,13\}$ remains at both heights 9 and 15, so a single extra pair $\{5,13\}$ suffices. Testing only the marginal costs in the first three data columns cannot distinguish the two outcomes. This does not assert that three is the B1 demand at length 19.

#### BL.2 · A sufficient bound using independent lists of legal positions

Here is one way to use freedom of choice among maximum sources without assuming that moving a site preserves freeness. Start with $g=r_k(n)$ labelled sites. Give each label a nonempty list of possible positions in $[n]$, disjoint between labels. These may be singleton lists. Restricting a list to its original class modulo $2q$ preserves all joint residue data used in BL.1. Independently sample one position per list with arbitrary prescribed probabilities. Take a fixed family $H$ and a uniform upper bound $D$ on pair multiplicity for the free outcomes, for instance $m=|H|$. Use $\theta$ from (273).

Let $E_i$ be bad events whose avoidance guarantees freeness, for example formation of a specified ordinary progression. Assign each event a set of variables determining it, and write $\Gamma(i)$ for the other events sharing a variable. Suppose there are $0\le z_i<1$ with
$$
        \Pr(E_i)\le z_i\prod_{j\in\Gamma(i)}(1-z_j).              \tag{286}
$$
Choose a retained set $J$, any fixed base payments of cost $b$ on labelled sites at heights and global labelled pairs, and a collection of additional payments $r$, each of unit cost. Specify an event $F_r$ triggering each additional payment. Require that every free assignment is covered on $J$ by the base payments and the payments it triggers. For example group all currently uncovered potential words assigned to one pair into a **single event** that at least one occurs. Let $\Gamma(F_r)$ be all bad events sharing a variable with that trigger. If
$$
 s(m-|J|)+b+
 \sum_r\min\left(1,\frac{\Pr(F_r)}
                         {\prod_{i\in\Gamma(F_r)}(1-z_i)}\right)
 <ms\theta,                                                   \tag{287}
$$
then **some genuine maximum source satisfies (259)** for those parameters. One must use the actual support and clipping rules for the assignment being tested. No common deletion is needed for this version.

**Proof.** For any subfamily $S$ of bad events, denote their joint avoidance by $G_S$. Induct on $|S|$ to get $\Pr(G_S)>0$ and $\Pr(E_i\mid G_S)\le z_i$ for $i\notin S$. The empty case follows from (286). For positivity remove one event and apply the preceding bound to that event. For the conditional estimate split $S$ into neighbors $T$ of $i$ and nonneighbors $U$. If $T$ is empty use independence from the entire nonneighbor family. Otherwise
$$
 \Pr(E_i\mid G_S)\le\frac{\Pr(E_i\mid G_U)}{\Pr(G_T\mid G_U)}
 \le \frac{\Pr(E_i)}{\prod_{j\in T}(1-z_j)}\le z_i .
$$
In the denominator expose the events in $T$ one at a time, conditioning each time on a smaller family. The same splitting with any trigger in place of $E_i$ now bounds its probability conditional on avoiding all bad events by the summand in (287). By linearity of expectation a free outcome has cost strictly below the target. Its $g$ sites are distinct by disjointness of the lists, hence it is maximum. Transport the payments to their real positions and use (253) and (260) to obtain (259).

In BL.1 use a uniform choice from the list $\{0,6\}$ and keep the other labels fixed. There are no bad outcomes. The base cover on $J=\{9,15\}$ costs five, and the one extra pair is triggered with probability $1/2$. The left side of (287) is $3+5+1/2<9$. Charging both remaining rows separately gives nine and misses the strict inequality.

**Open input.** Neither the existence of lists giving (286) and (287) at B1 demand nor a suitable estimate on the trigger probabilities follows from this finite example. The proof checks full optimality through the fixed rank and freeness, which is essential in view of (285).
