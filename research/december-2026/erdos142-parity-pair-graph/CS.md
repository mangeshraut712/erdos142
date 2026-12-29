### CS. A matching formula for same-parity payments in (259)

Return to the original mixed words of BD, with $k\ge4$ and distinct source entries in each word. Repeated words, if present, must be covered separately before using this version. This calculation uses the original heights, without the new shifts of CR.

#### CS.1 · An exact residual cost

Choose heights $J\subseteq H$ to cover rather than cap. Pay local site sets $C_h$ for $h\in J$ and a global set $P_\times$ of opposite-parity pairs. Drop all words they hit. For each remaining word select one unordered pair of even entries and one unordered pair of odd entries. These choices exist because positions two apart differ by the odd physical step in source coordinates, so the first four entries split two and two. Join the two chosen pairs in a bipartite graph $G_\pi$, merging identical edges across all heights. Then
$$
 U_s=\min_{J,C,P_\times}
 \left[s(m-|J|)+\sum_{h\in J}|C_h|+|P_\times|
                  +\min_\pi\nu(G_\pi)\right].                    \tag{469}
$$
Indeed a vertex cover supplies global same-parity pairs meeting all residual words. Conversely, from any feasible same-parity payment choose a paid pair on each word and any eligible pair on its other side. The payment covers this graph. Bipartite matching duality and (260) give equality. For $k=4$ there is no projection choice. For larger $k$ the first four entries alone give a computable upper bound for the inner minimum. Even for four terms the outer choices remain an optimization problem.

#### CS.2 · Four possible neighbors on an injective modulus

Suppose all heights are multiples of an odd $p$ coprime to three, and the common source is injective modulo $p$. Use the first four entries for the graph. For any vertex $\{u,v\}$ orient its four-entry window so $u$ precedes $v$, taking $u<v$. The only possible index pairs are
$$
                    (0,1),\ (2,3),\ (1,2),\ (0,3).              \tag{470}
$$
Distance two is excluded by parity. In each slot $(i,j)$ the modular source progression has step $(v-u)/(j-i)$ modulo $p$, since doubling the sources recovers the physical word modulo $p$. Injectivity determines every entry. Thus the graph has degree at most four, even across all heights. The height for any realized slot is the absolute second difference of the first three entries by alternating row labels.

More precisely the first two slots give edges between adjacent pairs at the two ends of a window. They preserve absolute source gap since positions two apart have the same signed displacement. Orient such edges from slot $(0,1)$ to $(2,3)$ in increasing within-pair order. The last two slots give edges directed from the middle pair to the outside pair. In each of these two subgraphs indegree and outdegree are at most one. For the second subgraph the unordered modular difference changes from $\{\pm t\}$ to $\{\pm3t\}$, so a directed cycle of length $l$ requires $(3^l\pm1)t=0\bmod p$ for one sign. The two subgraphs may interact, and the degree-two statement does not extend to their union.

#### CS.3 · A direct upper test and a necessary matching

For each connected component $D$ write $e_D,o_D$ for its counts of even and odd pair vertices. With $c=\sum_{h\in J}|C_h|+|P_\times|$, the fixed first-four graph gives
$$
 U_s\le s(m-|J|)+c+\nu(G)
 \le s(m-|J|)+c+
       \tfrac12\sum_D(e_D+o_D-|e_D-o_D|).                       \tag{471}
$$
Paying the smaller side separately on each component proves the second bound. On the BF family where the target in (259) is $ms$, failure of the strict test requires a matching of size at least $s|J|-c$ for **every** such preprocessing. Each matched edge can be witnessed by a word with both of its specified same-parity pairs unused by the other matched words. Other pairs and individual sites need not be disjoint. This is a necessary condition, with no bound yet forcing the matching below demand for genuine optimizers.

[Finite verification](../erdos142-parity-pair-graph/check.py) · [Counts](../erdos142-parity-pair-graph/checks.log). Exhaustive enumeration gives 89 maximum four-term-free sets in total for lengths 6 through 14. Taking first or last representatives modulo 5, 7, 11 and 13 produces 504 nonempty graph instances with multiplicity. The check tests slot uniqueness and compares matching with exhaustive pair covering. Across 1,173 distinct edges summed over instances, merging payments saves 330 compared with one per edge. The largest observed degree is three. These are filtered sources and the savings do not establish (259).

### CX. Paired heights for triples

For $k=3$ the height partition in CV cannot simply be replaced by two adjacent possible heights per triple on the basis of freeness, residue separation and large disjoint lists.

Use BK.1 and BK.3 with $m=2m_0$, rounding $b_0$ up to even. Take $F$ maximum in $[W]$, dropping one site if needed to make its size even. Pair its members and pair digit vectors differing only at $u_0=2i,2i+1$. For each combination of an $F$ pair and a vector pair choose an independent bit. Let $e(f,u)$ equal it on the first $F$ member and its complement on the second. Use
$$
 X(a,f,u)=aR+E(f,u)+q(2P(u)+{\bf1}_{a=2}(1+2e(f,u))). \tag{489}
$$
Residues modulo $2q$ are fixed. BK.3 still prevents clipping since levels are $O(m_0L_0^{1/2})$.

By BK.2 a putative ordinary triple has common $f$, digit vectors $u-v,u,u+v$ and constant or consecutive block labels. Consecutive labels give odd defect divided by $q$. Constant labels give $4P(v)$ except in block 2 where the quotient is
$$
 4P(v)+2(e(f,u-v)+e(f,u+v)-2e(f,u)). \tag{490}
$$
Cancellation for nonzero $v$ requires $P(v)=1$ and a central one between zeros. Then $v$ is a signed unit in digit zero, and one neighbor shares the central bit. Thus all sources are free.

For $0\le t<T=\lfloor m'/2\rfloor$ take $v$ the bits of $t$. List all triples in blocks 0,1,2 with common $f$ and the indicated digit vectors wherever they fit. The positive defect is
$$
 h=q(4t+1+2e(f,u+v)). \tag{491}
$$
Each entire list at $t$ is site-disjoint. Complementation gives exactly half at each height, at least $(1-o(1))G/6$ by BK.3, $G=3|F|\prod b_j$. If $m'$ is odd take the lower half at $t=T$ for the extra packing only. No pair repeats because block roles and residues determine the third site, then the digits determine $t$. Hence the capped cost is $m's$ up to the minimum packing size by BK.2.

Peel the first $T$ lists at degree $\lfloor T/6\rfloor$. Initially there are at least $(1-o(1))TG/3$ triples and at most $TG/6$ disappear. Each block-2 site occurs at most $T$ times so at least $(1/6-o(1))G$ survive. Each bit controls at most four such sites. Thus fixed surviving supports with orders, signs, residues and paired heights admit at least
$$
                    2^{(1/24-o(1))G} \tag{492}
$$
assignments. Every changed surviving bit changes a height. Forgetting height names loses at most $m'!$ with log $o(G)$. Fixed preliminary deletions of $o(G)$ sites and $o(TG)$ pair payments cost only $o(TG)$ triples, preserving (492).

By (285) the sources are smaller than genuine maxima by a factor at least $m_0^{2-o(1)}$. This obstruction does not settle (259). [Check](../erdos142-unsigned-recovery/check.py) verifies eight assignments on 20 supports.
