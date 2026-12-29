## A combined cover after switching optimizers

**A strict finite case.** [BM, equation (288)](ERDOS_142.md#bm-a-directed-cut-bound-over-genuine-optimizers) allows the source to change while certifying it remains maximum. At $n=18$, $N=36$, put $C=\{0,1,6,13,14,17\}$. With heights $3,9,15$ and test demand two, the exact combined costs are

| Maximum source | Costs at the three heights | Combined capped cost |
|---|---|---:|
| $C\cup\{4,16\}$ | 3, 2, 2 | 6 |
| $C\cup\{5,8\}$ | 3, 3, 3 | 6 |
| $C\cup\{5,16\}$ | 3, 2, 2 | 5 |

The third source beats the cap although each parent saturates it. Pay the cap two at height 3, site 5 at height 9, site 1 at height 15 and the pair $\{6,13\}$ once. [Exact enumeration](../erdos142-combined-259/switches.log) verifies the ranks and costs.

**Why switching works.** Each ordinary progression in the union of two maximum sets meets both differences. Choose one opposing pair per progression. The resulting bipartite graph must have a perfect matching, since otherwise some group of sites on one side could replace fewer neighbors on the other and improve the maximum. Keep one endpoint per matched pair and forbid selecting both members of any chosen opposing edge. These implications preserve freeness and size. A directed cut implements the implications and charges a shared resource only once. The cut bound still requires a suitable choice of graph at B1 scale.

**A second exact comparison.** [BL](ERDOS_142.md#bl-exchanging-sites-while-preserving-genuine-optimality) gives two maximum sets on 19 sites differing by moving 6 to 0. This preserves the occupancies modulo six, all clipping losses, all individual height costs and the separate costs for internal and crossing words. The combined cost at test demand three drops from nine to eight. Equation (287) bounds the cost by sampling legal replacements and grouping payments triggered by the same event.

**Asymptotic tests.** [BJ](ERDOS_142.md#bj-a-direct-upper-bound-by-removing-low-degree-sites) gives a direct upper bound. After paying for global pairs, repeatedly remove sites in fewer than $d$ remaining rows across heights. Charge each disappearing row to its first removed site. Cover the surviving rows at each height by the less frequent parity, since odd defects use both parities. Equation (279) gives the resulting price. A surviving system with minimum degree $d$ satisfies the linear dimension bound (281).

[BK](ERDOS_142.md#bk-identical-joint-residues-can-give-opposite-combined-costs) constructs two unbounded families of triple-free sources with identical residues modulo $2q$ and no clipping. One has zero cost and the other saturates every tested height at the same demand based on their size. Both use maximum sets as seeds. Equation (285) proves that the constructed sources themselves fall short of the final rank. They demonstrate a limitation of the residue data.

**Unresolved.** The finite demands above are chosen tests. None of these arguments proves a cost strictly below (259)'s threshold for some genuine maximum at every hypothetical B1 length.

**Demand check.** The [integer packing audit](../erdos142-combined-259/saturation.log) found full packings at demand one for all 2,469 maximum triple-free sets at lengths 16–47 tested with heights $3,9,15$, and all 394 maximum four-term-free sets at lengths 26–38 with heights $5,15,25$. It uses the version allowing repeated entries. Here $g\le21$, so $\lceil\delta g/(16k)\rceil=1$ for every $0<\delta\le1$. Thus none of those unmodified instances gives a strict saving at that demand. The lengths have not been shown to satisfy the B1 hypotheses. The [full audit](ERDOS_142.md#combined-cost-search-and-demand-audit) describes the other demands.
