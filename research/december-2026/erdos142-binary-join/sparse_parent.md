### A bounded-degree obstruction inside a sampled interval

Fix $k\ge3$, put $L=\log\log n$, and let $S_p$ be the independent site sample with rank $R=r_k(S_p)$. If $C_H(n)\ge(1+\delta)r_k(n)$ on an unbounded sequence for fixed $\delta>0$, then for some deterministic dyadic $p\in[H^{-1/(k-1)},1]$ at each length, with probability tending to one there is a set $U\subseteq S_p$ with
$$
 |U|\ge(1+c/L)R,\qquad \max_{x\in U}\deg_U(x)\le L^{4k-2},
$$
where $c>0$ depends only on $k,\delta$. Degrees count all ordinary increasing progressions in the sample induced on $U$. Thus one sufficient test for A1 is to rule out this event with probability bounded away from zero uniformly on the indicated grid for each fixed $c>0$. The test uses the actual rank in the sample. It is not yet established.

**First reduction to a smaller ground set.** Use the conditional thinning argument below with deletion probability $1/2$. At the selected $p$, with high probability $R\ge p r_k(n)/2$ and covering all free subsets of size at least $R/2$ by pools of size at most $(1+\gamma/L)R$ requires at least $\exp(\gamma R/L^2)$ pools for some fixed $\gamma>0$. Decrease $\gamma$ if needed. Exact containment is enough here.

Apply the deterministic covering lemma in the notebook to the **whole interval** at upper price $u=(\log n)^{24k}$ and lower price one. With $M=C_u(n)$, $a=u^{1/(2k)}=(\log n)^{12}$, all free sets lie in pools of size at most $2M$ and log count $O_k(M\log(2a)/a)$. The prime-power comparison at length $\lfloor n/(\log n)^{24k+3}\rfloor$ and the separated digit product give $M\le r_k(n)\exp(O_k(\sqrt L))$ as in the column argument. Since $p\gg_k(\log n)^{-4}$, this log count is $o(R/L^2)$. Intersect each pool with the sample. The resulting pools have size at most $R\exp(O_k(L))$ deterministically on the stated rank event. This avoids assuming any interval growth theorem on a random set.

**Second reduction using only induced edges.** Write $t=\lfloor(1+\gamma/L)R\rfloor+1$. Suppose every $t$-subset of the sample spans at least $R L^{4(k-1)}$ progressions. For any current pool $W$ of size $s\ge t$, sampling $t$ of its sites uniformly gives
$$
 e_k(W)\ge R L^{4(k-1)}\frac{(s)_k}{(t)_k}
 \ge 2^{-k} R L^{4(k-1)}(s/R)^k ,
$$
using falling factorials and $t\le2R$ eventually.

Encode a free target in each initial pool using kept and undecided sites. In each dyadic stage $XR\le s<2XR$, $X=1,2,4,\ldots$, stop if $s<t$. Otherwise take the least index $i\in[1,k]$ such that an undecided site lies in at least
$$
 a_i=(b X L^4)^{i-1}
$$
current edges with exactly $i$ undecided sites, taking the least such site. Here $b>0$ is a sufficiently small constant depending only on $k$. If none exists, every edge has an undecided site by freeness of the kept sites, so $e_k(W)\le2XR k (bXL^4)^{k-1}$, contradicting the lower estimate for $2kb^{k-1}<2^{-k}$. Keep the chosen site if in the target and discard it otherwise.

Index one never gives a keep. At index $i\ge2$ charge each incident edge of that type at a keep to its first eventually discarded member, completing decisions consistently with the target after stopping. Each such edge is charged at most once at that index. Before a recipient's last charge in a stage, all previously charged edges for it at that index are still present and have fewer undecided sites. Least-index priority bounds their number by $\sum_{j<i}a_j$. The last step adds at most $\binom{k}{2}$ by bounded pair multiplicity. Hence the number of keeps per stage is at most
$$
 \sum_{i=2}^k 2XR\left(\binom{k}{2}+\sum_{j<i}a_j\right)/a_i=O_k(R/L^4).
$$
There are at most $2XR$ decisions in the stage. Recording the keep positions, padding by zeros, determines all decisions since discards and the end of each stage are then deterministic. The binomial bound gives log count $O_k((R/L^4)\log(2XL^4))$ per stage. There are $O_k(L)$ stages with $\log X=O_k(L)$. This gives $O_k(R/L^2)$ in total, which by itself does not beat an arbitrary $\gamma$.

**Where the extra saving enters.** Each original pool has mean intersection at most $2pM$. The binomial upper tail above $4pM$ is $\exp(-\Omega(pM))$, uniformly for those pools. Their log count is $o(pM)$, so with high probability **all** starting intersections have size at most $4pM\le R\exp(O_k(\sqrt L))$. Now both the stage count and the maximum $\log(2XL^4)$ are $O_k(\sqrt L)$. The second reduction therefore costs $O_k(R/L^3)=o(R/L^2)$ in log count. Combining the two records contradicts the conditional thinning lower bound, since all terminal pools have size below $t$.

Consequently some $t$-set spans fewer than $RL^{4(k-1)}$ edges. Remove all vertices of degree above $L^{4k-2}$ in that set. At most $kR/L^2$ are removed by the degree sum. Taking $c=\gamma/2$ proves the assertion.

**A further necessary condition.** A maximal disjoint family of progressions in $U$ has size at least $cR/(kL)$, since removing its union leaves a free set. Yet on every such $U$ the average degree is at most a power of $L$. The extremal gap must therefore appear even in a sparse induced family in the sampled interval. The proof does not transfer that family to a set exceeding the rank of the whole interval.

The [finite check](../erdos142-binary-join/sparse_parent.py) verifies the sampling identity and degree trimming on every induced subset at three small lengths for $k=3,4,5$. See [output](../erdos142-binary-join/sparse_parent.log). It does not check the asymptotic entropy comparison.
