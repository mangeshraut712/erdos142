### Short divisible defects through almost every site of a genuine maximizer

This dispenses with all assumptions about repeated patterns. Let $A\subset[0,n)$ be a maximum $k$-progression-free set of size $g$, $k\ge3$, and $Y\subset A$ injective modulo $q$. Take $m\ge1$, $q\le n$, and write
$$
 R=r_3(\lfloor n/(2q)\rfloor),\qquad J=\lceil n/(mq)\rceil.
$$
Assume $R>0$. Write $x=qz_x+y_x$ with $0\le y_x<q$. For each integer $b\ge1$ form a hypergraph on $Y$. Its edges in increasing residue order have residues in ordinary $k$-term progression, all $z_x$ in the same interval $[jm,(j+1)m)$, and all consecutive second differences of the $z_x$ divisible by $b$. Thus the source second differences are $qb t_i$ with $|bt_i|<2m$, not all zero by freeness. Each pair belongs to at most $\binom{k}{2}$ edges even before imposing any height condition, since the pair's slots fix the residue progression.

For an integer $T\ge1$, strip sites of degree less than $T$ until none remain. At most
$$
 \frac{8Jbg}{R}\max\{1,(T/(2b))^{1/(k-1)}\}
$$
sites are stripped. This bound applies with the same absolute error starting from **any** subset of $Y$.

**Proof.** The residue product gives $r_k(q)\le g/R$ by placing length-$q$ winners at spacings $2q$ indexed by a triple-free set. Within one height interval let $U$ be the stripped sites and $u=|U|$. Their induced edge count is at most $Tu$, charging to the first stripped site. Retain sites with
$$
 \{a y_x+c+z_x/b\}<p=1/(4b)
$$
for independent uniform circle variables $a,c$. Any surviving residue progression meets the divisibility condition by consecutive second differences. Each pair survives with probability $p^2$. Further retain sites independently with probability
$$
 t=\min\{1,(1/(2pT))^{1/(k-1)}\}.
$$
Deleting one site per surviving residue progression leaves expected size at least $upt-Tup^2t^k\ge upt/2$, at most $g/R$. Thus the direct bound is
$$
 u\le (8bg/R)\max\{1,(T/(2b))^{1/(k-1)}\}.
$$
Sum over the $J$ intervals.

**At the BF.3 scales.** Take a good $q$ there, $|Y|\ge(1-L^{-2})g$, and put $B=\lfloor R/(JL^4)\rfloor$. Then $J=O(L^{1+\zeta})$, $B=m^{1-o(1)}$ by the digit lower bound for $r_3$, and $B^2>2m$. Use all $B\le b\le2B$ and $T=B$. Only $O(g/L^4)$ sites of $Y$ fail to lie in the resulting core for each $b$. In particular for **every** divisor in that interval a maximal matching in the core has at least
$$
 (|Y|-O(g/L^4))/k
$$
edges, since its leftover sites are independent and hence all stripped if used alone. Here and below a divisor means a required factor of the defect indices.

For triples choose the odd primes in this interval, or any nonempty sublist of them. Outside $O(g/L^2)$ sites of $A$, each site lies in the cores for at least a $1-L^{-2}$ fraction of the list, by double counting. At each such incidence one signed defect $jq$, $0<|j|<2m$, $b\mid j$, occurs through that site in at least $B^2/(4m)$ different triples by pigeonholing the fewer than $4m/B$ signed choices. Distinct primes give different magnitudes since $B^2>2m$. For each fixed site one may retain at least a fifth of the resulting triples with all other sites distinct, since each partner appears at most three times and a greedy choice discards at most five triples including itself.

**Parity limitation.** The identical stripping proof with divisor $2b$ and $T=B$ gives the same order of loss and forces dense families entirely at even indices. The lower bounds for $b$ and $2b$ cannot be subtracted to force odd defects. For odd $j$ the triple would give a crossing at height $|j|q$ by putting its center in the displaced row for positive sign and its endpoints there for negative sign, before any clipping. This proof neither guarantees odd $j$ nor supplies the upper bound in (259).

A [finite grid check](../erdos142-binary-join/local_sieve.py) tests the divisibility implication for three through five slots. It does not verify continuous probabilities or asymptotic claims. See [output](../erdos142-binary-join/local_sieve.log).
