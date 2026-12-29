### Removing every doubled pair from the block test

For each fixed $\alpha>0$ and $k\ge3$, failure of A1 implies the following at infinitely many lengths $n$. Write $g=r_k(n)$. There are a power of two $D\to\infty$, $B\le(\log n)^\alpha$, and $c=c(k,\alpha)>0$ such that for every maximum and every positive odd $q\le n/(B\log\log n)$ there is a set $T\subset[1,2B]$ of integer magnitudes satisfying:

* No two distinct members have ratio $a/b$ with integers $1\le a,b\le D$. In particular no $t,2t$ occur.
* The same $T$ works for every maximum and $q$. Even a prescribed set of up to $D^2$ magnitudes can be avoided in choosing $T$.
* The source tuples with all consecutive second differences in $\pm qT$ have at least $cg$ disjoint supports, allowing repeated entries. For triples the sum over $t\in T$ of the individual site cover numbers at absolute defect $qt$ is at least $cDg$.

**Shortening the mesh.** Put $\beta=\alpha/10$. A1 failure forces a fixed positive log density drop on infinitely many sparse mesh blocks below. Divide each such block into a fixed number $J>2K/\beta$ of nearly equal integer subintervals, where $K=8k+8$. Some subinterval has at least $1/J$ of the original drop by telescoping. At its left length $n$ let $D$ be the ratio of its endpoint lengths. Then $D\to\infty$, $D\le(\log n)^\beta$ eventually, and $\eta=1-r_k(Dn)/(Dg)$ is bounded below by a positive constant along the selected sequence. The constant can depend on the fixed failure margin (for fixed $k$).

**Choosing representatives.** Independently choose $z_i$ uniform in $\{0,\ldots,B-1\}$ for $0\le i<D$, with $B=16D^6$. Put $b_i=i+Dz_i$. Index the nonconstant modular triples $(i,j,l)$ with $i+l\equiv2j\bmod D$ up to endpoint reversal. There are at most $D^2$ indices. For each form
$$
 t_{ijl}=(b_i+b_l-2b_j)/D .
$$
The coefficient vector in the independent variables is $e_i+e_l-2e_j$. It has a unique negative entry and positive entries summing to two. Positive proportionality therefore forces the same index. Negative proportionality could only exchange two repeated-endpoint triples, since both vectors would need just one positive entry. In that case the two integer forms are exact negatives. Identify these pairs before taking absolute values.

For each remaining form forbid zero and either sign of each prescribed magnitude. Between distinct remaining forms forbid $a t=\pm b t'$ for $1\le a,b\le D$. Each forbidden equation has probability at most $1/B$ by conditioning on all but one variable with nonzero coefficient. There are at most $D^2(1+2D^2)+2D^6<B$ equations, so some choice avoids them all. The resulting absolute values give $T$. Each magnitude represents at most two modular triples up to endpoint reversal. Also $B\le(\log n)^\alpha$ eventually.

**Physical payment.** Use the join $Dx+qb_i$ from the block argument below after trimming the last $qB$ sites of the interval. Any free physical remainder requires at least $D(\eta g-r_k(qB))$ deletions. A nonconstant modular row sequence has nonconstant consecutive modular triples, so every source second difference belongs to $\pm qT$. The same source-cover argument gives the disjoint-support conclusion.

For $k=3$ let $C_t$ be a minimum source cover of the absolute defect $qt$ on the original maximum. For each modular triple giving $t$, delete copies of $C_t$ only in its at most three rows. These payments remove every physical progression, whence
$$
 6\sum_{t\in T}|C_t|\ge D(\eta g-r_k(qB)).
$$
The trim is uniformly $o(g)$ as below. This proves both bounds with a sufficiently small common $c$.

This excludes the automatic two-translate obstruction for a pair $t,2t$ within the chosen list. It does not preclude other reasons for large cover numbers. The price is a fixed arbitrarily small power of $\log n$ in place of the earlier subpower coefficient bound. No uniform upper bound contradicting the new test has been established.

**Averaging for triples.** One obtains a bound even after discarding any $D^2$ exceptional magnitudes $F$. With the same random representatives, the successful event above has probability at least $1/2$. On success the sum of $|C_t|$ over the modular triples, counting multiplicity, is at least $D(\eta g-r_3(qB))/3$. Each indexed absolute form takes any specified positive value with probability at most $2/B$. Taking expectations with the success indicator therefore gives
$$
 \sum_{1\le t\le2B,\ t\notin F}|C_t|
 \ge \frac{B}{12D}(\eta g-r_3(qB)).
$$
The repeated-endpoint identification leaves exactly $D(D-1)/2$ forms: for each center there are $D/2$ unordered nonconstant endpoint choices including one repeated choice, and the $D$ repeated choices pair up. [Seeded check](../erdos142-binary-join/ratio_block.py) · [Output](../erdos142-binary-join/ratio_block.log) test the counts, multiplicities, exclusion of the first $D^2$ magnitudes and small ratios through $D=128$.
