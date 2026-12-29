## An upper bound at the prescribed odd heights

**Partial result for genuine optimizers.** [BD, (253)–(259)](ERDOS_142.md#bd-odd-defects-and-bipartite-matchings) gives a finite upper bound for the rounds in (243). We separate the exact parity constraint from the quantitative estimate needed to contradict B1, following the research plan.

In each mixed word $y_0+y_2-2y_1=\pm h$. At odd $h$, the first and third sites have opposite parity. Fix any global set $P$ of pairs. Discard supports containing a pair in $P$. From each remaining support choose one even and one odd site and join them. Let $c_h(P)$ be the smallest possible maximum matching size over all such choices at height $h$. Then for demand $s$,
$$
 \boxed{\displaystyle
 s R_s\le |P|+\sum_h\min(s,c_h(P)).
 }
$$
Indeed selected words containing a pair in $P$ consume distinct pairs globally. At each height the others project to disjoint edges. Any explicit choices give a valid upper bound. Optimizing the choices gives exactly the minimum number of sites hitting the remaining supports, by bipartite matching duality and choosing one covered site in every projected pair.

**A strict improvement.** Take $A=\{0,1,3,4\}$, maximum triple-free on $[6]$, with $N=12$, heights $1,3,5$ and $s=2$. The empty $P$ gives three as the upper bound for $R_2$. Taking $P=\{\{0,1\}\}$ leaves cover costs $1,2,1$. Thus $2R_2\le5$ and $R_2\le2$. Heights 1 and 3 attain two rounds with supports $\{0,1\},\{3,4\}$ and $\{0,3\},\{1,4\}$ respectively. This example uses the version permitting repeated entries. BD.1 gives a separate improvement with distinct entries.

**What would finish the argument.** For one height on the full clipped set, with no prior deletions and $P=\varnothing$, a projected graph with a vertex cover of size below $\delta g-b_h/2$ would suffice. Delete those sites from both copies. The remaining free set would have size greater than $2g-2\delta g$, contradicting B1. Here $b_h$ counts the clipped occupied sites. For many heights, (259) gives an alternative threshold including global pair costs. For triples on consecutive odd heights the new bounds on pair multiplicity are $3r_3(2M)$ for opposite parity and $2r_3(2M)$ for equal parity.

**Open step.** Neither the required small cover nor (259) has been proved for every exceptional sequence. Equation (253) shows why merely optimizing the choice of pairs cannot by itself supply the missing estimate.
