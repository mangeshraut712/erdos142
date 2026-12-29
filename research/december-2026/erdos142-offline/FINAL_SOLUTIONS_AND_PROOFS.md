# Erdős #142 · Solution and proof status

**29 December 2026 · Open.** No complete asymptotic formula has been established here. This file collects the claims that can currently be defended and the precise steps still missing.

[Research plan](RESEARCH_PLAN.md) · [Full proofs and evidence](ERDOS_142.md) · [Combined cover checks](../erdos142-combined-259/README.md) · [Column checks](../erdos142-columns-259/checks.log) · [Odd heights](../erdos142-odd-2026-12-27/checks.log) · [Pair cover checks](../erdos142-paircover-2026-12-27/checks.log) · [December 26 log](../erdos142-occupancy-2026-12-26/v23.log)

### A single sparse set retains the gain under fresh thinning

Fix $k\ge3$, $L=\log\log n$, and assume $C_H(n)\ge(1+\delta)r_k(n)$ on an unbounded sequence, with $\delta>0$ fixed. Write $r(V)$ for the free rank of $V$ and $M(p)=\mathbb E r(S_p)$ for independent site sampling. There is a deterministic $p\ge(\log n)^{-6}$ at each sufficiently large such length for which the following holds with high probability over $S=S_p$, of rank $R$. There is **one set $U\subseteq S$ chosen before fresh thinning**, with
$$
 (1+c/L)R\le |U|\le(1+O_k(\log L/\sqrt L))R,
 \qquad \Delta_k(U)\le L^{3k-1}.
$$
Here $c>0$ depends on $k,\delta$ and $\Delta_k$ counts maximum internal progression degree. If $S'$ keeps each point of $S$ independently with probability $1/2$, then with conditional probability tending to one
$$
 r(U\cap S')\ge R/2+cR/L,\qquad
 r(S')-r(U\cap S')=o(R/L).
$$
Moreover $r(U)=(1-o(1))R$. This adds a requirement beyond the existence of a sparse excess set. Even after the sparse set is fixed it captures essentially the entire next sampled optimum, to accuracy smaller than the forced gain.

**Select a jump with a controlled following window.** Write $p_i=2^{-i}$ and $f_i=\log(M(p_i)/p_i)$. This sequence is nondecreasing by restriction. Let $i_0$ be the first index with $p_{i_0}\le H^{-1/(k-1)}$. Then $f_{i_0}-f_0\ge\log(1+\delta)$ by the sampled score lower bound. Put $h=\lceil 6\log_2 L\rceil$. Through $i_0+\lfloor L\rfloor+2h$ the total increase is $O_k(\sqrt L)$ by the sampled rank upper comparison with $G=(\log n)^8$ and the polylogarithmic price estimate below. Indeed $p_i G\to\infty$ throughout, and $p_i\ge(\log n)^{-6}$.

Some $i<i_0$ has $f_{i+1}-f_i\ge a/L$ for fixed $a>0$.

Extend the definition to real indices by the same formula. The function is continuous since the expectation is polynomial in the sampling probability, and monotonicity still follows by restriction. Averaging over disjoint intervals of length $h+1$ inside $[i_0,i_0+\lfloor L\rfloor]$ gives a starting point $T$ with $f_{T+h+1}-f_T=O_k(h/\sqrt L)$. Take the last real $t\in[0,T]$ with $f_{t+1}-f_t\ge a/L$. If $t<T$, continuity gives equality and subsequent unit increments starting through $T$ are smaller. Summing up to $h$ such increments and bounding the portion beyond $T$ by the selected window gives $f_{t+h}-f_t=O_k(h/\sqrt L)$, also immediate if $t=T$. Set $p=2^{-t}$.

**Two conditional means.** Write $\theta=2^{-h}$ and let $\mu,\nu$ be the expected ranks after retaining each parent site with probability $1/2,\theta$ respectively, given the parent. Each of $R,\mu,\nu$ changes by at most one per parent bit. Since $M(p)\ge p r_k(n)=n^{1-o(1)}$, bounded differences gives simultaneous errors at most $\theta M(p)/L^2$ from their unconditional means with high probability. Thus for sufficiently small fixed $c>0$,
$$
 \mu\ge R/2+4cR/L,\qquad \nu/\theta\le R(1+O_k(h/\sqrt L)).
$$
For every $W\subseteq S$, deleting one point per surviving progression gives
$|W|-\theta^{k-1} e_k(W)\le\nu/\theta$.
In particular each $2R$-set spans at least $R\theta^{1-k}/2$ edges eventually. Averaging over its size-$2R$ subsets shows that a set of size $s\ge XR$, $X\ge2$, spans at least $(X/2)^k R\theta^{1-k}/2$ edges.

**Cover before thinning.** Apply the first reduction of [the bounded-degree argument](../erdos142-binary-join/sparse_parent.md) with the same price and $a_0=(\log n)^{12}$. Even with $p\ge(\log n)^{-6}$ the initial log count divided by $R$ is at most $\exp(O_k(\sqrt L))\log(2a_0)/(pa_0)=o(L^{-4})$. The same union bound gives starting sizes at most $R\exp(O_k(\sqrt L))$ with high probability.

Use its least-index decision rule on each pool, with thresholds $(XL^4)^{i-1}$ in each dyadic stage $XR\le s<2XR$, $X\ge2$. A stall would give at most $2kXR(XL^4)^{k-1}$ edges, impossible by the preceding lower bound since $\theta^{-1}\ge L^6$. The same charging proof gives $O_k(R/L^4)$ keeps per stage and total log count $O_k(R/L^3)$ across $O_k(\sqrt L)$ stages. Below $2R$ use thresholds $L^{3(i-1)}$ until no decision is possible. At each index $i\ge2$ the charge bound gives at most
$2R(\binom{k}{2}+\sum_{j<i}L^{3(j-1)})/L^{3(i-1)}=O_k(R/L^3)$
keeps. Recording positions among at most $2R$ decisions costs $O_k(R\log L/L^3)$ in log count.

Every terminal pool $W$ has at most $2kR L^{3(k-1)}$ edges since each contains an undecided point. The inequality for $\nu$ gives $|W|\le R(1+O_k(h/\sqrt L))$. Trim points of degree above $L^{3k-1}$ from each pool, losing at most $2k^2R/L^2$ points. Every free set is therefore contained in some trimmed pool up to that many omissions.

**Choose by conditional expectation.** For each trimmed pool the child rank concentrates about its conditional mean within $R/L^{5/4}$, with failure probability at most $2\exp(-\Omega(R/L^{5/2}))$ by bounded differences on at most $2R$ bits. This beats the entire log count above. The full child rank also concentrates within that tolerance by bounded differences on at most $n$ bits. On this simultaneous event a child optimum is covered up to the trimming loss. Consequently the largest pool mean is at least $\mu-2R/L^{5/4}-2k^2R/L^2$. Choose $U$ maximizing that mean before sampling. The same concentration event gives both claimed rank bounds, and the mean is at most $|U|/2$, giving the size lower bound.

Finally, for a maximal disjoint family of $m$ progressions in $U$, the mean is at most $|U|/2-2^{-k}m$ since each fully retained member costs a deletion. Hence $m=O_k(Rh/\sqrt L)$. Removing their union leaves a free set, proving the last claim. Whether such a set can be excluded uniformly remains open.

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

### A1 failure forces separated near-maximal families in a sampled interval

Fix $k\ge3$, write $L=\log\log n$, and let $S_p$ include each site of $[0,n)$ independently with probability $p$. Put $M(p)=\mathbb E r(S_p)$ where $r$ is the free rank at this $k$. Suppose $C_H(n)\ge(1+\delta)r([0,n))$ along a sequence for fixed $\delta>0$. Let $0<\lambda\le1/2$ be fixed or vary with $n$, with $\lambda\ge L^{-A}$ for any fixed $A>0$.

There exists a deterministic $p\in[H^{-1/(k-1)},1]$ at each such length such that with probability tending to one, the parent $S_p$ of rank $R$ contains a family of at least
$$
 \exp(c\lambda R/L^2)
$$
inclusion-maximal free sets, each of size at least $(1-\lambda)R$, with each ordered pair of distinct members satisfying
$$
 |F\setminus F'|\ge c\lambda R/L.
$$
Here $c>0$ depends only on $k,\delta$. The families need not consist of exact maximizers. For example $\lambda=1/L$ forces log cardinality of order at least $R/L^3$ and directed separation of order at least $R/L^2$.

**Selecting a step.** The normalized mean $M(p)/p$ is nonincreasing in $p$ by restricting one maximum under independent thinning. At $p_*=H^{-1/(k-1)}$ this ratio is at least $C_H(n)$ by sampling a winner and deleting one point per sampled edge. Start at one and multiply by $1-\lambda$ until first reaching or passing $p_*$ downwards. This takes at most $K_k L/\lambda$ steps for a constant $K_k$, by the definition of $H$. Telescoping log ratios gives a parent probability $p\ge p_*$ with
$$
 M((1-\lambda)p)\ge (1-\lambda)(1+a\lambda/L)M(p)
$$
for a fixed $0<a<1$ depending only on $k,\delta$.

**Conditional thinning.** Given $S_p$, obtain $S'$ by deleting each present site independently with probability $\lambda$. Both ranks differ from their means by at most $a\lambda M(p)/(100L)$ with joint probability $1-o(1)$. Indeed changing one site changes rank by at most one, and $M(p)\ge p r_3(n)=n^{1-o(1)}$. The bounded differences bound is uniform for the indicated $\lambda$. Thus with probability $1-o(1)$ over the parent, the conditional probability is at least $1/2$ that
$$
 r(S')\ge (1-\lambda)R+4b,\qquad b=a\lambda R/(20L).
$$
This follows by averaging the conditional failure probability and applying Markov's inequality. Here $R$ is also $n^{1-o(1)}$ with high probability.

**Forcing separation.** Fix such a parent. Any collection of sets $W_i$ in it with $|W_i|\le R+b$ that covers every free set of size at least $(1-\lambda)R$ up to $b$ omissions (some $i$ has $|F\setminus W_i|\le b$) must have exponential size. Indeed, on the conditional success event some $W_i$ retains at least $(1-\lambda)R+3b$ sites. For a fixed $W_i$ this is at least $2b$ above its mean. The number removed is binomial of mean at most $\lambda(R+b)$, so the lower-tail Chernoff bound gives probability at most $\exp(-b^2/(\lambda R))$ (zero if the required deviation exceeds the mean). Hence there are at least $\tfrac12\exp(b^2/(\lambda R))$ sets in the collection.

To obtain directed separation, greedily list inclusion-maximal free sets of size at least $(1-\lambda)R$ in decreasing size, retaining one if it has more than $b$ sites outside every earlier retained set. Every eligible free set extends to an inclusion-maximal one, so the retained list is a cover as above. By the size order, reverse differences are at least as large as forward differences. Decreasing $c$ absorbs the factor one half. The argument also shows that arbitrary pools slightly larger than rank cannot yield a smaller cover at this scale.

**Sufficient test.** For any one allowed choice of $\lambda$, it would suffice for A1 to show, uniformly over deterministic choices of $p$ on this grid, that with probability at least a fixed positive constant the parent admits $\exp(o(\lambda R/L^2))$ pools of size $R+o(\lambda R/L)$ covering all such free sets with $o(\lambda R/L)$ omissions. The general score containers are controlled by a higher-price optimum rather than this sampled rank to the required precision. The test is unproved. This argument is a necessary consequence of failure, not a proof of A1.

The [finite check](../erdos142-binary-join/thinning_entropy.py) tests directed separation and the implication from a successful child to a large retained intersection on all nonempty parents in nine sites for $k=3,4$. See [output](../erdos142-binary-join/thinning_entropy.log). It does not verify the asymptotic probability estimates.

### Simultaneous ranks of small unions of balanced random layers

Fix $k\ge3$. At every sufficiently large $n$ choose the prices of the isometry argument, now for this $k$, with $L=\log\log n$,
$$
 H(n)\le v<w\le H(n)^2,\quad w/v=\exp(L^{1/3}),\qquad
 C_w(n)=(1+o(1))C_v(n).
$$
The log price averaging proof applies by the all-length price bound in the column argument. Write $C=C_v(n)$, $G=w^{1/(k-1)}$, $D=(w/v)^{1/(4(k-1))}$ and $m=\lceil D^2 v^{1/(k-1)}\rceil$. Partition $[0,n)$ arbitrarily into blocks of at most $m$ sites. Independently in each block assign distinct labels from $[m]$ by a uniform injection. Blocks can be chosen after fixing a price-$v$ winner $A$, before drawing labels. Write $S_J$ for the sites with labels in $J$, $p=|J|/m$, and $r(S)$ for the maximum size of a progression-free subset of $S$.

With probability $1-o(1)$ the following hold simultaneously for all nonempty $J$:
$$
 r(S_J)\le(1+o(1))pC,\qquad
 r(S_J\cap A)=(1+o(1))pC\quad (|J|\le D).
$$
The error is uniform in the fixed partition. In particular one can use blocks given by residues modulo $\lceil n/m\rceil$. Each layer then has at most one point per column. In these random layers and their small unions, even an unrestricted coordinated choice of a free subset gains only $o(pC)$ over repairing the sampled part of a single winner.

**Expectation bounds.** For any fixed set of $j$ sites, the chance that they lie in $S_J$ is at most $p^j$. Indeed within a block the probability for $b$ fixed sites is $(|J|)_b/(m)_b\le p^b$ in falling factorials, and blocks are independent. Put $z=D^{-1/2}$. If $a_j$ counts free $j$-sets in the whole interval, Jensen's inequality and the weighted record estimate in “Small-set counts and the penalized optimum” give
$$
 \mathbb E r(S_J)\log(1+z)
 \le\log\mathbb E (1+z)^{r(S_J)}
 \le\log\sum_j a_j(pz)^j
 \le(1+o(1))pz C_w(n).
$$
The record parameter $1/(pz)$ tends to infinity, is polylogarithmic and is $o(G)$ even at $p=1/m$, since $G/m\sim D^2$. Uniformity follows by taking a worst sequence of $p$. Thus the expected upper bound is $(1+o(1))pC$. For $|J|\le D$, deleting one point per retained progression gives
$$
 \mathbb E r(S_J\cap A)\ge p|A|-p^k e_k(A)\ge pC
$$
because $p^{k-1}v\le D^{-(k-1)}$. In fact $|A|=(1+o(1))C$ by comparing its score at $w$ to $C_w(n)$.

**Simultaneity.** Changing one block changes either rank by at most its size, and the sum of squared block sizes is at most $mn$. The bounded differences inequality with tolerance $C/(m\log n)$ gives total failure probability at most
$$
 4\cdot2^m\exp\big(-2C^2/(m^3 n\log^2 n)\big)=o(1)
$$
since $C\ge r_3(n)=n^{1-o(1)}$ and $m$ is polylogarithmic. This proves both bounds.

**Exact loss identity.** For a successful labeling let $A_i$ be any largest free subset of layer $i$. Define
$$
 E_n=\sum_i |A_i|-\max_{F\text{ free}}\sum_i|F\cap S_{\{i\}}|.
$$
Then $E_n=C-r_k(n)+o(C)$. More informatively, for every $|J|\le D$ the analogous loss when jointly optimizing those layers is $o(\sum_{i\in J}|A_i|)$ uniformly, because the singleton ranks add to $(1+o(1))pC$. The joint maximum can reoptimize each layer. No statement about the union of arbitrarily preselected $A_i$ is needed. A1 failure would thus force a positive relative loss on the full list despite vanishing relative losses for every small sublist. The identity alone restates the unresolved rank gap. A quantitative extension from small to large unions is missing.

**Distance for coordinated repairs.** In particular take any $g=|A|$ disjoint blocks of exactly $m$ sites each, each containing a different member of $A$, and partition the rest into singletons. This is possible since $mg\le n$ eventually by the score density estimate when $k=3$. For general $k$ this corollary assumes $mg\le n$ and requires no additional hypothesis for the main theorem. Pick one uniform site independently per full block. With high probability the maximum number of these $g$ choices one can keep in any free repair is $(1+o(1))g/m$. Indeed the choices have the first-label law on the full blocks, and all the sampled sites from $A$ are among them. The same holds for every label simultaneously. The upper bound remains valid if one allows arbitrary additions. This concerns free repairs, a stricter requirement than bounded internal degree.

**Compression of possible repairs.** For a fixed list of $b$ disjoint full blocks and uniform representatives, the number of assignments agreeing on at least $j$ blocks with some free set (meaning those $j$ representatives lie in it) is at most
$$
 m^b\exp\big((1+o(1))z C_w(n)/m-j\log(1+z)\big).
$$
This follows from the same exponential moment at $p=1/m$ by Markov's inequality. It controls coordinated choices by counting them all, without forcing the count to be zero.

The [finite check](../erdos142-binary-join/layer_rank.py) exhausts label permutations on three blocks of size three for the containment and moment inequalities at $k=3,4$. See [output](../erdos142-binary-join/layer_rank.log). The asymptotic record and concentration estimates are separate.

### Joint insertions and a distance bound for column repairs at every fixed length

Fix $k\ge3$ and $0<\alpha\le1$. There are constants $c_k>0$ and an integer $m=m(k,\alpha)$ such that the following holds for large $n$. One can choose $H(n)\le v<w\le H(n)^2$ with
$$
 w/v=\exp(c_k\sqrt{\log\log n}),\qquad C_w(n)\le2C_v(n).
$$
For every price-$v$ maximizer $A$, writing $g=|A|$, the following statements hold for every $U\subseteq A$ with $|U|\ge\alpha g$.

* At least $\Omega_{k,\alpha}(n)$ sites outside $A$ each belong to $\lfloor\sqrt{vw}\rfloor$ length-$k$ progressions with both endpoints in $U$, disjoint except at that site. The site is interior. The remaining interior positions may require up to $k-3$ additional insertions per progression.
* For all but $o(1)$ of the moduli $q\in[n/(2m),n/m]$, discard the sites of $U$ sharing a residue with another point of $A$, obtaining $U'$. Choose independently and uniformly one representative in $[0,n)$ of each residue in $U'$. With probability $1-\exp(-\Omega_{k,\alpha}(g))$, reaching any set of maximum internal progression degree at most $v$ requires removing or replacing $\Omega_{k,\alpha}(g)$ of those choices, even allowing arbitrary additions. The good moduli are independent of $U$, while the probability statement is for each fixed $U,q$.

**Prices and residues.** The earlier price selection works for every fixed $k$. In the prime-power comparison take $a=\lfloor n/(\log n)^{8k+4}\rfloor$, which gives $C_z(n)\le(1+o(1))nr_k(a)/a$ for $H(n)\le z\le H(n)^2$. The separated product with high digits triple-free bounds the log ratio to $r_k(n)$ by $O_k(\sqrt{\log\log n})$, as in the triple proof below. Averaging log steps gives the stated prices. The degree bound from deleting one site gives $g\le k C_v(n)/(k-1)=o(n)$ by the same comparison and Szemerédi's theorem. This needs no quantitative density hypothesis.

Choose $m$ fixed so $R=r_3(\lfloor m/2\rfloor)\ge 128k/\alpha$. The collision count below is $O(mg^2)$ over the moduli, so except for a vanishing fraction, at most $\alpha g/8$ sites of $A$ are lost. Write $x=qz_x+y_x$ with $0\le y_x<q$. We have $C_w(q)\le 2g/R$ by copying a winner at spacings $2q$ with high digits triple-free.

**Many disjoint completions at a single site.** Put $T=\lfloor\sqrt{vw}\rfloor$. Call a member of $U'$ bad if none of the other sites in its residue class has the first stated property with endpoints in $U'$. Partition the bad sites by $z_x\bmod(k-1)$ and project each class to its residues. Every increasing residue progression $y_0,\ldots,y_{k-1}$ lifts by using the original endpoints and interpolating the quotient digits linearly. This gives integer digits by the partition. The physical progression is nonconstant, possibly decreasing, and inside the interval. Distinct slots have distinct residues.

If no interior entry moves, the progression is in $A$, costing at most $vg/k$ such rows in total. Otherwise charge the row to one moved slot $i$ and its new site $b$. This site is outside $A$ by injectivity at the original site. At any fixed $b,i$ fewer than $T$ rows can be chosen disjoint off $b$ by badness. A maximal such collection hits every row off $b$ in at most $(k-1)T$ points. For each other point there are at most $k-1$ choices of its slot, and then the two physical values specify the whole ordered progression. Its residues recover the original sources uniquely. Thus at most $(k-1)^2T$ rows are charged per $b,i$. Each root has at most $2m+1$ representatives, so the total projected edge count is $O_{k,m}((v+T)g)=o(wg)$. Summing the projected scores bounds the bad count by $2(k-1)g/R+o(g)$. At least $\alpha g/2$ roots succeed for every good modulus. Some root therefore succeeds at $\Omega_{k,\alpha}(n)$ moduli. Each target can recur at most $2m$ times for that root by counting nonzero quotients of its difference from the root, proving the first assertion.

**A bounded-degree test for repairs.** On the projections of all of $U'$ in the same partition, take maximal families of residue progressions of maximum degree $K=\lfloor w/2\rfloor$, forbidding rows whose original sites already form a progression in residue order. On the union of unsaturated vertices the cell progression count is at most $K g/k+vg/k$ by maximality. More precisely, for $u$ unsaturated vertices the bound is $Ku/k+vg/k$. Evaluating the score as before gives
$$
 (1-K/(kw))u\le2(k-1)g/R+vg/(kw).
$$
Hence at least $\alpha g/2$ vertices are saturated and at least $\alpha gK/(2k)$ rows selected. Fix their interpolated physical progressions before choosing representatives. These progressions are distinct, since their residues determine the increasing residue row up to reversal.

Let $Z$ count selected progressions realized by the random choices. Its expectation is at least $a gK$ with $a=\alpha/(2k(2m+1)^k)$. Changing one choice affects at most $K$ rows, so the bounded differences inequality gives
$$
 \Pr(Z<agK/2)\le\exp(-a^2g/2).
$$
Removing or replacing $d$ choices kills at most $dK$ of these progressions. The surviving unchanged sites in any final set of maximum degree $v$ span at most $vg/k$ progressions, even if other sites are added. Since $v/K\to0$, we need $d\ge ag/4$ eventually.

**Limit.** The random choices range over a fixed number of alternatives per column. A highly coordinated assignment can be exceptional, as the original source itself demonstrates. The bound does not preclude a free assignment or prove A1. For $k>3$ the first statement is about joint insertions, not the cost of inserting a single hole.

The [finite check](../erdos142-binary-join/column_repairs.py) verifies both directions of interpolation and exact mean counts in small representative boxes for $3\le k\le7$. See [output](../erdos142-binary-join/column_repairs.log). The general concentration and score estimates are analytic.

### Many popular integer midpoints after arbitrary positive-fraction retention

For triples there is a price $H(n)\le v\le H(n)^2$ and an absolute $c>0$ such that, writing $L=\log\log n$, $T=v\exp(c\sqrt L)$, the following holds for every price-$v$ maximizer $A$ of size $g$. For **every** $U\subseteq A$ with $|U|\ge\alpha g$, where
$$
 \exp(-c\sqrt L/2)\le\alpha\le1,
$$
at least
$$
 n\alpha\exp\big(-O(\sqrt{\log(2/\alpha)})\big)
$$
distinct integers outside $A$ are midpoints of at least $T$ unordered pairs of distinct elements of $U$. At each midpoint these pairs are automatically disjoint. In particular every fixed positive retained fraction gives a positive fraction of the ambient interval. This improves the deletion range of the isometry estimate at a different selected price.

**Parameters.** Use the price selection of the insertion gap argument below with $w/v=\exp(c_0\sqrt L)$ and $C_w(n)\le2C_v(n)$, and take $c=c_0/4$. Choose an integer $m\ge4$ with
$$
 R=r_3(\lfloor m/2\rfloor)\ge64/\alpha,\qquad
 m\le\alpha^{-1}\exp(O(\sqrt{\log(2/\alpha)})).
$$
This follows by taking the ceiling of the right side with a sufficiently large absolute exponent constant, by the elementary digit bound. Uniformly in the stated range $m\le\exp(c\sqrt L)$ eventually. Thus $(2m+1)T\le w/2$ and $m=o(\log n)$.

Take all integers $q\in[n/(2m),n/m]$ coprime to every prime through $2m$. Their number $Q$ is $\gg n/(m\log(2m))$. Indeed inclusion-exclusion has endpoint error at most $2^{2m+1}=n^{o(1)}$ and the density is $\prod_{p\le2m}(1-1/p)\gg1/\log(2m)$ by the elementary estimate below. For $1\le|t|\le2m$, the signed products $tq$ determine both factors uniquely by taking the full small-prime part of the magnitude.

**Projection.** Call a site spoiled at $q$ if it shares a residue with another site of $A$. The total number of spoiled incidences is at most $2mg^2$, since each difference has at most $2m$ quotients by candidate moduli. This is $o(\alpha gQ)$ by the density bound on $g$ below. In particular at least half the moduli have at most $\alpha g/8$ spoiled sites, independently of $U$.

Fix such a modulus and write $x=qz_x+y_x$, $0\le y_x<q$. Call an unspoiled $x\in U$ bad if **none** of the points $x+tq$ for $1\le|t|\le2m$ in the interval is a midpoint of at least $T$ pairs from $U$. Separate the bad sites by parity of $z_x$ and project each class to its distinct residues.

In either projection every ordinary triple $y_a,y_x,y_b$ centered at $y_x$ gives an integer midpoint
$$
 (a+b)/2=x+q((z_a+z_b)/2-z_x)
$$
inside the original interval. The shift index has magnitude at most $2m$. At index zero there are at most $v$ pairs by optimality of $A$. At each nonzero index there are fewer than $T$ by badness. In fact the index lies in $[-z_x,2m-z_x]$, so the total through the center is at most $(2m+1)T$. The score at price $w$ of each projected class is therefore at least half its size. Packing copies at spacing $2q$ with triple-free high digits gives $RC_w(q)\le C_w(n)\le2g$. Consequently at most $8g/R\le\alpha g/8$ sites are bad across both classes.

**Counting without multiplicity loss.** Each good modulus now has at least $3|U|/4$ successful roots. The mean over roots in $U$ is at least $3Q/8$ successes. For one root all successful moduli yield distinct midpoints by the small-prime factorization, and all are outside $A$ by the unspoiled condition. This gives at least $3Q/8$ distinct holes and the claimed bound after absorbing $\log(2m)$ into the exponential factor.

**Limit.** The conclusion concerns the support of large midpoint representation counts and allows the popular set to depend on $U$. It applies also on any A1 failure sequence by price monotonicity. It does not force an arbitrary repair to hit this support, nor does it exclude fixed score excess.

**Product estimate.** For $z=2m$ put $a=1/\log z$. The finite product $\prod_{p\le z}(1-p^{-1-a})^{-1}$ is at most $1+1/a$ by expanding and comparing to the integral of $x^{-1-a}$. The log of the ratio of $\prod_{p\le z}(1-1/p)^{-1}$ to that product is at most $2a\sum_{p\le z}(\log p)/p=O(1)$ by $1-p^{-a}\le a\log p$. Indeed on each dyadic range $(2^j,2^{j+1}]$ the primes divide the central binomial coefficient of order $2^{j+1}$, so the weighted sum on that range is bounded by $2\log 2$.

The [finite check](../erdos142-binary-join/midpoint_abundance.py) verifies signed-product uniqueness and the midpoint conversion for small parameters. See [output](../erdos142-binary-join/midpoint_abundance.log). It does not test asymptotic density or price selection.

### A half-density bound for low-cost insertions under shifts and reflections

For triples write $V=C_w(n)$ and let $B,C\subset[0,n)$ be arbitrary. For $y\in[0,n)\setminus B$, let $d_B(y)$ count triples completed by $y$ with two members of $B$. Take any integer isometry $f(x)=\pm x+t$ of the line, allowing part of the interval to leave the domain. Write $L_B$ for the holes with $d_B(y)\le T$, and define $L_C$ likewise. Then for $0\le T<w$,
$$
 (1-T/w)\big(|f(C)\cap L_B|+|f^{-1}(B)\cap L_C|\big)
 \le V+(e_3(B)+e_3(C))/w.                                      \tag{I}
$$

**Proof.** Keep $D=f(C)\cap L_B$ and $E=B\cap f(L_C)$. They are disjoint in the interval. Their internal triple counts sum to at most $e_3(C)+e_3(B)$. Every mixed triple has a singleton side. A singleton in $D$ costs at most $T$ triples through it by definition. A singleton in $E$ costs at most $T$ after applying $f^{-1}$ to the whole triple. Evaluating the price-$w$ score of their union proves (I). One can also replace the left side by the sum of $(1-d_B(y)/w)_+$ over holes in $f(C)$ and the analogous inverse sum, by keeping only positive contributions.

**Price selection.** Put $L=\log\log n$. For sufficiently large $n$ choose $H(n)\le v<w\le H(n)^2$ with
$$
 w/v=\exp(L^{1/3}),\qquad C_w(n)/C_v(n)=1+O(L^{-1/6}).
$$
The log variation estimate in the insertion gap proof below is $O(\sqrt L)$ across this interval. Averaging over $\gg L^{2/3}$ consecutive log steps of length $L^{1/3}$ gives the claim. Set $T=\sqrt{vw}$. Thus $T/v\to\infty$ and $T/w\to0$.

**Arbitrary deletion below one half.** Let $A$ be any price-$v$ winner, $g=|A|$, $B=A\setminus X$ and $b=|B|$. Use $C=B$ in (I). Since $e_3(B)\le vg/3$ and $C_v(n)\le g$, the two low counts sum to at most $(1+o(1))g$ uniformly in $X,f$. In particular, under each reflection at most $(1/2+o(1))g$ sites of $B$ map to low holes. Under a shift $t$ this bound holds on average over the two signs.

Fix $0<\eta<1/2$ and assume $b\ge(1/2+\eta)g$. Choose a constant $0<\lambda<1/4$ so small that each end strip of length $h=\lfloor\lambda n\rfloor$ contains at most $\eta g/8$ points of $A$. This is possible uniformly by the restricted score and separated copy estimate below, giving at most $3g/(2r_3(\lfloor n/(2h)\rfloor))$ per strip. For all but $o(h)$ integers $1\le t\le h$ we have $|A\cap(A+t)|\le\eta g/8$, since the sum of these overlaps is at most $g^2/2$ and $g=o(n)$ by the score density bound below. These exceptional shifts can be fixed before $X$ is chosen.

For each remaining $t$, at least $2b-\eta g/2$ signed incidences $(x,\pm)$ with $x\in B$ land in holes of $B$ inside the interval. Subtracting the low counts shows that at least $\eta g$ land in holes with degree above $T$, for all sufficiently large $n$. In fact the same conclusion holds for holes outside the original $A$, since the overlap loss already allowed for the whole of $A$. Summing over $t$ and using at most $g$ representations per target gives at least
$$
 (\eta-o(1))h
$$
distinct holes outside $A$ with more than $v\exp(L^{1/3}/2)$ completions in $B$. Each such hole admits more than $T/5$ pairwise disjoint completing pairs by greedy selection, since a fixed other site has at most three possible partners.

**Scope.** This gives a positive fraction of the ambient interval after any fixed deletion fraction below one half, with the fraction depending on the deletion margin. The holes can depend on the deletion. The argument is unconditional and applies in particular at a fixed A1 excess by price monotonicity. It does not show that a large free subset exists or that a repair has to use these holes.

The [finite check](../erdos142-binary-join/isometry_insertions.py) exhausts ordered subset pairs on six sites at three prices and 36 isometries, verifying the weighted version of (I). See [output](../erdos142-binary-join/isometry_insertions.log). The asymptotic price and density estimates are separate.

### Balanced insertion witnesses after simultaneous deletions

Use the selected triple prices $v,w$, winner $A$, $g=|A|$, good modulus $q$, cleaned set $Y$, and $m,J,R,B$ of the insertion gap argument below. There is a finite collection of records
$$
 (x,z,\{a,b\}),\qquad x,a,b\in Y\text{ distinct},\quad z=x+tq\notin A,
 \quad 0<|t|\le 5m/L,
$$
where $a,b,z$ form an exact triple in the interval. Put $K=\lfloor w/2\rfloor$. For some $D=m^{1-o(1)}K$, the collection has these properties.

* Each root $x$ has at most $D$ records and their total number is $(1-o(1))gD$.
* Each old site occurs in at most $2D$ completing pairs, counting repetitions. Each unordered completing pair occurs at most three times.
* No pair among the three old sites of a record belongs to any ordinary triple in $A$.
* Each retained hole has at least $v\exp(c\sqrt L)$ records for some absolute $c>0$. Each has a unique root.

**Selection.** Use the prime divisors $p\in[B,2B]$ as the cell moduli $b$ below. There are $M\gg B/\log B$ such primes by the prime number theorem. Put $D=MK$. For each prime independently use the cells defined by the short height interval and the class modulo $2p$. Forbid all pairs in ordinary triples of $A$, at most $vg$ pairs by degree control. In each cell take a maximal family of residue triples avoiding these pairs with site degree at most $K$.

For one prime let $U$ be all sites of $Y$ below degree $K$ in this selection. Inside $U$ all cell triples are selected or contain a forbidden pair, by maximality. There are at most $K|U|/3$ of the former and $3vg$ of the latter because two given residues have at most three completions and the source is injective. Evaluate the price-$w$ score on the residues of $U$ separately in each cell. The product bound below gives
$$
 (1-K/(3w))|U|\le 2pJ C_w(q)+3vg/w
 \le 4pJg/R+3vg/w=o(g)
$$
uniformly. Hence almost every site reaches the degree cap for each prime, with the exceptional sites allowed to vary. This uses maximal selection with a degree ceiling, in contrast to stripping to a minimum degree.

From each selected triple create three records by translating each of its sites in turn as in the insertion proof. Zero displacement is excluded by the forbidden pairs. The total is $(1-o(1))gD$. A residue triple cannot recur at another prime since its nonzero height discrepancy is below $4m/J$ in magnitude and $B^2>4m/J$. This gives the pair multiplicity bound. Each occurrence in a selected triple creates one rooted record and two appearances as a partner. All counts therefore obey the stated ceilings.

For a fixed root and prime there are at most $8m/B$ possible holes. No hole can have two roots by injectivity. Discard holes with fewer than $v\exp(c_0\sqrt L/2)$ records, where $c_0$ is the log price increment constant below. This loses at most
$$
 gM(8m/B)v\exp(c_0\sqrt L/2)=o(gD)
$$
by $\log(m/B)\le c_0\sqrt L/3$. All other bounds persist.

**A simultaneous exchange inequality.** Write $N_z$ for the retained count at $z$. Take any $X\subset A$, any subset $S$ of the retained holes and any collection $P$ of unordered old pairs. Count only progressions in $(A\setminus X)\cup S$ with one new site and two old sites whose pair is outside $P$. Their number is at least
$$
 \sum_{z\in S}N_z-2D|X|-3|P|.
$$
Indeed an old deletion erases at most $2D$ records as a partner. Deleting the root itself does not erase the associated triple. Paying a pair erases at most three. No two surviving records give the same triple since the hole fixes its root and the two partners then determine the residue triple and its unique prime.

Consequently if the new set has maximum internal triple degree at most $v$ and $P$ is empty, then
$$
 \sum_{z\in S}N_z\le (2+o(1))D|X|.
$$
This follows by absorbing $v|S|$ using the minimum retained count. For example a deletion of $o(g)$ sites permits reinsertion of only a vanishing fraction of total record weight, even if the deletion targets the most frequently used partners.

**Many choices remain after deletions.** Fix $0<\lambda<1$. After arbitrary deletion of $X$ and ignoring pairs in $P$, at least
$$
 (1-o(1))g-\frac{2|X|+3|P|/D}{1-\lambda}
$$
roots retain at least $\lambda D$ records. Indeed every root has initial capacity $D$ and the total deficit after charging is at most $o(gD)+2D|X|+3|P|$. At each such root discard holes with fewer than $v\exp(c_0\sqrt L/2)$ surviving records. The same per-root estimate as before loses $o(D)$ records. Each hole accounts for at most $K$ records, since its nonzero translation index has magnitude below $4m/J$ and is divisible by its generating prime, which is therefore unique. Thus every such root still has at least $(\lambda-o(1))M$ heavily blocked choices. Roots can themselves belong to $X$. To count only undeleted roots subtract another $|X|$. In particular a fixed deletion fraction below one third leaves a positive fraction of undeleted roots with this property for sufficiently small fixed $\lambda$ and $|P|=o(gD)$.

**Limit.** This controls weighted insertions among these holes only. A repair can avoid them or select one low-weight option per root. The estimate alone gives no lower bound on the size of a progression-free subset of $A$ and does not prove A1.

The [finite test](../erdos142-binary-join/balanced_insertions.py) checks the record accounting on a two-prime example with 12 records over all deletion subsets and zero or one pair payment. The [output](../erdos142-binary-join/balanced_insertions.log) includes repeated payment choices. This tests the charging rules only.

### A large insertion gap on residue classes of a genuine score maximizer

For triples put $L=\log\log n$ and use the price $H(n)$ from A1. There are absolute constants $c,\beta>0$ such that for every sufficiently large $n$ one can choose $H(n)\le v\le H(n)^2$ with the following property. Set $m=\lfloor(\log n)^\beta\rfloor$. For every maximizer $A$ of $C_v(n)$, all but a vanishing fraction of the integers $q\in[n/(2m),n/m]$ have the following property, with exceptions allowed to depend on $A$.

For all but $o(|A|)$ sites $x\in A$ there are at least $m^{1-o(1)}$ distinct holes $x+tq\in[0,n)\setminus A$ with $0<|t|\le 5m/L$, each completing at least
$$
 v\exp(c\sqrt L)
$$
distinct triples with two points of $A\setminus\{x\}$. At fixed good $q$ the counted holes for different retained $x$ are disjoint. Every occupied point has degree at most $v$ by deletion optimality. If A1 fails for triples, the same winners on the failure sequence have $C_v(n)\ge(1+\delta)r_3(n)$ for fixed $\delta>0$ by monotonicity.

**Selecting the price.** Uniformly for $H(n)\le z\le H(n)^2$,
$$
 r_3(n)\le C_z(n)\le r_3(n)\exp(O(\sqrt L)).
$$
Indeed use the prime-power comparison in the sparse test at $a=\lfloor n/(\log n)^{20}\rfloor$, since $z\log n=O((\log n)^{17})$. The separated digit product gives $r_3(n)\ge r_3(a)r_3(\lfloor n/(2a)\rfloor)$, and the elementary digit lower bound in the repeated-box argument gives the estimate. Divide the log price interval into consecutive steps $c_0\sqrt L$ discarding a possible final remainder. For sufficiently small fixed $c_0>0$ the total log variation bound implies some step with endpoints $v,w=v\exp(c_0\sqrt L)$ satisfies $C_w(n)\le2C_v(n)$, since $\log H(n)\sim8L$.

**Preparing columns.** Write $g=|A|$. Degree control gives $C_v(n)\le g\le3C_v(n)/2$. In particular $g/n$ is smaller than every fixed inverse power of $\log n$ by the triple density estimate used in AY.4. Each pair of sites collides modulo at most $2m$ candidate moduli by counting quotients of its difference. Thus the averaged proportion of collision participants is $O(m^2g/n)=o(1)$. Remove them at a good modulus. Also trim both ends by $\lceil6n/L\rceil$ sites of the ambient interval. This costs $o(g)$ members since on an interval of length $a$ the restriction has size at most $3C_v(a)/2$, and packing score copies at spacing $2a$ indexed by a triple-free set gives $C_v(n)\ge C_v(a)r_3(\lfloor n/(2a)\rfloor)$. Call the remainder $Y$. For every $x\in Y$ no other member of the original $A$ has its residue.

Write $x=qz_x+y_x$ with $0\le y_x<q$. Put $J=\lceil L\rceil$, $R=r_3(\lfloor m/2\rfloor)$ and $B=\lfloor R/J^3\rfloor$. The same product with high digits at multiples of $2q$ gives $C_w(q)\le C_w(n)/R\le2g/R$. The digit estimate gives $\log(m/B)\le O(\sqrt{\beta L})+O(\log L)$ with absolute constants. Fix $\beta$ small enough that this is below $c_0\sqrt L/3$ eventually.

**Forcing many insertions.** For each integer $B\le b\le2B$ partition $Y$ by
$$
 \left(\lfloor Jz_x/(2m)\rfloor,\ z_x\bmod 2b\right).
$$
There are at most $2bJ$ cells. On each cell take all ordinary triples of the residues $y_x$ and strip vertices of degree below $w/2$ until none remain. If the number of stripped vertices in a cell is $u$, they span at most $wu/2$ triples by charging to the first removed vertex. Thus $u/2\le C_w(q)$, and over all cells at most $8bJg/R=O(g/J^2)$ vertices are stripped. By counting incidences, all but $O(g/J^2)$ sites of $Y$ survive for at least half the values of $b$.

Fix a surviving site and divisor. For a residue triple with ordered sources $a,d,e$ put $h=z_a+z_e-2z_d$. Then $2b\mid h$ and $|h|<4m/J$. Replace the chosen site by its translate by $tq$, where $t=-h$ at an endpoint and $t=h/2$ at the center. This creates a nonconstant exact triple because the residues are distinct. At most $v$ incident triples have $h=0$. Every other translation lies in the interval by trimming, is a hole by injectivity, and has $b\mid t$. There are at most $8m/B$ possible nonzero translations. Different incident residue triples producing the same translation give different completing pairs. Thus some translation gives at least
$$
 (w/2-v)B/(8m)\ge v\exp(c_0\sqrt L/2)
$$
completions eventually. A fixed nonzero $t$ can serve at most $4m/B$ divisors by counting $|t|/b$. The site therefore has at least $B^2/(8m)=m^{1-o(1)}$ such holes, proving the assertion.

**Scope.** This conclusion is unconditional at a selected price. To exclude A1 failure one must still connect this insertion gap to the fixed excess over rank. For the separate (259) route, the triple cap-degree bound and (258) already force $3(X+P)\ge(36-o(1))s\sum_h(1-c_h)$ under B1 on the good list, by the direct rounding inequality. Merely optimizing the coefficients of the preceding rounding test cannot resolve that contradiction without an independent structural estimate.

A [finite check](../erdos142-binary-join/insertion_gap.py) verifies the three translation rules, divisibility and distinctness for small moduli, including even moduli. See [output](../erdos142-binary-join/insertion_gap.log). It does not test the asymptotic estimates.

### An upper bound with no multiplier on the cap cost

Use any feasible fractional cover (579) of the actual labelled rows, with $0\le c_h\le1$, nonnegative local site prices $x_{hu}$ and global pair prices $p_e$. Let $X=\sum x_{hu}$, $P=\sum p_e$, and $U_s$ denote the integral combined cost. For triple supports on the BF injective list,
$$
 U_s\le s\sum_h c_h+3X+\frac{89}{35}P.
$$
In particular a sufficient condition for (259) with full right side is
$$
 3X+\frac{89}{35}P<s\sum_h(1-c_h).
$$
This test uses the original rows without enlarging the common deletion. It is not established for the required optimizers.

**Nested residual rows.** In fact for supports of size at most $k$, take one uniform $u\in[0,1]$. Buy cap $h$ if $u\le c_h$. Otherwise buy every local site with $c_h+kx_{hu'}\ge u$ (here $u'$ denotes the site). Expected site and cap cost is exactly
$$
 s\sum_h c_h+\sum_{h,x}\min(1-c_h,kx_{hx}).
$$
A row $W$ at height $h$ is unpaid on a final interval of length
$$
 r_W=(1-c_h-k\max_{x\in W}x_{hx})_+\le\sum_{e\subset W}p_e,
$$
where pair sums always run over two-element subsets. In particular rows with no paid pair have zero residual. The use of the same threshold at all heights makes the intervals nested.

**Grouping triples.** Assign each positive-residual triple to the earliest of its three pairs in a uniformly random global ordering, independent of $u$. Include zero-price pairs in this ordering. Buy a pair once if any assigned row is unpaid. For each pair $e$ order its incident positive-residual rows by decreasing $r_W$, breaking ties arbitrarily. A row saves its individual unit payment if assigned to $e$ together with any preceding row at $e$ and unpaid. Each such row is counted only once since it has one assigned pair. Two distinct triples at a pair have no other common pair. Here the same three sites cannot realize two centers, since subtracting midpoint equations modulo $q$ would give three times a nonzero residue difference equal to zero. Thus the probability that two specified incident rows choose $e$ is $1/5$, and for three it is $1/7$. By inclusion-exclusion the second row saves with probability $1/5$ conditional on being unpaid, and the third with probability $2/5-1/7=9/35$. For $d_e\le3$ positive-residual rows at $e$, the expected total cost is therefore at most the displayed site and cap cost plus
$$
 \sum_W r_W-\sum_e\left(\tfrac15 r_{e,2}+\tfrac9{35}r_{e,3}\right),
$$
where absent ranks have residual zero. This is an instance-dependent upper bound. For fixed ordering the expected pair cost over $u$ is the sum over pairs of the maximum residual assigned, hence monotone in all residuals. To get a coefficient bound, replace $r_W$ by $\sum_{e\subset W}p_e$ on its positive support only. Each replaced residual at $e$ is at least $p_e$, so the coefficient for $d_e=1,2,3$ is at most $1,9/5,89/35$ respectively. Pairs of degree zero cost nothing. This proves the bound. A realization no more costly than the expectation exists since the choices yield finitely many covers.

**Comparison.** For $k=3$ and three rows per pair, the capped uniform multiplier (581) exceeds three. Here the uniform multiplier is at most three and the cap term is exact in expectation. Even without grouping, the nested threshold gives $s\sum c_h+kX+\sum_e d_ep_e$ for all $k$ by buying a pair for each unpaid row. For large pair multiplicities the harmonic estimate in DY can still be better. The reduction DZ allows a weaker hypothesis if one can modify the source. None of these rounding bounds establishes a fractional saving.

The [finite check](../erdos142-binary-join/nested_cover.py) enumerates the pair orders at one shared pair of degrees one through three and verifies the threshold identities on a six-step grid. See [output](../erdos142-binary-join/nested_cover.log).

### A quadratic bound on the number of distant three-use payments

Keep the full rows and notation of the fourth-triple argument below. The short cycles in DO.1 preclude a uniform strict increase along every transition. For distant pairs a separate count of the three roles improves the cubic estimate.

Fix $0<t\le n$ and put $d_p=(|x-y|-3H)_+$ for $p=\{x,y\}$. Write $F$ for the number of rows, $P=\sum_p P_p$ and $Z$ for total price of three-use pairs whose outer row lies beyond the list. Every pair-only fractional or integral cover with prices at most one satisfies
$$
 3P-F+Z\ \ge\ \frac{5t^2}{8n^2}\sum_{d_p\ge t}P_p .
$$
Thus payment fraction $\lambda$ at distance at least $3H+\theta n$ contributes $5\lambda\theta^2 P/8$ in place of $\lambda\theta^3 P/9$ on the right. The result concerns all rows, without height-specific clipping.

**Proof.** For an interior pair $p$ with $d_p>0$, the forced outer row has its two adjacent pairs of adjusted length at least $3d_p/2$, and its endpoint pair of adjusted length at least $3d_p$. Indeed the actual endpoint distance is at least $3|x-y|-2H$. Conversely a fixed recipient pair $e$ can occur in at most one outer row as endpoints and two as adjacent sites by the residue rules and injectivity of the map to outer rows. Hence the possible incoming adjusted lengths are bounded by $d_e/3,2d_e/3,2d_e/3$.

Use the nondecreasing weight $f(r)=0$ for $r<1$ and $f(r)=(8r^2-3)/5$ otherwise. Then
$$
 f(r)-f(r/3)-2f(2r/3)\ge {\bf1}_{r\ge1}.
$$
Below $3/2$ the child terms vanish. From $3/2$ to just below three the difference is $3/5+8r^2/45$, and from three onward it is $6/5$. In fact $f(r)=r^2$ for $r\ge1$ alone would give no strict gain at large $r$.

Put $w_p=f(d_p/t)$. Multiply each interior outer-row constraint by $w_pP_p$. Charging to recipient pairs as above gives, even with local contributions $L_W$,
$$
 \sum_{p\in I} w_pP_p\le
 \sum_e (w_e-{\bf1}_{d_e\ge t})P_e+
 \sum_{p\in I}w_pP_p L_{W(p)}.
$$
Rearranging bounds the distant price by the weighted noninterior price plus the last local term. In the pair-only case the noninterior price is at most $3P-F+Z$ by summing all constraints, and $w_e\le8n^2/(5t^2)$. This proves the claim. The coefficient $5/8$ is best within the truncated form $ar^2-b$ for this unit-gain argument, since evaluating at one and $3/2$ requires $a-b\ge1$ and $a/4+b\ge1$.

**Cube weights.** The same role count with $w_p=d_p^3$ charges at most $(1/27+2\cdot8/27)w_e=17w_e/27$ to each recipient per unit price. Thus the earlier $1/9$ fraction improves to $10/27$. Neither estimate bounds payments concentrated at short distances or lost through local terms, and neither proves (259).

The [exact check](../erdos142-binary-join/outer_quadratic.py) verifies the weight inequality on a rational grid including the breakpoints and the three-role contraction constant. See [output](../erdos142-binary-join/outer_quadratic.log).

### A fourth triple limits repeated use of distant pairs

Let $A\subset[0,n)$ be injective modulo $q$ with $\gcd(q,6)=1$. Use all source triples with absolute defect an odd positive multiple of $q$ at most $H$, with designated center and unordered endpoints. These are the full families before clipping or height-specific exclusions. A pair occurs in at most three rows, one per center role. For a pair $p$ put
$$
 w_p=(|x-y|-3H)_+^3,\qquad p=\{x,y\}.
$$
Call a pair interior if it occurs three times and the outer triple defined below also belongs to the list. All three-use pairs whose heights are at most $H/3$ are interior.

For any feasible fractional payments in (579) denote pair prices by $P_p$ and write $L_W=c_h+\sum_{x\in W}x_{hx}$ for the local contribution to row $W$ at height $h$. Write $W(p)$ for the outer row. With $I$ the interior pairs one has
$$
 \frac38\sum_{p\in I} w_pP_p
 \le 3\sum_{p\notin I} w_pP_p+
 \frac{27}{8}\sum_{p\in I} w_pP_p L_{W(p)}
$$
when prices are truncated to at most one. In particular, for a pair-only cover, at least $1/9$ of the total cubically weighted payment lies on pairs used at most twice or with outer height beyond the list. This does not assert an unweighted fraction.

**Outer row.** Write $x<y$. Three uses give sites
$$
 u=2x-y+a,\qquad v=2y-x+b,\qquad z=(x+y-c)/2
$$
for signed defects $a,b,c$. Then $u+v-2z=a+b+c$ is an odd multiple of $q$ and cannot be zero. The residues of $u,v,z$ are distinct since $3$ is invertible modulo $q$. The outer row has endpoints $u,v$ and center $z$. Its unordered endpoints recover the original unordered pair modulo $q$ by inverting the matrix with rows $(2,-1),(-1,2)$, of determinant three. Injectivity on $A$ now shows that distinct interior pairs give distinct rows.

**Growth and charging.** For $d=y-x>3H$ the identities
$$
 z-u=3d/2-a-c/2,\qquad v-z=3d/2+b+c/2
$$
give $z-u,v-z\ge 3(d-H)/2$. Thus every pair $e$ in $W(p)$ has $w_e\ge(27/8)w_p$, also trivially true for $d\le3H$. Multiply the covering inequality on $W(p)$ by $(27/8)w_pP_p$. Each pair term is at most $w_eP_e$ since $P_p\le1$. Summing charges each $e$ at most three times by outer-row injectivity, giving the displayed inequality after rearrangement.

**Unweighted consequence for pair-only payments.** Write $F$ for the number of rows, $P=\sum_p P_p$, and $Z$ for the sum of prices of three-use pairs whose outer height exceeds $H$. If a fraction $\lambda$ of payment lies on pairs at distance at least $3H+\theta n$ with $0<\theta<1$, then
$$
 3P-F\ge \lambda\theta^3 P/9-Z.
$$
Indeed $3P-F$ dominates the payment on pairs used at most twice by summing the row inequalities. The total weighted payment is at least $\lambda\theta^3 n^3P$, and each weight is at most $n^3$. This proves the claim. For example equality $3P=F$ and $Z=0$ force every paid pair to have distance at most $3H$.

**Limit.** Height-specific exclusions can remove the outer row, in which case classify the pair as noninterior. A common deletion before constructing all rows poses no problem. No estimate for the boundary term or the local bill on outer rows is supplied for genuine maximizers. This restricts efficient covers and does not prove the upper bound (259).

The [finite check](../erdos142-binary-join/outer_growth.py) tests the row identities and distance growth on five-site inputs with signed defects drawn from six choices each. It found [146 interior rows](../erdos142-binary-join/outer_growth.log). It does not test optimizer structure.

### A sharp factor three for the fractional cap test on triples

Consider the labelled supports of (579), merging duplicate rows. Write $\tau_h$ for the local site cover number, $k$ for an upper bound on support size and $B$ for the largest number of labelled supports containing any given pair. For nonempty supports and $D=\max(k,B)$ the fractional combined cost satisfies
$$
 U_s^{\rm frac}\ge\sum_h\min(s,\tau_h/D).
$$
The same holds for integral cost. At odd heights on the injective BF triple list, $D=3$ suffices. Thus **$3s$ local cover suffices even for fractional saturation**, replacing the earlier sufficient $9s$.

**Constructive proof.** At each height take a maximal family of distinct supports with every site used at most $k$ times. Let $S$ be the sites used exactly $k$ times. All unselected supports meet $S$. At least $|S|$ selected supports meet $S$, by counting the $k|S|$ incidences there. Hence $S$ plus one point of each selected support missing $S$ is a cover of size at most the number selected. There are at least $\tau_h$ selections. Give each weight $1/D$, reducing weights if necessary to cap the total at $s$ per height. Each local site has load at most $k/D$ and each global pair at most $B/D$. Multiplying (579) by these weights and summing proves the claim. For triples a pair has three choices of role, each fixing the remaining residue and therefore the site and height by odd-modulus injectivity.

**Direct rounding check.** At a height with $c_h<1$, divide the site and pair prices by $1-c_h$ and call them $x'_u,p'_e$. Select sites with $x'_u$ at least a common uniform threshold in $[0,1/k]$. A row $W$ remains uncovered with probability
$$
 (1-k\max_{u\in W}x'_u)_+\le\sum_{e\subset W,\ |e|=2}p'_e.
$$
Adding one site for every uncovered row and taking expectations gives $(1-c_h)\tau_h\le k\sum_u x_{hu}+\sum_W\sum_{e\subset W}p_e$, where the inner sum is over pairs. Divide by $D$, add $sc_h$, and sum over heights. Heights with $c_h\ge1$ already pay at least $s$.

**Sharpness for arbitrary sources.** Take $A=\{0,1,13,42,59\}$, $q=11$ and heights $11,33,55$. This triple-free set is injective modulo $q$. At these heights the respective unique supports are $\{0,1,13\},\{0,13,59\},\{0,13,42\}$. All contain $\{0,13\}$. With $s=1$ the combined cost is exactly one while the sum of local cover numbers is three. This shows sharpness of the displayed lower bound, without asserting optimality of the source. [Check](../erdos142-binary-join/cap_degree.py) and [output](../erdos142-binary-join/cap_degree.log) also test the greedy bound on all 1,024 triple families on five sites.

**Implications.** Use $c=3$ for both costs in the fixed-pivot argument below. At $s=\lceil\delta g/48\rceil$ the resulting half-list fractional saturation loses at most $(1/16+o(1))\delta g$ sites. The fixed-coverage iteration pays less than $3s$ per move for both costs. For general $k$ on the separated list where CG.1 applies, $D=\binom{k}{2}$ suffices. In the notation of (258), local covers at least $(3/4-o(1))\delta g$ therefore force fractional saturation whenever $\binom{k}{2}<12k$, i.e. $3\le k\le24$, assuming the stated residual cover bounds at all heights being used. This is a lower bound under B1 failure. It supplies no contrary upper bound in (259).

### Half the list in one move and fixed deletion cost per additional move

Use the triple setting, prime $q$, $I$, $m$, $g$, $L$ and $1\le s=o(g)$ of the dense pivot argument below. Let $c=3$ for integral combined cost and $c=9$ for simultaneous fractional and integral cost. Call an index cheap on the current set if its full site cover number is below $cs$.

**One move.** A triple-free set of size at least $g-cs-o(g/L)$ has full cost on at least $(1/2-o(1))m$ heights. In fact, after the usual cleanup and margin trim, let $U$ be the cheap indices. The original trimmed set works on $m-|U|$ heights by the cover replacement argument below. If $U$ is nonempty put $j=\max U$. For every $l\in U$ use the target
$$
 a_l=|2l-j|.
$$
It is odd and lies between one and $j$. The targets are distinct, since a collision with different inputs would imply $l+l'=j$, impossible by parity. Delete a minimum cover at $j$ and use the common phase move with displacement $jq$. For each $l\in U$ the two-translate argument below gives at least $g/13$ disjoint witnesses of one sign at $2lq$. Carry of that sign gives absolute defect $a_l q$, even when $2l-j<0$. With $u=\max(L^{-2},200s/g)$ the common carry estimate loses at most $200um=o(m)$ requests for one choice of the move. Every other target has at least $9s$ disjoint witnesses. The better set therefore supplies at least $\max(m-|U|,|U|-o(m))$ heights.

At $s=\lceil\delta g/48\rceil$ with $\delta\gg1/L$ and $\delta=o(1)$ the integral version loses at most $(1/16+o(1))\delta g$, strictly below $\delta g/8$. This is a cardinality comparison only. The move changes positions and cannot be treated as an allowed deletion from the optimizer.

**Fixed cost per round.** Fix $0<\epsilon<1$, let $\rho$ be the positive constant in the dense pivot argument and take $r=\lceil2/\rho\rceil+1$. There is a triple-free set of size at least
$$
 g-crs-o_\epsilon(g/L)
$$
with full cost on at least $(1-\epsilon)m$ heights. This conclusion concerns costs. It does not require a matching of size $3s$ at every final noncheap index.

Trim for $r$ moves. At stage $i$ maintain a designated list of indices with disjoint matchings **within each index** of size at least $b_i g$, where $b_0=1/13$, $u=\rho/1000$, $b_{i+1}=ub_i/2$. Begin with an empty list. For all $i\le r$ these thresholds exceed $2cs$ eventually because $r$ is fixed. If fewer than $\epsilon m$ indices are cheap, stop and take the noncheap indices. Otherwise use the dense pivot lemma on the cheap indices to obtain a cheap $j$ and at least $\rho m$ cheap targets $a=2l-j$ with cheap $l$. None is designated. Delete a minimum cover at $j$, costing less than $cs$. Old designated matchings retain at least $b_i g/2$ entries. On the remaining set the $2lq$ cover lower bound is at least
$$
 g-(i+2)cs-o_\epsilon(g/L)-r_3(n+lq)/2=(1/2-o_\epsilon(1))g.
$$
Thus the same sign requests as above and zero carry for old matchings give, for some map, at most $200um$ failed requests in total. Designate all successes. The count grows by at least $\rho m/2$, and all new matchings meet the next threshold. Thus stopping occurs by $r$ rounds, with the claimed loss. This replaces the geometric loss constant for the cost conclusion by one linear in the number of rounds.

**Remaining issue.** The number of rounds still depends on coverage. These estimates neither give almost full coverage within the $\delta g/8$ size allowance at the original demand nor prove an upper bound on genuine optimizers in (259).

The [finite check](../erdos142-binary-join/fixed_pivot.py) verifies the largest-pivot injection and half-list count for every nonempty subset through $m=16$. It does not verify the transfer estimates. See [output](../erdos142-binary-join/fixed_pivot.log).

### Almost all odd heights can be saturated on one near-maximum

For triples, take the same BF.3 prime list as in the one-pivot result below, with $L=\log\log(2n)$, $g=r_3(n)$, $I=\{1,3,\ldots,2m-1\}$ and demand $1\le s=o(g)$. For each fixed $0<\epsilon<1$, all sufficiently large $n$ admit one triple-free $Y\subset[0,n)$ with
$$
 |Y|\ge g-C_\epsilon s-o_\epsilon(g/L)
$$
and at least $(1-\epsilon)m$ indices $a\in I$ with a matching of $3s$ disjoint source triples of absolute defect $aq$ on $Y$. Both combined costs are full on that sublist. In particular by diagonalization one can have $|Y|=(1-o(1))g$ and $(1-o(1))m$ successful heights simultaneously. The loss constant for fixed coverage can be very large.

**Finding a pivot in a dense set.** There is a constant $\rho=\rho(\epsilon)>0$ such that whenever $U\subset I$ has at least $\epsilon m$ members, some $j\in U$ has at least $\rho m$ distinct targets $a=2l-j$ with $j<l<a$ in $U$. To verify this, identify $I$ affinely with $[1,m]$. Choose a fixed $K\ge3$ with $r_3(K)<\epsilon K/4$ by Roth's theorem. For each step $1\le d\le\lfloor\epsilon m/(8K)\rfloor$, among all length-$K$ progressions of step $d$ in $[1,m]$ there are at least $3\epsilon mK/4$ incidences with $U$, as every site outside the two boundary strips of width $Kd$ occurs $K$ times. Hence at least $\epsilon m/2$ progressions contain a triple of $U$. A given triple occurs in at most $K^2$ such progressions over all steps, by fixing the slots of its first two terms. Averaging by the first term proves the claim with $\rho=\epsilon^2/(32K^3)$.

**Choice of thresholds.** Let $r=\lceil 2/\rho\rceil+1$, $u=\rho/1000$, and for $0\le i\le r$ set
$$
 T_i=18\max(s,g/L^2)(4/u)^{r-i}.
$$
Each threshold is $o_\epsilon(g)$. Start with a maximum cleaned for injectivity modulo $q$ and trimmed at both ends by $(r+2)2mq$. This costs $o_\epsilon(g/L)$ by the common carry construction. At stage $i$ call an index good when its current maximum disjoint matching size is at least $T_i$. If fewer than $\epsilon m$ indices have matching size below $T_i/6$, stop. All other indices already have $3s$ witnesses. Otherwise call the indices below $T_i/6$ the set $U$ and choose $j$ and targets as above.

**One improvement.** Delete the vertices of a maximum matching at $j$, fewer than $T_i/2$ vertices. This covers all $jq$ supports. Every old good matching retains at least $T_i/2$ triples. For each target the corresponding $l\in U$ also had a cover of size below $T_i/2$ before deletion. On the remaining set $E$, the absolute defect $2lq$ has cover number at least
$$
 |E|-T_i/2-r_3(n+lq)/2\ge(1/2-o_\epsilon(1))g
$$
by the two-translate argument below, since all previous losses total $o_\epsilon(g)$. Choose a matching of at least $g/13$ triples of one sign for each such input.

Apply the common map $f_j(x)=x+jq(c-\{vx/q+c\})$ with uniform phase $c$ and uniform $v$ modulo the prime $q$ except $j^{-1}$. The image stays free, injective modulo $q$ and within the reserved margins. Ask for carry zero on each old good matching, and carry equal to the sign of the input on each new matching. The latter produces absolute defect $(2l-j)q=aq$. Old matching signs need not agree for zero carry.

For clarity, the common carry tail estimate used here also holds for matching sizes $M\ge g/L^2$ at **fixed** $u$. In the phase interval of length $4u$ specified below the center count has mean $4uM$ and variance at most $4uM+M^2(4u)/q$ before excluding one multiplier. Thus the lower-tail error there is $o_\epsilon(1)$ even at this smaller size. The same bad-increment estimate gives failure probability at most $200u$ for retaining fewer than $uM$ triples. All input sizes meet this condition. Every success reaches $T_{i+1}$ since $uT_i/2\ge T_{i+1}$ and $ug/13\ge T_{i+1}$ eventually.

The old good indices and new targets are disjoint, so there are at most $m$ requests. By expectation one choice loses at most $200um$ of them. Thus the good count at the next threshold grows by at least $\rho m/2$. More than $2/\rho$ moves are impossible. The total loss in moves is at most $\sum_{i<r}T_i/2=O_\epsilon(s+g/L^2)$, proving the size claim.

**Costs and scope.** At each successful height give $3s$ disjoint witnesses weight $1/3$ each. Pair load is at most one across heights by residue injectivity and the three possible roles, and site load at each height is at most one. This certifies the sum of the caps. It also lower-bounds the full-list cost by $(1-\epsilon)ms$. The diagonal assertion follows by taking $\epsilon=1/j$ on successive sufficiently late ranges for which the relative loss is at most $1/j$. This gives no uniform $O(s)$ loss as coverage tends to one. In particular the argument changes the source and does not decide (259) on genuine optimizers.

The [finite check](../erdos142-binary-join/almost_list.py) verifies the pivot count and signed target identities for every subset through $m=14$. It does not test the asymptotic density or probability bounds. See [output](../erdos142-binary-join/almost_list.log).

### A third of the full odd list at the original near-maximum loss

For triples use BF.3 with $\zeta=2$ and a good odd prime $q$ as in the common carry construction. Write $L=\log\log(2n)$, $g=r_3(n)$ and take any positive integer $s=o(g)$. For every sufficiently large $n$ there is a triple-free $Y\subset[0,n)$ with
$$
 |Y|\ge g-9s-o(g/L)
$$
for which **at least $(1/3-o(1))m$ heights** on the same list $q,3q,\ldots,(2m-1)q$ simultaneously have full combined cost on that sublist, both fractional and integral. For the integral assertion alone replace $9s$ by $3s$. This improves the earlier $\sqrt m/500$ conclusion. It does not specify the sublist.

**Preparation.** Put $T=2mq$ and trim a maximum to $[2T,n-2T)$ after residue cleanup as in the earlier saturation argument, losing $o(g/L)$ sites. Denote the result by $A$. Write $I=\{1,3,\ldots,2m-1\}$. Call $l\in I$ expensive if the minimum site cover of all source triples of absolute defect $lq$ on $A$ is at least $9s$ (respectively $3s$). Write $e$ for their number. The set $A$ works on these $e$ heights. Indeed every support is realized in the doubled lift by alternating labels, and a paid pair can occur at at most three heights by residue injectivity and the three choices of role. Replacing a pair by one endpoint at each such height costs at most three times its price. A fractional site cover rounds at threshold one third, losing at most another factor three. Thus after normalizing by the unpaid cap fraction at each height the site-cover bounds force total cost at least the sum of the caps, attained by buying the caps. The argument also applies to the image below.

**One pivot.** If $e<m/3$, choose any nonexpensive $j$ and delete its cover, leaving $E$. For every nonexpensive $l$ the site cover number of absolute defect $2lq$ on $E$ is at least
$$
 |E|-9s-r_3(n+lq)/2\ge (1/2-o(1))g.
$$
Indeed remove also the $lq$ and $2lq$ covers. The remainder and its translate by $lq$ are disjoint by residue injectivity, and their union is free since every mixed triple requires one of those defects. Subdivision bounds $r_3(n+lq)$ by $g+r_3(T)=g+o(g)$. Thus a maximal disjoint matching at $2lq$ has at least $(1/6-o(1))g$ triples. Retain a common sign on at least $g/13$ of them.

**Counting outputs.** Each target $a\in I$ has a unique positive odd input $l\in I$ with
$$
 a\in\{|2l-j|,2l+j\}.
$$
Indeed exactly one of $(a+j)/2,|a-j|/2$ is odd, and it lies in $I$. Each input serves at most two targets. Consequently at least $m-2e$ targets have nonexpensive input.

**Simultaneous transfer.** Take the common modulus map
$$
 r_x=\{vx/q+c\},\qquad f(x)=x+jq(c-r_x)
$$
with $v$ uniform modulo $q$ except $j^{-1}$ and $c$ uniform on the circle. The image is integral, stays in the trimmed allowance, and has distinct residues since $1-jv$ is a unit. An exact image triple would require original defect divisible by $q$ and hence carry in $\{-1,0,1\}$, impossible by freeness and deletion at $jq$. For each target counted above one prescribed sign of carry turns the retained matching's signed defect into absolute defect $aq$. The common carry bound below applies because the phase denominator is $q$, even if $j$ does not divide $2l$.

Take $u=\max(L^{-2},200s/g)=o(1)$. The probability that fewer than $u$ times the matching size transfer is at most $200u$. Each success gives more than $9s$ disjoint witnesses. By expectation a single map loses at most $200um=o(m)$ targets. Taking the better of the original and transformed sources gives at least $\max(e,m-2e-o(m))\ge m/3-o(m)$ heights, as claimed.

**Limit.** The result concerns the capped cost on a sublist. The pivot cover may cost order $s$, and the image need not be a genuine optimizer. The assertion therefore cannot be substituted for an upper bound in (259).

The [finite check](../erdos142-binary-join/whole_list.py) verifies the inverse index formula and counting bound for 98,305 pivot and subset cases through $m=13$. It does not test the asymptotic transfer estimate. See [output](../erdos142-binary-join/whole_list.log).

### A finite logarithmic improvement of the two-sided midpoint bound

In the setting of the chain argument below, with $t\ge1$ and $d=r_3(n)-t$, there are absolute constants $c,C>0$ such that
$$
 W\ge 2t+\frac{ct}{1+\log n}-Cd.
$$
In particular the improvement above two is effective for $d=o(t/\log n)$. No near-equality hypothesis is needed. The endpoint hypothesis is still required.

**Linear control of exceptions.** Use the full endpoint graphs on both sides, one edge for each pair with midpoint on the other side. Put $e=W-2t$, let $u$ count sites with no midpoint representation across both sides, and let $m_*$ count sites with at least two. The total surplus of representations above one on represented sites is $e+u$, so $m_*\le e+u$. Write $E$ for the sum of $|\deg-2|$ in the two endpoint graphs and $h$ for the number of sites with endpoint degree above $K=100$. Then $h\le E/(K-2)$. Among the unrepresented sites of degree at most $K$ on either side an independent subset can be inserted into the other side. Greedy coloring gives
$$
 u\le h+2(K+1)d.
$$

In each graph retain only edges whose midpoint is uniquely represented and has endpoint degree at most $K$ on its own side. Further select a maximal family of exchanges as follows. Each exchange consists of two retained incident edges with labels nonadjacent in the opposite full graph. Across the family all selected labels are distinct and independent. **The common vertices of the exchanges may repeat.** Deleting those vertices and inserting the selected labels gains at least one per exchange by uniqueness and independence. Select separately for each direction, obtaining at most $d$ exchanges per direction. Delete from the retained graphs every edge labeled by a selected label or its neighbor in the corresponding opposite graph. This loses at most $4(K+1)d$ edges in total, by uniqueness of the retained labels.

Let $f$ be the total remaining edge count. Then
$$
 f\ge 2t-u-m_*-h-4(K+1)d.
$$
Every remaining incident edge pair now has adjacent labels by maximality, so the sum of the two wedge counts is at most $W$. For the remaining degrees $r_x$ we have
$$
 E\le \sum_x(r_x-2)^2+2(W-f)\le 4W+8t-8f
 \le 12e+24h+64(K+1)d.
$$
The first inequality uses integrality and the second uses $\sum_x r_x=2f$. Absorption gives $E=O(e_++d)$ where $e_+=\max(e,0)$. Also $u,m_*,W-f=O(e_++d)$. The negative part of $e$ is $O(d)$ by the same displayed inequality after moving the $h$ term to the left.

**Counting chain starts.** Put $B=e_++d$. Sites of full degree different from two have total degree and count $O(B)$ by the bound on $E$. Nonunique and missing centers have total representation count $O(B)$ by the surplus estimate. Thus sites where either regularity fails have total incidence $O(B)$, counting endpoint and center roles together. Mark them and the sites on the $W-f$ deleted edges, including labels. Every fixed-radius enlargement in the site-progression incidence graph still marks $O(B)$ sites, since outside the irregular sites the incidence degree is three.

The local argument below now loses only $O(B)$ additional sites. In detail, outside a fixed neighborhood every incident pair has adjacent labels, and its opposite midpoint $z_x$ is unique as a represented center with a single representing pair. On good vertices the map $x\mapsto z_x$ is injective. The three-for-two exchanges in the chain proof use only sites within bounded distance of their roots. After excluding the irregular neighborhoods, greedily taking roots at mutual incidence distance greater than 20 allows simultaneous exchanges, as no progression meets inserted sites from different exchanges. Each selection rules out only an absolute bounded number of roots (start outside radius 30 of the marked set). Thus at most $O(d)$ roots admit such exchanges. Mark those and their fixed neighborhoods too. The four-cycle and triangle arguments below are both of bounded radius. Consequently outside $O(B)$ exceptions on $C$, $z_x$ is a neighbor and mutual pairs are excluded.

Direct an arrow from each remaining vertex to its other neighbor. On the induced good set indegree is at most one, since an incoming arrow from $x$ to $y$ forces $z_y=x$ by exclusion of mutual pairs for the $z$ map. Whenever two consecutive arrows occur the gaps multiply by $-3$. Cycles are impossible. Every path has at most $2+\log_3 n$ vertices since its nonzero integer gaps have magnitude below $n$. The last vertex of each path points outside the good set, and there are only $O(B)$ such boundary edges by degree control. Hence $t\ll B(1+\log n)$. Combining this with $e\ge-O(d)$ proves the claim.

**Additional constraint for translates.** For $D=C+h_0$, the residue histograms of $C$ and $C+h_0$ modulo $3^j$ differ in $\ell^1$ by $O((j+1)B)$ for every integer $j\ge1$. Indeed all but $O((j+1)B)$ vertices have an outgoing good edge after at least $j$ preceding arrows. Its gap is divisible by $3^j$, so the label has the same residue as the initial vertex of that edge. These labels are distinct by uniqueness of the representing pair and absence of reversed arrows. This gives the required partial bijection. If $3\nmid h_0$, averaging all powers of the shift and using the triangle inequality bounds the distance to the uniform histogram by $O(3^j(j+1)B)$.

The term $Cd$ can dominate at the B1 deletion scale. These are lower bounds for even representations and a necessary residue condition, not the upper bound in (259).

The [finite check](../erdos142-binary-join/midpoint_gap.py) verifies the degree inequality for a greedy subgraph satisfying the wedge condition on 8,020 eligible pairs through length 13. None had $d=0$, so this enumeration gives no direct evidence for the exact-rank gap. See [output](../erdos142-binary-join/midpoint_gap.log).

### Stability at the two-sided midpoint lower bound

Let $C,D$ be disjoint triple-free sets in a common integer interval of length $n$, each of size $t\to\infty$, with $r_3(n)-t=d=o(t)$. Assume every progression in their union has its endpoints in one side and center in the other. Write $W$ for the total number of progressions. If $W\le(2+o(1))t$, then for each fixed $l$, all but $o(t)$ points on each side start a chain of distinct points on that side
$$
 x_0,x_1,\ldots,x_l,\qquad x_{i+2}-x_{i+1}=-3(x_{i+1}-x_i).
$$
Each consecutive pair has midpoint on the other side. In particular absence of such chains at a fixed positive fraction of points forces a fixed positive gap above the coefficient two, for fixed $l$ and $d/t$ sufficiently small.

**Unique centers.** The number $u$ of points of $D$ not centered by any pair in $C$ satisfies $u^2\le d(u+2W)$ by the independent-set insertion bound below. Indeed join two such points if their midpoint is in $C$. An independent set can be inserted into $C$ and has attainable size at least $u^2/(u+2W)$ by random ordering. Thus $u=o(t)$ on either side. Counting the $W$ progressions by center now shows that all but $o(t)$ centers on either side have exactly one representation, and the total number of representations at nonunique centers is $o(t)$.

Form the simple graph $G$ on $C$ with one edge for each uniquely represented center of $D$, labeled by that center. Let $H$ on $D$ contain every pair centered in $C$. Both graphs have $t+o(t)$ edges.

**Degree control.** For fixed large $K$, discard from $G$ every edge whose label has degree above $K$ in $H$, losing $O(t/K)$ edges. Also discard edges meeting vertices of original $G$ degree above $K$. To bound the latter loss, let $S$ be those vertices, $|S|=O(t/K)$. All labels of edges meeting $S$ become individually insertable after removing $S$ from $C$. If their number is $u'$, the same independent-set bound gives
$$
 (u')^2\le(d+|S|)(u'+2W).
$$
Hence the resulting graph $G'$ loses at most $O(t/\sqrt K)+o(t)$ edges.

A pair of incident edges of $G'$ must have adjacent labels in $H$ except for $O_K(d)$ pairs. Otherwise take such a violating pair, delete its common vertex and insert both labels. These exchanges can be combined whenever the deleted vertices are distinct and the inserted labels are distinct and independent in $H$. Greedily selecting one exchange rules out only $O_K(1)$ others, by the degree bounds and injectivity of labels. More than $d$ compatible exchanges contradict rank. Each nonviolating pair uses a distinct edge of $H$, since two distinct edges in a simple graph share at most one vertex. Consequently
$$
 \sum_x\binom{\deg_{G'}x}{2}\le t+o_K(t),
 \qquad \sum_x(\deg_{G'}x-2)^2\le O(t/\sqrt K)+o_K(t).
$$
Here the little-oh terms are for fixed $K$. Sending $K$ to infinity after taking the upper limit in $t$ gives $\sum_x|\deg_G x-2|=o(t)$ by Cauchy–Schwarz and the discarded edge bound. Interchanging sides and restoring the $o(t)$ extra edges gives the analogous assertion for $H$.

**Local structure.** Discard vertices of degree different from two, sites with nonunique or missing center representations, and incidences involving them. This affects only $o(t)$ edges by the degree estimates on both sides. At the remaining degree-two vertices the same bounded-degree exchange argument leaves only $o(t)$ violations of label adjacency. For each good vertex $x$ write $z_x\in C$ for the midpoint of its two labels. We may require $z_x$ to have a unique representation, since exceptional centers account for only $o(t)$ edges of $H$. Thus $x\mapsto z_x$ is injective on these vertices.

All subsequent local assertions may omit $o(t)$ sites at each fixed radius. Formally use the incidence graph of sites and progressions in the union. The exceptional sites have total incidence $o(t)$ by the degree and representation bounds. All remaining sites have degree three, so every fixed neighborhood of the exceptional set still has size $o(t)$.

Write $a,b$ for the neighbors of $x$ in $G$. Then $4z_x=a+2x+b$ and $z_x\ne x$ by freeness. Suppose $z_x$ is not a neighbor. Delete $x,z_x$ and insert the two labels at $x$. Their only mutual conflict is removed. Either label at $z_x$ can also be inserted unless it is adjacent in $H$ to one of the first two. The two labels at $x$ are adjacent to each other, and their only other neighbors in $H$ are the next labels beyond $a,b$ by local label adjacency. Thus if neither third insertion works, $z_x$ is adjacent to both $a,b$, forming a four-cycle. Successful three-for-two exchanges occur at only $o(t)$ roots by the same greedy argument, since all sites used lie at bounded incidence distance and degrees there are bounded. A four-cycle away from exceptions is impossible. Every vertex on it must map under $z$ to a neighbor or the opposite point of that cycle, but the largest vertex cannot be the image of any vertex by the strict averaging formula, contradicting injectivity.

Hence $z_x$ is a neighbor almost everywhere. Two adjacent vertices cannot map to each other. Indeed deleting both then permits insertion of their three incident labels, since the two consecutive conflicts are removed and the outer labels cannot be adjacent unless the label graph has a triangle. In that case the other edge at the first outer label and the other edge at the second outer label coincide. By local label adjacency the original graph also has a triangle. The two averaging equations on a triangle for a mutual pair $x,y$ give its third vertex equal to both $3y-2x$ and $3x-2y$, impossible. As above, successful exchanges cost only $o(t)$ exceptional roots.

Following the neighbor opposite to $z_x$ therefore gives $z_{x_{i+1}}=x_i$ at each step. The averaging formula gives the stated recurrence. The geometric partial sums are distinct, proving the claim.

**Application and limit.** For $C=E,D=E+h$ in the same interval, absence of absolute source defect $h$ (including repeated sites) gives disjointness and the endpoint hypothesis. The progressions counted by $W$ then come from absolute defect $2h$. Thus near equality imposes chains inside $E$ in addition to the earlier distinct-center bound. Neither the absence of these chains nor an upper bound $W\le(2+o(1))t$ is known for the optimizers relevant to (259).

A [finite check](../erdos142-binary-join/midpoint_chain.py) enumerates the three-label exchanges on abstract cycles of lengths four through eight with fixed-point-free permutations of centers, excluding the opposite four-cycle case, and checks the gap recurrence. See [output](../erdos142-binary-join/midpoint_chain.log). This tests the local argument only.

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

### A size barrier for forcing cancellation by a common set of shifts

For the pruned three-box pattern $G$ put $\mathcal C=-(G+G-2G)$, where $2G$ here denotes dilation. An index progression with shift discrepancy in $\mathcal C$ gives an exact physical triple. One possible rank argument would restrict to shifts in a set $E\subset[0,W)$ such that
$$
 E+E-2E\subseteq\mathcal C.
$$
Then the retained indices in a triple-free construction must themselves be triple-free. The following bound concerns this sufficient test, including repeated shift values.

**Claim.** Every such $E$ has at most $40M^d$ elements. More generally any $E$ misses at least
$$
 \frac12\left(\frac{|E|}{40M^d}-1\right)
$$
distinct positive magnitudes, in the sense that for each magnitude some signed discrepancy from $E+E-2E$ is outside $\mathcal C$.

**Proof.** Write each shift uniquely as
$$
 e=r+F\left(jB^d+\sum_{i=0}^{d-1}z_i B^i\right),
 \quad 0\le r<F,\quad 0\le j<5,\quad 0\le z_i<B=4M .
$$
Group by $j$, by $\lfloor8r/F\rfloor$, and by each $z_i\bmod M$. Take two distinct shifts in a group with difference $a$. The four values $\pm a,\pm2a$ are available discrepancies. At least one is outside $\mathcal C$.

Indeed, in the unpruned box any discrepancy has low part of absolute value below $F/2$ (the individual low entries are below $F/4$ in absolute value). Its high digit coefficients before carrying lie between $-2M+2$ and $2M-2$. If any $z_i$ differ, use the first differing position starting from the least significant. The difference there is $\pm M,\pm2M$ or $\pm3M$. Multiply by one or two to get $2M$ modulo $B$. The multiplied low difference has magnitude below $F/4$, so comparison with a pattern discrepancy forces equal low parts. The preceding high coefficients must then vanish successively modulo $B$, and no allowed coefficient at the chosen position equals $2M$ modulo $B$. This excludes both signs.

If all $z_i$ agree, both $\pm2a$ are small nonzero even integers. A pattern discrepancy of this size has zero high part, hence coordinatewise midpoint digits and midpoint tags. Equal tags give nonnegative low discrepancy by convexity, while distinct tags give odd discrepancy by the offset $-2R-2h-1$ in the box construction. Thus the unnegated pattern cannot give the negative even value. This proves the pair assertion for either sign convention. Translation and pruning cannot introduce a new discrepancy.

For the quantitative bound take a largest group of size $b$. Relative to its smallest element the $b-1$ positive differences are distinct. Each yields a missed magnitude equal to itself or twice itself, hence at least $(b-1)/2$ magnitudes.

**Application to affine filtering.** In the rank setting of the divisibility bound below, retain block $i$ when $u_i+ai+c\bmod 4W$ lies in $E$, with arbitrary integral $a$ and uniform integral $c$ modulo $4W$. On a retained index triple the shift discrepancy equals the discrepancy of the three representatives because both have absolute value strictly below $2W$ and they agree modulo $4W$. Thus the full containment test would give
$$
 s|E|/(4W)\le r_3(\lceil N/(4W)\rceil)\le 2r_3(N)/r_3(2W).
$$
To contradict the outer comparison at $sg=\alpha r_3(N)$ would require $|E|>8Wg/(\alpha r_3(2W))$. This exceeds $40M^d$ eventually since $g\ge2M^d$ and $r_3(2W)=o(W)$ by Roth's theorem. Hence this particular uniform cancellation test cannot reach the required threshold. This does not bound filters using different sets at different indices, or requiring cancellation only for realized triples.

The [finite check](../erdos142-binary-join/shift_palette.py) tests 607,752 pairs in a two-digit variant with tag offset $-7$, covering the first low interval and all digit residue classes at one tag. It also confirms that dropping the grouping restriction fails. See [output](../erdos142-binary-join/shift_palette.log).

### A deterministic divisibility bound for coordinated shifts

For triples let $V=C_v(N)$, taking $v=1$ for rank. Suppose an exact winner contains complete translated copies $4Wi+u_i+G$ in $s$ distinct complete blocks, $0\le u_i<W$, $g=|G|$, $sg\ge\alpha V$ for fixed $0<\alpha\le1$. The pattern can be arbitrary in $[0,W)$. Put $R=r_3(2W)$, $D=\alpha R/g$, and assume $D\to\infty$. For every integer $2\le q\le D/64$ there are at least
$$
 vsD^2/(512q)
$$
index progressions $i<j<k$ with **nonzero** discrepancy $\Delta=u_i+u_k-2u_j$ divisible by $q$. This is simultaneous for every deterministic choice consistent with optimality.

**Proof.** The quotient score at price $v$ is at most $2V/R\le2s/D$ by the residue product. Choose independent uniform $a,c$ on the unit circle and keep indices for which
$$
 \{ai+c+u_i/q\}<p,\qquad p=1/(4q).
$$
Each index survives with probability $p$ and each distinct pair with probability $p^2$ since multiplication by the nonzero index difference preserves uniform measure. A surviving progression has $\|\Delta/q\|_{\mathbb R/\mathbb Z}<2p<1/q$, so $q\mid\Delta$. Independently thin the survivors with retention probability $t=32q/D\le1/2$. Expected size is $8s/D$, so expected progression count is at least $6vs/D$. Each divisible progression survives with probability at most $p^2t^3=2048q/D^3$. Hence at least $3vsD^2/(1024q)$ progressions are divisible.

Each zero discrepancy gives $g$ physical triples by repeating the same pattern entry. These triples are distinct across index progressions. In a score winner each physical site has degree at most $v$ by deletion, giving at most $vs/3$ zero discrepancies. In a rank winner there are none. Subtraction proves the claim for large $D$.

**Large discrepancies with many distinct divisors represented.** For $D/1024<q\le D/64$ sum over prime powers $q=p_0^j$ with weight $\log p_0$. The total weight is $\gg D$ by the elementary Chebyshev bounds on the log lcm. Explicitly $\log\operatorname{lcm}(1,\ldots,n)$ is between $(\log 2-o(1))n$ and $(2\log 2+o(1))n$ by the central binomial coefficient dividing the lcm at even $n$ and by bounding each dyadic increment by the log central binomial coefficient, rounding the half upwards. Each nonzero discrepancy pays at most $\log(2W)$ in weight. Thus
$$
 \#\{(i,j,k):i+k=2j,\ i<j<k,\ |\Delta|>D/1024\}
 \gg vsD^2/\log(2W).
$$
The same order remains after excluding any prescribed collection of $o(D/\log(2W))$ nonzero discrepancy magnitudes, since their combined prime-power weight is $o(D)$ and one can omit all their divisors before summing. Also one may first restrict to any half of the indices by replacing $\alpha$ by $\alpha/2$ and halving the discrepancy threshold.

For the signed example $D/F\to\infty$ by the numerical margin in the random-shift estimate. Consequently even on half the blocks the shifts cannot agree to within $O(F)$ with a real affine function of the index, or with any function satisfying the midpoint equation on the retained index progressions. The estimate forces large discrepancies but does not put them in $-(G+G-2G)$. It leaves coordinated shifts with an unrestricted range unresolved.

### Independent shifts are exponentially unlikely at positive rank fraction

Use the pruned three-box set $G\subset[0,W)$ below, $m=M^d$, $g=|G|$, and fix $\alpha>0$. Fix any set $Y$ of $s$ indices of complete blocks of length $4W$ in $[0,N)$, with $sg\ge\alpha r_3(N)$. Independently choose $u_i$ uniformly from the integers in $[0,W)$ and place $4Wi+u_i+G$ in block $i$. With probability at least $1-\exp(-c s)$ there are at least $c s$ exact triples using mutually disjoint blocks, for some absolute $c>0$ and sufficiently large $N$ depending on $P,\alpha$. In particular the construction with a triple-free quotient below cannot be extended to positive rank fraction by typical independent shifts. The statement is for each fixed $Y$.

**Many target discrepancies.** There is a set $T\subset G-G$ of at least $(2M)^d/2$ values of magnitude below $W/4$. Work in tag zero, where fewer than $0.018m$ vectors were removed. Choose $x$ uniformly from $[0,M)^d$ integral, and independent uniform bits $e_i$. Set $y_i=M-1-x_i+e_i$ without wrapping. The probability of leaving the box is at most $d/M$. Conditional on the bits the map is injective, so with probability at least $1-0.036-d/M$ both vectors survive. Every pair of inputs $(x,e)$ gives a different vector $x-y$ by parity. Different such vectors yield distinct encoded differences by low-part separation and reduction in base $4M$. The tag cancels, giving magnitude below $FB^d+F<W/4$. Take all these successful differences as $T$, and put $p=|T|/W$.

**Enough index triples with bounded overlap.** Write $R_*=r_3(2W)$. The explicit digit bound in the residue estimate gives
$$
 \log(R_*/g)\ge(2+4\log 4-4\sqrt{2\log 2}-o(1))l,
 \qquad \log p\ge-(2+4\log 2+o(1))l.
$$
Indeed $\log F=2l+o(l)$ and $\log W=4l^2+o(l^2)$. Consequently $p(R_*/g)^2\to\infty$. Put $D=\lceil 1/p\rceil$. Any subset of at least $s/2$ indices has more than $sD$ index triples eventually. To see this apply the weighted quotient proof below with one unit per selected index. It uses only the bound $C_1(\lceil N/(4W)\rceil)\le2r_3(N)/R_*$, so applies to arbitrary indices. For $s'\ge s/2$ the lower bound is
$$
 \frac{s'}2\left(\frac{s'R_*}{4r_3(N)}\right)^2
 \ge\frac{s}{4}\left(\frac{\alpha R_*}{8g}\right)^2.
$$
Choose greedily a maximal family of index triples with maximum degree at most $D$. It has at least $sD/6$ edges, since otherwise fewer than half the indices are saturated and the unsaturated indices span more edges than the whole family.

**From shifts to a matching.** Mark a chosen triple $i<j<k$ if $u_i+u_k-2u_j\in T$. For $t=a-b\in T$ the low entries $b,a,a$ cancel the discrepancy. Each target occurs with probability at least $1/(100W)$ for large $W$ by taking $u_i,u_j$ in $[0.43W,0.57W]$ and solving for $u_k$. The mark probability is at most $p$ by fixing two shifts. Two distinct triples are both marked with probability at most $p^2$ by conditioning on all but one private index of each and using injectivity even at coefficient $-2$.

Let $X$ count marks and $Z$ count unordered intersecting pairs of marks. Then $\mathbb E X\ge s/600$, $\mathbb E X\le sDp/3$ and $\mathbb E Z\le sD^2p^2/2$. The maximum number $J$ of disjoint marks satisfies $J(X+2Z)\ge X^2$ by taking local minima of a random ordering in the intersection graph and applying Cauchy–Schwarz. Thus $\mathbb E J\ge(\mathbb E X)^2/\mathbb E(X+2Z)\gg s$. Changing one shift changes $J$ by at most one, since a matching loses at most one edge. The bounded differences inequality gives the claim.

**Limit.** This does not exclude a specially chosen assignment of shifts. The probability estimate does not support a union bound over all assignments, and the matching size is measured in blocks rather than individual sites. No uniform optimizer bound follows.

### Independent translations evade the residue test but force a quotient constraint

**Translation test.** Let $G\subset[0,W)$ be the pruned three-box example below. For $Y$ maximum triple-free in $[0,\lfloor N/(4W)\rfloor)$ take
$$
 Z=\bigcup_{y\in Y}(4Wy+u_y+G),\qquad 0\le u_y<W.
$$
Every choice of integer shifts is triple-free since the low discrepancy has magnitude strictly below $4W$. All the designated defect incidences persist and subdivision gives $|Z|\ge r_3(N)|G|/(8W)$, still within the same subpower of log factor.

There are choices satisfying simultaneously for every $1\le q\le W$ and residue $b$
$$
 |Z\cap(b+q\mathbb Z)|\le 3|Z|/q.
$$
Indeed take independent uniform shifts. The fraction in each copy has expectation at most $2/q$ and variance at most one. By Chebyshev and a union bound the failure probability is at most $W^4/|Y|=o(1)$ since $W$ is polylogarithmic and one may use all ternary numbers with digits zero and one, triple-free by digit separation, of size at least $\lfloor N/(4W)\rfloor^{\log_3 2}/2$. Thus the fixed residue exclusion below holds even more strongly for some examples. It cannot alone exclude the defect pattern.

**Weighted quotient bound.** Now take any exact rank or score winner $A$ for fixed $k\ge3$ in $[0,N)$, and partition into consecutive blocks of length $b\le N$ starting at zero with a possible short last block. Select any $U\subset A$ and put $m_i=|U\cap[ib,(i+1)b)|$, $M=|U|>0$, $g=\max_i m_i$, $R=r_3(\lfloor b/2\rfloor)$ for $b\ge2$. Write $V$ for the winning value at length $N$ and $v$ for the price, taking $v=1$ for rank (one deletion per progression proves $C_1=r_k$). If $MR\ge4gV$, then
$$
 \sum_{i_1<\cdots<i_k\ \mathrm{in\ AP}}\prod_{j=1}^k m_{i_j}
 \ge \frac{vM}{2}\left(\frac{MR}{4V}\right)^{k-1}.
$$
The left counts choices in different blocks, without requiring a progression of the sites themselves.

Indeed $C_v(\lceil N/b\rceil)\le 2V/R$ by the residue product and subdivision used below. Sample block indices independently with probabilities $p m_i/g$, where $p=4gV/(MR)\le1$. Expected size equals $4V/R$, so expected progression count is at least $2vV/R$. Dividing by $(p/g)^k$ gives the claim.

**Robust consequence.** With $b=4W$ and $g\le 3M_0^d$ where $M_0$ denotes the digit side length called $M$ in the construction, the estimate below gives $R/g\ge\exp((\gamma-o(1))l)$, even discarding the factor $F$. If $|U|\ge\alpha V$ for fixed $\alpha>0$, iteratively discard any occupied index incident to fewer than
$$
 \frac{v}{4}\left(\frac{\alpha R}{8g}\right)^{k-1}
$$
progressions of currently occupied indices. At least half the initial mass must remain. If a low-degree deletion order removes mass exceeding half, reverse its viewpoint by restricting to the removed indices alone. Their mass $M'$ exceeds $\alpha V/2$, and their induced progression sum is at most $M'g^{k-1}$ times the degree threshold by charging to the first removed index. This contradicts the bound applied to that restricted subset (using $g$ as an upper bound). Thus a positive fraction of a winner in such blocks forces high minimum degree in the quotient, even at the original price. The translated example has no quotient progression at all.

**Remaining issue.** On these quotient progressions the low digits can prevent a physical progression. The bound does not show that enough low discrepancies vanish. It therefore supplies a necessary condition for a large family of translated examples inside a winner, without proving A1 or (259).

### Exact maximizers cannot concentrate on the repeated boxes

Use natural logarithms. In the three-box construction below take $Q=FB^d$ and
$$
 S=\left\{u+F\sum_{i=0}^{d-1}x_iB^i\pmod Q:
   -F/4<u<F/4,\quad 0\le x_i<M\right\}
$$
with integral parameters. This allows arbitrary low digits in the indicated interval, independently in every copy. Let $A$ be any maximum triple-free set in $[0,N)$ or any maximizer of $|A|-e_k(A)/v$ for fixed $k\ge3$ and any $v>0$. The same conclusion holds for maximum $k$-progression-free sets. Uniformly for integers $a,b$,
$$
 \frac{|\{x\in A:x\bmod Q\in aS+b\}|}{|A|}
 \le \exp(- (\gamma-o(1))l),\qquad
 \gamma=4\log 4-4\sqrt{2\log 2}>0.83 .
$$
Indeed the tag term is a multiple of $Q$, as is the copy spacing $2W$. Thus the entire construction, including any integer affine image fitting in the interval, covers only a vanishing proportion of a winner. Even a union of $\exp(0.8l)$ such residue sets has vanishing proportion. This bounds intersections and does not forbid containment of a small example in a larger winner.

**Residue estimate.** Write $V(n)$ for the optimum at the same fixed price, or for the rank in the free case. Set $m=\lfloor N/Q\rfloor\ge1$. Every residue class contributes at most $3V(m)$ sites. Indeed in a score winner deletion bounds each internal degree by $v$, so on a restricted row the score is at least $(1-1/k)$ times its size. The row has length at most $m+1$ after rescaling, and subdivision gives $V(m+1)\le2V(m)$. The free case follows directly. On the other hand
$$
 V(N)\ge r_3(\lfloor Q/2\rfloor)V(m).
$$
Place copies of a length-$m$ winner at $Qx+y$, with $y$ ranging over a triple-free subset of the first $\lfloor Q/2\rfloor$ low digits starting at zero. Every progression has constant low digit by considering consecutive triples modulo $Q$. Thus scores add. Since $|A|\ge V(N)$, any $s$ residues carry at most a fraction $3s/r_3(\lfloor Q/2\rfloor)$.

**Constants matter here.** For $T\to\infty$ take $p$ nearest to $\sqrt{2\log T/\log 2}$ and $u=\lfloor T^{1/p}/2\rfloor$. Among vectors in $[0,u)^p$ at least $u^p/(1+pu^2)$ have the same squared norm. Encoding in base $2u$ gives a triple-free set in $[0,T)$ by digit separation and strict convexity. Since $p/T^{1/p}=o(1)$ this gives
$$
 \log(T/r_3(T))\le p\log 2+2\log T/p+O(\log p)
 =(2\sqrt{2\log 2}+o(1))\sqrt{\log T}.
$$
Here $\log Q=4l^2+O(l\log l)$ and $|aS+b|\le FM^d=Q4^{-d}$. Substituting proves the bound.

**Consequence for the joint stripping argument.** For triples one can delete the union of the above $\exp(0.8l)$ residue sets before stripping, retaining its stated conclusions. In that application take $N=n$ and fixed $P>0$. The extra loss is $o(C)$ since $|A|\le3C/2$, so deleting all corresponding physical copies costs $o(DC)$ in the expectation bound. This works for a prescribed union even if chosen after seeing the winner. It gives no classification of arbitrary high-degree defect families by such boxes. That classification or another structural restriction would be needed to obtain a contradiction by this argument.

### Opposite defects and large degrees within a subpower of log of the maximum

Fix $P>0$. For all large $N$ there is a triple-free $A\subset[0,N)$ with
$$
 |A|\ge r_3(N)\exp(-O_P(\sqrt{\log\log N})).
$$
For some $h=\exp(\Theta_P(\sqrt{\log\log N}))$ every site participates in at least $h/10$ signed defects among $\pm1,\pm3,\ldots,\pm(2h-1)$. At each retained site-defect incidence there are at least $(\log N)^P$ triples, all within the retained families. At least a quarter of the sites are centers for both signs of at least $h/2$ magnitudes. A triple with center $b$ has defect $a+c-2b$.

**Directions.** Put $l=\lceil\sqrt{(P+2)\log\log N}\rceil$, $H=\lceil e^l\rceil$, $h=2^l$. Among $[1,H]^l$ choose a common squared norm $R$ with multiplicity $K\ge H^l/(lH^2)$. Append $3(l+1)$ coordinates. Every integer from zero to $2h$ is a sum of squares in those slots by writing in base four and using three copies of $2^i$ at position $i$. Fix one encoding per integer. For $u=1,\ldots,2h$ this gives $K$ distinct directions $z$ of squared norm $R+u$ in dimension $d=4l+3$, with coordinates bounded by $H$.

**Three copies of a box.** Put $M=1000dH$, $B=4M$, $F=10dM^2$. For $x\in[0,M)^d$ integral and $s=-1,0,1$ encode
$$
 E(s,x)=F\left((s+1)B^d+\sum_{i=0}^{d-1}x_i B^i\right)+\|x\|^2+c_s,
 \qquad (c_{-1},c_0,c_1)=(0,0,-2R-2h-1).
$$
The low part has absolute value below $F/4$. Thus encoding is injective and exact midpoint equations hold separately in the low part, the tag and each digit, by successive reduction. Equal tags force equal vectors by strict convexity. Distinct tags force an odd low discrepancy since the squared norm discrepancy is twice a squared length. Hence there are no nonconstant exact triples. Translate into $[0,W)$ with $W=5FB^d$.

Use the triples with tags in increasing order and vectors $x-z,x,x+z$ in the box. The defect is $2u-2h-1$. For each defect each site occurs at most $K$ times, since its tag fixes its slot. At least $0.998 M^d K$ triples occur per defect by restricting centers to the box with margin $H$ on every side and applying Bernoulli's inequality.

**Pruning.** Iteratively erase a site's remaining triples for a defect when their number is positive and below $K/1000$, and delete any site with fewer than $h/10$ remaining defects together with all its triples. For $m=M^d$ and $X$ deleted sites, the first rule costs at most $6hmK/1000$ triples and the second at most $XhK/10$. Counting surviving incidences over the three slots gives
$$
 3(1.990m-X/10)hK\le (3m-X)2hK.
$$
Hence $X<0.018m$. At least $1.988mhK$ triples remain. As each center has capacity $2hK$, at most $0.024m$ original centers can lack one or both signs on more than half the magnitudes. This proves the claimed fraction. Also $K/1000\ge(\log N)^P$ eventually.

**Comparison with the maximum.** Take translates of this pruned gadget by $2Wy$ for $y$ in a maximum triple-free subset of $[0,\lfloor N/(2W)\rfloor)$. Low discrepancies have magnitude less than $2W$, so every exact triple would lie within one copy. Subdivision gives $r_3(N)\le 4W r_3(\lfloor N/(2W)\rfloor)$ eventually. Since $W/m=5F4^d=\exp(O(l))$, the claimed size follows. All designated triples survive independently in every copy.

This construction rules out a contradiction based solely on those incidence lower bounds and size within the displayed factor. The factor grows, and the proof supplies neither a fixed fraction of the maximum nor uniform control across all dilations. The score and rank optimizer questions remain open.

A [small check](../erdos142-binary-join/dense_signed.py) verifies the encoding and signed discrepancy identity in two dimensions with tag offset $-5$. It does not test the asymptotic estimates. See [output](../erdos142-binary-join/dense_signed.log).

### Opposite defects at the same site do not force an exact triple

For arbitrarily large $m$ there are triple-free sets $A$ in intervals of length $\exp(O(m))$ with the following properties. Put $h=\lfloor\exp(\sqrt m)\rfloor$. Every site belongs to at least $h$ different signed defect families, each with at least $2^{\lfloor\sqrt m\rfloor-1}$ triples through it. A fixed positive fraction of all sites are midpoints in this sense for **both signs of every defect** $2t$ with $t$ odd and $1\le t\le h$. Here a midpoint with defect $u$ means $a+c-2b=u$ at site $b$. For each fixed defect the displayed families can be chosen with high minimum degree on their incident sites.

**Construction.** Use ternary vectors in $\{-1,0,1\}^m$ of support sizes $s=\lfloor2m/3\rfloor$ and $s+j$ where $j=\lfloor\sqrt m\rfloor$. Color each lower support independently by a uniform even integer in $[-2h,2h]$ and each upper support independently by a uniform odd integer in that interval. Write $f(S)$ for the color. Require every lower support to have at least two upper supersets of every upper color and every upper support to contain at least $2^j$ lower supports of every lower color.

Such a coloring exists. For each requirement the count is binomial with mean at least
$$
 \min\{\binom{m-s}{j},\binom{s+j}{j}\}/(2h+1)
 =\exp((1/2+o(1))\sqrt m\log m).
$$
The probability of falling below half the mean is at most $\exp(-\mathrm{mean}/8)$, enough to union bound over $2^{m+1}(2h+1)$ tests. Also require at least a quarter of lower supports to have color in $[-h,h]$, which holds with probability tending to one by binomial concentration.

Encode a vector $x$ with support $S$ by
$$
 (8h+1)\sum_{i=0}^{m-1}5^i x_i+f(S).
$$
Translate to positive integers. This map is injective. In an exact midpoint equation the color discrepancy has magnitude at most $8h$, so it vanishes and the digit equation holds coordinatewise by reduction modulo five successively. The endpoints must have identical support, since each coordinate sum is even. The middle support is their agreement set within that support. Distinct endpoints therefore have upper support and the middle has lower support. Their colors cannot agree by parity, contradicting the equation.

**Incidences.** For each nested support pair $S\subset T$ take all upper endpoints agreeing on $S$ and opposite on $T\setminus S$, with the lower vector on $S$ as middle. Their defect is $2(f(T)-f(S))$. Each lower vector gets $2^{j-1}$ unordered pairs per chosen superset. Each upper vector gets a distinct triple per chosen lower subset. Thus after grouping these triples by defect every incident site has the asserted degree. At a lower site of color in $[-h,h]$ all the stated opposite signs occur. Lower sites form a positive fraction since the upper to lower size ratio is
$$
 \prod_{i=1}^j\frac{2(m-s-i+1)}{s+i}=\exp(O(1)).
$$

**Scope.** This rules out using opposite signs and large local degrees alone. These sets are sparse, have no established score optimality and need not meet the full range of scales in the joint stripping lemma. In particular this is no counterexample to A1 or (259). A [finite variant](../erdos142-binary-join/signed_layers.py) uses constant lower color zero and four nonzero upper colors, testing only the midpoint assertion and absence of exact triples. See [output](../erdos142-binary-join/signed_layers.log).

### Many defects per site on a common subset of a score maximizer

Use the A1 failure scales $n,D,v,w,C,\eta$ of the next argument and any winner $A$. Put $d=k-2$. There is a fixed $c>0$ depending only on $k,\eta$. For every integer $D^{d+5}\le M\le cn$ and every positive $q$ coprime to $D$ with $qM\le cn$, one can find $U\subset A$ with
$$
 |U|\ge\eta C/4
$$
and families of ordered tuples in $U^k$ indexed by admissible $t\in[-2M,2M]^d\cap\mathbb Z^d$, with consecutive second differences $qt_s$. Each site occurs in at least
$$
 R=\frac{\eta M^d}{16kD}
$$
different families, and in each family containing it the site occurs in at least $L=\eta w/(8D)$ tuples. Occurrences count tuples once per site. The same $U$ works for all the retained families at the chosen $(M,q)$.

One may forbid in advance any graph on $A$ with at most
$$
 \frac{\eta wCM}{32 k^2 D |A|}
$$
unordered pairs of distinct sites. No retained tuple contains any forbidden pair. The subset may depend on the graph.

**Proof.** Take $c=2^{-a-2}$ with integer $a>24/\eta$. As in the next argument, the last $qM$ positions cost at most $3C/(2a)\le\eta C/16$ sites by packing $a$ copies using powers of two. Work on the trimmed winner. Start with all admissible tuple families avoiding forbidden pairs. Alternate two deletions until neither applies.

* At a site incident to fewer than $L$ but at least one tuple in a family, erase those tuples from that family.
* Remove a site incident to fewer than $R$ families, erasing its remaining tuples.

Let $U$ be the final sites. Suppose $|U|<\eta C/4$. Form the random rows below with $B=M$. Delete all copies of $U$. For each nonconstant modular sequence with an inadmissible vector delete its first row. For each site removed by the second rule, and each sequence whose vector belonged to its fewer than $R$ families at removal, delete the site's copies in those $k$ rows. These prescriptions are fixed by the stripping history and the sampled labels. Since the probability of any specified vector is at most $M^{-d}$, the expected number $h$ of physical deletions satisfies
$$
 \mathbb E h\le D|U|+o(DC)+ k D^2 M^{-d}|A|R
 \le (11\eta/32+o(1))DC.
$$
Here $|A|\le3C/2$ and $D^2(2D+1)^d/M=o(1)$ bounds the expected number of inadmissible sequences.

Any remaining mixed progression either contains a forbidden source pair or was erased by the first rule. The latter cost at most $D^2 L|A|\le3\eta wDC/16$ progressions, since for each sequence the first rule charges each site at most once for its vector. For a given forbidden pair, choose its two ordered slots in at most $k^2$ ways and a third slot deterministically. After fixing the representatives in the pair's rows, the physical progression is determined if it exists. The third row is distinct and independent, and the required physical point belongs to that row with probability at most $|A|/M$. Summing over sequences and pairs gives at most $\eta wDC/32$ further progressions in expectation. This count uses the rows before any adaptive physical deletions.

But the score inequality forces at least $w(\eta DC-\eta DC/16-\mathbb E h)$ mixed progressions in expectation, which exceeds the two upper bounds combined. This proves the assertion.

**Simultaneous scales.** For any finite nonempty list of allowed $(M,q)$, choose one such subset per entry. At least $\eta C/8$ sites belong to a fraction at least $\eta/12$ of these subsets, by summing membership and using $|A|\le3C/2$. For triples take $q=1$ and $M$ in a geometric sequence of ratio two. At each successful scale for a site at least $R/2$ of its signed defects have magnitude between $R/4$ and $2M$ (zero is inadmissible). One can instead use ratio greater than $128kD/\eta$ for disjoint magnitude ranges. This still gives order $\log n/\log D$ scales. No single subset is asserted to meet the degree conditions at every scale.

The conclusion strengthens an aggregate cover estimate in a different direction. It does not control how tuples at different defects combine into exact progressions. That implication remains missing for A1 and no claim about (259) follows.

### A1 failure forces high minimum degree at many nonzero defects

Fix $k\ge3$, $0<\epsilon<1$ and $0<\beta<1$. If A1 fails, there are a constant $0<\eta<1$ and arbitrarily large $n$ with $D\sim(\log n)^\beta$, $D\equiv1\pmod{k!}$ and a price $v\ge H(n)/2$ such that, writing $C=C_v(n)$ and $w=vD^{1-\epsilon}$,
$$
 C\ge(1+\eta)r_k(n),\qquad C_w(Dn)\le(1-\eta)DC.
$$
Here the maximizing sets are for the penalized score. They need not be progression-free.

**Choosing both scales.** Take $C_{H(N)}(N)\ge(1+\delta)r_k(N)$ along a sequence with fixed $\delta>0$. Choose a fixed integer $J$ with $J\beta\epsilon>4k$, round $(\log N)^\beta$ upwards to $D\equiv1\pmod{k!}$, and put $n_i=ND^i$, $v_i=H(N)D^{i(1-\epsilon)}$. The prime-power comparison in the sparse test, with block size $N$, gives
$$
 C_{v_J}(n_J)/n_J\le (1+O_k(v_J\log(n_J)/D^J))r_k(N)/N
 =(1+o(1))r_k(N)/N.
$$
Stop at the first density at most $(1+\delta/2)r_k(N)/N$. Some successive density ratio up to that point is at most $((1+\delta/2)/(1+\delta))^{1/J}$. Take its left endpoint. Subdivision gives $r_k(n_i)\le D^i r_k(N)$, and $H(n_i)\sim H(N)$ uniformly. This proves both inequalities for sufficiently small fixed $\eta$.

**A necessary condition on every winner.** Let $A$ maximize the score at $(n,v)$, $d=k-2$, $B=D^{d+5}$ and $1\le q\le n/(B\log\log n)$ with $(q,D)=1$. For each $t\in[-2B,2B]^d\cap\mathbb Z^d$ take the hypergraph of ordered tuples in $A^k$ with consecutive second differences $qt_s$. Its vertices are the distinct source sites, even when a tuple repeats a site. Count different ordered tuples separately. Repeatedly strip vertices of degree less than
$$
 L=\eta w/(8D)
$$
and their incident tuples. Write $\tau_L(t)$ for the minimum number of sites meeting all remaining tuples. Uniformly for every excluded family $|F|\le\eta B^d/(8D)$,
$$
 \sum_{t\notin F,\ t\ \mathrm{admissible}}\tau_L(t)
 \ge \frac{\eta C B^d}{2kD},
$$
where admissibility excludes every nonzero integer relation of coefficient size at most $D$ in absolute value. Thus the cover lower bound survives stripping to a degree threshold tending to infinity.

**Proof.** Every site of $A$ has degree at most $v$ by deletion, so $|A|\le kC/(k-1)$. The last $m=qB$ positions contain at most $kC_v(m)/(k-1)$ sites by the same degree bound on the restriction. This is $o(C)$ since copies of a score winner of length $m$ translated by $2m\cdot 2^j$ for $j\ge0$ fitting in $[0,n)$ give an unbounded number of copies without cross progressions. Indeed each consecutive second difference of the low digits has magnitude less than $2m$, so the high digits would form a progression among powers of two and hence be constant.

Use the random rows of the vector argument below, $Dx+qb_i$ for $x\in A\cap[0,n-m)$ and $b_i=i+Dz_i$ with independent uniform $0\le z_i<B$. Even after deleting $h$ physical sites, the score at price $w$ counting only constant-row edges is at least $DC-o(DC)-h$, since $w\ge v$. Consequently at least
$$
 w(\eta DC-o(DC)-h)
$$
mixed progressions must survive.

Each of the $D(D-1)$ nonconstant modular label sequences determines a vector $t$ as below. Within one sequence each ordered source tuple gives at most one physical progression. Stripping costs at most $L|A|$ tuples per sequence, hence less than $\eta wDC/4$ in total. Delete one entire row per sequence with inadmissible or excluded vector. For each other sequence delete copies of a minimum surviving cover in its $k$ rows. Only stripped tuples can remain, so $h\ge(3\eta/4-o(1))DC$ for every realization.

By the independent representative calculation below, the expected number of bad sequences is at most $o(1)+\eta D/8$, and each vector has probability at most $B^{-d}$ per sequence. Thus
$$
 (3\eta/4-o(1))DC\le (o(1)+\eta D/8)|A|
 + kD^2 B^{-d}\sum_{t\notin F,\ t\ \mathrm{admissible}}\tau_L(t).
$$
Using $|A|\le3C/2$ proves the claim.

**Limit.** For $k=3$ a fixed source pair lies in at most six ordered tuples per defect, so each surviving site has at least $L/6$ distinct partners for that defect. The argument gives no upper bound on such simultaneous cores. In particular the degree ceiling $v$ applies at zero defect, while $L/v$ tends to zero. This does not prove A1 or (259).

### A cut bound for inserting several attached holes at once

Take any subfamily of the localized records below. Form a graph $G$ on old sites by keeping the three designated pairs per record, labeling an edge $uv$ by $z=2\max(u,v)-\min(u,v)$. There are no repeated edges by global pair avoidance. Write $L$ for the maximum number of records through an old site, so the maximum degree is $2L$. In the cube construction $L\le 2^M D$. Each label class is a union of paths as below.

For a proposed set $S$ of new holes, put $h_e=1$ if the label of $e$ lies in $S$, zero otherwise. Put $T=\sum_e h_e=\sum_{z\in S}N_z$, with $N_z$ counting occurrences. For any set $U$ of old sites define $\partial U$ as its cut. Set
$$
 d(S)=\min_U |\{e:h_e=1\}\mathbin{\triangle}\partial U|.
$$
If deleting $X$ from the optimizer permits inserting $S$ then
$$
 2L|X|\ \ge\ T+d(S).
$$
Indeed $X$ must cover every selected edge. For each edge the slack $\mathbf1_X(u)+\mathbf1_X(v)-h_e$ is nonnegative and dominates the indicator that its cut bit disagrees with $h_e$. More precisely,
$$
 2L|X|-T=
 \sum_{x\in X}(2L-\deg_G x)
 +|\{e:h_e=1\}\mathbin{\triangle}\partial X|
 +2|\{uv:u,v\in X,\ h_{uv}=0\}|.
$$
This identity counts shared old sites just once on the left. It gives a necessary condition $T+d(S)\le 2L(|S|-1)$ for a strict gain using exactly these insertions.

**Certificates without searching cuts.** Each cycle with odd sum of its $h_e$ must contain a disagreement. A collection of such cycles with nonnegative weights totaling at most one through any edge therefore gives a lower bound on $d(S)$ by its total weight. In particular write $n_i$ for the number of records with $i$ selected holes. The original triangles are edge-disjoint and yield
$$
 L|X|\ge n_1+n_2+2n_3.
$$
The cut bound also detects obstructions crossing records. If every record has even parity, each triangle separately allows perfect agreement, but a cycle assembled from different records can still have odd parity. For a connected component, agreement is possible exactly when all cycles are even in this sense: assign bits by summing edge values along a spanning tree from a fixed root and check each remaining edge on its fundamental cycle.

**Local deletion capacity.** For each old site let $p_x$ be its number of incident selected edges. Then $T\le\sum_{x\in X}p_x$ and $p_x\le2|S|$ by the path description at each hole. Consequently the sum of the largest $|S|-1$ values must reach $T$ for a strict improvement. This condition and the cut bound are simultaneous. Neither accounts for all progressions using two or three new sites. No lower bound on the cut discrepancy for all candidate insertions in a genuine optimizer is established.

**Finite illustration.** Use sites $1,3,9,27,81,243$ in $[0,500)$ with records $(1,3,27),(3,9,81),(1,9,243)$. The sites are triple-free by ternary digits. All nine outward completions are distinct by their 3-adic valuations and larger endpoints. Selecting 5 and 53 marks two edges of the first triangle and none of the others, yet the cycle on $1,3,9$ has odd parity. This illustrates strict discrepancy improvement over the local parity count, without asserting maximality or membership in the cube selection.

[Cut check](../erdos142-binary-join/blocker_cut.py) · [Output](../erdos142-binary-join/blocker_cut.log) test 13,293 feasible deletion cases. A [separate search](../erdos142-binary-join/blocker_cut_example.py) found no such example through length 20 on maxima with this specific six-site ordering and nine distinct in-range completions.

### Keeping three outward completions attached to each localized tuple

In the triple cube selection with both ends trimmed by $4QB$, suppose the localized case below holds. Restrict to the $N\gg_\eta 2^M Dg$ selected tuples $b<a<c$ with endpoint sources $a,c$ and center $b$. Here $h=a+c-2b=q_v t>0$ and $h\le4QB$. Record
$$
 z_1=2a-b,\qquad z_2=2c-b,\qquad z_3=2c-a.
$$
These are three different missing sites in the interval: the extension beyond the larger member of each pair has length less than $h$, and equality of any two would violate distinctness or single-tuple rigidity. Each is blocked by its defining pair. Write $Z$ for their union.

**Two records determine the tuple in fixed positions.** For each pair of recorded positions one has the respective identity
$$
 z_1+z_2=2b+2h,\quad
 4z_1+z_3=5a+2h,\quad
 3z_2-2z_3=b+2h .
$$
Subtract the same identity for another tuple with those two values in those positions. The common exclusions of the cube lemma force the same vertex and coefficient, since the old-site multiplier is at most five and the height coefficients are at most $4B$. They also force equality of the old site on the right. In the first and third cases recover $b$, then $c$ from $z_2$, then $a$ from $h$. In the second case recover $a$, then $b$ from $z_1$ and $c$ from $z_3$. No tuple can occur twice by pair avoidance. Thus two given holes occur together in at most six records without specifying positions.

**A family with simultaneous high multiplicities.** Fix any integer $R\ge1$. Either
$$
 |Z|\ge N/(2R)
$$
or more than $N/2$ records survive with each of their holes occurring in at least $R$ surviving records. Indeed repeatedly remove all records through a hole of positive degree below $R$. The number lost is at most $(R-1)|Z|$. At any surviving hole the designated pairs from incident records are all distinct. For fixed $z$ the pairs $u<v$ with $2v-u=z$ form disjoint paths, so at least $R/2$ of these pairs can be selected disjointly.

More quantitatively, for any $s$ surviving holes the union of their incident records has size at least $sR-6\binom{s}{2}$ by the two-position calculation, and at least $sR/3$ by incidence counting. Even if one wants to insert only these $s$ holes, one needs at least $R/2$ old deletions as soon as $s>0$. In particular no insertion of at most $R/2$ such holes can improve the rank. This conclusion uses the original selected pairs throughout, with no regrouping. It does not add the individual deletion bounds across holes or show either alternative impossible.

[Arithmetic check](../erdos142-binary-join/attached_blockers.py) · [Output](../erdos142-binary-join/attached_blockers.log) verify the three identities for every increasing triple in [0,100].

### Many heavily blocked outward completions are automatic after regrouping

Use the triple energy estimate (558), with its own parameter $M=mL\log N$ and $g=r_3(n)$. For any triple-free $A\subset[0,n)$ of size $g$, any $1\le J\le M^{O(1)}$ integral and $X\subset A\cap[0,n-w)$ with $w=\lceil n/J\rceil$ and $|X|\ge g/M^{O(1)}$, put
$$
 P=\frac{|X|^2}{8J}.
$$
For every fixed $C>0$, more than $gM^C$ different $z\in[0,n)\setminus A$ eventually have at least $P/(2n)$ disjoint blocking pairs $u<v$ from $X$ with $z=2v-u$ and $v-u<w$. In particular the number of disjoint pairs per such point is $n^{1-o(1)}$. The conclusion concerns different matchings for different points.

**Proof.** Partition the interval into at most $J$ successive cells of length at most $w$. Let $f(z)$ count pairs $u<v$ in a common cell of $X$ giving $z=2v-u$. The end trim ensures $z<n$ and freeness ensures $z\notin A$. By Cauchy–Schwarz,
$$
 \sum_z f(z)\ge (|X|^2/J-|X|)/2\ge 2P
$$
eventually. The second moment is at most $E(A)$: dropping all ordering and cell restrictions counts solutions to $2(v-v')=u-u'$, at most $\sum_d r_{A-A}(d)r_{A-A}(2d)\le E(A)$ by Cauchy–Schwarz, with $r_{A-A}$ the ordered difference count. Values with $f(z)<P/n$ contribute at most $P$ in total. Thus at least $P^2/E(A)$ values remain. By (558) this exceeds $gM^C$ for any fixed $C$, since $P\ge g^2/M^{O(1)}$. At each such $z$ the directed pairs have at most one successor and one predecessor at every site, and strictly increase. The underlying graph consists of paths. Alternating edges give a matching of size at least $f(z)/2$.

**Implication for the localized alternative.** In the cube argument let $B$ be its offset bound, $Q=\lfloor n/B^2\rfloor$, and take $J=B$, so $w\le4QB$ eventually. If a positive fraction of the selected tuples have $b<a$, take $X$ to consist of their distinct center sources $b$. There are $\gg g$ of them since the physical selection has $\gg 2^{M_{\rm cube}}Dg$ such words and each source occurs at most $D$ times per vertex. They meet the end trim. Thus at the same spatial scale one has the stated abundance after regrouping. Exactly the same conclusion follows without block failure by taking all sites of a trimmed maximum, since $r_3(w)=o(g)$ when $J\to\infty$.

This shows why the sheer number of missing sites and even large individual blocker matchings do not distinguish a block drop. Regrouping loses the requirement that each pair come from one selected word at a prescribed modulus. It gives no estimate for the number of distinct completions with that additional requirement.

[Enumeration](../erdos142-binary-join/local_blockers.py) · [Results](../erdos142-binary-join/local_blockers.log) verify the range, pair count and second moment inequalities in 17,516 finite cases.

### Outward completions force disjoint blockers

Let $A\subset[0,n)$ be a triple-free maximum chosen to maximize the sum of sites. For each missing $z$ let $G_z$ be the graph on $A$ joining pairs that form a triple with $z$. In offsets from $z$ the only possible neighbors of $u$ are $-u,2u,u/2$ (when integral). In particular the maximum degree is at most three, and coloring by
$$
 \mathbf1_{u<0}+v_2(|u|)\pmod2
$$
makes the graph bipartite. If $z=2v-u$ with $u<v$ in $A$ and $z<n$, then
$$
 \nu(G_z)\ge2.
$$
Indeed a one-site cover would have to be $u$ or $v$. Either deletion would permit insertion of the larger $z$, contradicting the choice of maximum. Apply bipartite matching duality. This guarantees two disjoint edges, without requiring either to be the displayed edge. More precisely any missing point with matching number one has a common blocker strictly above it, by the same exchange argument.

**Application to every selected triple.** Use the global physical selection of the cube lemma for $k=3$ after the two-sided trim of $4QB$ in the midpoint argument. Write $a<c$ for the endpoint sources and $b$ for the center. Put $h=a+c-2b$, so $|h|\le4QB$. Select the following outward completion:
$$
 z=\begin{cases}2b-a=c-h,&b>a,\\
 2a-b,&b<a.
 \end{cases}
$$
In the first case $z$ lies inside the interval by trimming. In the second, $0<a-b<h/2$ since $c>a$, so $z=a+(a-b)$ also fits. Thus every selected tuple supplies an outward completion with two disjoint blockers. If $b>a$, these completions are distinct across that subfamily up to a bounded multiplicity: equality forces the same $c$, vertex and signed coefficient by the common exclusions, then the same label triple up to reversal. The site $c$ can occur in at most two endpoint rows for that label triple, and physical disjointness applies. In the other case this multiplicity argument need not hold.

**Accounting for possible collisions.** Write $Z$ for the set of resulting holes and $N_z$ for the number of tuples assigned to $z$. The designated pairs $\{a,b\}$ are distinct by global pair avoidance, so the designated subgraph of $G_z$ has $N_z$ edges and maximum degree at most three. Any cover of it needs at least $N_z/3$ vertices. Hence
$$
 \sum_{z\in Z}\nu(G_z)
 \ \ge\ \sum_{z\in Z}\max(2,\lceil N_z/3\rceil)
 \ \gg_\eta 2^M Dg .
$$
If at least half the tuples have $b>a$ then even $|Z|\gg_\eta 2^M Dg$. Otherwise at least half have $b<a$, in which case the entire source triple lies in an interval of diameter less than $h\le4QB$. This gives a localization alternative for any attempt to evade the distinct-hole conclusion.

The matchings are within individual blocker graphs. Different holes may use the same old sites, so the sum does not give a simultaneous deletion bound or resolve (259).

[Enumeration](../erdos142-binary-join/outward_block.py) · [Output](../erdos142-binary-join/outward_block.log) verify the coloring on all 59 missing sites and the disjoint pairs for all 31 outward completions on maximum-sum optimizers through length 16.

### Many distinct points with two blocking pairs on a genuine triple optimizer

First, the missing points in the rooted box below cannot by themselves improve the rank for triples. Each $x-q_\omega t_0=2x_1(\omega)-x_2(\omega)$ has blocking pair $\{x_1(\omega),x_2(\omega)\}$. These pairs are disjoint over roots and vertices. Inserting any subset therefore costs at least its size in original deletions.

Now take $k=3$ in the cube of moduli proof and choose among genuine maxima $A$ one maximizing the sum of its sites. Under its failure hypotheses, there are $\gg_\eta 2^M Dg$ distinct missing points in $[0,n)$, each with at least two blocking pairs in $A$. Each has a designated pair drawn from a source tuple and a second pair using at least one site outside that tuple. The designated pairs are distinct across the points.

**Boundary and parity.** Take $q_0$ even and congruent to one modulo $D$ and the increments even multiples of $D$. Since $D$ is odd this costs at most a constant in the cube probability estimates. Trim both ends by $4QB$ before taking physical matchings, losing $o(g)$ by the separated product estimate. Use the simultaneous pair-disjoint physical families before coloring, with $\gg_\eta Dg$ words per vertex. Write $A'$ for the remainder after the common collision deletion but before trimming.

**Midpoint exchange.** Order the endpoint sources of a selected triple as $a<c$ and write $b$ for its center source. Put
$$
 h=a+c-2b=q_v t,\qquad m=(a+c)/2=b+h/2 .
$$
The signed coefficient $t$ is determined by the modular label triple. Since $h$ is even, $m$ is integral. It lies in the interval and is absent from $A$ by freeness. Replacing $a$ by $m$ would strictly increase the sum at unchanged size, so a pair in $A\setminus\{a\}$ blocks $m$. This pair cannot be $\{b,c\}$. Otherwise $m,b,c$ in some order form a progression, which after substitution gives a nonzero translation-invariant integer relation on $a,b,c$ with coefficients at most four in magnitude. This contradicts the rigid rounds bound for large $D$. Thus in addition to $\{a,c\}$ there is an external blocker.

**No multiplicity loss beyond reversal.** If two selected midpoints coincide then
$$
 2(b-b')=q_{v'}t'-q_vt .
$$
By the common exclusions on $A'$ this forces $v=v'$, $t=t'$ and $b=b'$. The label triple is fixed up to endpoint reversal by its magnitude, so its middle row is fixed. The two words would share the physical site belonging to that middle row and source, impossible in one physical matching. Thus the midpoints are all distinct. The global pair selection already ensures the designated pairs are distinct.

One can also inspect $c'=2b-a=c-h$, in the interval by trimming. Whenever $b>a$, this point exceeds both $a$ and $b$, so separately replacing either by $c'$ forces blockers avoiding each of them. This additional observation is conditional on the order: if $b<a$ neither endpoint completion need be above its blocking pair. No extra factor is claimed.

**Limitation.** The second blocker can still share the larger endpoint $c$. The count does not imply disjoint external blockers or a contradiction to maximality. It identifies a necessary exchange obstruction on one deliberately chosen optimizer.

[Finite check](../erdos142-binary-join/double_block.py) · [Output](../erdos142-binary-join/double_block.log) cover every integral midpoint swap on maximum-sum optimizers through length 15.

### Full boxes with common roots and missing completions

Fix any integer $r\ge2$ in the density-qualified failure setting of the cube lemma below. By choosing its mesh exponent sufficiently small depending also on $r$, one obtains distinct moduli
$$
 q_\omega=q_*+\sum_{j=1}^r\omega_j d_j,\qquad \omega\in\{0,1\}^r,
$$
a common signed vector $t$ and at least $\gg_{k,\eta,r} g/D^{2^r}$ distinct roots $x$ in the genuine maximum $A$ with the following property. At each root and vertex there is a selected tuple
$$
 x_0(\omega)=x,\ x_1(\omega),\ldots,x_{k-1}(\omega),\qquad
 \nabla^2 x_i(\omega)=q_\omega t_i .
$$
Within one root all nonroot entries are distinct across all slots and vertices. We may take the configurations at different roots disjoint. Moreover
$$
 x-q_\omega t_0=2x_1(\omega)-x_2(\omega)\notin A.
$$
These missing completions are distinct over roots and vertices, and all lie in the ambient interval. The box is formed by switching whole blocks of binary coordinates, not necessarily by varying individual bits.

**Parameter margin.** With $p=2^r$, take $\beta$ so small that $(p+2)\beta<c/(16r)$ and $(6(k+6)+2+p)\beta<c/2$, in addition to the earlier restrictions. The cube proof then has $r2^{-\lfloor M/r\rfloor}=o(D^{-p})$. Also its common collision deletion before trimming has size $o(gD^{-p})$ by the displayed mean bound there. Denote the set after collision deletion but before trimming by $A'$. The exclusions apply to all of $A'$. Before forming any physical matchings trim both ends by $4QB$ positions instead of the previous final trim. This costs $o(g)$ by the same separated product estimate and keeps every completion in the interval since $|q_\omega t_0|\le4QB$.

**Box selection.** Use the physically disjoint, globally pair-disjoint words before coloring in the cube proof. Some single modular label sequence contributes at least $\lambda g/D$ words on average over vertices, by summing over the at most $D^2$ sequences. Fix it. For each $x\in A$ let $f_x(v)$ indicate the presence of one of its words starting at $x$ at vertex $v$. There is at most one such word by the fixed first row and physical disjointness. Hence $\mathbb E_{x,v}f_x(v)\ge\lambda/D$.

Split the $M$ binary coordinates into $r$ blocks of sizes differing by at most one. Choose two independent uniform strings for each block and form the $2^r$ vertices by choosing one string per block. For a nonnegative function $f$ on this product, the expectation of the product over these vertices is at least $(\mathbb E f)^{2^r}$. Indeed conditioning on the first $r-1$ pairs makes the expectation over the final pair the square of the single-string average of the product. Jensen bounds its average below by the square of the mean, and induction on the first $r-1$ blocks followed by Jensen in the last string gives the claim. Apply this to $f_x$ and average over roots by Jensen. Equal strings in any block have probability at most $r2^{-\lfloor M/r\rfloor}$ in total. Thus a nondegenerate box has at least $(\lambda/D)^p g/2$ common roots. Its vertices have the asserted affine moduli by the subset sum formula. All words use the fixed sequence, hence a common vector.

**Distinctness and holes.** At one root two words sharing any other site would reuse a source pair. For different roots a site occurs at most $kp$ times since each fixed slot and vertex uses distinct sites in the physical matching. Greedy disjoint extraction therefore loses at most a factor $(kp)^2$. The first defect gives the displayed completion identity. The common exclusions on $A'$ forbid $x-q_\omega t_0\in A'$ and equality of two such completions from different vertices, using coefficients of magnitude at most $2B$. For the same vertex translation is injective. Discard roots whose completions hit $A\setminus A'$; their number is $o(gD^{-p})$. This proves the assertion for the original maximum.

**Relations between tuples.** On any two-dimensional face, the alternating sum of the four entries at slot $l$ equals $l$ times the alternating sum at slot one. Indeed the alternating sum of $q_\omega$ vanishes, leaving zero consecutive second differences in the slot variable, with initial value zero. This forces relations between different tuples despite their individual rigidity. The moduli here are deliberately additively dependent, so this does not contradict the separate star selection. No upper bound excluding these configurations on genuine maxima follows yet.

[Box check](../erdos142-binary-join/rooted_cube.py) · [Output](../erdos142-binary-join/rooted_cube.log) verify the product inequality for all 272 Boolean functions on two and three bits.

### A common remainder for a cube of moduli

Use the density-qualified rigid rounds hypotheses and parameters below. Put $\rho=g/n$ and $M=\lfloor\log_2(1/\rho)/8\rfloor$. For each maximum there is **one** subset $Y$ of size $g-o(g)$ and a family
$$
 q_v=q_0+\sum_{i=1}^M v_i h_i,\qquad v\in\{0,1\}^M,
$$
of $2^M$ distinct moduli in $[Q,2Q]$, all congruent to one modulo $D$. At each modulus there are $\gg_{k,\eta}D$ matchings of $\gg_{k,\eta}g$ source tuples on $Y$ with the rigidity properties below. No pair repeats across this entire selection. In fact before extraction a pair belongs to at most $2k(k-1)$ physical progressions across **all** these lifts together. The advantage over the longer greedy list is additive structure, not cardinality.

**Common exclusions.** Write $e_v=(1,v)$ and $H=(q_0,h_1,\ldots,h_M)$. Choose $q_0$ uniformly among integers congruent to one modulo $D$ in $[Q,5Q/4]$, and independently choose the $h_i$ uniformly among positive multiples of $D$ in $[Q/(4M),Q/(2M)]$. Put $T=10k^2 B^2$. Forbid
$$
 b(x-y)=(a e_v+a'e_w)\cdot H,\quad
 1\le b\le D,\quad |a|,|a'|\le T,\quad a e_v+a'e_w\ne0
$$
for all $x,y\in Y$, including equal sites. For any prescribed right-hand coefficient vector and target, conditioning on all but one variable with nonzero coefficient gives probability $O(MD/Q)$. For equal sites the target is always zero, so only one test per vector is needed. The probability of any zero target hit is $O_k(4^M B^4 MD/Q)=o(1)$. The expected number of violations for distinct sites divided by $g$ is
$$
 O_k(4^M B^4 M D^2 g/Q)
 =O_k(\rho^{3/4}M D^2 B^6)=o(1).
$$
Here $B=D^{k+6}$, $D\le(\log n)^\beta$ with $\beta<c/(10k+100)$ and $\rho\le(\log n)^{-c+o(1)}$. The logarithmic factor $M=O(\log(1/\rho))$ is absorbed by the strict exponent margin. Choose a realization avoiding zero and with $o(g)$ violations. Remove one site per violation and trim the final $2QB$ positions as below. The zero exclusion gives distinct moduli. For $x\ne y$ it is impossible that $q_v\mid b(x-y)$ for $1\le b\le D$, since the quotient has magnitude at most $Dn/Q\le 2DB^2$. Hence all the individual separation conclusions hold.

**Global interpolation.** Suppose two physical progressions at $q_v,q_w$ have the same source pair in the same ordered slots $i<j$. For any other slot $l$ write
$$
 (j-i)x_l-(j-l)x_i-(l-i)x_j=q_v a_l.
$$
Here $a_l$ is an integer of magnitude at most $3kB$ by substituting the row offsets and dividing their affine combination by $D$, using coprimality. Some $a_l$ is nonzero since the source sequence is not affine. Subtract the corresponding equation of the second word. If $v\ne w$, the vector $a_l e_v-a'_l e_w$ at that slot is nonzero, contradicting the exclusion even if the two third sites coincide. If $v=w$, individual separation gives identical source tuples and the first defect fixes the modular label triple up to reversal as below. This proves the multiplicity bound.

**Selection across all indices.** Take maximal disjoint physical matchings independently, each of size at least $(\eta-o(1))Dg/k$. Connect words that share a source pair, even between moduli. The degree is bounded in terms of $k$ by global interpolation. Keep the first in each closed neighborhood under independent uniform priorities. The expected count at each modulus is $\gg_{k,\eta}Dg$, and variance is $O_k(Dg)$ since only pairs at distance at most two can interact. Chebyshev and $2^M=n^{o(1)}$ give simultaneous counts of that order. Coloring by shared sites separately at each modulus gives the asserted rounds as below.

**A common row sequence on affinely independent vertices.** Before coloring, each modulus retains at least $\lambda Dg$ physical words for some fixed $\lambda>0$. Each modular label sequence contributes at most $g$ by physical disjointness in its first row. Since there are at most $D^2$ sequences, at least $\lambda D/2$ of them contribute at least $\lambda g/(2D)$ each. Thus one sequence meets this threshold at $\ge\lambda 2^M/(2D)$ vertices. A real affine subspace of dimension $r$ contains at most $2^r$ cube vertices by projecting injectively onto $r$ coordinates. Hence the successful vertices span dimension at least $M-\log_2 D-O_{k,\eta}(1)$, larger than $M/2$ eventually by the chosen exponent. At each such vertex the selected words for this sequence have site degree at most $k$ since each slot has a fixed row. Greedy disjoint extraction retains $\gg_{k,\eta}g/D$ words with the **same** normalized vector. Affine independence concerns the binary index vectors, not their scalar moduli. This does not ensure a full subcube or an upper bound excluding these configurations.

[Finite check](../erdos142-binary-join/cube_rounds.py) · [Output](../erdos142-binary-join/cube_rounds.log) check nonvanishing of the mixed coefficient vector for distinct vertices through dimension six.

### Simultaneous short-relation exclusion around a common site

Use the density-qualified block drop, parameters $n,g,D,B,Q,\eta$ and successful representatives of the rigid rounds argument below. Write $\rho=g/n$. Fix an integer $R\ge2$ with $(k-1)R\le\lfloor D/k^2\rfloor$, and let
$$
 M=\left\lfloor\frac{\log(1/\rho)}{4(k-1)\log(2R+1)}\right\rfloor .
$$
For fixed $R$ this tends to infinity. One can select $M$ distinct good moduli with **one** source matching of size $\gg_{k,\eta}g$ per modulus so that at every site $x$ all differences $y-x$ to other sites in all incident tuples, indexed with multiplicity, have no nonzero integer relation with coefficients of magnitude at most $R$. This controls relations among different tuples, not just within each tuple. In particular no pair repeats. The tuples can additionally be restricted to a nonempty subfamily of minimum positive site degree $\gg_{k,\eta}M$.

**Counting one proposed relation.** Fix a root $x$, a slot $r$ for it, a nonconstant modular label sequence $u_l$, and coefficients $a_l$ for $l\ne r$ bounded by $R$, not all zero. Prescribe
$$
 \sum_{l\ne r}a_l(x_l-x)=C
$$
for any fixed integer $C$. A physical progression with step $p$ has
$$
 D(x_l-x)=(l-r)p-q(b_{u_l}-b_{u_r}).
$$
Consequently $A p-Fq=DC$ where $A=\sum a_l(l-r)$ and $F=\sum a_l(b_{u_l}-b_{u_r})$. If both vanished the proposed left side would vanish identically on this label sequence. Such a sequence cannot contribute a tuple on any good remainder, by the single-tuple rigidity below with root coefficient $-\sum a_l$. If $A=0$ and $F\ne0$, at most one modulus is possible. Otherwise choose $l\ne r$ with
$$
 (l-r)F-A(b_{u_l}-b_{u_r})\ne0.
$$
Such a slot exists because the label offsets are not affine. The two equations determine $q$ from $x_l$, giving at most $g$ possibilities. Summing over slots for the root and over label sequences costs at most $kD^2g$ possible moduli per prescribed coefficient pattern and target. For each modulus fix in advance a single matching of size at least $\lambda g$ from the rigid rounds construction, where $\lambda>0$ depends only on $k,\eta$. At most one of its tuples uses the given root.

**Induction.** After $s<M$ choices, each root has at most $(k-1)s$ old indexed differences. A new relation must involve the new tuple. Thus there are at most $(2R+1)^{(k-1)(s+1)}\le\rho^{-1/4}$ choices of coefficients, including those determining the old target $C$. Over all $g$ roots, the total number of spoiled matching entries across the remaining moduli is at most $kD^2g^2\rho^{-1/4}$. There are still $\gg Q/D$ candidates since $M=O(\log n)$ and $Q=n^{1-o(1)}$. The mean number spoiled divided by $g$ is therefore
$$
 O_k(D^3 B^2\rho^{3/4})=o(1)
$$
by the parameter choice below. Select a modulus losing at most this mean and discard all spoiled entries. Within its matching the tuples are disjoint, so no further relation through a common root is introduced. This proves the assertion with at least $\lambda g/2$ tuples per modulus.

**A core and a counting limit.** Iteratively discard all tuples through any site of positive degree below $\lambda M/4$. At most $g$ sites are processed, so at least $\lambda Mg/4$ tuples survive. At a remaining root of degree $h$ there are $(k-1)h$ distinct neighbors. All sums of their differences with coefficients in $\{0,\ldots,R\}$ are distinct, giving
$$
 (R+1)^{(k-1)h}\le 1+2nR(k-1)h.
$$
This elementary bound allows degree of order $\log n$ for fixed $R$, whereas the construction forces only order $\log(n/g)$. It does not contradict the drop. The selection here is separate from the larger collection below and does not assert simultaneous exclusion through roots in that entire collection.

[Elimination check](../erdos142-binary-join/rigid_stars.py) · [Output](../erdos142-binary-join/rigid_stars.log) cover 882,740 nonzero-slope cases of the determinant identity.

### Simultaneous rigid matchings at small coefficient range

Suppose A1 fails with a fixed margin along lengths of density at most $(\log N)^{-c}$ for fixed $c>0$. This density qualification holds for triples by the estimate used in BF.3. For any fixed $\alpha>0$ the block drop can be selected with $D$ a positive power of $\log n$ up to constant factors, $B=D^{k+6}\le(\log n)^\alpha$ and $r_k(Dn)\le(1-\eta)Dg$ for fixed $\eta>0$, where $g=r_k(n)$. On **each** maximum at such a length one can select
$$
 \gg_{k,\eta} \frac{n}{g B^2 D^3}
$$
different moduli $q\in[Q,2Q]$, $Q=\lfloor n/B^2\rfloor$. This number diverges. Each modulus supports $\gg_{k,\eta} D$ matchings of $\gg_{k,\eta}g$ source tuples each. Within a matching all sites are distinct. No unordered source pair repeats anywhere, including between moduli. Every tuple has consecutive second differences $qt_i$ with $1\le |t_i|\le2B$. The magnitudes used at each modulus have no ratio of distinct values with numerator and denominator at most $D$. Every tuple avoids all nonzero translation-invariant integer relations of coefficient size at most $\lfloor D/k^2\rfloor$.

**Parameters and representatives.** Use the mesh subdivision and bounded row-count adjustment of the vector drop proof, taking the fixed subdivision count sufficiently large that $D\le(\log n)^\beta$ with
$$
 \beta<\min(\alpha/(k+6),c/(10k+100)).
$$
Equal subdivision also gives $D\asymp(\log n)^{K/J}$ for the fixed mesh constant $K$ and subdivision count $J$. We have $\gcd(D,k!)=1$ and $g/n\le(\log n)^{-c+o(1)}$ by the density transfer below. Choose one set of representatives $b_i=i+Dz_i$ as in the random row proof, with $0\le z_i<B$. Require simultaneously that each nonconstant modular length-$k$ sequence has admissible signed vector, and distinct modular triples up to endpoint reversal have nonzero magnitudes with no equality or ratio of the indicated sizes. The failure probability is at most
$$
 [D^2(2D+1)^{k-2}+D^2+2D^6]/B=o(1)
$$
by the vector and ratio arguments below. There are no repeated-endpoint modular triples since $D$ is odd. Fix successful representatives for the whole construction.

**Choosing moduli.** Try the $\gg Q/D$ integers $q\equiv1\bmod D$ in the indicated interval. For each remove sites from the maximum so distinct remaining sites $x,y$ never satisfy $q\mid b(x-y)$ for $1\le b\le D$. One deletion per offending pair suffices. For fixed $x,y,b$, the positive quotient $b|x-y|/q$ has at most $bn/Q$ choices and determines $q$. Thus mean deletions are
$$
 O(g^2D^3 n/Q^2)=o(g)
$$
by the parameter choice. At least half the moduli permit $o(g)$ deletions by taking twice the mean. Also trim the last $qB$ positions at cost $o(g)$ by the separated product bound. Call the remainder $Y_q$.

**Rigidity.** Use rows $Dx+qb_i$ as below. In a physical progression the source tuple is affine modulo $q$ since $D$ is invertible there. It is not constant as an integer tuple since all second differences are nonzero. The first two sites must differ by separation, since a zero modular step forces all sites equal. The same separation excludes repetitions at any slot distance below $k$. For a translation-invariant relation $\sum a_i x_i=0$ of the stated size, reduction modulo $q$ gives
$$
 q\mid (x_1-x_0)\sum i a_i .
$$
The absolute index sum is at most $D$, so it vanishes. The affine part now cancels in the second difference expansion below. The resulting coefficients $\sum_{i>s+1}(i-1-s)a_i$ have magnitude at most $D$ and cannot all vanish for a nonzero relation, by backwards substitution and the two vanishing moments. This contradicts admissibility.

**Pair multiplicity and extraction.** A maximal disjoint physical matching has size at least $(\eta-o(1))Dg/k$. For a prescribed source pair in prescribed ordered slots $i<j$, every slot $l$ satisfies
$$
 (j-i)x_l\equiv(j-l)x_i+(l-i)x_j\pmod q,
$$
so separation gives at most one source value at every slot, without dividing by $j-i$ modulo a composite. The first signed defect then gives the first modular label triple up to endpoint order, hence at most two label sequences. Thus a source pair belongs to at most $2k(k-1)$ physical words. Greedily keeping a word and discarding all sharing a pair leaves $\gg_{k,\eta}Dg$ words. A source site occurs at most $D$ times by physical disjointness. Greedy coloring by shared sites uses at most $kD$ colors. Each color contains at most $g$ words, so $\gg_{k,\eta}D$ colors each have $\gg_{k,\eta}g$ words, by discarding classes smaller than half the average over $kD$ colors.

**Avoiding earlier pairs.** Before extracting at a new modulus, discard physical matching entries containing previously used pairs. A fixed pair in slots $i<j$ and a fixed modular label sequence determine at most $g$ possible moduli: choose a third slot $l$ where the label offsets $b_{u_l}$ are not on the affine line through the two fixed slots. Such a slot exists by nonzero second differences. The physical affine equation at these three slots determines $q$ from $x_l$. Thus each pair spoils $O_k(D^2g)$ entries over all good moduli by the multiplicity bound. After $s$ selections at most $O_k(sDg)$ pairs have been used. Averaging over the good unused moduli bounds the mean spoilage by $O_k(sD^4g^2/Q)$. For $s\le c_{k,\eta} Q/(D^3g)$ with sufficiently small constant, at least half the original good moduli remain available and some matching loses at most $\eta Dg/(4k)$ entries. Extraction still gives the claimed orders. This proves the simultaneous version.

The small bound is on the normalized coefficients. Actual defects can be of order $n/B$. This argument gives necessary packings and does not bound their size from above on genuine optimizers.

### Which repetitions can carry a block loss?

In the signed vector test below take an admissible $t$ and $D>2k^2$. Every tuple with second differences $qt$ has distinct secant slopes
$$
 (x_j-x_i)/(j-i),\qquad 0\le i<j<k .
$$
Indeed write $x_l=x_0+l(x_1-x_0)+q\sum_{s=0}^{l-2}(l-1-s)t_s$. Equating two slopes and clearing denominators gives an integer relation with coefficients bounded by $2k^2$, since each coefficient difference before division by a slot distance has magnitude at most that distance. It is nontrivial: distinct ordered intervals define different linear functionals on arbitrary tuples, and their difference already vanishes on the affine part. Thus at most one pair of slots can repeat a value. Fixing such a pair determines the first gap and leaves only translation free.

**Increasing the offset range to rule out all short relations.** There is also a different regime of the same block test. Keep its $n,D,g,\eta$, take $q=1$, and allow any integer $B\ge D^{k+3}$ with $r_k(B)=o(g)$. The proof below of the vector mass bound uses only these inequalities on $B$, so it still applies. Given $R\ge1$, call a tuple rigid here if
$$
 \sum_{i=0}^{k-1} a_i x_i\ne0
 \quad\text{for every nonzero integer vector with }
 \sum_i a_i=0,\quad |a_i|\le R.
$$
In particular all sites are distinct. If
$$
 (2R+1)^{k-1}(g/B)^{k-2}=o(1/D),
$$
then even after restricting to these tuples the sum of the individual minimum covers over admissible vectors outside any allowed exceptional family $F$ is at least $\eta B^{k-2}g/(3kD)$.

To see this, there are at most $(2R+1)^{k-1}$ possible relations, since the last coefficient is determined by the others. Fixing all but one site with nonzero coefficient determines the omitted site. Hence at most $(2R+1)^{k-1}g^{k-1}$ ordered tuples are lost over **all** vectors together, since each tuple has a unique second difference vector. Restoring them to the cover costs at most one site per tuple. The size assumption makes this loss negligible. In fact a **single** realization of the random rows forces at least $\eta g/(2k)$ disjoint rigid supports in the union of the admissible families outside $F$. The expected cost of deleting one physical site for each nonrigid tuple at each matching label sequence is at most $D^2 B^{-(k-2)}(2R+1)^{k-1}g^{k-1}=o(Dg)$. Together with the excluded-sequence payments below this is at most $(\eta/8+o(1))Dg$ in expectation. Choose a realization no more expensive. A maximal disjoint family of remaining rigid supports can clear every remaining physical progression by removing all copies of its sites at cost at most $kD$ per support. The physical deletion demand is at least $(\eta-o(1))Dg$, giving the claim.

**A density dichotomy.** For example suppose A1 fails with fixed margin along lengths $N$ with $r_k(N)/N\le(\log N)^{-c}$ for some fixed $c>0$. The shorter mesh argument can take $D\le(\log n)^{c/4}$ and $B=\lfloor n/\log\log n\rfloor$. To justify the density transfer, the selected starting exponent differs from $\log_2 N$ by $O_k(\log\log N)$, so the length ratio in either direction is at most a fixed power of $\log N$. When $n\ge N$ subdivision gives $g/n\le2r_k(N)/N$. When $N/4<n<N$ monotonicity gives the same comparison with factor four. Otherwise the separated product gives $r_k(N)\ge g r_3(\lfloor N/(2n)\rfloor)$, losing only $\exp(O_k(\sqrt{\log\log N}))=(\log N)^{o(1)}$ in density by the digit bound. Thus $g/n\le(\log n)^{-c+o(1)}$. The trim is negligible by the separated product, and $R=\lfloor(\log n)^{c/(4k)}\rfloor$ satisfies the condition for all $k\ge3$.

Consequently either the rigid conclusion occurs on a failing subsequence, or along the given fixed-margin failures the density exceeds every fixed inverse power of $\log N$ eventually. The triple density estimate used in BF.3 excludes the latter case for triples. The larger range $B$ sacrifices the polylogarithmic restriction on defects. Neither case yields a contradiction by itself.

[Secant check](../erdos142-binary-join/rigid_drop.py) · [Output](../erdos142-binary-join/rigid_drop.log) compare 2,552,004 pairs of slot intervals through k=40.

### A block drop forces a spread of independent defect vectors for all k

Fix $k\ge3$, $d=k-2$, and $\alpha>0$. If A1 fails, there are infinitely many $n$ with a row count $D\to\infty$, $B=D^{d+5}\le(\log n)^\alpha$ and a fixed $\eta>0$ such that
$$
 r_k(Dn)\le(1-\eta)Dg,\qquad g=r_k(n),\qquad \gcd(D,k!)=1.
$$
Fix any maximum $A\subset[0,n)$ and any $1\le q\le n/(B\log\log n)$ coprime to $D$, including $q=1$. For each signed vector $t\in[-2B,2B]^d\cap\mathbb Z^d$ let $\tau(t)$ be the minimum site cover of all ordered source tuples in $A$ with consecutive second differences $qt_i$, allowing repeated entries. Call $t$ admissible if
$$
 a\cdot t\ne0\quad\text{for all }0\ne a\in[-D,D]^d\cap\mathbb Z^d .
$$
Even after excluding an arbitrary set $F$ of at most $\eta B^d/(8D)$ vectors,
$$
 \sum_{t\ {\rm admissible},\ t\notin F}\tau(t)
 \ \ge\ \frac{\eta B^d g}{2kD}.
$$
In particular at least $\lfloor\eta B^d/(8D)\rfloor$ admissible vectors each have disjoint source matchings of size at least $\eta g/(2k^2 5^d D)$. These matchings are separate, without a disjointness claim between vectors.

**Row count.** Apply the shortened mesh argument below with $\beta=\alpha/(2d+12)$ to get a power of two $D_0$ and a fixed positive relative loss. Increase $D_0$ to the next integer $D\equiv1\bmod k!$ (allow equality). Subdivision adds at most $k!g$ to the rank, so at least half the relative loss remains eventually. This proves the first assertion.

**Random rows.** Trim $A$ to $Y=A\cap[0,n-qB)$ losing $o(g)$ uniformly as below. Independently take $b_i=i+Dz_i$ with $z_i$ uniform in $[0,B)\cap\mathbb Z$ for each $0\le i<D$. Form the $D$ disjoint rows $Dx+qb_i$ for $x\in Y$. No freeness assumption on the representatives is required. Every physical progression has a label sequence $u_s=u+sv\bmod D$ with $v\ne0$, because a constant row is free. The $k$ labels are distinct since every positive slot distance is a unit modulo $D$.

For each of the $D(D-1)$ sequences set $t_s=-\nabla^2 b_{u_s}/D$, using differences along the sequence. Every vector has probability at most $B^{-d}$: after the first two variables are fixed, the recursion specifies each remaining variable uniquely. For each nonzero integer $a$ the probability of $a\cdot t=0$ is at most $1/B$ by conditioning on all variables except the variable two slots beyond the last nonzero coefficient. Therefore the expected number of sequences with inadmissible vector is at most $D^2(2D+1)^d/B=o(1)$. The expected number with vector in $F$ is at most $\eta D/8$.

**Paying for excluded sequences.** For each inadmissible or excluded sequence remove its entire first row at cost at most $g$. For each other sequence remove copies of a minimum cover of its source tuples in all $k$ indicated rows. The physical union remaining is free since physical second differences vanish precisely when the source differences satisfy the prescribed equations. Comparing expected cost with the necessary $D(|Y|-(1-\eta)g)$ gives
$$
 (\eta-o(1))Dg\le (\eta D/8+o(1))g+
 \frac{kD^2}{B^d}\sum_{t\ {\rm admissible},\ t\notin F}\tau(t).
$$
This implies the displayed estimate. Take $F$ to contain the largest admissible costs up to the stated limit. There are at most $(5B)^d$ terms left, so their maximum is at least $\eta g/(2k5^d D)$. Every removed top term is at least as large. The union of a maximal disjoint matching covers its family, giving the claim.

The averaging works even if $F$ is chosen after seeing the optimizer and modulus. For $k\ge4$ admissibility excludes alternating, constant and all other short linear relations between coordinates. For triples it excludes only zero, so the separate ratio test below still matters. The estimate does not preclude large costs on a genuine optimizer and does not prove A1.

[Finite check](../erdos142-binary-join/vector_drop.py) · [Output](../erdos142-binary-join/vector_drop.log) verify the vector multiplicity bound on 61,304 assignments at small alphabet sizes.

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

### A fixed block drop forces linearly many disjoint approximate progressions

Use the sparse mesh below. Put $n=2^{j_l}$, $D=2^{j_{l+1}-j_l}$, $g=r_k(n)$ and $\eta=1-r_k(Dn)/(Dg)=1-\exp(-E_l)$. There is an integer $B=\exp(O(\sqrt{\log D}))$ with the following property for every maximum $A\subset[0,n)$ and **every odd positive** $q$. Form the family of ordered tuples of $k$ source sites from $A$, allowing repeated entries, with
$$
 x_{i+2}-2x_{i+1}+x_i=q t_i,\qquad 1\le |t_i|\le 2B
 \quad(0\le i<k-2).
$$
Let $\tau_q$ be its minimum source cover size and $\nu_q$ its maximum number of disjoint supports. Then
$$
 \eta g\le r_k(qB)+\tau_q\le r_k(qB)+k\nu_q.
$$
In particular if A1 fails there is a fixed $c>0$ and infinitely many mesh starts where **every** maximum has at least $cg$ disjoint supports at each odd $q\le n/(B\log\log n)$. The matchings need not be disjoint between different moduli. Here $B=\exp(O_k(\sqrt{\log\log n}))=(\log n)^{o(1)}$. This replaces a vanishing one-step demand by a fixed fraction at the cost of allowing a range of defects.

**Small representatives.** Color $[0,D)$ with $C=\exp(O(\sqrt{\log D}))$ colors whose classes are triple-free. To see this, take a triple-free set of size $r_3(D/2)$ inside $[0,D/2)$ and translate it cyclically modulo $D$. Each color class is even cyclically triple-free since the original integer second differences have magnitude below $D$. Greedily cover the remaining sites by translates, catching at least a fraction $r_3(D/2)/D$ each time by averaging. The digit lower bound gives the stated color count including the logarithmic factor. Assign the colors distinct values $z$ from a triple-free set of nonnegative integers below $C^3+1$, possible by base-three digits zero and one. For site $i$ use
$$
 b_i=i+4D z(i),\qquad 0\le b_i<DB,\qquad B=4(C^3+1)+1.
$$
These representatives are triple-free: a vanishing second difference forces that of the indices to vanish by magnitude, hence the three color values are equal by palette freeness. The color class then forces equal indices.

**Joining.** From $A$ remove a minimum cover and the last $qB$ positions, losing at most $\tau_q+r_k(qB)$ sites. From each remaining $x$ take every $Dx+qb_i$. These all fit in $[0,Dn)$ and are distinct by reduction modulo $D$, since $D$ is a power of two and $q$ is odd. In a physical progression the row indices are affine modulo $D$. Constant indices give a forbidden progression in the source. Otherwise consecutive indices differ, so every consecutive second difference of the representatives is nonzero by triple freeness. It is divisible by $D$ and smaller than $2DB$ in absolute value. The source tuple therefore belongs to the removed family. The joined set is free, proving the first inequality. The union of a maximal disjoint family covers, proving the second.

The trim is uniformly $o(g)$ in the stated range by the separated product $g\ge r_k(qB)r_3(\lfloor n/(2qB)\rfloor)$, whose second factor tends to infinity. The score conclusion follows from the sparse test below. Conversely it suffices for A1 to find at each mesh start one maximum and one such modulus with $\nu_q=o(g)$. This sparsity statement is unproved.

**A restriction on the converse test.** For triples the broad family contains both defects $q$ and $2q$. On a source injective modulo $q$, deleting their common cover leaves two disjoint free translates at spacing $q$ (a mixed triple would give one of the two defects). Hence the cover there is at least $|A|-r_3(n+q)/2$, even without any block loss. The broad test can therefore be too strong. For a sharper test one may retain only tuples with the **exact** coefficient vector $t_i=-(b_{u_{i+2}}-2b_{u_{i+1}}+b_{u_i})/D$ from a nonconstant affine label sequence modulo $D$ and require the resulting physical progression to be increasing. The same joining proof applies. It is this smaller family that needs further control.

**Excluding the two smallest coefficients.** The cyclic coloring and spacing four used above give more. For any three successive indices in a nonconstant modular progression, their colors cannot all coincide. The palette second difference is therefore nonzero. The index second difference divided by $D$ belongs to $\{-1,0,1\}$, so the actual coefficient has magnitude at least three and is never two modulo four. Thus the result still holds after restricting every $t_i$ to $3\le|t_i|\le 2B$ and $t_i\not\equiv2\pmod4$. This excludes the specific automatic pair $1,2$, but need not exclude all doubled pairs. In particular the broad restriction is not known to imply a useful upper bound.

[Arithmetic check](../erdos142-binary-join/block_transversal.py) · [Output](../erdos142-binary-join/block_transversal.log) use singleton cyclic colors to test coefficient restrictions, not the asymptotic color count.

### A sparse sufficient test for A1 allowing isolated larger joining losses

Let $d_i=r_k(2^i)/2^i$, and $Q(N)=C_{H(N)}(N)/r_k(N)$ with the price in A1. Fix $K=8k+8$. Start at $j_0=4$ and set
$$
 j_{l+1}=j_l+\lceil K\log_2 j_l\rceil,\qquad
 E_l=\log(d_{j_l}/d_{j_{l+1}}).
$$
Then
$$
 0\le\limsup_{N\to\infty}\log Q(N)
 \le\limsup_{l\to\infty}(E_{l-1}+E_l).
$$
In particular **$E_l=o(1)$ alone suffices for A1**, hence for the independent estimator via A2–A3. This uses one rank comparison per disjoint block, with no prescribed rate of convergence.

**Proof.** Choose $j_l$ nearest to $\log_2 N$. Put $a=2^{j_{l-1}}$, $b=2^{j_{l+1}}$ and $v=H(N)$. Both $N/a$ and $b/N$ are at least $j_l^{K/2+o(1)}$ by the half spacings. The prime-power partition comparison below gives
$$
 C_v(N)/N\le(1+Pa/N)d_{j_{l-1}}
$$
with $P=O_k(v\log N)=O_k(j_l^{4k-3})$. Indeed weight strides $p^t\le P$ by $\log p$ with total weight at least $v\log N$ using the elementary lcm bound. Split each residue row into blocks of length $a$ and a tail. Deleting one site per internal progression costs on average at most $e_k(B)/v$ on a trial set $B$ since the sum of log weights dividing a step is at most $\log N$. There are at most $N/a+P$ pieces. Conversely $r_k(b)\le\lceil b/N\rceil r_k(N)$ by subdivision. Thus
$$
 Q(N)\le(1+Pa/N)(1+N/b)\exp(E_{l-1}+E_l).
$$
Both errors vanish uniformly, as claimed. In particular fixed score excess forces at least one neighboring disjoint block to have a fixed positive log drop. Only $O_k(J/\log J)$ comparisons start in $[J,2J)$, and at most $O_k(\sqrt J/\eta)$ have $E_l\ge\eta>0$ by telescoping and the digit product estimate (152).

**Separation from the pointwise target at the level of rank profiles.** The B2 bound $e_i=d_i/d_{i+1}-1=o(1/\log i)$ implies the test by summation. The reverse does not follow from monotonicity, subadditivity and the elementary digit lower bound alone. To see this take a continuous piecewise linear function $f$ with $f(0)=0$, initial slope one, and multiply its slope at each $2^{2^t}$ for integers $t\ge4$ by $1-1/\sqrt t$. Put $R(n)=\lceil f(n)\rceil$. This is nondecreasing and subadditive by concavity before rounding, with increments zero or one. Its density tends to zero but is at least $\exp(-O(\sqrt{\log\log n}))$ for large $n$ by multiplying the slope factors.

On a mesh block starting at $j=j_l$, the interval of logarithmic indices from $j-\lceil\sqrt j\rceil$ to $j_{l+1}$ contains at most one slope change eventually. Relative to the slope at the start of this enlarged interval, both endpoint densities are $1+o(1)$: the possible change is a vanishing fraction, and all earlier lengths contribute at most $2^{-\lceil\sqrt j\rceil}$ in absolute density, negligible by the slope bound. Rounding is negligible too. Yet at $i=2^t$ the average slope up to $2^i$ is at least the pre-change slope, and the next interval of equal length has the reduced slope. Hence $2R(2^i)/R(2^{i+1})-1\ge(1-o(1))/(2\sqrt t)$, violating the pointwise target. This is an abstract profile, not an extremal-set construction.

The missing assertion is uniform vanishing of the disjoint block drops for the actual ranks. Sparsity alone does not imply it.

### Collective savings at the triple cap-to-size ratio

The number of sites alone does not eliminate the collective-saving obstruction. Let $q$ tend to infinity through primes, $L_0=\log\log q$, $\gamma>1$ fixed, $m=\lceil\exp(L_0^\gamma)\rceil$, $n=\lceil4qmL_0^3\rceil$, $L=\log\log(2n)$. There are triple-free sources of size $G$ injective modulo $q$ in $[0,n)$ with
$$
 s=\lceil G/(48L)\rceil,\qquad U_s=ms-m
$$
on the full list of odd multiples through $(2m-1)q$. Any strict saving below $ms$ requires uncapping all $m$ heights and buying at least $m^2-m+1$ global pairs. This matches the cap formula for $\delta=1/L$ with source size substituted for rank. It does **not** match the rank or the B1 local cover lower bound.

**A common baseline.** Put $a=\lceil\sqrt m\rceil$, $b=a^4$. Use one block with tags $i=0,1,2$ and four integer coordinates $x$. For tags zero and two use $[0,3a)^4$, and for tag one use $[a,2a)^4$. The lift coefficient of a site is $\|x\|^2+{\bf1}_{i=2}$. Residue digits will enforce coordinatewise midpoint equations. Constant-tag triples then have even defect coefficient and a zero coefficient only for identical sites. Nonconstant tag triples have coefficient $1+2\|v\|^2$ for coordinate step $v$, so all odd supports meet the $b$ middle tags.

For each $0\le t<m$ choose a four-square representation $\|v_t\|^2=t$ with nonnegative coordinates. Each middle vector $x$ gives the support with tags $0,1,2$ at $x-v_t,x,x+v_t$. These are disjoint at a fixed height, and any pair determines $v_t$ by dividing the vector difference by the tag difference. Thus for any uncapped set of heights $S$ the exact cost on this block is $b|S|$, even allowing global pairs.

**A cycle of shared payments.** Make the $m$ heights the vertices of a cycle, with $m$ parallel copies per edge. Each edge copy has its own four-site block as in the graph construction below: for odd indices $u<v$ use tags $0,1,2,3$, all coordinates zero, and coefficients $0,0,u,2u+v$. Its only odd supports are the consecutive tag triples at its two heights. Each incident block costs one if at least one of those heights is uncapped.

Set $s=b+m+1$ and $G=\lfloor48Ls\rfloor$. The baseline uses $163b$ sites and the edge blocks $4m^2$, together less than $G$ eventually. Add singleton blocks up to $G$. The ceiling identity follows since $48L>1$.

**Arithmetic realization.** Assign distinct nonnegative block labels from a triple-free set of size $G$ in an interval of polynomial length in $G$, using base-three digits zero and one. In each block append to its label a tag in radix eight and then four digits in radix $6a$ to obtain a residue $r$. For singletons use zero tag, digits and coefficient. Use $r+qc$ with the specified coefficient $c$. Residues are distinct and below $q/4$ eventually since $G=m^{O(1)}=q^{o(1)}$. Every equation of defect divisible by $q$ forces exact equality of the residue midpoint. Reading digits backwards forces coordinatewise equality of second differences to zero and hence a common block. The coefficient tests prove freeness and the asserted odd supports. All sites are $O(qm)$ so both lifted rows fit without clipping.

**Bill.** For nonempty proper $S$ there are at least $|S|+1$ incident cycle edges before multiplicity. Thus any such solution costs at least
$$
 s(m-|S|)+b|S|+m(|S|+1)=ms+m-|S|>ms.
$$
With every height uncapped the exact bill is $mb+m^2=ms-m$. The edge blocks have $2m^2$ supports and only a shared pair can pay for two. Since the baseline costs at least $mb$, strict saving needs more than $m^2-m$ shared pairs.

**Why this stops short.** Here $G=n^{o(1)}$, whereas the genuine rank is $n^{1-o(1)}$. More importantly each individual height costs $b+2m$ before capping, just above $s$. Under the triple B1 lower bound in BD.4 it would cost at least $(36-o(1))s$. Under prime separation each global pair meets at most three heights. Replacing it at each affected height by a local endpoint then shows that any uncapped set with individual costs at least $3s$ cannot save. Thus a bounded search for collective savings at this cap cannot bypass the need for an independent contradiction to the large local costs.

### No bounded collective-saving search follows from separation alone

For every integer $s\ge2$ there is a triple-free source injective modulo an arbitrarily large prime $q$ on the full $m=2s$ odd heights $q,3q,\ldots,(2m-1)q$ for which the combined cost at cap $s$ equals $ms-s$. Every strict saving below $ms$ requires all heights uncapped and at least $2s(s-1)+1$ global pair purchases. This is an obstruction for general separated sets, with no maximality assertion.

**Realizing an arbitrary simple graph.** Label its vertices by distinct positive odd indices $u$ and use heights $uq$. For each edge $u<v$ assign a different integer $b$ from a finite triple-free set of nonnegative integers (powers of three suffice). Choose an odd prime $q>4(10\max b+4)$. Include four sites
$$
 x_i=10b+i+q c_i,\quad i=0,1,2,3,\qquad
 (c_0,c_1,c_2,c_3)=(0,0,u,2u+v).
$$
Choose the ambient interval large enough to avoid clipping in the doubled lift at every height. Residues are distinct. Any equation with defect divisible by $q$ gives exact equality of the second difference of the residues to zero by their range. Since the digit second difference has magnitude at most six, the three block indices have zero second difference, so are identical. Within a block only the consecutive triples of digits have zero second difference apart from constant triples. Their actual defects are $uq$ and $vq$. This proves freeness and shows that exactly the two intended supports occur per edge. Both occur physically since a positive defect puts the endpoints in the even row and the center in the odd row. The only shared pair within this block is $\{x_1,x_2\}$. No pair covers any support from another block.

If $S$ is the set of uncapped heights, the minimum bill with this choice is exactly
$$
 s(m-|S|)+|\{e:e\cap S\ne\varnothing\}|.
$$
Indeed each incident edge needs one payment in its own block and the shared pair suffices. For the complete graph on $2s$ vertices this equals $ms+|S|(2s-1-|S|)/2$. Only the full set saves anything. With all vertices uncapped the $2s(2s-1)$ supports must be paid individually except that a shared pair can discharge two. A strict saving therefore needs at least $2s(2s-1)-ms+1$ shared pairs. Buying exactly that many and paying the other supports locally suffices.

This construction allows arbitrarily large primes and arbitrarily small height-to-ambient-length ratios by padding the interval. It does not maintain extremal density or the B1 relation between size, length and cap. In particular it cannot rule out bounded savings for genuine optimizers.

**Separate finite search.** [Enumeration](../erdos142-binary-join/separated_saving.py) and [results](../erdos142-binary-join/separated_saving.log) found no collective-only strict saving below two full caps for the untrimmed, unclipped equation families of maxima at lengths 9 through 35, testing primes at least five with $3q<2n$ and injective residues. There were 70 eligible maximum and prime cases, 33 with both heights active. The test requires the local costs to reach both caps and no single pair plus optimal local completions to give a saving. Cap one cannot give a collective-only saving. This narrow search has no asymptotic implication.

[Construction check](../erdos142-binary-join/separated_clique.py) · [Output](../erdos142-binary-join/separated_clique.log) verify all modular supports and 5,456 choices of uncapped sets for caps two through six.

### Exact branching for the combined cost in (259)

For triples take the remaining mixed words at each odd height after any clipping and earlier payments. Write $\mathcal E$ for this indexed family and $U(\mathcal E)$ for its integral combined cost with unit local sites, unit global source pairs and cap $s$ per height. Project each word to its two endpoint sources. They have opposite parity. More generally choose any opposite-parity pair in each support, so this argument works whenever such projections exist.

At each height take a maximum matching of the projected graph truncated to $s$ edges, choosing one original word per matched edge. Let $W$ be the union of these indexed words and $B=|W|$. Let $C(W)$ consist of local sites and global pairs that pay for at least two members of $W$. For a resource $r$ let $\mathcal E_r$ be all words it covers. Then
$$
 U(\mathcal E)=\min\left(B,\ \min_{r\in C(W)}[1+U(\mathcal E\setminus\mathcal E_r)]\right).
$$
An empty inner minimum is infinite. Indeed $B$ is feasible by bipartite matching duality at uncapped heights and buying the other caps. Any solution costing strictly less must pay for at least two matched words with one unit resource, since each cap meets at most $s$ matched words. Branching on that resource proves equality. Each branch removes at least two words. A local site in $C(W)$ has to occur outside its projected pair in at least one matched word, and a global pair in $C(W)$ either recurs across heights or uses a site outside a projected pair within a height.

**A quantitative pruning test.** Write $a_r$ for the number of matched words paid by $r$. Any solution of cost at most $B-j$ must buy unit resources with total $\sum_r(a_r-1)_+\ge j$ over its purchases, by the same counting. In particular if the sum over all resources is below $j$ that branch cannot succeed. The argument holds for every choice of matchings. Recomputing the matchings after each purchase matters because other words can replace the removed ones.

**Collective saving.** The maximum triple-free set $\{0,1,4,5\}$ in $[0,6)$ has rank four by partition into two intervals of length three. Use all source equations at heights 1 and 3 including repetitions, with cap two. At height 1 the endpoint pairs are 01 and 45 with either endpoint as center. At height 3 they are 05 with centers 1 and 4, and 14 with either endpoint as center. Thus $B=4$. No unit purchase reduces the sum of the two matching sizes by more than one. Indeed a local purchase leaves at least one edge in its own height, and each global pair leaves at least one edge at each height, with 01 and 45 each leaving both edges at height 3. Yet buying the three pairs 01, 45 and 14 suffices. Three is necessary by considering supports 01 and 45 at height 1 and 14 at height 3. This concerns the full equation family, not a separated BF remainder.

There is a distinct-site analogue on the maximum $\{0,1,3,4,9\}\subset[0,10)$ with the same heights and cap. Keeping only distinct-site equations, the endpoint-pair and center records are $(03,1),(09,4),(14,3)$ at height 1 and $(09,3)$ at height 3. Here $B=3$. Buying 09 globally and site 3 locally at height 1 costs two, and no single resource covers everything. No single purchase reduces $B$ by two: a pair hitting height 3 cannot hit both the 09 and 14 records at height 1. This is a filtered example, without a claim of prime separation.

[Distinct-site check](../erdos142-binary-join/collision_branch.py) and [output](../erdos142-binary-join/collision_branch.log) compare 963 instances with direct recursion. The [full check](../erdos142-binary-join/collision_full.py) and [output](../erdos142-binary-join/collision_full.log) include repeated sources in 4,284 instances. The recurrence gives an exact finite search, potentially exponential. It supplies no uniform strict saving on B1 sequences.

### A one-row matching test at the original short odd heights

For $k=3$ use the clipped doubled lift at an odd height $h$, with physical rows $2A$ and $2B+h$ (dilation notation), where $A,B$ are triple-free. Delete from consideration every triple whose source support contains a pair in the shared purchase $P$. Let $\tau_h(P)$ be the remaining minimum **physical** deletion cost. No residue separation is needed.

Retain exactly $S\subseteq A$ in the first row. Let $F_h(S)$ consist of the sites $y\in B$ for which a remaining triple has midpoint $2y+h$ and both endpoint sources in $S$. Equivalently the endpoint sources satisfy $x+z=2y+h$. On $B\setminus F_h(S)$ join distinct $u,v$ when $u+v+h=2x$ for some $x\in S$ and the corresponding triple remains. Write $G_h(S)$ for this graph. Then
$$
 \tau_h(P)=\min_{S\subseteq A}
 (|A\setminus S|+|F_h(S)|+\nu(G_h(S))).
$$
Indeed the physical endpoints have the same parity, and every triple uses both rows by freeness. The first kind forces a singleton deletion. The second kind requires a vertex cover after those deletions, and $u+v$ is odd, so bipartite matching duality applies. This proves equality for arbitrary clipping and arbitrary prior pair purchases. Fixing the other row gives the symmetric test with the opposite shift. One can enumerate the smaller row. Unlike the middle-site formula, the number of binary choices is at most half the physical site count even for tiny $h$.

**Source payments in (259).** Denote the minimum residual source cover by $c_h(P)$. Then
$$
 \tau_h(P)/2\le c_h(P)\le\tau_h(P).
$$
Deleting both copies proves the first inequality and projecting a physical cover proves the second. In fact for the minimizing row choices, write $D=A\setminus S$ and choose any minimum vertex cover $C$ of $G_h(S)$. The projected cost is exactly
$$
 |D|+|F_h(S)|+\nu(G_h(S))-|D\cap(F_h(S)\cup C)|.
$$
This is an upper bound on $c_h(P)$ even for nonminimizing $S$. To minimize the projected bill at fixed $S$, one may instead take a minimum **weighted** cover with weights zero on $D$ and one elsewhere. Its cost is $\nu(G_h(S)-D)$ since every zero-weight vertex may be included. The resulting projected bill is
$$
 J_h(S)=|D|+|F_h(S)\setminus D|+\nu(G_h(S)-D).
$$
In fact $\min_S J_h(S)=c_h(P)$. Given an optimal source cover $T$, take $D=T\cap A$. Every forced site lies in $T$ and each edge left after removing $D$ and forced vertices meets $T$ outside both sets. Hence the bill is at most $|T|$, proving the reverse bound. In particular **all choices of the first row alone** suffice for an exact test of (259) after replacing its local summand by $\min(s,J_h(S_h))$. This does not require a separate search over projections. If $A=B$, the minimizing source deletion itself is among the choices for $D$, so the identity does not by itself shrink that source search space.

**Single-height consequence.** With $P$ empty and physical loss at least $R$ at a height, every $D\subseteq A$ satisfies
$$
 \nu(G_h(A\setminus D))\ge R-|D|-|F_h(A\setminus D)|.
$$
Thus whenever the forced set becomes small after a cheap first-row deletion, a matching of the remaining opposite-sign equations is necessary. The formula gives no optimizer-independent estimate making this inequality impossible.

[Seeded comparison](../erdos142-binary-join/row_matching_exact.py) · [Output](../erdos142-binary-join/row_matching_exact.log) verify both minima against direct cover recursion on 3,000 cases.

### Exact optimization over middle sites for the two-copy triple lift

Let $Y\subset[0,H)$ be triple-free and $X=Y\cup(Y+H)$. Partition $X$ into $B,M,C$ using the half-open intervals cut at $H/2$ and $3H/2$ in increasing order. Each source has exactly one representative in $M$ and one outside. Every triple crosses $H$, hence its midpoint lies in $M$. For each triple-free $S\subseteq M$ put
$$
 F(S)=(B\cup C)\cap\{2v-u:u,v\in S,\ u\ne v\}.
$$
Let $G_S$ join $b\in B\setminus F(S)$ and $c\in C\setminus F(S)$ when $b+c\in 2\cdot S$, where $2\cdot S=\{2s:s\in S\}$. Then the minimum physical deletion cost is
$$
 \tau=\min_{S\subseteq M\ {\rm triple\text{-}free}}
 \left[|M|-|S|+|F(S)|+\nu(G_S)\right].
$$
Indeed a triple with two retained middle sites forces its outer endpoint to be deleted, and all these constraints are exactly $F(S)$. A triple with just one middle site has that midpoint and one endpoint in each outer part. The remaining constraints therefore have minimum cost given by bipartite matching duality. This argument needs no parity condition. The matching graph further splits by physical endpoint parity.

**The doubled lift has no residual matching term at these heights.** For odd $H$ use $X'=2Y\cup(2Y+H)$, with $2Y$ denoting dilation. Mark the copy $2x+H$ for $x<H/2$ and $2x$ for $x>H/2$. Write $M'$ for these marked sites. Then
$$
 \tau'=\min_{S\subseteq M'\ {\rm triple\text{-}free}}
 \left[|M'|-|S|+|(X'\setminus M')\cap(2\cdot S-S)|\right].
$$
Indeed a mixed triple has both endpoints in one row by parity and its midpoint in the other. If its midpoint is $2y$ then its endpoint sources satisfy $x+z=2y-H<H$, so $y>H/2$ and at least one endpoint source is low. Both the midpoint and that endpoint are marked. If the midpoint is $2y+H$ then $x+z=2y+H\ge H$, so $y<H/2$ and at least one endpoint source is high. Again at least two sites are marked. This proves the formula by forcing all remaining outer endpoints. Equivalently deleting the unmarked site of a triple can be relevant only when its two marked sites survive.

For $Y$ and $H$ in the one-wrap lemma the first minimum is at least $\Delta-2(g-|Y|)$. The second lift can extend past $2n$, so that lower bound cannot simply be carried over. The exact first minimum still requires optimizing the free middle subset.

**Extension to short odd heights.** On $Y\subset[0,n)$ and $0<h\le n$ odd, including any clipping of the two physical rows, leave unmarked only row-zero sites with source $x<h/2$ and row-one sites with source $x\ge n-h/2$. Every midpoint is marked by $x+z=2y\pm h$. Two unmarked row-zero endpoints would give $x+z<h$, impossible for a row-one center. Two unmarked row-one endpoints would give $x+z\ge2n-h$, impossible for a row-zero center. Thus the same forced-endpoint formula holds with this enlarged marked set. In the short range it may leave nearly all physical sites marked, so this alone does not settle (259).

[Direct enumeration](../erdos142-binary-join/middle_matching.py) · [Results](../erdos142-binary-join/middle_matching.log) compare 2,564 physical minima with the two formulas for $Y\subset[0,H)$ through $H=12$.

### Exact deletion cost and an unbounded gap for the crossing graph

For a free $Y\subset[0,H)$ let $\tau$ be the unrestricted physical deletion cost on $Y\cup(Y+H)$. Assign to each physical progression any one pair consisting of one of its sites on each side of the cut. Let $G_f$ be the bipartite graph of assigned pairs, ignoring multiplicity. Then
$$
 \tau=\min_f \nu(G_f).
$$
Indeed a vertex cover of any assigned graph destroys every progression. Conversely take a minimum physical deletion set. For each progression use a deleted site and any site on the opposite side. The deletion set covers the resulting graph, so bipartite matching duality gives equality. In particular the lower bound from the dyadic gap applies to **every** assignment, including assignments chosen separately at each height.

One can optimize over subsets of just the left side. For $S\subseteq Y$ retained on the left let $\mathcal R(S)$ consist of the right portions of progressions whose left portions lie in $S$. Write $\tau_R$ for the transversal number of those right portions. Then
$$
 \tau=\min_{S\subseteq Y}(|Y|-|S|+\tau_R(\mathcal R(S))).
$$
This follows by fixing the surviving left sites. For triples first pay every singleton right portion, then solve vertex cover on the remaining right pairs disjoint from those payments. For general $k$ this is a smaller-edge-size transversal problem.

**A large gap even for sets of size comparable to rank.** Let $M\ge1$, $n=130M+1$, and take a triple-free $T\subset[0,M)$ of size $r_3(M)$. Use
$$
 Y=\{0\}\cup\{X_t=80M+1+t:t\in T\}
       \cup\{Z_t=30M+1+2t:t\in T\}.
$$
Thus $|Y|\ge 2r_3(n)/131$ by subdivision. For every $|H-n|\le2M$ this lies in $[0,H)$. It is triple-free and **every** physical triple in the two copies uses a copy of zero.

To check this, write each site as $10M c+e$ with $c\in\{0,3,8\}$ and $0\le e\le2M$. A source second difference in $\{0,\pm H\}$ requires the corresponding label difference to be $0$ or $\pm13$, since the error including the height shift is at most $6M+1<10M$. The zero case requires all labels equal, where freeness follows from $T$. The only nonzero cases are $(0,8,3)$ and its reversal, both of difference $-13$. In a physical triple the source difference is $0$ or $\pm H$ because the row indicator changes exactly once for a crossing. The nonzero case therefore requires $2X_t-Z_u=H$, or $H=n+2(t-u)$. The physical triples are precisely
$$
 (0,X_t,H+Z_u),\qquad (Z_u,X_t,H).
$$
For $H=n+2d$ let $N_d=|T\cap(T+d)|$. The crossing graph has matching number exactly $N_d$: all edges start at the corresponding $X_t$ and the edges to $H+Z_u$ form a matching. Yet $\tau=\min(2,N_d)$, since both zero copies suffice, the involved centers suffice, and for two distinct centers one can take the first displayed triple at one and the second at the other disjointly.

At $H=n$ the gap ratio is $|T|/2$ for $|T|\ge2$. Summed over the stated height interval the matching numbers total $|T|^2$ whereas total deletion cost is at most $2(2M-1)$. Even this aggregate ratio diverges by the usual digit lower bound. On the narrower interval $|H-n|\le w$ for $4\le w\le M$, partition $[0,M)$ into blocks of length $\lfloor w/2\rfloor$. Ordered pairs within blocks give a matching sum at least $|T|^2/\lceil M/\lfloor w/2\rfloor\rceil$ by Cauchy–Schwarz. The total cost is at most $2(2w+1)$, so the disparity persists on the previous logarithmically narrowed scale.

These sets are not claimed to be maxima. They rule out a uniform constant-factor comparison from freeness and constant-factor size alone. The remaining question is whether an assignment exploiting interior sites can save enough on a genuine optimizer.

[Exhaustive check](../erdos142-binary-join/interior_cover.py) · [Results](../erdos142-binary-join/interior_cover.log) compare the triples and physical costs for all free T through M=7 across 3,726 set and height cases.

### A bipartite graph for a single crossing, with an exact run count

Let $Y\subset[0,H)$ be $k$-free. In $Y\cup(Y+H)$ mark the last site $x$ before the cut and first site $H+y$ after it in each increasing $k$-term progression. Make an edge from $x$ in a left copy of $Y$ to $y$ in a right copy. For each possible step $D$ with $(k-1)D<2H$, define
$$
 R_D(x)=\max\{a\ge1:x,x-D,\ldots,x-(a-1)D\in Y\},
 \quad
 L_D(y)=\max\{b\ge1:y,y+D,\ldots,y+(b-1)D\in Y\}
$$
on occupied sites. Then the edge test is exactly
$$
 D=H+y-x,\qquad R_D(x)+L_D(y)\ge k.
$$
Indeed the edge fixes the step, and the two runs concatenate. Each run has length at most $k-1$, so all length-$k$ windows in their concatenation cross the cut and there are exactly $R_D(x)+L_D(y)-k+1$ of them when the test holds. In particular the last left and first right sites belong to every one of these windows. For fixed $D$ the edges form a matching. Also $y<D$ and $x\ge H-D$.

Write $\nu_H$ for the graph matching number. By bipartite matching duality a minimum vertex cover costs $\nu_H$ physical deletions and destroys every progression. Conversely a physical deletion set may hit a progression away from its crossing, so equality with the unrestricted deletion cost is not assumed. For the common $Y$ and $H$ of the one-wrap lemma this gives
$$
 \Delta-2(g-|Y|)\le\nu_H
 =|Y|-\max_{S\subseteq Y}(|S|-|N_H(S)|).
$$
There is no factor two on the left loss term $\Delta$. The two physical copies are paid separately. This condition holds even without coprimality.

**A count using only one end at a time.** Let $s=\lceil k/2\rceil$ and $J=[n-w,n+w]\cap\mathbb Z$. For each step $D$ let $a_D$ count $x\in Y$ with $x\ge n-w-D$ and $R_D(x)\ge s$, and $b_D$ count $y\in Y$ with $y<D$ and $L_D(y)\ge s$. Put $F=r_k(2w+1)$. Then
$$
 \sum_{H\in J}\nu_H\le
 \sum_{1\le D<2(n+w)/(k-1)}
 \left[a_D\min(F,b_D^{(1)})+b_D\min(F,a_D^{(1)})\right],
$$
where the superscript replaces $s$ by one. In fact at least one run has length $s$ or more. For fixed $D,x$ the partners $y=x+D-H$ lie in a single interval of $2w+1$ integers and in the initial region $y<D$. The reverse bound follows by fixing $D,y$. Counting edges gives the inequality. For odd $k$ double counting is possible when both sides have long runs, as it is for even $k$.

**Robustness under deletions.** The same bound holds after replacing $Y$ by any subset $Z$, with the lower bound $(2w+1)(\Delta-2(g-|Z|))$. Thus even after any $o(\Delta)$ source deletions the number of long end runs counted by $\sum_D(a_D+b_D)$ must be at least $(1-o(1))(2w+1)\Delta/F$. Equivalently a smaller count on one such remainder would contradict the assumed gap. This is a necessary estimate for that gap, with no independent upper bound at the required scale yet.

**Charging a long run at its crossing site.** For each $x$ sum $\min(F,b_D^{(1)})$ over the steps contributing to $a_D$ at $x$, calling the result $U_x$. Define $V_y$ symmetrically. Then
$$
 \sum_{H\in J}\nu_H\le\sum_{x\in Y}\min(|J|,U_x)+\sum_{y\in Y}\min(|J|,V_y).
$$
Choose a maximum matching at each height and charge each edge to a long side, breaking ties arbitrarily. Each physical site receives at most one charge per height and the previous interval count bounds its total. This refinement discounts many long runs concentrated at a few sites.

[Enumeration](../erdos142-binary-join/bridge_graph.py) · [Output](../erdos142-binary-join/bridge_graph.log) compare the crossing multiplicities with direct progression counts on 15,225 free-set and length instances.

### One wrap near the original length removes repetitions for all k

Assume only the dyadic loss $\Delta=2g-r_k(2n)\gg g/L$ with $g=r_k(n)$ and $L=\log\log(2n)$. Let $w=\lfloor n/L^3\rfloor$. For every maximum $A\subset[0,n)$ the following holds simultaneously for all integers $H\in[n-w,n+w]$ coprime to $(k-1)!$.

There are at least $(1-o(1))\Delta/(2k)$ site-disjoint length-$k$ progressions modulo $H$ represented by **distinct** sites of $A\cap[0,H)$. In the displayed order of each word all gaps equal a positive $D$ except for one negative gap $D-H$. Moreover one can select $\gg_k w/r_k(w)$ of the heights, retaining $\lfloor\Delta/(4k)\rfloor$ such words per height with no unordered pair repeated anywhere. This number of heights tends to infinity using only qualitative Szemerédi. No residue separation or quantitative density assumption on $A$ is needed.

**Proof.** Use the common subset $Y=A\cap[0,n-w)$ and the two copies $Y,Y+H$. Their union lies in $[0,2n)$ even at the largest height. Thus every deletion making it free costs at least $\Delta-2r_k(w)=(1-o(1))\Delta$ by the separated product estimate below. Each increasing progression crosses the cut once and its step satisfies $(k-1)D<2H$, so $0<D<H$. Reducing modulo $H$ gives the stated gaps. A repetition would require $(j-i)D=H$ for some $1\le j-i\le k-1$, impossible by coprimality and $D<H$. A maximal matching of source words removes at most $2k$ physical sites per member when deleting both copies of all used sites. This proves the first bound.

For clarity the one-wrap condition also gives a **rank bound**. Let $\tau_H(Y)$ be the minimum number of sites hitting all such one-wrap words in $Y$. Removing both copies of a cover gives a free set, while projecting any physical cover gives a source cover. In particular
$$
 \Delta\le 2(g-|Y|)+2\tau_H(Y).
$$
For triples and odd $H$ the one-wrap supports are exactly the triples of distinct sites in $Y$ with absolute defect $H$: if $x+z-2y=H$ then both endpoints exceed $y$, and $x,y+H,z+H$ form an increasing progression. For negative sign both endpoints are below $y$ and $x,y,z+H$ work.

**Selecting heights.** Fix a matching of $b=\lfloor 2\Delta/(5k)\rfloor$ words at each height. For two prescribed sites in prescribed slots and a fixed transition, the source word has form $x_l=u+lD-H e_l$ where $e_l$ is zero before the cut and one afterwards. Solving for $u,D$ from the two sites makes some other $x_l$ a nonconstant affine function of $H$, since the step indicator is not affine on all slots. Partitioning heights by residue modulo the slot distance makes these values integral arithmetic progressions whenever integral at all. Each progression has at most $2w+1$ terms and hence at most $3r_k(w)$ values in $A$. Summing over slot orders, transitions and residue classes bounds the number of matching entries containing the pair by $O_k(r_k(w))$.

There are $\gg_k w$ eligible heights by periodicity. After selecting $s$ heights and retaining the target number of words per height, at most $O_k(s b r_k(w))$ entries of the array use a previously selected pair. For $s\le c_k w/r_k(w)$ with $c_k$ sufficiently small this is less than a quarter of the entries on unselected heights. At some new height at least $3b/4$ remain, enough for the target.

This handles repetitions by changing the lift. It gives one parameter near $n$ and does not remove repetitions from the short independent-offset array. To refute loss via the rank test it suffices to find one eligible height with $\tau_H(Y)=o(g/L)$, which remains unproved.

[Finite check](../erdos142-binary-join/cyclic_cut.py) · [Results](../erdos142-binary-join/cyclic_cut.log) cover 101,223 words and compare both support families for triples.

### Independent offsets without separation or a quantitative density hypothesis

Fix $k\ge3$, a maximum $A\subset[0,n)$, $g=r_k(n)$ and $\Delta=2g-r_k(2n)\gg g/L$, $L=\log\log(2n)$. Use the polynomial rows below with prime $P>k$. Now allow **any positive integer** $q$ coprime to $P$, including $1$, and any $m\to\infty$ with $r_k(C_k m q)=o(\Delta)$, increasing the fixed constant as necessary. For instance $q=1$ and $m=\lfloor n/L^3\rfloor$ work by the separated product estimate below. Write $d=k-2$.

Among the $m^d$ vectors one can select
$$
 \gg_k (m/r_k(m))^d
$$
vectors each supporting $\lfloor\Delta/(8k)\rfloor$ source words. Within each vector their supports are disjoint and across the selection no unordered pair of distinct source sites repeats. This number of vectors tends to infinity by qualitative Szemerédi. Individual words may repeat a site. If $(r_k(m)/m)^d=o(\Delta/g)$, all selected words can additionally be required to have $k$ distinct sites.

**Proof.** The physical rank comparison, nonvanishing second differences and vector recovery below use no separation. In particular every word has at least two distinct sites. Even with repetitions, taking a maximal matching of source supports and removing all copies of its sites costs at most $Pk$ per member. Fix $b=\lfloor3\Delta/(10k)\rfloor$ words from this matching for each vector.

Fix two slots $i<j$ and their source values $x_i,x_j$, possibly equal. At any other slot $l$, the expression
$$
 (j-i)x_l-(j-l)x_i-(l-i)x_j
$$
is a multiple of $q$ of absolute value $O_k(mq)$. Indeed multiplying by $P$ replaces the source entries by physical entries minus $q$ times the row offsets, and the physical linear combination vanishes. Coprimality gives divisibility. Consequently $x_l$ lies in an interval of length $O_k(mq)$ in a single class modulo $q/\gcd(q,j-i)$, if solutions exist. This is a progression of $O_k(m)$ terms since $j-i<k$. Its intersection with $A$ has size at most $C'_k r_k(m)$ by partition into blocks of $m$ terms. This also works at $q=1$.

The remaining $d$ slots therefore give at most $(C'_k r_k(m))^d$ words for the fixed data. Each word determines its vector, and occurs at most once in its fixed matching. Summing over slot choices and orders, a distinct pair occurs at most $F=C''_k r_k(m)^d$ times over the entire array. The same bound applies to occurrences of a specified site repeated in a word, counting each such word once.

After selecting $s$ vectors with $b'=\lfloor\Delta/(8k)\rfloor$ retained words each, at most $s b'\binom k2 F$ entries have a previously used pair. For $s\le c_k m^d/F$ with $c_k$ sufficiently small, this is at most $m^d b/8$. Under the optional hypothesis the total number of repeated-site entries is at most $gF=o(m^d b)$, so they too may be discarded. At least half the vectors remain unselected for small $c_k$. Some remaining vector loses at most half its entries, leaving at least $b'$. Iteration proves both assertions.

The same argument applies to the first $m$ odd heights $h=q(1+2z)$ of the doubled lift when $q$ is odd, using $d=1$ for that family alone. Indeed the labels alternate and every source second difference has absolute value $h$, so a word recovers $z$. The rank comparison gives at least $\Delta-o(\Delta)$ physical deletions. The fixed-slot argument uses offsets bounded by $2m$ exactly as above. This gives $\gg_k m/r_k(m)$ selected heights on the original maximum, allowing repeated sites unless $r_k(m)/m=o(\Delta/g)$. It does not give every height at the original demand and does not imply (259).

[Slot calculation](../erdos142-binary-join/vector_fibers.py) · [Results](../erdos142-binary-join/vector_fibers.log) include composite moduli sharing factors with the slot distance.

### Forcing all k−2 independent second differences

Under the hypotheses of the independent-offset lemma below, strengthen the size condition to $m^{k-2}=o(\Delta)$ and allow a larger fixed $C_k$ in $r_k(C_k m q)=o(\Delta)$. Then **another $m^{k-2}$ requirements** can be imposed simultaneously with all the earlier ones at the same per-family size $W$, without any pair repeated. They have nonzero second differences throughout. The exponent is the full dimension of a length-$k$ word modulo its starting point and linear trend. This applies even when $k-1$ is composite.

**Rows.** Fix a prime $P>k$ independent of $n$, and choose $P\ne q$ (in the intended range $q>P$). For $z=(z_2,\ldots,z_{k-1})\in\{0,\ldots,m-1\}^{k-2}$ put
$$
 F_z(i)=\sum_{j=2}^{k-1}z_j i^j,\qquad
 b_i=i+P(Tm\,8^i+F_z(i)),\quad 0\le i<P .
$$
Write $C$ for an integer such that all earlier normalized gap ranges are at most $Cm$. Put $B=\sum_{j=2}^{k-1}P^j$ and take $T=16(B+C+2)$. Use the rows $Px+qb_i$ for $x\in Y$, enlarging $C_k$ beyond $P(2+T8^P+B)$. They are disjoint modulo $P$. The same rank comparison forces at least $\lfloor P/2\rfloor\Delta-o(\Delta)$ deletions. A progression cannot stay in one row, and hence its row labels $i_s$ progress modulo $P$ with nonzero step and are distinct.

For a source word $x_s$, use $\nabla^2 u_s=u_s-2u_{s+1}+u_{s+2}$. Then
$$
 -\nabla^2 x_s/q
 =Tm\,\nabla^2(8^{i_s})+\nabla^2 F_z(i_s)+(\nabla^2 i_s)/P .
$$
The last two terms together have absolute value below $Tm/2$, since $0\le F_z(i)<Bm$ and $|\nabla^2 i_s|<2P$. The leading integer $\nabla^2(8^{i_s})$ is nonzero and determines the middle label and unordered endpoint labels. Indeed distinct labels give coefficients $1,-2,1$, and the difference between two coefficient arrays has entries of magnitude at most four, so reduction modulo eight and division successively give uniqueness. Thus each normalized absolute second difference exceeds $Cm$, separating these words from all previous families. This also excludes constant sources. By injectivity modulo $q$ and the nonzero affine modular step all sources are distinct.

**Recovery without knowing the labels.** Round the displayed quantity divided by $Tm$ to recover each leading integer. For $k\ge4$ the successive middle labels determine the interior labels and hence both ends. For $k=3$ either endpoint order gives the same second difference of each polynomial. Subtracting the known terms leaves the system with matrix
$$
 M_{s,j}=\nabla^2(i_s^j),\qquad 0\le s<k-2,\quad 2\le j<k .
$$
This square integer matrix is nonsingular even modulo $P$. In that field the labels are $u+vs$ with $v\ne0$. Column $j$ evaluates a polynomial of degree $j-2$ with leading coefficient $j(j-1)v^j\ne0$. Evaluation on $k-2$ distinct arguments is invertible. Consequently the integer vector $z$ is uniquely recovered over the rationals, even when $m>P$. Reversing the source word only reverses the row sequence and still gives the same vector.

**Packing.** Removing all $P$ copies per used site in a maximal source matching gives at least $(\lfloor P/2\rfloor\Delta-o(\Delta))/(Pk)$ witnesses, again enough for $b=\lfloor3\Delta/(10k)\rfloor$. With the old and new families together each oriented position pair still specifies at most one requirement by interpolation and recovery. The degree and priority argument below therefore gives the stated simultaneous selection. In particular at least $Wm^{k-2}$ different modular windows are needed just for these new tests. A fixed bound on normalized second differences of order $m$ permits only $O_k(m^{k-2})$ integer vectors, so increasing the exponent by encoding more parameters in these same differences is impossible. This counts distinct tests, not the number of possible windows per test. The latter remains uncontrolled for (259).

[Finite recovery check](../erdos142-binary-join/full_dimension.py) · [Results](../erdos142-binary-join/full_dimension.log) cover 41,000 label and vector cases, including parameters larger than the label prime.

### Independent offsets on every prime row, with unique recovery

In the prime-period setting below let $m\ge1$ and assume $r_k(C_k m q)=o(\Delta)$ for a sufficiently large fixed integer $C_k$, and $m^{p-1}=o(\Delta)$ for every prime $p<k$. These scale conditions hold for fixed $k$ on the BF.3 scale with $\zeta=2$ whenever the separated remainder there is available. For each prime $p<k$ we can impose **$m^{p-1}$ separate packing requirements** on the same $Y$. All primes may now be used together. With $K=\binom k2$ the size per requirement is at least
$$
 W=\left\lfloor\frac{\Delta}{4k(1+K(K-1))}\right\rfloor .
$$
Each family is site-disjoint internally and no source pair repeats anywhere. Consequently at least $W\sum_{p<k,\ p\ {\rm prime}}m^{p-1}$ distinct length-$k$ modular windows up to reversal are necessary.

**Construction.** Choose positive integers $B_p$ successively over increasing primes, starting at $B_2=1$, with $B_{p'}>2(B_p+1)$ at each next prime. In row zero set $b_0=0$. Independently in each row $1\le i<p$ take
$$
 b_i=i+p(B_p m+z_i),\qquad 0\le z_i<m,\quad z_i\in\mathbb Z.
$$
Use physical rows $px+qb_i$ for $x\in Y$. Take $C_k$ larger than all $p(B_p+1)$. The rows are disjoint modulo $p$ and the same subdivision argument as below forces at least $\lfloor p/2\rfloor\Delta-o(\Delta)$ physical deletions. The row indices in any progression cycle through all $p$ residues since a constant row is impossible. As below the sources are distinct and give an affine modular window. The maximal matching bound again permits $b=\lfloor3\Delta/(10k)\rfloor$ witnesses per vector.

**Recovery.** Write the source word in either direction as $x_0,\ldots,x_{k-1}$. Its signed physical step $D$ satisfies
$$
 D=x_p-x_0,\qquad
 D-p(x_{j+1}-x_j)=q(b_{i_{j+1}}-b_{i_j}).
$$
Before knowing $p$, take the range of the source gaps divided by $q$. Among the first $p$ transitions one leaves zero and one enters zero. Thus the normalized range lies between $2B_pm$ and $2(B_p+1)m$, intervals disjoint for different primes. This recovers $p$. The displayed differences now recover the successive offsets up to translation. Their minimum must be zero since all labels occur, fixing that translation. Reduction modulo $p$ identifies each row and recovers the full vector. Reversal does not affect the recovered set of offsets.

For each fixed pair of positions, interpolation as below therefore identifies at most one requirement containing a given source pair oriented by numerical order. The same degree bound $K(K-1)$ and priority argument apply because the total number of vectors is $o(\Delta)$. Distinct selected windows cannot coincide up to reversal since injectivity would repeat a pair.

**Keeping the original odd heights.** One can instead use $b_1=1+2z_1$ at $p=2$, giving the first $m$ odd multiples of $q$. Its normalized gap range is $b_1<2m$, still separated from every larger prime. Thus the additional requirements coexist with a packing on the original list. Only the two-row requirements directly concern (259). The available modular window count has not been bounded sharply enough to contradict this lower bound.

[Recovery check](../erdos142-binary-join/row_vector.py) · [Results](../erdos142-binary-join/row_vector.log)

### Simultaneous prime periods at short heights under a dyadic loss

Suppose $\Delta=2r_k(n)-r_k(2n)\gg g/L$ with $g=r_k(n)$, $L=\log\log(2n)$. Fix a maximum and a BF remainder $Y$ of size $g-o(\Delta)$ injective modulo a prime $q>k$. Use positive multiples $h$ of $q$ with $r_k(h)=o(\Delta)$ uniformly. For instance the BF.3 short range with $\zeta=2$ suffices when its density hypothesis holds. Choose distinct primes in a set $P\subset[2,k-1]$ with $p+p'\le k$ for distinct members. At prime $p$ retain heights coprime to $p$. The height lists may differ and their total length is assumed $o(\Delta)$.

For **each** retained $(p,h)$ there is a family of source words on this same $Y$, disjoint in sites within the family, with no source pair repeated anywhere across the families, of size at least
$$
 \left\lfloor\frac{\Delta}{4k(1+K(K-1))}\right\rfloor,\qquad K=\binom k2 .
$$
Each word has two consecutive gap values differing by $h$. Its gap sequence has least period $p$ when $2p\le k$, and in all cases is a prefix of a nonconstant periodic sequence of prime period $p$. Prime two recovers the alternating words. For $k\ge5$ primes two and three can always be combined on heights coprime to six.

**Physical rows.** Take the $p$ disjoint rows $px+ih$ for $x\in Y$, $0\le i<p$, in an interval of length at most $pn+(p-1)h$. Subadditivity bounds rank there by
$$
 pg-\lfloor p/2\rfloor\Delta+(p-1)r_k(h).
$$
In a physical progression of step $D>0$, the labels increase modulo $p$ by $a=Dh^{-1}\bmod p$. Zero increment would give a progression in one row. With $1\le a<p$ the source gaps are $(D-ah)/p$ plus $h$ times the wrap indicator of successive label additions. In each full period exactly $a$ wraps occur. Since $k-1\ge p$, both values occur. Source residues form an affine sequence modulo $q$, with nonzero step since otherwise one site would supply $k>p$ copies. The source sites are thus distinct. A maximal source matching costs at most $pk$ physical deletions per member to destroy all progressions, giving at least
$$
 \frac{\lfloor p/2\rfloor\Delta-o(\Delta)}{pk}
$$
members. Keep $b=\lfloor 3\Delta/(10k)\rfloor$ at each index.

**Counting jointly.** Orient a source word by putting the smaller member of a fixed pair earlier. Each of the $K$ position choices determines the entire word by modular interpolation. Its gap range determines $h$, even under reversal. If its gaps have periods $p$ and $p'$ with $p+p'\le k$, then assuming $p<p'$ the comparisons at distance $p'$ include at least $p-1$ consecutive starting positions. Modulo $p$ these comparisons contain all but at most one edge of the cycle of addition by $p'$, forcing all entries equal. This contradicts the gap range. The same reasoning excludes every smaller period when $2p\le k$ since $p$ is prime. Thus the pair occurs in at most $K$ retained witnesses across all indices. Joining witnesses sharing pairs gives maximum degree $K(K-1)$. The independent priority and variance argument of the cut list below applies unchanged since there are $o(b)$ indices and the target is strictly below the mean by a fixed fraction for large $n$.

This provides additional necessary families on the same modular windows. Only the period-two family directly tests the doubled lift in (259). No independent bound on the available windows has been proved.

### Full lists of odd multiples for the duplicated block

Use the dyadic loss hypothesis, $a,w,t$ and maximum $A$ of the cut argument below. Let $m\ge1$ be integral and suppose
$$
 \frac{m g L^3\log n}{n}=o(1).
$$
For triples the quantitative density bound in BF.3 permits $m=\lceil\exp(L^\gamma)\rceil$ for each fixed $\gamma>1$. For other fixed $k$ this is a conditional scale statement. Write $K=\binom k2$, $D=K(K-1)$. For some prime $q$ there are $m$ consecutive odd multiples of $q$ in $[a,a+w]$ with at least
$$
 \left\lfloor\frac{\Delta}{6k(D+1)}\right\rfloor
$$
cut witnesses per height on the same maximum, disjoint in source sites within each height and without any repeated unordered pair across the list.

**Separation.** Set $Q=\lfloor w/(4m)\rfloor$. Since $g=n^{1-o(1)}$, the hypothesis implies $Q=n^{1-o(1)}$. For a prime $Q\le q\le2Q$ delete one site per colliding pair of residues of $A$, taking the union of the deletions. Each nonzero difference has at most one such prime divisor for large $n$ since $Q^2>t$. As $|A|\le2g$, the prime number theorem bounds average deletions by
$$
 O(g^2\log Q/Q)=o(g/L)=o(\Delta).
$$
Choose a prime attaining this bound. Since $2mq\le w$, the first $m$ odd multiples at or above $a$ fit. The cut construction loses at most twice the deletion count at each height, using the original heaviest block.

**One change of step.** For a crossing progression in increasing physical order, its source sequence modulo $q$ is affine since $q\mid h$. Its step cannot vanish modulo $q$ since injectivity would force all source entries equal, whereas one source site has at most two physical copies. Hence all $k$ entries are distinct for $q>k$. A maximal matching in source sites covers every physical progression by removing at most $2k$ copies per member. Thus each height admits at least $(3/7-o(1))\Delta/(2k)$ disjoint witnesses. Keep $b=\lfloor\Delta/(5k)\rfloor$ of them.

Fix an unordered source pair. Orient the sequence so the numerically smaller member comes first. Reversal negates and reverses the steps and preserves their range. For each of the $K$ choices of two positions, affine interpolation modulo $q$ determines all residues and thus all source sites. The original steps are all the physical step except one smaller by $h$, so their range is exactly $h$. Consequently this pair can occur at at most $K$ heights.

**Simultaneous selection.** Join retained witnesses sharing a pair. With the position count just proved use $D=K(K-1)$ as the maximum degree. The independent priority selection of (613) gives mean at least $b/(D+1)$ per height and variance at most $b(1+D^2)$ since only vertices at distance at most two can have dependent decisions. Chebyshev and a union bound give failure probability $O_k(m/b)=o(1)$ at the displayed target. This proves the assertion with this degree bound.

The list starts near half the original length. These are one-transition source sequences. For $k>3$ they need not be the alternating words of the doubled lift in (259).

### A dyadic loss forces many odd defects by duplicating a block

Write $r=r_k$, $g=r(n)$, $\Delta=2g-r(2n)$, $L=\log\log(2n)$. Suppose $\Delta\gg g/L$. Put $a=\lfloor n/2\rfloor$, $w=\lfloor n/L^2\rfloor$. There is a **single** $t\in\{2a,3a\}$ such that for every maximum $A\subset[0,t)$ and every integer $a\le h\le a+w$ the following construction forces a loss of at least $(3/7-o(1))\Delta$.

Indeed set $R_i=r(ia)$ and $D_i=R_i/i-(R_{i+1}-R_i)$. Telescoping gives
$$
 D_2/3+D_3/4=R_2/2-R_4/4\ge\Delta/4-1/2.
$$
Choose $i=2$ or $3$ with $D_i\ge3(\Delta-2)/7$ and take $t=ia$. Partition into $i$ blocks of length $a$ and choose a heaviest block starting at $s$. Cut at $c=s+h$. Use the physical set
$$
 X=(A\cap[0,c))\ \cup\ ((A\cap[s,t))+h).
$$
The two pieces lie on opposite sides of $c$. Hence
$$
 |X|-r(t+h)\ge R_i+R_i/i-R_{i+1}-r(w)\ge (3/7-o(1))\Delta,
$$
using the separated product estimate $r(w)\le gL^{-2+o(1)}$ below. Every physical progression crosses the cut. Pulling it back to $A$ gives consecutive steps all equal to the physical step except at one transition where the step is smaller by $h$. A maximal disjoint physical matching therefore has at least $(3/7-o(1))\Delta/k$ members, since its sites cover every progression.

**Triples and actual odd defects.** For $k=3$ and odd $h$ the pulled-back triples have absolute defect exactly $h$. Nonadjacent source repetitions would require twice the physical step to equal $h$. Adjacent repetitions require a physical step of $h$, hence a source pair at distance $h$. Put $P_h=|A\cap(A+h)|$. Removing the duplicated physical copies of all sites belonging to these pairs costs at most $4P_h$ and leaves no repetition within a triple. For each fixed optimizer all but $o(w)$ heights have $P_h=o(\Delta)$: indeed $\sum_h P_h\le |A|^2$ over positive heights, $|A|\le2g$, and $g^2/(w\Delta)=O(L^3g/n)=o(1)$ by the quantitative triple density bound used in BF.3. Markov at the square root of this last ratio suffices.

On the remaining physical set take a maximal collection of triples disjoint **in their source sites**. Removing both copies of every used source site costs at most six per triple and leaves a free physical set. Thus for all but $o(w)$ odd heights in the interval there are at least
$$
 (1/14-o(1))\Delta
$$
source-disjoint witnesses on the same genuine maximum. 
**Simultaneous pair capacity on a sublist.** Fix one such matching at each good odd height. Greedily select heights and retain $b=\lfloor\Delta/30\rfloor$ triples per selected height, never reusing an unordered source pair. After $l$ stages at most $3bl$ pairs have been used. Each pair occurs in the fixed matchings at at most $3|A|$ heights, since the third site and choice of center determine the absolute defect and each matching uses the pair at most once. Thus at most $9bl|A|$ entries are spoiled over all matchings. For $l<w/(100|A|)$ there are at least $w/3$ unselected good odd heights, so some height loses at most $27bl|A|/w\le0.27b$ entries. Its original size exceeds $2b$ eventually. This gives at least $\lfloor w/(100|A|)\rfloor$ heights, tending to infinity. Unit weights on the retained witnesses respect every local site and global pair capacity, hence certify full combined costs on this sublist at cap $b$.

The result is a necessary lower bound at macroscopic heights under a dyadic loss. The selected optimizer may be at $3a$ rather than $n$, and the heights are outside the short BF list. This does not prove (259).

### A local midpoint inequality and the limits of averaging

At the selected length $t$ below for $k=3$, take $1\le h\le n-t$. From a maximum $A$ delete $D$ so $E=A\setminus D$ has no equation $x+z-2y=\pm h$, allowing repetitions. Put $B=E+h$. These sets are disjoint since a difference $h$ would give a repeated-entry equation. Write $d=r_3(t+h)-|E|\le |D|+\lfloor\mu h\rfloor$. In $B$ let $U$ be the sites that can be inserted individually into $E$, with $u=|U|$.

A mixed progression with midpoint and one endpoint in the same row would give a forbidden odd-index defect $\pm h$ (here the argument works even for even $h$). Thus the sites excluded from $U$ are precisely the translated centers $y+h$ with $x+z-2y=2h$ in $E$. All remaining conflicts are pairs $v,w\in U$ with $v+w=2x$ for $x\in E$, corresponding to the opposite defect $-2h$. Let $F_x$ be these unordered pairs at $x$ and $a_x=|F_x|$. Each $F_x$ is a matching since $w=2x-v$.

For arbitrary probabilities $p_v\in[0,1]$,
$$
 \sum_{v\in U}p_v-d\le
 \sum_{x\in E}\left(1-\prod_{\{v,w\}\in F_x}(1-p_vp_w)\right).
$$
Indeed sample independently, deleting each old center hit by at least one selected pair. The remaining union is free. The matching property makes the product exact. Comparing expected size with rank proves the inequality. The argument also applies with the two rows interchanged.

**Why local tests matter.** For any $V\subset U$ the number of different midpoints hit by pairs of $V$ is at least $|V|-d$, by taking indicator probabilities. In particular the test detects isolated subsets invisible to the earlier aggregate tail bound. To illustrate the distinction for abstract insertion data take ten candidates $2\cdot 5^i$, $0\le i<10$, and old sites $5^i+5^j$ for $0\le i<j<7$. Base five has no carry in the progression equation. For an old midpoint the only distinct endpoints with the required digit sum are its two defining candidates, and a candidate cannot be a nonconstant midpoint. Thus there are 21 unit charges. With proposed budget $d=2$ the aggregate inequalities
$$
 100\le(2+j)(10+2(21-j)),\qquad 0\le j\le21,
$$
all hold by concavity and the endpoint values. But the last three candidates hit no midpoint, disproving that budget. This is a separation of tests on abstract data, not a pair of translated optimizers. The full graph independence test also detects this example.

**Averaging loses strength.** Taking $p_v=p$ and integrating the positive part of $pu-d$ against $p^{-2}$ for $0<d<u$ gives
$$
 u\log(u/d)-u+d\le
 \sum_x\int_0^1\frac{1-(1-p^2)^{a_x}}{p^2}\,dp
 \le\sqrt\pi\sum_x\sqrt{a_x}.
$$
Indeed for integer $a\ge1$ integration by parts gives $-1+\sqrt\pi\,\Gamma(a+1)/\Gamma(a+1/2)$ for the integral. Cauchy–Schwarz in the gamma integral bounds the ratio by $\sqrt{a+1/2}$, giving the claim (zero charges contribute zero). The leading coefficient $1/\sqrt\pi$ is weaker than the earlier $1/\sqrt2$. The useful information is the dependence on the chosen subset. There is still no upper bound for (259).

### A rank jump with simultaneous lower and upper growth bounds

Use $r=r_k$, $g=r(n)$ and $\Delta(n)=2g-r(2n)$ for any fixed $k\ge3$. Fix an integer $1\le w<n/2$ and $0<\epsilon<1$ with $\epsilon g+r(w)<g$. Put
$$
 \lambda=\epsilon g/n,\quad \mu=\lambda+2r(w)/w,\qquad
 P(u)=\lambda u+(\mu-\lambda)(u-n+w)_+ .
$$
Maximize $r(u)-P(u)$ on the integers $0\le u\le n$, obtaining $t$. Then
$$
 0<t\le n-w/2,\qquad g-r(t)\le r(w)+\epsilon g,\qquad
 \Delta(t)\ge\Delta(n)-2(r(w)+\epsilon g).
$$
Indeed the comparison with $n-w$ gives the rank bound by subadditivity. For $u>n-w/2$ the extra penalty relative to $n-w$ exceeds $r(w)$, the largest possible gain. Monotonicity gives the gap claim. Comparing with every other length yields simultaneously
$$
 r(t)-r(t-h)\ge\lambda h\quad(0\le h\le t),\qquad
 r(t+h)-r(t)\le\lfloor\mu h\rfloor\quad(0\le h\le n-t).
$$
Thus the dense ends argument below still applies, while the right bound is independent of the smaller scale $h$ after division by $h$.

For $L=\log\log(2n)$ take $\epsilon=L^{-2}$ and $w=\lfloor n/L^2\rfloor$. Then $r(w)/g\le L^{-2+o(1)}$. Indeed use copies of a free subset of $[0,w)$ at offsets $2wi$ with $i$ in a triple-free set on $\lfloor n/(2w)\rfloor$ indices. Consecutive second differences force the indices to form a progression since the low digits have second differences strictly below $2w$ in magnitude. The standard digit lower bound for triples gives $L^{2-o(1)}$ copies. Consequently $\mu\le L^{o(1)}g/n$ and the loss in the gap is $o(g/L)$. In particular the right estimate applies throughout $h=O(t/L^3)$, including very small heights where the separate estimate $r(h)$ can be much larger.

**A uniform constraint on extensions.** Let $A$ be any maximum in $[0,t)$ and delete arbitrary $D\subset A$. Put $E=A\setminus D$. Let $B$ be any free set disjoint from $E$ in $[0,t+h)$, for $0\le h\le n-t$. For example take $B=(A+h)\setminus E$. Remove from $B$ each site forming a progression with $k-1$ sites of $E$, leaving $U$. Let $e_i$ count progressions in $E\cup U$ with exactly $i$ sites in $U$. For every $0\le p\le1$,
$$
 p|U|-\sum_{i=2}^{k-1}p^i e_i\le C,\qquad C=|D|+\lfloor\mu h\rfloor .
$$
Indeed retain sites of $U$ independently with probability $p$ and remove one retained site per surviving progression. The expected gain over $E$ is at least the left side and every gain is at most $C$. If $C=0$ then $U$ is empty. For $C>0$ and $|U|\ge2C$, taking $p=2C/|U|$ forces
$$
 \sum_{i=2}^{k-1}(2C/|U|)^{i-2}e_i\ge |U|^2/(4C).
$$
For triples the graph on $U$ joining two sites that complete a triple with $E$ has independence number at most $C$. The same sampling proof counts distinct edges in place of $e_2$. These bounds hold for every deletion and every translated candidate set at the same rank jump. They give lower bounds on conflicts. A conversion to the required upper bound at odd defects is missing.

### A large dyadic loss persists at a rank jump with dense ends

For every fixed $k\ge3$ write $r=r_k$, $r(0)=0$, $g=r(n)$ and $\Delta(n)=2g-r(2n)$. For $0<\epsilon<1$ put $\lambda=\epsilon g/n$. Choose $t$ maximizing $r(u)-\lambda u$ over integers $0\le u\le n$. Then
$$
 r(t)\ge (1-\epsilon)g,\qquad
 \Delta(t)\ge\Delta(n)-2\epsilon g,\qquad
 r(t)-r(t-h)\ge\lambda h\quad(1\le h\le t).
$$
Indeed compare with $n$ and $t-h$, and use monotonicity at $2t$. Thus $t$ is a rank jump. For **every** maximum $A\subset[0,t)$ each of its two end intervals of length $h$ contains at least $\lambda h$ sites, by deleting that interval. Taking $\epsilon=L^{-2}$ with $L=\log\log(2n)$ loses only $o(g/L)$ in the dyadic gap. Here $t\ge(1-\epsilon)g=n^{1-o(1)}$ by the usual progression-free lower bound, so $\log\log(2t)=L+o(1)$. This transfers a gap of order at least $g/L$ up to a vanishing relative loss, without asserting preservation of an exact threshold equality.

**Uniform expansion before testing any equations.** Let $q\ge 32$ be prime and $H=jq<t/2$ with $q\nmid j$. Put $h=\lfloor q/16\rfloor$ and $M=\lambda h$. For each such $A$, outside at most $1024q/M$ multipliers $a\bmod q$, for **every** phase $c$ the map
$$
 f(x)=x+H(c-\{ax/q+c\})
$$
gives image span at least $t-1+3H/8$, even after deleting fewer than $M/16$ arbitrary sites. The exceptional multipliers can be chosen independently of $j$. As usual exclude $j^{-1}$ separately if injectivity is needed.

To see this, partition the circle into eight half-open equal arcs. On either end interval the $N\ge M$ sites have distinct residues. For uniform $a$ and independent uniform phase $c_0$, let $Z$ count their phases in one fixed arc. Its mean is $N/8$ and its variance is at most $N/8+N^2/(8q)$: conditional on one site's phase the other is a uniform grid translate, since the difference of residues is nonzero. Hence
$$
 \Pr(Z<N/16)\le 32/N+32/q\le64/M .
$$
If for some $c$ a specified quarter-circle contains fewer than $M/16$ sites of one end, then for the same multiplier a random rotation $c_0$ puts the tested eighth-circle inside that sparse quarter in the original coordinates with probability $1/8$. Thus the fraction of multipliers admitting any sparse quarter at this end is at most $512/M$. Sum over both ends. For every remaining multiplier and every phase, even after the allowed deletions, there is a left site with phase in $[3/4,1)$ and a right site with phase in $[0,1/4)$. Their image difference is at least
$$
 t-1-2(h-1)+H/2\ge t-1+3H/8.
$$

For $q=n^{1-o(1)}$ and $\epsilon=L^{-2}$ the exception count is $O(nL^2/g)=n^{o(1)}$ per prime and optimizer. This identifies an obstruction to inferring many defect equations from failed compression. At these selected lengths only a vanishing fraction of multipliers could compress even if all forbidden carries were absent. The exceptional set includes the identity multiplier $a=0$ in the phase parametrization. The deletion allowance here can be far smaller than $g/L$. Neither (259) nor the dyadic joining bound follows.

### A short signed sum at every prime, without a list size restriction

Use the rank jump, boundary offsets and selected labels of the modular relation below, for any $k\ge3$. Let $q\ge5$ be prime with $H=jq<b/2$ and $q\nmid j$. Let $U$ contain the boundary offsets and **both** the center residue and increment of each selected label. Choose any maximal dissociated subset $P\subset U$, meaning that no nonzero combination with coefficients in $\{-1,0,1\}$ vanishes. Write $p=|P|$. Then
$$
 b\equiv\sum_{t\in P} h_t t\pmod q,\qquad
 |h_t|<1024\max(1,p),\qquad p\le\log_2 q.
$$
Thus at most $1024(\log_2 q)^2$ signed summands from $U$ suffice counting repetitions, even for arbitrarily many labels. This version enlarges the allowed residues compared with the increment-only label rule below.

**Proof.** The subset sums of $P$ are distinct. Maximality expresses every member of $U$ as a signed sum from $P$ with each coefficient of magnitude at most one. Suppose the conclusion fails. Apply the sine weight calculation below to $P$ with $M=1024\max(1,p)$, retaining all multipliers. That calculation up to the exclusion step needs no size hypothesis on $q$. It gives an $a$ with
$$
 \theta=\{ab/q\}\in[1/8,1/2],\qquad
 S=\sum_{t\in P}\|at/q\|<1/64.
$$
If $a=j^{-1}$, replace it by $2a$ when $\theta\le3/8$ and by $3a$ otherwise. Either replacement avoids the forbidden residue. The resulting multiplier $a'$ (unchanged if already allowed) has
$$
 \theta'=\{a'b/q\}\in[1/8,3/4],\qquad
 \|a'u/q\|<3/64\quad(u\in U).
$$
Indeed doubling in the first case gives a phase in $[1/4,3/4]$ and tripling in the second gives a fractional part in $(1/8,1/2]$.

Fix $c=1/8$. Under the phase map below, left boundary phases are within $3/64$ of $c$ and right ones within $3/64$ of $c+\theta'$, with no wrap. The groups are strictly ordered since $6/64<1/8$. Every selected center phase lies within $3/64$ of $c$, so its distance from zero exceeds $5/64$. Each selected increment has norm below $3/64$, ruling out either nonzero carry simultaneously on every label. Tuples discarded for equal residues already have zero carry on their chosen triple. The map therefore shortens the span and preserves freeness and cardinality, contradicting the rank jump.

**When does this force a label?** Let $V$ consist only of boundary offsets and $D=\lfloor1024(\log_2 q)^2\rfloor$. If $b$ is outside the sums of at most $D$ signed members of $V$, every admissible selection must contribute a label to the representation. Conversely if $V$ already contains a basis of signed binary digits $1,2,4,\ldots,2^{\lfloor\log_2 q\rfloor}$, even the boundary alone represents every residue in at most $1+\lfloor\log_2 q\rfloor$ terms. This is a sufficient arithmetic example, not a claim about actual maxima. No lower bound on the number of disjoint labels or upper bound in (259) follows.

### A necessary modular relation at every rank jump, for all k

Let $k\ge3$, $r_k(n)>r_k(n-1)$, and let $A\subset[0,n)$ be any maximum. Write $b=n-1$. Both $0,b$ belong to $A$ since otherwise a shorter interval suffices. Take a prime $q$, $H=jq$ with $1\le H<b/2$ and $q\nmid j$.

Build a list of residues modulo $q$ as follows.

* Include $x$ for $x\in A$ with $x<H$, and $x-b$ for $x>b-H$.
* Consider every ordered tuple of $k$ distinct sites whose consecutive second differences belong to $\{0,H,-H\}$. For each choose one consecutive triple $(x,y,z)$ with nonzero second difference, which exists by freeness. If $x\equiv y\bmod q$ discard the tuple. Otherwise record the label $(y\bmod q,\pm(x-y)\bmod q)$, identifying opposite increments. For each distinct label include its increment once in the list.

Omit zeros. Write the resulting list as $t_1,\ldots,t_d$, retaining multiplicities from different labels. Set $M=1024\max(1,d)$. Then
$$
 q>32 M^d \quad\Longrightarrow\quad
 b\equiv\sum_{i=1}^d h_i t_i\pmod q,\qquad |h_i|<M
$$
for some integers $h_i$. No goodness hypothesis on the prime or slack in the interval is needed. The choice of triples can be made to minimize the number of labels.

**Proof.** Suppose there is no such relation. Put $v_s=\sin(\pi(s+1)/(M+1))$ for $0\le s<M$, extended by zero elsewhere. On the unit circle define
$$
 W(u)=\frac{|\sum_s v_s e^{2\pi i s u}|^2}{\sum_s v_s^2}.
$$
Its Fourier coefficients $w_h$ are nonnegative normalized autocorrelations, supported on $|h|<M$, with $w_0=1$. Also $0\le W\le M$. Writing $\lambda=\cos(\pi/(M+1))$, one has
$$
 (w_{h-1}+w_{h+1})/2\ge\lambda w_h
$$
by multiplying $(v_{s-1}+v_{s+1})/2\ge\lambda v_s$ by $v_{s-h}$ and summing, including the two exterior boundary terms.

Weight multipliers $a\bmod q$ proportionally to $\prod_i W(at_i/q)$. The uniform average of this product is at least one by Fourier expansion and orthogonality. Under the weighted law, $\mathbb E\cos(2\pi ab/q)=0$ by absence of the relation. Also $\mathbb E\cos(2\pi at_i/q)\ge\lambda$ for each coordinate by the coefficient inequality applied to that factor, as all other coefficients are nonnegative. Thus for $S=\sum_i\|at_i/q\|$, using $1-\cos(2\pi u)\ge8\|u\|^2$,
$$
 \mathbb E S\le d\pi/(4(M+1)),\qquad \Pr(S\ge1/64)<1/16.
$$
By symmetry and the zero cosine expectation, $\{ab/q\}\in[1/8,1/2]$ has probability at least $1/(2(1+\sqrt2))$ (outside the symmetric region the cosine exceeds $1/\sqrt2$). The forbidden multiplier $j^{-1}$ has mass at most $M^d/q<1/32$. Hence choose an allowed $a$ with this endpoint phase and $S<1/64$.

Use $r_x=\{ax/q+c\}$ and $f(x)=x+H(c-r_x)$. For $1/8<c<3/8$, the left boundary phases are within $1/64$ of $c$ and the right ones within $1/64$ of $c+\{ab/q\}$, without wrapping. Thus every right phase exceeds every left phase. Displacements differ by less than $H$, so image extrema arise in those two boundary regions. The integer span strictly decreases.

The map is injective since it permutes residues and translates within each residue. Any image progression pulls back to one of the tuples above: each second difference is divisible by $q$ by invertibility, and equals $H$ times a phase second difference, an integer in $(-2,2)$ because the source second difference is divisible by $q$. For the selected triple, equal residues give zero carry and cannot yield the required nonzero carry. Otherwise either nonzero carry requires $r_y$ within circular distance $\|a(x-y)/q\|$ of zero, allowing equality. The union of forbidden phases $c$ over the labels has length at most $2S<1/32$. Some $c$ in the stated interval avoids them all. This gives a free image of the same size in a shorter interval, a contradiction.

This constrains genuine optimizers. It is vacuous for a long list and can hold from boundary offsets alone. It does not prove the combined covering estimate (259).

### Preserving rank with many equations sharing centers

Keep the triple setting of the exact phase switch below. Write $l=\min A$, $b=\max A$, $H=jq$, and assume $n-1-(b-l)\ge\delta H$ for $0<\delta\le1$. Fix a preferred sign for defect $H$. Form a set $F$ modulo $q$ containing

* the centers of all relevant equations of either sign, where relevant means $x+z-2y=\pm H$ and $x\not\equiv y\bmod q$,
* the sites within distance $H$ of either end $l,b$ if $\delta<1$.

Choose a reference residue $v$ and let $D$ consist of all differences $f-v$ for $f\in F$, together with $x-y$ for each relevant equation of the nonpreferred sign (one endpoint suffices). Drop zero and identify opposite residues. Set $d=|D|$, $K=\lceil 16/\delta\rceil$. If
$$
 K^d\le L^{1/2},
$$
then a genuine maximum in the same interval has at least $g/(83200K^d)$ disjoint witnesses at defect $H$. In particular these exceed $3s$ for $s=O(g/L)$. With full slack and only one sign, $h\ge1$ distinct center residues suffice with $d\le h-1$, regardless of how many pairs occur at each center.

**Proof.** Consider all $q$ vectors $(at/q\bmod 1)_{t\in D}$ indexed by multipliers $a$, partitioned into $K^d$ equal boxes. At least $q^2/K^d$ ordered pairs lie in common boxes by Cauchy–Schwarz. Each difference of multipliers occurs at most $q$ times. Hence after excluding $j^{-1}$ the probability that $\|at/q\|<1/K$ simultaneously for all $t\in D$ is at least $1/(2K^d)$ for large $n$.

Conditional on such a multiplier require $r_v$ in $[5/8,3/4)$ for preferred positive sign, or its reflection for negative sign. This has probability $1/8$. All relevant centers then have phases strictly between $1/2$ and $13/16$ in the positive case, or between $3/16$ and $1/2$ in the negative case. The preferred carry cannot occur. Opposite carries are also impossible because their increments have norm below $1/K$. The full image is free by the exact phase argument. When $\delta<1$, the image minimum and maximum must come from the indicated end regions since displacement differences are less than $H$. Their phases differ by at most $2/K$, so the span increases by at most $2H/K\le\delta H$. Translation therefore suffices in either slack regime.

On a separated subset, deleting sites with relevant center residues costs at most $2d+1$ sites and clears defect $H$. The matching of size at least $g/13$ at $2H$ from the exact phase proof is available. Use the common phase tail with $u=1/(6400K^d)\ge L^{-3}$ eventually. Failure probability is at most $1/(32K^d)$, less than the probability of the joint phase event. This proves the claim.

The end condition can be costly for densely occupied boundaries. No assertion here guarantees these hypotheses at a rank jump or controls the combined cost over the full list.

### A phase switch preserving the exact rank under a span and sparsity condition

For triples take $g,L,m,q,T$ as in the common modulus argument below, with $q$ good for a genuine maximum $A\subset[0,n)$. Let $H=jq$ for a positive odd $j<2m$. Suppose
$$
 \max A-\min A+H\le n-1 .
$$
Count source equations $x+z-2y=\pm H$ with $x\le z$, allowing repetitions, but **only** when $x\not\equiv y\bmod q$. If there are at most three such equations, there exists another genuine maximum in the same interval with at least $g/26000$ disjoint witnesses at absolute defect $H$. The switch preserves the residue multiplicities up to permutation. This statement concerns the source defect, before any physical row trimming.

**Proof.** Apply the common map $f_j$ below directly to all of $A$. It permutes residue classes by multiplication by $1-ja$ and acts by translation within each class. It is therefore injective even on the untrimmed maximum. The change of span is at most $H$ because all displacements lie in a common interval of length $H$. Translate the image to fit. A new nonconstant progression requires an original signed defect $\pm H$ with matching carry $\pm1$. If $x\equiv y\bmod q$ then also $z\equiv y$ and the carry vanishes.

For an equation counted above, put $d=\|a(x-y)/q\|$. Conditional on $a$, the center phase is uniform. The positive carry occurs on $[0,d)$ and the negative one on $[1-d,1)$ up to null endpoints. Averaging either probability over all multipliers except $j^{-1}$ gives at most
$$
 \frac1{q-1}\sum_{b=0}^{q-1}\|b/q\|=\frac{q+1}{4q}.
$$
Consequently the probability that the full image fails to be free is at most $3(q+1)/(4q)$.

For counting witnesses only, restrict to a separated subset of size $g-o(g)$ by goodness of $q$. All its nonzero defect equations at $\pm H$ are counted, since congruence would force identical sites. Remove at most three more sites to clear them. As in the two-translate argument below, the resulting subset has a matching of size at least $g/13$ of one sign at absolute defect $2H$. Request the corresponding carry on that matching with $u=1/2000$. Failure has probability at most $1/10$ by the common modulus tail. The sum of both failure bounds is less than one for large $q$. Thus one map on the **full** maximum is free and transfers at least $g/26000$ disjoint witnesses. Translation leaves these equations unchanged.

More generally, for any fixed $0<\eta<1$ the same proof works if the probability of any forbidden carry is at most $1-\eta$ and a separated subset of size $g-o(g)$ can be cleared at defect $H$ by deleting $o(g)$ sites. Taking $u=\eta/400$ gives at least $\eta g/5200$ witnesses.

The span hypothesis implies $r_3(n-H)=g$ and fails at every rank jump. Moreover a small site cover can meet many equations. Finally this is an existence result for a switched optimizer, not a bound for every optimizer. It does not establish (259).

### Simultaneous transfers along progressions of indices

Use the triple setting and common phase map proved below. Let $J$ consist of $r\ge1$ distinct positive odd indices below $2m$, and let $R$ be the largest size of a subset of $J$ containing no nonconstant three-term progression. Put
$$
 B=10^4r,\qquad H=8R .
$$
If $B^H\le L^{1/4}$, the same full capped costs on $J$ can be attained by one free set of size
$$
 g-O(g B^H/L^{3/4})-o(g/L).
$$
For the first $r$ odd indices, $R=r_3(r)$ by affine equivalence. The point is that the number of stages depends on this smaller extremal number. The estimate is useful alongside the single-index bound, taking whichever gives less loss.

**Selection.** If $P\subset J$ has $v\ge2R$ members, retain each independently with probability $2R/v$. Deleting one vertex per surviving progression leaves at most $R$ vertices. Thus the original progression count is at least $v^3/(8R^2)$ by expectation. Some endpoint $j$ has at least $v^2/(4R^2)$ distinct opposite endpoints $t$, since each pair determines its midpoint $p$.

**Construction.** Start with the same separated and trimmed maximum as below, reserving room for $r$ moves. Here $r\le L^{1/32}$ so the same end loss is $o(g/L)$ by the separated product estimate. At stage $i$ maintain disjoint witnesses within each processed height numbering at least
$$
 D_i=g B^{H-i}/L^{3/4}.
$$
Initially no heights are processed. Among $b$ remaining indices let $P$ consist of those with maximum matching size below $D_i/100$ at absolute defect $pq$. If $|P|\le b/2$, mark the complement among the remaining indices processed and advance without moving. Otherwise select $j$ by the selection rule when applicable, or arbitrarily in $P$. Remove the sites of a maximal matching at $jq$, losing at most $3D_i/100$ sites. This clears both signs and leaves at least $0.97D_i$ witnesses per processed height.

For **each** $p\in P$ the remaining set has a matching of size at least $g/13$ of one sign at defect $2pq$. Indeed, temporarily discard the sites of a maximal matching at $pq$, at most $3D_i/100$ sites. On this temporary subset the two-translate bound below gives cover number at least $(1/2-o(1))g$ at $2pq$. A maximal matching covers by its sites and one sign accounts for at least half its edges. These matchings exist on the remaining set without paying any temporary deletions. They need not be disjoint across indices.

Apply $f_j$ once. For every opposite endpoint $t=2p-j$ selected above, request the carry of the same sign as its input defect $\pm2pq$, giving output defect $\pm tq$. Include $p=j$ to obtain $j$ itself. Request zero carry for old witnesses. Each input matching has size at least $g/(2L)$. With $u=1/(1000r)$ the common phase tail below and a union bound over at most $r$ requests give failure probability at most $1/5$. Each successful matching has size at least $D_i/B$. The image stays free because only the defect at $jq$ needed clearing. Mark these new targets processed and advance.

**Stage count.** For $b\ge4R$ either case removes at least $b^2/(16R^2)$ indices. For the halving case observe that when $r\ge2R$ the selection rule on $J$ gives $r^2/(4R^2)\le r-1$, hence $r\le4R^2$, which already suffices for the halving case. For $r<2R$ there is nothing to check. Each such stage with positive remainder increases $1/b$ by at least $1/(16R^2)$. There are at most $4R+1$ stages starting above or at $4R$, then fewer than $4R$ further stages. Thus $H$ suffices and each stage processes at least one index. The total permanent deletion cost after trimming is at most $0.03\sum_i D_i=O(D_0)$, justifying the near-maximum estimates throughout. The final matching sizes are at least $g/L^{3/4}$, so the same pair-load certificate below applies.

This construction changes the optimizer. It gives no lower bound on its original odd matchings and does not settle (259).

### Unconditional saturation on a prescribed growing list of odd indices

For triples let $g=r_3(n)$, $L=\log\log(2n)$ and use the BF.3 range with $\zeta=2$. There is an absolute $C=10^5$ with the following property for large $n$. Choose a good prime $q$ there for a maximum source. For **any prescribed** $r\le\lfloor\log L/(8\log C)\rfloor$ distinct odd indices below $2m$, there exists one triple-free $Y\subset[0,n)$ with
$$
 |Y|\ge g-O(g/\sqrt L)
$$
supporting at least $g/L^{3/4}$ disjoint triples at **each** of the prescribed defects $jq$. Thus both fractional and integral combined costs on this list equal the sum of the caps for $s=O(g/L)$. In particular the list can be the first $r$ odd multiples. This removes the cheap-input assumption for a shorter growing list, at a larger rank deficit. It does not require B1. The source may depend on the list.

**A common modulus with variable displacement.** By BF.3 and its prime version delete at most $g/L^2$ sites for injectivity modulo $q$. Put $T=2mq$ and trim both ends by $(r+2)T$. This costs $o(g/L)$ by $T=O(n/L^3)$ and the separated product bound as below. There is now room for $r$ moves of size at most $T$ and both physical copies. At a stage for index $j$ draw $a$ uniformly modulo $q$ except for $j^{-1}$, and $c$ uniformly on the unit circle. Use
$$
 r_x=\{ax/q+c\},\qquad f_j(x)=x+jq(c-r_x).
$$
The integer image is congruent to $(1-ja)x$ modulo $q$, preserving separation. For a signed defect $tq$ the new signed defect is $(t-jD)q$ with $D=r_x+r_z-2r_y\in\{-1,0,1\}$. Conversely every image midpoint comes from a source defect divisible by $q$. Thus if the current set is free and has no defect $\pm jq$, the entire image is free. The phase denominator is always $q$, even when the displacement is $jq$.

**Uniform lower tail.** Consider a fixed matching of $M\ge g/(2L)$ triples, all with defects divisible by $q$. Ask to retain carry zero on each, or prescribe a common carry $+1$ or $-1$. Let $Z$ count successes. Uniformly for $L^{-3}\le u\le1$,
$$
 \Pr(Z<uM)\le 200u .
$$
It suffices to check $u<1/200$. Put $w=4u$. For carry $+1$ take the center interval $[0,w)$, for carry $-1$ take $[1-w,1)$, and for zero take the interval of length $w$ centered at $1/2$. The first two work whenever $\|a(x-y)/q\|\ge w$, and the third whenever this norm is below $1/2-w$. Under the allowed multipliers the probability of a bad increment is at most $3w$ eventually by prime grid counting. Since the center is uniform given $a$, the expected bad count inside the interval is at most $3Mw^2$. The probability of losing more than $Mw/4$ to these increments is at most $12w$.

Before excluding one multiplier the center count has mean $Mw$ and variance at most $Mw+M^2w/q$ by the distinct center residues and the phase difference calculation below. Its probability of falling below $Mw/2$ after conditioning is at most $8(1/M+1/q)/w=o(u)$. This proves the tail bound. In particular
$$
 \mathbb E\sqrt{M/\max(Z,M/L^3)}\le401
$$
by integrating the tail at $u=t^{-2}$ for $1\le t\le L^{3/2}$.

**Iteration.** Put $P_i=L^{1/4}C^i$. After $i$ indices maintain matchings of sizes $M_j$ on the current free set with
$$
 \sum_{\text{processed }j}\sqrt{g/M_j}\le P_i .
$$
Initially the sum is zero. At the next index take a maximal disjoint matching. If its size is at least $g/(100P_i^2)$, keep it and do not move the source. The new sum is at most $11P_i$.

Otherwise remove all its sites, costing at most $3g/(100P_i^2)$ and clearing the new defect. Old matchings lose at most that many entries each, hence keep at least $0.97$ of their sizes. The sum of all deletion costs is $O(g/\sqrt L)$ by the geometric series. On the remaining source $E$ the even defect $2jq$ has cover number at least $|E|-r_3(n+jq)/2=(1/2-o(1))g$ by the two-translate argument below. Here $r_3(n+jq)\le g+r_3(T)$. Take a disjoint matching of at least $g/13$ of one sign, using injectivity and a maximal matching as below.

Apply one common $f_j$ to this stage's source. Request zero carry for each old matching and the sign of the even defect for the new matching. All input sizes exceed $g/(2L)$ since $P_i\le L^{3/8}$. The expected new sum with each success count truncated **from below** at its input size divided by $L^3$ is at most $401(2P_i+\sqrt{13})<P_{i+1}$. Choose an outcome at most this threshold. No floor can be active because its term alone would be at least $L^{3/2}>P_{i+1}$. The image is free and the untruncated invariant follows. At the end each matching has size at least $g/P_r^2\ge g/L^{3/4}$.

For large $n$ take $3s$ witnesses at each prescribed height and weight each by $1/3$. A local site has load at most $1/3$ and every pair has load at most one by BF.2 and disjointness. This certifies the full fractional and integral costs. The rank deficit allowed here is larger than the joining accuracy. The proof does not rule out a strict saving for exact maxima or address all $m$ heights simultaneously.

[Finite check](../erdos142-binary-join/common_carry.py) · [Output](../erdos142-binary-join/common_carry.log) verifies 773,970 carry identities, including 393,390 unchanged defects and 76,116 transfers. The tail and iteration estimates are analytic.

### Simultaneous transfer to both neighboring odd heights

In the triple transfer below let $L=\log\log n$, take BF separation through $R=\lceil(\log n)^4\rceil$ and put $\epsilon=\max(400s/g,L^{-2})$ for $s=o(g)$. Suppose $H=jq$ is cheap on the trimmed source $A$, and remove a minimum $H$-cover to form $E$ as below. Prescribe any nonempty list of odd $l$ for which $lH$ is cheap and $(2l+1)H$ is in range. There is **one** full phase image of $E$ in which both $(2l-1)H$ and $(2l+1)H$ have disjoint matchings of size at least $9s$ for all but an $O(\epsilon)$ fraction of this list. If the prescribed list has size $o(1/\epsilon)$ there need be no exceptions.

In particular if the first $r$ odd multiples of $H$ are cheap and $(4r-1)H$ fits, the output covers all but an $O(\epsilon)$ fraction of the first $2r$ odd multiples. For $s\asymp g/L$ this gives a complete list when $r=o(L)$. The same conclusion holds if only $H$ has a cover of size below $9s$ and the other input cover sizes are uniformly $o(g)$, since that suffices for the even matchings. It does not imply such a list of cheap input heights exists.

**Proof.** For each input take a site-disjoint matching of defect $2lH$ on $E$ as in the next argument. Keep a single sign occurring at least half the time, leaving $M\ge g/13$ triples eventually. For uniform $v$ among units modulo $H$ and independent uniform $c$, write
$$
 r_x=\{(2v+1)x/H+c\},\qquad D_{xy}=\|(2v+1)(x-y)/H\|.
$$
Here $y$ is the center and $x$ either endpoint. If $D_{xy}\ge\epsilon$, then $r_y\in[0,\epsilon)$ forces carry $+1$ and $r_y\in[1-\epsilon,1)$ forces carry $-1$, up to null boundaries. These give the two target defects in some order fixed by the common sign.

For either boundary interval, let $Z$ count its centers. Initially allow $v$ uniform over **all** residues. Then $\mathbb E Z=M\epsilon$. For distinct centers the phase difference is uniform on an evenly spaced grid of order $H/\gcd(H,y-y')>R$ since $H$ is odd and BF separation holds. The first phase is independent of this difference because of $c$. The joint probability is therefore at most $\epsilon(\epsilon+1/R)$, giving
$$
 \operatorname{Var} Z\le M\epsilon+M^2\epsilon/R .
$$
Conditioning back to units multiplies the Chebyshev bound for $Z<M\epsilon/2$ by at most $H/\varphi(H)\ll\log(2H)$, since the product of $1+1/p$ over prime divisors is at most the harmonic sum through $H$ and the remaining product of $(1-p^{-2})^{-1}$ is bounded. The resulting probability is $o(\epsilon)$.

For a unit multiplier the probability of $D_{xy}<\epsilon$ is at most $2\epsilon+O(R^{-1/2})$. Indeed the order $a=H/\gcd(H,x-y)$ exceeds $R$, and the reduced-residue discrepancy is $O(2^{\omega(a)}/\varphi(a))=O(a^{-1/2})$ by inclusion-exclusion and the prime factor formula (each prime at least seven contributes at most one to the ratio after multiplication by $\sqrt a$). Conditional on the multiplier, the center still lands in the designated interval with probability $\epsilon$. Thus the expected number of bad increments there is at most $3M\epsilon^2$. Markov bounds the probability of losing more than $M\epsilon/4$ by $12\epsilon$. No independence of the increments is needed. With probability $1-O(\epsilon)$ both intervals consequently supply at least $M\epsilon/4\ge9s$ transferred triples each. Averaging failed indices gives the result.

[Finite check](../erdos142-binary-join/transfer_tail.py) · [Output](../erdos142-binary-join/transfer_tail.log) tests both carry rules in 728,866 cases and the first moment on 139 windows. The variance bound is proved analytically.

### Saturated costs on near-maxima even when the actual joining loss is negligible

For triples take the parameters of BF.3 with $\zeta=2$, $N=2n$, $g=r_3(n)$ and any positive integer demand $s=o(g)$. For every sufficiently large $n$ there is one free $Y\subset[0,n)$ of size
$$
 |Y|\ge g-9s-o(g/\log\log n)
$$
and a subset of at least $\sqrt m/500$ heights of one BF list on which **both the fractional and integral combined costs equal the sum of all caps**. The subset need not be consecutive. For $s\asymp g/\log\log n$ this includes infinitely many lengths with $2g-r_3(2n)=o(s)$. No exceptional rank gap is assumed.

**Preparation.** Choose a maximum and a good $q$ by BF.3 with $R\to\infty$. Write $T=2mq$ and trim to $[2T,n-2T)$ after the BF deletion, obtaining $A$. The loss is $o(g/\log\log n)$ since $T=O(n/(\log\log n)^3)$ and the separated product with the digit bound gives $r_3(2T)/g\le(\log\log n)^{-3+o(1)}$. This leaves room to move every site by less than $T$ and still fit both physical rows. Write $\tau_h$ for the minimum site cover of defect $h$. Call a height expensive if $\tau_h\ge9s$. On any set of expensive heights the costs are full. Indeed from any fractional cover (579) replace each pair by its price on one endpoint at each active height, paying at most three times by BF.2. At each height this gives local fractional cost at least $(1-c_h)\tau_h/3$ by rounding at one third, with cap price $c_h\in[0,1]$. Thus after summing and dividing by three the total fractional bill is at least the sum of the caps. For integral bills alone the threshold $3s$ suffices by replacing each pair by at most three local payments directly, so the entire proof for integral costs alone gives the improved deficit $3s+o(g/\log\log n)$.

**Transfer.** If the first $\lfloor\sqrt m\rfloor$ odd indices are all expensive we are done. Otherwise choose a cheap $H=jq$ there and remove a minimum $H$-cover from $A$, leaving $E$. For every odd $1\le l\le\sqrt m/3$, the heights $lH$ and $(2l-1)H$ are in the original list. If at least $\sqrt m/20$ of the $lH$ are expensive on $A$, again use $A$. Otherwise at least $\sqrt m/10$ are cheap. For each cheap one,
$$
 \tau_{2lH}(E)\ge |E|-\tau_{lH}(A)-r_3(n+lH)/2
 \ge(1/2-o(1))g.
$$
Indeed deleting both covers leaves a set giving two disjoint free translates at spacing $lH$ by the binary second-difference argument of BC.2. Subdivision gives $r_3(n+lH)\le g+r_3(T)$. A maximal disjoint collection therefore has at least $(1/6-o(1))g$ witnesses of defect $2lH$. All have distinct sites by injectivity modulo $q$ and oddness of $q$.

Apply the **same** full phase map below with height $H$, uniform unit $v$ and phase $c$ to all of $E$. Its image $Y$ is free because ordinary and absolute $H$ defects are absent. The source residues modulo $q$ are multiplied by the unit $-2v$, preserving BF separation. For an ordered witness $(x,y,z)$ of signed defect $2lH$ let $r_w=\{(2v+1)w/H+c\}$. The two endpoint phases are the center phase plus and minus $(2v+1)(x-y)/H$ modulo one. The probability that $r_x+r_z-2r_y=1$ is exactly the distance of this increment to the nearest integer, by taking the center phase in the bottom interval of that length. For negative defect use the top interval. The mean over units is $1/4+o(1)$ by the same reduced-residue estimate as below, since the order of $x-y$ modulo $H$ exceeds $R$. The new absolute defect on this event is $(2l-1)H$. Divisibility by $H$ is essential here.

By linearity some one map transfers at least $g/25$ witnesses per cheap index on average. At any index the transferred collection stays disjoint and has at most $g/3$ members. Hence at least $1/20$ of the cheap indices have at least $g/50$ transferred witnesses each, which makes their distinct output heights expensive eventually. This proves the asserted count.

**Stable lengths.** For $n=2^i$ the nonnegative increments $\log(2r_3(n)/r_3(2n))$ sum to $O(\sqrt J)$ over $J\le i\le2J$ by the digit bound. Some increment is $O(1/\sqrt J)$, giving the stated negligible loss. This shows why a uniformly cheap cover for *every* near-maximum on *every* growing sublist would be too strong. It leaves the original question about genuine maxima and the full list open.

[Check](../erdos142-binary-join/transfer_defect.py) · [Output](../erdos142-binary-join/transfer_defect.log) verifies the transfer probabilities on 976 cases with 42,688 successful phases, using only index multiples of the chosen base.

### A full phase map for triples and a Fourier test for cheap odd covers

Let $A\subset[0,n)$ be triple-free, $g=|A|$, and let $\tau_h$ be its full source cover number for absolute defect $h$ including repetitions, with $h$ positive and odd. There is a necessary condition for a cheap cover using only the original source and shorter ranks. For every $0<\lambda\le1$, integer $u$ coprime to $h$, and $\theta=(u+\lambda)/h$, put $M=\lceil\lambda(n-1+h)\rceil$. Then
$$
 \tau_h\ \ge\ \lambda g-r_3(M)+
 \frac{|\sin(\pi\lambda)|}{\pi}
 \left|\sum_{x\in A}e^{2\pi i\theta x}\right|.
$$
There is **no residue separation assumption** here. At height one this tests every frequency in the open unit interval. On a common trim it tests the residual cost directly.

**Proof.** Delete a minimum cover, leaving $E$. At any phase $c$ keep $x\in E$ with $r_x=\{\theta x+c\}<\lambda$. Send it to the integer
$$
 f(x)=h\lfloor\theta x+c\rfloor-ux=\lambda x+h(c-r_x).
$$
Equal images force congruence modulo $h$ and distance strictly below $h$, so the map is injective. An image midpoint forces the source defect to be a multiple of $h$ strictly below $2h$ in magnitude. Zero contradicts freeness and the other possibilities contradict the deletion. The image diameter is strictly below $\lambda(n-1+h)$, so the number of original sites in the phase interval is at most $r_3(M)+\tau_h$. This count as a function of $c$ has mean $\lambda g$ and first Fourier coefficient of magnitude equal to the sine term above. Subtract the count from its upper bound and use the triangle inequality for the first coefficient of the nonnegative difference.

In particular if $g=r_3(n)$ on the dyadic first-loss lengths of the notebook, $h=o(n/L)$ and $\tau_h=o(g/L)$, the occupancy rank estimate gives
$$
 |\sin(\pi\lambda)|\,|\widehat{1_A}(\theta)|\ll g/L,\qquad L=\log\log n ,
$$
uniformly with the unnormalized transform. Indeed for $M\le n$ use $(1+O(1/L))(M/n)^{1-O(1/L)}\le M/n+O(1/L)$ uniformly. For larger $M$ the excess interval costs $o(g/L)$ by the same bound and subdivision. The test does not guarantee a frequency with enough bias to force a large bill.

**Upper comparison at full retention.** Now use the common trimmed separated BF source, take $\lambda=1$ and $u=2v$ with $v$ a uniform unit modulo $h$. Keep **all** sites. Every nonconstant image triple pulls back to an actual mixed triple by the midpoint calculation and injectivity modulo $h$. Conversely a physical triple of odd step $d$ with sources in physical order survives with conditional probability
$$
 \frac12-\left\|(v+1/2)d/h\right\|
$$
over uniform $c$. To see this write its physical sites as $2x_i+h e_i$ with alternating bits. The three numbers $r_{x_i}+e_i/2$ must progress as real numbers, and already progress modulo one with the indicated increment. For bits $0,1,0$ the endpoint intervals are $[0,1)$ and the center interval is $[1/2,3/2)$. A real progression must use the nearest increment since the endpoints differ by less than one. The center then ranges from $1/2$ to $1$ minus the absolute increment, up to endpoints. For bits $1,0,1$ the corresponding range is from $1/2$ plus the absolute increment to $1$. This proves the formula.

By the reduced-residue estimate below the unit average is $1/4+o(1)$ uniformly. Thus for the original fractional cost $F$ and the image cost $F'$ with resources inherited by pullback,
$$
 (1/4-o(1))F\le\mathbb E F'\le F .
$$
This improves the factor 18 in the two-band comparison to 4 for triples. The proof averages image payments as below. For example $\mathbb E F'<(1/4-\epsilon)ms$ suffices for the strict fractional test in DZ with its common-deletion allowance. An independent bound on this expectation is missing. Keeping every site matters here because at full slope there are no untested image progressions for triples.

[Finite check](../erdos142-binary-join/full_phase.py) · [Output](../erdos142-binary-join/full_phase.log) tests 384 word averages, 2,076 image occurrences and 6,888 contracted phase maps. These checks concern the finite map identities.

### Exact one-copy phase maps for all lengths and both step ranges

On the separated BF source, trim once so both physical copies fit at all listed heights. Write $A$ for the remaining $k$-free set. At each height $h$ take a uniform unit $v$ modulo $h$ and a uniform real $c\in[0,1)$. For fixed $0<\lambda\le4/3$ set
$$
 \theta=(2v+\lambda)/h,\quad r_x=\{\theta x+c\},\quad
 f(x)=\lambda x+h(c-r_x)=h\lfloor\theta x+c\rfloor-2vx.
$$
Put $b=\lambda/4$. Keep only sites with $r_x\in[0,b)\cup[2b,3b)$. This gives at most one integer image per source in an interval of diameter at most $\lambda(n-1)+h$. In particular $\lambda<1$ permits contraction. The largest choice $\lambda=4/3$ gives the best capture probability here.

**No spurious progressions.** The map is injective since modulo $h$ it is multiplication by a unit on distinct residues. Write $r_x=2bB_x+t_x$ with $B_x\in\{0,1\}$ and $0\le t_x<b$. Along an image progression the sources progress modulo $h$, so every second difference $\Delta^2 x$ is divisible by $h$. Also
$$
 \lambda\,\Delta^2 x/h=(\lambda/2)\Delta^2 B+\Delta^2 t .
$$
Since $|\Delta^2 t|<\lambda/2$, the bit difference is even and the residual difference zero. Thus the bits have period two. Constant bits would give an ordinary source progression. Otherwise the sites $2x+h(1-B_x)$ form a physical progression, in one order or its reverse. The step cannot vanish because the sites are distinct. This uses all $k$ positions.

**Exact detection.** Fix a physical word $2x_i+h e_i$ of odd step $d>0$, with alternating bits $e_i$. Its sources in that order give an image progression in either direction with conditional probability
$$
 \left(b-(k-1)\left\|(v+\lambda/2)d/h\right\|\right)_+
$$
over $c$, where the norm denotes distance to the nearest integer. Indeed the preceding second-difference identity forces $B_i=1-e_i$, since the opposite alternating choice gives the wrong sign. Modulo one, the required residuals $r_{x_i}-2b(1-e_i)$ have common increment $(v+\lambda/2)d/h$ by the physical word equation. To stay in $[0,b)$ their actual increments must be the same nearest representative since $b<1/2$. Conversely such a run gives an image progression by the identity. The initial residual modulo one is uniform, and the admissible starting interval has the displayed length. No comparison between $d$ and $h$ is needed.

The order $h/\gcd(h,d)$ exceeds the BF.1 separation parameter $R$ since $x_2-x_0=d$ and $q\mid h$. Thus the unit average equals
$$
 p+o(1),\qquad p=\frac{b^2}{k-1},
$$
uniformly for fixed $k,\lambda$ as $R\to\infty$. Indeed the random part is uniform on reduced residues at this order, and inclusion-exclusion bounds the interval discrepancy by $O(2^{\omega}/\varphi)=o(1)$ as in EK. Integrating the triangular function gives the formula.

**Combined upper test.** On the same source and with the same caps and global pair identities let $F$ denote the minimum fractional bill (579), and $F'$ the bill on the pulled-back image progressions only. Use any joint law of the maps with the specified per-height distributions. Then
$$
 (p-o(1))F\le\mathbb E F'\le F.
$$
The upper bound follows by restriction. Average optimal image payments, extended by zero, on the original resource list. Each original row receives expected coverage at least its capture probability by choosing one physical witness. Dividing by the minimum capture probability gives a feasible original bill. These expectations are over finitely many possible row families.

In particular for $\lambda=4/3$ the comparison costs $9(k-1)+o(1)$, polynomial in $k$ in its leading constant, compared with the independent-bit loss in the periodic test. An expected image bill below $(p-\epsilon)ms$ for fixed $\epsilon>0$ implies (259) after the common enlargement in DZ, provided its hypotheses hold. On the unchanged instance use the additional rounding factor from the joint rounding section. A common trim must be charged against the available deletion budget in either case. The unknown is an upper bound on the image bills for genuine maximizers. The absence of spurious progressions alone does not imply this.

[Finite check](../erdos142-binary-join/phase_bands.py) · [Output](../erdos142-binary-join/phase_bands.log) uses $\lambda=4/3$ and $3\le k\le6$. It verifies 548 conditional counts, including 111 positive short-step cases, and pulls back 662 image progressions. The phase grid is exact since all endpoints are multiples of $1/(3h)$.

### Two contractions per dyadic scale detect every odd triple defect

Fix a triple-free $A\subset[0,n)$ and any positive odd $h$. For the full two-row lift, first cover the pairs at distance $h$ and let $E$ be the remaining source. Such pairs are mandatory because a repeated center and endpoint realize the odd defect. For clipped rows this preliminary payment is sufficient but need not be necessary. For each $q=2^j$ with $4\le q\le2(n-1)$ use phases $s=0,q/2$ and define
$$
 r_s(x)=(h^{-1}x+s)\bmod q,\qquad
 f_s(x)=\frac{(q-1)x+h(r_s(x)-s)}q,\qquad
 T_s(x)=(f_s(x),x\bmod h).
$$
The inverse is modulo $q$ and the first coordinate is integral. Test midpoint equations on $T_s(E)$ in $\mathbb Z\times\mathbb Z/h\mathbb Z$, ignoring triples whose three residues $r_s$ all belong to $\{0,q-1\}$.

**Exact test.** The union of the pulled-back nonconstant triples from these tests is precisely the distinct-site defect family $|x+z-2y|=h$ on $E$. Thus one can pay a common source cover across the tests. Summing separate cover costs is sufficient. The result includes physical steps below $h$.

Indeed equality of two images implies the source difference is divisible by $h$ and has magnitude at most $h$, hence injectivity on $E$. For any tested midpoint the source defect is a multiple of $h$, and
$$
 (q-1)(x+z-2y)=-h(r_s(x)+r_s(z)-2r_s(y)).
$$
The defect cannot be zero by freeness, and magnitude $2h$ would force only the two extreme residues. This proves one direction.

Conversely, first take positive defect $h$. The two endpoint differences from $y$ sum to $h$, so exactly one is even. Write its nonzero absolute value as $2^v u$ with $u$ odd and take $q=2^{v+1}$. The normalized endpoint offsets modulo $q$ are $q/2$ and $q/2+1$. Exactly one phase has $r_s(y)\ge q/2$. Both offsets then wrap, giving residue defect $1-q$ and consecutive endpoint residues, which cannot both be extreme. For negative defect the offsets are $q/2,q/2-1$ and the phase with $r_s(y)<q/2$ gives residue defect $q-1$. This proves the assertion. In particular the same scale and phase lists suffice for all heights in BF, with the maps depending on the height.

**When the integer coordinate suffices.** If $\gcd(h,q-1)=1$, equality or a midpoint on the first coordinate forces the corresponding source difference or defect divisible by $h$. For prime $h$ only $O((\log n)^2)$ primes need to be excluded for all scales at once, by summing $\log_2(q-1)$ over the list. For composite heights the second coordinate matters. The [finite check](../erdos142-binary-join/dyadic_contract.py) on the ambient interval of length 25 verified 5,512 forward cases including 3,432 short ones and 13,202 reverse incidences excluding ordinary midpoint equations. It filtered 22,682 extra incidences lacking divisibility ([output](../erdos142-binary-join/dyadic_contract.log)).

**Rank test at prime heights.** For any integer $q\ge2$ coprime to $h$ with $\gcd(q-1,h)=1$, take all $q$ phases. Suppose $E$ has no odd defect $h$ and $|E|=g-u$, $g=r_3(n)$. For each phase the two extreme classes map to the same residue modulo $q-1$, and no other class maps there, since $f_s(x)\equiv h(r_s(x)-s)\pmod{q-1}$. Let their sizes be $a_s,b_s$ and let $z_s$ be the maximum triple-free size in their combined integer image. Then
$$
 \sum_{s=0}^{q-1}\left(z_s-\frac{a_s+b_s}{2}\right)
 \le q\,r_3\!\left(\left\lceil(1-1/q)(n-1+h)\right\rceil+1\right)
 -(q-1)(g-u).
$$
Each summand is nonnegative since a single class maps affinely. The midpoint calculation leaves only triples inside the extreme classes. Replace their union by a largest free subset, use the displayed diameter bound from the formula for $f_s$, and sum, noting each source occurs in the extreme classes twice. This extends the earlier adjacent-class inequality to separated classes differing by $h$ modulo $q$.

The image tests give an upper bound on the cost at one height if their union can be covered cheaply. The rank inequality instead gives a necessary condition for that saving. Neither supplies a uniform saving at the B1 demand.

### Rounding local sites, caps and global pairs together on the original BF instance

Use the separated system and the fractional cover (579) with caps allowed. Write $F_1$ for its minimum and $U_s$ for the integral minimum on the same instance. For $k=3$,
$$
 U_s\le (119/50)F_1.
$$
For general $k$ put $D=\binom k2$, $d=k/2+\beta$ with $\beta=0,1,1/2$ for $k$ divisible by four, twice an odd number, or odd respectively. For any $a>d$, $0<\lambda<D$, put $p_0=1-d/a$. Then
$$
 U_s\le \max\left\{a,\ \lambda+D\frac ad
 \max_{p_0\le t\le1}(1-p_0/t)(1-\lambda t/D)^D\right\} F_1 .
$$
In particular a valid factor as $k\to\infty$ is
$$
 d+\log D-2\log\log D+1 .
$$
This saves a growing additive term over the worst-case harmonic estimate (581) with the same universal multiplicity bound $D$. The claim concerns the original instance. DZ already gives a stronger strict-savings implication when the common deletion may be enlarged.

**Proof.** Use one row per distinct support at each height. Each global pair appears in at most $D$ rows. Indeed orient a witnessing word so a specified member precedes the other. Their two slots determine the modular step by invertibility and all source sites by injectivity, and the first second difference determines the height. Also either parity accounts for at most $d$ sites per support, since slots two apart differ by an odd physical step in source coordinates. Consecutive blocks of four split evenly and a remainder of three has both parities.

Take feasible cap, local and pair prices $c_h,x_{hu},p_e$. Buy each global pair independently with probability $\min(1,\lambda p_e)$. At height $h$ pay the cap with probability $\min(1,ac_h)$. If it is not paid, put $z=1-ac_h>0$ and take a fresh uniform $u$ on $[0,1]$. Buy even sites with price at least $zu/a$ and odd sites with price at least $z(1-u)/a$. These choices are independent of the pair stage. The expected local and cap costs are bounded by $a$ times their fractional costs.

Fix a row of total pair price $t$ and total local price $l$. Let $M_0,M_1$ be the largest local prices of its two parities. The probability it survives cap and site choices is
$$
 (1-ac_h-a(M_0+M_1))_+
 \le (1-(a/d)(c_h+l))_+
 \le (1-(a/d)(1-t)_+)_+ .
$$
Here $l\le d(M_0+M_1)$, and the exact probability follows from the length of the remaining interval for $u$, including zero survival when the cap is certain. The pair survival probability is at most $(1-\lambda t/D)_+^D$ by arithmetic-geometric mean when no pair is certain and trivially otherwise.

Pay one local site per surviving row. For $t\le p_0$ this never costs anything. For $p_0<t\le1$ the expected extra payment divided by $t$ is bounded by the maximand times $a/d$. Above one the bound on this ratio is nonincreasing. Sum over rows using $\sum_{\rm rows}t\le D\sum_e p_e$, then add the expected initial pair payments. Replacing an excessive local bill by the cap can only help. This proves the formula.

**Constants.** For the maximand the derivative has the sign of
$p_0-\lambda t^2+p_0\lambda t(D-1)/D$ in the interior. There is one positive root. For $k=3$ take $a=119/50$, $\lambda=18/25$. The [rational check](../erdos142-binary-join/combined_round.py) brackets the maximum point by bisection, using the right endpoint for the increasing factor and the left for the decreasing factor. The [output](../erdos142-binary-join/combined_round.log) also certifies factors $3.01,4.14,5.27$ for $k=4,5,6$ respectively.

For large $k$ write $x=\log D-2\log\log D+1$, $a=d+x$, $\lambda=d$. Use $1-p_0/t\le(t-p_0)/p_0$ and $(1-dt/D)^D\le e^{-dt}$. The amount added to $\lambda$ is at most
$$
 D(a/d)\frac{e^{-dp_0}}{e\,dp_0}.
$$
Since $dp_0=x+o(1)$, its ratio to $x$ tends to $e^{-2}<1$. This gives the stated asymptotic bound.

**Direction of the test.** In triples $F_1<50ms/119$ suffices for (259) without further common deletion. Under B1 the missing step is still an independent upper bound on a feasible bill. The rounding argument does not produce such prices.

### Physical deletions halve the label bound and give rounding for every length

The label argument below paid for both copies of the designated source site. One copy suffices, even before modular separation. There is also a separate fractional test that lets a physical site cover all its roles together.

Let $A\subset[0,n)$ be a maximum $k$-free set of size $g$. For odd $1\le h<2W$, $W\le n$, consider progressions in $(2A\cup(2A+h))\cap[0,2n)$. Each has odd step, since even steps stay in one free row. Mark any three consecutive terms per progression. Their endpoint sources $x,z$ have opposite parity by the odd physical step. Put $x$ even and $z$ odd, and let $y$ be the middle source. Use the three labels and costs of the next section on the marked triples only, with fractional minimum $F$. Then
$$
 2g-r_k(2n)\le r_k(W)+\frac{3F}{2W}.
$$
An integral bill $C$ gives $C/W$ in place of $3F/(2W)$. Indeed the signed defect $d=x+z-2y$ is $h$ for endpoints in the even physical row and $-h$ otherwise. The label and designated source recover $d$ by subtracting twice the source from the center label or subtracting the endpoint label from the source. Thus every charged incidence specifies a single physical vertex to delete, even when the center source repeats an endpoint. The rounding below selects a label cover of cost at most $3F/2$, so averaging the resulting physical deletions proves the bound.

In particular the dyadic argument below gives a fractional label matching of mass at least $(2/3-o(1))\Delta n$ and a disjoint label matching of size at least $(2/9-o(1))\Delta n$ for **every fixed $k$** on its selected lengths. Here the candidate-site sets have size at most $r_k(2W)$ by restriction. The factor two improvement concerns joining. For a source cover in (259) one still pays once per source, so the old sufficient threshold $3F/(2m)<s$ is unchanged.

**Separation audit.** On a source injective modulo odd $q$ with all heights multiples of $q$, every present label costs exactly one. Indeed the designated site is congruent to half the center label or to the endpoint label modulo $q$. The recovered site determines the sign and height. In particular the label program decomposes completely by height and sign on this source. It cannot by itself exploit payments shared across BF heights.

**Pooling physical roles.** Let $P_h$ be the fractional vertex cover minimum on the physical $k$-term progressions at height $h$, giving each physical vertex unit cost. Then
$$
 2g-r_k(2n)\le r_k(W)+\frac1W\min\left\{\frac32 F,\ c_k\sum_h P_h\right\},
\qquad
 c_k=\begin{cases}
 k/2&k\text{ even},\\
 k/2+1/4&k\equiv3\bmod4,\\
 k/2+3/8&k\equiv1\bmod4 .
 \end{cases}
$$
We have $\sum_h P_h\le F$ by adding the prices charged to each physical vertex. The pooled term uses all $k$ sites and can exploit a common vertex appearing in different roles.

**Rounding proof.** Assign random numbers uniform on $[0,1]$ marginally to the four physical residue classes modulo four so that their sum with multiplicity over any odd-step progression is at most $c_k$. Delete a vertex of fractional price $p$ if its class number is at most $c_kp$. Every progression is hit since its prices sum to at least one, and expected cost is at most $c_kP_h$. For even $k$ use complementary uniform numbers on even and odd sites.

For odd $k$ use the following elementary coupling. Given positive lengths with largest at most half their sum, form planar vectors of these lengths summing to zero by closing a polygon. Equivalently, the possible magnitudes of a sum of segments of lengths totaling $S$ with maximum $M$ form $[\max(0,2M-S),S]$ by adding segments one at a time and the triangle inequality. Project the vectors onto a uniform random unit vector in three dimensions. Each projection is uniform between minus and plus the corresponding length, by the equal-area formula for spherical bands. Thus one can couple uniform variables on intervals so their weighted sum is constant whenever the weighted half-widths satisfy this polygon condition, by centering and scaling the projections.

* For $k=4a+3$ randomly permute $(U,U,V,Z)$, with $U$ uniform on $[0,1/2]$ and $V,Z$ uniform on $[1/2,1]$. The largest possible sum along a progression is bounded by $(2a+1)U+(a+1)(V+Z)$ because one occurrence of the smallest class is omitted from $a+1$ full cycles. Couple this expression to its mean $2a+7/4$. The length ratios are $2a+1,a+1,a+1$.
* For $k=4a+1$, $a\ge1$, randomly permute $(U,V,Z,T)$ with the first three uniform on $[0,3/4]$ and the last uniform on $[3/4,1]$. The largest possible sum is bounded by $a(U+V+Z)+(a+1)T$. Couple it to its mean $2a+7/8$. The length ratios are $3a,3a,3a,a+1$.

Both lists satisfy the polygon condition, and the independent uniform permutations give the required uniform marginal at each residue. This proves the estimate. In particular a large joining loss forces a large fractional physical packing by duality. No estimate making either bill small on the exceptional lengths has been proved.

[Check](../erdos142-binary-join/physical_round.py) · [Output](../erdos142-binary-join/physical_round.log) verifies the physical-site rule on 8,444 triples, uniqueness on 6,494 separated labels and the length and mean calculations for odd lengths through 499. The coupling argument is analytic.

### An upper test for joining triples using three integer values

Let $A\subset[0,n)$ be a triple-free maximum of size $g$, and take $1\le W\le n$. Use **all** ordered triples $x,y,z\in A$ with $x$ even, $z$ odd and $h=|x+z-2y|<2W$, allowing $y=x$ or $y=z$. Give each row three labels, in separate parts.
$$
 (0,x+z),\qquad(1,2y-z),\qquad(2,2y-x).
$$
For each label $e$, charge $c_e$ equal to the number of distinct pairs (height, site) on its rows, using site $y,x,z$ respectively in the three parts. Then $c_e\le R=r_3(2W)$. Indeed a site and its label determine $h$. The possible sites for a sum $a$ are $(a\pm h)/2$, a consecutive interval of length $2W$. For either other label $a$ they are $a\pm h$, a progression of length $2W$ and step two. Restriction and rescaling prove the claim, including at the boundary.

Let $F$ minimize $\sum_e c_e p_e$ over nonnegative label prices with the three prices on each row summing to at least one. Then
$$
 2g-r_3(2n)\le r_3(W)+3F/W .
$$
With an integral label cover costing $C$ the last term improves to $2C/W$.

**Proof.** For integral choices delete each purchased label's designated sites at their indicated heights. The total local cost is at most $C$. Thus some height uses at most $C/W$ sites. Delete these from both copies in $2A\cup(2A+h)$ and clip to $[0,2n)$. Clipping costs at most $r_3(W)$ by restriction to the final $W$ source sites. An even-step progression was already excluded by freeness. Odd steps put the two endpoints in the same copy and give exactly one of the two defect signs. Their source parities differ, so they are represented even if the source center repeats an endpoint.

For fractional prices draw $u$ uniformly on $[0,1/2]$ and randomly permute $u,u+1/2,1-2u$. Each coordinate is uniform on $[0,1]$ by the mixture of the two half intervals and the full interval. Multiply by $2/3$ to obtain three thresholds summing to one. In each part buy all labels at or above its threshold. This covers every row with expected bill at most $3F/2$, proving the estimate.

**A necessary packing using the same source across heights.** By finite linear programming duality one can weight the rows with total mass $F$ and load at each label at most $c_e$. Dividing by $R$ gives unit loads. For the dyadic obstruction with $L=\log\log n$, $W$ a dyadic length of order $n/L^2$, the shorter-scale bounds give $R=(1+o(1))2Wg/n$ and $r_3(W)=o(g/L)$. Write $\Delta=1-r_3(2n)/(2g)\gg1/L$. The fractional matching therefore has mass at least
$$
 F/R\ge(1-o(1))\Delta n/3.
$$
A maximal collection disjoint in all three labels has size at least $F/(3R)$ since its labels meet every row. This forces $\gg n/L$ simultaneous rows with no repeated label in any part. Rows with repeated source sites contribute at most $2g$ to such a collection, since $y=x$ fixes the third label to $x$ and $y=z$ fixes the second to $z$. This is negligible by the triple density bound. In contrast to site-disjoint packing, the required count exceeds the size of the source.

The upper test also applies directly to a single-height version of (259). If $3F/(2W)<s$, some height has a source cover of cost below $s$ before any separation. For a BF list $h=(2j+1)q$, $0\le j<m$, use only those rows, replace $W$ in the denominator by $m$, and use $r_3(2m)$ for the label cap since the two candidate sets now have steps $q$ and $2q$. The clipping bound becomes $r_3(mq)$ when $mq\le n$. On that list the strict test implies (259) in BF.4 after restricting to the separated source. No estimate that makes the test strict for genuine exceptional maxima has been established.

[Check](../erdos142-binary-join/value_cover.py) · [Output](../erdos142-binary-join/value_cover.log) verifies the label-site counts and candidate progressions on 693 free sources and 4,412 odd-defect rows.

### Synchronizing nearby moduli from just one starting modulus

The window estimate below has a simultaneous variant with a loss depending on the number of indices. It requires matchings at only one modulus and uses no B1 assumption, freeness or maximality.

Let $A\subset[0,n)$ and let $l_1,\ldots,l_r$ be distinct positive odd indices. At an odd $q_0$ suppose each absolute defect $l_i q_0$ has a matching of $2b$ triples in $A$. Let $W\ge2$ be integral with $6W\max_i l_i\le n$. Set
$$
 \alpha=(b/(2n))^r,\quad a=\lfloor\alpha b/2\rfloor,\quad
 J=\lfloor\alpha W/(16r)\rfloor,\quad
 H=\lfloor Ja^2/(400n^2)\rfloor,\quad B=\lfloor Ja^4/(10000n^3)\rfloor .
$$
Assume $\alpha W\ge32r$ and $B\ge n$. For at least $\alpha W/8$ distinct $q=q_0+6d$, $1\le d<W$, **every** index has a matching of size $a$ and more than $B$ distinct three-site supports of defect $l_iq$ even after any $H$ forbidden sites for the support count. The matchings of size $a$ are before forbidding sites. Masks may depend on index and modulus.

**Diagonal shift.** At each index choose $b$ disjoint ordered triples of the same sign $\sigma_i$, so $x-2y+z=\sigma_i l_iq_0$. Let $X_i$ be their first endpoints, $X=\prod_i X_i$, and $v_i=6\sigma_i l_i$. The $W$ translates $X+uv$ for $0\le u<W$ lie in a box with at most $(2n)^r$ integer points. Counting coincidences by Cauchy–Schwarz gives
$$
 \sum_{u,u'=0}^{W-1}\prod_i |X_i\cap(X_i+(u-u')v_i)|
 \ge W^2 b^{2r}/(2n)^r=\alpha W^2 b^r.
$$
At least $\alpha W^2/2$ ordered pairs contribute at least $\alpha b^r/2$ each, since no contribution exceeds $b^r$. Remove the diagonal, use symmetry and note that each positive difference occurs at most $W$ times. There are at least $\alpha W/8$ good positive differences, and in fact at least $\alpha W/4-1/2$. Each factor for such a difference is at least $\alpha b/2$. Replace $x$ by $x+dv_i$ whenever it remains in $X_i$. The replacement is injective and stays disjoint from the other two slot pools. The new defect is exactly $\sigma_i l_i(q_0+6d)$.

**Amplification.** At a given index fewer than $J$ good differences can have a mask of size $H$ leaving at most $B$ supports. To apply the adaptive exchange lemma one must have lists avoiding the masks. Start instead with the unmasked lists of size $a$ and shorten them to $a' = a-H$ after discarding masked triples. Then $J\le n$, $a'\ge0.99a$ and the adaptive lemma applies at $J$ distinct heights, since $H\le J(a')^2/(100n^2)$. Its lower bound contradicts $B+n\le2B<J(a')^4/(384n^3)$. Excluding the bad differences over all $r$ indices costs at most $\alpha W/16$, leaving the claimed number.

**Range.** For $b,W=n^{1-o(1)}$ and $r\log(2n/b)=o(\log n)$ the number of moduli, the matching size and the mask budget are $n^{1-o(1)}$ and the support bound is $n^{2-o(1)}$. For example at the triple B1 scales the digit estimate allows $r=o(\sqrt{\log n})$ with $W$ a sufficiently small constant fraction of $Q$ and a starting modulus away from the right boundary. To interpret these supports as actual lifted progressions take a common trim covering the whole window. Separation is not asserted. Unlike the prime argument, this implication also applies when there is no information about any other starting modulus. The factor $\alpha$ prevents extending this calculation to the full BF list.

[Finite check](../erdos142-binary-join/diagonal_shift.py) · [Output](../erdos142-binary-join/diagonal_shift.log) verifies 72 coincidence identities and checks disjointness and defects of 3,258 transferred triples. It uses step two instead of six and tests the translation argument, not the asymptotic thresholds.

### A cubic bound in every window around a triple matching

For a common source $A\subset[0,n)$ suppose just **one** odd absolute defect $h$ has $b$ disjoint three-site witnesses $|x+z-2y|=h$. Take an integer $1\le w\le n$ with $bw\ge48n$, and set
$$
 d=\lfloor bw/(24n)\rfloor,\qquad
 I=\{t>0:t\text{ odd},\ |t-h|\le8(w-1)\}.
$$
At each $t\in I$ forbid arbitrary sites $C_t$. Write $N_t$ for the number of distinct three-site supports of defect $t$ avoiding these sites. Then
$$
 \boxed{\displaystyle
 \sum_{t\in I} N_t \ \ge\ \frac{3bd^2}{4}-2d\sum_{t\in I}|C_t|.}
$$
In particular an aggregate budget $bd/8$ still leaves at least $bd^2/2\gg b^3w^2/n^2$ supports. For $J\asymp w$ the two-exchange estimate on a list gives order $w^2 b^4/n^3$ instead. The gain here requires counting the entire window, including output heights outside any sparse list.

**Proof.** Fix the ordered slots of each input triple. In each slot separately, partition sites by parity and intervals of length $2w$. Within each class make disjoint packets of exactly $d$ sites and set aside the remainder. Across three slots there are at most $6\lceil n/(2w)\rceil\le 6n/w$ classes (for $w\le n$). Thus fewer than or equal to $6nd/w\le b/4$ input rows touch a remainder.

For every other input row generate the Cartesian product of its three packets, retaining multiplicities. Each slot moves by at most $2(w-1)$ and preserves parity. Thus every output has odd absolute defect in $I$. The three slot pools are disjoint, so each unordered output determines its ordering and has distinct sites. Any output occurs at most $d$ times since its first packet occurs in at most $d$ input rows. Initially there are at least $3bd^3/4$ outputs with multiplicity.

A fixed site belongs to one packet in one slot and hence occurs in at most $d$ generating rows. For a fixed target height each such row offers at most $d$ choices in a second slot and at most two completions in the last slot. Thus one height-specific deletion destroys at most $2d^2$ outputs with multiplicity. Subtract and divide by $d$ to prove the claim.

**Consequence for B1.** On the common trimmed source the lists of DV give $b=\lfloor\delta g/4\rfloor$ at each good input height. Use windows staying within the clipping range of that trim. The estimate allows a different mask of size $\lfloor b^2/(4000n)\rfloor$ at every output height since $|I|\le8w$ and $d\ge bw/(48n)$. Hence some output height has $\gg b^3w/n^2$ surviving supports. Taking $w=n^{1-o(1)}$ gives the quadratic exponent locally. Alternatively a single common mask of size at most $b/2$ can be removed before starting, replacing $b$ by the number of remaining input rows and checking the window-size condition anew.

**Keeping a prescribed index.** For odd $l$ and input $h=lq$, instead group each slot by residue modulo $2l$ in intervals of length $2lw$. If $lw\le n$, there are at most $6l\lceil n/(2lw)\rceil\le6n/w$ classes. Each displacement is divisible by $2l$ and at most $2l(w-1)$ in magnitude. The same proof gives the identical estimate for $\sum_{t\in I(q)}N_{lt}$ with masks $C_{lt}$, where $I(q)$ is the odd window centered on $q$. Thus one can remain at a fixed BF index while varying the modulus. This does not synchronize the different indices at a single modulus.

The conclusion concerns actual odd defects before modulus-dependent separation. Output heights need not be multiples of the input modulus. Neither the adaptive budget nor the direction of the bound proves (259).

[Check](../erdos142-binary-join/window_count.py) · [Output](../erdos142-binary-join/window_count.log) tests packet multiplicities, height ranges and site loads on 342,812 generated outputs from 60 systems. It uses larger test packet sizes to exercise collisions, independently of the remainder estimate.

### Prime moduli give a larger simultaneous budget for the two-exchange proof

**Comparison with earlier work in this notebook.** “Nearly quadratic counts survive adaptive payments” already proved the exponent $2-o(1)$ by iteration, and “Only a linear conflict cost for adaptive site payments” already established the reweighting method. The two-exchange proof gives a finite polynomial bound without iteration. The point here is its explicit budget for one common mask (including the empty mask), not a new exponent.

Use the triple B1 setting below and the same trimmed source. Fix a single set of at most $s$ forbidden sites before choosing the modulus, common to all indices. Put
$$
 J_*=\lceil Q/(\log Q)^2\rceil,\quad
 H_*=\lfloor J_*b^2/(100n^2)\rfloor,\quad
 B_*=\lfloor J_*b^4/(2000n^3)\rfloor,\quad
 D=r_3(\lceil n/Q\rceil).
$$
For all but $o(Q/\log Q)$ primes in $[Q,2Q)$ there is a single BF representative selection such that, at every listed height, even after $mg$ arbitrary global pairs and any further local sites $E$ with
$$
 \sum_{x\in E} d_x\le H_*/100,
$$
at least $B_*/(3D^3)$ supports survive. Here $d_x$ is the size of the source class modulo the prime before selection. In particular $\lfloor H_*/(100D)\rfloor$ arbitrary further sites are permitted.

**Distinct bad heights.** There are $\asymp Q/\log Q$ candidate primes by the prime number theorem. The bound (265) and the triple density estimate used in (267) show that only $o(Q/\log Q)$ have more than $g/L^2$ conflict sites, since the exceptional fraction among all moduli beats every inverse logarithm. For the remaining primes the disjoint lists exist after the fixed mask and any further $H_*$ sites by BF.4, as $H_*=o(\delta g)$. If $J_*$ primes each fail the preselection test at some index, choose one offending height and one additional mask per prime leaving at most $2B_*$ supports. The heights $tq$ are distinct since $t<2m<Q$ and $q$ is prime. Apply the adaptive finite lemma below to these lists together. The directed mask differences are at most $H_*$ and
$$
 2B_*+n<J_*b^4/(384n^3),
$$
a contradiction. Thus the test holds at all indices with no union loss in $m$. The common-mask hypothesis matters for this argument.

**Class loads.** Since $R<q$, conflicts are exactly equality of residues. Each class has size at most $D$ by rescaling the free source. Discard supports using any class twice, at most $6gD=o(B_*)$ per height by the pair bound. As in the greedy proof below choose $B_*$ compatible supports per height with degree at most $K=\lceil6B_*/H_*\rceil$. Choose one uniform representative independently per class, the same choices at every height. This deletes at most $g/L^2$ sites.

For completeness give every surviving chosen support weight equal to the product of its three class sizes. Total expected weight at each height is $B_*$. For a site $x$ ignore its own indicator and factor in its incident weights. The resulting sum has mean at most $K$. Changing one class choice alters at most $6D$ incident terms by at most $D^2$ each. The sum of these change bounds over classes is at most $2KD^2$ by counting terms. Thus the sum of squared bounds is at most $12KD^5$. For total weight the corresponding maximum change bound is $KD^4$ and their sum is at most $3B_*D^3$. The bounded-difference argument in “Only a linear conflict cost” therefore gives failure probabilities at most
$$
 \exp(-K/(24D^5)),\qquad \exp(-B_*/(96KD^7))
$$
for exceeding $2K$ in the first test or falling below $3B_*/4$ in the second. Both exponents in magnitude are $n^{1-o(1)}$ since $K,H_*=n^{1-o(1)}$ and $D=n^{o(1)}$. A union bound supplies one selection for all sites and heights.

Local payments remove weight at most $2KH_*/100\le0.14B_*$ eventually. Global pairs remove at most $6mgD^3=o(B_*)$. Each support weighs at most $D^3$, proving the assertion.

**Scale.** Before the class factor this gains $J_*/J_0\sim m^2/(\log Q)^2$ over the all-modulus two-exchange choice. The conclusion concerns almost all primes, not almost all integers. Even the unweighted $H_*/s$ tends to zero. This does not give the upper bound (259).

### Two exchanges with adaptive forbidden sites

The quadratic exponent below survives a larger adaptive deletion budget than direct degree counting gives. The following finite version also allows a large shared forbidden set.

At each of $J$ positive distinct heights let the list of $b$ site-disjoint triples avoid a set $C_h$ in a common source $A\subset[0,n)$. Write $N_h$ for the number of distinct three-site supports of absolute defect $h$ avoiding $C_h$. Put $H=\max_{p,h}|C_h\setminus C_p|$. Then
$$
 H\le Jb^2/(100n^2)\quad\Longrightarrow\quad
 \sum_h(N_h+n)\ge J^2b^4/(384n^3).
$$
Here $J<2n$ for nonempty lists.

Use the reference list $p$ and pair records of the next proof. Discard a record $(X,z)$ with attached $y,h$ if $y\in C_h$ or $X\in C_p$. For each $h$ the first exclusion costs at most $2|C_h\setminus C_p|$ records since $y$ fixes the reference entry and there are at most two values $X=2y-z\pm h$. The second costs at most $2|C_p\setminus C_h|$ since $X$ fixes its entry at $h$ and each value $a=2y-z$ occurs at most twice in the reference list (its first endpoint must be $a\pm p$). Thus the remaining pair set $P$ has size at least $Jb^2/(3n)-4JH\ge Jb^2/(4n)$.

Now every replacement endpoint pair belongs to $(A\setminus C_p)^2$. At a fixed sum the ordered pairs are a matching between two copies of the sites. So for each record at most $2H$ replacement pairs meet $C_h$. This costs only $2H$ per record even when the full source degree is large. The surviving distinct outputs number at least
$$
 |P|\left(|P|/(2n)-2H\right)\ge |P|^2/(4n).
$$
Comparing with $6\sum_h(N_h+n)$ proves the bound.

**After common separation.** In the setting of DV.2 take $b=\lfloor\delta g/4\rfloor$ and put
$$
 J_0=\lceil Q/m^2\rceil,\qquad H_0=\lfloor J_0 b^2/(100 n^2)\rfloor,\qquad
 B=\lfloor J_0 b^4/(2000 n^3)\rfloor.
$$
Both $H_0=n^{1-o(1)}$ and $B=n^{2-o(1)}$. Fix an index and one common forbidden set of size at most $s$. Fewer than $J_0$ good moduli admit an additional mask of size at most $H_0$ leaving at most $2B$ supports before separation. Otherwise take one such mask per modulus on $J_0$ moduli. The B1 cover argument supplies the lists even after these deletions since $H_0=o(\delta g)$. Apply the finite result to the unions with the common set. This contradicts $2B+n<J_0 b^4/(384n^3)$. A union bound over all $m$ indices costs $o(Q)$ moduli. The common set may be prescribed separately per index.

Excluding conflicting supports costs $O(gD_0)=o(B)$ as below. At each index choose $B$ compatible supports with maximum site degree at most $K=\lceil 6B/H_0\rceil$. Greedily add supports respecting the bound. If stuck earlier, removing the at most $3B/K$ saturated sites leaves fewer than $B$ supports, a contradiction. The common random priority deletion below retains at least $\eta B/2$ selected supports per index with positive probability simultaneously, where $\eta=[3(1+D_0)]^{-3}$. Indeed the variance per index is at most $3B(1+D_0)^2 K$ by counting supports meeting the distance-two neighborhoods. Chebyshev gives failure probability $O((1+D_0)^2K/(\eta^2 B))=n^{-1+o(1)}$ per index.

After this choice one may pay any $mg$ global pairs and any $\lfloor\eta H_0/100\rfloor$ further local sites per height. Each height retains at least $\eta B/4$ selected supports since the two charges remove at most $3mg+7\eta B/100$. This combines the quadratic support exponent with degree control. Relative to direct counting at the same $B$, the adaptive budget gains a factor of order $gH_0/B\asymp ng/b^2$. The earlier DW argument permits a larger adaptive budget with a weaker support exponent. Neither reaches $s$.

[Finite check](../erdos142-binary-join/adaptive_exchange.py) · [Output](../erdos142-binary-join/adaptive_exchange.log) checks both exclusion bounds and output injectivity on 7,791 reference lists, including 10,860 first-stage and 4,900 second-stage exclusions. These tests exercise the finite charges without imposing the asymptotic size restrictions.

### Two exchanges force a quadratic exponent for triples

This supersedes the near-equality question immediately below. The $3/2$ exponent in DV for a fixed common mask can be raised to $2$, up to subpower factors, when almost the full range of moduli is used. This is a lower bound conditional on the B1 gap.

**Finite lemma.** Let $A\subset[0,n)$ be arbitrary. At each of $J\ge1$ distinct positive heights $h$ let there be a list of $b$ site-disjoint triples with $|x+z-2y|=h$. Let $N_h$ count all distinct unordered three-site supports realizing this absolute defect in $A$. Then
$$
 \boxed{\displaystyle \sum_h(N_h+n)\ \ge\ \frac{J^2b^4}{108n^3}.}
$$
No freeness or modular assumptions are needed. One fixed forbidden set may be subtracted from $A$ before applying the lemma.

Orient every list entry once. Group the $Jb$ entries by $a=2y-z$, which takes at most $3n$ values. Cauchy–Schwarz gives at least $(Jb)^2/(3n)$ ordered coincidences, including self-pairs. Fix a reference list $p$ supplying at least $Jb^2/(3n)$ first entries counted with these multiplicities.

For a reference entry $(x,y,z)$ and any coincident entry $(X,Y,Z)$ at height $h$, record the ordered pair $(X,z)$ and attach $y,h$. The records have **distinct pairs**. Indeed $z$ identifies the reference entry and $h=|X-(2y-z)|$ identifies the second list. In it $X$ identifies the second entry. Write $P$ for the resulting pair set.

For each record replace its pair by any $(u,v)\in P$ with $u+v=X+z$. The ordered output $(u,y,v)$ has absolute defect $h$. All outputs are distinct over the entire experiment. Indeed $y$ recovers the reference entry, hence $z$, and $X=u+v-z$ recovers the record. Thus the output count is the sum of squared sum-multiplicities of $P$, at least
$$
 |P|^2/(2n)\ \ge\ J^2 b^4/(18n^3).
$$
At each height there are at most $6N_h$ outputs on distinct sites and at most $6n$ others by the three possible repeated pairs and two signs. This proves the lemma.

**Applying it before and after separation.** Use DV.2 for triples with a fixed common trimmed source, $b=\lfloor\delta g/4\rfloor$, $m=n^{o(1)}$ tending to infinity and $Q=n^{1-o(1)}$. At each good modulus the B1 lists exist in the common source even if chosen after different preliminary deletions. Fix an odd index $t<2m$ and apply the lemma at $h=tq$ on just the moduli with $N_{tq}\le B$, where
$$
 B=\frac{Qb^4}{1000m^2n^3}=n^{2-o(1)} .
$$
Their number is at most $108n^3(B+n)/b^4=O(Q/m^2)$. Taking the union over indices loses $o(Q)$ moduli. Thus the near-equality hypothesis below is impossible for $J=n^{1-o(1)}$ even at a single fixed index.

For clarity, the same conclusion on support exponents survives **one common choice of representatives per modulus**. Use the good moduli of DV.2, losing only $o(Q)$, with at most $g/L^2$ nonisolated conflict sites and maximum conflict degree $D_0\le R(R+1)n/Q=n^{o(1)}$. A fixed pair has at most six completions at one height, so excluding supports containing a conflict costs $O(gD_0)=o(B)$. Give sites independent uniform priorities and keep those earlier than every neighbor. Each of the $W\ge B/2$ remaining supports survives with probability at least $\eta=[3(1+D_0)]^{-3}$ by placing its sites first in their combined closed neighborhood. Its indicator can interact only with supports containing a site at distance at most two from one of its three sites. There are at most $18g(1+D_0)^2$ such supports since fixing one site leaves at most $6g$ choices. Hence variance is at most $18Wg(1+D_0)^2$. Chebyshev and a union bound over $m$ heights give failure probability $n^{-1+o(1)}$ for keeping at least $\eta B/4$ at every height. Only nonisolated sites can be deleted. Clipping was handled by the common trim.

Even after adaptive payment of $mg$ global pairs and $\lfloor\eta B/(100g)\rfloor$ local sites per height, at least $\eta B/8$ supports remain per height for large $n$, by the same incidence bounds. This does not reach the B1 demand $s$ in general. The result strengthens support counts and does not give the upper bound (259).

[Finite check](../erdos142-binary-join/double_exchange.py) · [Output](../erdos142-binary-join/double_exchange.log) verifies both injections, the two moment bounds and support membership in 322 systems with 210 nonidentity second substitutions.

### What near equality in the triple count across moduli would require

Use one fixed trimmed triple-free source $A\subset[0,n)$, a fixed positive index $t$, and $J$ distinct positive moduli. At each modulus $q$ suppose there are $b$ disjoint triples with $x-2y+z=\pm tq$. Count all distinct three-site supports of this absolute defect in $A$ before modulus-dependent separation, and suppose the count is at most $N_0$ at each modulus. The disjoint lists may depend on the modulus. Under the triple B1 gap the lists of DV permit $b=n^{1-o(1)}$.

Here is an inverse conclusion when $J=n^{1-o(1)}$ and $N_0\le n^{3/2+\epsilon}$, for fixed $0\le\epsilon<1/12$. For at least $n^{1-o(1)}$ different first endpoints $x$, there are partner sets $Y_x,Z_x\subset A$ of sizes at most $n^{1/2+2\epsilon+o(1)}$ such that

* at least $n^{1-o(1)}$ distinct values in $Z_x-2Y_x$ occur on the retained lists at this $x$,
* every one of these values has at most $n^{1/2+\epsilon+o(1)}$ representations in **all** of $A\times A$, and
* the sets can be chosen so each $y\in Y_x$ and each $z\in Z_x$ occurs with $x$ on at least $n^{1/2-\epsilon-o(1)}$ different lists.

In particular, at exponent equality each such box uses a fraction $n^{-o(1)}$ of its possible pairs to realize distinct values. This is a statement about the original source, not separate partner sets chosen afresh at each modulus.

**Finite proof.** Orient each listed triple once and give the slots coefficients $1,-2,1$. For each of the three slot pairs call its value the sum with these coefficients. Count representations by ordered pairs from $A^2$, including repetitions. Put
$$
 M=100(6N_0+3n)/b,\qquad T=Jb/(1000 nM).
$$
At one modulus, fixing the complementary slot of any listed triple and substituting any representation of its pair value gives another ordered solution of the same signed equation. For that slot and sign, outputs from different entries are disjoint by the matching property. At most $6N_0$ outputs have distinct sites and at most $3n$ have a repeated site, by choosing the repeated position pair and its value. Summing over signs and slot choices discards at most $6(6N_0+3n)/M$ entries per modulus if all three values must have multiplicity at most $M$.

For each slot pair there are at most $4nM$ possible ordered site pairs left since its value ranges over fewer than $4n$ integers. Remove every entry using a slot pair occurring fewer than $T$ times in the current lists, repeating until stable. Each ordered pair in its slots is charged at most once, losing at most $12nMT$ entries overall. At least $0.92Jb$ entries remain. Each surviving pair occurs at distinct moduli by disjointness.

At least $0.42b$ first endpoints occur at least $Jb/(2n)$ times, since each occurs at most $J$ times. For each such $x$ take its remaining partners in slots two and three. Both sizes are at most $J/T=1000nM/b$. Moreover $z-2y=\pm tq-x$ distinguishes the entries there since the moduli are positive and distinct. This proves all claims by substitution.

**A further exclusion test.** For any fixed $x$ among these endpoints, put $D_x$ equal to the realized values. The sets $D_x$ lie in the same rare-value set. If some subfamily of $r$ such endpoints has disjoint ordered partner rectangles $Y_x\times Z_x$, then
$$
 rJb/(2n)\le 4nM .
$$
Indeed each realized pair belongs to the global list of at most $4nM$ rare pairs. Hence a maximal disjoint family has size at most $8n^2M/(Jb)$. Every other rectangle intersects a representative in both coordinates. The proof does not exclude such overlapping rectangles. Nor does it bound the number of supports from above when the count is far larger than $n^{3/2}$. The argument therefore narrows the near-equality case of DV, without proving (259).

### One fixed triple-free source across consecutive odd moduli

Fix $\gamma>1$, let $Q$ tend to infinity through odd integers, $L=\log\log Q$, $m=\lceil\exp(L^\gamma)\rceil$, $n=\lceil4QmL^2\rceil$. Let $J=Q^{o(1)}$ be any positive integer sequence and take $R=\lceil\exp(L^2)\rceil$. There exists **one** triple-free source of size $G=n^{1-o(1)}$ in $[0,n)$ such that for every
$$
 q_j=Q+2j,\quad 0\le j<J,\qquad h=q_j(2t+1),\quad 0\le t<m,
$$
it satisfies BF.1 separation through $R$ and admits $(1/3-o(1))G$ disjoint mixed triples per height, with no pair repeated **even across moduli**. Thus all projected flows are full up to this demand on the entire union. The heights are distinct because $2J(2m-1)<Q$ eventually. Consecutive moduli already have gcd one.

**Construction.** Put $B=\lceil\sqrt{mL}\rceil$, $C=\lceil\sqrt{2JmL}\rceil$. Use indices $z=(i,x,y)$ with $i\in\{0,1,2\}$, $x\in[0,B)^4$, $y\in[0,C)^4$ integral. Write $K=3B^4C^4$, $U=10C^2$, $w=\lfloor Q/(UK^5R^4)\rfloor$, and let $T$ be a triple-free maximum in $[0,w)$. For an integer vector $c$ of length nine with entries in $[0,Q)$ use sites
$$
 A(z,u)=c\cdot z+Q(\|x\|^2+{\bf1}_{i=2})+\|y\|^2+Uu,\qquad u\in T.
$$
Choose the entries of $c$ uniformly and independently in $[0,M)$ with $M=\lfloor Q/(10C)\rfloor$. The linear term is $O(Q)$ and all sites are $o(n)$ since $QB^2=O(QmL)$ and $C^2=Q^{o(1)}$. Both physical rows fit.

**Separation and freeness.** For $z\ne z'$ exclude choices where $A(z,0)-A(z',0)$ lies within $Uw$ of a multiple of $q_j/\gcd(q_j,b)$ for any $1\le b\le R$. Conditional on all but one coefficient with nonzero multiplier, the varying difference ranges over an interval of length $O(Q)$ with distinct integer values. Hence the probability is $O(RUw/M)$ per test. For every ordered index triple with nonzero vector second difference exclude choices with absolute site defect at $u=0$ at most $2Uw$. The same reasoning costs $O(Uw/M)$ per triple. The union costs
$$
 O((K^2JR^2+K^3)Uw/M)=o(1)
$$
since $J,C\le K$ and $Uw/M\ll C/(K^5R^4)$. Fix surviving coefficients. Within one index, nonzero site differences have magnitude below $Uw<Q/R$, giving the remaining separation and injectivity.

Any ordinary midpoint must now have index second difference zero. Write $v,p$ for its vector steps in $x,y$. Its defect before the $Uu$ terms is
$$
 Q(2\|v\|^2+{\bf1}_{\rm nonconstant\ tags})+2\|p\|^2 .
$$
The $Q$ term must vanish since $2Uw<Q$. The remaining term is below $U$, so it too must vanish by divisibility. The indices coincide, and freeness of $T$ finishes the proof.

**Simultaneous packing.** By the four-square theorem choose nonnegative integral vectors with $\|v\|^2=t$ and $\|p\|^2=j(2t+1)$. From a common $u$ and center $x,y$ use tags $0,1,2$ and coordinate pairs $(x-v,y-p),(x,y),(x+v,y+p)$. Their defect is $Q(2t+1)+2j(2t+1)=h$. Thus the two doubled endpoints and the shifted doubled center form a progression. Restrict coordinates to margins $\lceil\sqrt m\rceil$ and $\lceil\sqrt{2Jm}\rceil$ respectively. The available proportion is $1-O(L^{-1/2})$. For fixed height these words are disjoint. Any pair determines the coordinate steps by dividing differences by tag differences, hence determines $t,j$. This proves the claim since $G=K r_3(w)$ and $w=Q^{1-o(1)}$.

One can also arrange unboundedly many **prime** moduli. For example choose $J=\lceil\exp(\sqrt{\log Q})\rceil$. By the prime number theorem, partitioning $[X,2X]$ into blocks of $\lfloor\exp(\sqrt{\log X})/2\rfloor$ successive odd numbers gives some block with $\gg\exp(\sqrt{\log X})/\log X$ primes. Use its first odd number as $Q$.

**Limitation.** With $b=\lfloor n/(2w)\rfloor$ we have $b\ge K^5$ eventually, so $G/r_3(n)\le K/r_3(b)\le K^{-4+o(1)}$ by the separated product and digit bound. The moduli also occupy a vanishing fraction of the BF range. The construction excludes arguments based only on freeness, size exponent and simultaneous separation on a prescribed short block. It gives no such result for a rank optimizer or a positive proportion of moduli.

[Reduced-dimensional check](../erdos142-binary-join/many_moduli.py) · [Output](../erdos142-binary-join/many_moduli.log) uses one and three coordinates for the two squared norms. It tests the identities on two coprime moduli and four heights, independently of the asymptotic box choices.

### Dispersion and full saturation can hold simultaneously for triples

The rank test below, even for arbitrary residue sets and all multipliers at one modulus, admits a constant-factor analogue on a source with full flow. In particular its **vanishing-fraction conclusions** do not distinguish genuine maxima from this example.

Use the quadratic construction's parameters $L_0,\gamma,m,n$ below, taking $q$ prime and tending to infinity. Put
$$
 B=\lceil\sqrt{mL_0}\rceil,\quad P=(2B)^4,\quad D=8P,\quad
 w=\lfloor q/(4D)\rfloor .
$$
Take a maximum triple-free $T\subset[0,w)$. For $u\in T$, $i=0,1,2$ and $x\in[0,B)^4$ integral, append the four digits of $x$ in radix $2B$ to $8u+i$ to obtain $r$. Use the sites
$$
 r+q(\|x\|_2^2+{\bf1}_{i=2}).
$$
All residues are distinct and below $q/4$. Primality gives BF.1 separation for every $R<q$. The sites are $O(qmL_0)=o(n)$, so clipping costs nothing.

An ordinary midpoint equation gives an exact midpoint on residues. Reading digits backwards gives midpoint equations on each coordinate and on the tag, then on $u$. The leading values $u$ must therefore coincide. The norm defect is twice the squared length of the coordinate step and the indicator defect is one on nonconstant tag progressions and zero otherwise. This proves freeness.

For $0\le t<m$ choose $v_t$ with four nonnegative integer coordinates and squared norm $t$ by Lagrange's four-square theorem. With $b=\lceil\sqrt m\rceil$ and $x\in[b,B-b)^4$, take tags $0,1,2$ and vectors $x-v_t,x,x+v_t$ at common $u$. The source defect is $q(2t+1)$, giving a physical triple by shifting the doubled middle site. At each height these triples are disjoint and any two sites recover $v_t$ by their tag and vector differences. Thus with $G=3B^4|T|$ there are $(1-o(1))G/3$ words per height with no repeated pair anywhere.

**Uniform dispersion proof.** Let $X$ consist of sites whose residues after multiplication by any fixed unit $a$ belong to any set $S$ modulo $q$. Let $\Lambda$ satisfy the label test below for $E=S+S-2\cdot S$. Then
$$
 |X|\,|\Lambda|\le 10D|T|\le 427G .
$$
Translate the **residue representatives** of $X$ by the representatives of $-a^{-1}l$ in $[0,q)$ for $l\in\Lambda$. The label test makes the translates disjoint and forces every integer midpoint in their union to have a common label. Remove that common translation. The digit argument forces a common $u$, so the three original representatives lie in a single block $[Du,D(u+1))$. Consequently the translated union restricted to any one class modulo $D$ is triple-free, since distinct members of the class are at least $D$ apart. Each class lies in fewer than or equal to $\lceil 2q/D\rceil\le10w$ successive positions for large $q$. Subdivide into ten intervals of length at most $w$ to obtain the bound.

Thus the same greedy and interval labels as below give fractions $O(\sqrt{|E|/q})$ and $O(1/r_3(\lfloor q/(8|S|)\rfloor))$ respectively in their stated ranges. In particular even after discarding the allowed collections of bands independently at each height the disjoint counts remain $(1-o(1))G/3$. The constant 427 does not give the sharp rank-test constant.

**Remaining distinction.** Here $G=n^{1-o(1)}$ but $G/r_3(n)\le m^{-1+o(1)}$. Indeed $n/w=\Theta(m^3 L_0^4)$ and the separated product gives $r_3(n)\ge |T|r_3(\lfloor n/(2w)\rfloor)$, while $B^4=m^{2+o(1)}$. The digit bound proves both size statements. The modulus was chosen before the source. Neither sharp rank nor a simultaneous test over many moduli has been reproduced.

[Finite check](../erdos142-binary-join/dispersed.py) · [Output](../erdos142-binary-join/dispersed.log) checks a small radix example with 972 sites, five heights and 2,421 nonempty band tests of the residue-class argument. The finite example tests the identities independently of the asymptotic choice of parameters.

### Rank excludes concentrated parts of the quadratic obstruction

Let $A\subset[0,n)$ be $k$-free, $g=r_k(n)$, $q\le n$, and $\phi(x)=ax\bmod q$ for any unit $a$. Let $B$ be a nonempty set of residues and $X=A\cap\phi^{-1}(B)$. Put $E=B+B-2\cdot B$, where $2\cdot B$ denotes dilation. If $\Lambda$ is a set of residues such that
$$
 l_1+l_3-2l_2\in E,\quad l_i\in\Lambda
 \quad\Longrightarrow\quad l_1=l_2=l_3,
$$
then
$$
 |X|\,|\Lambda|\le r_k(n+q-1)\le g+r_k(q).
$$
Indeed translate $X$ by the unique representative of $-a^{-1}l$ in $[0,q)$ for each label $l$. The translates are disjoint since $B-B\subset E$ and the label test allows two equal inputs. In a progression the label defect equals the residue defect of the untranslated sites, hence belongs to $E$. Every consecutive triple then forces equal labels, leaving a forbidden progression in one translate. Subdivision proves the bound on the right.

For arbitrary $B$, greedily build labels with the test. With $t$ old labels, a violation using the new label once or twice forbids at most $12(t+1)^2|E|$ possibilities, since there are six nonempty proper slot choices, and the new coefficient is $\pm1$ or $\pm2$ with at most two preimages. This includes old labels. Thus $|X|\ll g\sqrt{|E|/q}$.

For an interval of $w$ consecutive residues, including wraparound, take $b=\lfloor q/(8w)\rfloor\ge1$. Use labels $3wT$ for a maximum triple-free $T\subset[0,b)$. Their integer defects have magnitude below $6wb\le3q/4$ and nonzero ones have magnitude at least $3w$. Since $E$ has representatives of magnitude at most $2(w-1)$, the test holds. Consequently
$$
 |X|\le 2g/r_3(b).
$$
This also covers progressions of unit step after changing the multiplier. Neither bound requires injectivity on $A$.

**Simultaneous consequence at the original demand.** At a BF modulus put $L=\log\log n$, $R=\lceil\exp(L^2)\rceil$, $w=\lceil q/R\rceil$. At each height separately take any collection of at most $R^{1-\epsilon}$ such intervals for fixed $0<\epsilon<1$, allowing different unit multipliers even within one collection. Delete all source sites they capture. The total loss per height is at most
$$
 2g R^{1-\epsilon}/r_3(\lfloor q/(8w)\rfloor)
 \le g R^{-\epsilon+o(1)}=o(g/L).
$$
Here $q/R\to\infty$ and the digit bound applies. Alternatively a single arbitrary $B$ with $|E|=o(q/L^2)$ costs $o(g/L)$ by the greedy estimate. Removing $u_h$ sites reduces the local cover number by at most $u_h$. Thus under B1 the BF.4 lower bound remains $(1-o(1))\delta g$ at every height, and the combined cost is still exactly $ms$ by (268). This holds even for collections chosen after seeing all the words. In particular any packing of $s$ site-disjoint words per height has only $o(s)$ words touching the indicated regions at each height.

The quadratic source below lies entirely in one such narrow band (allow translation and replace $L$ by $L_0$ there). Its mechanism cannot supply even a fixed fraction of the demanded words through a subpower number of such bands in a genuine maximum. The estimate does not preclude configurations spread over many bands, or control their joint cover cost from above.

### Full projected flow at every BF height on one large triple-free source

For triples there are sources of size $G=n^{1-o(1)}$ satisfying BF separation at a chosen modulus, with **$(1/3-o(1))G$ disjoint words per height simultaneously, no source pair used twice anywhere**. Thus every projection below has full flow through that demand. This does not assert maximality or saturation at most moduli.

Take a large odd $q$, $L_0=\log\log q$, fixed $\gamma>1$, $m=\lceil\exp(L_0^\gamma)\rceil$, $n=\lceil4qmL_0^2\rceil$. Use heights $q(2t+1)$ for $0\le t<m$. These have the BF.3 order with $\zeta=1$ and are $o(n/\log\log n)$. Put $d=\lceil\log_2 m\rceil$, $C=\lceil\sqrt{L_0}\rceil$, $B_j=C(d-j)^2$ for $0\le j<d$, $P=\prod_j(2B_j)$, $R=\lceil\exp(L_0^2)\rceil$ and $w=\lfloor q/(12RP)\rfloor$. Since $\log(RP)=o(\log q)$ we have $w=q^{1-o(1)}$. Take a genuine triple-free maximum $T$ in $[0,w)$.

For $u\in T$, $i=0,1,2$ and $0\le x_j<B_j$, start with $5u+i$ and append digits $x_j$ by multiplying by $2B_j$ then adding $x_j$ in increasing index order. Write $r(u,i,x)$ for the result. Use sites
$$
 a(u,i,x)=r(u,i,x)+q\left(\sum_{j=0}^{d-1}2^j x_j^2+{\bf1}_{i=2}\right).
$$
Translate by one if indexing from one. The residues before translation are distinct and below $5wP<q/(2R)$, giving BF.1 separation through $R$. The lift coefficient is at most $1+2^d C^2\sum_{\ell\ge1}\ell^4/2^\ell=O(mL_0)$. Thus the sites and both physical rows fit without clipping eventually. The size is $G=3r_3(w)\prod B_j=n^{1-o(1)}$ by the digit lower bound.

An ordinary midpoint equation forces an exact residue midpoint by the narrow range. Reading digits backwards gives a midpoint equation in each coordinate since each absolute digit defect is smaller than its radix. At the leading coordinate the tag defect has magnitude at most four, so divisibility by five forces zero, and the $u$ values coincide by freeness. On a tag progression the indicator of tag two has second difference zero for constant tags and one otherwise. The quadratic part contributes twice the weighted sum of squared coordinate steps. Hence zero defect forces all three sites identical.

For each $t$ let $v$ be its binary vector, low bit first. For every $u$ and every $x$ with $1\le x_j<B_j-1$ take the sites with tags $0,1,2$ and vectors $x-v,x,x+v$. Their residue defect is zero and their source defect is $q(2t+1)=h$. Doubling the outer sites and doubling the middle site then adding $h$ gives a physical triple in one order or its reverse. At fixed $t$ the words are disjoint by the tags and translation. Any two sites recover the vector step by dividing the coordinate difference by the tag difference, so no pair repeats across heights. The count at each height is
$$
 r_3(w)\prod_j(B_j-2)=\frac G3\left(1-O(1/C)\right)
$$
by $\sum_j2/B_j=O(1/C)$. Arbitrary common deletions of $o(G)$ and further local deletions of $o(G)$ per height preserve the asymptotic count. Each paid local vertex or global pair hits at most one packed word, proving full cost for every cap up to the surviving minimum.

**Size limitation.** In fact $G=o(r_3(n))$. Separated products give $r_3(n)\ge r_3(w)r_3(b)$ for $b=\lfloor n/(2w)\rfloor$. The sphere bound gives $r_3(b)\ge b\exp(-O(\sqrt{\log b}))$. Here $b\gg mRP$ and $\sqrt{\log b}=o(\log(mR))$, so $r_3(b)/P\to\infty$. Thus separation, freeness and the exponent of the size alone cannot force a strict saving.

[Finite check](../erdos142-binary-join/quadratic_grid.py) · [Output](../erdos142-binary-join/quadratic_grid.log) tests two small boxes with one leading value zero, checking freeness, physical triples, disjointness and all pair collisions.

### A single flow for all three payments in (259)

Use BF.4, with $m$ heights and integer cap $s$. For every labelled support $(h,F)$ choose an ordered pair of distinct sites $x,y\in F$. Draw one arc from local node $(h,x)$ to global node $\{x,y\}$. Write $\pi$ for all these choices. Complete the network with source-to-height arcs of capacity $s$, height-to-own-local arcs of capacity one, and global-to-sink arcs of capacity one. The chosen arcs and reverse local-to-own-height arcs have capacity $ms+1$. Keep all possible nodes even when unused. Then
$$
 U_s=\min_\pi \operatorname{maxflow}(\pi).
$$
For fixed $\pi$ the flow is the maximum number of selected rows with distinct marked local nodes, distinct marked unordered pairs and at most $s$ rows per height. Indeed integral paths can be taken simple, so cannot return to the same height. Parallel choices require only one representative.

A minimum cut pays sink-side heights, sink-side locals at source-side heights, and source-side global pairs. Each row is covered because its arc cannot cross forward. Conversely, given an optimal combined cover, mark any pair incident to a paid local site with that site first when available, otherwise mark a paid global pair in either orientation, or choose arbitrarily at a paid height. Place the nodes according to these payments, putting every local of a capped height on the sink side. No large arc crosses forward. This proves equality by integral max-flow min-cut. Unlike a within-height matching, this test lets the cut choose both the global pairs and the capped heights.

**Simultaneous restriction on any successful change of projection.** Fix a starting projection $\pi_0$. If $U_s<ms$, take a successful projection with the fewest changed rows. In its residual network after any maximum flow, for *every* changed row the original local node is reachable from the source and the original global pair can reach the sink. Thus each change has an explicit augmenting path if restored alone.

Indeed if some minimum cut did not cross that original arc forward, restoring the arc and dropping the replacement would preserve a cut of cost below $ms$, contradicting minimality. The smallest source side of a minimum cut consists of source-reachable nodes and the largest is the complement of nodes reaching the sink. Both statements follow by closure under residual arcs. This proves the simultaneous claim. Moreover the successful flow has value exactly $ms-1$ if any changes are needed, because a restored arc can increase the packing by at most one (discard its representative). In particular, if the initial flow is full, the changed rows must meet every full packing of the initial network. Any family of row-disjoint full packings gives a lower bound on the number of changes required.

[Finite check](../erdos142-binary-join/projected_flow.py) · [Output](../erdos142-binary-join/projected_flow.log). On 112 small labelled systems the minimum projected packing agreed with direct cover enumeration. In 80 the projection affected the packing number. The check uses exhaustive capped matching, independent of residual reachability. No projection with the necessary strict deficit has been proved to exist for genuine exceptional optimizers.

### A simultaneous rounding bound for (259) with shared source pairs

In the separated system BF.1–4 take $R\ge4k$, $J\subseteq H_q$, and any deletion probabilities $y_{hx}\in[0,1]$ on the source sites at each active height $h\in J$. Use one ordered witness for each distinct support at that height. Partition these labelled supports into lists, each with a designated source pair common to the list. Singletons are allowed. This is always possible, and the choice may use overlap across heights.

For a word $F$ put $z_F=\sum_{x\in F}y_{hx}$ and use the constant $b_*$ from the correlated proof immediately below. Define
$$
 u_F=1-(1-b_*)\min(1,z_F).
$$
For triples one may instead use the exact expression with $\epsilon=1$,
$$
 u_F=\prod_{x\in F}(1-y_{hx})\left(1-\frac{\prod_{x\in F}y_{hx}}{32}\right).
$$
Use the same choice throughout. For a nonempty sublist $I$ let
$$
 l_I=\prod_{x\in\cup_{F\in I} F}
 \min_{F\in I:\ x\in F}(1-y_{h(F)x})(1-\epsilon y_{h(F)x}),
$$
where the minimum acts on the whole product of two factors, and $\epsilon$ is the perturbation used for $u$. Order each list arbitrarily. For its $j$th word let $I_j$ consist of it and one earlier word chosen to maximize $l_{I_j}$ when $j>1$. Then
$$
 U_s\le (m-|J|)s+\sum_{h\in J,x} y_{hx}
 +\sum_{\rm lists}\left[\sum_{F}u_F-\sum_{j>1} l_{I_j}\right].
$$
In particular a right side below $ms$ suffices in BF.4. The subtraction uses one shared random number per source, even when its deletion probabilities differ across heights.

**Proof.** Draw $a$ uniformly modulo $q$ and $\beta$ uniformly on the circle independently. Use the retention probabilities below with phase $ax/q+\beta$ and one independent uniform threshold per source reused at all heights. The source residues on each word are $x_0+jD\bmod q$. By BF.1 the difference $D$ of the first two distinct sites obeys $bD\ne0\bmod q$ for $1\le b\le4k$. In any term through order three the $\beta$ average forces zero frequency sum. For three slots the remaining slot-weighted sum has magnitude at most $4(k-1)$ since the positive frequencies sum to at most two and likewise for negative magnitudes. The pair case has the same bound. Thus averaging over $a$ forces the exact integer relation used below. Higher terms need only the same absolute bound. Distinct sites have independent thresholds within each word. This proves the claimed marginal survival bounds and the exact triple formula.

Pay for deleted sites locally. Buy the designated pair once for each list with any survivor. The probability of a first survivor at position $j>1$ is at most its marginal survival probability minus the probability it survives together with the chosen earlier word. Conditional on the phases every retention probability is at least $(1-y)(1-\epsilon y)$. The common thresholds therefore give joint survival at least $l_{I_j}$, proving the estimate by expectation.

**An exact alternative for short lists.** For each nonempty sublist $I$ set $p_x=\max_{F\in I:x\in F} y_{h(F)x}$. The conditional retention function $(1-y)(1+\epsilon y f)$ is nonincreasing in $y$ since $|\epsilon f|\le1$. Thus the joint survival probability is exactly
$$
 \frac1q\sum_{a=0}^{q-1}\int_0^1
 \prod_{x\in\cup I}(1-p_x)(1+\epsilon p_x f(ax/q+\beta))\,d\beta.
$$
Inclusion-exclusion gives the exact probability of buying that list's pair. Equivalently expand the product retaining only frequency vectors $n_x\in\{0,\pm1,\pm2\}$ with $\sum n_x=0$ and $\sum x n_x=0\bmod q$, using coefficients $1,\epsilon p_x/4,-\epsilon p_x/4$ for magnitudes $0,1,2$ inside the parentheses. This avoids summing over the large modulus. Lists formed by assigning each support to one of its pairs have bounded size by the ordered-slot argument of CG.1 after merging lists with the same designated pair.

The bound controls the actual combined cost. It still needs a choice of probabilities and lists giving a strict saving at the original demand. In particular uniform probabilities of constant order on all sites would already cost too much.

### A strict gain in the capped packing bound (59) at the same cap

Use the genuine optimizer $B$ selected in N.2 under A1 failure, with price $v$, penalty $d=e_k(B)/v$, exponent parameter $J\to\infty$ and supporting inequality (56). Write $b=(1-1/k)^k$, $q=1/b$, $\kappa=q-1$. There is a constant $\eta_k>0$ such that one can pack its internal progressions with total weight at least
$$
 (\log q+\eta_k)d
$$
under incident weight at most one per site and individual weight at most $\kappa/v$. This improves the asymptotic constant in (59) without raising either cap.

**Correlated rounding.** For any site deletion marginals $y_i\in[0,1]$ draw independent uniform circle phases $\alpha,\beta$. Conditional on them retain sites independently with probabilities
$$
 1-y_i+\epsilon y_i(1-y_i)f(\alpha i+\beta),\qquad
 f(t)=(\cos(2\pi t)-\cos(4\pi t))/2.
$$
These are valid for $0<\epsilon\le1$ and have the required means. On a progression the phases have the form $U+jV$ for independent uniform circle variables $U,V$ since its integer step is nonzero. Single and pair terms in the expanded survival probability vanish after averaging. For three distinct slots the product of the three $f$ values has mean zero unless the slots themselves form an arithmetic progression, in which case the mean is $-1/32$. Indeed the frequencies must sum to zero with zero slot-weighted sum. The only choices in slot order are $\pm(1,-2,1)$ on equally spaced slots, each contributing $-1/64$.

For an edge write $z=\sum y_i$ over its sites. The survival probability is therefore
$$
 S=\prod_i(1-y_i)-\epsilon^3 A(y)+O(2^k\epsilon^4),
\qquad
 A(y)=\frac1{32}\prod_i(1-y_i)\sum_{a+c=2b',\,a<b'<c}y_a y_{b'} y_c ,
$$
where the indices are slots and the error has absolute constant one. In fact the error is at most $2^k\epsilon^4\min(1,z)$ since each higher term contains at least one marginal factor.

There is a fixed $b_*<b$ with $b_*>0$ such that simultaneously for all edges
$$
 S\le b_*+(1-b_*)(1-z)_+ .
$$
To see this, the unperturbed gap $1-(1-b)\min(1,z)-\prod_i(1-y_i)$ is positive for $z>0$ except at $y_i=1/k$ for all slots, by arithmetic-geometric mean and strict convexity of $(1-z/k)^k$ on $[0,1]$, then monotonicity. Dividing by $\min(1,z)$ gives a continuous extension at zero with value $b$. In a closed neighborhood of the exceptional vector in the interior, $A$ has a positive lower bound by the first three slots. Outside its interior the normalized gap has positive minimum by compactness. Choose $\epsilon$ small enough that the fourth-order error costs at most half the cubic gain inside and half the normalized gap outside after normalization. This leaves a uniform positive normalized improvement, proving the claim.

**Keeping the cap.** Set $Q=\kappa/(1-b_*)$, so $1<Q<q$. For the retained set test its expected score at $v/Q$ against (56). With $R=\sum_F(1-\sum_{i\in F}y_i)_+$ over internal edges this gives
$$
 \sum_i y_i+\kappa R/v
 \ge [1-Qb_*+J(1-Q^{-1/J})]d.
$$
The bracket tends to $q-Q+\log Q>\log q$ because $t-\log t$ is strictly increasing above one. Take half this limiting difference for $\eta_k$. The capped packing follows by the same finite linear programming duality as in (59).

This necessary condition concerns ordinary internal edges of the selected optimizer. It supplies no upper bound on combined odd-height covering cost in (259).

### Local energy rules out the constant-fraction extrapolation hypothesis

For fixed $k\ge4$ the finite criterion below holds, but its example with constant $a>0$ is **impossible** along the indicated simultaneous scales. Here is the obstruction and a separate improvement to the parity joining estimate.

For any free subset $F$ of an interval of length $w$, put $R=r_k(w)$ and $\rho=R/w$. Then
$$
 E(F)\ll_k R^3\rho^{1/42}.
$$
Indeed the proof under “Energy saving from the rank itself” below works with $R$ as the ambient rank even if $F$ is smaller. For nonempty $F$ take $K=R^3/E(F)$ and pad both vertex classes to $R$ with isolated vertices. Discarding low multiplicities costs at most $R^3/(2K)$. The selected neighborhood contains only real sites since it is nonempty. All subsequent compression and product estimates use the ambient rank $R$ and length $w$.

Partition into consecutive cells of length $w$. For witnesses with $1\le t\le3w$, write $x=u-t$ in cell $i$. Then $y=2x+t$ and $z=3x+2t$ each have only boundedly many possible cells for this $i$. For fixed cells with occupied sets $X,Y,Z$, the count is at most
$$
 \#\{x+z=2y\}\le |Y|^{1/2}(E(X)E(Z))^{1/4}\ll_k R^2\rho^{1/84}.
$$
Indeed apply Cauchy–Schwarz to the representation counts at the distinct sums $2y$, then to the two difference multiplicities. Each triple determines $u,t$. Thus for $M=Dw$, $N\le M$, $R\le1.01g/D$,
$$
 W\ll_k (g^2/D)(g/M)^{1/84}=o(g^2/D)
$$
by Szemerédi's theorem. A decaying fraction remains possible. In the criterion below $a$ may depend on the scale, with the penalty still tending to zero if $aD\to\infty$.

**Application to joining at arbitrary lengths.** Reset notation to $g=r_k(n)$, $D=n/g$, $L=\log\log(2n)$, $w=\lfloor n/L^2\rfloor$. For the same competitors and winning edge counts as in the parity joining integral below,
$$
 \int_0^{p_*} e(Y_p)\,dp=o(g/L),\qquad
 p_*=\frac{nD^{1/42}}{g^2L^{3/2}} \quad(k\ge4).
$$
Take the $w$ odd heights below $2w$. If the first two source sites in physical order are $x,y$, the next two are $x+d,y+d$ with $d=2(y-x)\pm h$ according to initial row. Fix the cells of $x,y$. The possible values of $d$ span an interval of length at most $6w$, so each later site has boundedly many possible cells. In four fixed cells the equal-difference equation has at most the product of the four fourth roots of their energies in solutions by two applications of Cauchy–Schwarz. Each solution determines the height for the chosen row and at most one continuation. Thus the mean edge count is
$$
 \ll_k (n/w)^2 R^3(R/w)^{1/42}/w
 \ll_k (g^3/n)D^{-1/42}L^{o(1)}.
$$
Here $R/g\le L^{-2+o(1)}$ by the separated product and digit bound below. Clipping costs at most $R$, and multiplying the mean by $p_*$ costs $O_k(gL^{-3/2+o(1)})$. This proves the claim. The improved cutoff still tends to zero much faster than any inverse power of $\log n$ and does not settle (259).

### An extrapolation criterion for every fixed progression length

Let $r_k(N)=g>r_k(N-1)$, so every maximum contains zero. Fix integers $1\le T\le L<N$ and $P>0$. For one maximum $A$ count the pairs $(t,u)$ with $1\le t\le L$, $u>0$ integral and
$$
 ju-t\in A\cap[0,N-L)\quad(1\le j<k).
$$
Write $W$ for their count, $d=r_k(T)$ and $b$ for the largest number of shifts $h\in[1,T]$ of a single maximum whose clipped translate requires at least $P$ deletions to fit inside any maximum. Then
$$
 b\ge\min\left\{\lceil T/2\rceil,\,
 \frac{W-(k-1)P[L+(2L/T)r_k(L)]}{\lceil 2L/T\rceil g}\right\}.
$$

Indeed each site belongs to at most $(k-1)r_k(L)$ witnesses. For a fixed position $j$ and site $x$, the possible $u$ satisfy $1\le ju-x\le L$, hence run through at most $L$ consecutive integers. An adjacent position, chosen once for this $j$, must have value $x+u$ or $x-u$ in $A$, giving the rank bound. For fixed $t$ the degree is at most $k-1$ since $j,x$ determine $u$.

Suppose $b<\lceil T/2\rceil$. Starting from $A$, take a shift between $\lceil T/2\rceil$ and $T$ admitting repair with fewer than $P$ deletions. Use its length as a block of successive offsets, shortening the last block at $L$. After each nonfinal block repair to a maximum and repeat. There are at most $\lceil 2L/T\rceil$ blocks. Original witnesses survive clipping through offset $L$ unless previously deleted. Charge those lost to repairs at most $(2L/T)P(k-1)r_k(L)$ in total.

For offset $t$ in a block starting after offset $s$, try shift $t-s$ from that block's initial maximum. Every surviving witness at $t$ becomes $u,2u,\ldots,(k-1)u$. Each must lose a site in any repair because zero is compulsory. A cheap trial thus accounts for at most $(k-1)P$ witnesses by the fixed-offset degree bound. Each other trial accounts for at most $g$ by its first site, and there are at most $b$ such trials per block. Summing proves the inequality.

For a conditional calculation (excluded for fixed $a$ when $k\ge4$ by the preceding estimate), use the simultaneous scales of the full-interval proof below with $r_k$ throughout. The scale selection uses only subadditivity and the digit lower bound. Take $L=3w$, so $r_k(L)\le 3.03g/D$ and $T\ge g/D$. If $W\ge a g^2/D$ for fixed $0<a\le1$, take $P=a g^2/[100(k-1)M]$. The subtracted term is at most $21.18(k-1)Pw$, hence $b\ge aTg/(10M)$ using $\lceil 6w/T\rceil\le7w/T$.

Applying the penalization proof below with $\lambda=2d/P$ gives the same strict improvement conclusion for these lengths with overlap at most $(1-1/(k-1)+o(1))g$. Indeed at a fixed positive difference the sites split into runs of at most $k-1$ sites, each contributing one fewer adjacent pair than sites. The scale estimate $d\ll_k g^2/(MD)$ makes $\lambda\ll_{k,a}1/D$.

For $k\ge4$ the count hypothesis requires actual shorter progressions with prescribed extrapolation. The two-cell argument for triples supplies only pairs. This criterion alone gives neither that lower bound nor the upper bound in (259).

### Many near-maximum triple-free sets resist even one-site gains

There are an absolute $c>0$ and infinitely many lengths $N$ with $g=r_3(N)$ for which at least $N^{1-o(1)}$ different free subsets $Z\subset[0,N)$ satisfy
$$
 1\le g-|Z|\le (g^2/N)\exp(-c\sqrt{\log N}),\qquad
 |Z\setminus B|\ge \exp(c\sqrt{\log N})\,(|B|-|Z|)
$$
for **every** larger triple-free $B$ on the full interval. The sets $Z$ can be chosen with pairwise intersections at most $(1/2+o(1))g$. In particular each is inclusion maximal but suboptimal. The previous conclusion for clipped translates concerned exact rank. The present $Z$ may differ from those translates.

**Many expensive shifts of one maximum.** Use the two simultaneous rank scales of the next proof, including its $M,N,D,w,T,g$ and initial collection of $W\ge g^2/(12D)$ pairs with degree $\Delta\le2.02g/D$. Write
$$
 P=\frac{g^2}{600M},\qquad K=\frac{Tg}{300M},\qquad d=r_3(T).
$$
For each maximum $A$, call $h\in[1,T]$ expensive if the clipped translate has deletion distance at least $P$ from every maximum. Some single maximum has at least $K$ expensive shifts.

Otherwise, at every current maximum there is a nonexpensive step in $[\lceil T/2\rceil,T]$ since $K\le T/300$. Starting at offset zero, choose such a step and cover the next block of offsets of that length, truncating the final block at $3w$. For a nonfinal block make the chosen step, clipping and repairing to a closest maximum. There are at most $6w/T+1\le7w/T$ blocks and at most $6w/T$ repairs. Track the original sites as below. Losses in these repairs account for at most $(6w/T)\Delta P$ pairs.

For each offset in a block try its relative shift from that block's starting maximum. A nonexpensive trial accounts for at most $2P$ surviving pairs by the endpoint argument below. An expensive trial accounts for at most $g$ pairs since $x$ determines $y$ at a fixed offset. There are at most $K$ expensive trials per block. Consequently, using $T\ge g/D$,
$$
 W\le (6w/T)\Delta P+6wP+(7w/T)Kg
 \le\left(\frac{18.12}{600}+\frac7{300}\right)\frac{g^2}{D}
 <\frac{g^2}{12D},
$$
a contradiction. Here $K=N^{1-o(1)}$ by the digit bound and the scale choices.

**From exact repair to strict improvement.** For each expensive shift of that maximum let $S$ be its clipped translate. Among all free sets on the interval maximize
$$
 |Z|-\lambda |S\setminus Z|,\qquad \lambda=2d/P.
$$
The competitor $S$ has size at least $g-d$. Every maximum scores at most $g-2d$, so $|S|\le |Z|<g$. Also $|S\setminus Z|\le P/2$ and $|Z\setminus S|\le P/2+d$. For any free $B$, optimality gives
$$
 |B|-|Z|\le\lambda(|S\setminus B|-|S\setminus Z|)\le\lambda |Z\setminus B|.
$$
Since $d\le4e^{C_1}g^2/(MD)$ and $D=\exp(\Theta(\sqrt{\log N}))$, this gives both displayed estimates with a sufficiently small common $c$. For arbitrary $B$ one also has $|B|-|Z|\le\lambda|Z\setminus B|+(1+\lambda)e_3(B)$ by deleting at most one site per triple and applying the free-set inequality.

Two different shifts of $A$ overlap in at most $g/2$ sites since the pairs of $A$ at a fixed positive difference are disjoint by triple freeness. Thus two resulting sets intersect in at most $g/2+P+2d=(1/2+o(1))g$ by $g/M\to0$. This proves distinctness.

[Finite check](../erdos142-binary-join/strict_gain.py) · [Output](../erdos142-binary-join/strict_gain.log) tests the penalized maximization, the gain inequality against every free competitor, and translate overlaps in 115 positive-distance cases. The many-shift argument is analytic. The size deficit here is already much smaller than $g/\log\log N$. This rules out bounded-size local improvement as a general route to exact rank, without excluding a procedure that stops at the accuracy required for B1.

### Full-interval deletion cost can exceed the rank deficit by an unbounded factor

For triples there is an absolute $c>0$ and infinitely many $N$ such that, writing $g=r_3(N)$, some **maximum** $A$ and positive integer $h$ give
$$
 S=(A+h)\cap[0,N),\qquad
 1\le g-|S|\le \frac{g^2}{N}\exp(-c\sqrt{\log N}),\qquad
 \min_{B\ {\rm maximum}}|S\setminus B|\ge \frac{g^2}{150N}.
$$
In particular the ratio of the necessary deletions to the size deficit is at least $\exp(c'\sqrt{\log N})$ for some $c'>0$. All interval sites are available. The conclusion is about reaching exact rank, not an arbitrary strict improvement.

**Finite translation inequality.** Assume every maximum contains zero. Let $P(T)$ be the maximum, over all maxima and shifts $1\le h\le T$, of the minimum deletion distance above. Fix a starting maximum and any collection of distinct ordered pairs $(x,y)$ of its sites below $N-3w$ with $1\le y-2x\le3w$. Write $W$ for the count and $\Delta$ for the maximum number incident to a site. Then
$$
 W\le\left(\Delta\left\lfloor\frac{3w-1}{T}\right\rfloor+6w\right)P(T).
$$
Starting at offset zero, move through offsets $s=0,T,2T,\dots<3w$. At each full step translate the current maximum by $T$, clip and choose a closest maximum. Track the original sites at their translated positions until first lost. None of the tracked sites can be clipped up to offset $3w$. Each full step therefore loses at most $P(T)$ tracked sites. All pairs touching any such loss cost at most the first term.

For each remaining pair put $t=y-2x$ and take the unique $s$ with $s<t\le s+T$. From the maximum at offset $s$, separately try the shift $h=t-s$ and a closest repair. This trial does not change the sequence of full steps. The two sites become $x+t$ and $2(x+t)$, so the repaired maximum containing zero must lose at least one. For fixed $t$ each site is in at most two such pairs. Summing $2P(T)$ over the $3w$ trials proves the inequality.

**Two simultaneous rank scales.** As below put $f(j)=\log(2^j/r_3(2^j))\le C\sqrt j$. Take $l=\lfloor\epsilon\sqrt J\rfloor$ and $b=\lceil K\sqrt J\rceil$ where $\epsilon$ is small and $K>\epsilon+C\sqrt2/\log 2+2$ is fixed. There is $J\le j\le2J$ such that
$$
 f(j)-f(j-l)\le\log(1.01),\qquad f(j)-f(j-b)\le C_1
$$
for a fixed $C_1$. Indeed for step $u=l,b$ the sum of these nonnegative differences over the interval is at most $u C\sqrt{2J}$ by telescoping. Choose $\epsilon$ small enough and then $C_1$ large enough that each test excludes less than one third of the indices.

Set $M=2^j$, $D=2^l$, $w=M/D$, $g=r_3(M)$, and take $N$ minimal with rank $g$. As below $N\ge0.98M$ eventually and all maxima contain zero. Take $T=\lceil g/D\rceil$. Since $g/M\ge\exp(-C\sqrt{2J})$ we have $T\ge2^{j-b}$. Subdivision at that shorter length gives
$$
 r_3(T)\le 2e^{C_1}Tg/M\le 4e^{C_1}g^2/(MD).
$$
This bounds clipping loss for every trial by restriction to the suffix.

**Many witnesses.** Restrict any starting maximum to $[0,N-3w)$. At most $3r_3(w)$ sites are lost. The good-cell proof below uses only this size bound and freeness, so it gives $W\ge g^2/(12D)$ by taking cells $i$ and $2i+2$. Each site has at most one partner cell per role, hence $\Delta\le2r_3(w)\le 2.02g/D$. The finite inequality gives
$$
 W\le (6.06w+6w)P(T),\qquad P(T)\ge g^2/(145M)\ge g^2/(150N).
$$
A maximizing trial has positive deficit since its clipped translate omits zero. As $D=\exp(\Theta(\sqrt{\log N}))$, the stated result follows.

[Finite check](../erdos142-binary-join/chained.py) · [Output](../erdos142-binary-join/chained.log) tracks original sites through closest repairs and verifies both charges in 190 nonempty systems. The argument does not place these lengths on a B1 exception sequence. The lower bound on absolute deletions remains below the scale $g/\log\log N$ by AY.4. In particular this rules out a uniform conversion estimate proportional to the deficit, without ruling out a sufficiently small additive loss.

### Full-interval obstruction to upgrading a near-maximum by few changes

For triples there is an absolute $c>0$ and infinitely many lengths $N$ with the following property. Put $g=r_3(N)$. There is a free set $S\subset[0,N)$ with
$$
 1\le g-|S|\le g\exp(-c\sqrt{\log N}),\qquad
 |S\setminus B|\ge \frac{g^2}{100N}
 \quad\text{for every maximum free }B\subset[0,N).
$$
In particular $N^{1-o(1)}$ deletions can be necessary even when **all interval sites** are available for insertion. This is a distance bound for reaching exact rank. It does not exclude a cheaper strict improvement or show that the deletion count exceeds the size deficit.

**Lengths and cells.** Let $f(j)=\log(2^j/r_3(2^j))$. It is nondecreasing by subdivision and at most $C\sqrt j$ by the digit lower bound used in DS. Choose a small fixed $\epsilon>0$ and $l=\lfloor\epsilon\sqrt J\rfloor$. Partition the indices from $J$ to $2J$ into $\lfloor J/l\rfloor$ full steps of size $l$, ignoring the tail. One step ending at $j$ has $f(j)-f(j-l)\le\log(1.01)$ by averaging, since the average is at most $C\sqrt{2J}/\lfloor J/l\rfloor$. Put $M=2^j$, $w=2^{j-l}$, $D=M/w$ and $g=r_3(M)$. Then
$$
 r_3(w)\le1.01g/D.
$$
Take $N$ minimal with $r_3(N)=g$. Every maximum at $N$ contains zero since otherwise it translates inside length $N-1$. Partitioning $[0,N)$ into cells of length $w$ gives $N/M\ge 1/1.01-1/D$. In particular $N\ge0.98M$ eventually, and $D=\exp(\Theta(\sqrt{\log N}))$.

**Endpoint witnesses.** Take any maximum $A$ in length $N-3w$. It has size at least $g-3r_3(w)$ by subdivision. In the $D$ cells of length $w$ on $[0,M)$, padding by empty positions, call a cell good if it contains at least $g/(2D)$ members of $A$. At most $(0.01D+3.03)/0.51$ cells are bad by the upper bound on each cell. Hence at least $D/3$ indices $i$ have both cells $i$ and $2i+2$ good, since there are $D/2-O(1)$ possible indices and each bad cell rules out at most two.

For $x,y$ in these respective cells put $t=y-2x$. Then $1\le t\le3w$ and $y+t=2(x+t)$. There are at least $g^2/(12D)$ ordered pairs. For some $t$ at least $g^2/(36M)$ of them occur simultaneously. The translate $S=A+t$ fits and is free. Its pairs $(u,2u)$ from these witnesses form a graph of degree at most two since each site plays each role at most once. Every maximum contains zero and must therefore omit a vertex from each pair. This costs at least $g^2/(72M)\ge g^2/(100N)$ sites. The stated size estimate follows from $3r_3(w)\le3.03g/D$ and minimality of $N$.

The same proof gives at least $g/(24D)$ different such shifts with the weaker bound $g^2/(200N)$: discard shifts with fewer than $g^2/(72M)$ pairs and use at most $g$ pairs per remaining shift. These sets need not be pairwise far apart.

**Relevance to joining.** This rules out any uniform $O(N^{1-\eta})$ conversion bound for exact maxima under the displayed near-rank hypothesis, for fixed $\eta>0$. It does not obstruct a loss of order $o(g/\log\log N)$, since $g^2/N$ itself is below that scale by the triple density estimate in AY.4. The selected lengths arise from small density changes, with no B1 excess asserted.

[Finite check](../erdos142-binary-join/endpoint.py) · [Output](../erdos142-binary-join/endpoint.log) verifies the cell-to-endpoint conversion and the deletion bound against all maxima on 991 nonempty shift instances through length 28. The selection and asymptotic estimates are analytic.

### A one-site deficit can force a linear replacement for triples

For unbounded $m$ there is an allowed set $U\subset[0,N)$ of $4m+1=N^{1-o(1)}$ sites with a unique largest triple-free subset $A$ of size $3m+1$. Another triple-free subset $S$ has size $3m$ but $|S\setminus A|=m$. Consequently every strict improvement of $S$ within $U$ deletes at least $m$ of its original sites. This persists even if all the fixed sites of the internal graph may be dropped. The restriction to $U$ is essential to the conclusion proved here.

**Permutation construction.** For $d\ge3$ order the $d!$ permutations of $0,\dots,d-1$ so consecutive permutations exchange adjacent positions. Start with the one-symbol order. In each successive smaller permutation insert the largest symbol in every position, scanning right to left and left to right alternately. Between blocks the new symbol stays at the same end, so the inductive property is preserved. Take the inverse permutation vectors and omit the last one, obtaining $x_0,\ldots,x_{2m}$ with $2m+1=d!-1$. All have the same squared norm $R$, and adjacent vectors have squared distance two, since two position coordinates change by one.

For $B=4d+1$ write $L(x)=\sum_{j=0}^{d-1}x_jB^j$. Use variable sites and fixed sites
$$
 v_i=4L(x_i)+1+2(i\bmod2),\qquad
 f_i=(v_i+v_{i+1})/2,\qquad U=\{v_i\}\cup\{f_i\}.
$$
All $v_i$ are odd. All $f_i$ are $2\bmod4$ since $B$ is odd and the coordinate sum is constant.

**No unintended triples.** A midpoint equation on variable sites implies a vector midpoint equation. Indeed writing the offsets as $1+2\epsilon_i$, the carry after dividing by four could only be zero or $\pm1$. The combination of three $L$ values in a midpoint equation is even, ruling out $\pm1$. The base then prevents carries. A sphere has no nonconstant midpoint triple. The sums $x_i+x_{i+1}$ have squared norm $4R-2$, so the same sphere argument applies to the fixed sites using base $B$ and the doubled digit range. These sums also determine their unordered endpoints uniquely: the two odd coordinates of the sum must be split with difference one, and all even coordinates split equally because the squared endpoint distance must be two. The two unit differences have opposite signs by equal coordinate sums. This proves distinctness of all fixed sites.

Even endpoints cannot have an odd midpoint since both would be $2\bmod4$. For two odd endpoints to have midpoint $f_i$ their offsets must differ, and the vector sum must be $x_i+x_{i+1}$ by the base choice. Thus the only triples are precisely $\{v_i,f_i,v_{i+1}\}$.

**Exact exchange cost.** Each site hits at most two of the $2m$ triples. To hit all with $m$ deletions each deletion must hit two, and the hit pairs must be disjoint. The first triple forces $v_1$, then the next uncovered triple forces $v_3$, and so on. Thus $A$ omits exactly the odd-indexed variables. Omitting all even-indexed variables instead gives $S$. In the internal graph of the next section the fixed sites leave exactly a path on $2m+1$ vertices. The variable part of $S$ has deficit one and conversion cost $m$, attaining the component bound. Since $S$ itself is feasible and $A$ is unique, the best size with fewer than $m$ deletions from $S$ is exactly $3m$.

**Scale limitation.** Take $N=4B^d$. Then $\log|U|=\log N-O(d)$ by the factorial estimate. Nevertheless $|U|/N\le 4^{-d}$ by $d!\le d^d$, while the digit lower bound gives $r_3(N)/N\ge\exp(-O(\sqrt{\log N}))$. In particular $|U|=o(r_3(N)/\log\log N)$. This rules out a bound on conversion cost by the site deficit alone for general arithmetic pools, even with maximum degree two. It does not rule out a small loss for near-maximum rows on the full interval.

[Enumeration](../erdos142-binary-join/path_distance.py) · [Output](../erdos142-binary-join/path_distance.log) checks the full triple list in dimensions three through six, including 1,437 allowed sites and 718 triples in the largest case.

### Measuring the cost of committing to a maximum row

In the four-class setup, allow either source parity to be fixed in each row and assume separate deficits zero. Keep the fixed slices throughout. Let $C_0$ be the least joining loss using free variable pools that allow a maximum completion on each side, and $C_{\rm fixed}$ the loss if each variable pool must itself come from a completed maximum row. A solution in the first model may retain sites that are incompatible with every maximum completion inside its pool.

**Exact conversion cost.** Fix a feasible join from the first model. In either row let $H$ be the internal bipartite graph after internal single-site prohibitions, before cross prohibitions. Let $S$ be its retained independent set and $m$ its matching number. Put $d=|V(H)|-m-|S|$. With $W=|V(H)|+1$, set
$$
 b(S)=\min_{C\text{ vertex cover of }H}
 \sum_{x\in C}(W+{\bf1}_{x\in S})-Wm.
$$
This is a weighted bipartite cut: connect the source to the left side and the right side to the sink with the vertex weights, and direct each internal edge left to right at capacity exceeding their sum. A finite optimal cut pays exactly the cover on the source-excluded left and source-included right. The large base weight forces minimum cardinality, so $b(S)$ is exactly the fewest retained vertices that must be lost to fit inside a maximum completion of this pool.

Let $m_1\ge m_2\ge\cdots$ be the component matching sizes, padded with zeros. Then
$$
 b(S)\le\sum_{i=1}^{d}m_i,\qquad
 C_{\rm fixed}=\min_{\text{feasible joins with separate deficits zero}}
 \bigl(d_{\rm even}+d_{\rm odd}+b(S_{\rm even})+b(S_{\rm odd})\bigr).
$$
Indeed each component with positive deficit uses at least one of the $d$ units. On all other components retain the current maximum independent set. In a deficient component any minimum cover loses at most its cardinality. For the identity, remove the indicated sites in each row. No crossing can be created by removal, and the resulting subsets fit the two completed maxima. Conversely the restricted joins are included by taking the maximum rows themselves as pools, giving empty internal graphs. In particular with component matching sizes bounded by $B$, a join costing $d$ in total converts at cost at most $(1+B)d$. This implication requires the stated bound only on the chosen join.

**Small strict example.** For triples at $n=9$ fix the odd source coordinates of both parity rows. Take fixed slices $\{1,3,7\}$ and $\{1,5,7\}$ with variable pools $\{0,6,8\}$ and $\{0,2,8\}$ respectively, all in source coordinates. Each allows rank five. Retaining only 6 and 2 respectively from the pools gives eight physical sites and loss two. The best restricted loss is three for these fixed parity choices, even optimizing over the two maximum rows. For the other fixed parity choices the restricted cost drops to two.

**Finite scope.** [Orientation search](../erdos142-binary-join/orient.py) · [Output](../erdos142-binary-join/orient.log) and [restriction comparison](../erdos142-binary-join/restrict.py) · [Output](../erdos142-binary-join/restrict.log) cover the 120 parity cases up to reflection for $6\le n\le45$. All 29 shared cases agree with the earlier zero-deficit search. In every tested case $M_0=C_0$. The strict cases $(n,i,j,C_0,C_{\rm fixed})$ up to reflection are $(9,1,1,2,3)$, $(22,0,1,2,3)$, $(36,0,1,11,12)$ and $(39,1,1,7,8)$. Reflection reverses row order and maps a source index $x$ to $n-1-x$. The scan extends the variable slice of each maximum only by internally eligible points until inclusion maximality, using the monotonicity below. The physical odd-center test uses $2y+1-x$ for the other even source, while the even-center test uses $2x-y-1$ for the other odd source. The matching and cover minima still use the same graph recursion as the earlier search. These data do not prove equality in general or bound the separate deficits on a B1 sequence.

### Separating the row deficits from the matching error

The four-class construction has two potential losses even before estimating it asymptotically. The following test distinguishes them. Use the notation of the four-class section. Let $G=2g-r_3(2n)$. For an integer budget $b\ge0$ minimize the joining loss subject to $d_0+d_1\le b$, calling the result $C_b$. Let $M_b$ be the same minimum with the final vertex cover number replaced by the matching number after individual prohibitions. Thus $M_b\le C_b$ and $G\le C_b$. There is no deduction $G\le M_b$ from these inequalities.

**Exact threshold for the row constraint.** In either source row choose the parity $i$ to retain as fixed. For a free source row $S$ write $K$ for this slice and $B=S\setminus K$ for the other, in original source coordinates. Put
$$
 \sigma_i(S)=g-|K|-\max\{|Y|:Y\subset[0,n),\
 Y\text{ of parity }1-i,\ K\cup Y\text{ and }B\cup Y\text{ free}\}.
$$
For fixed choices $i,j$ in the two rows, the smallest $b$ giving $C_b=G$ is exactly
$$
 \min_{2A\cup(2B'+1)\ \text{globally maximum free}}
       (\sigma_i(A)+\sigma_j(B')).
$$
Indeed a pool supporting the retained row must contain its variable slice. Its best separate row completion gives an admissible $Y$ because the whole variable pool is free. Conversely take $B\cup Y$ as variable pool. The completion remains available and one can return to $B$ for the actual join. This proves equality independently in each row. Other choices of fixed parity use the same construction with the physical residue labels changed.

**Search reduction.** One may extend each free variable pool to any inclusion-maximal free pool. This can only improve its separate row optimum and cannot remove a feasible join. For the matching relaxation, each newly available vertex increases matching size by at most one, canceled by the additional available site. A forbidden new site changes neither quantity after prohibitions. Thus the same reduction applies to $M_b$. Requiring maximum cardinality instead of inclusion maximality is unjustified.

**Finite tests for triples.** With fixed parities $(0,0)$ the [matching search](../erdos142-binary-join/surplus.py) · [output](../erdos142-binary-join/surplus.log) gives $M_0=C_0$ for $6\le n\le34$. At $n=23$ a single graph consists of two disjoint triangles, with cover size four and matching size two, so the equality concerns the optimized values only. The search takes the fixed slice of each maximum row and extends its other slice to all inclusion-maximal free pools. This exhausts zero deficit by the definition of separate row capacity. The matching recursion leaves a chosen vertex unmatched or matches it to each possible neighbor. The cover recursion pays either endpoint of an edge.

The [budget search](../erdos142-binary-join/slack.py) · [output](../erdos142-binary-join/slack.log) gives the following selected values. The last column comes independently from the [threshold calculation](../erdos142-binary-join/anchor_slack.py) · [output](../erdos142-binary-join/anchor_slack.log) using full optimizers.

| $n$ | $G$ | $C_0$ | $C_1$ | $C_2$ | least $b$ at $(0,0)$ |
|---:|---:|---:|---:|---:|---:|
|13|3|4|4|3|2|
|14|5|7|6|5|2|
|15|4|5|5|5|4|
|16|3|4|3|3|1|
|17|3|4|3|3|1|
|18|2|3|2|2|1|

In these cases $M_b=C_b$ for all three tested budgets. At $n=15$ the four threshold values in order $00,01,10,11$ are $4,3,3,2$. Thus even allowing either parity in each row need not eliminate the separate deficits. In particular improving the coloring alone cannot reach rank for those zero-deficit examples. No uniform equality of matching and cover minima or asymptotic estimate of these deficits follows.

### A matching upper bound when the active fixed sites have low additive dimension

In the four-class test below remove the individually forbidden variables from $X,Y$, paying $f$ sites. Form the graph $G$ on the surviving physical sites using all remaining internal and cross edges. Let $v=|V(G)|$, and write $\nu$ for its maximum matching size. The exact group loss is $h=f+\tau(G)-m_X-m_Y$, where $\tau$ denotes minimum vertex cover. For each edge choose one fixed physical site witnessing its triple, and call the chosen sites $A$. The following estimate uses only those labels, not all sites in the fixed classes.

Suppose every $a\in A$ is a sum $\sum_{i=1}^d c_i b_i$ with fixed integers $b_i$ and integer coefficients $|c_i|\le M$. For $R\ge3$, put $H=2^{R+1}M$, and choose an integer $B>H$. Then
$$
 0\le h-(f+\nu-m_X-m_Y)
 \le 4R^2(4B+1)^d+
 v\left(\frac4{R+2}+\frac{4dH}{2B+1}\right).
$$
The error can also be bounded by first paying any chosen variable sites to remove edges and applying the estimate to the rest, adding the number paid. The original matching number still bounds that of the remaining graph.

**Arithmetic coloring.** For physical sites $x,y$ of an internal edge the fixed site is the midpoint, so $y=-x+2a$. Across the two classes the fixed site is an endpoint, so $y=2x-a$ or $y=(x+a)/2$. For each nonnegative integer $l$ put
$$
 T_l=\{\textstyle\sum_i t_i b_i: t_i\in\mathbb Z,\ |t_i|\le l\}.
$$
Give independent continuous priorities to all values in the finite sets
$$
 S_x=\{s2^j x+t:s=\pm1,\ 1\le j\le R,\ t\in T_B\}.
$$
Discard sites where two different slopes give the same value. There are at most $4R^2|T_{2B}|$ such sites, since fixing two slopes and a translation difference determines $x$. At each remaining site take the sign $s$ of its minimum-priority value, reversing the color in the second variable class.

For a site $x$ and all its remaining neighbors, the union of their sets (including $S_x$) lies in the enlarged set with exponents $0,\ldots,R+1$ and translations $T_{B+H}$ based at $x$. Their intersection contains all values based at $x$ with exponents $2,\ldots,R-1$ and translations $T_{B-H}$. Indeed substituting any of the three formulas for $y$ shifts the exponent by at most one and each translation coefficient by at most $H$. The inverse formulas belong to the same list. A common value from this interior has opposite signs across an internal edge and equal signs across a cross edge, by substitution and uniqueness of the slope. Thus if the minimum on the union lies in this interior, all incident edges are properly colored.

The probability of that event is at least
$$
 \frac{R-2}{R+2}\frac{|T_{B-H}|}{|T_{B+H}|}.
$$
The numerator uses the absence of collisions at $x$. For the size ratio shrink one coefficient interval at a time. On each residue class modulo a nonzero $|b_i|$, varying this coefficient gives a union of integer intervals in stride units. The union length for interval length $l$ is $l+\sum_j\min(l,g_j)$ for the successive gaps $g_j$ between sorted centers. Shrinking therefore keeps at least the ratio of the lengths, even with overlapping representations. Zero generators cause no loss. Consequently the size ratio is at least $((2B-2H+1)/(2B+2H+1))^d$. The failure probability is at most the displayed error per vertex. Delete all failures for an ordering of at most average cost. The remaining bipartite graph has a cover of size at most $\nu$, proving the bound.

**Scope at the joining scale.** For $g=r_3(n)$ and $L=\log\log(2n)$ take $R=\lceil L^2\rceil$ and $B=\lceil H(d+1)L^2\rceil$ with $M\ge1$. Since $v\le2g$, the error is $o(g/L)$ if $d(L^2+\log(M+1)+\log(d+1))=o(\log g)$. This gives an upper test when the row deficits and $f+\nu-m_X-m_Y$ are also small. The hypothesis forces $|A|\le g^{o(1)}$. There is no reason yet to expect this for general optimizers. In fact deleting all these fixed sites directly also costs $o(g/L)$ and clears all labeled edges. The distinct benefit of the coloring is that it preserves every fixed site, which matters for prescribed rows. It does not on its own improve the unrestricted joining estimate.

[Finite check](../erdos142-binary-join/affine_color.py) · [Output](../erdos142-binary-join/affine_color.log) tests sign transport and inclusion under all three maps for three small generating systems. The probability estimate is analytic.

### Simultaneous changes in both parity rows via four residue classes

For triples write a candidate in $[0,2n)$ using source sets $E,F,O,P$ in residues $0,1,2,3$ respectively, so a source $x$ in residue $i$ gives $4x+i$. All four source sets must be triple-free and fit their ranges. Fix $E,F$ as retained sites and allow **both** $O,P$ to shrink from free pools. There is no requirement that either parity row initially be free.

First remove every $o$ with $2o+1\in E+E$ and every $p$ with $2p+1\in F+F$. Call the survivors $X,Y$. Construct two internal graphs on these sets, joining distinct vertices by
$$
 o+o'+1\in2\cdot E,\qquad p+p'+1\in2\cdot F,
$$
where the dot denotes dilation. Both graphs are bipartite by parity of the source. Take maximum matchings of sizes $m_X,m_Y$. Put $g=r_3(n)$ and
$$
 d_0=g-|E|-|X|+m_X,\qquad d_1=g-|F|-|Y|+m_Y.
$$
These are nonnegative. Indeed the first removals and internal edges describe exactly the constraints inside each parity row, by taking the two possible types of endpoint residues. Bipartite matching gives the maximum retained sizes.

Now forbid individual vertices and pairs by the following tests:
$$
 \begin{array}{ll}
 o\text{ forbidden}&(E+o)\cap(2\cdot F)\ne\varnothing,\\
 p\text{ forbidden}&(F+p+1)\cap(2\cdot E)\ne\varnothing,\\
 (o,p)\text{ forbidden}&2p+1-o\in E\ \text{or}\ 2o-p\in F.
 \end{array}
$$
An odd-step triple has endpoints in residues zero and two, or one and three. Their physical midpoint is respectively $2(e+o)+1$ or $2(f+p+1)$. Resolving that midpoint into its two possible classes gives precisely the displayed tests. Even-step triples were already covered by the internal tests and pool freeness.

**Exact surplus over the two separate row optima.** Make one group per matched edge with its two alternative vertices, and a singleton group per unmatched vertex. Choose one vertex per group, except that whole groups can be discarded. The minimum number $h$ of discarded groups allowing a choice free of all internal edges and new prohibitions satisfies
$$
 2g-\max |\text{retained union}|=d_0+d_1+h .
$$
Indeed any valid set takes at most one vertex per matched edge, and conversely every such choice obeying the tests is free. Thus $2g-r_3(2n)$ is the minimum of this expression over the four input sets. Every global optimum is included by using its own four slices. For an upper bound any one choice suffices. After specifying discarded groups the decision problem is a two-literal satisfiability problem, with one variable per remaining two-site group. Each forbidden pair rules out a conjunction of two choices. Singletons are constants. In particular an upper certificate can change the chosen endpoints of arbitrarily many matched edges in both rows without paying for those changes. Only abandoned groups and the two row deficits are charged.

**Finite boundary.** At $n=14$ the preceding obstruction to fixing either full row is avoided even with four maximum quarter pools. For example the retained slices
$$
 E=\{0,2\},\quad F=\{0,5,6\},\quad O=\{2,4,5\},\quad P=\{0,1,6\}
$$
give eleven sites. At $n=18$ neither of the two full optimizers has all four slices extendible to maximum quarter sets. One must allow nonmaximum pools in general. The asymptotic problem is to construct inputs with small $d_0+d_1$ and small simultaneous discard cost. The identity alone does not establish such a choice.

[Direct graph check](../erdos142-binary-join/quarter_graph.py) · [Output](../erdos142-binary-join/quarter_graph.log) compares the rules with direct freeness on 311,075 quadruples. [Quarter extension search](../erdos142-binary-join/quarter.py) · [Output](../erdos142-binary-join/quarter.log) enumerates full optimizers and checks each slice against every maximum pool at its length.

### Both maximum rows can be incompatible with every optimal join

There are arbitrarily large $a$ and corresponding lengths $k$ for which each parity row has a unique maximum, the true joining loss is exactly two, and **keeping either row maximum forces loss at least $a-1$**. Moreover every optimum restores at least $2a-5$ sites missing from the pair of row maxima. This strengthens the one-row example below. It concerns varying $k$.

**Parameters.** Take a prime $p=2a-1\ge7$ and $k>4a$ divisible by $p$, with
$$
 \gcd(k,a!)=1,\qquad \gcd(k-2,(2a)!)=1.
$$
Infinitely many such $k$ exist for each $p$ by taking $k\equiv1$ modulo every prime at most $2a$ except $p$, and zero modulo $p$. Set $n=ak-1$ and $N=2n$. All coordinates start at zero.

**Row rank.** A length-$n$ row needs $a-1$ holes just for stride one. Equality forces every occupied run to have length $k-1$, giving exactly the holes $jk-1$ for $1\le j<a$. All possible strides are at most $a$ and are units modulo $k$, so these holes suffice. Thus $g=r_k(n)=n-a+1$ with a unique maximum.

**Full rank.** At length $N$, each residue modulo $p$ has at least $k$ sites because $N=pk+k-2$. Consequently each residue must contain a hole to block stride $p$. With exactly $p=2a-1$ holes the $2a$ occupied runs have total length $2a(k-1)-1$. They each have length at most $k-1$, so exactly one is shorter by one. Hole $j$ must therefore be $jk-1$ or $jk-2$. As $p\mid k$ these occupy at most two residues, impossible. Fewer holes are already excluded by stride $p$.

Conversely remove all sites congruent to $-1$ modulo $k-2$. There are exactly $2a$ of them since $N=2a(k-2)+4a-2$ and $4a-2<k-2$. Every possible stride is at most $2a$ and hence a unit modulo $k-2$, so every progression is hit. Thus $r_k(N)=N-2a=2g-2$.

**Forced changes.** If one row is maximum its $a-1$ holes in physical coordinates are either $2jk-2$ or $2jk-1$ throughout, all in a single residue modulo $p$. At least $p-1$ additional holes are necessary in the other row. The total is at least $3a-3$, giving loss at least $a-1$ relative to $2g$. Since $a\ge4$, every optimal join has exactly $g-1$ sites in each row. Of its $p+1$ holes only one can repeat a residue already used. The old pair of maxima has $2a-2$ holes in just two residues, so at most three of those holes persist. In particular at least $2a-5$ old holes must be filled, with at least $a-3$ filled in each row. A net deficit of one per row does not bound the number of changes independently of $k$.

**Fixed-length checks.** At $k=3,n=14$ the row rank is eight with a unique maximum. Keeping that maximum permits only one site in the other row, whereas $r_3(28)=11$. At $k=3,n=18$ there are 97 maximum rows of size eight. The best completion of any one of them uses five other sites, whereas $r_3(36)=14$. Reflection interchanges the physical parities. These are finite examples only.

[Family checks](../erdos142-binary-join/two_rows.py) · [Output](../erdos142-binary-join/two_rows.log) test 215 parameter pairs, starting at $k=49,a=4,n=195$. [Fixed-row completion search](../erdos142-binary-join/anchor.py) · [Output](../erdos142-binary-join/anchor.log) uses the maximum-row enumeration below. For each fixed even row it forbids the odd part of every mixed progression whose even part is already present, then maximizes the odd row under these constraints and its own freeness. The log lists strict failures as $k,n,g$, number of row maxima, worst and best completion sizes, and full rank.

### Unique maximum rows can lose an arbitrarily large factor as k varies

Let $a\ge2$, $k>2a$ and $\gcd(k,(2a)!)=1$. Put $n=ak-1$ and $N=2n$, with zero-based sites. Each parity row has a unique maximum free set in source coordinates. If $P$ is the union of these two physical maxima, then
$$
 g=r_k(n)=n-a+1,\qquad r_k(N)=2g-1,\qquad \tau(P)=a.
$$
Here $\tau(P)$ counts physical deletions needed for freeness. More precisely for every integer $j\ge0$,
$$
 \max\{|F|:F\subset[0,N),\ F\text{ free},\ |F\setminus P|\le j\}
 =2g-a+\min(j,a-1).
$$
Thus any globally maximum join requires at least $a-1$ insertions outside the unique pair. One can attain it keeping one row maximum and the other only one site below rank. This distinguishes a small cardinality deficit from a small number of site changes.

**Proof.** In an interval of length $ak-1$ at least $a-1$ holes are needed to hit consecutive $k$-blocks. With exactly that many holes the $a$ occupied runs must all have length $k-1$, forcing the holes $jk-1$ for $1\le j<a$. These form the entire residue class $-1\bmod k$ in the interval. Every possible progression stride is at most $2a$ even in the larger interval, since $(2ak-3)/(k-1)<2a+1$. Each such stride is a unit modulo $k$, so the holes suffice. This proves uniqueness.

At length $2ak-2$ the consecutive blocks require at least $2a-1$ holes. The set
$$
 H=\{jk-2:1\le j<2a\}
$$
attains this by the same residue argument. The holes of $P$ are $2ik-2,2ik-1$ for $1\le i<a$. Thus $P$ contains the $a$ disjoint consecutive progressions starting at $2ik$ for $0\le i<a$. Every free $F$ must lose at least $a$ members of $P$. Conversely deleting the $a$ sites of $H\cap P$ leaves a subset of the free complement of $H$. One can then restore any number up to $a-1$ of the missing sites $2ik-1$. This proves the formula. All restored sites are odd and all the new holes in $P$ are odd because $k$ is odd. Taking primes $k>2a$ allows unbounded $a$. For fixed $k$ the permitted $a$ are bounded, so this does not disprove the desired fixed-length asymptotic.

**Two finite distinctions at fixed length.** With $k=3,n=10$, the following ordered pairs of source rows both minimize crossings among all pairs of maxima. The first needs two deletions and the second one, although each contains exactly two physical progressions.
$$
 (\{0,5,6,8,9\},\{0,1,3,7,9\}),\qquad
 (\{0,3,4,7,9\},\{0,2,6,8,9\}).
$$
Thus the fixed-pair profiles coincide through penalty $1/2$ even among genuine minimizing pairs. At $k=5,n=12$ there are four maximum rows of size ten. The minimum crossing count is four and every minimizing pair requires four deletions. A pair with nine crossings requires only three deletions, attaining the global rank seventeen. In source coordinates take the complements in $[0,12)$ of $\{4,7\}$ and $\{4,9\}$. Thus even optimizing the tie rule among crossing-count minimizers can fail.

[Family check](../erdos142-binary-join/rigid_rows.py) · [Output](../erdos142-binary-join/rigid_rows.log) checks 554 parameter pairs. [Maximum-row search](../erdos142-binary-join/row_switch.py) · [Output](../erdos142-binary-join/row_switch.log) enumerates free rows by branching on the next site, pruning only when the remaining sites cannot tie the best size. It computes deletion numbers by branching on the members of an uncovered progression. Row masks in the log place source bit $i$ at physical bit $2i$ before the odd shift.

### Arithmetic obstruction to calibrating from low penalties alone

The pooled comparison below has an exact calibration if one knows more of the score curve. It also has a sharp obstruction on fixed free row pairs. This distinction matters when deciding which information about genuine optimizers is needed.

**Calibration.** Use the pooled setup below but allow any nonnegative budget $B$ in place of $cJ(a)$. The infimum of the mean crossing count is
$$
 R(B)=\max_{t\ge a}\frac{\int_a^t J(v)\,dv/v+J(a)-B}{t}.
$$
The same duality proof applies. Equivalently one can minimize $\int_0^1 e(W_u)\,du$ over allowed sets with
$$
 \int_0^1 (2g-|W_u|)\,\frac{du}{u}
 \le B+\int_0^a J(v)\,\frac{dv}{v}-J(a).
$$
Indeed put $W_u=Z_{au}$ and integrate $2g-|Y_p|=J(p)-pJ'(p)$. Thus changing the cutoff only changes the absolute budget in this unrestricted optimization.

For $a\le b\le1$ put $B_b=J(a)+\int_a^b J(v)\,dv/v$. If $G>0$ and $b\ge1/e$, then
$$
 R(B_b)=\frac{G}{e}\exp\left(\frac1G\int_b^1 J(v)\,\frac{dv}{v}\right).
$$
The maximizing endpoint in the dual is $t=\exp(1-G^{-1}\int_b^1 J(v)\,dv/v)\ge1$. In fact the derivative of the quotient has sign given by $J(t)-\int_b^t J(v)\,dv/v$, nonincreasing because $tJ'(t)\le J(t)$, and this expression vanishes at the displayed endpoint. At $b=1$ this recovers $G=eR(B_1)$ exactly but uses the entire curve. At $b=1/2$, $eR(B_b)$ is between $G$ and $2G$. This latter comparison alone cannot improve the elementary $J(b)\le G\le J(b)/b$.

**Fixed free pairs with identical low scores.** Now restrict allowed sets to subsets of a given pair of free parity rows. Replace $2g$ by their combined size and $G$ by their crossing cover number. For every fixed $k\ge3$ and integer $m\ge2$ there are two such pairs in a common interval of length $m^{1+o(1)}$ as $m\to\infty$, with identical row sizes and profiles
$$
 J_{\rm star}(v)=\min(mv,1),\qquad J_{\rm match}(v)=m\min(v,1).
$$
So even their whole profiles through $1/m$ agree, although their cover numbers are one and $m$.

Choose $m$ distinct nonnegative integers $U$ below $P=m^{1+o(1)}$ such that $au+bv=(a+b)w$ in $U$ for $1\le a,b\le k$ forces equality of the three entries. For a direct construction take $d=\lceil\sqrt{\log m}\rceil+3$ digits from $0,\ldots,h-1$ in base $4kh+1$, with $h=\lceil(2dm)^{1/(d-2)}\rceil$. A squared norm class contains at least $h^d/(dh^2+1)\ge m$ vectors. There are no carries in the equations, and a strict convex combination of distinct vectors on that sphere has smaller norm. Take $P=(4kh+1)^d$.

For the first pair take all $j(C+2u)$ with $u\in U$, $0\le j<k$ and odd $C=8kP+1$. Every midpoint equation forces an exact midpoint equation among the layer indices $j$, as the perturbation is smaller than $C$. A triple in a single positive layer is constant by the property of $U$. Thus an increasing $k$-term progression traverses layers zero through $k-1$ in order. Layers zero, one and two force equal parameters in layers one and two, and the entire progression is then determined. These $m$ progressions meet at zero. Add $m-1$ even isolated sites $T+2u$ using all but one member of $U$, where $T$ is even and exceeds $4(\max_j\max_u j(C+2u)+2P)$. No midpoint triple crosses this gap since the gap exceeds either cluster's diameter. Take the smallest such even $T$.

For the second pair use $2ku+j$ with $u\in U$ and $0\le j<k$. Each midpoint equation forces equality of the three high digits since the low second difference has magnitude below $2k$. The progressions are exactly the $m$ disjoint blocks. In both constructions all steps of full progressions are odd and there are $m\lceil k/2\rceil$ even and $m\lfloor k/2\rfloor$ odd sites. The profiles follow by either retaining or hitting the common center or each separate block.

For the earlier budget $cJ(a)$, take $m$ nearest to $1/(ac)$ as $a\to0$. Then $a<1/m$, and the first pair attains a mean-to-loss ratio $m\exp(-acm)\sim1/(eac)$, realizing the large abstract factor arithmetically. Any estimate based only on the shared low profile and row sizes that upper-bounds both fixed-pair losses must overestimate the smaller by at least $m$. Neither pair is asserted to be maximum in its rows. A proof for unrestricted joining can switch pairs and must exploit information beyond this fixed-pair comparison.

[Enumeration](../erdos142-binary-join/star_match.py) · [Output](../erdos142-binary-join/star_match.log) verifies the exact progression lists and parity counts for $m=12$ and $3\le k\le8$ using a smaller digit sphere.

### Exact optimum and limitation of the truncated joining test

Use $J,G,a,c$ from the next section. Let $R$ be the infimum of the **mean** count $a^{-1}\int_0^a e(Z_p)\,dp$ over allowed replacements under its pooled budget $cJ(a)$. Then
$$
 R=\max_{t\ge a}\frac{\int_a^t J(v)\,dv/v-(c-1)J(a)}{t},
 \qquad
 e^{-ac}G\le R\le\frac{G}{eac},
$$
where $e$ in the denominator is Euler's number. Both constants are sharp among finite score profiles up to approximation for the upper constant. For the arithmetic problem the upper constant need not be attained.

**Exact duality.** Testing the replacements at $tp/a$ as in the next proof gives the lower bound by each displayed quotient. For equality use $Z_p=Y_{tp/a}$, extending winners beyond one by maximum free sets. Write $d(v)=2g-|Y_v|$. The size loss integrated against $dp/p$ is exactly $\int_a^t d(v)\,dv/v$, by substitution and cancellation since $d=0$ near zero. This continuous function starts at zero and tends to infinity for $G>0$ since $d(v)=G$ for $v>1$. At budget equality the score comparison is equality as well, and the mean is $J(t)/t$. If $G=0$ all claims are immediate. This argument is for unrestricted allowed replacements with the pooled budget, not for the deletion-only rule.

**Sharp comparison.** The lower bound is the chord estimate below. Write the concave piecewise linear profile as
$$
 J(v)=\sum_j w_j\min(1,v/b_j),\qquad
 0<b_j\le1,\quad w_j>0,\quad \sum_j w_j=G .
$$
Indeed $w_j$ equals the slope drop at $b_j$ times $b_j$. The dual maximum is subadditive in this sum. For a single unit term at $b$, its size deficit is zero below $b$ and one above it. Thus the optimal dilation endpoint is $\max(a,b)\exp(c\min(1,a/b))$ by the budget equation. Its mean is
$$
 u\exp(-acu),\qquad u=1/\max(a,b).
$$
This gives the finer bound $R\le\sum_j w_j u_j\exp(-ac u_j)$. Its single-term maximum is $1/(eac)$ at $u=1/(ac)$ since $1<c<1/a$. The lower constant is attained by $b=1$. For sharpness of the upper constant among finite profiles take the two affine deficits $Ev$ and $G$ with positive integers $G\le E$ and $G/E$ approaching $ac$. These numerical profiles alone say nothing about realizability by arithmetic sets.

**An arithmetic example.** For triples on $[0,20)$ with parity rows the two row ranks are five, the full rank is nine and the minimum number of crossings at size ten is two. Thus $J(v)=\min(2v,1)$, giving $R/G=2\exp(-2ac)$ for $a\le1/2$. This tends to two as $a$ decreases to zero. [Enumeration](../erdos142-binary-join/pooled.py) · [Results](../erdos142-binary-join/pooled.log) check every pair of free rows. The example concerns one fixed length.

**Consequence for the research plan.** With $a=1/H$ the worst profile factor grows like $H/(e\log H)$. Even the optimal pooled mean can therefore be a much stronger target than a small joining loss on the basis of concavity alone. The deletion-only mean can only be larger. In the finer bound the terms with $b_j\le a$ have coefficient $\exp(-ac)$, while the largest coefficient occurs near $a c$. To use this route one needs arithmetic information about where size changes occur, or a different upper certificate. No asymptotic obstruction on genuine optimizers is asserted.

### A truncated joining test with a growing deletion budget

Use the two-free-row score below with $N=2n$, $g=r_k(n)$ and $G=2g-r_k(2n)$. For any $0<a<1$ put
$$
 c=\frac{\log(1/a)}{1-a},\qquad
 J(t)=2g-\max_{Y\ {\rm allowed}}(|Y|-t e(Y)).
$$
Let $Y_p$ be winners. On $0<p<a$ only, choose allowed replacements $Z_p$ with absolutely integrable size change against $dp/p$ and
$$
 \int_0^a (|Y_p|-|Z_p|)\frac{dp}{p}\le c J(a).
$$
The budget is available pointwise in the form $c p e(Y_p)$ since $J(a)=\int_0^a e(Y_p)\,dp$. Then
$$
 \boxed{\displaystyle
 G+\int_a^1\left[J(t)-\frac{(1-t)J(a)+(t-a)G}{1-a}\right]\frac{dt}{t}
 \le \frac{\exp(ac)}a\int_0^a e(Z_p)\,dp .}
$$
In particular the mean residual count over this short interval bounds the whole loss from above up to a factor tending to one as $a\to0$. The unused integral on the left is nonnegative by concavity of $J$, a minimum of affine functions. The estimate applies separately to either row partition.

**Proof.** The endpoint values are $J(0)=0$ and $J(t)=G$ for $t\ge1$ by deleting one point per progression. Test $Z_p$ at penalty $p\exp(c)$. Subtract the winning deficit at $p$ and integrate against $dp/p$. The difference of the two deficit integrals is $\int_a^{a\exp(c)} J(t)\,dt/t$ since $J(t)=O(t)$ near zero. Consequently
$$
 \exp(c)\int_0^a e(Z_p)\,dp
 \ge \int_a^1 J(t)\frac{dt}{t}+acG-(c-1)J(a).
$$
Here $\log(a\exp(c))=ac$. The integral of the chord between $a$ and one against $dt/t$ is exactly $(c-1)J(a)+(1-ac)G$. Substitution proves the bound since $\exp(c)=\exp(ac)/a$.

**Explicit window at the original A1 scale.** Take the parity partition, $L=\log\log(2n)$, $a=1/H(2n)$ and $p_1=D^{1/84}/(gL^2)$ with $D=n/g$. For each winner repeatedly delete a site of current crossing degree at least $1/(cp)$ until none remains. This uses at most $cp e(Y_p)$ deletions because removed batches are disjoint. Minimize the residual count $T_c(p)$ over winners and orders. Then
$$
 G\le o(g/L)+\frac{1+o(1)}a\int_{a p_1}^{a} T_c(p)\,dp .
$$
For the lower endpoint we need a bound uniform over winners, because the clipping term of the shift estimate below cannot simply be divided by $a$. For any two free rows $A,B$ in source coordinates, an alternating progression starting in the even row has first three sources satisfying $x+z=2y+1$ with $x,z\in A$ and $y\in B$. Thus there are at most $\sqrt{g E(A)}$ such progressions by Cauchy–Schwarz on the sum counts, whose squared norm equals additive energy. The other orientation has bound $\sqrt{g E(B)}$. The energy proof below applies to any free row of size at most $g$ (or use the same popular difference argument with isolated vertices padding each side to $g$). Hence $e(Y_p)\ll g^2D^{-1/84}$ uniformly. This bounds the omitted integral divided by $a$ by $O(g/L^2)$. One can also use the larger of $a p_1$ and any cutoff for which the finite shift bound is $o(ag/L)$.

The test now uses only penalties at most $1/H(2n)$ and permits a deletion multiplier $c\sim\log H(2n)$. It requires a bound on the **normalized** integral. The width of the interval alone gives no saving. The high-penalty part is controlled through the chord inequality, without claiming that its actual contribution is negligible. The missing step remains an $o(g/L)$ bound on this mean at selected lengths.

[Finite integration](../erdos142-binary-join/join_window.py) · [Output](../erdos142-binary-join/join_window.log) tests the upper bound without the chord remainder on 144 instances, rounding the budget multiplier down to six decimal places. Breakpoints and areas are rational, with a floating final comparison.

### An arithmetic cutoff for the parity joining integral

Use the parity partition in the next section. Put $g=r_k(n)$, $L=\log\log(2n)$ and $D=n/g$. For every fixed $k\ge3$ the contribution to the joining loss from $0<p<p_0$ is $o(g/L)$, where one may take
$$
 p_0=\frac{n}{g^2 L^2}\begin{cases}
 1&k=3,\\
 1+D^{1/42}/L^4&k\ge4 .
 \end{cases}
$$
Thus the same cutoff works for the deletion-only residual integral. This improves the elementary cutoff by a factor at least $D$. It still leaves a long interval up to inverse polylogarithmic penalty.

**Finite estimate.** Let $A$ be any maximum free source in $[0,n)$ and $E(A)=\sum_d |A\cap(A+d)|^2$. For integers $1\le W<n$, take $B=A\cap[0,n-W)$ and use $2A\cup(2B+h)$ for the $W$ positive odd heights below $2W$. For $0<p_0<1$,
$$
 \int_0^{p_0}e(Y_p)\,dp\le r_k(W)+\frac{p_0}{W}
 \begin{cases}
 g^2 r_k(W)&k=3,\\
 E(A)&k\ge4 .
 \end{cases}
$$
Indeed the integral is $2g$ minus the winning score at $p_0$. The competitors lose at most $r_k(W)$ sites. All their progressions alternate. For triples the outer source pair determines the physical step. For either outer row the possible middle sources lie in an interval of $W$ integers, and each determines the height. The two choices of outer row give at most $2\binom g2 r_k(W)$ triples over the whole list. For longer words the first four sites specify one increasing pair per row of the same source difference $d>0$. Given these pairs and the initial row, the step is $d$, the height is determined by the first physical gap, and there is at most one continuation. The count is at most $2\sum_{d>0}|A\cap(A+d)|^2$. Average the scores.

**Energy saving from the rank itself.** For every fixed $k\ge3$ one has
$$
 E(A)\ll_k g^3 D^{-1/42}.
$$
Here is a proof including the compression step. Set $K=g^3/E(A)\ge1$ and $\alpha=1/(2K)$. Join two copies of $A$ at differences of multiplicity at least $\alpha g$. The discarded energy is at most $\alpha g^3$, so at least $\alpha g^2$ edges remain, with at most $g/\alpha$ difference labels.

Call an ordered pair on the left bad if it has fewer than $\eta g$ common neighbors, $\eta=\alpha^2/64$. The neighborhood $U$ of a uniform right vertex has expected squared size at least $\alpha^2g^2$ and expected bad pair count at most $\eta g^2$. Choose $U$ with $|U|^2-32\,\#\mathrm{bad}(U)\ge\alpha^2g^2/2$. Discard vertices with more than $|U|/4$ bad partners in $U$. The remainder $X$ has size $\gg\alpha g$. Every two members have at least $|U|/2$ intermediate left vertices good with both. Hence they are linked by $\gg\alpha^5g^3$ walks of length four. Fix one endpoint pair per difference in $X-X$. The four edge labels recover the walk from its initial vertex and their alternating sum determines the difference. Thus $|X-X|\ll g\alpha^{-9}$.

For completeness minimize $\lambda=|Y-X|/|Y|$ over nonempty $Y\subset X$ allowing equality. Then $|Y-X+C|\le\lambda|Y+C|$ by adding translates one by one. If $Z\subseteq Y$ is the part already covered in the new translate, at most $|Y-X|-|Z-X|\le\lambda(|Y|-|Z|)$ new points enter the expanded union. Taking $C=-X$ gives $|Y-X-X|\le\lambda^2|Y|$. Fix $d=s_d-t_d$ for each $d\in2X-2X$ with $s_d,t_d\in X+X$. The injection $(d,y)\mapsto(y-t_d,y-s_d)$ gives
$$
 |2X-2X|\le\lambda^4|Y|\ll g K^{40}.
$$

Put $P=8|2X-2X|$. For uniform real $\xi\in[0,1)$, each nonzero $d$ in this difference set has probability $4/P$ of satisfying $\|d\xi\|\le2/P$. Choose $\xi$ avoiding all these events. The map $x\mapsto\lfloor P\{\xi x\}\rfloor$ is injective on $X$ and reflects every midpoint equation, since rounding an exact image midpoint gives original defect of norm below $2/P$ after multiplication by $\xi$. Hence the image is $k$-free by consecutive midpoint equations and $r_k(P)\ge |X|$.

If $2P>n$, the desired $D\ll K^{42}$ already follows. Otherwise separated products with base $2P$ give $g\ge |X|r_k(\lfloor n/(2P)\rfloor)$, since the low digits have second differences of magnitude below $2P$. The elementary bound $r_k(u)\gg\sqrt u$ follows from ternary digits zero and one. Consequently $g\gg(g/K)\sqrt{n/(gK^{40})}$ as required.

**Cutoff.** Take $W=\lfloor n/L^4\rfloor$. The same separated product gives $r_k(W)/g\ll L^{-4+o(1)}$ by the digit lower bound $r_k(u)\ge u^{1-o(1)}$ used in DS. The first-three-sites argument works for every $k$, since the remaining sites are forced. It bounds the contribution at penalty $n/(g^2L^2)$ by $O(gL^{-2+o(1)})$. For $k\ge4$ use the smaller of the two average edge bounds for the same competitors. Its product with the extra penalty $nD^{1/42}/(g^2L^6)$ is $O(g/L^2)$ by the energy estimate. This proves the displayed cutoff without requiring a quantitative lower bound on $D$.

[Finite check](../erdos142-binary-join/shift_tail.py) · [Output](../erdos142-binary-join/shift_tail.log) verifies the two shift counts on 46,644 free-set and window instances.

### A direct upper test for joining via crossing progressions only

Fix $N=2n$, $g=r_k(n)$, $r=r_k(N)$ and $G=2g-r$. Partition into the two halves or the two parity rows. Allow sets free within each row. One may also require both conditions simultaneously **only if** the largest allowed size is still $2g$. For the individual partitions this size follows by taking independent row maxima. All globally free sets are allowed. Write $e(Y)$ for the number of progressions in an allowed set, necessarily crossing. At $0<p<1$ take any maximizing set
$$
 Y_p\in\arg\max_Y (|Y|-p e(Y)),\qquad P_p=p e(Y_p).
$$
Use measurable tie rules. For fixed $c>0$ replace $Y_p$ by any allowed $Z_p$ subject to
$$
 \int_0^1 (|Y_p|-|Z_p|)\,\frac{dp}{p}
 \le c\int_0^1 P_p\,\frac{dp}{p}.
$$
Assume absolute integrability of the size change. Pointwise loss at most $cP_p$ with no size increases is sufficient. The budget can be pooled across prices. Then
$$
 \boxed{\quad G\le e^c\int_0^1 e(Z_p)\,dp.\quad}
$$
The exponential here is the ordinary exponential function. Thus the infimum of the residual integral lies between $\exp(-c)G$ and $G$. This is the bounded-score version of the earlier high-degree deletion comparison, with a finite endpoint at zero penalty. It gives an upper test for the actual rank loss, independent of the global pair cost in (259).

**Proof.** Write $F(x)$ for the winning score at $p=\exp(-x)$. It equals $r$ for $x\le0$ by deleting one point per progression, and tends to $2g$ as $x\to\infty$. Its almost-everywhere derivative is $P_p$ by the finite envelope. Thus $\int_0^1 e(Y_p)\,dp=G$. Testing $Z_p$ at $x-c$ yields
$$
 F(x)-F(x-c)\le |Y_p|-|Z_p|-P_p+\exp(c)p e(Z_p).
$$
Integrating for $x\ge0$ gives $cG$ on the left by telescoping, and at most $(c-1)G+\exp(c)\int_0^1 e(Z_p)\,dp$ on the right. This proves the claim, including the full high-price tail.

**A version without replacement search.** For $c\ge1$ repeatedly delete a site of current degree at least $1/(cp)$ until none remains. At most $cP_p$ sites are used, since the removed edges are disjoint as batches. Let $T_c(p)$ be the minimum residual edge count over all such orders and all tied winners. This finite choice has a measurable rule. Then
$$
 \int_0^1 T_c(p)\,dp\le G\le\exp(c)\int_0^{1/c} T_c(p)\,dp.
$$
Above $1/c$ the deletion removes every edge. Also $T_c(p)\le {2g\choose2}$ by the two endpoints of each progression. Thus $p<1/(g(\log\log N)^2)$ contributes only $O(g/(\log\log N)^2)$ for fixed $c$. On a B1 sequence with $G\gg g/\log\log N$, there must be a price in the remaining interval with $pT_c(p)\gg_c G/\log g$ (with the sequence constant understood). This follows by integrating against $dp/p$. The same necessary condition holds for each partition separately, possibly at different prices.

The missing arithmetic input is an upper estimate $o(g/\log\log N)$ on the residual integral for one partition along selected lengths. The test does not license truncation at inverse polylogarithmic penalty. That would discard much of the interval still requiring control.

[Exact integration check](../erdos142-binary-join/join_integral.py) · [Output](../erdos142-binary-join/join_integral.log) enumerates both partitions for $2\le n\le7$, $3\le k\le5$, and $c=1,2,3$. It uses unrestricted allowed replacements minimizing the edge count under the pointwise size budget. All integration breakpoints and areas use rational arithmetic, with a floating comparison for the exponential factor.

### Moving past the near-equality case in BS

Use the modified selection of BS.2 with the same $a,\alpha,\gamma,c,B,M,T,h,\omega$ as in BQ.1. Write
$$
 d_q=\omega\log q,\qquad \lambda=\frac{\alpha\gamma}{2(1+\alpha)},\qquad
 \theta=\frac{\lambda}{1-\lambda},\qquad e=\theta d_2/2 .
$$
There is a choice $Y\in\{N,\lceil N/2\rceil\}$ retaining the full score excess $\log(C_{H(Y)}(Y)/r_k(Y))\ge B-o(1)$ and the outside density bound (310) relative to $Y$. For each **fixed** integer $q\ge2$,
$$
 \log\frac{\rho(\lceil Y/q\rceil)}{\rho(Y)}
 \ \ge\ d_q+\theta\min\{d_q-d_2/2,\ \max(d_q-d_2,d_2/2)\}-o(1/\log T).
$$
In particular the halving gain is at least $(1+\theta/2)d_2$ to first order. The statement uses a new choice of length. It does not exclude near equality at the original maximizer or assert that the child maximizes the BQ functional.

**Proof.** Use $z=(k-1)(2^\omega-1)$ from BS.2. At each length $y$, $E_y=\log(F_y(z)/r_k(y))$ lies in $[0,d_2]$ by the disjoint-edge slope cap (322). For every eligible subdivision $j$ with $n_j=\lceil N/j\rceil>M/T$, discard the other nonnegative terms in (324) and (311). This gives
$$
 R_j\ge\lambda D_j(x_*)=\lambda(d_j+R_j+E_{n_j}-E_N),
 \qquad R_j\ge\theta(d_j-d_2).
$$
Here $R_j=\log(jr_k(n_j)/r_k(N))-d_j$. The same single price is used for all $j$.

Stay at $N$ if $n_2\le M/T$ or $R_2\ge e$. In the first case all subdivisions are outside. In the second case the excess at each inside subdivision is at least $\theta(d_q-d_2)$ and at halving at least $e$. For $q\ge3$, $d_q-d_2\ge d_2/2$ since $3^2>2^3$.

Otherwise choose $Y=n_2$. For $n_{2q}>M/T$ the ceiling identity gives
$$
 \log\frac{q r_k(\lceil Y/q\rceil)}{r_k(Y)}-d_q
 =R_{2q}-R_2\ge\theta d_q-e .
$$
The child retains the score because $2C_h(Y)\ge C_h(N)$ by restriction, $H(Y)/h=1+o(1)$ by the BQ displacement bound, and $\log(2r_k(Y)/r_k(N))<d_2+e=o(1)$. For price transfer use $C_{v'}\ge(v'/v)^{1/(k-1)} C_v$ for $v'\le v$ by independent thinning. The log density at the child differs from the parent's by at most $d_2+e+O(1/N)$, so (310) still gives $B-o(1)$ for every outside scale. This fixed positive margin suffices for any fixed $q$. Finally rounding the inside rank ratios to density ratios costs $O(q/Y)$. Taking the weaker of the two inside bounds gives the claim.

**Scope.** This removes the need to analyze the saturated induced matching in (326) when seeking just a strict improvement at the selected halving. The improvement remains of order $1/\log T$. Indeed even $(1+\theta)c<\log a$ by the parameter restrictions, so this does not beat every choice of the original slope. Its use is with the fixed BS parameters and score margin. It supplies neither the vanishing loss in B2 nor the upper inequality (259).

### Only a linear conflict cost for adaptive site payments

Under the hypotheses of the unnormalized exchange below put $D=1+D_0$. One can choose a single priority deletion for which the same support exponent holds after any
$$
 H_{\rm lin}=\left\lfloor\frac{b}{16DK^r}\right\rfloor
$$
additional sites and any $mg$ global pairs. More precisely one may pay any set $E$ satisfying $\sum_{x\in E}(1+\deg x)\le b/(16K^r)$, with degree in the BF conflict graph before deletion. In particular isolated sites incur no conflict factor. This conclusion holds simultaneously for all the prescribed tests. It replaces the cubic priority loss below by a linear loss.

**Proof.** At each good modulus take the weight systems of total one constructed below before the priority step. For each test, individual weights are at most $w$ and site loads at most $u=2K^r/b$. At fixed height a pair occurs in at most six supports, since its two ordered positions and defect sign determine the third site, with endpoint symmetry. Discard every support having two sites within conflict distance two. At most $6gD^2$ supports are discarded per test, of total weight $o(1)$ since $w=n^{-2+\rho+o(1)}$ and $\rho<1$.

Write $d_x=1+\deg x$. Retain sites first in their closed neighborhoods under independent continuous uniform priorities. Multiply the weight of each surviving support by the product of its three $d_x$ values. Its three neighborhoods are disjoint, so its expected reweighted contribution equals its old weight.

For a fixed site $x$, temporarily ignore its own retention indicator and its factor $d_x$ in all incident rows. Let $Z_x$ be the sum of the resulting contributions, testing retention of just the other two sites. Its expectation is at most $u$. Changing priority at $v$ affects this sum by at most
$$
 c_v=D^2\sum_{W\ni x:\,(W\setminus\{x\})\cap N[v]\ne\varnothing} w_W ,
$$
where $N[v]$ is the closed neighborhood and $w_W$ the preselection weight. Thus $\max c_v\le6D^3w$ by the pair bound and $\sum c_v\le2D^3u$ by counting each row. Hence
$$
 \Pr(Z_x>2u)\le\exp(-u/(24D^6w)).
$$
Indeed revealing priorities one at a time gives centered conditional expectation increments bounded in absolute value by $c_v$. By convexity the conditional exponential moment at parameter $t$ is at most $\cosh(tc_v)\le\exp(t^2c_v^2/2)$. Multiply and optimize in $t$. The exponent magnitude is $n^{1-\rho-o(1)}$ or larger, so the bound holds outside a negligible exceptional event even after union over all sites and tests.

For the full reweighted mass, changing one priority costs at most $D^4u$, with sum of bounds at most $3D^4$. The same argument gives mass at least $3/4$ simultaneously in every test with probability tending to one. Fix such an ordering satisfying both estimates. Actual load at $x$ is at most $2d_xu$. The allowed local payments cost at most $1/4$ in weight, while global pairs cost at most $6mgD^3w=o(1)$. At least $1/3$ weight remains, giving at least $1/(3D^3w)$ distinct supports and by greedy selection at least $1/(18Du)$ disjoint ones.

**Tradeoff.** The proof below works also with any integer $1\le r\le\lceil\log_2\sqrt{\log n}\rceil$ and $K=1000rn/b$. In this case use $w=n^{-1-(1-\rho)(1-2^{-r})+o(1)}$ in the preceding estimates, still giving polynomial growth of $u/w$. Thus one round alone guarantees order $b^2/(Dn)$ adaptive sites and $n^{1+(1-\rho)/2-o(1)}$ surviving supports. Even with $D=1$ the ratio of this budget to $s$ tends to zero. Concentration during the exchange itself remains unresolved.

[Priority check](../erdos142-binary-join/priority_load.py) · [Output](../erdos142-binary-join/priority_load.log) enumerates all 362,880 orders on a nine-site path and checks unconditional and conditional mean weights. The concentration bounds use the analytic argument above.

### Nearly quadratic counts survive adaptive payments

Under the triple B1 assumptions of DV, fix $0\le\rho<1$. Prescribe at most $n^\rho$ masks per index of size at most $s$, before seeing the modulus. For all but $o(Q)$ admissible moduli, one common representative-preserving BF deletion leaves the following property simultaneously for every index and prescribed mask. Even after seeing the modulus and deletion, one may remove **any** $H_*$ further sites and pay any $mg$ global pairs. At least $n^{2-\rho-o(1)}$ distinct supports still avoid all payments, including a disjoint family of size $n^{1-o(1)}$. In particular the empty mask gives nearly quadratic counts after adaptive payments throughout the list.

Use the notation of DT and DW and set
$$
 b=\lfloor\delta g/4\rfloor,\quad r=\lceil\log_2\sqrt{\log n}\rceil,\quad
 K=1000rn/b,\quad \eta=[3(1+D_0)]^{-3},\qquad
 H_*=\left\lfloor\frac{\eta b}{32K^r}\right\rfloor .
$$
Here $K^{O(r)}=n^{o(1)}$ by the digit lower bound and $D_0=n^{o(1)}$. This improves the support exponent and range of simultaneous tests in the preceding exchange argument, at a smaller adaptive budget than DW. In particular $H_*/s=o(1)$.

**An unnormalized exchange.** Fix one test and any $J$ good moduli with $J\ge n^\gamma$ for some fixed $\gamma>0$. Use the disjoint lists of DV.2. Run the endpoint exchange described below for $r$ rounds without renormalizing. Let $U_i$ bound mass at a fixed modulus and site and $B_i$ mass at a fixed ordered row after round $i$. The total mass incident to any site over *all* moduli never exceeds $1/b$. Indeed recombining within a group preserves the moved marginal and the stationary pair marginal, and discarding rows only decreases total occurrence weights. Initially $U_0=B_0=1/(Jb)$.

Use heavy threshold $32r\sqrt{B_i/b}$ and drop groups below mass $1/(48rn)$. The heavy-pair calculation below with global center mass $1/b$ loses at most $1/(16r)$, and small groups cost at most $1/(16r)$. The moved endpoint keeps its marginal. At a given target modulus each group supplies at most $2U_i$ target mass. Summing stationary occurrences over groups gives at most $1/b$ for any site. Consequently
$$
 U_{i+1}\le U_i(1+96rn/b),\qquad
 B_{i+1}\le 1536 r^2 n U_i\sqrt{B_i/b}.
$$
These inequalities before repeated-site removal imply by induction
$$
 U_i\le K^i/(Jb),\qquad B_i\le K^{2i+4}J^{-1+2^{-i}}/(Jb).
$$
Indeed $1536r^2 n/b\le K^2$. At most $6Jn$ repeated-site rows occur per round, so their combined loss over positive rounds is at most $6rnK^{2r+4}/(b\sqrt J)=o(1)$. Thus at least half the mass survives.

Some modulus has mass at least $1/(2J)$. Restrict to it, aggregate orders into supports and multiply by $2J$. We obtain weight at least one with site load at most $u=2K^r/b$ and individual support weight at most
$$
 w=12K^{2r+4}/(bJ^{1-2^{-r}}).
$$
For the simultaneous assertion choose $J=\lfloor Q/(mn^\rho\log n)\rfloor=n^{1-\rho-o(1)}$. Fewer than $J$ good moduli can lack such weights for this test, by applying the argument to the exceptions. Union over all tests costs $o(Q)$. At each remaining modulus truncate each weight system to total one.

**One deletion for all tests.** Remove incompatible supports from each system. Their weight is $O(gD_0w)=o(1)$ by DV.2. The DT.3 random priority rule retains expected weight at least $\eta(1-o(1))$ per test. Its variance is at most $3(1+D_0)^2u$, since for each support only supports meeting the distance-two neighborhoods of its three sites can have dependent indicators. Thus failure to retain $\eta/2$ has probability $n^{-1+o(1)}$. Since $\rho<1$, a single ordering works for all tests.

Additional sites cost at most $H_*u\le\eta/16$ in weight. Global pairs cost at most $3mgw=o(\eta)$ by BF.2 at each tested height. The remaining weight exceeds $\eta/4$, giving at least $\eta/(4w)$ supports and, by greedy disjoint selection, at least $\eta/(12u)$ disjoint ones. This last step is uniform over all adaptive choices.

[Exact rational check](../erdos142-binary-join/adaptive.py) · [Output](../erdos142-binary-join/adaptive.log) verifies nonincrease of global site loads and the local marginal inequality through three rounds using the fixed thresholds of the next section. The growing-round estimates above are analytic. Closing (259) still requires control at the original cap or a separate upper-bound argument.

### Iterating DV gives nearly quadratic support counts simultaneously

Assume the triple B1 gap at the first halving, with the common trim and parameters of DV. For any fixed $0\le\rho<1/2$, prescribe at most $n^\rho$ masks of size at most $s$ per odd index $t<2m$, independently of the output modulus. For all but $o(Q)$ admissible moduli one common representative-preserving BF deletion of $o(\delta g)$ sites leaves, at every index and outside each prescribed mask, at least
$$
 n^{2-\rho-o(1)}
$$
distinct supports. This holds also with $n^{o(1)}$ masks and exponent $2-o(1)$. In particular the empty-mask result applies to the entire list at once. This strengthens (568) for the stated mask counts. It does not apply to arbitrary masks chosen after the modulus.

**Exchange lemma.** Fix one index and mask. Take any $J\ge n^\gamma$ good base moduli of DV.2, for fixed $\gamma>0$. Each has $b=n^{1-o(1)}$ site-disjoint triples avoiding the common mask. Count outputs before imposing separation, in the common trimmed source outside that mask. We claim that some modulus has at least $n^{1+\gamma-\epsilon}$ supports for every fixed $\epsilon>0$ and sufficiently large $n$.

Start with the uniform distribution on these $Jb$ entries $(q,x,y,z)$ of distinct sites with $|x+z-2y|=tq$. Maintain bounds $U$ on the probability of any fixed modulus and incident site, and $B$ on the probability of any ordered entry. Initially $U=B=1/(Jb)$. We will keep $U\le n^{-1+o(1)}/J$ and improve $B\le n^{-1-\alpha+o(1)}/J$ from $\alpha=0$ to $(\gamma+\alpha)/2$ in one round.

Call a center-endpoint pair heavy if its total probability across all moduli exceeds $T=16\sqrt{JUB}$, counting either endpoint. With $d_y$ heavy partners at center $y$ we have $\sum_y d_y\le2/T$. The mass with both partners heavy is at most
$$
 \sum_y\min(JU,d_y^2 B)\le\sqrt{JUB}\sum_y d_y\le1/8,
$$
since ordered sites determine the modulus. Discard this mass and orient each remaining row so $(y,z)$ is light. Group by $a=2y-z$, discarding groups of mass below $1/(24n)$, costing at most $1/8$ across at most $3n$ groups.

Inside each surviving group of mass $w_a$ combine two entries independently with product mass divided by $w_a$. Keep $(q,x)$ from the first and $(y,z)$ from the second. The defect is preserved because $|x-a|=tq$. The total mass before removing repetitions is at least $3/4$. Each ordered output has mass at most $24nUT$ since the first marginal is at most $U$ and the second at most $T$. This is at most $n^{-1-(\gamma+\alpha)/2+o(1)}/J$. There are $O(Jn)$ repeated-site outputs by the defect equation, so discarding these loses $o(1)$.

For the new site bound the first endpoint retains marginal at most $U$ before normalization. For a stationary site in either position the second input mass summed over groups is at most $JU$. Within each group the first input at prescribed $q$ has at most two choices of $x=a\pm tq$, hence mass at most $2U$. Thus the new incident-site marginal is at most $U+48nJU^2$ before normalization. Renormalizing by at most two preserves the required scale for any fixed number of rounds. No new sites enter the mask, and no uniformity of the modulus marginal is needed.

After $r$ rounds $\alpha=\gamma(1-2^{-r})$. Some modulus has mass at least $1/J$. Each support has at most six orders. Taking $r$ fixed sufficiently large proves the claim.

**Simultaneous conclusion.** For any small fixed $\epsilon>0$ take $\gamma=1-\rho-\epsilon$. Applied to the set of deficient moduli itself, the lemma shows that fewer than $n^\gamma$ good moduli per test have fewer than $n^{2-\rho-2\epsilon}$ supports. There are at most $n^{\rho+o(1)}$ tests, so the union costs $o(Q)$ since $Q=n^{1-o(1)}$. As in DV.2 discard incompatible supports, costing $O(gD_0)=n^{1+o(1)}$ per test. The DT.3 priority rule retains an expected $n^{-o(1)}$ fraction and has variance at most $18Wg(1+D_0)^2$ for $W$ compatible supports. Failure to retain half the expectation therefore has probability at most $n^{-1+\rho+2\epsilon+o(1)}$ per test. The union bound works for $2\rho+2\epsilon<1$. One ordering suffices, with deletions confined to the small conflict set. Letting $\epsilon$ tend to zero sufficiently slowly gives the stated exponents.

**Implication for the counting strategy.** For triples each support gives at least one distinct physical triple in the ordinary lift. Thus for these representative choices even one height exceeds the proposed small total $O(M\delta g)$ for $M=m=n^{o(1)}$. A uniform upper bound of that scale for every such remainder would already contradict B1. This does not preclude a specially chosen different remainder or a cheap adaptive cover. The count alone forces only $n^{1-o(1)}$ local sites after $mg$ global payments, without the constant needed at the cap.

[Finite exchange check](../erdos142-binary-join/exchange.py) · [Output](../erdos142-binary-join/exchange.log) exercises three rounds with rational masses on disjoint starting lists. It checks the defect and atom bound, independently of the asymptotic rank assumption.

### Matching shared midpoints at lengths nine and ten

For $k=9,10$ let $R$ range over maximal physical runs of length $k+t_R\ge k$ at positive strides and listed heights. In the ordinary lifts $0\le t_R\le k-2$. With $S=2k-8$ and $V,\tau$ as below,
$$
 S\tau\le V+2\sum_R(t_R-4)_+.
$$
In particular the sharp coefficient $1/S$ holds whenever all runs have length at most $k+4$. For $4\le k\le6$ the same coefficient (with $S=k-2$) holds without restriction since only consecutive triples occur and they belong to unique runs at their own stride.

**Proof.** At lengths nine and ten the allowed index gaps are one and three. A run contributes $S+2t_R$ triples before deduplication. A physical triple of step $T$ belongs to at most two runs, one at $T$ and one at $T/3$, since the starting site fixes the stride row and its maximal occupied interval. Join the two runs for every duplicate whose midpoint is in both cores. The core consists of indices $t_R$ through $k-1$, common to every length-$k$ window. This graph is bipartite by parity of the exponent of three in the stride. Retain parallel edges for counting.

Take a maximum matching of size $m$. One deletion at the indicated midpoint covers both matched runs. One core deletion suffices per remaining run, giving $\tau\le \#\{R\}-m$. There is a vertex cover of size $m$ by the bipartite matching theorem. Explicitly, follow alternating paths from unmatched left vertices, using unmatched edges forward and matched edges backward. The unreached left and reached right vertices cover every edge and select exactly one endpoint per matched edge, since no unmatched right vertex is reached.

Charge all duplicates incident to this cover to a covering vertex, including duplicates omitted from the graph. These charges total at most $Sm+2\sum_{R\ {\rm in\ cover}}t_R$. Each remaining duplicate misses the core at some endpoint. Charge it there. At gap $a$ the possible midpoint indices range from $a$ to $k+t_R-1-a$, so at most $2(t_R-a)_+$ lie outside the core. Hence a vertex outside the cover receives at most
$$
 2(t_R-1)_++2(t_R-3)_+\le 2t_R+2(t_R-4)_+.
$$
Subtracting the charges from the triple count with multiplicities proves the bound.

[Matching check](../erdos142-binary-join/core.py) · [Output](../erdos142-binary-join/core.log) checks 266 synthetic families of runs filtered to the allowed lengths, with 3,155 duplicate triples including 1,805 missing a core. These families test the combinatorial argument independently of optimizer status. The long-run error remains, and the estimate supplies no uniform optimizer upper bound on $V$.

### Exact endpoint accounting and a penalty for repeated sites

Use $S,V,\tau$ from the midpoint calculation below. Let $k\ge4$ and take a prime $k/2<p\le k$. Group maximal physical runs of length at least $k$ by height and by $v=\nu_p(D)$ for physical stride $D$. Let $X$ be the sum of the sizes of the site unions in these groups. Put $J=\sum_R |R|-X$, counting repeated incidences in the groups. Write $\mu=2S/k$ and $\beta=1+\mu-\lceil\mu\rceil$, so $0<\beta\le1$. Then
$$
 2V\ge\mu X+\beta J,\qquad
 \tau\le X/p\le\frac{k}{pS}\left(V-\frac{\beta J}{2}\right).
$$
For $k$ a power of two one can instead use one group per height and replace $p$ in the denominator by $k$, since all physical strides are odd. Thus for prime lengths and powers of two the coefficient of $V$ is exactly $1/S$, sharp by the single-word example below. The prime case $k=3$ follows separately from $\tau\le V$. For other lengths this removes the loss from rounding the endpoint degree down to its minimum, but the ratio $k/p$ remains.

**Proof.** All triples from a group have physical stride $aD$ with $a$ odd and $2a<k$, hence valuation $v$. Distinct groups have disjoint triples. Within each group insert runs in decreasing order of stride. Equal-stride runs are disjoint. Consider a run of length $L\ge k$ and number its sites from zero. Let $b_i$ be the number of eligible triples in the run with outer endpoint $i$. Each fits in a length-$k$ window. With $A=|I|$,
$$
 b_i=\min(A,\lfloor(i+2)/4\rfloor)+
     \min(A,\lfloor(L+1-i)/4\rfloor),\qquad
 \sum_i b_i=2S+2A(L-k)\ge\mu L .
$$
We need $\sum_i\min(b_i,\lceil\mu\rceil)\ge\mu L$. Before truncation the floor sums differ by at most one, so clipping at $\lceil\mu\rceil$ preserves the required lower bound on their average. If $k\le4A$ then $\mu=2A(k-2A)/k\le A$ and truncation cannot affect this clipped sum.

For $k=4A+1,4A+2$ the ceiling is $A+1$. At $L=k$ no truncation is needed. For $L\ge4A+3$ the four extreme sites $0,1,L-2,L-1$ have degree $A$. Every interior site has both summands positive, so truncation there cannot reduce the clipped sum. At $L=4A+3$ the sites with $i\bmod4$ equal to $0,2,3$ have untruncated degree $A+1$, giving at least $2A+1$ interior sites of that degree (the indices $2,3,4,\ldots,4A$ excluding residue one). The same lower count persists at $L=4A+4$ by monotonicity. This suffices since $(4A+4)A/(2A+1)\le2A+1$ and $\mu-A\le A/(2A+1)$. For $L\ge4A+5$ every interior site reaches the ceiling and $L-4\ge L/2$. Finally at $L=4A+2$ the untruncated floor sums are already at most $A+1$ and no truncation occurs.

At a new site all $b_i$ endpoint incidences are new. At a previously used site at least one is new, since a gap-one triple with this endpoint exists for $k\ge4$ and its step $D$ is smaller than every step of triples previously seen there. Replacing the clipped degree by one at an old site costs at most $\lceil\mu\rceil-1=\mu-\beta$. Thus with $j$ old sites the increment in twice the triple count is at least $\mu(L-j)+\beta j$. Sum and apply the digit deletion below. In the power-of-two case each window visits all residues modulo $k$.

[Increment checks](../erdos142-binary-join/endpoint_union.py) · [Output](../erdos142-binary-join/endpoint_union.log) test 198 families with 81,711 repeated site incidences. At B1 this forces $V\ge (1-o_n(1))p\mu M\delta g+\beta J/2$. It does not give the needed upper bound for genuine optimizers.

### A sharp leading constant for deletion from distinct triples

Keep the ordinary lifts, odd index gaps $I$, triple count $V$, and deletion number $\tau$ defined below. For $k\ge4$ and any prime $p\le k$ define
$$
 m_{k,p}=\min_{0\le i<k}\sum_{a\in I,\ p\nmid a}
 \big({\bf1}_{i\ge2a}+{\bf1}_{i+2a<k}\big).
$$
Let $V_p$ count the distinct physical triples sampled with at least one such allowed gap. Then
$$
 \tau\le\frac{2V_p}{p\,m_{k,p}}\le\frac{2V}{p\,m_{k,p}}.
$$
The denominator is positive by gap one. For $k=3$ use $\tau\le V$ directly. This removes the logarithmic loss of the sampling argument below in the large-$k$ leading term. At any fixed $k$ one may take the best of the available bounds.

**Digit proof.** Work at a single height. Group all physical $k$-term progressions by $v=\nu_p(D)$ for their positive stride $D$. Let $X_v$ be the union of their physical sites. The digit $\lfloor x/p^v\rfloor\bmod p$ advances by the nonzero residue $D/p^v$ along each progression. Hence all $p$ digits occur. Delete the least populated digit class of $X_v$, paying at most $|X_v|/p$, then take the union over groups.

Each site of $X_v$ belongs to a witnessing progression. At its position $i$ it is an outer endpoint of at least $m_{k,p}$ distinct allowed triples within that progression. Every such triple has physical step $aD$ of valuation exactly $v$. Thus an endpoint incidence can be counted in just one group, even when the triple has several representations. Counting its two endpoints gives $m_{k,p}\sum_v|X_v|\le2V_p$ with the count restricted to this height. Summation proves the bound. The digit argument itself works for arbitrary finite families of progressions.

**Consequence.** For $p>k/2$ no gap is excluded. The two endpoint counts at $i$ are $\lfloor(i+2)/4\rfloor$ and $\lfloor(k+1-i)/4\rfloor$, so $m_{k,p}=k/4+O(1)$. The [prime number theorem](https://mathworld.wolfram.com/PrimeNumberTheorem.html) gives a prime $p\le k$ with $p/k\to1$ as $k$ grows, by comparing the prime counts at $k$ and $(1-\epsilon)k$ for fixed $\epsilon>0$. Since $S=\sum_{a\in I}(k-2a)\sim k^2/8$, this gives $\tau\le(1+o_k(1))V/S$. At the original B1 gap for fixed $k\ge4$ the explicit necessary condition is
$$
 V_p\ge (1-o_n(1))\,p\,m_{k,p}\,M\delta g .
$$
The two limits are separate. A bound on $V_p$ for genuine optimizers is still needed.

**Sharpness for free sources.** Take one odd height $h>6k$ and $Y$ consisting of the $k$ integers $(h+i-h((h+i)\bmod2))/2$ for $0\le i<k$. The lift consists of the central interval $[h,h+k-1]$ and satellites in $[0,k-1]$ and $[2h,2h+k-1]$, each satellite containing fewer than $k$ sites. A progression meeting two clusters has step at least $h-k+1$ and span at least $(k-1)(h-k+1)>2h+k-1$ for $k\ge4$. Hence the central interval supplies the only progression, and the source is free since a source progression would give an even-step lift. Thus $\tau=1$ and $V=S$. This proves leading-constant sharpness for the unrestricted free-source bound, without any claim of optimizer status.

[Digit checks](../erdos142-binary-join/digit_cover.py) · [Output](../erdos142-binary-join/digit_cover.log) test 352 odd-stride families and 88 single-progression instances. In the latter the literal digit rule pays $\lfloor k/p\rfloor$, while the optimum is one.

### Direct deletion by sampling physical midpoints

In the ordinary lifts below let $\tau$ be the sum over heights of the minimum numbers of physical deletions. Put $I=\{a\ge1:a\text{ odd},\,2a<k\}$, $A=|I|$, $S=\sum_{a\in I}(k-2a)$. Let $V$ count distinct physical triples (height included) sampled at index gaps in $I$ inside actual physical $k$-term progressions. Let $U$ count those obtained with gap one, and $C$ count maximal physical runs of length at least $k$ across all heights and positive strides. Then
$$
 C\le U/(k-2),\qquad U\le V\le\sum_T R_T,\qquad
 \tau\le\min\{C,\ \lambda V/S+4e^{-3/4}e^{-\lambda}C\}
 \quad(\lambda\ge0).
$$
In particular, putting $c=4e^{-3/4}$ and $\lambda=\log(cS/(k-2))$ gives the B1 necessary condition
$$
 V\ \ge\ \frac{(2-o(1))M\delta g\,S}{1+\log(cS/(k-2))}.
$$
Here $S\sim k^2/8$ as $k$ grows. This replaces the divisor $k$ in the disjoint selection bound below by a logarithmic factor. These are finite deletion estimates before applying the fixed-$k$ B1 lower bound.

**Proof.** Each physical triple determines its outer source pair, which recovers the entire triple by the uniqueness argument below. A consecutive physical triple belongs to one maximal run at its own stride. Each run of length $k+t$ contributes $k+t-2$ consecutive triples. Its two rows are ordinary source progressions, so $0\le t\le k-2$. One central deletion hits all its windows.

Mark each of the $V$ triples independently with probability $1-e^{-\lambda/S}$ and delete each marked midpoint once. Pay one additional central deletion for each run still containing an unhit window. Fix one run, numbered from zero. For this run use only triples with index gap $a\in I$ contained in the run. Every such triple fits some length-$k$ window since its span is at most $k-1$. All triples used within the run are distinct across choices of center and gap.

For the window starting at $j$ the number of these triples with midpoint in the window is
$$
 S+\sum_{a\in I}\big(\min(j,a)+\min(t-j,a)\big)\ \ge\ S+E,
 \qquad E=\sum_{a\in I}\min(t,a).
$$
This follows by intersecting the center interval $[a,k+t-1-a]$ with the window. The first window misses all marks with probability at most $e^{-\lambda(1+E/S)}$. For $j>0$ to be the first miss, a mark must occur at center $j-1$ in addition to the absence of marks in the window. These involve disjoint triples, and there are at most $A$ choices at that center. Hence the chance of any miss is at most
$$
 e^{-\lambda}(1+u)e^{-\lambda E/S},\qquad u=\lambda tA/S .
$$
Since $k-2\le4A$ and $a\le k-2$, we have $E\ge t\sum_{a\in I}a/(k-2)=tA^2/(k-2)\ge tA/4$. Maximizing $(1+u)e^{-u/4}$ at $u=3$ gives the stated constant. Linearity of expectation needs no independence between runs. The expected mark count is at most $\lambda V/S$, proving the bound.

[Run survival check](../erdos142-binary-join/stride_round.py) · [Output](../erdos142-binary-join/stride_round.log) compares the probability estimate with a recurrence for the trailing number of unhit sites in 450 cases. The argument still needs an upper bound on distinct extendible triples for a genuine optimizer. It gives no such asymptotic estimate by itself.

### Joint constraints across physical strides from odd subdivisions

Use the ordinary two-copy lifts of the common trimmed source $Y$ below, with height list $H$ of size $M$. For positive odd $T$ put
$$
 R_T=\#\{x:x,x+T\in Y,\ \exists y\in Y,\ |2x+T-2y|\in H\}.
$$
In each height independently take a maximal family of physically disjoint $k$-term progressions. Let $p_D$ count selected progressions of physical stride $D$ over all heights. For every fixed $k\ge3$,
$$
 \sum_D p_D\ge(2-o(1))M\delta g/k,\qquad
 \sum_{\substack{a\mid T\\2a<k}}(k-2a)p_{T/a}\le R_T .
$$
Only the first bound assumes the B1 gap. The second couples different strides beginning at $k=7$. It applies even when selected words at different heights share sources.

**Proof.** All physical strides are odd. Deleting the selected physical sites kills every progression by maximality, giving the first inequality. In a selected word of step $D$, sample indices $i,i+a,i+2a$ for odd $a$ with $aD=T$. The outer sites have the same row and give sources $x,x+T$. The middle site in the opposite row gives $2x+T-2y=\pm h$. The source $y$ is unique since its residue is fixed modulo the odd separating modulus. The absolute defect recovers the height and its sign recovers the outer row. Thus a repeated charge to $x$ at $T$ would share a physical site at the same height. Disjointness forces the same selected word, and the step and starting position then force the same sample. This proves the joint inequality. The same argument permits nonnegative weights on words of total weight at most one at each physical site per height, for the second inequality.

**A sufficient weighted test.** Let $w_T\ge0$ and require
$$
 \sum_{a\ {\rm odd},\,2a<k}(k-2a)w_{aD}\ge1
$$
for each stride occurring in any lift. Then $\sum_T w_T R_T$ bounds the selection size from above. A bound below $(2-\epsilon)M\delta g/k$ for fixed positive $\epsilon$ would contradict B1. Uniform weights give the necessary total
$$
 \sum_T R_T\ge \left(\sum_{a\ {\rm odd},\,2a<k}(k-2a)\right)(2-o(1))M\delta g/k .
$$
The elementary upper bound by the product of the even and odd source counts remains too large. The weighted criterion is sufficient only. In particular, when $k\le6$ it gives no coupling between different strides.

[Direct checks](../erdos142-binary-join/stride.py) · [Output](../erdos142-binary-join/stride.log) test the counting inequality on 420 small inputs without requiring source freeness for the odd-stride selections. A separate seven-free source realizes equality at $T=3$ with one word of stride one and one of stride three. Consequently replacing the sum by an independently smaller capacity at that stride needs additional hypotheses.

### Odd lengths forbid double use, and even lengths force height changes

Use the column notation below. At each odd stride $D$ write $C_D$ for the physical run count across heights, $B_j(D)$ for the source run count, and $P_D$ for the number of distinct maximal source runs used by columns.

**Odd $k=2l+1\ge5$.** In fact
$$
 2C_D=P_D\le B_l(D),\qquad kC_D\le |Y|.
$$
Thus at the B1 gap $B_l\ge(4-o(1))M\delta g$. The preliminary capacity estimate below leaves one apparent double use. It is impossible.

Indeed two short columns would fill a run of length $2l$, ending the first at $x$ and beginning the second at $x+D$. The physical successor of $x$ and predecessor of $x+D$ both have source residue $x+D/2$ modulo $q_0$. By injectivity they are the same source $y$. The first longer column ends at $y$ and the second begins there. Their union contains $y-lD,\ldots,y,\ldots,y+lD$ at spacing $D$, contradicting freeness. Consequently every column lies in a separate maximal source run. Such runs at fixed stride partition their occupied sites, proving the site bound too.

**Even $k=2l\ge4$.** Join physical runs at stride $D$ by a directed edge whenever the final source of one is the initial source of the other. Let $S_D$ count edges changing height. Then
$$
 P_D=2C_D-\#\{\text{edges}\},\qquad
 P_D+S_D\ge C_D+\lceil C_D/(k-2)\rceil .
$$
In particular the extra term is available without a switch penalty for a single height.

To see this, the only double use allowed below consists of two length-$l$ columns touching at a physical endpoint. Conversely a shared endpoint forces double use, since the columns there are parts of the same maximal source run. Each vertex has at most one incoming and one outgoing edge by uniqueness of predecessor and successor. Every incident physical run has exactly $k$ sites, since a run of at least $k+1$ sites has at least $l+1$ sites in the column containing either specified endpoint.

Along a same-height edge the two copies of the shared source must differ, or the runs would merge. Since $k$ is even, the initial copy label stays constant along a chain of such edges. Therefore the initial sources and the final source of the last run form an ordinary progression with fixed signed step $((k-1)D\pm h)/2$. This step is nonzero by distinctness of sources within a run. A cycle is impossible, and a chain of $k-1$ runs would violate freeness. Removing the height-changing edges thus leaves paths of at most $k-2$ vertices, including isolated vertices. Counting their components gives the inequality.

The [subset check](../erdos142-binary-join/column_capacity.py) now asserts the odd-length bounds. The four observed double uses all occur at length four. These results control overlap at a fixed stride. They leave the number of participating strides and the even-length switch count uncontrolled.

### Two columns per lifted run and the only possible double uses

In the ordinary lift setting below take $k\ge4$, $l=\lfloor k/2\rfloor$. Write $B_j$ for the number of maximal source runs of length at least $j$ at **positive odd** strides. Let $C$ count maximal physical runs of at least $k$ sites over all listed heights. Then
$$
 (2-o(1))M\delta g\le C\le (B_l+B_{k-1})/2,
 \qquad
 C\le\min(B_{l+1},2B_l/3)\quad\text{if }k\text{ is odd}.
$$
Only the lower bound assumes the B1 gap and small trim. The upper bounds hold separately at each odd stride with the corresponding restricted counts.

**Proof.** Fix positive odd physical stride $D$. Each physical run projects to two columns of source stride $D$, each using at least $l$ consecutive sites in a maximal source run. A source site $x$ in this projection has at most one possible successor $y$ across all heights and both copies, since $2(y-x)\equiv D\bmod q_0$ and the projection is injective modulo the odd modulus. Moreover $D-2(y-x)=\pm h$ determines the height and both copy labels. The same holds backwards. Thus a shared directed adjacency forces the same maximal physical run. This argument concerns adjacencies only and permits two different runs to touch at a single source site.

A source edge $(x,x+D)$ in a column determines its intervening physical neighbor by the successor rule. It therefore cannot recur in another column, even in the other column of the same run, since the copy at $x$ is fixed. Hence column intervals in any one maximal source run can intersect only at endpoints. A shared site must be the final physical site of one run and the initial physical site of the other, since otherwise a predecessor or successor is shared. Within one physical run repeated source sites are impossible here by the BF order bound and the length limit $2(k-1)$ below.

For $k=2l$, two columns require at least $2l-1=k-1$ sites, and three require at least $3l-2>k-1$. For $k=2l+1$, a column of exactly $l$ sites is the shorter column of a physical run of length exactly $k$. Every one of its sites has both physical neighbors, so this column is disjoint from every other column in the same source run. Two longer columns need at least $2l+1$ sites even allowing contact. A longer and a shorter need at least $2l+1$ as well. Thus the only possible double use for odd $k$ consists of two disjoint short columns filling a run of length $2l=k-1$.

Every physical run uses two columns. Only source runs of length $k-1$ can supply a second use, proving the first upper bound. For odd $k$ each physical run uses at least one longer column in a singly used source run, giving $C\le B_{l+1}$. There are at most $C$ short columns, hence at most $C/2$ double uses. Now $2C\le B_l+C/2$ gives the claim. The lower bound follows from the single deletion per physical run below.

[Exhaustive subset check](../erdos142-binary-join/column_capacity.py) · [Output](../erdos142-binary-join/column_capacity.log) tests three systems of representatives modulo eleven for $4\le k\le9$, including examples of double use. The check tests the counting bounds directly, without imposing the asymptotic BF cutoff. The remaining gap is to bound how many source runs actually participate on genuine optimizers. These estimates alone do not prove (259).

### Terminal progressions control the cost of overlapping words

Use the common trimmed BF.1 source $Y$ and a list of $M$ distinct odd heights divisible by its separating modulus $q_0$. Write $e_l$ for the number of increasing ordinary $l$-term progressions in $Y$, and $b_l=e_l-e_{l+1}$. Thus $b_l$ counts maximal ordinary runs of at least $l$ sites, summed over positive strides. Assume the BF cutoff exceeds $3k$ and $q_0$ is coprime to six (for the alternating result only oddness is needed).

**Ordinary two-copy lift, $k\ge4$.** Summed over heights, at most $b_{\lfloor k/2\rfloor}$ physical deletions suffice. In particular at a B1 gap with total source trim $o(\delta g)$,
$$
 b_{\lfloor k/2\rfloor}\ \ge\ (2-o(1))M\delta g .
$$
This counts a long ordinary run only once at its stride, regardless of how many windows it contains.

**Terminal injection.** For $q=2,3$ consider source words of $L\ge2q$ sites with gaps repeating a nonconstant binary block of period $q$ on the values $d,d+h$. Require the word to lie in $Y$, without requiring a physical lift. Count up to reversal across all heights, writing $T_{q,L}$ for the count. Each stride over $q$ indices is the same signed integer $D$. It is nonzero since the modular step is nonzero by injectivity, and $q$ is invertible. In particular no word has more than $q(k-1)$ sites by freeness.

An oriented word fails to extend periodically on the right exactly when $x_{L-q}+D$ is absent from $Y$. Its last column ending at $x_{L-q}$ contains $\lfloor L/q\rfloor$ sites spaced by $D$ (indices congruent to $L$ modulo $q$). The resulting directed terminal progression determines the word. Indeed its signed stride divided by $q$ modulo $q_0$ recovers the modular step, the terminal site fixes the origin, injectivity recovers each site and the two gap values determine $h$. There are two directions per maximal ordinary run. Each oriented extendible word has exactly one continuation, so counting both orientations gives
$$
 T_{q,L}-T_{q,L+1}\le b_{\lfloor L/q\rfloor},\qquad
 T_{q,L}\le e_{\lceil L/q\rceil}.
$$
The second bound uses the same recovery from the column starting at index zero, again cancelling the two orientations.

In the ordinary lift $2Y\cup(2Y+h)$ all target progressions of length at least $k$ have odd step by freeness. Every alternating source word lifts uniquely up to reversal by alternating offsets, with signed step $2d+h$. Thus the number of maximal target runs of length at least $k$ is $T_{2,k}-T_{2,k+1}$ summed over heights. Their lengths are at most $2(k-1)$, so the $k$th site of each hits every window. This proves the ordinary claim.

**Random phase lift, $k\ge9$.** For each $q=2,3$ the expected cost of hitting all period-$q$ windows summed over heights is at most
$$
 \sum_{j=1}^{q-1}\left[
 \frac{2 b_{\lfloor L/q\rfloor}}{q^2(L-2q+1)}
 +\frac{2 e_{\lceil (L+1)/q\rceil}}{q(L-2q+1)^2}
 \right]_{L=jk}+o(T_{q,k}).
$$
Here the uniform error is for fixed $k$ as the BF cutoff tends to infinity. One may take the smaller of this and the individual window bill. Other periods still need separate payment.

For each positive physical stride and residue row group consecutive starts of period-$q$ windows. Adjacent starts share at least $q$ gaps, so the patterns agree throughout their union. A group spanning $R$ physical sites costs $\lfloor R/k\rfloor$ deletions by taking every $k$th site. If $C_L$ counts physical period-$q$ windows of length $L\ge k$, the group contributes $(R-L+1)_+$ to $C_L$. Thus the bill is exactly $\sum_{j=1}^{q-1}(C_{jk}-C_{jk+1})$ since $R\le q(k-1)$.

Average by the CM interval calculation below for each length. Pair each oriented extension with its prefix and divide by two, allowing either physical sign. Unextended prefixes cost at most $2/[q^2(L-2q+1)]$ in area by the triangle formulas below. For an extension, the extreme residue classes at the peak stay fixed. Each denominator in the two reciprocal terms stays unchanged or increases by $q$ as its last index advances. Both start at least $L-2q+1$, so the area loss is at most $2/[q(L-2q+1)^2]$. Apply the terminal injection to unextended prefixes and the first-column count to extensions. All errors sum as claimed by prefix monotonicity.

[Arithmetic checks](../erdos142-binary-join/run_cost.py) · [Results](../erdos142-binary-join/run_cost.log) cover the run identity and reciprocal estimates for $9\le k\le80$. The remaining issue even for the ordinary lift is an upper bound on the terminals admitting the prescribed interleaved columns. The unrestricted $b_l$ can be too large for the desired contradiction. This does not establish (259).

### Sharp nonalternating phase cost and a count across heights

Use the phase area $A(w)$ defined below with $m=k-1$ gaps. For $m\ge14$ its maximum among nonconstant nonalternating strings is
$$
 B_3(m)=\max_{0\le u<v<3}\frac19
 \left(\frac1{m-u-((m-v)\bmod3)}
       +\frac1{m-v-((m-u)\bmod3)}\right)
 =\frac{2}{9m}+O(m^{-2}).
$$
Every maximizer repeats a nonconstant block of three bits. The proof for $m\ge54$ is analytic and the finite extension uses exact enumeration. At $m=13$ the maximum is attained instead at period seven. This improves the earlier asymptotic upper coefficient $1/4$ to $2/9$.

**Peak denominator.** For positive area choose a maximum of $F$ at a breakpoint $a/q$ in lowest terms. Such a point exists because the range is piecewise linear, the endpoints give zero width, and all changes of maximizing or minimizing index occur at rational crossings with denominator at most $m$. At that point the numbers $ia/q-w_i$ occupy all $q$ residues modulo one, spaced by $1/q$. Since their range is below one it is exactly $1-1/q$. In particular indices differing by $q$ have equal values. Thus $w_{i+q}-w_i=a$ and the gaps are periodic. Denominator two forces alternation.

The endpoint comparison $|mx-w_m|<1$ bounds the support length by $2/m$, so $A(w)\le4/(mq)$. For $q\le m/3$, let $u,v$ be the residue indices modulo $q$ giving the minimum and maximum at the peak. Comparing the last maximum to the first minimum, and the last minimum to the first maximum, gives
$$
 A(w)\le q^{-2}(1/D_++1/D_-),\quad
 D_+=m-u-((m-v)\bmod q),\quad D_-=m-v-((m-u)\bmod q).
$$
Indeed the width on either side is bounded by the positive part of $1/q-D_\pm |x-a/q|$. Each slope magnitude is at least $m-2q+2$. For $4\le q\le m/3$ this gives at most $1/(8(m-6))$, since $q^2(m-2q+2)$ increases there. For $q>m/3$ the bound is strictly below $12/m^2$. Both are below $2/(9m)$ for $m\ge54$ (using strictness in the second bound). For $m\ge96$ all nonalternating words that do not repeat a three-bit block therefore cost at most $1/(8(m-6))$.

**Equality at denominator three.** For $q=3$ and $m\ge8$ both $D_\pm\ge m/2$. On the right of the peak the line joining the indicated extremes is the actual range until the width reaches zero. Indeed any other signed difference starts at least $1/3$ lower or starts tied with no greater slope. Its slope is at most $m$, so it cannot overtake before displacement $1/(3D_+)$. The left argument is identical. These displacements stay inside $[0,1]$. Every pair of distinct extreme residues up to order occurs: take $w_i=\lfloor i/3+j/3\rfloor$ for $j=0,1,2$. The three residues give all cyclic shifts of the minimum and maximum. This proves the formula in the analytic range.

[Exact enumeration](../erdos142-binary-join/period_area.py) · [Output](../erdos142-binary-join/period_area.log) verifies the maximum and excludes other least periods for $14\le m\le55$. It partitions slopes by the fractions of denominator at most $m$, then partitions intercepts by $-ix\bmod1$. The string is constant in each open cell since $w_i=\lfloor ix+y\rfloor$ for an intercept $0\le y<1$. Its intercept measure is exactly $F(x)$. Boundary lines have zero area. Each cell width is affine between slope breakpoints, so midpoint integration with integer scaling by the common denominator is exact. The period test uses constancy of $w_{i+q}-w_i$, equivalent to periodicity of the gap string.

**Counting the expensive words only once.** On a common BF.1 remainder $Y$ injective modulo $q_0$ coprime to $(k-1)!$, use distinct odd heights divisible by $q_0$. Count words up to reversal as below. Let $T_3$ count the nonconstant period-three words across all heights, and let $e_l(Y)$ count ordinary increasing $l$-term progressions. Then
$$
 T_3\le2e_{\lfloor m/3\rfloor+1}(Y).
$$
Indeed the source sites at indices $0,3,6,\ldots$ have a constant gap, the sum of three consecutive gaps. The modular word has nonzero step, hence distinct sites. Fix a canonical orientation. The first two sites of that subsequence recover the full modular word by dividing the residue difference by three. Injectivity recovers all source sites, and any change of gaps recovers the height. Only two orientations of the ordinary progression are possible. This argument holds for any period $2\le q\le m$, replacing three by $q$ throughout.

For $m\ge96$ this bounds the period-three contribution to the summed phase bills by $(B_3(m)+o(1))2e_{\lfloor m/3\rfloor+1}(Y)$, with the smaller coefficient above on every other nonalternating word. Freeness at length $k$ alone does not bound the shorter count at the scale needed in (259).

### Alternating and nonalternating phase costs for long words

In the CM lift put $m=k-1$. For a nonconstant bit string of length $m$ giving the larger gaps, let $w_i$ count ones before position $i$, $0\le i\le m$. Define
$$
 F(x)=\big[1-\operatorname{range}_{0\le i\le m}(ix-w_i)\big]_+,
 \qquad A(w)=2\int_0^1 F(x)\,dx .
$$
Here range means maximum minus minimum. The alternating strings have
$$
 A_{\rm alt}=\begin{cases}
 1/(2(m-1))&m\text{ even},\\
 (1/m+1/(m-2))/4&m\text{ odd}.
 \end{cases}
$$
Every nonalternating string for $m>8$ satisfies
$$
 A(w)\le 1/(4(m-8)).
$$
Thus the uniform nonalternating bound is asymptotically half the alternating value as the word length grows. For even $m$ and odd $m$ alike it is strictly smaller for $m\ge16$.

**Proof.** For an alternating string starting with zero, at $x=1/2$ the even-index values are zero and odd-index values are $1/2$. On increasing $x$ by $z\ge0$ the range is $1/2$ plus $z$ times the largest odd index. On decreasing by $z$ it is $1/2$ plus $z$ times the largest even index minus one (that is, the coefficient is $2\lfloor m/2\rfloor-1$). Integrating the two triangles gives the formula. Complementing bits replaces $x$ by $1-x$.

Otherwise let $a$ maximize $F$ with $u=F(a)>0$, complementing if needed to have $a\le1/2$. The string contains a one, so $u\le a$. There is a repeated adjacent bit. Two ones would give range at least $2(1-a)\ge1$, so there must be two zeros and $u\le1-2a$.

In each of the first and last four gaps the range at $a$ is at least $r=\min(4a,1-a)$, by either four zeros or one occurrence of a one. Write $M=1-r$. Compare a maximum in the last block with a minimum in the first, and conversely a maximum in the first with a minimum in the last. At $a$ the two signed differences sum to at least $2r$. Their slopes have opposite signs and magnitude at least $m-8$. For $0<t<u$, each difference must be below $1-t$ wherever $F>t$. Since $a$ belongs to this interval, these two lines bound its length by $2(M-t)/(m-8)$. Integration gives
$$
 A(w)\le\frac{2(2Mu-u^2)}{m-8}.
$$
For $a\le1/5$, $M=1-4a\ge a$, so the numerator is at most $4a-18a^2\le2/9$. For $1/5\le a\le1/3$, $M=a$ gives at most $2a^2\le2/9$. For $a\ge1/3$ use $M=a$ and $u\le1-2a$ to obtain $2(a^2-(3a-1)^2)\le1/4$, as required.

**Relation to the original odd defect.** Use the BF.1 remainder with cutoff tending to infinity, and trim to fit every copy in CM. At a fixed odd multiple $h$ of its separating modulus, count source words up to reversal with gaps $d,d+h$, both occurring. Write $T_0,T_1$ for alternating and other counts respectively. The alternating words are precisely the source words lifting in the ordinary pair $2Y,2Y+h$: alternating choices of zero and $h$ as offsets give signed step $2d+h\ne0$, and conversely odd step forces alternating labels. A constant-gap progression cannot occur on the free source.

For uniform unit and phase the expected number of lifted progressions from a given source word, oriented once and allowing either sign of physical step, is $A(w)+o(1)$ uniformly for fixed $k$. Indeed (437)–(438) give starting interval length $2h F(t/(2h))$ with $0<t<2h$ and $t\equiv(u_{\rm unit}-2)d\pmod h$. Divide by $h$ for phase averaging. Here $d$ is an actual adjacent gap and nonzero since the BF source projection is injective and a nonconstant modular word has distinct consecutive residues. Constant modular words would have all sites equal. The order $h/\gcd(h,d)$ tends uniformly to infinity by BF.1. Multiplication by a random unit gives a uniform reduced residue at that order, then a fixed translation. Its interval discrepancy is $O(2^{\omega}/\varphi)=o(1)$ at that order by inclusion-exclusion as in EK. Summing the two half-interval contributions gives the stated integral, since $F$ has bounded variation for fixed $k$ and vanishes at zero and one. A zero physical step is impossible by injectivity of the lift. Reversal does not double the count because only one orientation was used.

Consequently at a B1 gap, if the total trim is $o(\delta g)$ and $m\ge16$,
$$
 (2-o(1))\delta g\le (A_{\rm alt}+o(1))T_0+
 \left(\frac1{4(m-8)}+o(1)\right)T_1.
$$
Each lift needs at least the left side in deletions, and deleting one point per progression suffices. This is a weighted necessary count. It does not bound the nonalternating contribution in terms of the original packing.

[Exact calculation](../erdos142-binary-join/area.py) · [Output](../erdos142-binary-join/area.log) checks the formulas through 40 gaps. Between successive reduced fractions of denominator at most $m$ the intercept ordering is fixed and each interval length is affine, so midpoint integration there is exact.

### Reserving parity matchings at the original score-selected length

Use the smooth B1 selection below, so $N=2n$ is even, $Q(N)$ retains fixed excess, $g=r_k(n)$, and $r_k(2n)\le2(1-\delta)g$ with $\delta\asymp1/L$, $L=\log\log n$. Use the two-direction offsets, $r,P,T$ of the next section. For any fixed $0<\epsilon<1/2$, one can reserve $\gg_{k,\epsilon} r\delta g$ physically disjoint words in **each** parity row of every lift, without source pair repetition anywhere. At every listed odd height $(2i+1)h$ the remaining words, avoiding all reserved physical sites in that lift and all reserved source pairs globally, still have source cover number at least $(1-\epsilon)\delta g$.

Consequently for all fixed $k$ these residual lists still have $U_s=ms$ at $s=\lceil\delta g/(16k)\rceil$, where $m$ counts all tested heights together. For $3\le k\le6$ one can also select $s$ actual disjoint words per height avoiding pair reuse, by the elementary balancing bound FP.1. These conclusions keep the original score excess but give a weaker parity count than the separate rank-maximum argument.

**Geometry at the score length.** The common injectivity deletion below uses only the density estimate and the modulus count. The suffix of length $w=\lceil n/L^4\rceil$ costs $o(\delta g)$ here too, since $g\ge r_k(\lfloor n/(2w)\rfloor)r_k(w)$ by separated products and the digit bound gives $r_k(\lfloor n/(2w)\rfloor)\ge L^{4-o(1)}$. Take the same $Y$ and all base heights from that construction. In place of a power bound, subadditivity gives
$$
 r_k(rn)\le ((r-1)/2)r_k(2n)+g\le rg-(r-1)\delta g.
$$
Thus each parity row admits a physically disjoint candidate matching of size $\gg_k r\delta g$ by maximality. Take one per row. Each odd group has initial source cover number $\tau\ge(1-o(1))\delta g$ by deleting a cover from both copies. The upper bound $\tau\le g$ will also be convenient.

**A random deletion lemma.** Suppose a family of $k$-sets has cover number $\tau$. Each set has at most $B$ possible blockers, and all sets blocked by one particular blocker have a cover of at most $C$ sites. Activate blockers independently with probability $z$, removing every set hit by an active blocker. For fixed $k,B,C,\eta>0$, sufficiently small constant $z>0$ makes
$$
 \Pr(\tau_{\rm rem}<(1-\eta)\tau)\le e^{-\Omega(\tau)}.
$$
Assume $B,C\ge1$. To see this, grow a deterministic tree, tracking a paid set of sites and blockers already charged. At each node choose the first original set not yet covered. Branch either by paying one of its $k$ sites, or by charging one of its blockers and paying a fixed cover of everything that blocker removes. No charged blocker is available a second time. Always stop once the payments cover the original family. If a residual cover of size below $(1-\eta)\tau$ exists, one path chooses only active blockers and sites from this residual cover: use an active blocker when possible, otherwise choose a site in the cover. Each site so chosen is new. Thus there must be at least $l=\lceil\eta\tau/C\rceil$ distinct active charges. A prefix ending at that charge has at most $\tau+l$ steps. There are at most $(k+B)^{\tau+l+1}$ such prefixes, and each requires $l$ specified independent activations. Multiplication by $z^l$ proves the estimate. This argument needs no degree bound at a site.

**Application.** Independently activate the parity matching candidates with this small probability. For a fixed odd height use one chosen physical realization per source support. An odd word has at most $k$ parity blockers meeting it physically, since the two parity matchings in its lift are disjoint. Across all lifts at most $16k(k-1)\binom{k}{2}$ further candidates share a source pair by offset recovery below. Every odd word blocked by one parity candidate contains one of that candidate's $k$ sources, even for a physical collision. Hence $C=k$ works. Use $\eta=\epsilon/2$. The lemma and a union bound preserve the required cover numbers at all $n^{o(1)}$ heights.

Retain only active parity candidates with no other active parity candidate sharing a pair. Their conflict degree is bounded solely in terms of $k$ by the same recovery argument. The retention probability is at least $z(1-z)^{O_k(1)}$ and the variance per row is at most a constant times its candidate count, since indicators at graph distance greater than two are independent. Chebyshev and a union bound preserve the stated counts simultaneously with the cover event. Undoing exclusions caused only by discarded candidates cannot hurt the odd cover lower bound.

Finally all odd heights are distinct odd multiples of $q_0$ on an injective remainder. BF.2 gives at most $k$ active heights per pair. Thus (268) yields the full capped cost on the residual instance. For integral selection use $C'=\binom{k}{2}(k-1)$ in FP.1. For $3\le k\le6$, $k+C'+1<16k$. Choose $\epsilon$ small enough for this slack (or use smaller internal $\epsilon$ than requested), and use $\log m=o(\delta g)$. The retained parity and odd words then have no repeated source pair and are physically disjoint within each base lift.

This is a necessary condition for B1 failure. In particular small random reservations cannot yield the cheap cover in (259) by themselves. The proof does not exclude a specially chosen deterministic repair.

### Prescribed odd lists and both pure directions in the same lift

Assume A1 failure and use the two-sided rank maximum with $b=1$. Write $L=\log\log n$, $g=r_k(n)$, $\delta=1-2^{-\sigma}\asymp1/L$. As in the composite expansion below take $g/n\ll\exp(-L^c)$ and $0<\beta<\min(c,1)$. Take any prime $r\asymp\exp(L^\beta)$, $P=2r$ and $T=P^{22}$. There is one source $Y$ missing $o(g/L)$ sites of the maximum and a family of $\gg T/\log T$ base heights $h$ with the following simultaneous selections.

* For every base height the entire list $h,3h,\ldots,(2r-1)h$ supports source-disjoint rounds within each listed height, each of size at least
$$
 (1-o(1))\frac{\delta g}{k(1+\binom{k}{2}(k-1))}.
$$
In particular for triples this exceeds $\lceil\delta g/48\rceil$. Here $\delta$ denotes the guaranteed gap of this rank selection.
* In the same lift, each of the two parity rows also supports $\gg rg\sigma\log r$ progressions. All chosen progressions at a base height are physically disjoint, including between the two kinds of selections. No unordered source pair repeats anywhere across all lists and both kinds of selections.

**Offsets.** Use the common deletion in the composite proof below with this $P,T$, so $h=q_0t$ for primes $T/16<t\le T$. For $0\le i<r$ put
$$
 B=4r^4,\quad F_i=\sum_{j=1}^4 i^j B^{j-1},\quad
 b_i=i+16rP F_i,\quad b_{i+r}=b_i+r(2i+1).
$$
These offsets are congruent to their indices modulo $P$ and are below $P^{21}$ for large $r$. In $\{Px+h b_i\}$, labels $i,i+r$ form one residue group modulo $r$. Subtracting $hb_i$ and dividing by $r$ gives exactly $2Y,2Y+(2i+1)h$. Both fit in $[0,2n)$ by the common trim. All listed heights are distinct even across lists by uniqueness of the prime factor above $2r$ after division by $q_0$.

For three consecutive nonconstant progression labels $x,y,z$ modulo $P$, set $l=(b_x-2b_y+b_z)/P$. If the labels are constant modulo $r$ they alternate, yielding $|l|=2(x\bmod r)+1$. Otherwise $l$ is $16r$ times the second difference of the $F$ values plus an integer of absolute value below $8r$: the offsets left after subtracting the $F$ term lie in $[0,2r^2)$. Nearest-integer division recovers the $F$ difference. By the four-power proof below it is nonzero and determines the reduced middle label and unordered reduced endpoints. In this case $|l|>P$. Thus $0<|l|<P^{20}$ for large $r$ and at most 16 ordered label triples give a specified $l$, allowing both directions and either lift of each reduced label. The first two labels determine the rest. As in the composite proof, interpolation modulo $q_0$ and recovery of $t$ now bound physical progression multiplicity of a source pair by $16k(k-1)$ across all lifts. All source words have distinct sites.

**First reserve the odd lists.** At a listed height deleting a source cover from both rows gives a free subset of length $2n$, so the cover costs at least $|Y|-r_k(2n)/2\ge(1-o(1))\delta g$. Take a local disjoint matching truncated to $(1-o(1))\delta g/k$ words by maximality. Across these lists a pair occurs at at most $k$ heights by BF.2: orient it in increasing slot order with a fixed first site, use its index distance to recover the modular step, and read the height from an adjacent triple within the segment if the distance is at least two. At distance one use either one-step extension. Thus the conflict graph has degree at most $\binom{k}{2}(k-1)$. Independent local priority minima give the first displayed counts simultaneously by the bounded variance argument below (use relative error $1/L$). Distinct groups at a base height are physically disjoint.

**Then reserve parity rows.** Within each base lift remove the physical sites just used, at most $O(r\delta g)$ sites. Also forbid every progression using any source pair already reserved anywhere. Across all base lifts this forbids at most $O_k(r\delta g)$ progressions per base height **on average**, by the bounded multiplicity above. Discard base heights with more than $r\delta g\sqrt{\log r}$ forbidden progressions, an $o(1)$ fraction. In each retained parity row delete a site per forbidden progression. Before deletions each row has $r|Y|$ sites in an ambient progression of length $rn$. Its rank deficit is at least
$$
 r|Y|-g r^{1-\sigma}\ge(1-o(1))rg\sigma\log r.
$$
The two removals cost $o(rg\sigma\log r)$ even if all are charged to one row. Maximal physical matchings and then independent local priority minima for shared pairs give the claimed parity counts. Such a progression has step even and not divisible by $r$, whereas the first selections have step divisible by $r$ and odd. Thus both directions are pure.

[Offset check](../erdos142-binary-join/twoaxes.py) · [Output](../erdos142-binary-join/twoaxes.log) enumerates all nonconstant modular triples for ten primes. This imposes a simultaneous constraint on a rank obstruction. It does not retain the original score hypothesis at the selected length or rule out the two selections.

### Joint physical disjointness with a quota for every prime direction

Use the composite $P$, heights, lift and hypotheses of the next section. At every height one can select a **single physically disjoint family** and assign each of its progressions to one prime $p\mid P$ not dividing its physical step. Simultaneously for every height and prime the assigned count is at least
$$
 (1-o(1))\frac{Pg\,\sigma\log p}{4k(k+D)}.
$$
Here $D=\binom{k}{2}(2k(k-1)-1)$. No source pair occurs twice anywhere, even between different heights. Unlike the single-direction conclusion below, a progression assigned to $p$ can vary in other prime directions too, and the quota is aggregated over residues. The two conclusions need not use the same selections.

**All subsets of directions.** Fix a height. A physical progression of step $d$ has nonempty direction set $S=\{p:p\text{ prime},\ p\mid P,\ p\nmid d\}$, since $P\mid d$ is impossible. For any nonempty set $J$ of prime factors let $u=\prod_{p\in J}p$. Progressions with $S\subseteq J$ are exactly those within individual residue rows modulo $P/u$. Every cover of them has at least
$$
 P|Y|-(P/u)r_k(un)\ge Pg(1-u^{-\sigma})-P(g-|Y|)
 \ge (1-o(1))Pg\,\sigma\sum_{p\in J}\log p
$$
sites. The error is uniform since $g-|Y|=o(g/L)$, $\log u\ge\log2$ and $\sigma\log P=o(1)$.

**Fractional quotas.** Choose a common $\epsilon=o(1)$ covering the preceding errors, and set $b_p=(1-\epsilon)Pg\sigma\log p/k$. Order primes by arbitrary nonincreasing nonnegative weights. At each prime greedily add disjoint progressions having this direction until none can be added, tagging new progressions by that prime. For each prefix $J$, the sites already used cover every progression meeting $J$ in a direction, in particular every progression with $S\subseteq J$. Hence the number selected through this prefix is at least $\sum_{p\in J}b_p$. Summation by parts proves that the weighted count dominates the same weights applied to $b$.

Consequently there are nonnegative fractional weights $x_{e,p}$ on legal tagged progressions with totals $b_p$ and physical vertex loads at most one. Indeed the convex hull of the finite matching count vectors is downward closed in the nonnegative orthant by random thinning of each tag. If $b$ lay outside it, a strictly separating linear functional could have its negative coordinates set to zero without increasing its supremum on the hull, contradicting the weighted construction. Take the matching marginals of a convex combination giving $b$. Write $x_e=\sum_p x_{e,p}$.

**Joint integral selection.** Use these marginals at all heights. Join two progressions if they meet physically at the same height or share a source pair anywhere. By the bounded-reuse argument below at most $D$ neighbors arise from pairs. The sum of $x$ over all neighbors of a vertex is at most $k+D$ by the physical loads and $x_e\le1$. Independently for each progression choose tag $p$ with probability $x_{e,p}/(2(k+D))$, otherwise leave it unchosen. Keep a chosen progression only if no neighbor is chosen. The sum of neighboring choice probabilities is at most $1/2$, so at each height the expected retained count at tag $p$ is at least $b_p/(4(k+D))$.

For clarity, this count has variance $O_k(\sum_e x_e)$ with the sum over all heights. Resampling the outcome at one progression changes the count by at most $2(k+D+1)$, because in either outcome at most $k$ retained neighbors can meet its physical sites at its own height and at most $D$ others can share pairs. There is no change unless the old or new outcome chose the progression, of probability at most $x_e/(k+D)$. Sum the mean-square changes using the independent-variable variance inequality (expose the choices successively and apply conditional Jensen to each martingale difference). Now $\sum_e x_e=n^{1+o(1)}$ and $\min_p b_p=n^{1+o(1)}$. Chebyshev with relative tolerance $1/L$ and a union bound over $n^{o(1)}$ height-prime pairs give the asserted quotas.

This exploits the rank bound at every divisor $u$ of the expansion. It excludes explanations in which all prime directions require the same small set of physical sites and no other mixed words intervene. There is no claim of disjoint source sites within a height, only physical disjointness and global source-pair disjointness. The argument still leaves room for the required packings.

### Every prime direction of one composite expansion, for all fixed k

This necessary condition for A1 failure uses the [Leng–Sah–Sawhney bound](https://arxiv.org/abs/2402.17995) in place of AG.2. Use the two-sided rank maximum below with $b=1$, $L=\log\log n$, $g=r_k(n)$ and exponent $1-\sigma$, so $\sigma\asymp1/L$. For $k\ge3$ take $c>0$ small enough that $g/n\ll\exp(-L^c)$, using the published result at $\max(5,k)$ and monotonicity in progression length. Fix $0<\beta<\min(c,1)$ and put
$$
 P=\prod_{p\le L^\beta,\ p\ {\rm prime}}p,\qquad T=P^{22}.
$$
Then $\log P\asymp L^\beta$ by the elementary prime weight estimates below, and $P\le V$ eventually.

For every maximum $A$ at $n$ there are a common subset $Y$ losing $o(g/L)$ sites and $\gg T/\log T$ heights $h$ such that the following holds. In the lift $\{Px+h b_i:x\in Y,0\le i<P\}\subset[0,Pn)$, for **each** $p\mid P$ prime and **each** residue modulo $P/p$, select
$$
 \gg pg\,\sigma\log p
$$
physical $k$-progressions in that residue, disjoint in physical sites within this group. Every word has distinct sources. No source pair is reused across any groups or heights. This yields $\gg Pg\,\sigma\log P$ progressions per height. Physical disjointness across different prime directions is not asserted.

**Encoding.** Set $B=4P^4$ and $b_i=i+3P\sum_{r=1}^4 i^r B^{r-1}$. For three consecutive labels $x,y,z$ of a nonconstant modular progression modulo $P$, the integer $l=(b_x-2b_y+b_z)/P$ has $0<|l|<P^{20}$ for large $P$. Indeed reduction modulo three recovers the carry in $\{-1,0,1\}$. After removing it and dividing by three, balanced base-$B$ digits recover the four differences $x^r-2y^r+z^r$, each of magnitude strictly below $B/2$. If a second triple has the same data, the multisets $\{x,z,y',y'\}$ and $\{x',z',y,y\}$ have equal first four power sums, hence coincide by Newton's identities. Since $y$ differs from both neighbors, necessarily $y'=y$, and the endpoint pairs agree up to order. Comparison with a constant triple also excludes zero. The size bound follows from the displayed polynomial. The argument allows $x=z$.

**Common deletion.** Take $Q=\lfloor n/(T P^{22}L^4)\rfloor$ and choose $q_0\in[Q,2Q)$ congruent to one modulo $P(k-1)!$. There are $\gg_k Q/P$ candidates. A given nonzero source difference is divisible by at most $n/Q$ candidates by counting quotients. Hence deleting the sites in collisions modulo a suitable $q_0$ costs $O_k(Pg^2n/Q^2)=o(g/L)$ by $\beta<c$. Trim the last $\lceil n/L^4\rceil$ positions at cost $o(g/L)$ by the rank bound. Use $h=q_0t$ for every prime $T/16<t\le T$. The lifts fit since $\max b_i<P^{21}$ eventually, and labels are recovered modulo $P$ by coprimality.

**Forcing each group.** A residue modulo $P/p$ contains exactly $p$ labels and $p|Y|$ physical sites. Its ambient row has length exactly $pn$. Its free rank is at most $gp^{1-\sigma}$. The difference is $\gg pg\,\sigma\log p$ uniformly, since $\sigma\log P=o(1)$. A maximal disjoint family of progressions has at least this order by deleting its sites. A physical progression cannot occur in two groups: two different prime directions force its step divisible by $P$, which would make all labels equal and yield a forbidden progression in $Y$.

**Simultaneous pair restriction.** Source second differences are $-hl$. Modulo $q_0$ the sources are an arithmetic progression of nonzero step by injectivity and $l\ne0$. Its sites are distinct since all index distances are units. Given a pair of sources in assigned slots, interpolation and injectivity recover the entire ordered source word. The first absolute second difference divided by $q_0$ recovers $t$ as its unique prime factor above $P^{20}$. Thus $h$ and the signed $l$ are known. Label recovery gives at most two oriented label sequences. Hence each unordered pair belongs to at most $2k(k-1)$ physical progressions overall. As in the next section, retain local minima of independent priorities in the graph of shared pairs. The degree is bounded in terms of $k$ and the survivor variance per group is at most a constant times its size. There are only $n^{o(1)}$ groups and each has $n^{1-o(1)}$ words, so a constant fraction survives simultaneously in each group.

[Encoding check](../erdos142-binary-join/composite.py) · [Output](../erdos142-binary-join/composite.log) tests every nonconstant modular label triple at five composite moduli. The smaller expansion scale removes the additional density hypothesis in the next result, at the cost of a smaller volume guarantee. It still does not force an upper bound at a single odd defect.

### Simultaneous packings across many expansions of a single rank maximum

Assume A1 failure and take the two-sided rank selection below with $V=(\log M)^b$. Write $g=r_k(n)$ and $p=1-\sigma$ as there. Let $b>1$, $1<c<b$ and $d>2b$ be fixed. Take a prime $V/16<P\le V$, put $Z=(\log n)^c$, $T=(\log n)^d$, $W=\lfloor Z/\log n\rfloor$. Assume
$$
 (g/n)(T P^2\log n)^2=o(1).
$$
This follows for triples from the density estimate used in AY.4. For other $k$ it is an explicit extra hypothesis.

For every maximum $A$ in $[0,n)$ there are $\gg T/\log T$ distinct heights $h$ and a common $Y\subseteq A$, $|Y|=(1-o(1))g$, with the following property. At each height use the AY.1 lift
$$
 B_h=\{Px+h b_i:x\in Y,\ 0\le i<P\},\qquad
 b_i=i+3P((i^2\bmod P)+4P(i^3\bmod P)).
$$
One can select $\gg gPW$ physical $k$-progressions at **every** height simultaneously, using each physical site at most $W$ times at that height. All have distinct sources within a word and no unordered source pair occurs twice anywhere, including across different heights. The constants may depend on the fixed parameters and the assumed excess. For instance $b=4,c=3,d=9$ gives order at least $g(\log n)^6$ words per height.

**Common source.** Take $Q=\lfloor n/(100TP^2\log n)\rfloor$. By (265) with cutoff one, choose $q_0\in[Q,2Q)$ coprime to $(k-1)!P$ making the source injective modulo $q_0$ after deleting $O_k(g^2n/Q^2)=o(g)$ sites. Excluding multiples of $P$ removes only $o(Q)$ candidates. Also remove the final $\lceil n/\log n\rceil$ sites of the ambient interval, costing $o(g)$ by the two-sided rank bound. Take $h=q_0t$ for every prime $T/16<t\le T$. These primes exceed $26P^2$ eventually. Since $b_i\le13P^3$, every lift fits in $[0,Pn)$ and has $P|Y|$ sites by reduction modulo $P$. Here and below the log weight of primes in $(u/16,u]$ is $\gg u$ for large $u$: the elementary lcm bounds below give this for prime powers, and higher powers cost $O(\sqrt u\log^2 u)$.

**Bounded reuse before selection.** Physical progressions have nonconstant label sequences modulo $P$, since $Y$ is free. Their source second differences equal $-hL_j$ as in (225), with $0<|L_j|\le26P^2$. Modulo $q_0$ the sources form an arithmetic progression. Its step is nonzero by injectivity and the nonzero second differences, and its first $k$ terms are distinct by coprimality. Assign a fixed ordered source pair to two distinct slots. These assignments recover the whole source word by interpolation modulo $q_0$. The first absolute second difference divided by $q_0$ is $t|L_0|$, so its only prime factor above $26P^2$ is $t$. Hence the height is unique. By AY.1 there are at most two label sequences for these oriented sources. Thus across all lifts any unordered source pair occurs in at most $2k(k-1)$ physical progressions.

**Packing within a height.** For each prime $Z/16<r\le Z$ partition the lift modulo $r$. Any free subset of the lift can have at most
$$
 r r_k(\lceil Pn/r\rceil)\le (1+o(1))Pg(r/P)^\sigma
$$
sites by this row test. The same bound holds if only progressions of step divisible by $r$ are forbidden. The ratio $(r/P)^\sigma$ tends uniformly to $a^{-(b-c)/(4k-3+b)}<1$. Thus even after removing a sufficiently small fixed fraction of the $Pg$ sites, each prime forces $\gg Pg$ progressions of step divisible by it, by deleting one site per progression. Sum with weights $\log r$. One progression contributes at most $\log(Pn)$, so $\gg PgW$ distinct progressions remain after every such removal.

Choose a maximal collection with physical site capacity $W$. If a fixed positive fraction of the sites is saturated, incidence counting gives $\gg PgW$ chosen progressions. Otherwise delete the saturated sites, using the small fraction threshold above. All remaining progressions were chosen, by maximality. This proves the same bound.

**Enforcing the global pair rule.** Join the chosen progressions across and within lifts when they share a source pair. Maximum degree is at most $D=\binom{k}{2}(2k(k-1)-1)$. Give vertices independent continuous priorities and keep each local minimum in its closed neighborhood. At a height with $F$ vertices the expected number kept is at least $F/(D+1)$ and the variance is $O_k(F)$, since indicators at distance greater than two are independent. Chebyshev and a union bound over at most $T=n^{o(1)}$ heights, each with $F\gg PgW=n^{1-o(1)}$ or larger, preserve at least half this expectation everywhere. Site capacities persist.

This strengthens the incidence demand for the encoded lifts. The labels create several defect magnitudes, not just a single odd defect. Also the physical site capacity grows, and the resulting number of pairs is still below the trivial quadratic budget. The result does not prove (259).

### A polynomial list of residue assignments fixed before seeing the optimizer

For the triple BF.3 instance below put $P=\lceil(m\log n)^{3/2}\rceil$. There is an explicit list of at most $O(P^{30})$ assignments including their periods, specified by $n,m$ alone. If the B1 failure assumptions hold, some entry supports integral simultaneous rounds of size at least
$$
 (7/288-o(1))\delta g=(7/6-o(1))s
$$
on **every** height. Here $s=\lceil\delta g/48\rceil$. This trades part of the path bound's surplus for a list of size $n^{o(1)}$ instead of enumerating exponentially many bit strings in the period. The list is independent of the source, the height modulus, and the chosen local matchings. The successful entry may depend on all of them.

**List.** For each prime power $P/16\le Q\le P$ use binary vectors of dimension $d$ with $2^d$ the smallest power of two strictly greater than $\sum_{i=0}^{29}\binom Qi$. Choose $Q$ vectors in order, each the lexicographically first vector not a sum of at most 29 distinct earlier vectors (including the empty sum). The count guarantees existence. Every collection of at most 30 vectors is linearly independent by considering its last member. For every binary seed of length $d$, assign each residue the dot product modulo two with its vector. A uniform seed makes any 30 distinct bits independent and fair. The list size follows by summing $O(Q^{29})$ over at most $P$ moduli.

**A local selection rule.** Use the compatible conflict graph on the previously fixed local matchings as constructed in the next section. Each vertex has at most two neighbors. A word and its neighbors together use at most five sources, with distinct sites along the sliding sequence by BF.1. Call a vertex good if all these different sites are distinct modulo $Q$. As in the path proof, choose one listed period for which at every height all but $o(v_h)$ vertices are good: the expected sum of bad fractions is $O(m\log n/P)=o(1)$ before restricting to $Q\ge P/16$, an event of probability bounded below. Drop bad vertices and keep the induced graph.

Give each remaining vertex an independent continuous uniform priority, independent of the seed. Admit a vertex when its three required bits occur and its priority is least among itself and its surviving neighbors. This produces a pair-disjoint selection, since every surviving conflict is an edge. Conditional on its own survival, each neighbor needs exactly one additional bit. If there are two neighbors these fresh bits are distinct. Thus with $d'\in\{0,1,2\}$ neighbors its admission probability is
$$
 \frac18\,\mathbb E\frac{1}{1+\mathrm{Bin}(d',1/2)}
 \in\{1/8,3/32,7/96\}.
$$
The priorities only witness existence of a packing. They are not required as part of an assignment.

**Why 30 bits of independence suffice.** Fix a height, with $t=(1-o(1))v_h$ remaining vertices. Write $X$ for the admission count. Each indicator uses at most five residue bits and three priorities. Connect indicators using a common variable, and count each indicator itself in its closed neighborhood. The maximum closed neighborhood size is
$$
 D=O(1+mg Q^{-1+o(1)}).
$$
Indeed a residue has at most $gQ^{-1+o(1)}$ source sites by the product estimate below, each site belongs to at most $m$ selected local words, and each word influences at most three indicators. A priority also influences at most three.

Expand $\mathbb E(X-\mathbb E X)^6$ over ordered six-tuples. In any term all involved bits are jointly independent since there are at most 30 of them. A position sharing no variable with any other position thus gives zero by centering. Otherwise the graph on the six positions has at most three connected components. For each possible spanning forest with $c\le3$ components there are at most $t^c D^{6-c}$ choices, by choosing roots and then children. One may take $D\le t$. All terms have magnitude at most one, so the moment is $O(t^3D^3)$. Since $t\gg\delta g$, $D/t\le m^{-1/2+o(1)}$ by the stated period range and BF.3 growth. The probability of a deviation above $t/\log\log n$ at any of the $m$ heights is therefore at most $m^{-1/2+o(1)}$. The local bound $v_h\ge(1-o(1))\delta g/3$ proves the claim.

[Marginal calculation](../erdos142-binary-join/seeds.py) · [Output](../erdos142-binary-join/seeds.log) checks the three conditional averages. [Six-tuple illustration](../erdos142-binary-join/moment.py) · [Output](../erdos142-binary-join/moment.log) counts the surviving component patterns on short paths only. The proof above handles arbitrary variable-sharing graphs. No bound excluding all successful entries for a genuine optimizer is established.

### Integral packing at every height with one periodic assignment

Under the same triple B1 failure and BF.3 list assumptions as below, a single prime power $Q\le\lceil(m\log n)^{3/2}\rceil$ and a single bit per residue give **simultaneous integral rounds** of size at least
$$
 (1-o(1))\delta g/36
$$
at each of the $m$ heights. The words use disjoint sources within a height and no repeated pair globally. This is $(4/3-o(1))$ times the original demand $s=\lceil\delta g/48\rceil$. Only the elementary factor three for local matchings is needed. The proof does not use the computer-assisted intersecting-family classification.

**Conflicts before assigning bits.** Choose a maximal local matching of size $v_h$ at each height and fix a physical realization of each chosen word. By BF.4, $3v_h\ge(1-o(1))\delta g$ uniformly. Join two selected words if they share a pair and prescribe the same bits on that pair. Any actual conflict after the assignment must be such an edge. The BF.1 deletion ensures injectivity modulo $q_0$ and excludes $q_0\mid a(x-y)$ for distinct sources and $1\le a\le 10R$, where $R=\lceil\log\log n\rceil$. Take this cutoff or larger in BF.3.

A shared equal-bit pair consists of endpoints in both words and determines the same midpoint modulo $q_0$, hence the same source and height, impossible by local disjointness. A shared opposite-bit pair is adjacent in both. Its center must change, since an unchanged center likewise determines the third source and height. Thus each of the two adjacent pairs allows at most one neighbor. Along a nonbacktracking path orient the initial triple so the next word continues its final pair. The sequence modulo $q_0$ then consists of sliding windows
$$
 (x_i,x_{i+1},x_{i+2}),\qquad x_i\equiv x_0+i d\pmod{q_0}.
$$
Indeed continuation through the entering pair is exhausted and the other adjacent pair forces the next residue by reflection. Bits alternate on the sequence. Any segment of at most $4R$ words therefore uses distinct underlying sites apart from the sliding overlaps, by the cutoff applied to $x_1-x_0$. In particular there is no cycle of length at most $4R$.

**Short paths without sacrificing a height.** In each component of size at least $R$, partition its path or cyclic order into consecutive blocks of sizes between $R$ and $2R-1$. Independently remove a uniform vertex per block. Each height loses at most $v_h/R$ in expectation with variance at most $v_h/R$, since each block contributes a Bernoulli variable. Chebyshev and $m=n^{o(1)}$, $\min_h v_h=n^{1-o(1)}$ give a choice losing at most $2v_h/R$ simultaneously at every height. Remaining components are paths of length at most $4R$ in vertices.

**Separate the bits locally.** Use the prime-power law below at $P=\lceil(m\log n)^{3/2}\rceil$. For any remaining path the chance that two of its at most $4R+2$ distinct sites coincide modulo $Q$ is $O(R^2\log n/P)$, by the product of pair differences. The expected sum over heights of the fractions of words in such paths, relative to $v_h$, is $O(mR^2\log n/P)=o(1)$. As $Q\ge P/16$ has probability bounded below, fix such a modulus with this sum $o(1)$ and discard the affected paths. Every height retains $(1-o(1))v_h$ candidates.

**An exact marginal.** Choose independent fair residue bits. In each path the indicators $Z_i$ that the distinct sites receive their prescribed labels are independent fair bits. A word survives exactly when three consecutive indicators are one. Scan the path in order. Admit the first word if it survives and an independent coin of success probability $2/3$ succeeds. Thereafter admit a surviving word whenever its predecessor was not admitted. Each word is admitted with probability exactly $1/12$. The first probability is $(1/8)(2/3)$. Subsequently the probability of survival together with admission of the predecessor is half the predecessor's admission probability, because only the fresh last bit is needed. Thus the recurrence is $p_i=1/8-p_{i-1}/2$. The admitted words form an independent set of the conflict graph.

**Simultaneous concentration.** For each height consider its $t_h=(1-o(1))v_h$ remaining indicators of admission. An indicator uses only the bits and coin of its path. Each residue occurs on at most $r_3(\lceil n/Q\rceil)\le g Q^{-1+o(1)}$ source sites by the separated product bound. Each site occurs in at most $m$ candidate words by local disjointness. Thus at most $O(R^2m g Q^{-1+o(1)})$ indicators can share variables with any one indicator, counting all paths through each of its residues and at most $4R$ words per path. Greedily color the dependency graph in $D=1+O(R^2m g Q^{-1+o(1)})$ colors. Within a color the indicators are mutually independent.

For their sum $X_h$, the probability of falling below $t_h/12-\eta t_h$ is at most $\exp(-2\eta^2t_h/D)$. Indeed the log moment generating function of a centered Bernoulli is bounded by $z^2/8$ since its second derivative is a tilted Bernoulli variance at most $1/4$. Apply Hölder with exponent $D$ to the color products to bound the centered log moment generating function by $Dt_h z^2/8$, then use the exponential Markov inequality. Here $t_h/D\gg m^{1/2-o(1)}$ since $\delta\asymp1/R$ and $m=\lceil\exp((\log\log N)^\gamma)\rceil$ with $\gamma>1$. Taking $\eta=1/R$ allows a union bound over all $m$ heights. Truncation gives the claimed simultaneous rounds.

[Exact path calculation](../erdos142-binary-join/paths.py) · [Output](../erdos142-binary-join/paths.log) checks all bit strings through twelve words. For a path of $l$ words the maximum expected cardinality with independent fair site labels is $l/12+(1-(-1/2)^l)/36$, since always taking the first available word is optimal by exchange and starts the same recurrence at $1/8$. Thus the uniform marginal is asymptotically tight for long abstract paths with these random labels. It is not an upper bound for optimized labels or genuine optimizers.

This strengthens the fractional certificate below. Excluding these integral periodic packings for genuine optimizers would contradict the failure assumption. No such exclusion is proved here.

### One periodic assignment preserves the original capped cost for triples

Assume B1 failure for triples and take the BF.3 list of $m$ odd multiples of $q_0$ with the BF.1 common deletion, choosing its denominator cutoff at least $6^{10}$. Use only that deletion and ordinary clipping. Let $s=\lceil\delta g/48\rceil$ be the original demand. There is a prime power $Q\le\lceil(m\log n)^2\rceil$ and one bit per residue modulo $Q$, used unchanged at all $m$ heights, such that
$$
 U_s(b,Q)=ms.
$$
Here each source $x$ has just the copy $2x+h b_{x\bmod Q}$ at height $h$ if it fits. No height is dropped. This conditional result uses the notebook's computer-assisted two-site lemma and its uniform matching improvement.

**Local surplus.** By BF.4 the cover number at every height is at least $(1-o(1))\delta g$. The two-site lemma applies since its exceptional relation $D(x-y)=Jh$ would give $q_0\mid D(x-y)$ with $D\le6^{10}$, excluded by the common deletion. The source endpoints have opposite parity since the defect is odd, and the codegree is at most six. By “A uniform improvement on the factor three for residual triples” choose at each height a disjoint matching of size
$$
 v_h\ge(1-o(1))\delta g/(3-\epsilon_0),\qquad \epsilon_0=1/374755040.
$$
Take maximum matchings and fix one physical realization of each support. These matchings need not yet avoid pairs across heights.

**All heights at once.** Put $P=\lceil(m\log n)^2\rceil$. With the prime-power law below, the expected sum over heights of the fractions of incompatible matched words is $O(m\log n/P)=o(1)$. Also the probability of $Q<P/16$ is bounded away from one by the two elementary bounds on $\psi$. Thus some $P/16\le Q\le P$ has incompatible fraction $o(1)$ at every height. For independent bits, the mean survivor count at height $h$ is at least $(1/8-o(1))v_h$. By the variance argument below, its variance divided by $v_h^2$ is $O(L Q^{-1+o(1)})$ where $L=\log\log n$. The product with $m$ tends to zero since $Q\asymp(m\log n)^2$ and $m=\exp(O(L^\gamma))=n^{o(1)}$. Chebyshev and a union bound give a single assignment retaining at least $(1/8-o(1))v_h$ at **each** height. This exceeds $2s$ eventually because $1/(8(3-\epsilon_0))>1/24$ and $\delta g\to\infty$.

**Why two payments suffice per shared pair.** Modulo $q_0$ the three sources form an arithmetic progression since $q_0\mid h$ and two is invertible. Equal bits on a pair require it to be the endpoints. Their midpoint residue determines at most one third source by BF injectivity. Opposite bits require an adjacent pair, with at most two choices of the center and hence at most two third sources. For each role the absolute source defect determines the height. Thus every pair hits selected words at at most two heights, at most one per height by disjointness. Give exactly $2s$ surviving selections per height weight $1/2$ each. A local site or a global pair covers weight at most one and a height cap covers weight $s$. This proves the lower bound $ms$, attained by the caps.

**Consequence.** It would now suffice to rule out such simultaneous local matchings in all these periodic images of a genuine B1 source. The argument proves saturation conditional on failure. It does not provide the contradictory upper bound, and it does not claim a globally pair-disjoint integral packing after the periodic restriction.

### One periodic choice of copies for short and long steps

Fix the actual mixed words on a list of positive odd heights after any preliminary deletions. In this section take words with distinct sources. At modulus $q$ choose independent fair bits $b_r$ on the residues and retain only the physical copy $2x+h b_{x\bmod q}$ of each source $x$, respecting clipping. Use **the same bits at all heights**. Let $U_s(b,q)$ be the combined cover cost (260) for the surviving words and $U_s$ that for all the distinct-source words.

Choose $q=p^i\le P$ with probability $\log p/\psi(P)$, where $\psi(P)=\log\operatorname{lcm}(1,\ldots,P)$. Put $f=\lfloor k^2/4\rfloor$, $R=1+k+\binom{k}{2}$. For sources in $[0,n)$,
$$
 \frac{2^{-k}}{R}\left(1-\frac{f\log n}{\psi(P)}\right)U_s
 \le \mathbb E U_s(b,q)\le U_s.
$$
One can take $P=O_k(\log n)$ with the parenthesis at least $1/2$, since $\psi(P)\ge P\log 2-\log(P+1)$ by the central binomial bound (each prime valuation in a binomial coefficient is at most the number of its powers up to $P$). For just the steps $d\le h\le H$, replace $n$ in the logarithm by $kH+1$ since all source differences have magnitude at most $((k-1)d+h)/2$.

**Proof.** A word is incompatible only if an opposite-label pair shares a residue. The least common multiple of incompatible prime powers divides the product of the absolute differences of all opposite-label pairs, which is positive and at most $n^f$. Otherwise the word fixes at most $k$ fair bits consistently. Take a maximal packing with disjoint sources within heights, at most $s$ words per height and no repeated pair globally. If its size is $v$, then $U_s\le Rv$: pay the filled heights, all selected local sites and all selected pairs. Maximality covers every other word. Each surviving subpacking has size at most its combined cover cost, since a local site or shared pair hits at most one selection and a cap hits at most $s$. Apply linearity of expectation to the fixed packing. The upper bound follows by restriction.

**Nearly all filled heights at a single period.** Suppose a packing fills every height with $s\asymp g/L$ words in a $k$-free source of size $g=r_k(n)$, $L=\log\log n$. Set $P=\lceil(\log n)^2\rceil$. There is one $\sqrt P<q\le P$ and one assignment retaining at least $(2^{-k}-o(1))s$ selected words at each of $(1-o(1))$ of the heights simultaneously. Indeed the probability of $q\le\sqrt P$ is $o(1)$ by the elementary upper bound $\psi(x)\le4x\log2$ below. The mean incompatible fraction is $O_k(1/\log n)$, so some larger modulus has this bound averaged over heights. Discard an $o(1)$ fraction by Markov so the remaining incompatible fractions are uniformly $o(1)$.

For a remaining height the survivor count has expectation at least $(2^{-k}-o(1))s$. Two indicators using disjoint bit sets are independent. Each residue contains at most $r_k(\lceil n/q\rceil)\le g q^{-1+o(1)}$ sources by the separated product and digit bound below, so by local disjointness each indicator shares bits with at most $kg q^{-1+o(1)}$ others. The variance divided by $s^2$ is $O_k(L q^{-1+o(1)})=o(1)$. Chebyshev with a slowly vanishing tolerance and averaging the fraction of failing heights gives one assignment as claimed. If the starting height list is an arithmetic progression, this argument permits omissions and does not preserve a full list.

**Repeated sites and (259).** In a mixed word equal sources at slots $i<j$ require $(j-i)d=h$ and opposite labels. A second site two slots apart from some slot always gives a source difference $d$ for $k\ge3$. Thus at each height one may first pay a cover of all pairs at differences $h/r$ for odd $1\le r<k$ dividing $h$. Let $c$ count these preliminary payments and apply the estimate to the residual family. With $\lambda=2^{-k}(1-f\log n/\psi(P))>0$, the upper test
$$
 c+(R/\lambda)\mathbb E U_s(b,q)<ms\min(1,(12k-\epsilon)/D)
$$
suffices for (259). It is not shown to hold. The periodic family gives a bounded-factor comparison for all steps without summing costs over logarithmically many contractions.

[Finite check](../erdos142-binary-join/period.py) · [Output](../erdos142-binary-join/period.log) covers 2,350 distinct-source short words, 719 long words, 1,310 repeated-source words and 9,207 exact small-modulus assignment counts through $n=13$.

### Recovering mixed progressions from a logarithmic family of contractions

For a positive odd height $h$ consider the clipped rows $2A,2A+h$ with $A\subset[0,n)$ free and target $[0,2n)$. Every mixed $k$-progression has odd physical step $d$. The following family catches **every** such progression with $d>h$ for all fixed $k$. At $h=1$ the only remaining step is one.

Start at $q=h+2$ and while $q<2n$ use
$$
 f_{q,s}(x)=x+s-h\lfloor(x+s)/q\rfloor,\qquad
 s\in\{\lfloor iq/4\rfloor:0\le i<4\}.
$$
Advance $q$ by $2(1+\lfloor q/(32k)\rfloor)$. There are $O_k(1+\log(2n/h))$ maps for $h<2n$. The last $q\le d$ satisfies $0\le d-q\le q/(16k)$ by parity. Write $e_i\in\{0,1\}$ for the alternating row labels, $e=e_0$, and $x_i$ for the sources. Then
$$
 x_i=x_0+\tfrac12(id-h(e_i-e)).
$$
Choose a shift with $r=(x_0+s)\bmod q$ in the half-open interval
$$
 [e(q-h)/2,\ e(q-h)/2+(q+h)/2-(k-1)(d-q)/2).
$$
All endpoints are integers. The interval lies in $[0,q]$ and its length is at least $\lceil q/4\rceil$, the maximum circular gap of the four shifts. Put $b_i=(i-e_i+e)/2$, an integer. Then
$$
 0\le r+x_i-x_0-qb_i
 =r+i(d-q)/2+(q-h)(e_i-e)/2<q.
$$
Thus the floors differ from the initial floor by $b_i$ and the image is a nonconstant progression of step $(d-h)/2$. The sources increase strictly since $d>h$.

**Cover test.** For each map take any source set whose deletion destroys all progressions of source images with steps in $[(q-h)/2,(q-h)/2+q/(32k)]$. Here all preimage choices must be accounted for. The union of the payments hits every mixed progression of step greater than $h$. At height one it suffices to test progressions outside the merged class defined below, since the image step is strictly between zero and $q-1$. To handle step one, pay a cover of adjacent pairs of $A$, since every physical step-one progression of length at least three uses two consecutive sources. For triples the resulting test is exact if one minimizes the **union** cost: each adjacent pair forces a physical triple, and after covering them each nonmerged image triple must have source defect of absolute value one by the second-difference proof below. Either sign lifts into the two rows. For longer words this converse is not claimed.

[Finite check](../erdos142-binary-join/reverse.py) · [Output](../erdos142-binary-join/reverse.log) tests 1,098,516 combinations at height one, including both starting labels, all initial residues, and $3\le k\le9$ for $n=1024$. The two starting labels require differently located phase intervals. The argument gives no small upper bound on the union of payments. Steps at most $h$ for larger heights require separate control.

### Contracting adjacent residue classes at a selected maximum

Use the two-sided rank bound below. Let $A\subset[0,n)$ be any maximum and let $E\subseteq A$ have size $g-u$ and no $x,y,z\in E$ with $|x+z-2y|=1$, allowing repetitions. For triples this deletion is precisely a source cover for the two rows $2A,2A+1$. For larger $k$ it is a stronger condition on the surviving source.

Fix an integer $q\ge2$. For each $0\le s<q$ write
$$
 f_s(x)=x+s-\lfloor(x+s)/q\rfloor.
$$
The two residues $q-1,0$ of $x+s$ merge into multiples of $q-1$. Let $U_s,V_s$ be the images of those two classes in $E$, respectively, divided by $q-1$. Put $a_s=|U_s|$, $b_s=|V_s|$, and let $z_s$ be the largest size of a $k$-free subset of $U_s\cup V_s$. Then
$$
 \sum_{s=0}^{q-1}\left(z_s-\max(a_s,b_s)+\tfrac12|a_s-b_s|\right)
 \le (q-1)u+qg\left[(1-1/q+2/n)^p-(1-1/q)\right].
$$
Every summand is nonnegative. For fixed $q$ the bracket times $q$ is $O(\sigma+q/n)$ uniformly, since $-x\log x\le1-x$ and $x\ge1/2$. Thus a small odd cover forces both small adjacent occupancy variation and little total improvement from mixing adjacent classes, for every modulus at once.

**Proof.** Consecutive source sites cannot both survive, so the nondecreasing map is injective on $E$. Write $r_i$ for the residues of $x_i+s$ modulo $q$ on a progression in the image. Since $q f_s(x_i)=(q-1)(x_i+s)+r_i$, second differences satisfy $(q-1)\Delta^2 x_i=-\Delta^2 r_i$. Thus $|\Delta^2 x_i|\le2$. A nonzero difference is necessary by freeness of $A$, and absolute value one is excluded. Equality at two forces the three residues to alternate between zero and $q-1$. Hence three consecutive image sites are multiples of $q-1$, so the entire image progression lies in the merged class. This argument includes $q=2$. Within either original residue class the map is affine, proving $z_s\ge\max(a_s,b_s)$.

Replace the merged class by its largest free subset. The result is free, has size $g-u-a_s-b_s+z_s$, and lies in an interval of length at most $n(1-1/q)+2$ by the floor formula. Apply the two-sided rank bound at the actual integer length, sum over shifts, and use $\sum_s(a_s+b_s)=2(g-u)$. Rearranging gives the inequality.

The inequality is necessary for a successful deletion. It does not give an upper estimate for its cost, since an odd defect need not survive a particular contraction.

[Finite check](../erdos142-binary-join/merge.py) · [Output](../erdos142-binary-join/merge.log) verifies injectivity and equivalence of freeness in the image and merged class on 7,280 eligible cases for lengths ten, $3\le k\le6$, $2\le q\le6$ and all shifts.

### A single maximum with rank bounds on both sides of its length

Assume A1 fails for fixed $k$, with $Q(M)\ge a_0>1$ along unbounded lengths. Fix $a\in(1,a_0)$ and $b>0$. Write $L=\log\log M$, $T=(21/13)H(M)\log M$, $V=(\log M)^b$ and
$$
 \sigma=\frac{\log a}{\log(TV)},\qquad p=1-\sigma.
$$
There is $n$ with $\log(n/M)=O_{k,a,b}(L^2)$ and $g=r_k(n)$ such that
$$
 \boxed{r_k(y)\le g(y/n)^p\quad(1\le y\le Vn).}
$$
Here $y$ ranges over **all integers** in the indicated range. In particular $\sigma\log\log n\to\log a/(4k-3+b)$. This uses A1 failure, not just failure of the joining estimate.

**Selection.** Let $m=\lfloor M/T\rfloor$ and choose $a<a_1<a_0$. The mixed-prime estimate of B1 gives $\rho_k(m)\ge a_1\rho_k(M)$ eventually. Choose a fixed integer $C$ so large that $(1+1/C)a<a_1$. Maximize $r_k(y)/y^p=\rho_k(y)y^\sigma$ over $1\le y\le CVM$. For $CM\le y\le CVM$, subdivision at $M$ bounds the objective by
$$
 (1+1/C)\rho_k(M)(CVM)^\sigma
 < a_1\rho_k(M)m^\sigma,
$$
since $(CVM/m)^\sigma\to a$. Hence every maximizing $n$ lies below $CM$ and the comparison extends through $Vn$.

If $n<m$, put $u=\lfloor m/(2n)\rfloor$. When $m/n\ge4$ the free product $2nA+B$ of maxima at lengths $u,n$ yields $r_k(m)\ge r_k(u)g$ by separation of second differences. Thus
$$
 (m/n)^\sigma\le\rho_k(n)/\rho_k(m)\le(m/n)/r_k(u)
 \le\exp(O_k(\sqrt{\log(m/n)}))
$$
by the digit lower bound. This gives $\log(m/n)=O(\sigma^{-2})$. The other cases are immediate, proving the claimed log displacement.

**Exact conditions on the same optimizer.** Every maximum $A\subset[0,n)$ spans both endpoints since $r_k(n-1)<g$. Every arithmetic progression $I$ of length $s\le n$ has $|A\cap I|/g\le(s/n)^p$ by restriction. For every $s\le n$, each end interval of length $s$ contains at least $g(1-(1-s/n)^p)\ge pgs/n$ sites by applying the comparison to its complement. For any partition into $q$ progressions with lengths $s_i$, the total variation between the occupied fractions and $s_i/n$ is at most $q^\sigma-1$ by summing the upper bounds and applying concavity.

For integer $t\ge0$ with $n+t\le Vn$, concavity yields
$$
 r_k(n+t)-g\le\lfloor pgt/n\rfloor.
$$
Consequently for $w=\lceil n/(pg)\rceil-1$ the rank is exactly $g$ through $n+w$. In the enlarged interval $[-u,n+w-u)$ for **every** integer $0\le u\le w$, $A$ is still maximum. Each site in $[-w,0)$ or $[n,n+w)$ must therefore complete a progression as its extreme term with $k-1$ sites of $A$. More generally any free subset of any such enlarged interval obtained by dropping $d$ old sites and inserting new ones inserts at most $d$. These restrictions hold for every maximizing $A$ simultaneously.

**Mixed covers without clipping.** For any $2\le q\le V$, choose arbitrary free sets from $[0,n)$ in the $q$ residue rows of $[0,qn)$, with sizes $g-d_i$. Any cover of the mixed progressions by physical sites must cost at least
$$
 qg(1-q^{-\sigma})-\sum_i d_i,
$$
since deletion leaves at most $gq^p$ sites. At $q=2$ this forces a source cover of size at least $g(1-2^{-\sigma})$ for two copies of $A$, since each source pays for at most two physical sites. At $q=\lfloor V\rfloor$ the relative loss for full rows is bounded below by $1-a^{-b/(4k-3+b)}-o(1)$.

The selected $n$ need not retain score excess or be smooth. This result imposes exact short-scale occupancy and simultaneous expansion losses on a single source. A construction violating one of these bounds would exclude A1 failure. The bounds themselves do not yet give that construction.

### A dyadic obstruction with upper bounds at every shorter scale

For every fixed $k$, if the B2 joining rate fails (in particular if A1 fails), there are a constant $c>0$ and unbounded $j$ with $n=2^j$, $g=r_k(n)$, $L=\log j$ such that
$$
 2g/r_k(2n)-1\ge c/L,\qquad
 \frac{r_k(2^{j-d})}{2^{j-d}}\le\frac gn(1+c/L)^d
 \quad(0\le d\le j).
$$
Thus the large next loss occurs with **all** preceding cumulative density increases controlled at the threshold rate. These lengths are selected for rank. The score excess at $2n$ is not asserted.

**Selection.** By the powers-of-two criterion choose $a>0$ and arbitrarily large $p$ with $e_p\log p\ge 3a$, where $e_i=2r_k(2^i)/r_k(2^{i+1})-1$. In $[\lceil p/2\rceil,p]$ there are $O_a(\sqrt p\log p)$ indices with $e_i\log i\ge a/2$ by (152). For each such index exclude from $[a,2a]$ the interval of radius $p^{-2/3}$ around $e_i\log i$. Total excluded length is $O_a(p^{-1/6}\log p)$. Pass to a rapidly increasing sequence of $p$ for which these totals sum to less than $a$, and fix one surviving $c$.

In each interval mark the indices with $e_i\log i\ge c$. Since $p$ is marked and there are $O_a(\sqrt p\log p)$ marks, some run of $w=\lceil(\log p)^3\rceil$ consecutive unmarked indices immediately precedes a mark $j$. On this run $e_i\log i\le c-p^{-2/3}$, hence $e_i\log j\le c$ since $\log(j)/\log(i)=1+O(w/(p\log p))$. Multiply the successive density ratios for $d\le w$. For larger $d$, (152) gives a log ratio at most $C\sqrt d\le d\log(1+c/L)$ eventually. This proves the selection.

**Occupancy of every maximum.** Put $\alpha=\log_2(1+c/L)$. For any maximum $A$ at length $n$ and any nonempty arithmetic progression $I$ in that interval,
$$
 \frac{|A\cap I|}{g}\le (1+O(\alpha))(|I|/n)^{1-\alpha}.
$$
Indeed split the progression in its own order according to the binary expansion of $t=|I|$. Each piece of length $b=2^{j-d}$ costs at most $g(b/n)^{1-\alpha}$. The normalized lengths $x=b/t$ sum to one and each interval $(2^{-h-1},2^{-h}]$ contains at most one. Thus $\sum x^{1-\alpha}=1+O(\alpha)$ by bounding the derivative by $\sum_{h\ge0}(h+1)(\log 2)2^{-h/2}$ for $\alpha\le1/2$.

For a partition into $s$ arithmetic progressions the total variation distance between the occupied fractions and the length fractions is at most $(1+O(\alpha))s^\alpha-1$, by summing positive deviations and using concavity. In particular this is $o(1)$ simultaneously for every partition with $\log s=o(L)$. For $s=2^d$ equal parts the sharper pointwise bound is $(1+c/L)^d/s$ by the original dyadic comparison. These statements include all interval and residue partitions of those sizes and require no exceptional primes.

**Triple packings at these same losses.** For $k=3$ choose any fixed $b>1$, $B=2^{\lceil b\log_2 L\rceil}$, $H=n/B$, $m=g/B$. Then $r_3(H/16)=(1+o(1))m/16$ by the selected upper bound and subdivision. This is precisely the cell estimate needed in the mixed-energy argument below. Its overlap and selection proofs only require that estimate, $B\to\infty$, $H=n^{1-o(1)}$ and the DS energy input. Therefore that argument with $T=P$ applies to every maximum at these parent lengths. In particular $q/m\gg\min(P,B)\to\infty$ and all but $o(q)$ packed heights group into disjoint three-term progressions. The separate common-step theorem uses an additional long-window estimate which is not claimed here.

In fact for every fixed $k$ and every positive odd $h\le2H$, clipping $2A+h$ to $[0,2n)$ removes at most $r_k(H)=O(g/B)=o(g/L)$ sites. Any source cover of mixed progressions in the two rows $2A,2A+h$ after clipping must therefore have size at least
$$
 g-r_k(2n)/2-o(g/L)\ge(c-o(1))g/L,
$$
by deleting it from both rows. To contradict the selected gap it suffices to beat this cost at one such height using the simultaneous occupancy bounds. Those bounds have not yet supplied that upper estimate.

### Smooth selection with the full shorter-length comparisons of B1

The restricted selection below can be enlarged to recover the comparisons at **every** shorter integer $y\le N/K$ as well as every $y=\lceil N/q\rceil$. The selected lengths remain highly divisible. The price is replacing the earlier polynomial list by another polynomial list, in fact of size $O_k(J\log J)$ per starting exponent.

Use the notation and starting multiple $M=tF$ of the next section, so $Q(M)\ge a_0-o(1)$, $J=\lfloor\log_2 X\rfloor$, $D=\lfloor J/(1024k)\rfloor$, $F=2^b W$ and $W=\operatorname{lcm}(1,\ldots,D)^{32k}$. Set
$$
 T=(21/13)H(M)\log M,\quad K=\lceil\log\log M\rceil,\quad
 \sigma=\frac{\log a}{2\log T},\qquad 1<a<a_0.
$$
For all sufficiently large $J$ the following list, independent of $M$ and the ranks, contains a selection $N\in(M/T,M]$ along the failure sequence:
$$
 \mathcal L_J=\{sF/2^h:1\le s\le2D,\ 0\le h\le\lceil4k\log_2 J\rceil+2\}
 \ \cup\ \{t'F/i:1\le t'\le2D,\ 1\le i\le\lceil 2\log J\rceil\}.
$$
Here all indices are integers. The denominator in either family is $D$-smooth and at most $8J^{4k}$. Every listed length is $2D$-smooth and divisible by every $D$-smooth integer up to $J^{4k}$: in the first family $b\gg J$ absorbs the power of two, and in the second use the divisibility of $W$ proved below.

The selection satisfies
$$
 Q(N)\ge\sqrt a-o(1),\qquad
 \frac{\rho_k(y)}{\rho_k(N)}\ge\min(N/y,T)^\sigma
$$
for all the indicated $y\ge1$. In particular every $D$-smooth $q\le J^{4k}$ gives this comparison at the integer $N/q$ without rounding. Partitioning a single optimizer at $N$ modulo any such $q$ gives exactly $q$ rows of identical length.

**Proof.** Fix $a<a_1<a_2<a_0$, set $\sigma_1=\log a_1/(2\log T)$, and use B1 to get $\rho_k(y)\ge a_2\rho_k(M)$ for $y\le M/T$. Minimize $\rho_k(l)l^{\sigma_1}$ in $(M/T,M]$ over the first family restricted to $l\le M/K$ together with $M/i$ for integers $1\le i\le K$. These are all listed since $K\le\lceil2\log J\rceil$ and $K<D$. The minimum exists and $\rho_k(N)\le\sqrt{a_1}\rho_k(M)$. At price $H(M)$, splitting $M$ into pieces of length at most $N$ costs a factor $\lceil M/N\rceil N/M\le1+1/K$ in score density, with equality to one for the exact divisors. The price correction below is $1-o(1)$ uniformly. Thus $Q(N)\ge a_0/\sqrt{a_1}-o(1)$, sufficient for the claim.

If $y\le M/T$, the prime bound already gives a ratio at least $a_2/\sqrt{a_1}>\sqrt a$. For $M/T<y\le M/K$, choose the least $h\ge0$ with $2^h y/F\ge D/2$. It exists within the displayed range since $F<2^{J+1}/D$, $M\ge2^J$ and $T<J^{4k}$. Also $2^h y/F\le2D$, by minimality or $y\le M$. Rounding down the numerator gives a first-family length
$$
 z=\lfloor2^h y/F\rfloor F/2^h,\qquad (1-2/D)y\le z\le y.
$$
Whether $z>M/T$ or not, $\rho_k(z)/\rho_k(N)\ge\min(N/z,T)^{\sigma_1}$ by minimization or the prime bound. Since $r_k(y)\ge r_k(z)$, the logarithmic loss is at most $-\log(1-2/D)=O(1/J)$. For each required $y<N$, $N/y\ge 3/2$ eventually. The margin $(\sigma_1-\sigma)\log(3/2)\gg1/\log J$ absorbs this loss.

Finally if a required $y>M/K$ and $y<N$, we must have $N=M/i$ and $y=\lceil N/q\rceil$ with $q\ge2$. Here $iq<K$ since $M/K$ is integral and $\lceil M/(iq)\rceil>M/K$. Thus $iq$ divides $M$, and $y=M/(iq)$ belongs to the minimization. This gives the comparison directly. The case $y=N$ is automatic.

The selected lengths need not divide the starting length when chosen from the first family. Exact common row lengths alone give no upper bound for the combined cost in (259).

### A1 reduces to highly divisible smooth lengths, with no preliminary rank hypothesis

Fix $k\ge3$. Put $J=\lfloor\log_2 X\rfloor$, $D=\lfloor J/(1024k)\rfloor$, $U=\operatorname{lcm}(1,\ldots,D)$ and $W=U^{32k}$. For each sufficiently large $J$ fix the following list independently of $X$ and any ranks. Choose the least nonnegative $b$ with $F=2^b W\ge 2^J/D$. Take
$$
 N=tF/d,\qquad 1\le t\le2D,\quad 1\le d\le J^{4k},\quad d\text{ has no prime factor above }D.
$$
There are at most $2DJ^{4k}$ entries. Every entry is an integer with no prime factor above $2D$, and **every** integer up to $D$ divides it. In fact every $D$-smooth integer up to $J^{4k}$ divides it.

If A1 fails with $Q(X)\ge a_0>1$ along unbounded lengths, then for each $1<a<a_0$ there are unbounded entries $N$ with
$$
 Q(N)\ge\sqrt a-o(1),\qquad
 \frac{\rho_k(N/q)}{\rho_k(N)}\ge\min(q,T)^\sigma
 \quad(1\le q\le J^{4k},\ q\text{ is }D\text{-smooth}),
$$
where $T=(21/13)H(tF)\log(tF)$, $\sigma=\log a/(2\log T)$ and $Q$ is the A1 score ratio. In particular it suffices to prove the B2 halving rate **only on these listed lengths retaining fixed score excess**. The unconditional dyadic rank hypothesis of the next section is unnecessary on this enlarged list.

**Divisibility and rounding.** We have $\log_2 U\le4D$. Indeed the prime powers in $(s,2s]$ contribute at most one factor per prime to the lcm ratio, each dividing $\binom{2s}{s}$ by the factorial valuation formula. Sum the bounds $2s$ for the binary logarithm up to the next power of two. Thus $W\le2^{J/8}$ and $2^J/D\le F<2^{J+1}/D$. For each prime $p\le D$,
$$
 32k\lfloor\log_p D\rfloor\ge16k\log_p D\ge8k\log_p J
$$
eventually, so $W$ contains every $D$-smooth integer up to $J^{8k}$ as a divisor. Apply this to $dq$.

Round $X$ up to $M=tF$ with $t=\lceil X/F\rceil\le2D$. The score cannot decrease by monotonicity of length and price. The rank increases by at most $r_k(F)=o(r_k(X))$. Indeed if $u=\lfloor X/(2F)\rfloor$, the product of maxima $2F A+B$ at lengths $u,F$ fits in $[0,X)$ and is free. Second differences of the low coordinates are strictly smaller than $2F$ in magnitude, forcing both coordinate words affine, and $u\to\infty$. Hence $Q(M)\ge a_0-o(1)$.

**Selection.** By the mixed-prime estimate in B1, $\rho_k(y)\ge a\rho_k(M)$ for every integer $y\le M/T$ eventually. Here $T<J^{4k}$. Minimize $\rho_k(M/d)(M/d)^\sigma$ over smooth $d<T$ including one. The winner $N=M/d$ satisfies $\rho_k(N)\le\sqrt a\rho_k(M)$. Since $M$ partitions exactly into $d$ copies of length $N$, the score density at common price $H(M)$ cannot decrease upon passing to $N$. The price change to $H(N)$ costs a relative $o(1)$ by the deletion estimate below, since $\log d=O_k(\log J)$. This gives the claimed excess. If $dq<T$, comparison with $dq$ proves the density bound. Otherwise $N/q\le M/T$ and the prime estimate gives at least $\sqrt a$ times the selected density.

**Rounded subdivisions as well.** Uniformly for integers $2\le q\le N$,
$$
 \log\frac{\rho_k(\lceil N/q\rceil)}{\rho_k(N)}
 \ge (1-o(1))\sigma\log\min(q,T).
$$
For $q\le D$ this is exact. More generally take any integer $y$ with $u=N/y\ge D/2$. Choose the largest power of two $v\le\min(u,T)/(\log J)^2$. Then $v\le J^{4k}$, $v\mid N$, and subdivision of $N/v$ into intervals of length at most $y$ gives
$$
 \log\frac{\rho_k(y)}{\rho_k(N)}
 \ge\sigma\log v-\log(1+v/u)
 \ge\sigma\log\min(u,T)-O_k(\log\log J/\log J).
$$
For $q>D$ take $y=\lceil N/q\rceil$, so $u\ge q/2$. The desired main term is bounded below by a positive constant depending on $a,k$, and the additive error is negligible. This does not give every comparison for arbitrary intermediate lengths $y$ with $1<N/y<D/2$.

At $q=2$ this recovers the scaled lower bound $\log a\,\log 2/(2(4k-3))$ for the log density gap times $\log\log N$. Thus A1 is equivalent to absence of fixed score excess on this explicit list. No exclusion of such excess or of the optimizer packings in (259) is proved here.

### A dyadic score test with a weaker unconditional rank requirement

Fix $k$ and write $Q(N)=C_{H(N)}(N)/r_k(N)$ with the A1 price. Set $R_j=r_k(2^j)$, $e_j=2R_j/R_{j+1}-1$, $E=\limsup_j e_j$, $A=\limsup_j Q(2^j)$. Then
$$
 A\le\limsup_N Q(N)\le A\min\{2,1+4E/(1-E^2)\}.
$$
Take the second factor inside the minimum as infinity for $E=1$. In particular if $e_j=o(1)$ then fixed score excess transfers to dyadic lengths with arbitrarily small loss. This first condition needs no logarithmic rate.

**Price and carries.** At a price $v$ any maximizing set of size $s$ and edge count $p$ has $kp\le vs$, by deleting each vertex in turn. Hence $p/v\le C_v/(k-1)$ and for $u\le v$,
$$
 C_u\ge C_v\left(1-\frac{v/u-1}{k-1}\right).
$$
For $2^j\le N<2^{j+1}$ split $N$ into its binary pieces. At a common price their scores sum to at least the score of the whole interval by ignoring crossing progressions. Use only piece exponents $i\ge j-\lfloor j^{2/3}\rfloor$. Then $H(N)/H(2^i)=1+O_k(j^{-1/3})$ and the discarded pieces have total length $O(2^{j-j^{2/3}})=o(R_j)$ by (152).

Write $S(N)$ for the sum of the dyadic ranks of the binary pieces. For finite $A$ this gives $C_{H(N)}(N)\le(A+o(1))S(N)+o(R_j)$. Add the binary pieces of $b=2^{j+1}-N$. Each column has at most one carry since there are only two summands. Using $r_k(N)+S(b)\ge R_{j+1}$ gives
$$
 0\le S(N)-r_k(N)\le\sum_{i=0}^j (2R_i-R_{i+1}).
$$
A direct estimate valid for all $E$ is obtained by dividing the carry sum by $R_j$ and using (152). For fixed $d\ge1$,
$$
 \limsup_j R_{j-d+1}/R_j\le ((1+E)/2)^{d-1}.
$$
For $E<1$ the term $i=j$ contributes at most $2E/(1+E)$ in the limit, since $\Delta_j/R_j=2e_j/(1+e_j)$ for $\Delta_j=2R_j-R_{j+1}$. The remaining terms contribute at most $2E/(1-E)$ by the geometric series, with exchange of sum and upper limit justified by the summable envelope in the powers-of-two criterion below. Their sum is $4E/(1-E^2)$. Independently, monotonicity in length and price gives $C_{H(N)}(N)\le C_{H(2^{j+1})}(2^{j+1})$ and $R_{j+1}\le2r_k(N)$, proving the cap of two. Infinite $A$ is immediate.

**A sufficient pair of dyadic tests for A1.** It suffices to show both
1. $e_j\to0$ unconditionally.
2. On dyadic lengths $N=2^{j+1}$ retaining any fixed positive score excess, $e_j=o(1/\log j)$.

Indeed if the first holds and A1 fails, the comparison gives dyadic $M$ with $Q(M)\ge a>1$. Put $T=(21/13)H(M)\log M$. By the mixed-prime estimate in B1, $\rho_k(t)\ge B\rho_k(M)$ for all $t\le M/T$ with $B=a-o(1)$. Fix $0<\theta<1$, put $\sigma=\theta\log B/\log T$ and minimize $\rho_k(l)l^\sigma$ over **dyadic** $M/T<l\le M$. The minimizer $N$ has $\rho_k(N)\le B^\theta\rho_k(M)$. Exact subdivision at price $H(M)$ and the price comparison above give $Q(N)\ge a^{1-\theta}-o(1)$. For every dyadic $t<N$,
$$
 \frac{\rho_k(t)}{\rho_k(N)}
 \ge \min\{(N/t)^\sigma,B^{1-\theta}\}.
$$
This follows by minimization inside the window and the prime estimate below it. In particular $1+e_j\ge2^\sigma$ at $N=2^{j+1}$ eventually. Thus
$$
 \liminf (\log j)e_j\ge \frac{\theta\log a\,\log 2}{4k-3},
$$
contradicting the second test. This selection preserves all exact dyadic subdivisions but does not assert the rounded non-dyadic comparisons of B1. Neither test has been established in general.

### A powers-of-two criterion for the two-piece joining problem

For every fixed $k\ge3$ write $r=r_k$, $J_k(N)=2r(\lceil N/2\rceil)-r(N)$ and
$$
 D_j=\max_{2^j\le N<2^{j+1}} J_k(N)/r(N),\qquad
 e_i=J_k(2^{i+1})/r(2^{i+1}).
$$
Then
$$
 \limsup_{i\to\infty}(\log i)e_i
 \le \limsup_{j\to\infty}(\log j)D_j
 \le 6\limsup_{i\to\infty}(\log i)e_i.
$$
In particular the little-oh joining estimate in B2 holds for all lengths if and only if it holds on powers of two. Moreover, uniformly in integers $s\ge0$, $M\ge1$,
$$
 \sum_{j=s}^{s+M-1}D_j\ll_k\sqrt M.
$$
Thus in $[J,2J)$ at most $O_k(\sqrt J(\log J)^2)$ blocks contain any relative loss above $(\log J)^{-2}$, removing the earlier $\log\log J$ factor for this test.

**Binary addition.** Fix $N$ in block $j$, put $n=\lceil N/2\rceil$, $b=2^{j+1}-N$, and $\epsilon=2n-N$. Split each of $n,n,b$ separately into its binary powers. Write $R_i=r(2^i)$ and $\Delta_i=2R_i-R_{i+1}$. Subadditivity bounds $2r(n)+r(b)$ by the sum of the ranks of the pieces. Each binary carry joining two pieces of size $2^i$ decreases this sum by $\Delta_i$. The final lengths are $2^{j+1}$ and possibly a unit. Since $r(N)+r(b)\ge R_{j+1}$,
$$
 J_k(N)\le \epsilon+\sum_{i=0}^j c_i\Delta_i,
 \quad c_i=\left\lfloor\frac{2(n\bmod 2^{i+1})+(b\bmod 2^{i+1})}{2^{i+1}}\right\rfloor.
$$
Indeed $c_i$ counts carries out of the low $i+1$ bits. It is at most two, and $c_j=1$ because all three summands are below $2^{j+1}$.

**Summing the bound.** Monotonicity gives
$$
 D_j\le R_j^{-1}+2e_j+2\sum_{d=1}^j (R_{j-d+1}/R_j)e_{j-d}.
$$
By (152) each ratio is at most $w_d=2^{1-d}\exp(C\sqrt{d-1})$, a summable sequence. Also $\sum_j 1/R_j<\infty$ by the digit lower bound. On every interval of $M$ nonnegative indices the sum of $e_i$ is $O_k(\sqrt M)$, since $e_i\le1$, $e_i\le2\log(1+e_i)$ and the logarithms telescope to the density drop in (152). Extend $e_i$ by zero at negative indices and sum the convolution to prove the uniform interval bound.

**Limsup.** The first inequality follows from $e_i\le D_{i+1}$. If the left limsup is finite then $e_i\to0$. For fixed $d\ge1$, $R_{j-d+1}/R_j\to2^{1-d}$ by multiplying the successive ratios $(1+e_i)/2$. Terms with $d>j/2$ contribute $o(1)$ after multiplication by $\log j$, by the exponential tail of $w_d$. For $d\le j/2$, $(\log j)e_{j-d}$ is uniformly bounded for large $j$, so one can pass to the limsup after truncation and then send the truncation to infinity. The factor is $2+2\sum_{d\ge1}2^{1-d}=6$. Finally $\log\log N=\log j+O(1)$ in block $j$.

[Exhaustive check](../erdos142-binary-join/check.py) · [Output](../erdos142-binary-join/check.log) verifies the carry identity and inequality in 113,505 cases over all 7,567 normalized monotone subadditive unit-increment profiles through length 16. This reduction does not transfer the B1 score inequality itself to powers of two. A failure forcing positive scaled joining loss would force positive scaled dyadic loss, which still needs exclusion.

### Many groups with a common step on a density-one set of dyadic exponents

For triples, take a large integer $J$, $l=\lfloor J^{1/4}\rfloor$, $D=2^{\lceil20\sqrt J\rceil}$. For all but $o(J)$ integers $j\in[J,2J]$ take $n=2^j$, $B=2^l$, $H=n/B$, $g=r_3(n)$ and $m=g/B$. Use the mixed-energy packing below with $T=P$, giving a set of $q$ packed odd heights. For **each** integer $1\le a\le D$, the same packed set admits the following grouping, which may depend on $a$.

* There are $\gg (q/(m\log J))^2$ distinct even steps divisible by $a$ and at most $H/D$.
* Each step supports $\gg qaD/H$ disjoint three-term progressions of packed heights. All progressions retained across these groups can be taken disjoint simultaneously, so all site and pair restrictions persist. In particular the number per group is at least $2^{\sqrt J}$ for large $J$.

**Two length scales.** Use $a_j=j-\log_2 r_3(2^j)$ from the digit argument below, which gives $a_j\le 5\sqrt j$ for large $j$ (the loss is at most $3\lfloor\sqrt j\rfloor+\log_2(2\sqrt j)+\lfloor\sqrt j\rfloor$). For any positive integer $w<J$,
$$
 \sum_{j=J}^{2J}(a_j-a_{j-w})\le w a_{2J}
$$
by cancellation and nonnegativity. All increments are nonnegative. With $w=l+4$ the mean is $O(J^{-1/4})$, so outside $o(J)$ exceptions the increment is at most $J^{-1/8}$. This is enough for the cell estimate below. With $w=l+2\lceil20\sqrt J\rceil$ the mean is $O(1)$, so outside $o(J)$ exceptions the increment is at most $\log_2\log J$. Consequently
$$
 D^2 r_3(H/D^2)\le m\log J.
$$
The denominator $H/D^2$ here is an integer length. Moreover $q/(m\log J)\to\infty$. Indeed (558) at length $H$ bounds every block energy by $o(m^3/(\log H)^2)$, and the triple-free density estimate used in DS gives $H/m\gg(\log H)^2$. Thus both $P$ and $B$ exceed $\log J$ by a diverging factor, and $q/m\gg\min(P,B)$.

**Counting steps.** Split the interval $(H,2H]$ into $D$ intervals of length $H/D$ and then split each by residue modulo $a$. Each piece is a progression of length at most $\lceil H/(Da)\rceil$. It splits into at most $\lceil D/a\rceil$ progressions of length at most $H/D^2$. Hence any subset with no three-term progression inside a piece has size at most
$$
 R_0=2m\log J,
$$
by subdivision and $Da\lceil D/a\rceil\le2D^2$. In any remaining set of at least $q/2$ heights there are at least $q^3/(64 R_0^2)$ within-piece progressions. Indeed sample with probability $4R_0/q$ and delete one point per surviving progression, leaving at most $R_0$ points.

Put $b=\lfloor qaD/(100H)\rfloor$. The digit bound and $q\ge m$ give $qD/H\ge 2^{20\sqrt J-5\sqrt{2J}}$, so $b\ge2^{\sqrt J}$. After using fewer than $q^2/(256R_0^2)$ distinct steps, each for exactly $b$ disjoint progressions, fewer than half the heights have been used. In fact the number of possible steps is at most $H/(Da)$, so at most $3bH/(Da)\le3q/100$ heights can have been removed. Each used step accounts for at most $q$ progressions in the remaining set, by the choice of starting point. Thus unused steps still account for at least $q^3/(128R_0^2)$ progressions. Some unused step supports at least $q^3 Da/(128 R_0^2 H)$ of them. For a fixed step one progression meets at most five including itself, since the starts differ by at most two steps and are congruent modulo the step if they meet. Greedy selection therefore supplies $b$ disjoint progressions for large $J$. Iterate, proving the claims.

This uses only the original packing once per choice of the further deletions. It supplies common steps for groups of three-term lists. The starts are unrestricted, and no conclusion is drawn for longer lists or a prescribed odd-multiple pattern. Even a density-zero exceptional set of exponents could contain the B1 obstruction.

### Simultaneously packed three-term progressions of heights

The odd rounds below can be grouped into disjoint three-term arithmetic progressions, losing only a vanishing fraction of the heights. There is also a version using just the average overlap of difference counts between blocks.

**Parameters.** Retain the dyadic lengths and blocks below. For indices $i<j<l$ with $i+l=2j$ use the three full block sets $A_i,A_j,A_l$ and coefficients $b_i=1,b_j=-2,b_l=1$. For each pair of indices $p,r$ in this progression put
$$
 F_{pr}=\sum_t \#\{(x,y)\in A_p\times A_r:b_px+b_ry=t\}^2.
$$
The roles in $F_{pr}$ are specific to the index progression. This quantity is the inner product of the two dilated difference counts, since difference counts are symmetric. Define
$$
 R=\frac{1}{B^2}\sum_{i<j<l,\ i+l=2j}(F_{ij}+F_{il}+F_{jl}),\qquad
 P=\min(H/m,m^3/R).
$$
Use infinity for the quotient at zero. For each $1\le T\le P$, with a sufficiently small absolute $c$, after any further deletion of at most $cTg^2/n$ sites per height there is a simultaneous packing of $\lfloor cTg^2/n\rfloor$ triples per height at
$$
 q\gg\min(Tm,BH/T)
$$
odd heights in $(H,2H)$. Here and below the further deletions come after the common and overlap deletions specified in the next sections. By Cauchy–Schwarz $F_{pr}\le\sqrt{E(A_p)E(A_r)}$. Since each block occurs in $O(B)$ index progressions, $R\ll B^{-1}\sum_i E(A_i)$. In particular $P\to\infty$, and a few exceptional blocks need not determine the packing size.

**Proof of the parameter change.** For the overlap and large site-loss exclusions use the original worst-block $K\to\infty$ below, which suffices to retain $\gg B^2m^3$ triples. For each fixed site $v$ in a fixed role, the squared norm over heights of its contribution from one index progression is bounded by $F_{pr}$ for the other two roles. Fixing $v$ just translates the sum coordinate. Cauchy–Schwarz over at most $O(B)$ index progressions through its block, followed by summing over $O(m)$ sites per block, gives
$$
 \sum_{h,v}d_{h,v}^2\ll Bm\sum_{i,j,l}(F_{ij}+F_{il}+F_{jl})
 = B^3mR\le B^3m^4/T,
$$
where the sum ranges over the stated index progressions. Trim at $CBm/T$ and apply the selection argument below with $T$ replacing $K$. This proves the count. In particular $R\le Lm^4/H$ suffices for order $g/L$ per height when $1\le L\le H/m$.

**Grouping.** Take any such $T\to\infty$. Then $q/m\gg\min(T,B)\to\infty$ since $T\le H/m$. The packed heights lie in an interval of length $H$, where $r_3(H)\le16r_3(H/16)=(1+o(1))m$. Greedily remove nonconstant three-term progressions until none remains. At most $(1+o(1))m=o(q)$ heights remain, so $(1-o(1))q/3$ disjoint progressions inherit all packing restrictions simultaneously. Their steps are even. The same reasoning permits the three heights of each progression to be congruent modulo any one chosen integer $a=o(q/m)$, by working separately in the residue classes and leaving at most $a r_3(H)$ unused.

There are also $\gg q^3/m^2$ distinct progressions before insisting on disjointness. If there are $Z$, independently sample each height with probability $p=2r_3(H)/q<1$. Deleting a point per surviving progression gives $pq-p^3 Z\le r_3(H)$ by expectation, proving the claim.

This does not force prescribed ratios $1:3:5$, a common step across lists, or the longer lists in (259). The rank comparison is for the dyadic subsequence and does not assert flatness at the B1 lengths.

### Odd packings controlled by the energy of individual blocks

Keep the dyadic subsequence, $B,H,m=g/B$ and overlap deletions below. For block sets $A_i$ of the original maximum put
$$
 K=\min\left(H/m,\ m^3/\max_i E(A_i)\right),
$$
where $E(A_i)$ denotes additive energy. Then $K\to\infty$ by DS and the triple-free density bound. There are simultaneous odd rounds at
$$
 \gg \min(Km,BH/K)
 \quad\text{distinct heights in }(H,2H),\qquad
 s=\lfloor c K g^2/n\rfloor
$$
triples per height for an absolute $c>0$. Further arbitrary deletions of at most $c g^2 K/n$ sites **at each height** are permitted before selecting the rounds. The count improves on order $m$ since $BH/K\ge Bm$.

**Use different blocks.** Index the blocks from zero. Take indices $i<j<l$ in arithmetic progression from the good blocks below, excluding the last two blocks. There are $\gg B^2$ choices, since each of the $o(B)$ excluded indices spoils $O(B)$ choices. Take $x,z$ in the last quarters of blocks $i,l$ respectively, residues zero and one modulo four, and $y$ in the first quarter of block $j$ in residue zero. Then $h=x+z-2y$ is odd in $(H,2H)$, since the block offsets cancel. These choices supply $\gg B^2m^3$ triples.

The overlap proof below applies for each fixed index progression. In the equation $w=v+ah$ the new site lies within four blocks of the block of $v$, and the same zero-coefficient exceptions are impossible. Mixed energies cost $O(m^3/K)$ per index progression by the four-factor bound. For discarding heights with excessive site loss, the sum of squares of the height counts for each index progression is $O(m^5/K)$ by fixing $y$ and applying the same mixed energy bound to the endpoints. Take $\epsilon=K^{-1/2}$ in the argument below to lose $O(m^3K^{-1/4})$ per progression. Thus $\gg B^2m^3$ triples remain on heights with $o(g)$ overlap loss.

**Trim local degrees.** Let $d_{h,v}$ count remaining triples at height $h$ containing site $v$. For fixed $v$ and fixed index progression containing its block, the other two variables enter the defect with nonzero coefficients. Their count as a function of $h$ has squared norm $O(m^3/K)$ by the mixed energy bound. There are $O(B)$ index progressions through a block. The triangle inequality for the norm, followed by summation over the $g$ sites, gives
$$
 \sum_{h,v}d_{h,v}^2=O(B^3m^4/K).
$$
Discard every triple incident to a degree above $D=C Bm/K$. This costs at most the displayed sum divided by $D$, so a large absolute $C$ retains a constant fraction. The extra site deletions cost at most $H(c Kgm/H)D=c C B^2m^3$. Choose $c$ sufficiently small.

**Select simultaneously.** Each chosen triple now excludes $O(D)$ triples locally. Globally each source pair occurs in $O(m)$ triples since two assigned blocks determine the third for fixed roles, and the third site determines the height. Greedily select as below until no eligible triple remains, closing heights at $s$. The local exclusions cost $O(HsD)=O(c C B^2m^3)$. If $q$ heights close, their discarded triples cost at most $qgD$. To account for pair exclusions one must count selections even at unfilled heights. Process one height at a time, undoing all its tentative choices if it fails to reach $s$. Within a trial, pair conflicts are already local conflicts. Thus only the $qs$ permanently selected triples can exclude triples across heights, at cost $O(qsm)$. Every triple in a failed trial was either excluded by earlier permanent selections or met some tentative selection locally, counting each tentative choice itself. Consequently
$$
 B^2m^3\ll q(gD+sm),
$$
which gives the asserted minimum.

**Scale.** For example if $\max_i E(A_i)\le Lm^4/H$ with $L\ge1$, this already gives rounds of order at least $g/L$ up to integer rounding. DS alone does not give this hypothesis. Such rounds certify a lower bound on combined cost on the chosen heights. They neither select a prescribed progression of heights nor give the upper bound in (259).

### Overlap deletions preserve large counts and odd packings on the dyadic subsequence

Use the dyadic lengths and notation of the next section. Write $m=g/B$, let $A$ be any maximum, and start from any common $E$ missing $o(g)$ sites of $A$. Remove the last two blocks for clipping. At height $h$ remove both ends of every pair of $A$ at distance $h$ or $2h$, obtaining $E_h$. There are at least $n^{1-o(1)}$ odd heights in $(H/2,H)$ with $|E_h|=g-o(g)$ and
$$
 S_h^+(E_h)\ge n^{3/2-o(1)}.
$$
The same holds separately for the minus sign. For odd defects there are $\gg m$ odd heights in $(H,2H)$ supporting simultaneous rounds of $\lfloor c g^2/n\rfloor$ triples each in $E_h$, disjoint within each height and sharing no pair globally, for an absolute $c>0$. These conclusions use the energy input of [DS](ERDOS_142.md#ds-energy-bound-for-the-full-collision-deletion).

**One counting argument.** Every block has $O(m)$ sites of $A$ by the cell bound below. Each block set and each union of a bounded number of consecutive blocks has additive energy $o(m^3)$ uniformly. Indeed (558) at length $H$ gives this on single blocks since $r_3(H)\le16r_3(H/16)=O(m)$. For bounded unions expand the quadruple count and apply Cauchy–Schwarz twice. More generally, for four such sets and four nonzero integer coefficients the count of solutions to a linear equation is at most the product of the fourth roots of their energies. Group two variables on each side, apply Cauchy–Schwarz to their sum counts, and bound each squared norm by Cauchy–Schwarz on the two difference counts. Nonzero dilations preserve energy.

Use the same first and last quarters as below for the two even-defect counts. For odd defects take $y$ in the first quarter and endpoints $x,z$ in the last quarter, respectively in residues zero and one modulo four. Each of the three counts starts with $\gg Bm^3$ triples. In each case write $h=\lambda(x+z-2y)$ with $\lambda=1/2,-1/2,1$ respectively.

A lost triple has some $w\in A$ with $w=v+jh$, $v\in\{x,y,z\}$ and $j\in\{-2,-1,1,2\}$. The site $w$ lies within four blocks of the original block. After clearing denominators all four coefficients are nonzero except when $v=y,j\lambda=1/2$ or $v$ is an endpoint and $j\lambda=-1$. In the first exception $w=(x+z)/2$, impossible in $A$. In the second $w$ is the reflection of the other endpoint about $y$, also impossible. Thus overlap deletion costs $o(Bm^3)$ triples.

**Discarding heights with large loss of sites.** Let $p_h=|A\cap(A+h)|$. For $0<h<2H$ we have $\sum_h(p_h+p_{2h})=O(gm)$ by the block bound. In one block let $T_h$ count the original triples of one type. Then $\sum_h T_h^2=o(m^5)$ because for each fixed $y$ the squared norm of the endpoint sum counts is at most the block energy, and we sum over $O(m)$ choices of $y$ by the triangle inequality in $\ell^2$. At most $O(m/\epsilon)$ heights have $p_h+p_{2h}>\epsilon g$. Their contribution per block is $o(m^3)$ by Cauchy–Schwarz for fixed $\epsilon>0$, hence also for some $\epsilon\to0$ sufficiently slowly by uniformity. Discard these heights. We still have $\gg Bm^3$ surviving triples in each count. Since one height contributes $O(Bm^2)$, at least $\gg m$ heights each contribute $\gg Bm^3/H$ by thresholding. Division by $\sqrt g$ yields the two square-root claims.

**Simultaneous odd rounds.** Use all surviving odd triples. Selecting one excludes $O(m)$ triples through its sites at that height, since the second site in its block determines the third for fixed roles. It also excludes $O(m)$ triples sharing any of its pairs over all heights, since the third site determines the height. Greedily select until no eligible triple remains, closing each height once it reaches $s=\lfloor c gm/H\rfloor$. The ordinary exclusions cost $O(Hsm)=O(c Bm^3)$, less than half the initial supply for small enough $c$. Thus $\gg m$ heights must have closed, as each accounts for only $O(Bm^2)$ additional exclusions. Keep those rounds. Here $gm/H=g^2/n$.

The packing argument tolerates further arbitrary deletions of $o(g^2/n)$ sites per height, by the same local degree bound. This scale can be much smaller than the demand in (259). The heights need not form a prescribed list, and the dyadic lengths have not been shown to be B1 exceptions.

### Large midpoint multiplicities on small odd shifts of genuine maxima

There are infinitely many lengths $n$ with a scale $H=n^{1-o(1)}=o(n)$ such that the following holds for **every** maximum triple-free $A$ of size $g=r_3(n)$ and every $E\subseteq A$ retaining $g-o(g)$ sites. For either sign separately, at least $n^{1-o(1)}$ odd heights $H/2<h<H$ satisfy
$$
 S_h^\pm(E)=\sum_{y\in E}\sqrt{\#\{x<z\text{ in }E:x+z=2(y\pm h)\}}
 \ge n^{3/2-o(1)}.
$$
In fact the mean over these odd heights has the same lower order. Thus a uniform linear bound or even a linear average over that whole interval fails before height-dependent thinning.

**Choice of lengths.** Write $a_j=j-\log_2 r_3(2^j)$. This sequence is nondecreasing by subdivision and $a_j=O(\sqrt j)$. For the latter take $b=\lfloor\sqrt j\rfloor$, $m=2^{\lfloor j/b\rfloor-1}$, and $b$ digits from $[0,m)$ in base $2m$. A most frequent squared norm gives at least $m^b/(1+bm^2)$ vectors. They are triple-free since digit sums have no carries and a nontrivial midpoint has strictly smaller squared norm than the average at the endpoints. They fit below $2^j$.

For large $J$ partition as much of $[J,2J]$ as possible into consecutive intervals of length $l+4$, where $l=\lfloor J^{1/4}\rfloor$. Some interval ending at $j$ has increment $O(J^{-1/4})$ by averaging. Take $n=2^j$, $H=2^{j-l}$ and $B=n/H$. Then
$$
 r_3(H/16)=(1+o(1))g/(16B).
$$
Split each of the $B$ consecutive length-$H$ blocks into quarters and each quarter into four residue classes modulo four. Every cell is a progression of length $H/16$, so its occupancy is at most $r_3(H/16)$. The sum of deficits from these upper bounds in $E$ is $o(g)$. Thus all but $o(B)$ blocks have every cell occupied at least $g/(32B)$ times.

**Counting.** For the plus sign take $y$ in residue one of the first quarter and $x<z$ in residue zero of the last quarter of the same good block. Then $(x+z)/2-y$ is odd and strictly between $H/2$ and $H$. Reverse the quarters for the minus sign. Each sign supplies at least $c g^3/B^2$ representations for an absolute $c>0$. One height supplies at most $g^2$, since an endpoint pair determines $y$. Hence at least $c g/(2B^2)$ heights each supply at least $c g^3/(2HB^2)$ representations, by discarding the smaller counts. Each center has multiplicity at most $g$, so division by $\sqrt g$ proves the claim, including the mean by summing directly. Here $B=n^{o(1)}$ and $g=n^{1-o(1)}$.

**Limits.** One may delete the last length-$H$ block in advance since it contains $O(g/B)$ sites. The argument gives no guarantee that the two signs use the same heights, that the large counts survive deletion of overlaps or an odd cover chosen separately for each height, or that these lengths are B1 exceptions. In particular the conclusion below about square roots under absence of odd defects remains conditional.

### How far insertion conflicts can concentrate

Use the two disjoint $k$-free sets $C,D$ of size $t$ below, with $d=r_k(n)-t$ and $u=|U_D|$ individually insertable sites in $D$. For every progression in $C\cup U_D$ choose one of its old sites in $C$ and charge it once there. Every such progression has an old site because $D$ is free, and at least two new sites by individual insertability. Sort the charges $a_1\ge\cdots\ge a_t$. For **every** assignment and $0\le j\le t$,
$$
 u^2\le(d+j)\left(u+2\sum_{i>j}a_i\right).
$$
Indeed remove the $j$ highest charged old sites. Every surviving progression was charged outside them. On the same $u$ new sites choose one graph edge per surviving progression as below. Its independence number is at most $d+j$, giving the stated bound. In particular $d=0$ forces $u=0$.

For $u>d>0$ this yields a constraint even on the square roots of the charges,
$$
 \sum_{i=1}^t\sqrt{a_i}\ge
 \frac{u}{\sqrt 2}\sum_{l=d}^{u-1}\frac1{\sqrt{l(l+1)}}
 \ge \frac{u}{\sqrt 2}\log\frac{u+1}{d+1}.
$$
To prove it put $F(j)=(u^2/(d+j)-u)_+/2$ and $b_i=F(i-1)-F(i)$. The $b_i$ decrease by convexity, with $F(t)=0$. For $z>0$,
$$
\sum_i\min(a_i,z)=\min_{0\le j\le t}\left(jz+\sum_{i>j}a_i\right)
\ge\min_j(jz+F(j))=\sum_i\min(b_i,z).
$$
Integrate against $z^{-3/2}dz/4$ on the positive axis to obtain the square-root comparison. The nonzero $b_i$ equal $u^2/(2l(l+1))$ for $d\le l<u$. Compare $1/(l+1)$ with the integral of $1/x$ from $l+1$ to $l+2$.

**Consequence for (252).** In the absence of odd defects every surviving progression has its old site at the midpoint. Thus $a_i$ counts endpoint pairs from the individually insertable sites at that center. The full opposite midpoint multiplicities dominate those counts. If $d=o(g)$, a bound of $O(g)$ on the sum of square roots of full multiplicities in each direction suffices for $t-o(g)$ witnessed centers in both directions. Indeed $u\ge\epsilon g$ along a subsequence would force the displayed logarithm to diverge. This allows superlinear total multiplicity. It does not prove the square-root bound for an optimizer or exclude full odd packings.

[Finite check](../erdos142-insertion/tails.py) · [Output](../erdos142-insertion/tails.log) includes all 8,252 ordered disjoint pairs of equal positive size for triples through length ten. The 30,276 tail comparisons use integers. The square-root check uses floating point.

### Two directions of insertion into an optimizer

Let $C,D$ be disjoint $k$-free sets of equal size $t$ in $[n]$, $g=r_k(n)$ and $d=g-t$. Let $U_D$ consist of sites individually insertable into $C$ from $D$, with $u_D=|U_D|$. Let $e_D$ count progressions in $C\cup U_D$ using at least two sites of $U_D$. Define the reverse quantities by interchange. Then
$$
u_D^2\le d(u_D+2e_D).
$$
Indeed choose a pair of new sites from each such progression and make those pairs graph edges. Any independent set can be inserted simultaneously, so has size at most $d$. Taking vertices earlier than all neighbors in a random ordering yields expected size $\sum_x(1+\deg x)^{-1}\ge u_D^2/(u_D+2e_D)$ when $u_D>0$.

For triples let $W$ count all progressions in the union. Each has exactly one singleton side. Hence $u_C+u_D\ge 2t-W$ and $e_C+e_D\le W$. Writing $u=u_C+u_D$, we obtain $u^2\le 2d(u+2W)$. Equivalently by monotonicity of $u^2/(u+2W)$ for positive $u$,
$$
(2t-W)_+^2\le 2d(2t+W),\qquad W\ge 2t-\sqrt{8dt}.
$$

**Application to (252).** Take $C=E,D=E+h$ as in BC.3. More generally allow odd defects while retaining disjointness. Count source triples by designated center and unordered endpoints, allowing repeated sources. Write $O$ for absolute defect $h$ and $M$ for absolute defect $2h$. Then $W\le 2O+M$ since odd defects permit at most two endpoint label assignments and even defects fix all three labels. Thus
$$
2O+M\ge 2t-\sqrt{8dt}.
$$
When $O=0$ and $d=o(g)$, this forces at least $(2-o(1))g$ even midpoint **representations**, counted with multiplicity. Moreover if $M=O(g)$ then $u=O(\sqrt{dg})$, so both directions individually have $t-O(\sqrt{dg})$ distinct witnessed centers. Conversely a deficit of $b>0$ centers in one direction forces at least $(b^2/d-b)/2$ opposite representations for $d>0$, by the first inequality. For $d=0$ no deficit is possible. These statements distinguish multiplicity from the distinct-center count in (252).

[Exact check](../erdos142-insertion/directions_exact.py) · [Output](../erdos142-insertion/directions_exact.log) covers 1,488 disjoint translated instances through length 12, including 975 without odd defects. The argument supplies a necessary condition for a cheap odd cover after deletion. It gives no upper bound on even multiplicities or on the odd packing required in (259).

### Combined payments when each pair occurs at most three times

Use the maximum selection in “A shared-payment bound at unchanged local caps” below. Its size $v$ enforces disjointness within each height, the cap $s$ per height and no repeated pair globally. Let $f$ count filled heights. If each pair occurs in at most three height-labelled triples, then
$$
 v\le U_s\le 6v-2sf-\lceil v/3\rceil.
$$
This improves the earlier saving $\lceil v/7\rceil$ at the same caps. In particular, $U_s=ms$ requires $v\ge 3(m+2f)s/17$.

**Proof.** Pay filled caps and selected local sites elsewhere at cost $3v-2sf$. Every surviving triple contains a pair of some selected triple (an owner), by maximality. A private triple has just one owner. For each owner prepare a two-payment alternative to paying all three of its pairs, as follows.

* If at most two owner pairs occur in private triples other than copies of the owner, pay those pairs and pad to two distinct owner pairs. This covers copies too. The one omitted pair occurs in at most two surviving triples with multiple owners, since the owner itself uses one occurrence.
* If all three pairs occur privately outside copies, the private-group exchange argument below covers two groups by one payment and pays the third owner pair directly. Each of the two omitted owner pairs already occurs in the owner and a distinct private triple. Each therefore occurs in at most one surviving triple with multiple owners.

Consequently each alternative leaves at most two multiply owned triples incident to that owner uncovered by its own payments. For each multiply owned triple already covered by the alternative of one of its own owners, that owner's full three-pair payment also covers it. For every other multiply owned triple link any two of its owners. The simple graph so obtained has maximum degree two, because each new neighbor requires a different uncovered incident triple. Greedily taking a vertex and deleting its closed neighborhood gives at least $\lceil v/3\rceil$ independent owners. Use alternatives there and full payments elsewhere. Every link has a fully paid endpoint. Replacing excessive local payments by a cap cannot raise cost. Adding the two stages gives the upper bound, and any payment covers at most its cost in selected triples.

**Limit for (259).** If a selection fills every height, its size already gives $U_s=ms$. Hence the improvement cannot contradict the simultaneous full selections in the notebook. Any argument for a strict saving on those lists must exclude the selections themselves using further properties of the optimizing source.

### A five-thirds bound for pair covers

For the residual families defined in the next section, the pair-only estimate improves to
$$
v(F)\le p(F)\le (5/3+o(1))v(F).
$$
Here $p$ counts pairs needed to cover every triple by containment and $v$ counts a largest collection of triples sharing no pair. For globally rational progressions the error is zero.

**Proof.** Form the graph $G$ on distinct triples with adjacency for sharing a pair. Thus $v(F)=\alpha(G)$, its independence number. Scale the rational labels to integers. Color a row with center $m$ and positive step $d$ by
$$
\lfloor m/3^{v_3(d)}\rfloor\pmod 3,
$$
where $v_3$ denotes the exponent of three. Rows through $a<b$ have possible centers $a,b,(a+b)/2$. Their steps have the same exponent as $b-a$. After division by this power of three the centers differ by integers prime to three, so their floors are distinct modulo three. Hence $G$ is three-colorable.

Every triangle shares a common pair. Otherwise its three rows are three distinct triples on four sites, since the third row must meet the first two in different pairs. Normalize the first row to $0,1,2$. The possible fourth sites completing its three pairs $01,12,02$ are respectively $\{-1,1/2\},\{3/2,3\},\{-2,4\}$, which are disjoint.

Remove a maximal collection of $t$ vertex-disjoint triangles, paying one pair each. The remaining graph $H$ is triangle-free with $r$ vertices. A maximum matching of size $q$ saves one payment per matched edge, giving $p(F)\le t+r-q$. By the [Tutte–Berge formula](https://courses.grainger.illinois.edu/cs598csc/sp2010/Lectures/Lecture7.pdf), some $S\subseteq V(H)$ satisfies
$$
r-q=\sum_{C\text{ component of }H-S}\lceil |C|/2\rceil.
$$
For each such component of order $n$,
$$
\lceil n/2\rceil\le n/3+2\alpha(C)/3.
$$
Indeed this requires $\alpha(C)\ge n/4$ for even orders and $(n+3)/4$ for odd orders. Three-colorability suffices by rounding up $n/3$ except at $n=3$, where triangle-freeness gives two independent vertices. Independent sets from distinct components combine. Thus
$$
p(F)\le t+r/3+2\alpha(G)/3\le 5\alpha(G)/3,
$$
using $3t+r\le3\alpha(G)$. This proves the global case.

In the local transfer below, pay for the removed rows as before and use maximum packings in the remaining rational pieces. They combine because no pair crosses pieces after removal. This gives $p(F)\le(5/3+84\eta)v(F)$ under exactly the stated realization and rotation assumptions. Letting $R$ grow sufficiently slowly gives the claim.

This changes the cost per packed row. Inequality (259) still needs control of the packing size together with the preliminary payments for genuine optimizers.

### Pair payments from shortest rational progressions

For a residual family $F$ of distinct three-site supports let $p(F)$ be the least number of source pairs meeting all supports by containment, and $v(F)$ the maximum number of supports no two sharing a pair. With the common rotation deletion below, uniformly over all subfamilies of the selected triple heights,
$$
 v(F)\le p(F)\le (2+o(1))v(F).
$$
The error tends to zero as the guaranteed local rational realization size $s_0$ tends to infinity. This comparison uses **only global pairs** after preliminary payments. A pair packing can reuse sites within a height.

**Global rational case.** In any finite family of three-term progressions with distinct rational site labels choose a progression $(x,x+d,x+2d)$ of least positive step, breaking ties by least start. Its first pair can belong to no other remaining progression. The alternatives have step $d/2$ or start $x-d$ at step $d$. Pay its other two pairs, select this progression for the packing and remove all progressions sharing a pair with it, including itself. Iteration gives a cover using twice the selected packing size. The lower bound is immediate. [Finite check](../erdos142-intersection/short.py) · [Output](../erdos142-intersection/short.log) verifies the greedy construction on all 4,096 subfamilies on eight consecutive sites.

**Local transfer.** Join two rows when they share a pair. Merge identical supports. The graph has degree at most six since a pair has only three rational completions, and a violation would already occur on six sites. Fix $R$ and take $D=2^R$, $W=3D^3$, $Z=2(2R+1)W$, $\eta=1/(2R+1)+2/D$. Assume $s_0\ge 3\sum_{j=0}^{Z+2}6^j$. Then every graph ball of radius $Z+2$ admits one injective rational labeling realizing its rows. This holds for every induced subgraph too. Orient each row permanently by its source order, allowing signed rational step. Labelings on a connected collection agree up to a common invertible affine map: the first row fixes the map and two common sites propagate it, since the designated center of each row is fixed by its source word.

In a rationally labeled ball apply the ticket partition of CG.2 over the rationals. Specifically a row of start $x$ and signed step $d$ has tickets
$$
 (x+\ell rd/D,rd),\qquad r=\pm2^j,\quad |j|\le R,\quad 0\le\ell<W.
$$
A ticket determines at most $Z$ rows by inverting the parameters. Two adjacent rows have step ratio $\lambda\in\{\pm1,\pm2,\pm1/2\}$. If a shared site has indices $i,u$ in the two rows, matching $r'=r/\lambda$ and $\ell'=\ell-D(i/r-u/r')$ loses at most an $\eta$ fraction of tickets by the exponent and interval boundaries. Assign each row its earliest ticket under a uniform random ordering. Adjacent rows separate with probability at most $2\eta$. Split each group into connected components, which preserves this bound on edges.

For each vertex $x$ let $\mu_x$ be the law of its component, a probability on actual vertex subsets of size at most $Z$ computed in its radius-$Z$ ball. This is local because a component of equal assignments has at most $Z$ vertices, all reachable within $Z-1$ steps, and restricting a random ticket ordering preserves its uniform law. Affine changes of labels only rename tickets. Consequently for neighbors $x,y$ one can compute both laws in a single larger ball, obtaining total variation at most $2\eta$. No global rational labeling is assumed.

In any nonempty remaining induced graph, sum $|\mu_x(S)-\mu_y(S)|$ over subsets $S$ and edges $xy$. This is at most $4\eta$ times the edge count, hence at most $12\eta$ times the vertex count. For each $S$, integrate the edge boundary sizes of $\{x:\mu_x(S)>t\}$ over $0<t<1$. This gives exactly the corresponding absolute differences. The integrated set sizes sum to the vertex count. Hence some nonempty set of size at most $Z$ has boundary at most $12\eta$ times its size, since $\mu_x(S)>0$ implies $x\in S$. Peel it off and repeat with fresh laws. The partition has at most $12\eta|F|$ crossing edges.

Remove one row per crossing edge, paying any one of its pairs. The remaining pieces have no common pairs, so their greedy rational packings combine. Since $|F|\le7v(F)$ by maximum degree,
$$
 p(F)\le 2v(F)+12\eta|F|\le(2+84\eta)v(F).
$$
Take $R$ tending to infinity sufficiently slowly for the ball condition. The same argument works on all residual families with the same error.

**Combined cost.** Let $J$ range over all preliminary choices of caps and local sites, of cost $c_J$, and $F_J$ be the remaining supports. Then
$$
 \min_J(c_J+v(F_J))\le U_s\le\min_J(c_J+(2+o(1))v(F_J)).
$$
On a list where B1 forces $U_s=ms$, every such choice therefore leaves $v(F_J)\ge(ms-c_J)/(2+o(1))$. This does not prove an upper bound below the target in (259). It separates the pair-only question from the choice of local payments.

### Full odd-multiple lists with simultaneous rational realizations

Use BF.3 and the rotation parameters below, with $H=\lfloor n/L^{1+\zeta}\rfloor$, $Q=\lfloor n/(4mL^{1+\zeta})\rfloor$ and $\beta=1/(gL\log L)$. Under the BF.3 density input one rotation and one deletion of $o(g/L)$ sites give both of the following choices on the same source.

* There are $\gg_k Q\beta/m$ disjoint **prescribed** lists $q,3q,\ldots,(2m-1)q$, with $Q\le q<2Q$ and $q$ coprime to $(k-1)!$.
* As an alternative there are $\gg H\beta/m$ disjoint progressions of length $m$ with arbitrary odd starts and a common even step.

The two collections need not be disjoint from each other. Ordered-slot uniqueness and the bound of $k$ heights per pair apply throughout their union. Under B1 the packing argument below applies on the distinct heights of the union after truncating both collections to the indicated orders. The prescribed count is smaller than the separate energy-based packing bound. Its extra feature is joint separation.

**Reduced fractions.** Put $\eta=\beta/(2m-1)$. All odd multiples of $q$ in the prescribed list pass the rotation test exactly when $\|q\alpha\|\le\eta$. Indeed start with the signed representative $x$ of $q\alpha$ of magnitude at most $\beta$. If an odd multiple has representative $ux$ in this interval then $|(u+2)x|\le3\beta<1/2$, so the next successful test has no wrap. Induct through $2m-1$.

Use only returns with $p$ the nearest integer to $q\alpha$ and $\gcd(p,q)=1$. Two lists sharing a height $uq=u'q'$ have $up=u'p'$ by nearest-integer uniqueness at the shared height. Reduction gives $q=q'$. Also the fractions $p/q$ lie within $\eta/Q$ of $\alpha$ and are mutually separated by at least $1/(4Q^2)$. Thus the number of primitive returns is always at most $1+8Q\eta$.

For uniform $\alpha$ in $[0,1)$ the expected count is $2\eta\sum_q\varphi(q)/q$ on the eligible moduli. This is $\gg_k Q\eta$. Indeed restrict to $q\equiv1\pmod{(k-1)!}$, writing $F=(k-1)!$. Use $\varphi(q)/q\ge1-\sum_{p\mid q}1/p$ over prime divisors. Each prime not dividing $F$ occurs at most $Q/(Fp)+1$ times, and $\sum_{j\ge2}j^{-2}<1$ while $\sum_{j\le2Q}1/j=O(\log Q)$. Since $Q\eta\to\infty$ by BF.3, the deterministic upper bound gives a probability bounded below in terms of $k$ of obtaining $\gg_k Q\eta$ returns. This intersects any events of probability tending to one. The order is sharp for this primitive test only.

**Joint realization.** Let $s_0=\lfloor\log\log L/(2\log 6)\rfloor$ and $B=\lceil6^{s_0/2}\rceil$. In addition to the deletion below, remove both sites of each distinct pair $x,y$ with
$$
 \|D(x-y)\alpha\|\le s_0 B\beta\quad\text{for some }1\le D\le B.
$$
The expected combined deletion is $O_k((1+s_0B^2)\beta g^2)=o(g/L)$. By Markov it is $o(g/L)$ with probability tending to one, simultaneously with the arbitrary-start count below. Fix a rotation also achieving the primitive count.

On **any** set of at most $s_0$ surviving sites, label the sites by distinct rational numbers so every consecutive source triple from the selected mixed words lying in this set becomes an exact midpoint equation. To prove existence, put all those midpoint rows in a matrix $M$. On the original coordinates each row evaluates to a signed selected height. If a coordinate difference vanishes on the rational kernel, express it using $r\le s_0-1$ independent rows. Cramer's rule on independent columns and the row norms $\sqrt6$ give a common denominator $1\le D\le B$ and absolute numerators at most $B$. Applying this relation to the original coordinates yields $\|D(x-y)\alpha\|\le rB\beta$, excluded above. Hence no coordinate equality holds identically on the kernel. A finite union of proper hyperplanes cannot cover a rational vector space, giving the desired labeling. The labeling may depend on the small set.

**Triple consequence.** For $s_0\ge21$ every pairwise intersecting family of source triples across the entire union has a two-site cover. Otherwise use the three seed edges and at most 15 further edges from the rational-separation argument below to retain a counterexample on at most 21 sites, contradicting the rational two-site lemma. In particular two distinct triples sharing a pair in such a family need not come from the same height for this conclusion. A site used at multiple heights is still charged separately in (259). Rational realizability on small sets does not supply a global cheap payment.

[Exact checks](../erdos142-list-energy/primitive.py) · [Output](../erdos142-list-energy/primitive.log) verify 51,455 rotation equivalences and three samples of primitive-list disjointness and spacing. They do not establish the asymptotic conclusions independently.

### One rotation for many simultaneous height progressions

**Finite separation principle.** Let $A$ have $g$ integer sites, fix $k\ge3$, and put $0<\beta<1/(16k)$. Suppose $H\beta/\log(2H)\to\infty$ and $m^2=o(H\beta)$. There is one deletion of $O_k(\beta g^2)$ sites and a union of $\gg H\beta/m$ disjoint arithmetic progressions of $m$ positive odd heights at most $H$, all with the same even step, having these properties on the remaining source $Y$.

* Every mixed word of length $k$ in $2Y,2Y+h$ has distinct sources.
* Two source sites in specified ordered slots determine the full word and height throughout the union. Each unordered source pair occurs at at most $k$ distinct heights throughout the union.

**Choosing the rotation.** Write $\|\cdot\|$ for distance to the nearest integer and take $\alpha$ uniform modulo one. Delete both members of every distinct pair $x,y$ with $\|2d(x-y)\alpha\|\le 8k\beta$ for some $1\le d<k$. The expected cost is $O_k(\beta g^2)$ by uniformity. Use all odd $h\le H$ satisfying $\|h\alpha\|\le\beta$ as potential heights.

There are $\gg H\beta$ odd starts $a\le H/2$ with $\|a\alpha\|\le\beta/2$ with probability tending to one. Indeed for $a<b$ and $0<\eta<1/2$, conditional on $b\alpha$ modulo one, $a\alpha$ modulo one is uniform on a translate of the grid of size $b/\gcd(a,b)$. Thus the covariance of the two interval indicators at radius $\eta$ has magnitude at most $4\eta\gcd(a,b)/b$. Summing uses $\sum_{a<b}\gcd(a,b)/b\le\sum_{d\mid b}1$ for each $b$, and the divisor counts sum to $O(H\log(2H))$ by counting multiples. The variance is $O(\beta H\log(2H))$, negligible compared to the squared mean. Chebyshev and Markov jointly give the desired starts and deletion cost.

By pigeonholing multiples of $2\alpha$ choose $1\le j\le\lceil2m/\beta\rceil$ with $\|2j\alpha\|\le\beta/(2m)$. Each start generates $a+2ji$ for $0\le i<m$, within $H$ by $m^2=o(H\beta)$ and within radius $\beta$ by the triangle inequality. Each chosen progression rules out at most $2m-1$ starts by intersection, proving the count.

**Why uniqueness survives approximation.** Write $2x_i+e_i h$ for an oriented word with alternating bits. For $i<j$, $d=j-i$ and any slot $t$,
$$
 2d x_t-2(j-t)x_i-2(t-i)x_j
 =[(j-t)e_i+(t-i)e_j-d e_t]h.
$$
The bracket has absolute value at most $3k$. Equal sites in slots $i,j$ would therefore force all sites equal by separation, impossible. For two words agreeing at $i,j$, subtraction gives $\|2d(x_t-x'_t)\alpha\|\le6k\beta$, forcing equality throughout. Consecutive source second differences then recover $h$ and the bits. Orient a given pair in fixed order. At any distance $d\ge2$ the intervening segment is unique by the same calculation with relative slots, hence gives one height. At distance one the left and right single-slot extensions each give at most one height. This gives $k$ in total. Clipping only removes words.

**Application to B1.** Take $H=\lfloor n/L^{1+\zeta}\rfloor$ from (234), $\beta=1/(gL\log L)$ and $m$ from BF.3. The BF density assumption ensures both growth conditions since $n/g\ge\exp(c_k(\log n)^{\varepsilon_k})$ and $\log m=O(L^\gamma)$. The common loss is $o(\delta g)$. On every selected height the local cover demand is $(1-o(1))\delta g$ or larger, by the original clipping estimate. The anchored exclusion bound in the following section now holds **once over the entire union** for $k$-free $Y$, since its proof uses only ordered-slot uniqueness. For example a prescribed physical step used by at least $w$ words per chosen height can occur at most $g/w$ times across all lists together.

The EG packing argument also works on the whole union. Start with $b=\lfloor3\delta g/(4k)\rfloor$ disjoint supports at each height. The graph joining supports at different heights sharing a pair has maximum degree $D=\binom{k}{2}(k-1)$. Retain those first in their closed neighborhood under independent continuous priorities. Per height the mean is at least $b/(D+1)$ and variance at most $b(1+D^2)$ by independence beyond distance two. Keep exactly $\Theta(H\beta/m)$ lists from the construction. Since $H\beta=o(b)$ by $g=n^{1-o(1)}$, a union bound gives an outcome meeting $W=\lfloor\delta g/(2k(D+1))\rfloor$ at every height. No source pair repeats in these selected supports.

This gives $\gg n/(g m L^{2+\zeta}\log L)$ full arithmetic progressions with one common trim. Compared with the guaranteed count $Q/(g\log(2m))$ below this gains a factor of order $\log m/(L\log L)$, **allowing arbitrary starts**. These progressions need not start at half their step, so exact common-divisor conclusions do not automatically transfer. This does not prove (259).

[Exact checks](../erdos142-list-energy/rotation.py) · [Output](../erdos142-list-energy/rotation.log) cover 240 covariance inequalities and ordered-slot uniqueness on test sources for lengths three through seven. The test sources check separation only, without any extremality assumption.

### A per-list bound for adaptive difference and sum exclusions

Fix $k\ge3$, an odd $q$ coprime to $(k-1)!$, and a $k$-free source $Y$ injective modulo $q$. Consider increasing mixed words of length $k$ in $2Y,2Y+h$ over **all** positive odd multiples $h$ of $q$, allowing any clipping. Use the source slots $x_i$. Fix distinct slots $i,j$, constants $a,b$ with $b\ne0$, and a collection of finite arithmetic progressions $I_l$ of lengths $n_l$ and nonzero steps. Then the total number of words with $a x_i+b x_j\in\bigcup_l I_l$ is at most
$$
 |Y|\sum_l r_k(n_l).
$$
The progressions can be chosen after seeing the source and separately on every modulus list. No common choice across moduli or polynomial dependence on height is required.

**Proof.** Fix $x_i$. The label determines $x_j$. Modulo $q$ the source slots form a progression, and $j-i$ is invertible there. Hence both sites determine the entire residue sequence, and injectivity recovers every site. Its absolute second difference determines $h$, since physical parity alternates. The signed second difference determines the initial row, and this recovers the increasing physical word. Thus a given label occurs at most once at this anchor. The labels at this anchor form a subset of $a x_i+bY$, which is $k$-free. The indices of the labels lying on $I_l$ are therefore $k$-free as well. Sum over progressions and anchors.

**Use on a BF list.** Apply this to any fixed finite number of slot and coefficient choices and sum their costs, writing $C$ for the total of the ranks $r_k(n_l)$ across these choices. If $C=o(m/L)$, at all but $o(m)$ heights the union of the excluded words costs $o(g/L)$ sites. Indeed the total count is at most $gC$ and one site per word suffices. The total loss in the capped combined cost is at most $gC$ by adding back those local payments to any residual cover. Under B1 on a trimmed BF list the remaining local cover demand is still $(1-o(1))\delta g$ at these heights. On the BF.3 scale with its density hypothesis, $r_k(m)=o(m/L^J)$ for every fixed $J$. Thus even $L^J$ progressions of length $m$ per slot choice are allowed for fixed $J$. For example one can simultaneously discard all words using a physical step in the chosen progressions, since $D=x_2-x_0$. This works also for triples. By taking both signs and all slot pairs one may exclude every support using a source distance in the collection.

**Repetition versus mass.** For the seven labels in the four-term argument below, each type is a fixed two-slot linear form, so a single value accounts for at most $|Y|$ words per type over the whole list. For instance, if $u$ distinct heights each have at least $w$ words with one prescribed physical step at that height, then any one such step is prescribed at most $|Y|/w$ times and any progression of $n$ steps accounts for at most $|Y|r_k(n)/w$ of those heights. At $w\gg g/L$ this bounds repetition by $O(L)$ instead of the $m^{1/4}$ repetitions in the low-mass example below. It does not exclude dispersed labels or the same value reappearing on different moduli, so the global removal rule still needs separate control.

[Finite check](../erdos142-list-energy/anchors.py) · [Output](../erdos142-list-energy/anchors.log). For three small injective models with $k=3,4,5$ the check enumerates physical words, tests anchored uniqueness across heights, and compares label counts on eight-term progressions with exhaustive ranks.

### Repeated projections on an entire list of four-term heights

The repetition condition below can hold on actual free sources even with one prescribed step per height and injectivity modulo the common divisor. The construction also shows the quantitative limitation of this example.

Let $d\ge2$, $m=3d^4$, and choose $q\equiv1\pmod6$ sufficiently large. For $r=0,1,2$ and $0\le a,b,c,e<d$ put
$$
 j=a+db+d^2c+d^3e,\qquad h=q(2(r+3j)+1),
$$
$$
 t=1+q(10m-3a-2d^2c-6d^3e),\qquad
 D=2+q(20m+2r+1+6db+2d^2c-6d^3e).
$$
These heights run once through $q,3q,\ldots,(2m-1)q$. We have $D-2t=h$, $t>0$ and $D$ odd. The values $D,t,D+t,D-t$ are independent of $a,b,c,e$ respectively when all other indices are fixed. Thus each of the four difference labels occurs at least $d$ times. No record can be removed by the rule below with threshold less than $d$.

**Realization.** Put $v=\lfloor q/24\rfloor$. Choose a four-term-free subset of $[0,v)$ of size $r_4(v)$ and retain $mB$ of its elements, $B=\lfloor r_4(v)/m\rfloor\ge1$. Assign $B$ distinct elements $s$ to each height without reuse. For each such element put into $A$ the four sites
$$
 x=8s,\qquad x+t,\qquad x+D,\qquad x+t+D.
$$
All sites lie in $[0,40mq)$ by the formulas. Their residues modulo $q$ are $8s+i$ for $0\le i\le3$, distinct and below $q/2$. In any modular progression of four such residues the second differences must vanish as integers. The contributions of the low digits $i$ are at most six in magnitude, so the four $s$ values themselves form an arithmetic progression. They must coincide. A nonconstant residue progression therefore uses one block in forward or reverse order. The four source sites there have unequal successive gaps $t,D-t,t$ since $D-2t=h>0$. This proves ordinary four-term freeness.

At any tested height $h'$ a mixed physical progression in $2A\cup(2A+h')$ alternates rows. Its source residues are a modular progression since $q$ is odd and divides $h'$. Constant residues would give just one source and at most two physical sites. The reverse order is impossible since positions zero and two lie in the same row and must increase. The forward order requires $2t\pm h'=D$, forcing $h'=h$ and the plus sign. Conversely that choice works. All lifts fit in $[0,80mq)$ by the displayed formulas. Hence each height has **exactly** $B$ disjoint supports, all with its single prescribed step. No pair is shared across heights.

**Why this leaves B1 open.** With $g=r_4(40mq)$, the product of maxima at lengths $m,v$ in base $2v$ gives $g\ge r_4(m)r_4(v)$ by separating second differences. Consequently $|A|/g\le4/r_4(m)$ and $B/g\le1/(m r_4(m))$. The example cannot reach the original demand when $L=\log\log(80mq)=o(m)$ and $m\to\infty$. It tests the repetition condition alone, without the high occupancy or precise scale requirements of BF.3.

[Construction](../erdos142-list-energy/full.py) · [Results](../erdos142-list-energy/full.log). The check uses one ternary tag per height, verifies the four multiplicities, lifts and injectivity through 12,288 heights, and directly checks ordinary freeness at 48 and 243 heights.

### Height-dependent exclusions and repeated projections

Assume the BF.3 hypotheses used below, $k\ge4$. Write $E=E(A)$. At each positive odd height $h$ choose at most $P$ typed values of step $D$, offset $t$ or sum $S$ in the first four positions. The choices may depend arbitrarily on the height and the source. For each sign $H=\pm h$ make a record for each chosen value that occurs, merging identical $(H,D,t)$ records when $D$ and $t$ both specify the same row parameters. Keep sum records $(H,S)$ separate. Let $w$ count physical words in a record, and $N_h$ count distinct words covered by the choices at $h$.

Attach the following labels, keeping different representation functions separate but identifying equal arguments of the same function.
$$
\begin{array}{c|c}
 (H,D,t),\ H=D-2t & r_-(D),\ r_-(t),\ r_-(D+t),\ r_-(D-t)\\
 (H,S)& r_+(S),\ r_{1,-3}(H-S),\ r_{1,-3}(-H-S).
\end{array}
$$
A label consists of the function name and argument, not its numerical count. Every attached count bounds $w$. For the first row use respectively the ordered pairs $(x+D,x),(y,x),(y+D,x),(x+D,y)$ from $(x,y,x+D,y+D)$. Each pair recovers the whole word given the record. For the second row use $(x,y+D),(x,y),(y+D,x+D)$. Indeed $x-3y=H-S$ and $(y+D)-3(x+D)=-H-S$. Given the sum and signed height each of these pairs determines the other sites. This works with clipping and any extra restrictions.

**Removal rule.** Repeatedly pick any label on at most $d$ remaining records and remove all its incident records, for a positive integer $d$. Ignore labels with zero incidence. Let $N_h^*$ count the union of the words in removed records at height $h$. Then
$$
 \sum_h (N_h^*)^2\le 6PdE.
$$
Charge each removed record to the label removing it. Each label receives at most $d$ charges, and the squared counts over all labels sum to at most $3E$. Cauchy–Schwarz at each height costs at most $2P$ since both signs are allowed. This proof works for any assignment of records to incident labels of load at most $d$.

Consequently at most $6PdEL^4/g^2$ of the disjoint candidate lists have any height with $N_h^*\ge g/L^2$. If $Pd=o(Qg^2/(EL^4\log(2m)))$, the removed records can be excluded while preserving $(1-o(1))\delta g$ cover demand at every height of all but $o(Q/\log(2m))$ lists. This includes $P,d$ bounded by arbitrary fixed powers of $m$. In the remaining records **every attached label occurs more than $d$ times**. At a fixed signed height each of $D,t,D+t,D-t$ determines the others, and each sum label argument determines $S$. Hence every remaining label occurs at more than $d/8$ distinct positive heights. This conclusion concerns the chosen records only. It cannot be applied to the entire exceptional family without checking the per-height bound $P$.

**Moving values with no restriction on their combined range.** Suppose the exclusions are described by $P$ prescribed polynomial functions of positive height, each of degree at most $b\ge1$ and with a fixed type. For each sign and function, the corresponding $D,t$ are polynomials, at least one nonconstant since $D-2t=\pm h$. For a sum function at least one of $S,H-S$ is nonconstant. Charge every record to such a nonconstant argument, choosing a generating function once if duplicated. A label receives at most $2bP$ charges by the polynomial root bound. Thus $\sum_h N_h^2\le12bP^2 E$ even if no two heights use the same excluded value. This controls polynomially varying concentrations but leaves arbitrary families with many repeated projections.

[Slot check](../erdos142-list-energy/adaptive.py) · [Output](../erdos142-list-energy/adaptive.log). All seven representation bounds were tested over 38,194 nonempty signed groups from subsets of $[0,10)$, including repeated sites.

### Four-term pair recurrence and simultaneous exclusions

Assume the same BF.3 and energy hypotheses as below, including the density input for the chosen $k$. For four terms the ordered source sites of any alternating physical progression are
$$
 (x,y,x+D,y+D),\qquad t=y-x,\quad S=x+y+D,\quad H=D-2t=\pm h.
$$
Here $D$ is the positive physical step. Write $r_-(u),r_+(u),r_{1,-3}(u)$ for the ordered representation counts in $A^2$ of $a-b,a+b,a-3b$, respectively. Each has squared sum at most $E=E(A)$ by Cauchy–Schwarz on scaled difference counts.

**Three possibilities for a frequent pair.** The two pairs in slots $(0,2),(1,3)$ have common difference $D$, those in $(0,1),(2,3)$ have common difference $t$, and those in $(0,3),(1,2)$ have common sum $S$. Once two sites and their slots are fixed, the complementary pair is a representation of that same value. Each completion fixes the height. Discard words with any of
$$
 r_-(D)\ge T,\qquad r_-(t)\ge T,\qquad r_+(S)\ge T.
$$
There are at most $3E/T^2$ exceptional values counted with their types. Each unordered pair occurs on fewer than $12T$ heights among retained words, allowing both slot orders. For $T=g/m^a$ with fixed $a>0$, the exceptional count is $o(g/m^J)$ for every fixed $J$ by the energy estimate. The step alone does not account for all six pairs.

**A fixed collection of values.** For any $k\ge4$ take the first four physical positions. Fix an arbitrary collection of $P$ typed values of $D,t,S$ before choosing lists, possibly depending on the source. Let $N_h$ count increasing physical progressions at height $h$ using any of them. Then
$$
 \sum_{h>0,\ h\ \mathrm{odd}} N_h^2\le 2P^2 E.
$$
For fixed signed $H$ and prescribed $D$, the first pair has difference $(D-H)/2$. For prescribed $t$, the first and third sites have difference $2t+H$. For prescribed $S$, use $x-3y=H-S$. In each case a representation fixes all four positions and the remaining physical progression. For each prescribed value the argument of its representation function is injective in $H$ (omit nonintegral arguments). Summing squares over both signs costs a factor two, and summing the $P$ functions costs the stated $P^2$ by Cauchy–Schwarz.

On the mutually disjoint candidate lists below, at most $2P^2 E L^4/g^2$ lists contain any height with $N_h\ge g/L^2$. Hence for
$$
 P=o\left(\frac{g}{L^2}\sqrt{\frac{Q}{E\log(2m)}}\right)
$$
one may discard every word using the collection while retaining $(1-o(1))\delta g$ local cover demand at every height of all but $o(Q/\log(2m))$ lists. One site per discarded word suffices. This allowance includes $P=m^J$ for every fixed $J$ by (558) and BF.3. The excluded values must be common to the lists.

**Four-term alternative under B1.** Use the disjoint candidates below and first remove any such fixed collection. Either at least half the remaining lists allow $b=\lfloor3\delta g/16\rfloor$ disjoint supports at every height avoiding all three exceptional types, or on at least half there is a height where one exceptional type alone has cover number at least $(1/12-o(1))\delta g$. Indeed in the second case a maximal matching of ordinary remaining words covers them by at most $4b$ sites, and the union of the three exceptional subfamilies can be covered by summing their costs. In the first case the full-list energy argument below applies with sampling probability $c_4/T$ by the $12T$ bound, yielding $\gg m^a Q/(g\log(2m))$ full lists at EG's $W$. This does not claim the larger EH demand. The second case still permits many different exceptional values depending on the height. The energy upper bound $3E/T^2$ need not fit the fixed-collection allowance.

[Finite verification](../erdos142-list-energy/four.py) · [Output](../erdos142-list-energy/four.log) checked the slot and signed-height bounds on 7,424 ordered rows over subsets of $[0,10)$.

### Frequent pairs reduce to a sparse set of steps for five or more terms

Take $k\ge5$ and the BF.3 scale with its density assumption. Fix $A$ of size $g=r_k(n)$ as below. For any fixed $a>0$ put $T=g/m^a$. There are sets $X\subseteq A$ and $\Delta\subseteq[1,n]$ with
$$
 |X|+|\Delta|=o(g/m^J)\qquad\text{for every fixed }J>0
$$
such that the following holds simultaneously over **all positive odd heights**. Remove $X$ and consider mixed progressions in $2A,2A+h$ with distinct sources and with physical step outside $\Delta$. Any fixed source pair appears at only $O_k(T)$ heights. The step restriction is unnecessary for occurrences in opposite rows.

**Proof.** Use $E(A)=o(g^3/m^B)$ for every fixed $B$ as justified from DS below. For fixed nonzero integer coefficients $c,d$ let $R_{c,d}(w)$ count ordered solutions of $cu+dv=w$ in $A^2$. Cauchy–Schwarz on the two scaled difference counts gives $\sum_w R_{c,d}(w)^2\le E(A)$. Thus fewer than or equal to $E(A)/T^2$ values have at least $T$ solutions. Only finitely many coefficient choices depending on $k$ will be used.

Write the physical progression as $2x_i+e_i h=b+iD$, with $D>0$. Mixed parity forces alternating $e_i\in\{0,1\}$. Fix the ordered pair $x_i,x_j$ and its two slots $i<j$, and the initial bit.

* If the slots have opposite parity, at least two other slots $t<u$ have the same parity as one of the fixed slots $v\in\{i,j\}$. This is where $k\ge5$ is used. Then
$$
 (u-v)x_t+(v-t)x_u=(u-t)x_v.
$$
The coefficients are nonzero. The pair $x_t,x_u$ fixes $D$ and then $h$ by the original opposite-row pair. Put in $X$ every $x_v$ with at least $T$ solutions for any of these slot choices.
* If the slots have equal parity then $D=2(x_j-x_i)/(j-i)$ is fixed. Take any two slots $t<u$ of the opposite parity. Then $x_u-x_t=(u-t)D/2$. Again their values determine $h$ since $D$ is known. Put in $\Delta$ every possible step with at least $T$ solutions to this difference equation for some slot choice. Here $D\le n-1$ by the same-row spacing of two consecutive slots of that parity.

Both exceptional sets have the asserted bound by the second moment and injectivity of the target value in $x_v$ or $D$. Summing over slot choices proves the occurrence bound. [Exact slot check](../erdos142-list-energy/roles.py) · [Results](../erdos142-list-energy/roles.log) for $5\le k\le12$.

**Consequence under B1.** Use the disjoint candidate lists $\mathcal Q$ and $b=\lfloor3\delta g/(4k)\rfloor$ of the next argument. Remove $X$ before choosing any supports. At least one of these conclusions holds.

1. On $\gg_k m^a Q/(g\log(2m))$ complete lists we can retain the same $W$ per height without repeating any pair, using no step in $\Delta$.
2. On at least half the candidate lists there is a height at which the supports with steps in $\Delta$ alone require a site cover of size at least $(1/4-o(1))\delta g$ on the trimmed source.

Indeed if at least half the lists admit $b$ disjoint supports avoiding $\Delta$ at every height, fix them and apply the next proof to those lists. The first moment becomes $O_k(bT)$ by the occurrence bound and disjointness of heights. The large-collision square bound is unchanged. In particular the number of incompatible pairs is $o(|\mathcal Q|T)$ by using a sufficiently large fixed power in that bound. Use sampling probability $c_k/T$ and the same truncation. Otherwise each failing list has a height where a maximal matching outside $\Delta$ costs at most $kb$ sites to cover by its union. The full cover lower bound there is $(1-o(1))\delta g$ by BF and $|X|=o(\delta g)$, proving the second conclusion. At $k=5$ or larger the $W$ here is the EG demand, not necessarily the original cap. This dichotomy does not exclude the concentrated-step case or settle (259).

### Keeping every height by controlling collisions between lists

**Conditional strengthening of EG.** Use BF.3 and EG with the same fixed $k$, source $A$, original B1 gap, $m,Q,L,g,K=\binom{k}{2},D=K(k-1)$ and $W=\lfloor\delta g/(2k(D+1))\rfloor$. Use the density input of BF.3, in particular AG.2 where required. Then there are
$$
 \gg_k \frac{Q}{g\log(2m)}
$$
mutually disjoint **full** height lists $H_q$ with $W$ site-disjoint crossing supports per height on their BF remainders and no repeated source pair anywhere. This improves (613) by a factor of order $m^2 L/\log(2m)$ and exceeds the almost-full count below by order $L^3$. For triples $W\ge s$ eventually. The conclusion is a necessary consequence of failure, not an unconditional packing assertion.

**Disjoint candidate lists.** Write $z=2m$. There are $\gg Q/\log z$ integers $Q\le q<2Q$ with no prime factor at most $z$. Here are details to avoid any uniform sieve assumption. For $\sigma=1+1/\log z$,
$$
 \prod_{p\le z}(1-1/p)^{-1}\le
 \exp\left(2\sum_{p\le z}\frac{\log p}{p\log z}\right)
 \sum_{j\ge1}j^{-\sigma}\ll\log z .
$$
Compare each factor to $(1-p^{-\sigma})^{-1}$ using $1-e^{-x}\le x$. The sum of $\log p/p$ is at most $2\log z$ from $\sum_{p\le z}\lfloor z/p\rfloor\log p\le\log(z!)$ and $\lfloor z/p\rfloor\ge z/(2p)$. Truncate inclusion-exclusion after the first odd integer $r\ge10\log z$, a lower bound by the alternating binomial identity. Replacing counts by $Q$ divided by the squarefree product costs $O((r+1)z^r)=Q^{o(1)}$ in total since $(\log z)^2=o(\log Q)$. The discarded product tail is bounded in absolute value by $\sum_{j>r}(\sum_{p\le z}1/p)^j/j!=o(1/\log z)$ using $\sum_{p\le z}1/p\le\log z$. This proves the count. Equation (267) and Markov remove $o(Q/\log z)$ choices for the BF trim. For the remaining set $\mathcal Q$, equality $uq=u'q'$ with positive odd multipliers below $2m$ implies $q\mid q'$ and conversely, so lists are disjoint.

**Prepare before sampling.** At each height of every candidate list fix a site-disjoint family of
$b=\lfloor3\delta g/(4k)\rfloor$ crossing supports, possible by the cover lower bound in EG. Fix witnesses for these supports. No inter-height avoidance is imposed yet. For a fixed list $q$ and height $h$ therein let $w_{q,h}(q')$ count its fixed supports sharing a pair with any fixed support on list $q'\ne q$. Then
$$
 \sum_{q'\ne q}w_{q,h}(q')\ll_k bg.
$$
Indeed each pair has $O_k(g)$ possible heights by the nonzero slot identity of EG and each height lies in only one list.

**Large collisions are scarce.** Uniformly in $q,h$, for every fixed $J>0$,
$$
 \sum_{q'\ne q} w_{q,h}(q')^2=o(g^3m^{-J}).
$$
To see this form the pool of at most $Kb$ unordered pairs from the fixed family at $q,h$. For a competing support at $uq'$, specify the order and slots $i<j$ of a shared pair $x,y$, a third slot $t$, and a nonzero coefficient $c$ as in EG. There are $O_k(1)$ patterns. With $a=j-i$, define the **set**
$$
 P=\{(j-t)x+(t-i)y:(x,y)\text{ from the pool in the specified order}\}.
$$
The competing third site $v$ satisfies $av-p=cuq'$ for $p\in P$. For fixed pattern, multiplier and competing modulus the competing supports are disjoint, hence their third sites are distinct. Each competing support can account for at most $K$ old supports. Thus $w$ is bounded by $K$ times a sum of $O_k(m)$ counts $f(cuq')$, where $f(d)=\#\{(v,p)\in A\times P:av-p=d\}$ for that pattern. In particular repeated values in the pool do not require multiplicity weights. For fixed pattern and multiplier the arguments are distinct as $q'$ varies. By Cauchy–Schwarz,
$$
 \sum_d f(d)^2\le\sqrt{E(A)E(P)}\le\sqrt{E(A)|P|^3}.
$$
Here $E$ counts equal differences. Another Cauchy–Schwarz over patterns and multipliers costs $O_k(m^2)$ in total. Apply (558) with an arbitrarily large fixed power. For general $k$ the proof of DS works with AG.2 in place of the triple density estimate. The reduction modulo the chosen prime reflects each consecutive midpoint equation separately, so an increasing $k$-term progression among representatives would lift to a nonconstant progression in $A$ (reverse if decreasing). The density contradiction uses $\log m=O(L^\gamma)=o((\log n)^{\varepsilon_k})$. This explains exactly where the external density assumption is used.

**Random selection.** Mark a pair of lists incompatible if in either direction some $w>b/m$. Since $b\asymp_k g/L$, the square estimate, summed over $m$ heights per source list, gives $o(|\mathcal Q|g)$ incompatible pairs. Select each list independently with probability $p_0=c_k/g$ for a sufficiently small fixed positive constant. Expected selected incompatible pairs are $o(p_0|\mathcal Q|)$. For each height of a selected list sum the weights from selected compatible lists. Conditional on selection of this list, the mean is at most $b/100$ by the first moment. Each summand is bounded by $b/m$. Multiplying the sum by $m/b$ and using $e^x\le1+(e-1)x$ on $[0,1]$, the probability of exceeding $b/10$ is at most $\exp((-1/10+(e-1)/100)m)$. The union over its $m$ heights is $o(1)$. Discard lists failing this test and one endpoint of each selected incompatible pair. By expectation some outcome leaves $\gg_k |\mathcal Q|/g$ lists. Removing every fixed support with an outside pair conflict loses at most $b/10$ at each retained height.

**Finish.** Within each list apply EG's independent-priority argument to the survivors. The conflict degree is at most $D$ by (266), and $0.9b/(D+1)$ exceeds $W$ by a fixed positive fraction of $b$ for fixed $k$. The probability of any short height is $O_k(m/b)=o(1)$ per list, so choose a successful outcome separately on each. No cross-list conflict can reappear. This proves the claim.

[Finite checks](../erdos142-list-energy/verify.py) · [Results](../erdos142-list-energy/verify.log) test the distinct-completion count on 442 disjoint triple subfamilies, the correlation inequality on their pools and list disjointness on four small scales. They do not test the asymptotic inputs. At the guaranteed list count the total selected pair use is only $O_k(Qm\delta/\log(2m))=o(g^2)$. An independent obstruction beyond the raw pair budget is still needed for (259).

### More simultaneous BF lists forced by the original B1 gap

Use exactly BF.3 and EG, including their density hypothesis, $m,Q,g,L,K,D,W$ and the same common source at every modulus. Write
$$
 R_m=\sum_{u=1}^{2m}\frac1{r_k(\lceil u/2\rceil)},\qquad
 B_1'=\left\lfloor\frac{Q}{mgLR_m}\right\rfloor,\qquad
 B_2'=\left\lfloor\frac{Q}{gL^3\log(2m)}\right\rfloor .
$$
Under B1 failure one can select $B_1'$ **full** lists as in EG, or separately $B_2'$ lists with at most $O_k(m/L)$ heights omitted in each. All original height lists chosen within either construction are mutually disjoint. On every retained height there are $W$ site-disjoint supports, with no source pair used twice anywhere in the construction. For triples this fills the original cap $s$ since $W\ge s$ eventually. Relative to (613) the factors are $m^{1-o(1)}$ and $m^{2-o(1)}$ respectively. Indeed $R_m\le O_k(\log(2m)\exp(C_k\sqrt{\log(2m)}))$ by the digit lower bound, and the BF.3 scale makes all three list counts diverge.

**Full lists.** For a fixed source pair and multiplier $u$, use the nonzero identity in EG following (613),
$$
 (j-i)z-(j-t)x-(t-i)y=c u q,\qquad c\ne0.
$$
For each of the boundedly many slot and sign choices, $z$ belongs to at most $j-i$ classes modulo $u$ and determines $q$. Thus the number of incidences $(q,u)$ per pair, summed over the list multipliers, is at most
$$
 O_k\left(\sum_{u\le 2m} r_k(\lceil n/u\rceil)\right)=O_k(gR_m).
$$
For the last inequality use maxima of lengths $\lfloor n/u\rfloor$ and $\lceil u/2\rceil$ as high and low digits in base $u$. Low second differences are strictly smaller than $u$ in absolute value, and the high rank loses at most a factor two compared to $r_k(\lceil n/u\rceil)$. Here $2m<n$. This is the residue argument of (609) applied to the full lists.

Before each new stage there are at most $KB_1'mW$ previously used pairs. Averaging over the remaining $\gg_k Q$ good moduli gives $O_k(W/L)$ old pair incidences in the entire new list. As in EG, avoiding earlier heights removes at most $B_1'm^2=o(Q)$ choices. Choose a modulus meeting the average bound. Even concentrating every collision at one height costs only $O_k(W/L)$ members of its initial disjoint family. The truncation and independent-priority argument after (614) therefore apply unchanged.

**Almost full lists.** Count multiplicities $a_h$ of $h=uq$ over all integer $Q\le q<2Q$ and odd $1\le u<2m$. Then
$$
 \sum_h a_h^2=O(Qm\log(2m)).
$$
Indeed in $uq=u'q'$ write $u=da,u'=db$ with $a,b$ coprime, so $q=bz,q'=az$. For $l=\max(a,b)$ there are at most $2l$ choices of $(a,b)$, at most $2m/l$ choices of $d$ and at most $2Q/l$ choices of $z$. Summing proves the estimate. Discard heights with $a_h>L\log(2m)$. This loses $O(Qm/L)$ incidences. By choosing the implicit constant sufficiently large, $\gg_k Q$ good moduli each lose at most $O_k(m/L)$ heights, since BF supplies a fixed positive proportion before discarding.

For any pair there are $O_k(g)$ distinct possible heights by the same nonzero identity, since each third site determines $h$. The remaining incidences per pair are therefore $O_k(gL\log(2m))$. The $KB_2'mW$ old pairs cost on average $O_k(mW/L^2)$ incidences in a new list, even after excluding $B_2'm^2=o(Q)$ moduli overlapping earlier full lists. Here $m^2=o(g)$ by the digit bound. Choose a list meeting this estimate and additionally omit heights with more than $W/L$ old pair incidences, at most $O_k(m/L)$ heights. Apply EG on the retained heights as before.

**Consequence for (259).** On the retained triple heights these simultaneous selections certify full capped cost by themselves, even if payments are shared across the chosen moduli. Thus a purely local improvement of the upper comparison with the total packing number cannot settle this case. To exclude B1 by this route one needs an independent obstruction to the simultaneous configurations. The elementary pair budget is still insufficient, since even $KB_2'mW=O_k(Qm\delta/(L^3\log(2m)))=o(g^2)$. The larger second count cannot be claimed for full lists.

### A shared-payment bound at unchanged local caps

Use the three-site residual supports at each height, with duplicates at the same height merged. Write $U_s$ for the minimum combined cost on these families as in (260). Let $v$ be the maximum **total number of triples** selectable with at most $s$ per height, disjoint within a height and with no unordered source pair used twice anywhere. This differs from counting heights filled to demand. Let $f$ count filled heights in one such maximum selection. Let $B\ge1$ bound the number of labelled triples containing any fixed pair across the list. Then
$$
 v\le U_s\le 6v-2sf-\left\lceil\frac{v}{1+3(B-1)}\right\rceil.
$$
The lower bound follows since a pair or local site pays for at most one selected triple and a cap pays for at most $s$. For full odd-defect supports $B=6D$ suffices by the six completions per height. If all heights are multiples of a common odd modulus $q>1$ on which the source is injective, take $B=3$. Indeed each of the three center roles determines the missing residue modulo $q$, hence the missing site, then its absolute defect determines the height. This gives $U_s\le (41/7)v-2sf$ in that setting.

**Proof of the upper bound.** Pay the $f$ caps and the selected sites at every unfilled height, costing $3v-2sf$. Each remaining triple contains a selected pair, else it could be added. Call a selected triple an owner of a remaining triple if one of its pairs occurs there. For one owner $abc$, consider the remaining triples having only this owner. First put aside copies of $abc$ itself at other heights. Each other private triple contains exactly one pair of $abc$.

Group the other private triples by their pair in $abc$. Record each by its height and third site outside $abc$. For triples in different groups these records must agree in height or in third site. Otherwise removing the owner and inserting both increases the total by one. The two insertions are at different unfilled heights, avoid all selected local sites, share only one site, and use no pair of any other owner.

If at most two groups are nonempty, pay their pairs and if necessary one owner pair for the set-aside copies, at cost at most two. With three nonempty groups, two groups have a common constant coordinate throughout their union. To see this, if one group contains two records differing in both coordinates, each other group is confined to the two opposite corners of their rectangle. These corners disagree in both coordinates, forcing the two other groups to be the same singleton. Otherwise any nonsingleton group lies on one row or column, and every record of the other groups lies on that line too. For three singletons use any two. In the common-height case pay the shared site of the two group pairs locally at that height. In the common-third-site case pay the pair of that site with the shared site of the two group pairs globally. Pay the remaining group pair globally, covering the set-aside copies too. Thus two payments always suffice for one owner's private triples.

For each remaining triple with multiple owners, link two of them arbitrarily. The simple graph on the $v$ owners has maximum degree at most $3(B-1)$ since each owner uses three pairs and itself counts against each multiplicity. Greedily select an independent set of at least $\lceil v/(1+3(B-1))\rceil$ owners. Pay only the two private payments there and all three pairs for every other owner. Each multiply owned triple still has a fully paid owner. If extra local payments exceed a cap, take the cap instead. This proves the bound.

**Scope for (259).** With preliminary removals charge their costs separately. For example, on an injective list with $U_s=|H|s$ for the residual instance, $v\ge(7/41)(|H|+2f)s$. Conversely a strict upper estimate on the displayed combined bound below the target would suffice. This comparison alone supplies no such estimate. It requires neither the two-site lemma nor a change of demand. [Record check](../erdos142-intersection/shared.py) · [Output](../erdos142-intersection/shared.log) covers all 2,535 compatible ordered triples of nonempty groups in a three-by-three grid.

### A uniform improvement on the factor three for residual triples

**Theorem.** Let $F$ be a finite family of three-element sets with a two-coloring having no monochromatic edge. Assume each pair belongs to at most six edges and every pairwise intersecting subfamily has a cover of size at most two. Write $v=\nu(F)$ for the maximum number of disjoint edges and $\tau=\tau(F)$ for the minimum number of sites meeting every edge. Then
$$
 \tau\le(3-\epsilon_0)v,\qquad
 \epsilon_0=1/374755040.
$$
The assumptions pass to all subfamilies. For the odd-defect problem, two endpoints have opposite parity, and a fixed pair has at most six completions. The intersecting-family hypothesis is supplied by either of the arithmetic tests below. It is essential to impose a restriction of this kind, as the height-13 example shows.

**Proof.** Fix a maximum matching with site union $S$. A replacement is an edge meeting $S$ in just one site. By the disjoint replacement bound proved below, $r$, the matching number of the replacements, satisfies $r\le K(3v-\tau)$ for $K=4998$. The proof there uses only the codegree and intersecting-family assumptions. Let $C$ consist of all sites of $r$ disjoint replacements. It meets every replacement by maximality, with $|C|=3r$ and $|C\cap S|=r$. Every edge meets $S$.

First suppose every edge has exactly two sites of one fixed color $X$ and one of the other color. Paying $C$ and all $2v$ matched sites of color $X$ suffices, since every edge avoiding $C$ meets $S$ at least twice. With $d=3v-\tau$ this gives
$$
 v\le d+3r\le(1+3K)d,\qquad
 \tau\le(3-\alpha)v,\quad \alpha=1/14995.
$$

In the general case use the two colors $X,Y$. Let $F_X$ consist of edges avoiding $C$ whose intersection with $S$ consists of two $X$ sites. Their remaining site is in $Y$ outside $S$. Define $F_Y$ symmetrically. These families have **disjoint vertex sets**, because their possible sites are respectively
$$
 (S\cap X)\cup(Y\setminus S),\qquad
 (S\cap Y)\cup(X\setminus S).
$$
Thus $\nu(F_X)+\nu(F_Y)\le v$. One cover pays $C$, all sites of $(S\cap Y)\setminus C$ and a minimum cover of $F_X$. Indeed an uncovered edge would meet $S$ at least twice and only in $X$, hence exactly twice by the coloring. Interchanging colors gives another cover. Adding their costs and applying the first case to both subfamilies yields
$$
 2\tau\le 6r+(3v-r)+(3-\alpha)v.
$$
Therefore $\alpha v\le2d+5r\le(2+5K)d$, giving the claimed constant. This resolves the near-equality case left in the replacement argument below.

**Application at the original demand.** In BD.4 for $k=3$, write $v_h(P)$ for the residual matching number after exceptional-site removal $W_h$ and the payment $P$. For every $P$ the combined cost is bounded above by
$$
 |P|+\sum_h\min\{s, |W_h|+(3-\epsilon_0)v_h(P)\}.
$$
On any good height with $|W_h|=o(\delta g)$, B1 therefore forces
$$
 v_h(\varnothing)\ge
 \left(\frac14+\frac{\epsilon_0}{4(3-\epsilon_0)}-o(1)\right)\delta g.
$$
This follows by dividing the BD.4 lower bound after subtracting $|W_h|$. On the arithmetic lists below with $r_3(M)/M=o(\delta)$ the removal condition holds outside $o(M)$ heights by averaging. The matching lower bound still exceeds the cap $s\sim\delta g/48$. An upper estimate after shared payments is missing, so this does not establish (259).

[Exhaustive check](../erdos142-intersection/parity.py) · [Output](../erdos142-intersection/parity.log). For a fixed three-versus-three coloring, all 262,144 families were classified by the hereditary intersecting-family test. The 197,184 eligible families passed the replacement, disjointness and cost inequalities. This small check supplements the argument and does not verify the arithmetic classification by itself.

### A linear saving from disjoint replacements

Fix one residual family of three-site supports at an odd height, after pair payments and any preliminary deletions. Assume every intersecting subfamily has a two-site cover, as ensured by the removal below. Let $M_1,\ldots,M_v$ be a maximum matching, $U$ the sites outside it and $\tau$ the cover number. A replacement for $i$ is an edge consisting of one site of $M_i$ (its anchor) and two sites of $U$. Let $r$ be the maximum number of disjoint replacements. Then
$$
 \boxed{\tau\le 3v-\lceil r/4998\rceil.}
$$
This saving is independent of the total number of links. The constant is deliberately conservative.

**Anchored covers.** The family $F_i$ of edges meeting only $M_i$ among matched edges is intersecting, since otherwise two edges replace one. Call a replacement eligible if $F_i$ has a cover of size at most two including its anchor. Whenever $i$ admits a replacement it admits an eligible one. Indeed if a site has no replacement anchored there, the other two matched sites cover $F_i$, and every replacement is eligible. Otherwise every site is an anchor and a two-site cover must contain a site of $M_i$ to hit $M_i$ itself.

Take any $s$ disjoint eligible replacements $E_i$, necessarily on distinct indices. Choose corresponding covers $C_i$ containing their anchors. Start with all matched sites paid. We want to substitute $C_i$ for $M_i$ on many indices. Any edge meeting three distinct substituted blocks and avoiding all their anchors would allow those three matched edges to be replaced by their disjoint replacements plus this edge, impossible. For the same reason an edge meeting exactly two blocks $i,j$ of the entire matching and avoiding their anchors must meet $E_i$ or $E_j$ outside the matching. It therefore has exactly one site in each block and a third site in $U$ belonging to one of these replacements.

On the $s$ indices join such conflicting pairs. Charge a link to an index whose replacement contains that third site. At the charged index there are at most two choices of nonanchor matched site and two choices of external site. A fixed pair has at most six completions, by choosing which of three positions is the center and the sign of the defect. Hence at most $24s$ links occur. An independent set has size at least $s/49$ by the random-order bound. Substituting there is safe, since edges meeting just one matched block are covered locally, and every edge meets the maximum matching. Thus $3v-\tau\ge s/49$.

**Removing the eligibility restriction.** Take a maximal disjoint collection of eligible replacements of size $s$. Temporarily pay the $s$ corresponding matched blocks and their $2s$ external sites, and discard all incident edges. The remaining $v-s$ matched edges still form a maximum matching, since a larger one could be combined with the removed matched edges. Each remaining block now has at least one site without a replacement. Otherwise all its original sites were anchors and some originally eligible anchor still has a replacement avoiding the paid sites, contradicting maximality. So every surviving replacement is eligible in the reduced family.

From $r$ disjoint replacements at least $r-3s$ survive, losing at most $s$ indices and at most $2s$ further replacements through external sites. Applying the first step to the reduced family gives
$$
 3v-\tau\ge (r-3s)/49-2s=(r-101s)/49.
$$
Together with $3v-\tau\ge s/49$ this gives the stated bound by $r\le102\cdot49(3v-\tau)$ and integrality.

**Remaining structure.** If $3v-\tau=o(v)$ then $r=o(v)$. Pay the two external sites of each member of a maximal disjoint replacement family and all its matched blocks, costing at most $5r$. Every surviving edge now meets the remaining matched union in at least two sites by maximality. The residual cover number is still $3(v-r)-o(v)$. Thus the near-equality case addressed above reduces to supports with at least two matched sites. A linear saving in the other case alone does not prove (259).

### A sharp odd-defect example and simultaneous removal of exceptions

**The two-site lemma does not hold at every height on genuine maxima.** At $h=13$ take $A=\{0,2,3,8,9,11\}$ in $[0,12)$. The [finite check](../erdos142-intersection/sharp.py) verifies freeness and excludes all $\binom{12}{7}=792$ larger seven-site candidates. The full supports of $|x+z-2y|=13$ are
$$
  (0,2,11),\ (0,3,8),\ (0,9,11),\ (2,3,9),\ (2,8,9),\ (3,8,11)
$$
listed in increasing order irrespective of role. There are no repeated-site supports. Every two supports intersect. Each site appears three times, so two sites cover all six only if their incidence lists are disjoint. The only pairs never appearing together would give such a cover, and all fifteen pairs appear. Thus $\nu=1$ and $\tau=3$. The lift fits in $[0,36)$, outside the short-height regime at this source length.

**Persistence at short relative height.** For any free $B\subset[0,n)$ the set $A+36B$ is free, and its full defect-13 family is the disjoint union of $|B|$ copies of that example. A nonconstant high triple has absolute defect at least one before scaling, while the low contribution has magnitude at most 22, giving absolute defect at least 14. Thus $\tau=3\nu=3|B|$ exactly. For maximum $B$ this source has at least $r_3(36n)/6$ points by subadditivity. Scaling the set and height by any odd integer preserves the supports. The height can therefore have large prime divisors, though the sites then collide modulo those divisors. This does not produce near-maxima at the B1 accuracy. [Check output](../erdos142-intersection/sharp.log).

**A uniform replacement on long arithmetic lists.** Let $Y$ be any free source of size $t$ and $H$ an arithmetic progression of $M$ distinct positive odd heights. Put $K=6^{10}$ and discard at height $h$ all sites $a$ participating in any relation
$$
 D(a-b)=Jh,\quad b\in Y,\quad 1\le D\le K,\quad 1\le |J|\le20K.
$$
Call the discarded set $W_h$. Then
$$
 \sum_{h\in H}|W_h|\le 40K^2 t\,r_3(M).
$$
Indeed for fixed $a,D,J$ the admissible indices of the height progression are triple-free. A progression of indices gives a nonconstant progression of partners $b=a-Jh/D$ in $Y$. Sum over these choices. This also removes the repeated-site cases $D=1$, $|J|=1$.

The rational-separation certificate below now applies to every intersecting subfamily remaining at every height, simultaneously for all later pair payments and preliminary deletions. No injective reduction is required. For the local cost in (259) take a maximum matching of size $v_h$ after this removal and all payments, with $e_h$ links as below. An upper bound before removal, including the cap, is
$$
 \min\left(s,|W_h|+3v_h-\left\lceil v_h^2/(v_h+2e_h)\right\rceil\right),
$$
with zero saving when $v_h=0$. If $s\asymp t/L$ and $Lr_3(M)/M=o(1)$ the total cost of removal is $o(Ms)$. At a shrinking target fraction $\theta$ one instead needs $Lr_3(M)/M=o(\theta)$ for this error estimate to suffice. This transfers the local saving to the lists at the stated cost, without proving that the remaining matching and link counts meet (259).

### Two-site covers of intersecting arithmetic triples

**Computer-assisted lemma.** A pairwise intersecting family of nonconstant three-term arithmetic progressions in the rationals or in a prime field of characteristic greater than 31 has a vertex cover of size at most two. Edges are unordered supports. The bound on the characteristic cannot simply be dropped. The [finite evidence](../erdos142-intersection/README.md) includes counterexamples at 5, 7, 11, 13, 17, 19, 29 and 31. This lemma concerns intersecting families only.

**Reduction to the certificate.** Suppose no two vertices cover. Normalize an edge to $E=\{0,1,2\}$ by an affine map. There is a second edge $F$ meeting it in just one point $i$ since otherwise any two points of $E$ cover. Write $F=\{i,u,v\}$. Given any two distinct points $a,b$, the only possible completions are $2a-b,2b-a,(a+b)/2$. Thus $v$ has three choices as an affine function of $u$. A third edge $G$ avoids $i$ and contains one point each of $E-\{i\}$ and $F-\{i\}$ plus a completion. This gives $3\cdot3\cdot2\cdot2\cdot3=108$ seeds. Every edge meets the union of these three edges in at least two vertices, since they have no common vertex. Enumerate all completions of all pairs in the union. This includes edges with a new vertex outside the union.

[certify.py](../erdos142-intersection/certify.py) represents the resulting coordinates by integer pairs $(a,b)$ for $(au+b)/8$. There are at most three successive halvings. Only equality patterns matter. For each seed the program tests generic distinct forms and each rational collision value of $u$ separately. It rejects degenerate seeds, keeps distinct triples meeting the seed edges and searches for an intersecting extension without a two-site cover. At each recursive step any prospective cover pair of the current family must be avoided by some next edge. Both vertices of every such pair are already in the current union since there is no common vertex. Branch on the first avoiding edge in a fixed enumeration, dropping earlier avoiding candidates and retaining only candidates meeting the added edge. A branch with no available avoiding edge fails. A family with no cover pair triggers an assertion. The [run](../erdos142-intersection/certificate.log) exhausted 9,684 valid seed specializations, including generic cases, without this assertion.

**Transfer to primes.** For each seed include the point at infinity $(1,0)$ with the reduced homogeneous pairs representing the finite collision values. The largest coefficient difference is 192. Distinct collision values stay distinct modulo a prime exceeding 192 unless it divides a nonzero determinant of two reduced pairs. The certificate computes all such determinants, including those with infinity. None has a prime divisor larger than 113. For primes through 192 use [direct enumeration](../erdos142-intersection/primes.py) in the field. Reflection permits $i=0,1$ and the two remaining entries of $F$ are sorted. For each distinct pair consisting of the seed union and $F$, the program retries all eligible third edges on that union before the same extension search. The [output](../erdos142-intersection/primes.log) has no counterexample above 31.

**At any odd height.** Consider a pairwise intersecting family of three-site supports of $x+z-2y=\pm h$ on integers. If the sites are injective modulo a prime $p>31$ dividing $h$, the lemma applies immediately. Even without injectivity, failure of a two-site cover forces a pair of distinct sites $a,b$ with
$$
 D(a-b)=Jh,\qquad 1\le D\le6^{10},\qquad 1\le |J|\le20\cdot6^{10}.
$$
Indeed take three seed edges as above without normalizing. For each of at most 15 pairs in their union of at most six vertices choose an edge avoiding it. Each added edge adds at most one vertex. This subfamily still has no cover pair and has at most 21 vertices. Choose one signed equation per edge, with coefficient matrix $M$. The rational kernel of $M$ has no vector with all coordinates distinct by the rational lemma. Hence some coordinate difference vanishes on the entire kernel (a finite union of proper linear subspaces cannot cover a rational vector space, by taking the product of their nonzero defining linear forms). This difference belongs to the row span. Express it in a basis of $r\le20$ rows, since constants lie in the kernel. Restrict to $r$ independent columns. By Cramer's rule and the row norm bound $\sqrt6$, the common positive denominator and absolute numerators are at most $6^{10}$. Evaluating on the actual coordinates gives the claimed relation, with $J\ne0$ by distinctness.

**Saving on the local cost in (259).** Fix the paid pairs and discard their supports. Suppose only three-site supports remain. Take a maximum disjoint family of size $v$. For each matched edge collect the supports meeting that edge and no other matched edge. They intersect pairwise, since otherwise two could replace one. Call an index good when this local family admits a two-site cover. On the $b$ good indices put a graph by choosing one link between two matched indices for each support meeting at least two matched edges, retaining that link only if both indices are good. Let $e$ count distinct retained links. For any independent set of good indices replace each of their three payments by its two-site cover. Every support meeting several matched edges still meets a fully paid matched edge by its chosen link. Thus for $b>0$
$$
 \tau\le 3v-\left\lceil b^2/(b+2e)\right\rceil.
$$
The independent-set bound follows by taking vertices preceding all neighbors in a random ordering and applying Cauchy–Schwarz. On the injective prime lists above $b=v$. For arbitrary heights each bad local family contains a pair with the displayed rational separation. There is no claim that these witness pairs are distinct across indices. Dense links can reduce the guaranteed saving to one, and this does not prove (259).

### Removing mandatory pairs before the odd-defect cut

For triples take a free source $A$ after any preliminary deletions, a positive odd height $h$ with both rows fitting, and fixed paid pairs $P$. Let $F$ consist of the supports of $x,z,y\in A$ with $|x+z-2y|=h$ containing no paid pair. Write $L=\{x\in A:x+h\in A,\ \{x,x+h\}\notin P\}$, $R=L+h$, $U=A\setminus(L\cup R)$ and $d=|L|$. The two-site supports are exactly the unpaid distance-$h$ pairs. They form a matching because $A$ contains no triple of step $h$.

**Orientation rule.** No three-site support lies wholly in $L$ or wholly in $R$. For signed defect $+h$, a matched endpoint cannot be upper, since shifting it down gives a progression in $A$. If the shifted endpoint equals the center, the other endpoint must already equal the center, excluded here. Moreover if a matched endpoint and the center are both lower, shifting both up gives a progression. Its moved endpoint differs from its moved center, so it is nonconstant. Reflection gives the assertions for $-h$. In fact an all-matched support has two lower endpoints and an upper center or the reverse.

Let $F_U$ be the supports wholly in $U$. For $B=L,R$ define $G_B=\{e\cap U:e\in F,\ e\cap B=\varnothing\}$. No projected edge is empty by the rule. Then
$$
 d+\tau(F_U)\le \tau(F)\le d+\min(\tau(G_L),\tau(G_R)).
$$
The lower bound uses disjoint obligations. The upper deletes one whole side and then covers only unmatched sites. It applies directly to the local cost in (259) for this $P$.

**Independent choices.** Fix a minimum cover $X$ of $F_U$ and discard every support meeting $X$. Connect the mandatory pairs whenever one surviving support meets both. In each connected component $J$, group the remaining mixed supports (meeting matched and unmatched sites) that use only lower matched sites or only upper matched sites. Write $a_J,b_J$ for the minimum cover costs of their unmatched projections respectively. Deleting a uniform side in each component hits every all-matched support and every support using both sides. Hence
$$
 \tau(F)\le d+|X|+\sum_J\min(a_J,b_J).
$$
The same bound holds after minimizing over all covers $X$ of $F_U$. In particular if each component has at most one nonempty group for some minimum $X$, the lower bound is attained. This construction permits a different orientation in every component and height. It does not show that the summed costs fall below the target.

**Dense-bin consequence.** For a common $A,P$ and all positive odd heights up to $2q-3$ with $q\ge2$, each opposite-parity pair within one length-$q$ bin contributes once to a mandatory matching unless paid. Thus $|P|+\sum_h\tau(F_h)\ge\sum_i e_i o_i$ for the uncapped costs. With caps $s$ one still has $|P|+\sum_h\min(s,\tau(F_h))\ge\sum_h\min(s,d_h^{\rm full})$ where the full counts precede pair payments, since one paid pair removes at most one mandatory edge across this list. No parity balance is assumed, so the bound can vanish on a monochromatic source.

[Exact enumeration](../erdos142-mandatory-pairs/test.py) · [Counts](../erdos142-mandatory-pairs/test.log). For every maximum through length 15, odd height at most the length, and either no paid pair or one paid source pair, 7,783 tests verified the two uniform-side bounds. The lower bound was strict 1,172 times and the upper strict 291 times. The largest uniform-side excess observed was one. This does not bound that excess in general.

### Sparse blocks force cross-block progressions or pair costs

Fix $k\ge3$. Divide $[0,m)$ into consecutive bins of length $q$ with the last possibly short, $4\le q\le m$. Put $R=r_k(\lceil m/q\rceil)$ and $g=r_k(m)$. Take any surviving sites after common deletions. Write $T$ for their number, $a_i$ for their bin counts and $B=\sum_i\binom{a_i}{2}$. Fix any set $P$ of paid pairs. Count by $U$ increasing site tuples in $k$ distinct bins whose bin indices form an arithmetic progression and which contain no paid pair. Every consecutive second difference in a tuple has magnitude at most $2(q-1)$. For a free source at least one is nonzero.

For every $0\le p\le1$,
$$
 R\ge pT-p^2(B+|P|)-p^k U.
$$
Indeed sample sites independently with probability $p$. For every sampled same-bin pair, paid pair and unpaid tuple remove one member if still present. The survivors occupy different bins and their indices are free, proving the estimate by expectation. In particular if $T\ge 2R$, taking $p=2R/T$ yields
$$
 B+|P|+(2R/T)^{k-2}U\ge T^2/(4R).
$$
This is a lower bound on a shared payment, without any assumed factorization of the source.

**Scale for genuine maxima.** Write $v=\lfloor q/2\rfloor$. Then $g\ge Rr_k(v)/2$. Indeed $qX+Y$ fits for maxima of lengths $\lfloor m/q\rfloor,v$, and the low second differences have magnitude below $q$, forcing both coordinates affine separately. Increasing the quotient length by one at most doubles its rank. Thus for $q\to\infty$, $T\ge c g$ with fixed $c>0$, and $\max_i a_i\le q^{1-\epsilon}$ for fixed $\epsilon>0$, the digit lower bound gives $T/R\ge q^{1-o(1)}$ and $B=o(T^2/R)$. Either $|P|\ge T^2/(16R)$ or $U\ge 2^{-k-1}T(T/R)^{k-1}$ for all sufficiently large $q$. In particular a positive fraction of a maximum cannot occupy sparse bins whose occupied indices are free. This excludes the high-digit example below at its bin length $Q$ even if the low patterns vary independently from bin to bin.

**Odd defects with three distinct sites.** For triples instead match even to odd surviving sites disjointly inside each bin, using $a_i=\min(e_i,o_i)$ matched pairs there and $T=\sum a_i$. Use the same $B$ formula. Take as $U$ the number of unpaid triples in three bins in progression with odd defect $|x+z-2y|$. The displayed inequalities still hold. Sample the matched pairs as units. A paid pair between different units forbids their simultaneous selection, and payments within a unit are irrelevant. For any three retained units in bins in progression, choose the even left site, even middle site and odd right site. They have odd defect at most $2q-3$, and specify their three units uniquely. Hence the expected cost of deleting one unit for each sampled unpaid canonical triple is at most $p^3U$. This proves the assertion. These are actual mixed progressions in the doubled lift whenever both rows fit.

With $T\ge2R$, any subsequent height-dependent deletions covering those odd triples must satisfy
$$
 \sum_{h\le 2q-3,\ h\ \mathrm{odd}} |Z_h|
 \ge \frac{(T^2/(4R)-B-|P|)_+}{12R}.
$$
Indeed each fixed site at height $h$ belongs to at most $6T$ canonical triples. Choose its role, a unit for one specified other role and the sign. The last site is determined. Apply the sampling inequality to the canonical triples alone and divide their lower bound by $6T$. The resulting scale can be too small for (259), and parity mixing is an additional hypothesis. No bound for a single specified height follows.

**Stronger payment bound with local deletions.** In either version let $Z$ count all additional site payments with multiplicity covering the unpaid tuples, and put $T'=(T-Z)_+$. Then
$$
 |P|\ge \frac{(T')^2}{2R}-\frac{T'}{2}-B.
$$
Keep exactly $T'$ units untouched by the local payments. Join units sharing a bin or a paid pair. An independent set has at most $R$ members, since a progression in its indices would give an untouched unpaid tuple. In a uniform random ordering, the units preceding every neighbor are independent and have expected count $\sum_v(1+\deg v)^{-1}\ge (T')^2/(T'+2B+2|P|)$ for $T'>0$. Rearranging proves the bound. In particular with sparse bins, $T\ge cg$ and $|P|=o(T^2/R)$ one needs $Z\ge(1-o(1))T$. This aggregate bound may still fall below the sum of the individual caps.

### Almost complete phase matchings with no cycles

The third sites alone do not force a positive fraction of path endpoints in the three-rounding test below. There exist margin-three sets of size $t$ for which every phase requires $(1/3-o(1))t$ deletions to remove rounded triples. All projected edges are forced and the union is acyclic. These examples can have size $m^{1-o(1)}$ in $[0,2m-2]$. This exponent does not ensure proximity to a genuine maximum at the accuracy needed for joining.

**Construction.** Fix $n\ge2$. Starting with $W_0=0$, put
$$
 d_i=3W_{i-1}+3n+4,\qquad W_i=W_{i-1}+2d_i+3.
$$
Take all sums choosing one entry from $(0,d_i,2d_i+3)$ in each coordinate. The entries have residues $0,1,2$. The largest differing coordinate separates two sums by at least $d_i-W_{i-1}$. Thus all $3^n$ points are distinct with gaps at least three.

In an ordered triple of sums each coordinate is constant, runs through the three entries in either direction (defect $+3$ in both cases), or has absolute defect at least $d_i$. The last assertion follows by writing the entries as digit times $d_i$ plus three on digit two. A nonzero digit defect of magnitude one has correction zero or of the same sign, and larger magnitudes lose at most six. If $i$ is the highest coordinate of this last kind, the lower coordinates contribute at most $2W_{i-1}$ in magnitude and the higher ones at most $3n$. Hence the total absolute defect is at least four, in fact at least $W_{i-1}+3i+4$ using $3(n-i)$ above. Otherwise a nonconstant triple has defect three times the number of varying coordinates. Thus margin three holds and the only defects of magnitude three or four are single-coordinate lines.

**Cover bound.** Each line rounds to a progression in exactly the phase where its center has shifted residue zero. Its forced directed pair changes digit one to two, so the sum of digits increases strictly. Each phase has $n3^{n-2}$ lines by uniformity of the other digits modulo three. For a word $w$ with value $x$, the number of incident lines in phase $p$ equals the count of digit $(x+p+1)\bmod3$ in $w$. Each fixed digit count on uniform words has mean $n/3$ and variance $2n/9$. Thus the sum over all words of the positive excess of the incident count over $n/3$ is at most $3^n\sqrt{2n}$ by summing the three mean absolute deviation bounds. A cover of size $u$ must satisfy
$$
 n3^{n-2}\le nu/3+3^n\sqrt{2n},\qquad
 u\ge 3^n(1/3-3\sqrt{2/n}).
$$
One residue class of size $3^{n-1}$ covers. Every cover of the projected graph covers these lines, so the bipartite matching theorem gives the same lower bound on matching size. Taking all three matchings produces only $O(3^n/\sqrt n)$ paths and no cycles.

**Larger sources.** Let $W=W_n$, $Q=2W+5$, and add $Q B$ to this digit set for any ordinary triple-free $B$ in $[0,\lfloor m/Q\rfloor)$. A nonconstant high-coordinate triple has nonzero integer defect, even allowing repetitions, so its physical defect has magnitude at least $Q-2W=5$. The argument therefore applies separately in every copy, with phases permuted. Take $n=\lfloor\log\log m\rfloor$ and $B$ maximum. Since $W=O(n7^n)$ and $r_3(v)=v^{1-o(1)}$ by the digit bound, the total size is $m^{1-o(1)}$. However placing $\lfloor Q/3\rfloor$ as a potential low-digit length also gives
$$
 r_3(m)\ge |B|r_3(\lfloor Q/3\rfloor)
$$
by the same product argument. As $Q\asymp n7^n$, the ratio $3^n|B|/r_3(m)$ tends to zero. This explicitly separates the example from the near-maximum regime.

[Construction check](../erdos142-paired-span/cube.py) · [Output](../erdos142-paired-span/cube.log). Dimensions two through seven were checked for spacing, margin, rounded lines and exact incidence counts.

### Three simultaneous rounding tests for adjacent pairs

Let $C$ be $t$ increasing integers of margin three (gaps and absolute triple defects at least three), normalized to start at zero and end at $M$. For $p=0,1,2$ put
$$
 f_p(x)=\lfloor(x+p)/3\rfloor,\qquad
 R_p=r_3(1+f_p(M)),\qquad b_p=(t-R_p)_+.
$$
Count increasing triples in $C$ of absolute defect three with all residues distinct by $T_3$, and of absolute defect four with endpoints congruent modulo three by $T_4$. Then
$$
 T_3+T_4\ge\sum_p b_p.
$$
More precisely there is a selection of $\sum_p b_p$ distinct such triples, each represented by an ordered pair of its sites, forming disjoint directed paths and cycles on $C$ (including isolated vertices as paths). Every cycle has length divisible by three. The number of paths is $t-\sum_p b_p$.

**Proof.** Each $f_p$ is injective. For $x<y<z$ set $d=x+z-2y$ and take residues of $x+p,y+p,z+p$ in $\{0,1,2\}$. The images form a progression exactly when the residue defect equals $d$. For $d=3$ the center must have residue zero and the ends one and two. This occurs in exactly one phase if the residues are distinct, and never otherwise. For $d=4$ the center must be zero and both ends two. Congruent ends suffice since $d\equiv1\pmod3$ forces the required offset from the center. For negative defects complement the residues by $r\mapsto2-r$. Larger magnitudes cannot occur in the rounded progression. In particular no triple is used twice.

For every resulting progression choose arbitrarily one source pair directed from shifted residue zero to shifted residue two. Every vertex cover of this bipartite graph meets every rounded progression, so it costs at least $b_p$. The bipartite matching theorem gives $b_p$ disjoint edges, even if duplicate edges are merged. Choose one witnessing triple per edge. In the combined graph every residue is the tail class once and the head class once. Indegree and outdegree are at most one and each step decreases the original residue by one modulo three. This proves the decomposition and path count.

**Consequence at the joining scale.** For $M\le2m-2$ put $R=r_3(\lfloor2m/3\rfloor+1)$. Each residue class has at least $(t-R)_+$ sites and at most $t-2(t-R)_+$ sites. At least $t-2(t-\sum_p b_p)$ sites have both incoming and outgoing edges. Consequently if $R\le(2/3+o(1))t$, the three classes each have size $(1/3+o(1))t$ and all but $o(t)$ sites have both incidences, for every choice of projections. This is conditional on the displayed rank comparison. It does not assert that comparison on B1 lengths. For a first strict improvement $M<3S_1(t)$, at least $\min(3,3S_1(t)-M)$ phases have $b_p\ge1$ since $M+p<3S_1(t)$ on those phases.

[Finite check](../erdos142-paired-span/phases.py) · [Results](../erdos142-paired-span/phases.log). Across all normalized configurations of at least two points through span 24, the count rule and matching bounds passed for 387 configurations and 1,199 choices of phase and projection. Both residue qualifications matter. For example $(0,3,9)$ has defect three but contributes in no phase.

### An exact test for two residues in a shortest-span counterexample

For $t\ge2$, a margin-three configuration of span strictly below $3S_1(t)$ using at most two residues modulo three exists **if and only if** some shortest ordinary triple-free configuration $0=a_1<\cdots<a_t=S_1(t)$ has no directed path from $t$ to $1$ in the following graph.

* For a unit gap put $i+1\to i$.
* For $i<j<l$ with $a_i+a_l-2a_j=1$ put $i\to j$ and $l\to j$. For defect $-1$ reverse both arrows.

**Proof.** Normalize the margin-three configuration to start at zero. With residues in $\{0,1\}$ rounding down after division by three gives a shorter ordinary free configuration. Indeed rounded values increase strictly and a rounded progression would give original defect at most two in magnitude. This contradicts minimality. With residues in $\{0,2\}$ use ceilings instead. The same argument works because the entries have form $3a_i-b_i$ with $b_i\in\{0,1\}$. The rounded span must equal $S_1(t)$ and the original span must be exactly $3S_1(t)-1$, so $b_1=0,b_t=1$.

Conversely for any such shortest $a$, the unit gaps and unit defects retain margin three exactly when $b_u\le b_v$ on each arrow $u\to v$. For instance at defect $+1$ the inequality is $b_i+b_l\le2b_j$, equivalent for bits to both endpoint inequalities. Larger defects remain of magnitude at least four. Thus reachability forbids the required endpoint bits, and if the path is absent the indicator of the vertices reachable from $t$ works.

**Further constraint from genuine minimality.** For any working bits, the integers $a_i-b_i$ are strictly increasing by the gap arrows and have span $S_1(t)-1$. They must contain a progression. Unit defects retain their sign and absolute value at least one, so some defect $+2$ has endpoint bits both one and center bit zero, or some defect $-2$ has the complementary bits. In particular every successor-closed set containing $t$ and omitting $1$ must realize one of these two obstructions.

**Finite scope.** The [enumeration](../erdos142-paired-span/rigid.cpp) found the path on all shortest sources for $3\le t\le26$ ([counts](../erdos142-paired-span/rigid.log)). It uses the span search below with margin one and continues through all solutions at the first feasible span. Reflection reverses both vertex order and arrows, preserving the test. Counts include both orientations on equal outer gaps when distinct. The case $t=2$ follows directly. A [separate bit enumeration](../erdos142-paired-span/check_rigid.py) agreed on [2,162 configurations](../erdos142-paired-span/check_rigid.log) through span 16. The two-residue result does not extend the unrestricted span search beyond 20.

### A persistent gap when midpoint signs are fixed

In the adjacent-pair test below, fixing all midpoint signs changes the dilation question. For every $j\ge1$ there is a sign pattern on $5^j$ ordered points whose minimum integer spans with gaps and absolute defects at least $1$ and $3$ respectively are
$$
 9(17^j-1)/16\quad\text{and}\quad 25(17^j-1)/16.
$$
Thus tripling the first minimum overshoots the second by a fixed proportion, even for arbitrarily many points.

**Five points.** Use the signs of $0,1,4,6,9$. For odd margin $s\ge1$ the exact minimum is $8s+1$. Indeed for $0,b,c,d,e$ the signs and gap constraint give
$$
 b\ge s,\quad 2c\ge b+d+s,\quad e\ge2c+s,\quad 2d\ge b+e+s.
$$
Hence $e\ge b+d+2s\ge(3b+e+5s)/2$, so $e\ge8s$. Equality forces $b=s,d=5s,c=7s/2$, impossible for odd $s$. The witness
$$
 0,\ s,\ (7s+1)/2,\ 5s+1,\ 8s+1
$$
has signed defects in lexicographic index order
$((3s+1)/2,3s+1,6s+1,-2s,s,-2s-1,-s,2s,-s-1,(3s-1)/2)$.
In particular the two witnesses at margins one and three have spans 9 and 25.

**Iteration.** Start with a singleton. At each level use five consecutive copies of the preceding pattern. Triples from three distinct blocks have the five-point signs. For two points in an earlier block and one later require positive defect, and for one earlier and two later require negative defect. Fix the original margin $d_0\in\{1,3\}$ and let $W$ be the preceding minimum span. Every block has width at least $W$. Its five block starts must have gaps at least $2W+d_0$ by testing the first and last points of one block against the next start (use the ordinary gap for singletons). For positive cross-block signs take the two outer starts and the middle block's last point. For negative signs take the outer last points and the middle start. Thus every signed constraint on starts has margin at least $s=2W+d_0$. By the five-point calculation the total span is at least $8s+1+W$. Conversely use the displayed starts and five optimal blocks of width $W$. Within-block offsets change a defect by at most $2W$, and the start gaps ensure the required two-block signs with margin $d_0$. This attains $17W+8d_0+1$, proving the formulas by induction.

**Limits of rounding.** Even allowing independent floor or ceiling at every point after division by three fails on $(0,7,11,18)$ with margin three. The two interior points must round to $2$ or $3$ and $3$ or $4$. A $3$ gives a midpoint of $0,6$, and $2,4$ give a triple with $0$. This rules out a coordinatewise proof.

**Unrestricted comparison.** These patterns need not minimize span over all signs. Already $0,1,3,7,8$ has margin one and span eight. The [second exhaustive search](../erdos142-paired-span/search.cpp) finds $S_3(t)=3S_1(t)$ through $t=20$. It fixes both endpoints, reflects so the first gap is no larger than the last, and uses the smaller-size minimum span between each pair of chosen indices. Each placed pair excludes all third points violating the margin in any role. The first gap is at most half the span left after reserving the minimum width of the interior points. These prunings preserve a witness at the minimum. [Search output](../erdos142-paired-span/search.log) · [Rounding search](../erdos142-paired-span/rounding.py) · [Witness checks](../erdos142-paired-span/verify.py) · [Results](../erdos142-paired-span/verify.log). No asymptotic claim about unrestricted optimizers follows.

### Joining by adjacent pairs from two ordered configurations

For triples define $S_d(t)$ as the least span of $t$ increasing integers with all successive gaps and all absolute defects $|x_i+x_l-2x_j|$ for $i<j<l$ at least $d$. Thus $S_1(t)=a(t)-1$. The following three statements are equivalent.

1. A triple-free subset of $[0,2m)$ consists of $t$ disjoint pairs of consecutive integers.
2. $S_3(t)\le 2m-2$.
3. There are increasing triple-free configurations $A,B$ of size $t$ in $[0,m)$ with identical defect signs on every ordered index triple $i<j<l$, no such triple having absolute defect one in both, and no successive gap equal to one in both.

**Proof.** Write the pairs as $c_i+\{0,1\}$. Two starts at distance two give a progression, and distance one violates disjointness. With gaps at least three, a progression using two points from one pair is impossible, since its step would be one. For three different pairs the offsets contribute every integer in $[-2,2]$ to the defect. This proves the first equivalence by translating the least start to zero.

Given the configurations in 3, add corresponding entries to get starts. Each gap is at least three and like-signed defects add in magnitude to at least three. Conversely split each start into $\lfloor c_i/2\rfloor$ and $\lceil c_i/2\rceil$. Both lists are strictly increasing in $[0,m)$, and their gaps sum to the original gaps. Each defect differs from half the original defect by at most one, hence is nonzero with the original sign. The two defects sum to the original, proving the remaining conditions. In particular one may impose $B_i-A_i\in\{0,1\}$ without loss of existence.

**Quantitative use.** For two configurations with identical signs, mark all common unit triples and **all pairs of indices** at distance one in both configurations. Removing a hitting set of $u$ indices leaves a free construction of size $2(t-u)$ in $[0,2m)$. No new common unit pair can arise since distances of retained points do not change. Therefore any such hitting set costs at least $t-r_3(2m)/2$. With $g=r_3(m)$, finding configurations with $g-t+u=o(g/\log\log m)$ along the prescribed lengths below would suffice for the triple joining estimate there. For $A=B$ the conflicts reduce to those of the original height-one lift.

**Finite check.** [Search](../erdos142-paired-span/spans.py) and [output](../erdos142-paired-span/spans.log) give $S_3(t)=3S_1(t)$ for $2\le t\le16$. The upper bound follows by dilation. For the lower search, normalize the first point to zero and test spans from $S_d(t-1)+d$ upward. After appending $x$, exclude future points below $x+d$ and within distance $d-1$ of any $2x-y$ for earlier $y$. This checks every triple when its final point is chosen. With $j$ points already fixed, the next candidate must leave span $S_d(t-j)$ for the tail including itself. These exhaustive bounds use only previously determined smaller sizes. The computation gives no general equality. For example $m=7$ admits starts $0,3,9,12$, while four identical-source pairs would require even starts with gaps at least four, forcing $0,4,8,12$ and a progression.

### A shared budget for odd and even defects in triples

Let $A\subset[0,m)$ be triple-free of size $t$. Take a nonempty set $H$ of distinct positive odd heights at most $w$. For $h\in H$ consider source triples $x,z,y\in A$ with $|x+z-2y|=h$ or $2h$ respectively, allowing repeated sites. Use one common set $P$ of unordered distinct source pairs. At height $h$ let $U_h,V_h$ cover the odd and even families respectively after ignoring supports containing a paid pair. These are full families without clipping. The odd family is exactly the mixed obstruction for $2A,2A+h$ by alternating parity.

For each paid pair fix in turn its three roles (endpoints, or either site as center). Count possible third sites giving absolute defect in $H$ or $2H$ in that role. Let $D$ bound the total over roles per pair. Then
$$
 2\sum_{h\in H}(|U_h|+|V_h|)+2D|P|\ge |H|(2t-r_3(m+w)).
$$
If pairs are used **only** to excuse even supports and $U_h$ covers every odd support, the coefficient $2D$ improves to $D$.

**Proof.** A role and third site determine a unique height and defect type since $H$ and $2H$ are disjoint. Charge each paid odd triple to a witnessing pair and delete one source per such triple, in addition to $U_h\cup V_h$. The remaining set $B$ satisfies $B\cap(B+h)=\varnothing$ since a difference $h$ gives an odd defect with repeated site. In $B\cup(B+h)$ any mixed progression has source defect of absolute value $h$ or $2h$ by the second difference of its binary row labels. Only $2h$ remains. Its signed defect uniquely fixes the alternating labels, so a paid even triple with specified center and unordered endpoints yields at most one physical progression. Delete one physical site per such progression. The resulting free set has size at most $r_3(m+w)$. Each charged odd triple costs at most two physical sites and each even triple at most one. Sum over heights using the role count. This also proves the improved coefficient.

If all heights are multiples of an odd $q$ and $A$ is injective modulo $q$, take $D=3$ since every role determines the missing residue. More generally take three times the largest column occupancy. For $t=r_3(m)$ and $r_3(w)=o(t)$, subadditivity gives $2t-r_3(m+w)\ge(1-o(1))t$. Thus if the full odd covers cost $o(|H|t)$ in total, even covers of total cost $o(|H|t)$ require $D|P|\ge(1-o(1))|H|t$. This rules out a simultaneous cheap payment at scale $|H|t/(DL)$ for $L\to\infty$. It gives no contradiction for the odd family alone in (259). The injectivity condition is optional and is not asserted for a general optimizer.

### Intersections of competing residue covers

Use $A,t,L$ as below and fix $C>0$. From the primes up to $\exp(CL)$ one can remove $O_{k,C}(L^{11})$ primes depending only on $A$ so that the following holds simultaneously for **every** height, preliminary deletion, shared pair payment $P$ and residual family $F$ of nonempty supports of size at most $k$ on $A$. Write $c=\tau(F)$ and let $c(q)$ count whole classes as below.

If $q_1,\ldots,q_{k+1}$ are pairwise coprime products of at most $L$ distinct surviving primes each and $c(q_i)\le\alpha t$ for every $i$, then
$$
 c\le {k+1\choose2}t\big((\alpha+L^{-2})^2+L^{-2}\big).
$$

**Proof.** Write $e=L^{-2}$. Apply the single-law argument below to the uniform law on $A$, allowing products of up to $2L$ primes. Explicitly, for $u$ pairwise coprime products whose total variation errors exceed $e$, (88) gives $2ue^2\le O_{k,C}(1+L\sqrt u)$ while their product is at most the source length. The first $u$ past a sufficiently large constant times $L^{10}$ still has log product $O_C(L^{12})=o(\log m)$, so a maximal such collection uses $O_{k,C}(L^{11})$ prime factors. Remove them. This ensures error at most $e$ both for each $q_i$ and for $q_iq_j$ with $i\ne j$.

Take minimizing covers $B_i$ in $A$. The selected fraction of all residues modulo $q_i$ is at most $\alpha+e$. By the Chinese remainder theorem and the product error, $|B_i\cap B_j|/t\le(\alpha+e)^2+e$. Every support hits all $k+1$ covers. Since it has at most $k$ sites, some site lies in two covers. Hence the union of pairwise intersections covers $F$, proving the bound.

**Adaptive choices at the B1 scale.** Fix $s\asymp t/L$ and $K={k+1\choose2}((sL/t+1)^2+1)$. For each height and each $P$, either $c\le Kt/L^2$ or all products with $c(q)\le s$ meet a set of at most $kL$ primes. Indeed take the prime factors of a maximal pairwise coprime collection of cheap products. Modulus one cannot be cheap for a nonempty family when $s<t$. In particular at most $k$ single surviving primes are cheap at that height. The small hitting set may depend on both height and payment.

For (259), consider a proposed payment $P$ and heights on which there are $k+1$ such alternatives for the **same residual family**. Replace the local choices on all those heights by the intersection covers. Their total cost is at most $Kt/L^2$ times their number, with $P$ unchanged. This saves a factor of order $L$ against the cap there. It does not establish that competing covers exist, and if the right side of (259) is much smaller than $|H|t/L^2$, even that cost can be too large.

**Higher intersections.** For any fixed integer $a\ge2$ remove instead $O_{k,C,a}(L^{4a+3})$ primes by the same argument with error $L^{-a}$ and products of at most $aL$ primes. Given $k(a-1)+1$ pairwise coprime cheap alternatives at one height, each support has a site in at least $a$ covers. Taking the union of all $a$-fold intersections gives
$$
 c\le {k(a-1)+1\choose a}t\big((s/t+L^{-a})^a+L^{-a}\big)=O_{k,a}(t/L^a)
$$
for $s\le t/L$. Thus if $D\le L^d$ for fixed $d\ge0$, any fixed integer $a>d+1$ would suffice for (259) given these alternatives at every height with $P=\varnothing$ and $s\asymp t/L$, $s\le t/L$. The required existence remains unproved.

### Cost of residue covers after a fixed shared pair payment

Use the divisible lengths below, $L=\log\log N$, a maximum source $A$ of size $t$ and any nonempty finite height list $H$. Fix the shared pair set $P$ and all preliminary deletions. Write $F_h$ for the residual support family on $A$ after discarding words paid by $P$. Every support is nonempty of size at most $k$. Let $c_h=\tau(F_h)$ and let $c_h(q)$ be the least number of sites of $A$ paid by a cover that selects whole residue classes modulo $q$ within $A$. This counts even inactive sites in selected classes. For fixed $b,C>0$ and $\eta=L^{-b}$ the following holds.

From any list of distinct primes $p\le\exp(CL)$ remove $O_{k,b,C}(L^4\eta^{-5})$ primes. For **every** product $q$ of at most $L$ distinct remaining primes, all but at most $\eta |H|$ heights satisfy
$$
 c_h<\eta t\quad\text{or}\quad c_h(q)\ge (1/k-2\eta)t.
$$

**Proof.** On heights with $c_h\ge\eta t$ fix a maximal disjoint family of supports. Its union covers, hence it has at least $\eta t/k$ members. Pick one member uniformly and one of its sites uniformly. This law $\mu_h$ has atoms at most $k/(\eta t)$ and assigns every cover probability at least $1/k$. On other heights take $\mu_h$ uniform on $A$. Write $\nu$ for the uniform law on $A$. For any law $\lambda$ write $e_q(\lambda)$ for the total variation of its reduction modulo $q$ from uniform.

For each law $\lambda$ separately call a product bad if $e_q(\lambda)>\eta$. For $u$ pairwise coprime bad products with product $Q\le m$ (source length), (88) with constant label gives
$$
 2u\eta^2\le \log(k/\eta)+O_k(\sqrt{\log(2Q)})
 \le \log(k/\eta)+O_{k,C}(1+L\sqrt u).
$$
Thus $u=O_{k,b,C}(L^2\eta^{-4})$. The first integer beyond this bound would still have $\log Q=O_{k,b,C}(L^4\eta^{-4})=o(\log m)$, justifying the size restriction. Let $R_\lambda$ collect all prime factors of a maximal pairwise coprime collection of bad products. It has size $O_{k,b,C}(L^3\eta^{-4})$ and meets every bad product.

Remove $R_\nu$ and every prime occurring in more than $\eta |H|/L$ of the sets $R_{\mu_h}$, counting heights with multiplicity. Double counting gives $O_{k,b,C}(L^4\eta^{-5})$ removed primes. Each surviving product meets $R_{\mu_h}$ for at most $\eta |H|$ heights by the union bound. Elsewhere both errors are at most $\eta$. A residue cover there has $\nu$-mass at least its $\mu_h$-mass minus $2\eta$, proving the claim.

**Consequence for (259).** For example take $b=2$, $s\asymp t/L$ and write $J$ for any set of heights with $c_h\ge t/L^2$. On any one surviving product the restricted total cost is at least
$$
 |P|+s\max(0,|J|-|H|/L^2).
$$
Thus a restricted witness below $\theta s|H|$ needs more than $(1-\theta-L^{-2})|H|+|P|/s$ heights with small residual cover. This applies to a common modulus with separately chosen classes. The primes removed can depend on $P$, and exceptional heights can depend on $q$. The argument gives no lower bound of this size for unrestricted covers or for a modulus chosen separately at each height. In particular it does not prove (259).

### Prescribed divisible lengths preserve the full halving gap

Fix $k\ge3$, write $r=r_k$, and put
$$
 D(N)=\frac{2r(\lceil N/2\rceil)}{r(N)}-1,\qquad L_N=\log\log N.
$$
For large $j$ put $X=2^j$, $B=\lceil(\log j)\exp((\log\log j)^{2/3})\rceil$.
Choose any integer $1\le d_j\le X/B$ in advance. Let $s=d_j\lfloor X/(Bd_j)\rfloor$ and take $S_j$ to be all multiples of $s$ in $[X-2s,2X]$. Thus $X/(2B)\le s\le X/B$ and there are $O(B)$ lengths. No evaluation of $r$ enters this list. Then
$$
 \limsup_{N\to\infty} L_N D(N)
 =\limsup_{j\to\infty}\max_{m\in S_j} L_{2m}D(2m).
$$

**Proof.** For $n=\lceil N/2\rceil\in[X,2X)$ use $m=s(\lfloor n/s\rfloor-1)$. Thus $s\le n-m<2s$ and $2m\le N$. Set $q=\lfloor X/(4s)\rfloor\asymp B$. The product of free maxima of lengths $q,2s$, with high digit multiplied by $4s$, fits in $[0,X)$. In each consecutive triple of a progression the low second difference has absolute value below $4s$, hence vanishes, and the high second difference vanishes too. Both coordinates must be constant. Therefore $r(X)\ge r(q)r(2s)$. By subadditivity and the digit bound used below,
$$
 0\le r(n)-r(m)\le r(2s)\le r(X)/r(q),\qquad
 \frac{L_N}{r(q)}\le O_k(1)\exp\big(- (\log\log j)^{2/3}+O_k(\sqrt{\log\log j})\big)=o(1).
$$
Also $r(2m)\le r(N)$. Consequently $D(2m)\ge D(N)-2/r(q)$. Since $0\le D\le1$ and $L_{2m}-L_N=o(1)$ uniformly, this proves the forward inequality. The reverse follows by restriction.

**Arithmetic specialization.** For example, take $d_j=\lfloor j/(2\log j)\rfloor!$. Its logarithm is at most $j/2$, so it fits for large $j$. Every source length tested splits into equal residue classes for every modulus up to $\lfloor j/(2\log j)\rfloor$. This equalizes ambient capacities only. Occupied counts may differ. At the original parent the same transfer gives $r(m)-r(N)/2\ge r(n)-r(N)/2-o(r(n)/L_N)$ with at least $s$ spare source positions.

This is an equivalence for the uniform joining rate. It supplies neither that rate nor an asymptotic formula. The shortest-source condition below is a separate choice and cannot be assumed simultaneously.

### Halving at prescribed source sizes with both endpoints forced

The two-piece test can use a shortest source, even though the strict score-rise argument below gives a growing subdivision. Put $a(t)=\min\{m:r_k(m)\ge t\}$. The digit lower bound ensures existence and unit increments give $r_k(a(t))=t$. Every maximum in this interval contains both endpoints, since otherwise translating if needed places it in a shorter interval.

Suppose $n=\lceil N/2\rceil$, $g=r_k(n)$ and $2g-r_k(N)\ge2\delta g$ at the B1 scale $\delta\asymp1/L$, $L=\log\log N$. At $m=a(g)$ already $2g-r_k(2m)\ge2\delta g-1$. We give a version with a prescribed sparse set of sizes and room for shifts without clipping.

For each large integer $j$ take $b_j=\lceil\log j\log\log j\rceil$ and prescribe
$$
 \mathcal T_j=\{2^j+\lfloor i2^j/b_j\rfloor:0\le i\le b_j\}.
$$
There is $t$ in this union with $g-t\asymp g/(L\log L)$: take the mesh point immediately before the largest point at most $g$, using the preceding block if needed. Indeed $g=N^{1-o(1)}$ and $\log\lfloor\log_2 g\rfloor=L+O(1)$. For $m=a(t)$,
$$
 n/4<m<n,\qquad n-m\ge n/L^{1+o(1)},\qquad
 2t-r_k(2m)\ge 2(\delta g-(g-t)).
$$
The first lower bound follows from $2r_k(\lfloor n/4\rfloor)\le g$ by two separated copies. The last follows from $2m\le N$.

**Room for translations.** Write $w=n-m$. Subadditivity gives $r_k(w)\ge g-t$. If $w<n/4$, use $q=\lfloor n/(2w)\rfloor$ and the product $2w A+B$ of maxima of lengths $q,w$. The low second differences have magnitude less than $2w$, forcing both coordinates affine separately. Hence
$$
 r_k(q)\le g/r_k(w)\ll L\log L.
$$
By the digit sphere bound $r_k(q)\ge q\exp(-O_k(\sqrt{\log(2q)}))$, so $q\le L^{1+o(1)}$. This proves the room estimate, which is immediate for $w\ge n/4$.

**At the original parent.** For every maximum $A\subset[0,m)$ and every positive odd $h\le2w-1$, both $2A$ and $2A+h$ fit in $[0,N)$. Removing $u$ sources from both copies to destroy every mixed progression forces
$$
 u\ge t-r_k(N)/2\ge\delta g-(g-t)=(1-o(1))\delta g.
$$
For triples this preserves (258) at the original demand $s=\lceil\delta g/48\rceil$ on any such list after preliminary deletions of at most $\delta g/4$ sources per height. Indeed the residual cover costs at least $(3/4-o(1))\delta g$ and (256) applies with the actual residual pair activity. The new source is a genuine maximum at $m$, not necessarily at $n$. No B1 score hypothesis at $2m$ is needed.

**Sufficient test independent of the selected parent.** Fix the mesh above before seeing any failure sequence. For every fixed $k$ it suffices to prove
$$
 2t-r_k(2a(t))=o(t/\log\log t)
 \quad(t\to\infty,\ t\in\bigcup_j\mathcal T_j).
$$
Equivalently for this test one can seek free sets of size $2t-o(t/\log\log t)$ in the specified doubled interval. A cheap two-row construction there would suffice. A1 failure would violate the estimate by the transfer above. The mesh has $O(\log j\log\log j)$ sizes per dyadic rank block. The inverse lengths encode extremal information, so this is a reduction for proving A1, not an independent asymptotic formula. The joining estimate on the mesh remains open.

### A subdivision gap at a strict rise

Assume $C_{H(M)}(M)\ge a r_k(M)$ for fixed $a>1$ along unbounded $M$. As below freeze $v=H(M)$, write $F(n)=C_v(n)$, $r(n)=r_k(n)$, $Q(n)=F(n)/r(n)$ and $L=\log\log M$. Set
$$
 q=2^{\lceil\log_2 L\rceil},\qquad
 \mathcal D=\{q\}\cup\{q+2^i:0\le i\le\log_2 q\}.
$$
For all sufficiently large such $M$, there are an integer $n$ with $\log(M/n)=O_k(L^3)$ and $d\in\mathcal D$ such that
$$
 Q(n)\ge\sqrt a,\qquad Q(n)>Q(n-1),\qquad
 \log\frac{d\,r(\lceil n/d\rceil)}{r(n)}
 \ge c_{k,a}\frac{\log d}{L}
$$
for a constant $c_{k,a}>0$. Thus at the **same** length $r(n)=r(n-1)$ and every frozen winner contains both endpoints. The original price gives a ratio at least $\sqrt a-o(1)$, and rounding changes the log density comparison by at most $d/n$. This gets the order of B1's slope for one growing subdivision at a rise. It does not give a halving gap there.

**Proof.** Take $D=4k+4$ and the window $[m,x]$ of the next section. In particular $m=\lceil xe^{-DL}\rceil$, $Q(x)\ge a$, and $Q\le e^{1/L}Q(x)$ throughout. Suppose the assertion fails. Passing to a subsequence, all the displayed gaps over $d\in\mathcal D$ and rises in the window with $Q\ge\sqrt a$ are at most $\epsilon=o(\log q/L)$, with an empty maximum taken as zero.

Begin by moving left from $x$ to the first rise $x_0$, stopping at $m$ if needed. The log ratio increases by at most $1/L$. On any such move from $y$ to $t$ through non-rises with $Q\ge\sqrt a$, we have
$$
 \log(r(y)/r(t))\le \frac{2}{1-1/\sqrt a}\log(Q(t)/Q(y)).
$$
Indeed a rank increment to $j$ permits score increment at most one, giving a log ratio loss at least $(1-1/\sqrt a)/j$. Sum and use $\log(j/(j-1))\le2/j$. Thus $r(x)/r(x_0)=1+o(1)$ and $\log(x/x_0)=O_k(1)$. For the latter, two free copies of length $x_0$ at offsets zero and $2x_0$ fit if $x\ge 4x_0$ and give rank at least $2r(x_0)$. The low digits have second differences of magnitude below $2x_0$, so no mixed progression is possible. In particular $x_0>m$ is a rise. We restart the density comparison at $x_0$ because the initial move has no preceding subdivision.

From a rise $n>2qm$ move to $y=\lceil n/q\rceil$, then left through non-rises to $t$, the next rise or $m$. Repeat with $n=t$ until $n\le2qm$. There are $O_k(L/\log q)$ subdivisions by iterated rounded division. Each costs at most $\epsilon$ in log ratio because $F(n)\le qF(y)$. Hence throughout the procedure $Q\ge a e^{-o(1)}>\sqrt a$. As the window caps the total net increase, all leftward moves together gain $o(1)$ in log ratio. In particular the sum of their log-rank drops $R=\log(r(y)/r(t))$ is $o(1)$.

**Controlling the lengths of the moves.** For a move after subdivision of $n$, every $d\in\mathcal D$ with $d\le n/t$ satisfies
$$
 r(t)\le r(\lceil n/d\rceil)\le e^\epsilon r(n)/d
 \le e^\epsilon q r(y)/d .
$$
Thus $\log(d/q)\le R+\epsilon$. In particular $n/t<2q$ eventually, since otherwise the last grid point would imply $\log 2\le R+\epsilon$. If $n/t<q+1$, rounding gives $\log(y/t)\le1/q+q/n$. Otherwise take the largest admissible offset $2^i$. The next offset doubles, so
$$
 \log(y/t)\le q/n+\log(1+2^{i+1}/q)
 \le q/n+2(R+\epsilon).
$$
Summing either bound gives $o(1)$ since $L/(q\log q)=o(1)$. Two nearby subdivision counts alone would not justify the second bound for a long move.

**Contradiction.** Each subdivision increases log density by at most $\epsilon$, and each subsequent leftward move by at most its log length. Consequently the final $z\in[m,2qm]$ satisfies $\log(\rho_k(z)/\rho_k(x_0))\le o(1)$. But the prime-power comparison with $P=2\lceil v\log M\rceil$ gives
$$
 F(x_0)\le(x_0/z+P)r(z),\qquad Pz/x_0=o(1),
$$
because $\log P=(4k-3)L+O_k(1)$ and $x/x_0<4$. The same log-density gain is at least $\log a-o(1)$. This proves the assertion. The endpoint and price claims follow by the increment and price comparisons below.

**Remaining target.** It would suffice to prove a joining loss $o((\log d)/L)$ in relative terms uniformly on this list at high-ratio rises. The list has only $O(\log L)$ choices, but its members grow and the two-row obstruction (259) does not automatically apply.

### A halving gap at an endpoint or a simultaneous flat interval

Suppose $C_{H(M)}(M)\ge a r_k(M)$ for fixed $a>1$ along unbounded $M$. Freeze $v=H(M)$, put $L=\log\log M$ and write $F(n)=C_v(n)$, $r(n)=r_k(n)$, $Q(n)=F(n)/r(n)$. A rise means $Q(t)>Q(t-1)$. After passing to a subsequence, one of the following holds at lengths with $\log(M/n)=O_{k,a}(L^3)$.

* There are rises $t$ with $Q(t)\ge\sqrt a$ and $\log(2r(\lceil t/2\rceil)/r(t))\ge c/L$ for some fixed $c>0$. In this case every frozen winner uses both endpoints, $r(t)=r(t-1)$, and the halving gap has B1's order.
* For a fixed $b>0$ there are integer intervals $[u,n]$ with $\log(n/u)=b/L+o(1/L)$ throughout which $Q\ge\sqrt a$ and $Q$ is nonincreasing. They obey
$$
 0\le F(n)-F(u)\le r(n)-r(u)=o(r(n)/L).
$$
Every score increase there occurs at a rank increase. In particular one free maximum and one frozen score winner at $u$ can each be placed at **every** shift from zero through $n-u$ in the larger interval with loss $o(r(n)/L)$ from their respective optima. These placements are alternatives and need not be disjoint.

**A starting point with little room for ratio growth.** Fix $D=4k+4$. Starting at $M$, move from $y$ to an integer $l\in[y e^{-DL},y)$ whenever $Q(l)>e^{1/L}Q(y)$. For any winner $Y$ at price $v$, independent retention with probability $v^{-1/(k-1)}$ followed by one deletion per surviving progression gives $r\ge v^{-1/(k-1)}F$ at that length. Hence at most $L\log v/(k-1)=O_k(L^2)$ moves are possible. At termination $x$ satisfies
$$
 Q(x)\ge a,\qquad Q(l)\le e^{1/L}Q(x)\quad (m\le l\le x),
 \qquad m=\lceil xe^{-DL}\rceil .
$$
In particular $\log(M/m)=O_k(L^3)$, and $m$ tends to infinity. All ratios in this window transfer to the original price with relative error $O_k(L^3/\log M)$ by testing the frozen winner and using its penalty bound $F/(k-1)$. Exact rises refer only to the frozen price.

**Descending through the window.** If the first alternative does not occur, the maximum of $\log(2r(\lceil t/2\rceil)/r(t))$ over rises $m\le t\le x$ with $Q(t)\ge\sqrt a$ is $o(1/L)$, taking an empty maximum as zero. Start at $x$. At the current $y$, go left to the largest such rise in $(m,y]$, or to $m$ if none exists. Equivalently stop at the first rise encountered going left, since $Q$ cannot decrease while moving left across non-rises. Call this move a slide. If its endpoint $t$ exceeds $2m$, next move to $\lceil t/2\rceil$ and repeat. Otherwise finish at $t$. There are at most $DL/\log 2+O(1)$ halvings by repeated rounded division. Each loses $o(1/L)$ in log ratio at most, since $F(t)\le2F(\lceil t/2\rceil)$. Thus $Q\ge a e^{-o(1)}>\sqrt a$ throughout the visited slides, justifying the rule inductively.

By the starting bound, all slide gains in $\log Q$ sum to $o(1)$. For any slide $[t,y]$, a positive increment of $F$ requires a rank increment, since otherwise the ratio rises. Each increment of $F$ is at most one. More precisely when $r$ goes from $j-1$ to $j$ across a non-rise, $Q$ falls by at least $(Q_{\rm old}-1)/j$. Thus the log loss is at least $(1-1/\sqrt a)/j$, at least $(1-1/\sqrt a)/2$ times $\log(j/(j-1))$ for $j\ge2$. Consequently
$$
 \sum_{\rm slides}\log(r(y)/r(t))=o(1).
$$

**Why the slides must cover appreciable length.** At the finishing point $z\in[m,2m]$, the finite prime-power comparison below with $P=2\lceil v\log M\rceil$ gives
$$
 F(x)\le(x/z+P)r(z),\qquad Pz/x=o(1).
$$
Indeed its weight is at least $P\log2-\log(P+1)\ge v\log x$ eventually, and $\log P=(4k-3)L+O_k(1)$. Hence the log-density gain from $x$ to $z$ is at least $\log a-o(1)$. Each halving contributes at most its log halving gap by rounding. Each slide contributes at most $\log(y/t)$. It follows that the slide lengths $\log(y/t)$ sum to at least $\log a-o(1)$.

Choose $b>0$ small enough that $(D/\log2+2)b<(\log a)/4$. Within the slides take consecutive pieces of log length $b/L$, dropping at most one shorter tail per slide. Use real log coordinates and round all endpoints down to integers, with exact integer slide endpoints retained. Each length changes by $O(1/m)$. There are $\Omega_{k,a}(L)$ whole pieces and their total log-rank drop is $o(1)$. One has drop $o(1/L)$. This proves the second alternative.

**Scope.** A1 failure therefore requires either the endpoint condition with the stronger halving rate or an interval with many near-optimal placements at that same precision. The proof gives no exclusion of the second case and does not transfer the simultaneous B1 bounds for other subdivisions to a rise.

### A strict record for the score ratio inside an exceptional region

Assume A1 fails with $C_{H(M)}(M)\ge a r_k(M)$, $a>1$ fixed, on unbounded $M$. Freeze $v=H(M)$, set $L=\log\log M$ and write $F(n)=C_v(n)$, $r(n)=r_k(n)$, $Q(n)=F(n)/r(n)$. For any fixed $b>0$ there is a constant $c>0$ depending only on $k,a,b$ and an integer $N$ with $\log(M/N)=O_{k,a,b}(L^2)$ such that
$$
 Q(N)\ge a^{3/4},\qquad
 Q(t)\le Q(N)(t/N)^\sigma
 \quad(Ne^{-bL}\le t<N),\qquad \sigma=c/L^2 .
$$
The comparison includes **every integer** in this range. The original-price excess at $N$ is at least $a^{3/4}-o(1)$ in ratio, though the strict comparisons use the frozen price.

**Finding an earlier interval of low ratios.** Put $j_*=\lfloor\log_2 M\rfloor$. Set $s=\lceil(4k+3)\log_2 j_*\rceil$, and use the two-score proof below at price $2^s\ge v$. On indices between $j_*/2$ and $j_*-1$ its finite comparison and summation work unchanged with $j_*$ as size parameter. In particular $h=O_k(L)$ and
$$
 \log Q(t)\le\log(d_{j-2h}/d_{j+h})+O(j_*^{-2})
 \quad(2^j\le t<2^{j+1}).
$$

Choose $w=\lceil bL/\log 2\rceil+2$. Split the last $\lceil A L^2\rceil$ indices before $j_*$ into disjoint consecutive groups of $w+3h$ indices, ignoring a possible incomplete group. The total log-density drop over the whole range is $O(\sqrt A L)$ by (152). There are $\gg_{k,b} A L$ groups for sufficiently large $M$. Choose the fixed $A$ sufficiently large so some group has drop at most $(\log a)/3$. Removing $2h$ indices at its left and $h$ at its right leaves $w$ consecutive blocks with $Q(t)\le a^{1/2}$ throughout. Call their first left endpoint $T$.

Maximize $Q(n)n^{-\sigma}$ over $T\le n\le M$. Since $\log(M/T)\le 2 A L^2$ eventually, choose $2Ac<(\log a)/4$. Comparison with $M$ gives $Q(N)\ge a^{3/4}$. Thus $N\ge 2^w T$, proving the asserted range and the power comparison. Finally $v/H(N)=1+O_{k,a,b}(L^2/\log M)$ and a frozen winner has penalty at most $F(N)/(k-1)$ by deletion. Testing it at $H(N)$ gives the original-price assertion.

**Endpoint obstruction.** At this same $N$ one has
$$
 r(N)=r(N-1),\qquad F(N)>F(N-1).
$$
Indeed both increments are between zero and one and the rank increment is integral. If it were one, $F(N-1)\ge F(N)-1>Q(N)(r(N)-1)$, contradicting the strict ratio record. With rank fixed, strict score growth follows. Thus a maximum free set can omit either prescribed endpoint by translating a shorter maximum. In contrast every frozen score winner contains both endpoints, each of induced degree at most $v-1$ by integrality and the same strict score growth.

More generally, for every winner discard $l$ sites of the ambient interval at the left and $N-t-l$ at the right, where $t$ is in the record range and $0\le l\le N-t$. Let $u$ count discarded winner sites and $z$ count progressions destroyed. The retained score is at most $F(t)$, so
$$
 u-z/v\ge Q(N)\left[r(N)-r(t)+r(t)(1-(t/N)^\sigma)\right].
$$
This holds for all cuts of every winner, even cuts with unequal boundary lengths. Also for $2\le q\le e^{bL}$ and $t=\lceil N/q\rceil$, subadditivity gives
$$
 \frac{q r(t)}{r(N)}\ge
 (N/t)^\sigma\,\frac{q F(t)}{F(N)}\ge (N/t)^\sigma .
$$
Here $T$ and $N$ are integers, and all comparisons concern a single frozen score function.

**Multiplicity of records.** In fact at least $(a^{3/4}-a^{2/3})r(T)$ distinct lengths satisfy the same conclusions with $a^{2/3}$ in place of $a^{3/4}$. Follow the running maximum of $Q(n)(T/n)^\sigma$ from $T$ to $M$. Its initial value is at most $a^{1/2}$ and its final value is at least $a^{3/4}$. Every positive jump is at most $1/r(T)$, since the rank is nondecreasing, the weight decreases and $F$ increases by at most one. Count the jumps ending above $a^{2/3}$. Each lies beyond the entire low interval and enjoys the same earlier-length comparison. By the digit lower bound and $\log(M/T)=O(L^2)$ their number is at least $M^{1-o(1)}$. They need not be consecutive.

**Scope.** The subdivision exponent is of order $1/L^2$, weaker than the $1/L$ in B1. The endpoint constraints have not been proved at the B1-selected length. A sufficient alternative to B1 would be to exclude simultaneous strict records with the displayed cut inequalities at this weaker slope.

### Two score values certify a whole interval of lengths

This addresses the extension test below on full intervals. Fix $k\ge3$, a large integer $J$ and an integer $s$ with $(4k+2)\log_2 J\le s\le J/10$. Set
$$
 v=2^s,\quad P=2^{s+\lceil3\log_2 J\rceil},\quad
 h=\log_2 P+\lceil2\log_2 J\rceil+1,\quad
 z_i=C_v(2^i)/2^i .
$$
Keep the **same** price $v$ throughout this window. For $J\le j<2J$ compute
$$
 U_j=(1+2^{-h})z_{j-h},\qquad
 L_j=z_{j+h}/(1+2^{1-h}P),\qquad
 E_j=\log(U_j/L_j).
$$
These numbers require no input ranks. No efficient evaluation of the two score optima is asserted. Every $2^j\le N<2^{j+1}$ satisfies
$$
 L_j\le r_k(N)/N\le C_v(N)/N\le U_j .
$$
In particular any $Y\subseteq[N]$ of size at least $(1+\gamma)r_k(N)$ satisfies the finite bound
$$
 e_k(Y)\ge v\,r_k(N)\big(1+\gamma-e^{E_j}\big)_+.
$$
The same certificate bounds $C_{H(N)}(N)/r_k(N)$ by $e^{E_j}$ since $v\ge H(N)$ eventually.

**Finite comparison.** For lengths $b\le 2^{3J}$ and any positive integer $a$,
$$
 C_v(b)\le (b/a+P)r_k(a).
$$
Use the prime powers $p^t\le P$ with weights $\log p$ from “Elementary selection with a variable slope”. Their total weight is at least $P\log2-\log(P+1)\ge v\log b$. For stride $p^t$, partition each residue row into blocks of $a$ sites and a possible tail. There are at most $b/a+p^t$ blocks. Delete one point per internal progression. Its step must be divisible by the stride, so any one progression is charged total weight at most the logarithm of its step, at most $\log b$. Averaging proves the comparison. Taking $b=2^{j+h}$ and $a=N$ gives the lower endpoint. For the upper endpoint simply split $[N]$ into intervals of length $2^{j-h}$ and a possible tail, dropping cross-interval penalties. The extension estimate follows by testing $Y$ at price $v$.

**How many blocks fail the certificate?** Uniformly for $J\le j_0<j_0+M\le2J$,
$$
 \sum_{j=j_0}^{j_0+M-1} E_j
 \ll_k h\sqrt{M+3h}+M/J^2 .
$$
Indeed $z_i$ is nonincreasing by halving at fixed price. The preceding finite comparison gives $z_i\le(1+P2^{-h})d_{i-h}$ for $i\ge h$ in range, where $d_i=r_k(2^i)/2^i$, and $z_i\ge d_i$. Therefore $E_j\le\log(d_{j-2h}/d_{j+h})+O(J^{-2})$. Each nonnegative consecutive log drop occurs at most $3h$ times. The digit product estimate (152) bounds their entire sum by $O_k(\sqrt{M+3h})$.

**A simultaneous conclusion.** Take $s=\lfloor J^{1/4}\rfloor$ for sufficiently large $J$. Mark exactly the blocks with $E_j>J^{-1/8}$. There are $O_k(J^{7/8})$ marked blocks. On all remaining lengths, for any fixed $\gamma>0$ eventually, every extension of any maximum by at least $\gamma r_k(N)$ sites creates at least
$$
 (\gamma/2)\,2^{\lfloor J^{1/4}\rfloor} r_k(N)
$$
progressions. This exceeds every fixed polylogarithmic multiple of the rank. At the same lengths $J(p_*)=o(1)$ in the notation of the site sampling test below. Indeed take $G=H^{1/(k-1)}J$ there. Then $p_*G=J$, $G$ is polylogarithmic, and $G^{k-1}\le v$ eventually. Hence $M_{[N]}(p_*)/p_*\le(1+o(1))C_v(N)\le(1+o(1))r_k(N)$.

**Remaining gap.** This certifies full intervals including the critical sampling scale, but only on the unmarked blocks. A marked block need not have an actual rank discrepancy. The two scores may straddle a large drop in density. An unbounded sequence of actual exceptions could still lie entirely within the marked blocks.

### The critical sampling obstruction

Write $p_*=H^{-1/(k-1)}$, $H=H(N)$ as in A1. For a source $V\subseteq[N]$ use $M_V(p)$ for the expected free rank after independent site sampling, with every progression induced on $V$ included. Let $r_V$ be its free rank. On the arithmetic sources constructed in “A gap at the original counting scale” one has simultaneously
$$
 |V|=N^{1-o(1)},\qquad C_H(V)=r_V,\qquad
 \liminf_{N\to\infty}\frac{M_V(t p_*)}{t p_* r_V}
 \ge 1+\frac{\exp(-2t^{k-1})}{k-1}
 \quad\text{for every fixed }t>0.
$$
Yet $M_V(p)/(p r_V)\to1$ whenever $p/p_*\to\infty$. Thus even knowing the entire comparison above the critical scale and exact equality at price $H$ does not yield the desired endpoint bound for general induced sources.

**Lower bound.** In the digit construction let $A$ contain $k-1$ roles and $U$ the remaining one. Each progression meets $U$ exactly once, each site belongs to $\Delta$ progressions with $H\le\Delta<2H$, and $|U|=r_V/(k-1)$. Keep all sampled sites of $A$. A sampled $y\in U$ may be added if none of its $\Delta$ incident progressions has all other sites sampled. These avoidance events are decreasing on the independent bits of $A$, so their joint probability is at least $(1-p^{k-1})^\Delta$ by the elementary positive correlation argument in the digit section. All such insertions are simultaneous. Therefore
$$
 M_V(p)\ge p r_V+p|U|(1-p^{k-1})^\Delta .
$$
At $p=t p_*$ the last probability is at least $(1-t^{k-1}/H)^{2H}$ eventually. The excess also holds with probability tending to one up to an $o(1)$ relative error by the variance bound below.

[Proof of the upper bound above the critical scale](ERDOS_142.md#the-critical-sampling-obstruction)

**A necessary full-interval test allowing interacting insertions.** Let $A$ be any maximum free subset of $[N]$, $r=|A|$, and let $U$ be disjoint from $A$ with $|U|\ge\gamma r$, $\gamma>0$ fixed. Suppose at most $C H r$ progressions lie in $A\cup U$ for fixed $C>0$. No restriction on the number of sites of $U$ on one progression is needed. At least half of $U$ have degree at most $2kCH/\gamma$ there by the degree sum. Order all sampled sites of $A$ first, then all sampled sites of $U$ in any fixed order. Keep a sampled site if no progression ending there has all earlier members sampled. This rule produces a free set because the last member of any fully sampled progression is rejected. All sampled sites of $A$ survive. By the same decreasing-event bound,
$$
 \liminf_{N\to\infty}\frac{M_{[N]}(t p_*)}{t p_* r}
 \ge 1+\frac{\gamma}{2}\exp(-2kCt^{k-1}/\gamma).
$$
In particular a proof of $J(p_*)=o(1)$ must establish that for every fixed $\gamma>0$ adjoining $\lceil\gamma r\rceil$ sites to **any** maximum creates $\omega(Hr)$ progressions uniformly whenever such extensions exist. A1 alone gives only the lower bound $(\gamma-o(1))Hr$ by testing the enlarged set. This identifies a stronger supersaturation requirement introduced by the endpoint strategy. It does not settle whether the requirement holds on intervals.

### A test using only free sets in random subsets of the interval

This separates the bounded-price alternative below from the growing-price alternative. Here we sample **sites**. Keep each integer of $[N]$ independently with probability $p$, obtaining $S_p$. Write $R(S)$ for the largest size of a free subset of $S$, and $K(S)$ for the intersection of all such maximum subsets. Put
$$
 M(p)=\mathbb E R(S_p),\quad
 \phi(p)=\frac{\mathbb E[R(S_p)-|K(S_p)|]}{M(p)},\qquad
 J(p)=\int_p^1\phi(u)\,\frac{du}{u}.
$$
The numerator counts, in expectation, how many sites of any one maximum can each be omitted in another maximum. They need not be simultaneously omissible.

**Exact identity and comparison.** With $r=r_k(N)$,
$$
 J(p)=\log\frac{M(p)}{pr},\qquad
 C_{p^{1-k}}\ \le\ \frac{M(p)}p\ \le\ (1+o(1))C_{G^{k-1}}
 \quad\text{if }pG\to\infty
$$
for $0<p\le1$ and $G$ at most a fixed power of $\log N$. The identity and lower bound hold with no scale restriction.

Indeed, removing a present site decreases rank by one exactly when that site belongs to $K$. Differentiate the finite product expectation one coordinate at a time, then multiply by $p$ to get $pM'(p)=\mathbb E|K(S_p)|$. Integrate the logarithmic derivative of $M(p)/p$ using $M(1)=r$. For a fixed $Y$, intersect with $S_p$ and delete one site per remaining progression. This gives $M(p)\ge p|Y|-p^k e(Y)$, proving the lower comparison.

For the upper comparison put $z=(pG)^{-1/2}$ and $w=1/(pz)$. The free subsets of a maximum in $S_p$ contribute $(1+z)^{R(S_p)}$ to its weighted free-set sum. If $a_j$ counts free $j$-sets in the original interval, Jensen gives
$$
 M(p)\log(1+z)\le \log\mathbb E(1+z)^{R(S_p)}
 \le\log\sum_j a_j(pz)^j
 \le(1+o(1))pz\,C_{G^{k-1}}.
$$
The last step is the weighted record bound in “Small-set counts and the penalized optimum”, since $w\to\infty$ and $G/w=\sqrt{pG}\to\infty$. Divide by $\log(1+z)\sim z$.

**Exact bounded-price criterion.** The following are equivalent along any sequence of lengths.

* $C_v/r\to1$ for every fixed $v>1$.
* $J(p)\to0$ for every fixed $0<p<1$.
* $R(S_p)/(pr)\to1$ in probability for every fixed $0<p<1$.

For the first implication choose $G\to\infty$ sufficiently slowly by diagonalization over positive integers, capped at $\log N$, so $C_{G^{k-1}}/r\to1$. The reverse follows using $p=v^{-1/(k-1)}$. For the probability statement, the product variance bound gives
$$
 \operatorname{Var}R(S_p)
 \le (1-p)\mathbb E|K(S_p)|\le M(p).
$$
Indeed expose site bits successively and apply conditional Jensen to each martingale difference. The sum of their second moments is bounded by the sum of the expected variances in individual bits with all other bits fixed. Each such variance is $p(1-p)$ times the indicator that adding that bit raises the rank. Thus $R/M\to1$ in probability whenever $pr\to\infty$, proving both directions. In particular a persistent excess at a fixed price forces a proportional rank gain with high probability at a fixed sampling probability.

**Where A1 still needs work.** Put $p_*=H^{-1/(k-1)}$. If A1 fails by a factor $a>1$ but every fixed-price comparison holds, then
$$
 \int_{p_*}^{b_N}\phi(u)\,\frac{du}{u}\ge\log a-o(1)
$$
for some $b_N\to0$ with $b_N/p_*\to\infty$. Choose $b_N$ by the same diagonal procedure so $J(b_N)=o(1)$, taking the maximum with $\sqrt{p_*}$ if necessary. The lower comparison gives $J(p_*)\ge\log a$. In contrast A1 implies $J(p_N)\to0$ whenever $p_N/p_*\to\infty$ by taking $G=1/p_*$. This last conclusion does not reach $p_*$. A sufficient target is $J(p_*)=o(1)$, but no necessity at that exact endpoint is claimed. A failure of the bounded-price criterion alone would already disprove A1, without deciding the original asymptotic question.

### What failure forces at a single price

Fix $k\ge3$. Suppose $C_H\ge a r$ along unbounded lengths, where $a>1$ and $r=r_k(N)$. Pass to a subsequence. At least one of the following holds.

1. Some fixed $v_0>1$ has $C_{v_0}\ge(1+\epsilon)r$ for fixed $\epsilon>0$. Its winner has at least $(1+\epsilon)r$ sites and maximum progression degree at most $v_0$. Conversely a set of this size and bounded maximum degree implies fixed-price failure, by testing at a sufficiently large constant price.
2. For any fixed $0<\theta<1$ there are prices $v\to\infty$ with $v\le e^B H$ for fixed $B$, and $C_v\ge(1+\epsilon)r$. Write $m=|Y|$ for a winner at $v$ and $P=e(Y)/v$. Define
$$
 W(v)=(1+\log v)(1+\log(1+\log v))^2 .
$$
Then $P\gg m/W(v)$. In **every** winner, discard all sites of original degree at least $\theta v$. One may also discard any further $\lfloor P\rfloor$ sites. Even after excluding any $\lfloor v/W(v)^2\rfloor$ positive step sizes, there is a subset of $\gg P$ surviving sites each lying in $\gg v/W(v)$ surviving progressions inside the subset. The constants may depend on $k,a,\theta$.

**Selecting the price.** Assume case 1 does not occur, so for every fixed $b$, $C_{\exp b}/r\to1$. Use the deterministic high-degree deletion result below with $c=k/\theta+1$. For each $x=\log v$ choose the winner and the deletion of at most $cP$ sites minimizing the remaining penalty $T(x)$. Finite tie rules give measurable choices. Write $C(x)=C_{\exp x}$. Except at finitely many crossings $P=C'(x)$ for every winner. The result below gives
$$
 \int_0^{L+B} T(x)\,dx\ge\gamma C_H,\qquad L=\log H .
$$
By (54), $C(L+B)\le A C_H$ for a fixed $A$. Since $T\le P$, the region $C(x)\le(1+\epsilon)r$ contributes at most $\epsilon r$. The region $T<\eta P$ contributes at most $\eta A C_H$. The region $T<\eta C_H/W(e^x)$ contributes at most $\eta C_H$ because the reciprocal weight integrates to one on $[0,\infty)$. Choose positive $\epsilon,\eta$ so these bounds sum to less than $\gamma C_H$. Choose a point outside their union and outside the crossing set. Its price tends to infinity by the exclusion of case 1. All winners there have the same $P,m$, with $m\le k C(x)/(k-1)$ by the degree bound.

The prescribed deletions fit the budget by the degree sum $k vP$. At least $\eta vP$ progressions survive. A single step has at most $m$ starts, so all forbidden steps cost at most $mv/W(v)^2=o(vP)$. Now repeatedly remove sites of remaining degree below $\eta vP/(4m)$. This costs at most $\eta vP/4$ edges. At least $\eta vP/2$ remain eventually. The degree cap $\theta v$ gives $\gg P$ remaining sites and the minimum degree is $\gg v/W(v)$, as claimed.

**Arithmetic consequence.** In case 2 write $d$ for the resulting minimum degree. From **any** site in this subset one can grow any prescribed abstract tree of $k$-sets built by attaching one edge at a time at one existing vertex, adding $k-1$ fresh vertices. Up to $c_k\sqrt d$ edges can be grown so that the only ordinary $k$-progressions on the chosen vertices are precisely the tree edges, with distinct steps. The attaching vertex's position within the ordered progression is not prescribed.

Indeed with $s$ sites already used, at a specified attachment $z$ there are at least $d$ incident choices. At most $\binom k2 s$ also meet another old site. Any extra progression using two old sites and a new one fixes that new coordinate from two old coordinates and their slots and the new slot, giving $O_k(s^2)$ forbidden choices since $z$ and a new coordinate determine at most $\binom k2$ edges. An extra progression with just one old site $y$ must use at least two new coordinates $z+i h,z+j h$, with nonzero distinct bounded offsets and proposed step $h$. Fixing their slots and the slot of $y$ gives $y=z+\lambda h$ with fixed rational $\lambda$. If $y\ne z$ there is at most one $h$ per pattern. If $y=z$ the progression uses all $k$ sites of the new edge. There are only $k-1$ fresh sites. Avoiding used steps costs at most $ks$ further choices. Thus $O_k(s^2)<d$ suffices.

For a fixed positive integer $R$, the first $\lfloor\log d/(2\log(2R+1))\rfloor$ steps can also be required to satisfy no nonzero integer relation with coefficients of magnitude at most $R$. At stage $j$ at most $2R(2R+1)^j$ new step values are forbidden by relations using the new step, each costing at most $k$ incident choices. Their total cost at any such stage is $O_{k,R}(\sqrt d)$. This works also for a star centered at the original site. It quantifies the diversity of steps even after the arbitrary step exclusions.

**Limitation.** This is a necessary alternative. The tree argument uses minimum degree and the arithmetic of progressions, and gives no contradiction to optimality by itself. The bounded-price case does not supply growing trees by this argument.

### A positive penalty survives high-degree deletions

Fix $k$ and a constant $c>1$. Let $x=\log(1/p)$, $L=\log H$, $\ell=\log L$ and $C(x)=C_{\exp x}$, extended by $r=r_k(N)$ for $x<0$. Sample as below with any $D/\ell^2\to\infty$. From any sampled winner $Y$ remove **any** set of at most $c\,t_J(Y)$ sites and call the remainder $R$. The choice may depend on the sample. Write $T_R(x)=\mathbb E t_J(R)$. The following bound also holds deterministically, using an exact winner for $C(x)$ and replacing $t_J(Z)$ throughout by $p e(Z)$.

Put $\alpha=1/(2c)$, $b=2c\log 2$, $w(x)=\exp(-\alpha(x-L)_+)$. Then
$$
 2 e^b\int_0^\infty w(x)T_R(x)\,dx
 \ \ge\ C_H-r-o(C_H).
$$
In particular if $C_H\ge a r$ for fixed $a>1$, there are constants $B,\gamma>0$ depending only on $k,c,a$ with
$$
 \int_0^{L+B} T_R(x)\,dx\ge\gamma C_H .
$$
This permits deletion of every site of sampled degree at least $\theta D$ for **any fixed** $0<\theta<1$, by choosing $c=k/\theta$. Even iterative deletion at that residual degree threshold costs at most $c\,t_J(Y)$ sites, since each active copy disappears at most once. In the deterministic version the threshold is $\theta/p$. Thus failure requires a contribution from edges avoiding all originally high-degree sites, even with an arbitrarily small fixed relative cutoff.

[Proof including the effect of adaptive deletions](ERDOS_142.md#a-positive-penalty-survives-high-degree-deletions)

**Limit of the reduction.** A sufficient target is now $o(C_H)$ for the residual integral at a single fixed cutoff and every fixed extension $B$. The proof does not confine this mass to $x\le L$, and the constants deteriorate as $\theta\downarrow0$. It gives no estimate forcing the low-degree contribution to vanish.

### Integrating the entropy of a single winner

Use the sampled model below. Let $H$ be the A1 price, $L=\log H$, $\ell=\log L$, $I=I_{N,D}$ and $B(Y)$ the normalized integral of the active penalty of **one** sampled winner chosen by any fixed tie rule. For all sufficiently large $N,D$,
$$
 0\le I-B(Y)\ll_k \frac{(1+I)\ell}{\sqrt D}.
$$
Consequently A1 is equivalent to $B(Y)\to0$ already for $D/\ell^2\to\infty$. This reduces the previous sufficient copy scale from above $\log H$ to above $(\log\log H)^2$. The improvement is for a winner, with no size assumption on the intersection of all winners.

[Proof in the notebook](ERDOS_142.md#integrating-the-entropy-of-a-single-winner)

The estimate controls the additional cost of ties. It does not bound $B(Y)$ itself. In particular, a chosen winner with a large active penalty on a significant range of prices remains compatible with the entropy estimate.

### Bounding all switching losses by one sampling error

The tie issue in the next section admits a uniform estimate. Put $L=\log H$, and use its sampled list $J$, core $K(J)$, value $f(p)$ and integral $I_{N,D}$. Write $t_J(Y)=e_J(Y)/D$. Choose **any** single sampled winner $Y_J$ by a fixed tie rule, and put
$$
 B(Y)=\int_{1/H}^1\frac{\mathbb E t_J(Y_J)}{f(p)}\,\frac{dp}{p}.
$$
Also define $B(K)$ by substituting $K(J)$ for $Y_J$. For $D\ge16$ and $2/\sqrt D\le\lambda\le1/2$,
$$
 (1-\lambda)I_{N,D}-\frac{K_k L}{\lambda D}
 \le B(K)\le B(Y)\le I_{N,D}.
$$
Here $K_k$ is the exponential-sum constant in the counting lemma. Thus for **any $D/L\to\infty$**, A1 is equivalent to $B(Y)\to0$, and separately to $B(K)\to0$. For example $D=\lceil L\log(2+L)\rceil$ suffices. This concerns vanishing of the integral, without assuming a rate for A1.

**Proof.** Write $U=pA(p)$ for the expected active penalty in the union of all winners' progression families. The absent-copy identity gives the exact difference
$$
 U-\mathbb E t_J(K)=\mathbb E[p\,e(K)-t_J(K)] .
$$
Indeed $(1-p)A(p)=\mathbb E[e(K)-t_J(K)]$. In particular the right side is nonnegative, although the integrand inside that expectation need not be. The core need not itself maximize the score.

For any fixed $Z$ the sampled count has law $\operatorname{Bin}(D e(Z),p)$. Since $1-e^{-\lambda}\ge\lambda-\lambda^2/2$,
$$
 \mathbb E\exp\{\lambda D[(1-\lambda)p e(Z)-t_J(Z)]\}
 \le \exp(-D\lambda^2p e(Z)/2)\le e^{-p e(Z)}.
$$
Sum over all $Z$, bound the maximum by the sum after exponentiating, then use Jensen and the counting lemma at $v=1/p$. For any sample-dependent set $Z_J$, even the core,
$$
 (1-\lambda)p\,\mathbb E e(Z_J)-\mathbb E t_J(Z_J)
 \le K_k C_{1/p}/(\lambda D)\le K_k f(p)/(\lambda D).
$$
The last comparison tests a deterministic winner. Now $p\mathbb E e(K)=(1-p)U+p\mathbb E t_J(K)\le U$. Substituting the exact difference proves $U-\mathbb E t_J(K)\le\lambda U+K_k f(p)/(\lambda D)$. Integrate and use containment of the core in each winner and each winner's edges in the union. Taking $\lambda=1/2$ gives the equivalences by the next section. If $I_{N,D}=O(1)$ and $D/L\to\infty$, taking $\lambda=\sqrt{L/D}$ eventually even gives $I_{N,D}-B(K)=O_k(\sqrt{L/D})$.

**Consequence at a fixed failure margin.** Suppose $C_H\ge a r_k(N)$ for fixed $a>1$. Already $D=\lceil c L\rceil$ with fixed $c>8K_k/\log a$ forces $B(K)\ge(\log a)/4$ eventually. At some $1/H<p<1$ the expected number of active copies lying entirely in the core is at least
$$
 \frac{D\log a}{4L}\,f(p).
$$
This follows by averaging against $dp/p$. At this copy count the lower bound is a constant times the expected optimum. Even choosing the winner with the fewest active copies cannot evade it. The remaining problem is to exclude this integrated active penalty using arithmetic properties of the sampled winners. No bound making $B(K)$ vanish is proved here.

### Progressions forced in every sampled optimizer

Here is a rank-free criterion for A1 for every fixed $k$. It concerns intersections of optimizers and does not use the B1 selection, AG.2 or any finite grid check.

Give each progression $F$ exactly $D$ labelled copies, $D$ a positive integer. Independently activate each copy with probability $p$. For the active list $J$ write
$$
 V(J)=\max_Y\{|Y|-e_J(Y)/D\},\quad
 K(J)=\bigcap_{Y\text{ attaining }V(J)}Y,\quad
 f(p)=\mathbb E V(J).
$$
Here $e_J$ counts copies with multiplicity. For each $F$ force one particular copy inactive, sampling every other copy as usual, and denote the resulting list by $J_F$. Put
$$
 A(p)=\sum_F\Pr(F\subseteq K(J_F)),\qquad
 I_{N,D}=\int_{1/H}^1\frac{A(p)}{f(p)}\,dp .
$$
Then uniformly for large $D$ and $N$,
$$
 0\le I_{N,D}-\log(C_H/r_k(N))
 \le O_k(D^{-1/2})+2N e^{-2r_k(N)}/r_k(N).
$$
In particular **A1 is equivalent to $I_{N,D(N)}\to0$ for any one choice $D(N)\to\infty$**, such as $\lceil\log\log N\rceil$. The integrand can be specified without optimizing any instance at $p=1$.

**Exact derivative.** Adding a copy decreases $V$ by exactly $1/D$ if its progression belongs to every winner. All winners then lose $1/D$ and all previous nonwinners lag by at least $1/D$ by integrality. If some winner avoids the progression, the value is unchanged. Differentiating the finite product expectation in each activation probability and then setting them equal gives $f'(p)=-A(p)$, since the $D$ copies cancel the divisor. At $p=1$ the score is $|Y|-e(Y)$, whose maximum is exactly $r_k(N)$ by deleting one site per progression. Thus the integral equals $\log(f(1/H)/r_k(N))$.

**Initial value.** Testing a deterministic winner gives $f(1/H)\ge C_H$. The [counting lemma](ERDOS_142.md#counting-at-the-score-scale) gives $\log\sum_Y\exp(-e(Y)/H)\le K_k C_H$. For each $Y$, $e_J(Y)$ is binomial with mean $D e(Y)/H$ at the initial probability. Set $\epsilon=\sqrt{3(K_k+2)/D}\le1/4$. Bernstein's bound at deviation $\epsilon D(C_H+e(Y)/H)$ has exponent at least $\epsilon^2D(C_H+e(Y)/H)/3$. Summing the two tails via the counting lemma costs at most $2e^{-2C_H}$. On the good event, for a sampled winner with $t=e_J(Y)/D$,
$$
 V(J)\le C_H+\frac{\epsilon}{1-\epsilon}(C_H+t),\qquad
 t\le V(J)/(k-1).
$$
The first inequality rearranges the lower sampling bound. The second follows by summing the degree bound $D$ at each winning site, which holds by single-site deletion. Thus $V(J)\le(1+O_k(\epsilon))C_H$ there, and always $V(J)\le N$. Taking expectations and using $\log(1+x)\le x$ proves the estimate.

**A local necessary condition for failure.** In the ordinary sample let $m_F$ count active copies of $F$. Conditioning on an absent copy shows
$$
 (1-p)A(p)=\mathbb E\sum_{F\subseteq K(J)}(1-m_F/D).
$$
The sum is over progressions. Every mandatory site has active degree at most $D-1$ in every winner, since degree $D$ would allow its deletion at a tie. In particular the core contains no fully active progression. If $C_H\ge a r_k(N)$ for fixed $a>1$, continuity and integration against $dp/p$ force some $1/H<p<1$ with
$$
 \mathbb E\sum_{F\subseteq K(J)}(1-m_F/D)
 \ge \frac{(1-p)\log a}{p\log H}\, f(p).
$$
Here one may even fix $D$ since the lower bound uses only the deterministic winner. The role of the missing multiplicity is essential near $p=1$.

**Eliminating the missing-copy weight.** Let $\mathcal U(J)$ be the union of the progression families of all winners. A progression belongs to this union only when one winner contains all its sites. Then
$$
 p A(p)=\mathbb E\sum_{F\in\mathcal U(J)}m_F/D,\qquad
 I_{N,D}=\int_{1/H}^1
 \frac{\mathbb E\sum_{F\in\mathcal U(J)}m_F/D}{f(p)}\,\frac{dp}{p}.
$$
Indeed after adding one copy, the value dropped exactly when **some** new winner contains its progression. In that case undoing the addition increases that winner's score by the full possible increment. Conversely a drop leaves every old winner optimal and containing the progression. Condition on the specified copy being present and sum over copies.

Equivalently freeze all other progressions and measure scores in integer units of $1/D$. With all copies of $F$ absent let $b$ be the best containing score minus the best avoiding score. Then $b\le D$ by deleting a vertex. With $j$ copies present, membership in the core requires $j<b$, and membership in the union requires $j\le b$. Thus the contribution to $A(p)$ is the conditional probability $\Pr(\operatorname{Bin}(D-1,p)<b)$ averaged over the other edges. At $j=b$ the tie contributes only to the union. This explains why the penalty of a single chosen winner does not directly give an upper estimate.

**Verification and gap.** [Exact check](check_mandatory.py) enumerates 9,728 activation states and 56,320 single-copy additions in five small instances, checking each drop and the derivative coefficients. The criterion does not bound the integral by itself. One sufficient estimate is $\sup_{1/H<p<1}pA(p)/f(p)=o(1/\log H)$ along a diverging copy count. Knowing only the active degrees leaves the inactive progressions in the core uncontrolled.

### One physical deletion for a group of competing words

**Claim.** In the strengthened lists below, require $q$ coprime to $((k-1)^2)!$ as in BI.2. This leaves a positive proportion of the modulus interval for fixed $k$. Let $C$ bound the number of FQ groups per base word. The original demand $s=\lceil\delta g/(16k)\rceil$ is attainable on every one of the $B_+$ lists with the tag exclusions whenever
$$
 C<30k .
$$
This doubles the permissible group count. All assumptions about the B1 gap and BF.3 scale remain in force.

**Why the row is determined.** In the rational coordinates of FQ, two competing words have grids with positive rational spacings, truncated to finite index intervals. If they share at least three positions, their intersection is an arithmetic progression. Indeed, after clearing denominators, common points of the infinite grids form a single residue class modulo the least common multiple of their spacings. Truncation intersects this class with an interval. The index strides in the two words are coprime, since each is the least common multiple divided by the corresponding spacing. Reversing either word for the comparison has no effect on row membership.

At a common rational position the source is the same by modular interpolation along the base word and injectivity modulo $q$. On the first three common positions the signed source second difference is zero for even index stride. For odd stride it is $+h$ starting in the even row and $-h$ starting in the odd row, by subtracting the alternating offsets from the physical progression and dividing by two. At least one stride is odd, so both must be odd. The signs and heights agree. Alternation now gives the **same physical copy at every common position**.

In an FQ group, realized options have compatible source parity on every common position. The checker ensures that compatible distinct options within the group share at least three positions, and that their compatibility component has a common position. Repeated realizations of a single option also share its entire grid. Consequently one physical site at one height hits all realized competitors in a group. This argument concerns the competitors of a fixed selected word. It does not identify the two copies of an arbitrary source.

**Selection.** Use $s$ in the across-list exclusion budget below. After removing old conflicts, the minimum physical cover at each height is at least $(2-o(1))\delta g$, since preliminary source deletions cost twice their size and clipping costs $o(\delta g)$. Keep physical words as candidates. Choosing one word discards all words at that height meeting its sources, covered by at most $2k$ physical sites. Across other heights discard words sharing a source pair, covered by at most $C$ physical sites by the group argument. Same-tag conflicts need no further charges by modular injectivity. Thus the exponential balancing proof of FP.1 applies with same-height cost $2k$ and other-height cost $C$. Taking $\eta=1/2$ gives
$$
 (2k+C+\eta)(s-1)+(C+\eta)^2\log(m)/\eta
 <(2-o(1))\delta g
$$
for fixed integer $C<30k$, since $\log m=o(\delta g)$. The strict margin follows from $2k+C+1/2\le32k-1/2$. This proves the claim.

[Full verification](ERDOS_142.md#one-physical-deletion-for-a-group-of-competing-words)

| $k$ | Groups $C$ | $2k+C$ | $32k$ |
|---:|---:|---:|---:|
| 16 | 270 | 302 | 512 |
| 17 | 305 | 339 | 544 |
| 18 | 374 | 410 | 576 |
| 19 | 419 | 457 | 608 |
| 20 | 506 | 546 | 640 |

[Group checker](../erdos142-rounding/slots.py) with `--physical` · [Counts by residue](../erdos142-rounding/physical.log) · [Small signed-row check](../erdos142-rounding/physical_rows.py)

**Scope.** This reaches the original demand through $k=20$ on the enlarged collection of lists, conditional on B1 failure and the stated density input. These are necessary packings. Their existence under the failure assumption does not establish the upper bound (259). No uniform bound $C<30k$ for all fixed lengths has been proved.

### More full lists with no repeated pair values

Under the B1 gap and the density input of BF.3, retain its $m,Q,L$ and EG's $D,W$. Write $r=r_k(Q)$ and set
$$
 B_+=\left\lfloor\frac{Q}{m^2 rL}\right\rfloor .
$$
EG holds with $B_+$ lists. In addition, no two selected words anywhere share a tagged sum $S(x+z)$ or difference $D(x-2y),D(z-2y)$ from any consecutive source triple $(x,y,z)$. Here the tag $D(\cdot)$ is distinct from the degree constant $D$. One can forbid in advance any set of at most $B_+mW$ tags. For instance all tags with more than $2g^2/(B_+mW)$ ordered representations may be forbidden together. This last assertion counts pairs in the original maximum, before any deletion.

[Proof and size comparison](ERDOS_142.md#more-full-lists-with-no-repeated-pair-values). This increases the number of full lists from (613) by a factor asymptotic to $g/r_k(Q)$. It reaches (243)'s demand for triples. The displayed argument uses EG's smaller demand for general $k$ and gives no contradiction to B1.

**Transfer to the original demand for four and five terms.** Replace $W$ throughout the induction and advance budget by $s$. This changes the incidence estimate by a fixed factor only. After the old-object deletions the covering number is still at least $(1-o(1))\delta g$ at each height. The finite lemma of EH therefore supplies the degree-bounded families used in (615). The new exclusions only remove words, and a tag collision is already a same-height site conflict. Thus the closed neighborhood bounds of EH and EI.1 remain 43 and 75 respectively, with the same variance estimate. The retained fractions $3/172>1/64$ and $31/2400>1/80$ suffice after rounding. This gives $s$ on all $B_+$ lists for $3\le k\le5$ under the corresponding BF hypotheses. The earlier bound 155 exceeds 96 at $k=6$, where the stronger selection above applies.

### Charging pair values by the rank of the signed heights

Use the pair values from the next section, allowing them on **any** consecutive triple. Write $Q=r_k(H\cup(-H))$ for the largest size of a progression-free subset of the signed heights. Let $p_h(F)$ be the largest number of physically disjoint mixed progressions at height $h$ avoiding all tags in $F$ throughout. Then
$$
 M(2g-r_k(N))\le \sum_h b_h+\min(g,Q)|F|+
 \sum_h\min\{R_{*,h}(F),k p_h(F)\},
$$
where $R_{*,h}$ counts the surviving progressions before any actual deletions.

**Proof.** For a fixed sum label $S(v)$ each charged source $y$ maps to the signed height $v-2y$. For a fixed difference label $D(v)$ the charged source $w$ maps to $v+w$. Each map is injective and affine, so its image on charged sources is free. The sign specifies the physical row even when the same label arose in different triple positions. This proves the charge limit. After these deletions any surviving word avoids all the selected labels. Either remove one site per such word or remove the union of a maximal disjoint family, then average over heights.

**Stronger test at a bad doubling.** Put $n=2^{i-1}$, $g=r_k(n)$, $N=2n$, $\delta=1-e^{-\lambda_i}$ as below. Choose $m=2^{\lceil2\log_2\log i\rceil}$, $M=n/m$ and the first $M$ positive odd heights. Their signed union is a progression of length $2M$. The preceding ranks give
$$
 Q=r_k(2M)\le(2+o(1))g/m,\qquad b_h\le r_k(M)=o(\delta g).
$$
Choose $T=8g^2/(\delta n)$ and use all tags with more than $T$ ordered representations. Then $|F_T|\le\delta n/4$ and the charge is at most $(1/2+o(1))\delta gM$. The gap forces
$$
 \sum_h\min\{R_{*,h}(F_T),k p_h(F_T)\}
 \ge (3/2-o(1))\delta gM.
$$
Thus one may lower the popularity threshold by a factor of order $(\log i)^2$ relative to the whole-source estimate. Moreover at least $(1/2-o(1))M$ heights have $k p_h(F_T)\ge(1-o(1))\delta g$. Indeed at most $(1/2+o(1))M$ heights incur more than $\delta g$ tag deletions, and the remaining loss must be supplied individually at each other height.

**What remains.** An upper estimate below the displayed sum threshold by a fixed fraction for one maximum would rule out the selected gap. The disjoint families here are within individual heights. No cross-height disjointness of source pairs is asserted. The previous, higher threshold remains valid but is no longer needed.

### A constructive test using pair values

Here is an upper bound on joining loss for every fixed $k\ge3$. It uses actual representation counts and keeps track of the row in which each site must be removed.

Take any free $A\subset[0,n)$ of size $g$ and any nonempty finite set $H$ of positive odd heights. Use rows $2A,2A+h$ in $[0,N)$, where $N=2n$ or $2n-1$. Write $b_h$ for the number clipped. For each increasing mixed $k$-term progression record the sources $x,y,z$ of its first three terms. Form three tagged values
$$
 S(x+z),\qquad D(x-2y),\qquad D(z-2y).
$$
The tags distinguish sums from differences. Let $R(F)$ count progressions across the list with none of these values in a chosen set $F$. Put $M=|H|$. Then
$$
 2g-r_k(N)\le
 \frac{\sum_h b_h+g|F|+R(F)}M .
$$
In particular, at a gap $2g-r_k(N)\ge2\delta g$ and average clipping $o(\delta g)$, **every** choice of at most $\delta M$ values must leave at least $(1-o(1))\delta gM$ actual progressions.

[Proof, threshold choice and remaining estimate](ERDOS_142.md#a-constructive-test-using-pair-values)

### Local energy required by cheap height-dependent covers

For triples, consider **all** odd heights $1\le h\le 2L$ and the two rows $2A,2A+h$ clipped to $[0,2n)$, with $A\subset[0,n)$ of size $g$. Put $n=mL$, $B=g/m$. In each of the first $m-1$ consecutive length-$L$ blocks choose any subset $U_j$ of the source sites there. Let $u_j,e_j,o_j$ be its size and even and odd counts. Define
$$
 E(U)=\sum_t|\{(x,z)\in U^2:x+z=t\}|^2 .
$$
If $V_h$ is a separate site cover at each height, then
$$
 \sum_h |V_h|\ \ge\
 \sum_{j:u_j>2}\frac{[e_j o_j(u_j-2)]^2}{36u_j E(U_j)} .
$$

[Proof and application to the cap](ERDOS_142.md#local-energy-required-by-cheap-height-dependent-covers)

**Consequence for (259).** Use this full height list, $k=3$, $s=\lceil\delta g/48\rceil$ and at most $C\delta g$ preliminary site deletions per height. Let $D$ bound actual pair activity after these deletions as in BD.3. If (259) holds then
$$
 \sum_h |V_h|\le C\delta gL+36sL+36gL/D .
$$
Indeed restore preliminary deletions, pay all $g$ sites on each capped height (at most $36L/D$ such heights), and on the rest pay the cut and one endpoint per active selected pair. The latter two charges together are at most $D$ times the objective. This argument allows different covers at every height.

On the lengths below take $m$ dyadic of order $(\log i)^2$ and $\delta=1-e^{-\lambda_i}$. Then $B\delta\to\infty$. Each block parity count is at most $(1+o(1))B/2$ by the shorter rank at depth $\log_2 m+1$, so all but $o(m)$ blocks have both counts at least $B/4$ by summation. On these good interior blocks $A_j$ the necessary condition for **any** valid $D$ is
$$
 \frac1m\sum_j \frac{B^4}{L E(A_j)}=O_C(\delta).
$$

For $D\ge1/\delta$ this follows immediately by combining the two bounds and using $u_j\le2B$. For $D<1/\delta$, fix an even and an odd endpoint in one good block. After preliminary deletions, at most $2D$ centers survive for this pair across the entire list, since each absolute height allows at most two centers. Thus at least $e_j o_j(u_j-2-2D)$ choices already meet the preliminary deletions, which is at least half the original count eventually since $B\delta\to\infty$. Apply the same incidence Cauchy bound to these choices alone, losing a factor of four, and use the preliminary budget $C\delta gL$. This case needs no assumption on the cut cost.

In particular for any $F\to\infty$, all but $o(m)$ blocks must have $E(A_j)\ge B^4/(F\delta L)$, by Markov.

**Direction of implication.** This is a necessary condition for a proposed cheap cover on the full list. It does not give the upper bound (259), apply to arbitrary sparse sublists, or establish the required energy concentration for genuine optimizers.

### Common deletions on a progression of heights

Use the selected lengths and shorter rank bounds in “Before a bad doubling” below. Take $k=3$, a maximum $A\subset[0,n)$ of size $g$, $m=2^s\to\infty$, and integer $d\ge1$ with $\log(md)=o(\log i)$. Write $L=n/m$. For any $0\le a=o(n)$ and odd integer $b$, take all heights
$$
 a<h\le a+8L,\qquad h\equiv b\pmod{2d}.
$$
Consider distinct source sites $x,y,z\in A$ with $x+z-2y=h$ at these heights. They yield clipped triples with endpoints $2x,2z$ and midpoint $2y+h$ automatically inside $[0,2n)$.

**Claim.** If a common deletion set $S\subseteq A$ and a set $P$ of unordered site pairs hit every such triple by a site or a contained pair, then for fixed $0<\eta<1/2$,
$$
 |S|\le(1/2-\eta)g\quad\Longrightarrow\quad
 |P|\gg\eta^4 g^2/(md)
$$
eventually. Thus with $o(g^2/(md))$ pairs the minimum common deletion is $(1/2+o(1))g$. Deleting the smaller parity class suffices since $x+z$ is odd. This upper bound also clears the negative sign.

[Full proof](ERDOS_142.md#common-deletions-on-a-progression-of-heights)

**Scope.** This also bounds the union of height-dependent deletion sets if their union is used as $S$. Equation (259) charges capped local costs separately and permits a different pair budget. The result gives no cheap cover and the selected lengths need not retain the original B1 hypotheses.

### Before a bad doubling

[Selection and proof](ERDOS_142.md#before-a-bad-doubling). A1 failure forces a doubling loss of order at least $1/\log\log n$ immediately after $(\log\log n)^2$ dyadic steps with losses below the same threshold. Every maximum on the shorter interval is then balanced in each fixed residue modulus up to relative error $O(1/\log\log n)$. Even on these selected lengths, independent residue-class joins using moduli up to any fixed power of $\log n$ miss at least a $1/k-o(1)$ fraction of the desired two-copy size. This selection preserves a rank gap and does not guarantee score excess at the new length.

### Limit of independent residue-class joins

[Proof for varying moduli](ERDOS_142.md#limit-of-independent-residue-class-joins). Along infinitely many genuine lengths with $2r_k(N/2)\sim r_k(N)$, any disjoint family of growing full residue classes of moduli at least two that excludes mixed progressions before filling has total rank at most $(1-1/k+o(1))r_k(N)$. For prime $k$ this is sharp. The bound rules out achieving a uniform asymptotic by this independent construction. Coordinated fillings and the exceptional B1 lengths remain open.

### A direct joining bound

[Construction and proof](ERDOS_142.md#a-direct-joining-bound-from-omitted-residue-classes). For $k\ge4$ the inequality $r_k(2n)\ge r_k(n)+r_k(\lfloor n/2\rfloor)$ follows by using an entire even row and only one class of odd sites modulo four. The general prime-power construction gives a weighted bound on consecutive dyadic losses. It falls short of the vanishing bound needed for B1. An odd-defect conclusion for every large subset of an optimizer is impossible because the larger parity class alone has no odd defects.

### Many defects through almost every site

[Proof](ERDOS_142.md#many-defects-through-almost-every-site). For any maximum free set and $b\to\infty$ with $b^2r_k(N)/N=o(1)$, almost every modulus of order $N/b$ admits a common negligible deletion. On any fixed positive fraction of the remainder, almost every site then has $b^{1-o(1)}$ distinct nonzero second-difference vectors through it, each realized by at least $\exp(c_k(\log b)^{3/2})$ words. This uses the ambient rank directly. The vectors are not required to have the alternating odd defects in (259).

### Ambient rank test

[Rank comparison](ERDOS_142.md#ambient-rank-test-for-block-constructions). The restricted-source construction has $|V|=o(r_k(N))$, despite $|V|=N^{1-o(1)}$. Even its inflated estimator is negligible relative to the full rank. More generally, full blocks of length $b$ carrying a fixed fraction of ambient rank at mean occupancy at most $b^{1-\varepsilon}$ must have at least $\exp(c(\log b)^2)$ progressions per block on average among their indices. This does not count progressions on the actual sites.

### A gap at the original counting scale

[Proof for every fixed length](ERDOS_142.md#a-gap-at-the-original-counting-scale). There are restricted sources of size $N^{1-o(1)}$ on which the score at the original price equals the free rank exactly, while the original small-set estimator exceeds that rank by a fixed relative amount. The construction uses actual integer progressions and includes every induced progression. It shows why the two scales in the counting comparison matter. It leaves the full interval question open.

### Small-set counts

[Two-sided comparison](ERDOS_142.md#small-set-counts-and-the-penalized-optimum). The first-crossing statistic of E, computed from counts of small free sets, now has a direct link to A1. For $g=\lceil\log_2(2N)\rceil^4$,
$$
 F_{64kg}\sim r_k(N)\quad\Longrightarrow\quad
 C_H(N)\sim r_k(N)\quad\Longrightarrow\quad
 F_{g/\log\log N}\sim r_k(N).
$$
Both comparisons hold for all fixed $k\ge3$. The first uses a local probability estimate, the second charges each recorded site at the sparse counting weight. Neither outer asymptotic has been proved at every length. The two sample scales differ.

### Typical sampling prices

[Theorem and limitation](ERDOS_142.md#typical-sampling-prices-and-a-later-drop). For every fixed $k$ and all lengths tending to infinity, most centers on a growing logarithmic price interval give a nearly constant sampled maximum. The binary logarithm of the number of sampled free sets is asymptotic to that same maximum. The proof constructs a subexponential family of containers at the higher score price.

For triples on genuine intervals, the sampled maximum can then fall by an unbounded factor before all progressions are restored. This example uses inverse sampling probabilities larger than every polylogarithm. It rules out an inference from near constancy alone and leaves A1 open. The covering lemma also shows A1 would imply $\log_2 I(1)\sim r_k(N)$ at all lengths.

### Sampled free sets

[Conditional theorem and proof](ERDOS_142.md#sampled-free-sets-at-a-supporting-price). A1 failure forces a price $v$ and size $m\ge(1+\eta)r_k(N)$ at which the largest set avoiding all sampled progressions has size $(1+o(1))m$ simultaneously for retention probabilities from $e^{-\sqrt J}/v$ to $\sqrt J/v$, where $J=\lfloor\sqrt{\log H}/\log\log H\rfloor$. All maximizing sets across this range together number at most $\exp(o(m))$ with high probability. The sampling uses a common label per progression. This is a necessary consequence of failure. The proof does not show that the sampled maximum remains large up to retention probability one.

### Counting at the score scale

[Proof](ERDOS_142.md#counting-at-the-score-scale). For any $v\ge1$ the number of subsets with at most $vC_v$ progressions is at most $\exp(O_k(C_v))$, where $C_v$ is the optimal penalized score. The argument combines (54) and P.2. It also yields the known all-length counting upper bound at $v=1$ without using it as an input.

For A1 we can now hold the sampled price $D$ fixed while $N$ grows, then take $D$ large. With retention probability $D/H$ the expected optimal score approximates $C_H$ to relative error $O_k(D^{-1/2})+o_N(1)$. This improves the thinning argument below. No estimate here bounds that expectation by $(1+o(1))r_k(N)$ in the required double limit.

### Random thinning

[Uniform score comparison](ERDOS_142.md#random-thinning-at-the-a1-price). Independently keep each progression with probability $D/H$, where $H$ is A1's price and $D=\exp((\log H)^{2/3})$. With probability tending to one, the maximum score at price $D$ on the retained progressions agrees with the original maximum at price $H$ to relative error $O_k(1/\log H)$. The proof uses the [all-length counting theorem](https://arxiv.org/html/2607.17746v1) and an entropy bound valid even for sets chosen after seeing the sample.

This reduces the maximum induced degree of a score optimizer from $H$ to $H^{o(1)}$ in the random system. Proving that the sampled score is asymptotic to the original free rank remains open.

### Weighted subset sum

For each fixed $k\ge3$, put $\beta=(\log N)^{1/k}\log\log N$. Using [Morris, Ortega and Rué, Theorem 1.4](https://arxiv.org/html/2607.17746v1), the [coloring and deletion proof](ERDOS_142.md#weighted-subset-sum-at-all-lengths) gives
$$
 \frac1\beta\log\sum_{B\subseteq[N]}\exp\{\beta(|B|-e_k(B))\}
 =r_k(N)\bigl(1+O_k(1/\log\log N)\bigr).
$$
This holds through all integers. The sum still encodes the rank in its largest summand. No independent evaluation of its growth or proof of A1 follows.

### Elementary selection

[Direct proof from the score](ERDOS_142.md#elementary-selection-with-a-variable-slope). If the score exceeds rank by a fixed factor $a>1$ infinitely often, then for any fixed $0<\lambda<1$ there are selected lengths retaining a score ratio at least $a^{1-\lambda}-o(1)$ and satisfying
$$
 \liminf (\log\log N)\log\frac{\rho_k(\lceil N/2\rceil)}{\rho_k(N)}
 \ge \frac{\lambda\log a\log2}{4k-3}.
$$
The proof uses prime-power weights and the central binomial coefficient, with a larger cutoff than B1. The rank-only coefficient reaches twice B1's by allowing the guaranteed score excess to vanish. The missing step remains an independent upper bound on the loss at selected lengths. The audit below predates this alternative proof.

### Critical path audit

**Erdős #142 remains open here.** The [target and estimator](ERDOS_142.md#a-the-estimator) require a uniform score comparison A1. The unresolved step is to exclude a fixed excess along any unbounded sequence. A2 would then suffice for the formula $r_k(N)\sim D_G$.

[Cost comparison](ERDOS_142.md#critical-path-audit). On the separated lists, (259) would force one residual site cover of cost below $\delta g/16+k$. The direct rank contradiction allows cost below $\delta g-d_h-b_h/2$, where $d_h$ counts prior source deletions and $b_h$ counts clipped copies. Thus pursuing (259) imposes a substantially stronger cost target. No estimate in FV–FX supplies the required single height. Finite checks below address the stated algorithms only.

### FX

[Sharing payments between paths](ERDOS_142.md#fx-sharing-local-and-global-payments-between-paths) gives an upper test for (259) on separated lists. Compute $V_0$ with every local site and global pair priced independently on each path. For successive forest merges of $t_j$ tight copies in distinct components,
$$
 U_s\le s(m-|J|)+V_0-\sum_j(t_j-1).
$$
Thus on the full-cap systems the target is a saving strictly above $V_0-s|J|$. The proof works with arbitrary residual windows, adding any initial payments to the right side. For fixed $J$ it also gives exact uncapped cost by conditioning on payments breaking all incidence cycles.

**A genuine maximum where single merges miss.** Take $k=4,n=18,N=36,q=h=17$ in zero-based coordinates and
$$
 A=\{0,1,2,4,7,8,9,11,14,15,16\}.
$$
The [checker](../erdos142-rounding/path_cover.py) verifies maximal size by enumerating subsets in decreasing cardinality. Residues are distinct. The four consecutive-pair paths carry the following windows, displayed as source sets.
$$
\begin{array}{c|l}
1&\{2,7,9,14\}\\
2&\{0,1,8,9\}\\
3&\{1,4,8,11\},\ \{1,4,11,14\},\ \{4,7,11,14\}\\
4&\{7,8,15,16\}
\end{array}
$$
Each private cost is one. On path 3 only 4 and 11 are common sites, neither present elsewhere. Among paths 1, 2 and 4 no site belongs to all three, and each two intersect in a singleton. Hence one tight merge joins two singleton paths and no further such merge is possible. The merged component can cost one only by using its unique common payment. Path 3 and the remaining singleton still have disjoint common-site sets. The resulting bound is three. Paying local sites 1 and 7 instead costs two and covers everything. No single payment suffices. This disproves universal exactness of tight merges even on a genuine maximum. It does not decide the asymptotic B1 gap.

### FW

[Odd-stride paths](ERDOS_142.md#fw-odd-strides-and-shared-payments-across-runs) give an exact interval formulation of (260) and the following upper bound on the separated systems where (259) targets $ms$.
$$
 U_s\le \min_{J\subseteq H}\left[s(m-|J|)+R(J)-\sum_D\lfloor b_D/2\rfloor\right].
$$
Here $R(J)$ counts maximal physical runs carrying a word on the chosen heights. The correction pairs length-$k$ runs joined through runs of length $k+1$ by shared consecutive source pairs. This improves (517) whenever the minimizing choice there allows such a saving. The bound uses a restricted payment rule. Under B1 failure it would require $R(J)\ge s|J|+\sum_D\lfloor b_D/2\rfloor$ for every $J$.

**A strict saving for every length.** Choose a prime $q>4k$, put $B=20kq+1$, and start at zero. Take $2k-3$ successive gaps indexed $j=0,\ldots,2k-4$. Use $B$ when $j\equiv k\pmod2$. At other indices use $B+q$ before $k-2$ and $B+3q$ after it. Use heights $q,3q$ with room for both complete lifts. The $2k-2$ source sites have residues equal to their indices. Any ordinary or mixed progression of length $k$ would have index second differences divisible by $q$, hence zero by the size bound. Its distinct indices must be consecutive up to reversal. No such block has constant gaps, proving freeness. Only the first and last blocks have alternating gaps of constant absolute difference, as every other block contains both kinds of increased gap. These two blocks do lift, by adding the height to the doubled sites of the appropriate alternating parity to equalize the gaps. They share the pair at gap $k-2$, so one payment replaces two. This example is a free source with no assertion of optimality. No uniform saving sufficient for (259) has been established.

### FV

[Adjusted coordinates](ERDOS_142.md#fv-removing-the-shift-from-grid-comparisons) extend FU's original demand to every prescribed shift through thirteen terms. The shift can depend on the optimizer. The exceptional moduli need not be uniform simultaneously over shifts.

**Paying with original sites.** Fix a chosen word. Enumerate all competitor grids sharing a pair at a different height. Keep only grids meeting the base in exactly two positions and satisfying FP.2's necessary even-distance test. Group these options so that every two grids in a group share at least three positions. Require in addition that within each group, for each fixed two-adic valuation of the grid spacing, the corresponding base pairs have a common endpoint.

By FV's three-position proof all realized options in one group have the same valuation and the same height. This also holds for multiple realizations of one grid by comparison on the grid itself. Hence **one original base endpoint at one other height** covers all realized words in the group. There is no charge for an unrealized group. This argument never spends an adjusted coordinate as a source site.

For $k=6,\ldots,13$ the [checked group bounds](../erdos142-rounding/shift_grids.log) are respectively
$$
 C=34,44,68,83,114,133,174,194 .
$$
Thus $k+C+1/2<16k$ throughout. Apply (742) with $\eta=1/2$ using the total site charges as in FQ. FU's extra deletions and earlier-list payments still cost $o(\delta g)$, so the strict margin suffices even at $k=13$. FU already covers smaller $k$. This proves a necessary consequence of B1 failure. It leaves (259) open.

### FU

[Every prescribed shift](ERDOS_142.md#fu-every-prescribed-shift) supplies a common remainder and at most $2D_k$ active heights per pair. The proof works for the same optimizer in both rows. Here is the selection argument.

All heights are positive and at most $H$. By AZ.4 clipping loses $o(\delta g)$ uniformly. A cover of surviving mixed words by source sites deletes at most twice its size from the two rows and leaves a free set. The gap $2g-r_k(N)\ge2\delta g$ therefore forces every cover number to be at least $(1-o(1))\delta g$. By FP.1 use $C=\binom k2(2D_k-1)$. At $k=3,4,5$ the bounds $D_k\le3,4,4$ give $k+C\le18,46,75$ respectively. Thus (742) holds with $\eta=1$ at the original demand, since $\log m=o(\delta g)$. The stated smaller demand gives strict slack for every fixed $k$. At zero shift use FP and FQ directly with $\eta=1/2$ through fifteen terms. Their arithmetic needs only the injective remainder and the prescribed coprimality.

To repeat, after $J<T/m^{2+\epsilon}$ lists exclude at most $Jm^2=o(Q)$ moduli sharing a height, where $Q=H/(8m)$. Write $w$ for the chosen demand. As in EG each of $O_k(Jmw)$ old pairs occurs at only $O_k(g)$ possible heights. Each height and index specifies at most one modulus. Averaging over remaining good moduli gives total old pair incidences per list at most
$$
 O_k(Jm^2wg/Q)=O_k(Jm^3w/T).
$$
Restrict further to moduli with at most $\log^2(2m)$ divisors up to $2m$, losing a vanishing fraction by harmonic summation. For any attainable height fix one representation $h-2r=u q$ with $u$ odd below $2m$. Every other multiplier divides $u q$ and splits into a divisor of $u$ and a divisor of $q$ below $2m$. Thus there are at most $\tau(u)\log^2(2m)=m^{o(1)}$ choices by the divisor bound. Replacing the index factor $m$ by this bound gives $O_k(Jm^{2+o(1)}w/T)=o(w)$ for $J<T/m^{2+\epsilon}$. Pick a modulus attaining the mean or less. Charge one endpoint per incidence at its height to cover every discarded word. The loss preserves the strict slack in (742). Iterate. This is a necessary packing under failure. It gives no upper bound in (259).

### FT

[Disjoint translates](ERDOS_142.md#ft-disjoint-translates-at-prescribed-heights) give the prescribed odd multiples simultaneously for **different** copies for every fixed $k$. Here is the rest of the proof.

Subtract $2t_u$. The effective height is $h=(2i+1)q_j+2(t_v-t_u)$ in FR's range. Each value has probability $O(m/H)$. Two different tests hit any specified ordered heights with probability $O(m^2/H^2)$. Indeed their coefficient vectors have rank two. Proportionality forces the same modulus index and positive ratio, then identical ordered labels by the shift coefficients and finally equal indices. Condition on all but two independent columns.

Use FR's fixed $2s$ words. The missing-height probability over all tests is $O_k(m^6 L^{2+\zeta}/T)=o(1)$ by FR's total loss bound. Counting even equal heights, $O_k(Hsg)$ ordered word pairs share a pair by EG. Expected conflicts across tests are thus $O_k(sm^{10}/T)=o(s)$. With high probability fewer than $s/2$ deletions suffice, and restricting to $Y$ loses only $o(s)$ per test by disjointness. Truncate. This proves FT.

#### Earlier results

**Seven terms at the original demand.** [FO](ERDOS_142.md#fo-full-seven-term-lists-by-balancing-the-conflict-graph) proves full simultaneous lists under B1 failure at $s=\lceil\delta g/112\rceil$ on the same two scales as FN. A rational certificate and eigenvector clock rates replace the insufficient 120 by a bound below 110. Seek an upper obstruction or a uniform estimate for larger lengths. [Exact certificate](../erdos142-rounding/slide7.log).

Six terms at the original demand. [FN](ERDOS_142.md#fn-full-six-term-lists-by-grouping-shifted-words) · [Checks](../erdos142-rounding/slide6.log)

Joint lists at the original demand. [FM](ERDOS_142.md#fm-joint-lists-of-odd-and-even-rows-across-heights) · [Checks](../erdos142-rounding/jointheights.log)

Counting all sites of supporting rows. [FL](ERDOS_142.md#fl-charging-the-omitted-sites-of-the-even-rows) · [Weighted checks](../erdos142-rounding/weightedpaths.log)

Opposite-parity paths. [FK](ERDOS_142.md#fk-opposite-parity-terminals-at-distance-at-least-two-along-a-path) · [Graph checks](../erdos142-rounding/paritypaths.log)

<!--                                                                                                                                              -->

**Avoiding direct odd pairs.** [FJ](ERDOS_142.md#fj-avoiding-direct-odd-pairs-in-the-even-links) proves an arithmetic exclusion and forces at least $(1/80-o(1))T$ site-disjoint terminal paths of length at least two for every allowed choice of even links at the triple threshold. Seek choices that confine those paths to few intermediate sites. [Arithmetic checks](../erdos142-rounding/nonoverlap.log).

**Moving an odd payment.** [FI](ERDOS_142.md#fi-which-odd-payments-can-move) shows that a single additional deletion can separate at most one protected odd pair for fixed links. If it does, that slot can replace either endpoint in an optimum with all other payments fixed. Bound the number of possible replacements or force many payments into the preliminary even cover. [Checks](../erdos142-rounding/robustpairs.log).

**Paths from minimum payments.** [FH](ERDOS_142.md#fh-paths-from-the-payments-of-a-minimum-cover) proves a separator inequality without the component-count loss in (716). If $c$ of $D$ paired payments beyond pins lie outside the odd pairs, (718) forces $D+c$ paths disjoint on surviving slots. Investigate the case of many deleted odd endpoints, where the two-sided requirement is weakest. [Checks](../erdos142-rounding/pairedpaths.log).

**Simultaneous restorations.** [FG](ERDOS_142.md#fg-restoring-deleted-slots-by-changing-component-bits) gives a two-literal obstruction for every payment in a minimum paired cover. Before identifying connected sites, the binary clauses form paths of at most three edges. Inequality (716) bounds how many payments can lose their conflicting paths after common deletions. Seek small separating sets with few requested components per payment. [Checks](../erdos142-rounding/restore.log).

**Disjoint physical paths.** [FF](ERDOS_142.md#ff-two-successive-searches-and-disjoint-physical-slots) confines the paths to a reverse search inside a fixed forward region and enforces disjointness on every slot including terminals. Each downward step in (714) consumes both slots of a site. Seek terminal choices that leave too few such sites for the required span. [Packing checks](../erdos142-rounding/twosided.log).

**Directed growth.** [FE](ERDOS_142.md#fe-directed-growth-from-one-end-of-each-odd-pair) forces at least $(1/4-o(1))T$ short paths at the triple threshold without a cover-size hypothesis. An endpoint-to-center step requires both endpoints in the generated set. Equation (711) bounds total half-span using cancellation at doubly used sites. Seek seed choices or prepayments that make this budget insufficient. [Checks](../erdos142-rounding/directedgrowth.log).

**Shared endpoint payments.** [FD](ERDOS_142.md#fd-shared-endpoint-payments-and-reachable-covers) replaces the large center count in FC with a large minimum slot cover. Otherwise (707) forces many site-disjoint rows connected to odd endpoints, allowing extra steps between endpoint partners congruent modulo four. Test whether the arithmetic of those steps limits reach for a minimum cover. The private-row result in FD.1 requires paired optimality. [Checks](../erdos142-rounding/sharedreach.log).

**Connections to odd endpoints.** [FC](ERDOS_142.md#fc-recoloring-away-from-the-cut-endpoints) proves a dichotomy at the triple threshold. For fixed $\rho>0$ the parity switch either activates more than $(1-\rho)T$ signed centers or forces at least $(\rho/2-o(1))T$ centers with all three row sites connected to odd endpoints in $O_\rho(\log\log N)$ inactive group steps. Seek agreeing links that limit this reach and account separately for large center supply. [Checks](../erdos142-rounding/anchors.log).

**Whole-source interval test.** [FB](ERDOS_142.md#fb-two-parity-thresholds-on-the-whole-source) removes the joint equality assumption at the cost of a half-mass threshold. At the triple threshold an interval containing a fraction $1/2+\eta$ of odd endpoint incidences requires at least $\eta T-o(T)$ eligible signed centers with spans below twice its width. Equation (700) optimizes two thresholds and credits shared payments. Test whether genuine optimizers can supply these centers across all such intervals. [Sweep checks](../erdos142-rounding/nearest.log).

**Short even rows.** [FA](ERDOS_142.md#fa-short-even-rows-near-odd-endpoints) proves that under both triple equalities of EP.3, at least $T_l-o(T)$ distinct signed centers must support residual even rows of span $o(n)$, with at least $T_l/18-o(T)$ site-disjoint rows. The interval bound (696) also tests each region separately. Use (698) to compare the odd span tail with the number of eligible signed centers at each width. The joint equality hypothesis and the missing upper bound limit this route to (259). [Exact checks](../erdos142-rounding/intervals.log).

**A cut with shared slot payments.** [EZ](ERDOS_142.md#ez-a-minimum-cut-that-shares-slot-payments) gives an exact network formula for fixed-middle paired loss. For every choice of even endpoints the triple threshold requires at least $(1/4-o(1))T$ paths through distinct signed center groups with $O(\log\log N)$ groups per path. Seek a link choice with a small separating cut. The contradiction remains open. [Checks](../erdos142-rounding/routing.log).

**Local thresholds for the odd pairs.** [EY](ERDOS_142.md#ey-local-thresholds-inside-even-row-components) chooses a separate cut in each group connected by even rows. Only centers within $h$ of the threshold can need payment. Equation (687) combines these savings with a matching between groups. At the triple threshold (690) bounds the total local overlap excess by compensating deficits and a boundary term. Seek partitions where compensation is impossible. The rank contradiction remains open. [Checks](../erdos142-rounding/localcut.log).

**Separating the uncut pairs.** [EX](ERDOS_142.md#ex-separating-physical-slots-inside-the-uncut-pairs) eliminates the three-pair term in EW using the physical midpoint order. At the triple threshold, any coloring cutting at least three quarters of the odd pairs must leave at least $T/8-o(T)$ even rows meeting fewer than three uncut pairs. Equation (685) also forces a cover cost on their unpaired slots. Seek a coloring violating this cost on genuine optimizers. The general gap remains open. [Checks](../erdos142-rounding/threshold.log).

**Reusing odd payments.** [EW](ERDOS_142.md#ew-reusing-odd-payments-before-contracting-any-links) reduces the exact complementary cost at fixed colors to a family of even rows with maximum matching deficiency. Only odd pairs whose two slots are both requested need remain in the choice problem. Equation (680) constrains the residual incidence counts at the triple threshold. Seek a coloring violating either bound on a genuine optimizer. The contradiction remains open. [Checks](../erdos142-rounding/choices.log).

**Exact complementary costs.** [EV](ERDOS_142.md#ev-exact-complementary-costs-by-contracting-even-rows) links each surviving even center to one endpoint. After the disjointness trim the exact paired cost becomes a maximum cut problem on the resulting parts. Near the triple threshold every such contraction must satisfy (676). Seek links keeping many odd pairs between distinct small parts, so the matching weight beats the loop count. The rank contradiction remains open. [Checks](../erdos142-rounding/contract.log).

**Coordinating odd endpoint components.** [EU](ERDOS_142.md#eu-coordinating-choices-on-the-odd-endpoint-graph) gives a computable upper bound on the full fixed-middle loss. Opposite assignments cancel odd terms and a weighted matching gives a saving in (672). At the triple threshold every preliminary slot set must satisfy (673). Seek a violation using actual even rows and their required signs. This does not yet establish (259). [Checks](../erdos142-rounding/components.log).

**Whole-source switches.** [ET](ERDOS_142.md#et-a-whole-source-switch-with-the-middle-copy-fixed) gives the exact minimum loss (666) when every middle copy is retained. At the triple threshold every cover of residual even rows must force at least $(1/4-o(1))T$ vertex-disjoint paths of length zero or one. Seek a cover reducing the explicit bipartite matching test (669). This modified lift has not yet contradicted B1 failure. [Checks](../erdos142-rounding/middle.log).

**Original rank and even witnesses.** [ES](ERDOS_142.md#es-even-witnesses-forced-by-the-original-rank) shows that near the triple threshold some translated pool of odd endpoints forces physical cover cost at least $(1/8-o(1))T$ from even defects alone. This uses the original source rank. The witnesses can involve sites forbidden in ER. Control the cost of losing those witnesses before transferring the estimate to a switch. The contradiction remains open. [Checks](../erdos142-rounding/endpoint_rank.log).

**Even witnesses at odd endpoints.** [ER](ERDOS_142.md#er-where-the-even-defect-witnesses-must-occur) gives an exact graph formula for a fixed switch and a lower bound for choosing the switch adaptively. At joint equality, if a positive fraction on the $T$ scale of odd endpoints lack enough even center witnesses, then the graph of even rows joining those deficient sites must have more than any fixed multiple of $T$ edges. Seek an upper bound on this restricted graph together with a deficit of center witnesses. The contradiction remains open. [Tests](../erdos142-rounding/ports.log).

**Switching one residue class.** [EQ](ERDOS_142.md#eq-independent-switches-inside-one-residue-class) proves the finite bound (655) by changing individual copy positions and pairing complementary assignments. At joint equality, every parity cut must leave even-defect covers satisfying (656), after excluding copies already paid by odd rows. Seek an upper bound for the residual covers or a more profitable cut in (654). This does not yet contradict the gap or establish (259). [Checks](../erdos142-rounding/switch.log).

**Joint divisibility at one height.** [EP](ERDOS_142.md#ep-joint-divisibility-at-one-height) proves (645)–(650) for composite moduli and prime powers. At the triple threshold with $225\mid h$, at least $1/24-o(1)$ of the same rows have all sites congruent modulo 15. At equality up to vanishing error, all but a vanishing fraction of rows sharing any prime factor with the modulus must have sublinear span. The sharp symmetric law for the zero-drift residue tests is unique. Check its compatibility with actual signed centers and slot intersections. No contradiction to the B1 gap is established. [Checks](../erdos142-rounding/joint.log).

**Divisibility of short spans.** [EO](ERDOS_142.md#eo-divisibility-of-short-spans-at-square-multiples) combines a modular ordering with a staircase drift. At $p^2\mid h$ for fixed odd prime $p$, near the triple threshold at that height, at least $1/(p+1)-o(1)$ of rows must lie within residue classes modulo $p$. Equation (643) also localizes this to short spans. Compare the actual counts with (642) before assuming near equality. A uniform residue model meets the lower test and (259) remains open. [Checks](../erdos142-rounding/shear.log).

**Opposite residue orders.** [EN](ERDOS_142.md#en-opposite-residue-orders-and-a-signed-center-test) proves a pointwise cut inequality (637) and a signed Fourier bound (638). Near the triple threshold, a multiplier cutting half the endpoint pairs on average forces small signed center imbalance. Look for an admissible multiplier violating (639), keeping the common slot savings. These rank tests use modified lifts and leave (259) open. [Checks](../erdos142-rounding/opposite.log).

**Endpoint spans at the triple threshold.** [EM](ERDOS_142.md#em-a-staircase-lift-and-a-restriction-on-short-spans) proves (633) by shifting both copies by a common staircase function of their source. At $T\sim(8/3)\delta g$ under B1 failure, for every fixed $0<a\le1$ at least an asymptotic fraction $a/32$ of the rows must have span at most $an$. Combine this with EL's disjointness test and the locations of genuine optimizer sites. The span distribution alone admits continuous models and (259) remains open. [Checks](../erdos142-rounding/stairs.log).

**Shared physical copies.** [EL](ERDOS_142.md#el-sharing-physical-copies-under-unit-averaging) proves the joint probability (629) for two rows sharing an endpoint. With $T$ defect rows and minimum physical slot cover $\rho$, the mean bill is at most $T/2+\rho/4+o(T)$. Near equality at the triple threshold $T\sim(8/3)\delta g$ under B1 failure forces almost all rows to have disjoint physical copies after discarding $o(\delta g)$ rows. Seek a quantitative overlap bound or control of larger row counts on genuine optimizers. This does not establish (259). [Checks](../erdos142-rounding/shared.log).

**Averaging the lift over units.** [EK](ERDOS_142.md#ek-averaging-the-signed-center-cost-over-units) bounds the mean center cost by $H-H^2/(4T)+o(H)$ for $T$ assigned local triples grouped into $H$ signed centers on a separated source. At a triple B1 gap this forces at least $(8/3-o(1))\delta g$ odd-defect supports per trimmed height. Seek a smaller weighted count using the actual endpoint increments in (623)–(626). This tests rank through a modified lift. The original (259) remains open. [Exact checks](../erdos142-rounding/units.log).

**Full lists or a sparse remainder.** [EJ](ERDOS_142.md#ej-a-sparse-remainder-if-simultaneous-packing-fails) shows that the EI weight obstruction already requires a local matching below $\lceil4s/3\rceil$. For every fixed $k$, a common random marking gives the full simultaneous packing if each height still has $16ds$ supports after any $k(s-1)$ site deletions, where $d=\binom k2(\binom k2-1)$. Under B1 failure, failure of this packing forces an induced family of bounded degree and large cover number in (622). Test that alternative using optimizer structure. The upper estimate (259) remains open. [Search checks](../erdos142-rounding/exposure.log).

**Five terms and dense height sets.** [EI](ERDOS_142.md#ei-counting-admissible-slots-and-retaining-dense-height-sets) rules out simultaneous left or right extensions of a shared pair at different heights. This lowers the five-term bound to $75<80$, reaching the original demand on full lists under the hypotheses of EH. For every fixed length the weighted coloring argument (619) retains a fixed fraction of any nonnegative height weights with no pair reused. See EJ.1 for a restriction on this weight test. The upper bound (259) remains open. [Slot counts](../erdos142-rounding/slots.log).

**Four-term crossing words.** [EH](ERDOS_142.md#eh-site-capacities-before-selecting-crossing-words) extends EG to the original per-height demand for $k=4$. A maximal collection with site degrees at most four has at least as many members as the minimum site cover. Random priorities then select disjoint supports without reusing a pair across lists. The closed neighborhood bound is $43$, below the threshold $64$. The BF.3 scale retains its density hypothesis. Equation (616) gives shorter lists without AG.2. Seek an independent obstruction to these simultaneous packings. This establishes a necessary lower bound under B1 failure, leaving (259) open. [Finite checks](../erdos142-rounding/capacity.log).

**Full height lists for (259).** [EG](ERDOS_142.md#eg-simultaneous-crossing-packings-on-full-height-lists) proves that under the triple B1 gap, every height on each of $B=\lfloor Q/(m^2gL)\rfloor$ disjoint BF lists must support $s$ site-disjoint crossing words with no original pair reused anywhere. Averaging over moduli avoids earlier pairs. Within one list, random priorities in a graph of degree at most six suffice simultaneously at all heights. For larger $k$ the result uses BF.3 and a reduced demand. An independent upper bound on how many lists admit such packings would be needed for a contradiction.

**Repeated bases and pair avoidance.** [EF](ERDOS_142.md#ef-repeated-residues-and-pair-avoidance-across-moduli) proves (609)–(612) for every fixed $k\ge3$. Injection modulo $pT$ suffices for the lift. A fixed pair has some nonzero completion error in every eligible tuple, so averaging over $T$ bounds the expected number of its completions by $O_k(\eta)$. Under B1 failure, even with one divisor repeated, $J=\lfloor R/(L\eta)\rfloor$ distinct moduli must each support $(1-o(1))\delta g/k$ disjoint surviving tuples without any repeated pair across lists. This statement takes no initial exclusions. The proof allows exclusions at a quantified cost. The ordinary pair count still accommodates these lists. Seek an upper bound using simultaneous constraints on the errors (610) within each list. The crossing-word estimate (259) remains open. [Checks](../erdos142-rounding/repeated.log).

**Original levels and divisibility.** [EE](ERDOS_142.md#ee-restricting-ordinary-orders-by-the-original-levels) eliminates mixed words by moving all sites to even representatives. For each $p\le R/2$ only even-step base progressions whose original level second differences are all divisible by $p$ survive, with exact probability $1/((k-1)R)$. Equations (606)–(608) give a rank test and necessary fractional packings. No divisor with a sufficiently small surviving family has yet been proved to exist. [Checks](../erdos142-rounding/slopes.log).

**Coloring the base representatives.** [ED](ERDOS_142.md#ed-coloring-the-base-representatives) proves that lifting by colors from a progression-free palette at spacing $3T$ leaves exactly monochromatic base progressions before clipping. This gives a direct sufficient rank test and forces the edge lower bound (603) under B1 failure. The maximum-degree test can succeed where EC.2 stalls. Control of the ordinary base edges for genuine optimizers is still missing. [Checks](../erdos142-rounding/palette.log).

**Repeated residues across optimizer choices.** [EC](ERDOS_142.md#ec-a-common-allocation-when-the-union-has-repeated-residues) proves the shared pair budget remains valid for alternative representatives modulo $(2m+1)q$. Each ordered progression forbids at most one choice for its last site. Equation (600) gives a direct rank test if successive low-degree removals leave no mixed order. The remaining mixed orders have not been eliminated. [Checks](../erdos142-rounding/levels.log).

**One-height test across optimizer choices.** [EB](ERDOS_142.md#eb-a-single-height-test-without-fixing-a-projection) assigns pair capacities before choosing an optimizer. A strict saving in (593) at one height on one maximum suffices for (259) after common deletion. Under B1 failure, fractional packings of actual rows at demand $8s$ would obey (596) even for different maxima selected at different heights within the separated family. This removes the projection choice for the actual-row test. It leaves the strict saving unproved. [Finite certificates](../erdos142-rounding/quotas.log).

**Switch conflicts for all fixed lengths.** [EA](ERDOS_142.md#ea-fractional-switch-conflicts-at-every-fixed-k) extends BZ.3 to every fixed $k\ge3$ on the common BF modulus. B1 failure forces simultaneous fractional packings of the same-height conditions (370) at demand $4s$, for every directed switch system of two genuine parents. This concerns fractional conditions, not integral words. The upper test now needs only a strict fractional saving on same-height conflicts. No such uniform saving is proved. [Exact checks](../erdos142-rounding/conflicts.log).

**Full fractional threshold.** [DZ](ERDOS_142.md#dz-strict-fractional-savings-suffice-after-common-deletion) proves for every fixed $k\ge3$ that any strict saving $F_1(H_q)<ms$ on the original BF system yields (259) after an allowed common deletion. The proof checks the harmonic cost bound by [integer arithmetic](../erdos142-rounding/harmonic.py) below 16,000 and analytically thereafter. It remains to exclude the simultaneous fractional packing (588) by independent arithmetic, or find a saving directly. This is a reduction, with the general BF density hypothesis unchanged.

**Constructive upper bound for (259).** [DY](ERDOS_142.md#dy-a-constructive-upper-bound-for-the-combined-cost-at-every-length-k) rounds fractional local, shared pair and height payments together for every fixed $k\ge3$ on the BF source. Equation (580) gives an explicit cover cost from any feasible weights. The worst-case factor in (581) is at most $k/2+1+H_{\binom k2}$ with $H_d$ the harmonic sum. The outstanding step is to find weights giving a strict saving at the original demand on genuine optimizers. [Numerical checks](../erdos142-rounding/check.log).

**Binary recovery under B1 failure.** [CU](ERDOS_142.md#cu-binary-recovery-on-a-large-set-of-endpoints) shows that (475) requires savings of order at least $\delta g|J|$ on BF.3. Even after $ms$ global pair payments a large endpoint set remains. Given its ordered equations with signed heights, one root per component determines all endpoint coordinates by (480), with outside middles supplied for triples. The next issue is to restrict the possible equations and signs independently of those coordinates. This does not prove (259). [Checks](../erdos142-binary-recovery/check.py).

**Combined payments in (259).** [CT](ERDOS_142.md#ct-a-bounded-search-for-savings-over-a-matching) proves that a saving of $b$ over the two-row matching cost, if attainable, can be witnessed by larger payment groups involving at most $6b$ rows plus a residual matching. A first saving can require two simultaneous triples. This applies to all $k\ge3$ for fixed uncapped heights. Estimate the deficit (475) on genuine optimizers and seek disjoint groups meeting it. No uniform saving has been proved. [Arithmetic examples](../erdos142-row-matching/checks.log).

**Same-parity payments in (259).** [CS](ERDOS_142.md#cs-a-matching-formula-for-same-parity-payments-in-259) gives an exact residual matching problem for four terms after fixing local payments, opposite-parity pairs and capped heights. On the injective moduli the graph splits into two families of paths and cycles. For $k>4$ the first four positions give an upper test. Seek a bound on the component imbalance or matching deficiency in (471) at the original demand. [Checks](../erdos142-parity-pair-graph/check.py).

**Independent parity rows.** [CR](ERDOS_142.md#cr-independent-parity-rows-and-nearby-source-blocks) gives a distinct-start cover (465) and a source-only alternative (468) for $k\ge6$. Either long blocks are numerous or the two parity classes support many nearby pairs of shorter blocks with equal step. Test whether overlapping height sets in (465) keep the mixed cost small when the ordinary row costs are small. The alternative remains compatible with B1 failure. [Checks](../erdos142-row-alignment/check.py).

**Parallel extensions over long intervals.** [CQ](ERDOS_142.md#cq-counting-parallel-extensions-over-a-long-interval) proves (459)–(463). Under B1 failure for $k\ge5$, even after deleting $\delta g/4$ source sites, at least $\delta n/(\log\log N)^\varepsilon$ ordinary blocks must have surviving extensions for each fixed $\varepsilon>0$ eventually. This uses no AG.2. For $k\ge7$ both step classes require parallel pairs. The next step is to bound the weighted sum in (462) using the locations of these pairs. Neither (259) nor B1 is proved. [Finite checks](../erdos142-parallel-extensions/check.py).

**One test for both step classes.** [CP](ERDOS_142.md#cp-paying-for-both-step-classes-with-ordinary-source-triples) replaces the separate even-step cost in CO by a weighted count of shorter source progressions for $k\ge5$. On one BF modulus an eligible even-step progression can serve only one test and an odd-step progression at most two. Seek a small preliminary deletion for which the residual counts violate (458). This upper bound remains open. [Checks](../erdos142-triple-anchors/check.py).

**Period-four lift.** [CO](ERDOS_142.md#co-a-period-four-lift-and-ordinary-four-term-progressions) removes compulsory change payments for $k\ge6$. For $k\ge7$, (451) separates the two shorter parity-row costs from a weighted count of ordinary four-term progressions. Seek a mean even-step cost below the gap and test the residual blocks against (452). Neither bound is settled. [Checks](../erdos142-period-four/check.py).

**Compulsory centers and matchings.** [CN](ERDOS_142.md#cn-counting-the-compulsory-centers-in-the-phase-construction) splits the phase-specific change payments for $k\ge4$ into compulsory copies and a bipartite matching cost. Count the displaced extensions of ordinary $(k-1)$-term progressions in (443), then test the required mean matching size (445). The uniform estimates remain open. [Offset checks](../erdos142-change-centers/check.py).

**Phase intervals for all lengths.** [CM](ERDOS_142.md#cm-exact-phase-intervals-for-every-fixed-length) characterizes lifted progressions by two gaps and a starting interval. Equation (440) charges one forced center copy per signed site and phase. Seek a unit and assignment with total interval size strictly below the B1 threshold. The uniform estimate remains open. [Checks](../erdos142-phase-words/check.py).

**Ordering residues before doubling.** [CL](ERDOS_142.md#cl-ordering-residues-before-doubling) gives an exact survival criterion (433) and a direct rank test (434) for triples. Seek a unit and a common phase minimizing the number of charged center copies, allowing for the boundary. A trimmed finite example saves two deletions. The target construction changes, so this does not prove (259) on the original family. [Checks](../erdos142-phase-order/check.py).

**Reverse cuts for triples.** [CK](ERDOS_142.md#ck-reverse-cuts-cyclic-windows-and-the-second-rank-difference) separates long crossings from local cyclic triples and pairs at distance $h$. Any cheap cover must satisfy the two-sided window and rank tests (426)–(430). For an upper estimate in (259), seek a common cover of the reverse crossings and cyclic windows in (425). This remains open. [Finite checks](../erdos142-reverse-cuts/check.py).

**Interval cuts for odd defects.** [CJ](ERDOS_142.md#cj-odd-defects-as-crossings-of-interval-cuts) represents all triple supports of odd defect $h$ by cuts in length $n+h$. The upper test (422) requires only crossing covers. Seek a small union of projected payments across the grid, counting repeated sites once. The intermediate rank gives lower bounds (423)–(424), but the required upper bound remains open. [Checks](../erdos142-odd-cut/check.py).

**Distinct centers for triples.** [CI](ERDOS_142.md#ci-distinct-old-centers-after-removing-an-odd-defect) shows that after deleting an odd defect, the remaining translated candidates must support a forest with distinct old centers and at most the rank deficit many components. Test (420) with the actual local deletions. The pools may be empty, so this gives no uniform saving yet. [Finite checks](../erdos142-midpoint-core/check.py).

**Weighted local covers.** [CH](ERDOS_142.md#ch-deterministic-local-costs-and-slack-at-the-original-demand) brackets the pair cost using one fixed collection of bounded groups for every residual list. On the BF family, (415) for a nonempty set of heights suffices for a strict saving after enlarging the common deletion within its allowance. For the unchanged instance use the upper sum in (413). The missing arithmetic step is to prove (415) independently of the assumed gap. [Finite checks](../erdos142-ticket-average/check.py).

**Bounded groups for every fixed length.** [CG](ERDOS_142.md#cg-bounded-groups-for-all-pair-payments) proves (406)–(411) on the BF injective family. For any fixed tolerance the residual pair cost is approximated by summed exact costs on bounded sublists with no shared pair across sublists. Local payments and caps stay shared globally. Seek a preliminary choice for which every such collection falls below the threshold in CG.3. The relative error can miss a one-payment saving, and (259) remains open. [Overlap checks](../erdos142-affine-cells/check.py).

**Triple pair payments.** [CF](ERDOS_142.md#cf-opposite-parity-pairs-form-a-pseudoforest-for-triples) gives the exact cost (402) after local payments. Each opposite-parity component has at most one cycle. A prime choice makes the relative matching error in (405) $O(Q^{-1/3})$ under BF.3. Seek local and same-parity payments that reduce the remaining matching size by more than their cost plus the cycle allowance. This saving is unproved. [Checks](../erdos142-pair-forest/check.py).

**Common-step covers.** [CE](ERDOS_142.md#ce-covering-arithmetic-segments-with-the-same-step) gives the matching upper bound (398) for (259) and the step-count test (400)–(401) for independent shifts. On BF moduli the chosen within-row pairs cannot pay across heights. Test other index distances first, then bound the residual matching. A uniform strict saving remains open. [Checks](../erdos142-step-runs/check.py).

**Independent row shifts.** [CD](ERDOS_142.md#cd-independent-parity-shifts-in-the-two-rows) proves (390)–(395). For $k\ge5$ five entries recover both shifts and the height. Under B1, either more than half the shifts require large ordinary covers or the array forces order at least $M^3\delta g$ distinct five-entry prefixes. For $k=4$ the corresponding lower bound is of order $M^2\delta g$. Test the first alternative by bounding ordinary covers and the second by counting extensions with the common step in (392). Neither exclusion is established. [Finite checks](../erdos142-independent-shifts/check.py).

**Counting full words without a modulus.** [CC](ERDOS_142.md#cc-a-larger-translation-array-for-counting-actual-progressions) proves (385)–(389). Under the B1 gap and the density condition of CC.3 one can use order $n/(\log\log N)^{1+\zeta}$ tests, even repeating one height. Each test forces disjoint full words. Their consecutive triples cannot recur across tests, though pairs can. Seek an upper bound on the participating sites after removing repeated indices by (387). The combined upper bound (259) remains open. [Finite checks](../erdos142-parity-array/check.py).

**Translation arrays, (381)–(384).** [CB](ERDOS_142.md#cb-many-translations-at-each-height) separates the defects of different tests. Under the BF density and B1 gap hypotheses, for fixed $0<\eta<1/2$ and $\rho=g/n$ this gives $M\sim\rho^{-1/2+\eta}$ tests with at least $(1-o(1))\delta g/3$ paths each and globally distinct marked pairs. The tests use separate switches. To contradict the gap, seek an upper bound below $M(b-|Z|)$ in (383) by counting only triples extending to active progressions. This bound and (259) remain open. [Checks](../erdos142-shift-grid/checks.log).

**Translated switches, (376)–(380).** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) starts with one maximum and allows individual sites to move by a fixed offset. Retaining boundary constraints gives an exact test for (259) within this family. At length 12 moving 7 to 11 lowers the combined cost from six to five while all three local costs stay two. In a separate trimmed network, under the BF density and B1 gap assumptions, every prescribed height admits the original demand of index-disjoint paths for every fixed $k\ge3$. Each path marks a pair in a triple of absolute second difference $3h,5h$ or $8h$, with no marked pair repeated globally. Other sites can recur and ordinary progressions can supply marks. A uniform upper bound remains open. [Checks](../erdos142-shift-flow/README.md).

**Optimizer conflicts and (259), (370)–(375).** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) computes the best combined cost over genuine maxima between the intersection and union of two parents. Fix an ordinary projection and one proposed omission per mixed row where possible. Pay for unavoidable rows and at least one row of each incompatible pair. Minimizing over the choices gives the exact cost. Without a fixed projection, obstructions of size three are already necessary at length seven. Under the BF density and B1 gap assumptions the same-height conflicts give a fractional certificate of the original demand for $D_k<8$. The independent upper bound needed to prove (259) remains open. [Finite checks](../erdos142-conflict-cover/README.md).

**Two choices for the replacement row, (361)–(369).** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) splits new sites by parity. Under BS near equality, at least $(1-o(1))G/[4(2k-1)]$ physically disjoint witnesses are necessary, each a mixed progression or two progressions sharing a displaced site. Both progressions of a pair may be ordinary. Allowing an arbitrary split gives an exact minimum deletion formula (367) with the common sites fixed. For $k=3,4$ every odd cycle in that formula uses both a mixed progression and an ordinary progression. The compulsory single-site deletions can already exhaust the gap. A uniform upper bound on their cost together with the cycle cost remains open, as does (259). [Checks](../erdos142-parity-switch/README.md).

**Insertions into genuine price optimizers, (357)–(360).** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) considers all new progressions created by inserting external sites. If at most one omission per old progression clears them, the insertion has size at most the rank deficit $d$. Every minimal obstruction has more incident blockers than labels on every nonempty subset of its active labels. In the BU row replacement, hitting the unions of just the minimal obstructions involving a mixed progression costs at least $d_0-d$, asymptotic to $G/2$ in BS near equality. A contrary arithmetic upper bound would exclude that branch. It remains open. [Checks](../erdos142-insertion/README.md).

**Packing at every height, (351)–(356).** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) shows that a row gap $\Delta$ forces at least $\Delta/k$ disjoint mixed progressions. Choose any one eligible even site from each. A matching saturating the old sites can leave all those representatives unmatched. Under the BF.3 density estimate and B1 failure, for $k=3,4$ all $m$ prescribed heights simultaneously admit $s=\lceil\delta g/(16k)\rceil$ words each, disjoint within heights with no pair reused anywhere, even after a common deletion of size up to $\delta g/8$ containing $S_q$. The matching can vary with the height and choices. For four terms the conflict degree is at most 11 by parity. This certifies $U_s=ms$ under the gap. The independent upper bound (259) remains open. [Finite checks](../erdos142-routed/README.md).

**Restoring the old row, (344)–(350).** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) gives an exact optimization when the odd row and the shared even sites are kept. The cost of displaced old sites depends on a directed boundary. In BS near equality, every choice of even maximum and omissions forces $\gg_k g/(\log\log N)^2$ short conflicts, even for poor overlap. Different witnesses have disjoint sites on the progressions supplying their arcs and terminal constraints. The matching used to route paths is held fixed.

An upper bound of $o(G)$ on the sites needed to hit these short conflicts for one choice would exclude this branch. That bound and the larger-loss case remain open. [Finite checks](../erdos142-restoration/README.md).

**Replacing one row, (337)–(343).** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) restores a repair allowance of $G/2+o(G)$ in the BS near-equality case, where $G=2r_k(\lceil N/2\rceil)-r_k(N)$. Keep one parity row of the priced parent and use a genuine free maximum in the other. Equation (341) computes the remaining cost by optimizing omissions and bipartite matchings. Equation (343) bounds how many new sites can survive together when the previously occupied sites are retained.

A cost below the allowance at one height would give a contradiction. Finding that cost uniformly remains open. This test permits different sources in the two rows and does not establish (259) for identical copies. [Exact checks](../erdos142-asymmetric/README.md).

**Transferring the matching.** [BT, (330)–(336)](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) shows that the near-equality case of BS forces shorter lengths $M$ with fixed excess at $H(M)$ and
$$
 \liminf (\log\log M)\left(1-\frac{r_k(M)}{2r_k(\lceil M/2\rceil)}\right)
 \ge c\log 2
$$
for any fixed $0<c<\log(k/(k-1))$. The length sequence can depend on $c$. For the smaller range in BT.4, either a fixed positive halving loss occurs along a subsequence or increasingly many steps have the displayed scale of loss and every shorter optimizer in a fixed price range below two has linearly many disjoint progressions. The deficit after omissions may still exceed the allowance for (259). [Exact finite checks](../erdos142-short-transfer/README.md).

**A transition near price one.** [BS, (322)–(329)](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) adds a price to the BQ selection. If the first halving is within $o(1/L)$ of its prescribed log slope, the parent has an induced matching of size $(1-o(1))r_k(N)/(k-1)$ and the original score ratio is at least $k/(k-1)-o(1)$. This connects that branch to the matching question in F at multiplier two.

The shorter optimizer has $o(g)$ ordinary progressions at the BR price. Above the transition it has $(1-o(1))g/(k-1)$, but the size deficit after omissions is asymptotic to the whole halving allowance. The estimate leaves the larger-loss case and the strict saving in (259) open. [Finite verification](../erdos142-price-transition/README.md).

**An upper bound for the combined cover.** [BR, (317)–(321)](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) uses a shorter optimizer at price one. Its ordinary progressions are disjoint. Omitting one site per progression produces a maximum free set. A weighted matching assigns groups of mixed words to these omissions, leaving only unmatched groups to pay for. Optimizing the grouping gives the exact minimum over those free outcomes. At prices just above one, (321) bounds the possible size deficit and (320) gives a test against the halving gap.

At length eight, one choice of omissions and shared pairs costs three against a cap of four, while each height separately reaches its cap. [Finite checks](../erdos142-omission/README.md) verify all nine outcomes. This example uses test demand two. Finding a sufficiently cheap grouping at the asymptotic demand of (259) remains open.

**First halving across prices.** [BQ, (310)–(316)](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) shows that if the original score ratio reaches $a>1$ infinitely often, then for any fixed $0<c<\log a$ there are lengths retaining fixed excess at $H(N)$ with
$$
 1-\frac{r_k(N)}{2r_k(\lceil N/2\rceil)}
 \ge 1-2^{-c/\log T},\qquad \log T\sim(4k-3)\log\log N .
$$
The original B1 coefficient was $(\log a)/2$. The retained excess here depends on $c$ and can decrease as $c$ increases. The proof weights the full score curve in log price. Near equality forces a price below or at the parent cap with a fixed score excess, normalized edge penalty at least $A/(4L)$, and negligible fractions of odd-step or boundary-crossing edges. At that price both partitions have small row deficits relative to the edge penalty. The priced optimizer is distinct in role from the free source needed for (259). [Checks including price ties](../erdos142-price-integral/README.md).

**Two partitions, (303)–(309).** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) shows that the rank at $\lceil N/q\rceil$ tests all strides up to $q$. For each stride use two partitions with the same row count, starting from opposite ends. An edge internal to both has step divisible by that stride. Averaging over prime powers gives the finite comparison
$$
 q C_{v(1+r_*)/2}(\lceil N/q\rceil)\ge C_v(N),\qquad
 r_*=\min\left(1,\frac{\log\lfloor(N-1)/(k-1)\rfloor}{\log\operatorname{lcm}(1,\ldots,q)}\right)
$$
for $N\ge k$, $2\le q\le N$ and $v>0$. On BO lengths, throughout $(1+\epsilon)\log N\le q\le T$ the ratio $q r_k(\lceil N/q\rceil)/r_k(N)$ exceeds the baseline $q^{\sigma/2}$ by a relative amount $\gg_\epsilon\beta$. This forces extra loss at some halving in (309). It does not identify the first halving or prove the upper bound (259). [Exact checks](../erdos142-two-partitions/README.md).

**Joint length and price selection.** [BO, (297)–(302)](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) shows that failure of A1 would give a halving gap of order at least $1/\log\log N$ and a genuine optimizer at a supporting price $v\le H(N)^{1+o(1)}$ on the same interval. If the loss $1-r_k(N)/(2r_k(\lceil N/2\rceil))$ is $O(1/\log\log N)$, each parity row and each consecutive half must contain a positive fraction of its progressions. At the smallest slope in (300), almost every progression has even step and stays in one consecutive half.

The proof prices each restricted row according to its shares of sites and edges. Keeping the full price function gives the logarithmic penalty (299) for sparse rows. The parent price may exceed $H(N)$. The free half-set in (259) is a different optimizer. The required upper bound remains open. [Finite checks](../erdos142-joint-rows/README.md).

**29 December · Simultaneous row bounds.** [BN, (289)–(296)](ERDOS_142.md#bn-restarting-b1-at-a-short-row) proves a selection theorem under failure of A1. For any fixed $0<b<1$ there would be B1 lengths retaining a fixed excess, depending on $b$, with
$$
 \min_{2\le q\le N}\sum_{i\bmod q} r_k(|I_i|)\ \ge\ (b-o(1))C_{H(N)}(N),
$$
where $I_i$ are the residue classes in $[N]$ modulo $q$. Thus a prescribed prime mean cutoff strictly below one can be excluded on a suitable selection. This gives no uniform exclusion for cutoffs approaching one.

**Proof.** Choose $1<a<1/b$ below the limsup of the score ratio. If a B1 test length has rank density below $b$ times the selected score density, partition and transfer the price to restart there with ratio greater than $a$. Every block shrinking by the mixed-prime scale increases score density by a fixed factor. The digit bound limits total logarithmic shrinkage to $O((\log\log M)^2)$ from the starting length $M$. At termination rounded subdivisions give the displayed estimate. For every fixed $\epsilon>0$ choose $b>1/(1+\epsilon)$. Either infinitely many selected ratios are at most $1+\epsilon$, or (296) forces a positive fraction of the half-set as local cover cost. Both cases remain open. [Workspace audit and exact checks](../erdos142-review-2026-12-29/README.md).

**Inequality (259) remains open.** The [switching argument, (279)–(288)](#a-combined-cover-after-switching-optimizers) shows that switching between genuine maximum sets can turn equality into a strict saving at finite test demand. The [common-deletion argument, (265)–(278)](#the-combined-cost-in-259) shows that, under the density estimate and a hypothetical B1 failure, the crossing words alone force the entire cap on selected heights. A proof of the required upper bound still has to contradict that conclusion using optimality at the same length.

**Testing (259).** [The column comparison](#testing-inequality-259-on-genuine-optimizers) gives an exact cost formula and a new restriction on all maximum half-sets under B1. The upper bound needed for a contradiction remains open.

**Odd heights.** [A matching upper bound](#an-upper-bound-at-the-prescribed-odd-heights) applies directly to (243). It improves finite examples. The quantitative estimate needed for all B1 sequences is open.

**Packing test.** [Equations (244)–(252)](#can-genuine-optimizers-support-the-rounds-in-243) show what would follow if a maximal packing stopped early. A maximum set on 15 sites supports three odd rounds. Excluding the required asymptotic packings is still open.

**27 December update.** [Packings across heights](#what-a-b1-exception-forces-across-different-heights) give a necessary condition for every B1 exception. The same pair of sites need never be reused. Under the quantitative hypothesis in AG.2 the words can also be chosen with distinct entries for every fixed $k$.

**Exact occupancy.** [The tests on actual sets](#prime-weight-from-actual-occupied-sites) give sufficient conditions for the required weight. Every exceptional sequence must satisfy the packing bounds (229) and (233). [The rank test](#exact-occupancy-and-qualifying-primes) uses a common price and shorter free ranks. The earlier numerical assignment cannot come from actual occupied sites. A different family with all affine restrictions has zero qualifying weight but excludes unrestricted competitors. [Mixed strides](#a-stronger-mixed-prime-comparison) improve the B1 constant to $4/3$, with a further saving for positive penalty fractions. For triples, (238) tests the joint residue populations across multiple moduli. The proof for all genuine optimizers remains open.

**Qualifying primes.** [One shorter score](#a-lower-bound-on-qualifying-prime-weight) can certify several disjoint prime ranges. The B1 numerical conditions still permit only $O(t)$ qualifying weight even with consistent upper bounds on child step counts. Exclusion for actual sets remains open.

**Inequality (166).** [The exact threshold](#exactly-when-a-prime-satisfies-166) characterizes each prime and gives a sufficient test using shorter free ranks. The weighted contradiction required for all B1 sequences is still missing.

**Nonflat profiles.** [The all-price comparison](#a-comparison-for-nonflat-density-profiles) rules out the earlier two-line score family. A different numerical curve passes this comparison, leaving the general exclusion open.

**Squared deviations.** [The squared window bound](#a-bound-that-survives-the-two-site-perturbation) rules out every bounded additive perturbation of the model's flat intervals. A proof for general B1 sequences remains open.

**Shared-site update.** [The window theorem](#what-shared-residue-incidences-rule-out) excludes the exact numerical rank profile in AI.2. Its conclusion is sensitive to additive errors of only two sites. The general B1 exclusion remains unproved.

**Exception count.** [The score bound](#how-tightly-b1-lengths-must-cluster) confines all fixed-excess lengths to $O(\sqrt J\log J)$ blocks among $J\le j<2J$. An explicit numerical model attains that order. Exclusion for genuine interval optimizers remains open.

**Joining update.** [The two-piece theorem](#two-piece-joining-theorem) achieves the required rate simultaneously for every length in most dyadic blocks. The proof does not control a sequence confined to the exceptional blocks.

## The target and the proposed answer

For fixed $k\ge3$, let $r_k(N)$ be the largest size of a subset of $[N]=\{0,\ldots,N-1\}$ containing no nonconstant $k$-term arithmetic progression. We seek an independently specified $f_k$ such that $r_k(N)/f_k(N)\to1$ along **all** integers.

Write $e_k(B)$ for the number of increasing progressions in $B$. Let $G=\lceil\log_2(2N)\rceil^{4(k-1)}$, $H=2^kG$, and $C_v(N)=\max_{B\subseteq[N]}(|B|-e_k(B)/v)$. The candidate in [A2](ERDOS_142.md#a-the-estimator) is
$$
 D_G=\max_{z\ge0}\left\{\sum_x z_x:
 \sum_{F}\prod_{x\in F}z_x\le G\sum_x z_x(1-z_x)\right\},
$$
where $F$ runs over the increasing progressions in the full interval.

### Finite theorem

For every $N$ and $k\ge3$, $r_k(N)\le D_G\le C_H(N)$.

**Proof.** A maximum free set supplies its indicator. Every feasible vector satisfies $\sum z_x^2\le\sum z_x$, hence $\sum z_x\le N$ by Cauchy–Schwarz. The feasible set is closed and bounded. For a feasible vector retain sites independently with probabilities $\min(1,2z_x)$. Each probability is at least $2z_x-z_x^2$. The expected size is therefore at least $\sum z_x+\sum z_x(1-z_x)$. The expected progression penalty divided by $H$ is at most $\sum_F\prod_{x\in F}z_x/G$, which by feasibility is at most $\sum z_x(1-z_x)$. Some realization scores at least $\sum z_x$. Maximizing proves the inequality.

**Missing step A1.** Prove $C_H(N)-r_k(N)=o(r_k(N))$. This would give the claimed ratio by squeezing. It is sufficient for this route. Refuting it would leave the original problem open.

## What the OpenAI result changes

[OpenAI’s arithmetic-progression manuscript](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) states $r_k(N)\le C_k N\exp(-c_k(\log N)^{\epsilon_k})$. Its [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) covers the reciprocal-sum consequence. We keep the quantitative input explicit.

[AG, equations (146)–(147)](ERDOS_142.md#ag-transferring-an-absolute-bound-to-the-score) proves a finite prime-row inequality unconditionally. Assuming the displayed external estimate, it yields
$$
 r_k(N)\le D_G\le C_H(N)\le
 2C_k N\exp\!\left[-c_k4^{-\epsilon_k}(\log N)^{\epsilon_k}\right]
$$
for all sufficiently large $N$. The proof charges each ordinary progression to primes dividing its step. Primes greater than $\sqrt N$ charge a given step at most once. This upper bound leaves the ratio $C_H/r_k$ undetermined.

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

## The combined cost in (259)

**Partial result.** [BF](ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion) removes all internal words for a large family of heights. [BG](ERDOS_142.md#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) strengthens the necessary packing. [BH](ERDOS_142.md#bh-the-exact-saving-from-sharing-deletions) computes exactly how much two separate covers can save by sharing sites and pairs. We use the research plan’s separation of finite identities, external estimates and the asymptotic claim.

**One common deletion.** Put $L=\log\log N$, $n=\lceil N/2\rceil$, $g=r_k(n)$ and $s=\lceil\delta g/(16k)\rceil$. Under AG.2, or the triple estimate in AY.4, fix $m=\lceil\exp(L^\gamma)\rceil$ for sufficiently large fixed $\gamma$ and $Q=\lfloor n/(4mL^{1+\zeta})\rfloor$. For any maximum free $A\subseteq[n]$ we can choose an odd $q\in[Q,2Q)$ coprime to $(k-1)!$ and delete $o(\delta g)$ sites so that the survivors have distinct residues modulo $q$. Indeed, averaging over such $q$, at most $O_k(g^2n/Q^2)$ sites participate in collisions, by counting the possible quotients $|x-z|/q$. The strengthened deletion (265) also enforces (240).

At heights $q,3q,\ldots,(2m-1)q$ only crossing words survive. Fix two sites and orient a word to put the first chosen site before the second. Their index distance fixes the modular step. For distance at least two, three consecutive sites between them are fixed by injectivity and determine the height. For distance one, extension to the left or right gives at most two heights. **A pair can therefore occur at at most $k$ heights.**

Write $\tau_h$ for the minimum site cover at height $h$ and $U_s$ for the minimum combined left side of (259). Replace each paid pair by an endpoint at each height where it occurs. With $\epsilon=1$ and $D=k$ the target is $U_s<ms$, and
$$
 \sum_h\min(s,\tau_h/k)\ \le U_s\le\ \sum_h\min(s,\tau_h).
$$
If any $\tau_h<ks$, we can additionally delete that cover from the common source within the budget, making one height empty and proving the strict bound on the resulting instance. Conversely $U_s<ms$ already forces some $\tau_h<ks$ on the tested source. Under the B1 gap, however, deletion from both rows gives $\tau_h\ge(1-o(1))\delta g$ and hence $U_s=ms$. This is a necessary consequence of the assumed failure. To reach a contradiction we still need an independent upper estimate on the realized crossing words.

**Stronger packing requirement.** On a suitable subprogression of $\lfloor m^{1/4}\rfloor$ heights a hypothetical B1 exception has $s$ disjoint words at **every height**, without reusing a pair anywhere. Starting from $2s$ words per height, count conflicts by (266). A random subprogression from the family in BG.1 has only $o(s)$ conflicts in expectation. Remove one word per conflict on a suitable choice.

**When both kinds of words occur.** At fixed retained heights $J$, let $b_I,b_X$ be the costs of covering the internal and crossing words separately. Let $e_I(T),e_X(T)$ be the additional costs of requiring both covers to include the same set $T$ of shared resources, each charged in full on both sides. Taking unions and then intersections gives the exact identity
$$
 B(J)=b_I+b_X-\max_T(|T|-e_I(T)-e_X(T)).
$$
A maximum triple-free set on 19 sites, $\{0,1,4,5,11,12,15,16\}$, has separate costs four and five at heights $3,9,15$ in $[38]$. The combined optimum is eight. Fixing either side at its separate minimum costs nine. At **test demand three**, only all three heights together beat the cap. At demand one the bound is saturated. The [integer verification](../erdos142-combined-259/witness.py) checks maximal size and every one of the 1,024 choices of shared resources. This finite example does not prove (259) at the B1 scale.

The [second exact calculation](../erdos142-combined-259/exact.log) gives a maximum set of length 35 for which the first unit of saving requires eight shared choices. Testing only smaller exchanges misses the saving there.

**Which pairs can be shared?** [BI](ERDOS_142.md#bi-which-crossing-words-can-share-a-pair) proves that the index distances of a common pair at different heights must be coprime. Otherwise the modular subdivisions coincide, and an odd index stride recovers the height on at least one side. With the stronger modulus choice in BI, three shared sites would give proportional index triples by a small determinant. The common reduced denominator would contradict coprimality. Thus different heights can share at most two sites. Equation (278) tests the remaining words after site deletions by charging each global pair at most $\binom{k}{2}$ labelled supports.

## Testing inequality (259) on genuine optimizers

**Partial result.** [BE, equations (260)–(264)](ERDOS_142.md#be-testing-259-by-residue-classes) separates the exact cost from the estimate still needed. Let $m$ count the heights and $\theta=\min(1,(12k-\epsilon)/D)$. On any subset $J$ of the heights let $B(J)$ be the least cost of covering every word by paying once for a global pair or once for a site at a specific height. By (253) the minimum left side of (259) is exactly
$$
 \min_{J\subseteq H}\{s(m-|J|)+B(J)\}.
$$
This follows by deciding at each height whether to pay the cap $s$ or cover all residual words. Pairs active at just one height can be replaced by one endpoint there.

At heights $h=qt$ for fixed odd $q$, the source coordinates of each word form a progression modulo $q$. Constant-residue words are shorter instances at the same $t$ in each column, with the exact clipping in BE.2. If their costs are $B_i(J)$ and the cost of the remaining words is $B_*(J)$, then
$$
 \sum_i B_i(J)\le B(J)\le \sum_i B_i(J)+B_*(J).
$$
Thus the upper sum below $s(|J|-(1-\theta)m)$ proves (259). Separate solutions can overcharge shared sites, as the example at $N=19$ shows.

**A restriction on every B1 exception.** Let $e_q(A)$ be the fewest sites one must delete from a maximum half-set $A$ to leave occupied residues containing no modular $k$-term progression of nonzero step. Write $L=\log\log N$. In any $W$ consecutive dyadic levels within $[L^6,n/L^6]$, choose a level uniformly and then an odd modulus uniformly in that level. For fixed $0<\eta<1$,
$$
 \Pr_q\{\exists\text{ maximum }A:\ e_q(A)<(1-\eta)\delta g\}
 \ll_{k,\eta}\frac{1}{\delta\sqrt W}.
$$
This tends to zero if $W/L^2\to\infty$. At each good modulus every maximum half-set therefore supports at least $(1-\eta)\delta g/k$ disjoint modular witnesses.

**Proof outline.** Each retained class contributes at most $r_k(\lceil n/q\rceil)$ sites. Populate those same classes independently in the parent with $r_k(\lfloor N/q\rfloor)$ sites each. Modular freeness prevents crossings. A small $e_q(A)$ would force a proportional rank loss at this shorter scale by B1. The transitions $q\mapsto2q\pm1$ preserve the uniform distribution on odd integers in successive levels. The rank losses telescope along these paths, with summable rounding errors. The density estimate (152) bounds their total by $O(\sqrt W)$, giving (264).

**Remaining gap.** Modular witnesses need not lift to actual mixed progressions at a prescribed odd height. The argument excludes cheap restriction to modular free residues on most of these moduli. It does not prove the required upper bound on the combined cost, so (259) and the general B1 exclusion remain open.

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

## Can genuine optimizers support the rounds in (243)?

**Partial result.** [BB, (244)–(248)](ERDOS_142.md#bb-pair-covers-and-the-cost-of-stopping-the-rounds) gives a finite upper bound and an inverse statement. [BC, (249)–(252)](ERDOS_142.md#bc-what-optimality-alone-forces-for-three-terms) shows why the prescribed odd height matters. We follow the method described in BA of separating exact constraints from quantitative losses.

Let $s=\lceil\delta g/(16k)\rceil$ and let $\tau_h$ count the fewest source sites meeting every remaining mixed word at height $h$. A round chooses $s$ disjoint supports. If $I$ is the set of heights in any maximal collection of rounds with no repeated pair, then
$$
 \sum_{h\notin I}(\tau_h-k(s-1))_+
 \le \binom{k}{2}s|I|\big(2k(k-1)r_k(M)-1\big).
$$
Indeed at each unused height discard words containing an already used pair. The union of a maximal disjoint family of remaining words meets all of them and costs at most $k(s-1)$ sites. For discarded words add one endpoint per active used pair. Each such pair is active at most $2k(k-1)r_k(M)-1$ times outside the selected heights by BA.5.

Consequently if even one maximal collection stops at $o(M/r_k(M))$ rounds, then almost every good height has $\tau_h\le k(s-1)+o(s)$. Delete this cover from both rows. Counting the two source deletion allowances of $\delta g/8$ each and the clipping loss gives
$$
 2g-r_k(N)\le(5/8+o(1))\delta g,
$$
contradicting the B1 lower bound $2\delta g$. **Early termination is the unproved premise.** The bound in (244) can certify it using site prices at each height and pair prices shared by all heights.

For triples, even without B1, a genuine maximum $A$ forces $\gg M/r_3(M)$ rounds of $\lceil g/100\rceil$ disjoint triples with one fixed multiplier $j\in\{1,2\}$ and $|x+z-2y|=jh$ under BC.1's size conditions. Indeed after small deletions the two translates $Y_h,Y_h+h$ are disjoint in $[n]$. A cover of both defect families must cost at least $|Y_h|-g/2$, since deleting it from both rows leaves a free set. At least half the good heights therefore have the same multiplier with cover size at least $g/5$. Apply the preceding pair count. Only $j=1$ gives the prescribed odd lift. If odd rounds are scarce at sublinear demand, (252) forces at least $(1-o(1))g$ midpoint incidences in the two directions combined.

**Finite witness.** On $[15]=\{0,\ldots,14\}$ the set $\{0,1,3,4,9,10,12,13\}$ is maximum triple-free. At $N=30$ the following supports give actual mixed triples of $2A$ and $2A+h$ after clipping. Entries in a support are listed in numerical order, with no prescribed midpoint role.

| Odd height | First support | Second support |
|---|---|---|
| 3 | 1, 4, 10 | 0, 3, 9 |
| 5 | 0, 4, 13 | 1, 9, 12 |
| 7 | 9, 10, 13 | 3, 4, 12 |

All 18 pairs are distinct. The [enumeration](../erdos142-paircover-2026-12-27/check.py) verifies maximal size and the lifts. This example concerns the finite incidence requirements alone. It supplies no B1 sequence and no asymptotic upper bound.

## What a B1 exception forces across different heights

**27 December 2026.** [BA, equations (239)–(243)](ERDOS_142.md#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) applies the separation of exact constraints and quantitative losses illustrated in [OpenAI’s research summary, §§31 and 38](https://github.com/openai/math/blob/main/reasoning_traces/quasipolynomial-arithmetic-progressions.pdf). The deduction here concerns #142.

Fix $k\ge3$ and an original B1 length $N$. Let $n=\lceil N/2\rceil$, $g=r_k(n)$ and $\delta=1-2^{-\sigma}$ with B1’s exponent. Then $2g-r_k(N)\ge2\delta g$ and $\delta\gg1/\log\log N$. Fix any maximum free set $A$ on $[n]$. Choose any arithmetic progression of $M$ odd heights in
$$
                  1\le h\le n/(\log\log N)^{1+\zeta}
$$
for fixed $\zeta>0$. One can select $\gg_k M/r_k(M)$ different heights. Each selected height has at least $\lceil\delta g/(16k)\rceil$ words on $A$ whose second differences alternate between $h$ and $-h$. Their supports are disjoint within each height. **No pair of distinct sites is used twice across the entire selection.** The conclusion survives any one common deletion of at most $\delta g/8$ sites. This version allows repeated entries within a word.

**Proof.** Interleave $2A$ and $2A+h$ as in AZ.4. A maximal packing that is too small would let us delete its source sites from both copies, leaving a free set larger than $r_k(N)$ even after clipping. Each word has the form $y_i=y_0+i d+h u_i$ with $u_0=u_1=0$ and $u$ having alternating second differences $\pm1$. Fix two distinct sites and their positions. Some other coordinate varies with nonzero slope in $h$, since $u$ is not affine. Its integral values form an arithmetic progression of at most $M$ terms, of which at most $r_k(M)$ belong to $A$. Thus a fixed pair occurs in at most $2k(k-1)r_k(M)$ candidate words across heights. Greedy selection from twice the requested number per height proves the claim.

**What the quantitative input adds.** Assume the manuscript estimate in AG.2, $r_k(M)/M\le C_k\exp(-c_k(\log M)^{\varepsilon_k})$. For $M\ge\exp((\log\log N)^\gamma)$ with $\gamma>1/\varepsilon_k$, the number of selected heights exceeds every fixed power of $\log N$ eventually. Each word can now be required to have **$k$ distinct entries**. For any fixed $D>0$, every relation $\sum_i\lambda_i y_i=0$ with integer coefficients $|\lambda_i|\le(\log N)^D$ and $\sum_i\lambda_i=0$ must satisfy $\sum_i i\lambda_i=\sum_i u_i\lambda_i=0$. These are exactly the relations forced by the pattern.

The key is to remove sites separated by a nonzero rational multiple $ah/b$ with bounded numerator and denominator. Equation (239) controls the total deletion cost averaged over heights. Equation (241) also extends the distinct-site obstruction for the prime test (227) to every fixed $k$. The [finite checks](../erdos142-heights-2026-12-27/checks.log) cover the arithmetic and small examples. They do not prove the asymptotic comparison.

**Remaining gap.** The available pair budget still allows this many rounds. Neither the estimate above nor the disjointness argument forces the low repair cost needed for the prime-weight contradiction. A1 and the requested all-length asymptotic remain open.

## Two-piece joining theorem

Write $n=\lceil N/2\rceil$, $u=r_k(n)$, $r=r_k(N)$. For free $A\subset[0,n)$ and $B\subset[n,N)$ let $\tau$ be the fewest sites of their union meeting every progression that crosses the split.

### Exact cost at every length

$$
 J_k(N):=\min_{A,B}\big((u-|A|)+(u-|B|)+\tau\big)=2u-r.
$$

**Proof.** Deleting a crossing cover leaves a free set, so $|A|+|B|-\tau\le r$. Splitting a maximum free set of $[N]$ attains equality with $\tau=0$. The right half is shorter by one for odd $N$, and its deficit already includes that loss. In particular
$$
 \log(1+J_k(N)/r)=
 \log\frac{\rho_k(n)}{\rho_k(N)}+\log(2n/N),\qquad
 0\le\log(2n/N)\le1/N .
$$
Since $0\le J_k(N)/r\le1$, the requested small joining cost is equivalent to the B2 halving estimate. The identity alone gives no upper bound of the required order.

**Why both halves must be allowed to change.** At $k=5,N=15$ the ranks of the two halves are 7 and 6, and the full rank is 12. The minimum cost is 2. Requiring each piece to be maximum raises the cost to 3. [AH.2 gives the complete case check](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces).

### Uniform construction on most scales

**Theorem.** For large integer $J$, among $J\le j<2J$ at most $O(\sqrt J\,(\log J)^2\log\log J)$ indices need to be excluded. For every other $j$ and **every** integer $2^j\le N<2^{j+1}$ there are free pieces with no crossing progressions and
$$
 (u-|A|)+(u-|B|)=O\!\left(\frac{r}{(\log\log N)^2}\right).
$$

**Proof.** Put $d_i=r_k(2^i)/2^i$ and $h=\lceil3\log_2\log J\rceil$. Take one maximum free set of length $b=2^{j+h}$. Divide its interval into blocks of length $N$ with a possible shorter last block. Translate the fullest block to zero, pad with empty sites, and split at $n$. Its size satisfies $s\ge Nd_{j+h}/(1+N/b)$. Both pieces together remain free. Partitioning the half interval into blocks of length at most $a=2^{j-h}$ gives $u\le(n+a)d_{j-h}$. Therefore
$$
 \frac{2u-s}{r}
 \le (1+1/N+2^{1-h})(1+2^{1-h})\frac{d_{j-h}}{d_{j+h}}-1 .
$$

The $d_i$ decrease weakly by halving. The digit construction in [AH.3](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces) proves $\log(d_l/d_{l+m})\le C\sqrt m$ by copying a maximum free set into residue classes containing no nonconstant modular midpoint. Summing $\log(d_{j-h}/d_{j+h})$ counts each nonnegative consecutive log drop at most $2h$ times. The sum is at most $2Ch\sqrt{J+2h}$. Hence at most $2Ch\sqrt{J+2h}(\log J)^2$ indices exceed $(\log J)^{-2}$. Elsewhere the displayed bound gives the result since $2^{-h}\le(\log J)^{-3}$ and $\log\log N=\log J+O(1)$.

### How tightly B1 lengths must cluster

**Result.** The earlier AH.4 bound can be sharpened. Fix $k\ge3$ and $\delta>0$. Among $J\le j<2J$, at most
$$
                   O_{k,\delta}(\sqrt J\log J)
$$
blocks $[2^j,2^{j+1})$ contain even one $N$ with $C_{H(N)}(N)\ge(1+\delta)r_k(N)$. They can be covered by $O_{k,\delta}(\sqrt J)$ intervals of $O_k(\log J)$ consecutive block indices. This applies both to original excesses and to B1 selected lengths by taking $1+\delta<\sqrt{a_0}$.

**Proof.** Let $X_j$ be the largest log score ratio in block $j$. Take $P=J^{4k-2}$, $h=\lceil2\log_2 J\rceil$, $w=h+\lceil\log_2 P\rceil$. Apply (146) using all primes up to $P$. There are $\gg P/\log P$ primes by AG.2, each step has at most $2J$ distinct prime divisors, and $H(N)=O_k(J^{4k-4})$. The progression term is therefore nonpositive for large $J$. Partition each shorter interval into pieces of length at most $2^{j-w}$ and the interval of length $2^{j+h}$ into pieces of length at most $N$. The two rounding factors are each at most $1+2^{1-h}$, giving
$$
 X_j\le\log(d_{j-w}/d_{j+h})+2^{2-h}.
$$
Each consecutive drop appears at most $h+w$ times. Equation (152) bounds their total over the union by $O(\sqrt J)$. Thus $\sum X_j=O_k(\sqrt J\log J)$, and each counted block contributes at least $\log(1+\delta)$. If indices are separated by at least $h+w$, their drops are disjoint and each contributes at least $\tfrac12\log(1+\delta)$ for large $J$. Taking a maximal such subfamily proves the covering assertion.

**Why this still allows every selected length to be exceptional.** B1 itself forces, along its selected sequence,
$$
 \liminf(\log\log N)\frac{J_k(N)}{r_k(N)}
 \ge\frac{\log a_0\,\log2}{2(4k-3)}>0 .
$$
By (154), every sufficiently late selected length must therefore lie in a discarded block. Proving that this cannot happen would exclude the assumed unbounded fixed-excess sequence and establish A1. A vanishing proportion of exceptional blocks is compatible with this concentration.

**Test of the method.** [AI.2–AI.3](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) construct an artificial integer rank and score model attaining $\Omega(\sqrt J\log J)$ selected blocks. It obeys the stated subadditivity and product tests, uses one integer step profile for every aggregate row test, and makes the displayed B1 minimization select the starting length itself on those blocks. This shows that those numerical conditions alone cannot prove the desired exclusion. The following result shows why the exact rank profile cannot come from actual subsets.

## What shared residue incidences rule out

**Finite theorem.** Let $F$ be a maximum free subset of $[N]$, $m=|F|$, $\delta=m/N$. For integers $Q,\ell\ge1$ with $4Q\ell<N$ put
$$
 D=(r_k(\ell)-\delta\ell)_+,\qquad
 E=\max_{\ell\le t<2\ell}(r_k(t)-\delta t)_+ .
$$
Then
$$
 \boxed{(m-4Q\ell)_+\big(1-r_k(Q)/Q\big)\le ND+\ell(Q+1)E.}
$$

**Proof.** Fix an occupied site $x$ at least $2Q\ell$ places from the ends. The indices $1\le q\le Q$ for which $x+q\ell\in F$ are free, since an index progression would give an actual progression in $F$. Thus at least $Q-r_k(Q)$ translates are missing for each such $x$.

Fix $q$ and consider consecutive windows of length $\ell$ in each row modulo $q$. If $x+q\ell$ is missing, moving the window starting at $x$ forward one position loses one point. The new window is at least one below rank. Distinct starting sites charge distinct windows at this stride.

To count the deficits, partition each row with a prefix of length $\ell+a$, full middle windows, and a suffix of length between $\ell$ and $2\ell-1$. As $a$ runs from $0$ through $\ell-1$, every charged window occurs exactly once. In one partition with $z$ middle windows the two ends in each row exceed their combined density allowance by at most $2E$. The total middle deficit is at most $zD+2qE$ since the whole set has density $\delta$. Sum over all phases using $z\le N/\ell$, then over $q$, and divide by $Q$. This proves the inequality. [AJ.1](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) also gives the correction terms for a set containing progressions, retaining the same original sites across strides.

**Consequence for the AI model.** Before ramp $i$, take $N=2^{i^2-1}$, $A=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$. The model prescribes $r_3(t)=\lceil\alpha t\rceil$ at $N$ and throughout $[A,4A]$. The rounding argument in AJ.2 finds $\ell\in[A,2A]$ with $D\le\alpha/4$, while $E\le1$. Use $Q=9$ and $r_3(9)\le6$ from three disjoint triples. The theorem forces $\alpha N\le264\ell$, contradicting $\alpha N/\ell\to\infty$. Thus these exact large-length rank prescriptions cannot occur for actual progression-free sets.

**Why the exceptional blocks remain possible under this test.** B1 requires no exact rounded plateau. In AJ.3, raising the artificial ranks by at most two sites preserves the model's fixed excess and selected blocks while making $ND\ge m$ in the free-set inequality. This modified numerical profile has no claimed realization by actual sets. The argument eliminates the original profile but does not exclude an unbounded B1 sequence.

## A bound that survives the two-site perturbation

**Theorem.** Let $K,L\ge1$ be integers, $Q=4K$ and $N\ge4Q^2(L+K)$. Take $F(t)=r_k(t)$ and $a=1$, or $F(t)=C_v(t)$ and $a=1-1/k$ at one fixed price $v>0$. If $\delta=F(N)/N\le a/2$, then
$$
 \boxed{\displaystyle
 \left(\max_{L\le t\le N}\big[F(t)-\delta t\big]\right)^2
       \ge Q\delta(a-\delta)/192 .}
$$

**Proof.** Call the maximum $E$. For the rank use the indicator $u$ of a maximum free set. For the score give each occupied site of an optimizer weight $1-\deg(x)/(kv)$ and all other sites zero. One-site deletion gives $\deg(x)\le v$. In either case the weights sum to $F(N)$, their nonzero values are at least $a$, and their sum on any progression of length $t$ is at most $F(t)$. In the score case all internal progressions are fully charged. Thus $f=u-\delta$ has zero total and every progression of length at least $L$ has sum at most $E$.

Restrict $f$ to $[QL,N-QL)$, extending by zero to obtain $g$. For the sums of $g$ on all length-$K$ windows at strides $1\le q\le Q$, denote the sum of squares by $\mathcal W$. [AK.1 gives the full counting argument](ERDOS_142.md#ak-squared-window-deviations-overcome-bounded-additive-errors) for
$$
 \frac{K^2}{2}\sum_x g(x)^2\le\mathcal W\le3NQE^2 .
$$
For the lower bound each Fourier frequency has a stride with all $K$ phases in a quarter circle. For the upper bound group starts in each residue row modulo $L+K$ in row coordinates. The gaps between selected windows have at least $L$ positions. Complementary gaps bound the negative excesses, while overlapping intervals bound the positive ones. Both totals are at most $E$ minus the full row sum. Squaring before combining rows preserves the gain missing in AJ.

Put $V=\delta(a-\delta)$. The inequality $u^2\ge au$ and the upper bounds on the two trimmed ends give $\sum g^2\ge3NV/4-2E$. If $E\le NV/8$, inserting $\sum g^2\ge NV/2$ proves the theorem. Otherwise $E^2>N^2V^2/64\ge QV/192$ since $NV\ge1/3$ and $N\ge Q$.

**What this excludes.** For $N=2^{i^2-1}$, $L=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$, suppose $|r_3(t)-\alpha t|\le B_i$ throughout $[L,N]$. Then $E\le2B_i$. Taking $K=\lfloor2^{i/2}/32\rfloor$ forces $B_i\gg2^{15i/64}$ by AK.3. The perturbed ranks of AJ.3 have $B_i\le3$, so they cannot be genuine ranks. The same proof rules out every fixed additive tolerance on these intervals.

**Why this does not exclude every B1 sequence.** B1 itself gives $E\gg r_k(N)/\log\log N$ at a selected length by testing $t=\lceil N/2\rceil$. That already exceeds the scale required here, which is at most $O(N^{1/6})$. The contradiction above uses a long flat interval *before* the selected length. B1 does not force one. AK.4 also gives a numerical rank profile with a growing additive correction that passes the displayed rank inequality and retains the B1 selection gaps. No actual sets realizing that profile are known from this work.

## A comparison for nonflat density profiles

**Theorem.** Fix $N\ge k\ge3$, $H>1$ and a price reduction factor $t\ge1$. Let $n_{qi}$ be the lengths of the residue rows modulo $q$ in $[N]$. Set
$$
 D_q=\max_{1\le v\le H}
 \left(C_v(N)-\sum_{i=0}^{q-1}C_{v/t}(n_{qi})\right)_+,\qquad
 \Delta=C_H(N)-r_k(N).
$$
For every choice of nonnegative weights $\lambda_q$ on $2\le q\le N$,
$$
 \boxed{\sum_q\lambda_q D_q\le t\Delta
 \max_{1\le d\le\lfloor(N-1)/(k-1)\rfloor}\sum_{q\mid d,\ q\ge2}\lambda_q .}
$$
No density regularity is assumed. The maximizing price may differ for every modulus.

**Proof.** Take a common price subdivision including the maxima and all breakpoints of the score curves, which are piecewise affine in reciprocal price. On each segment $[v_-,v_+]$ use one full-interval optimizer for every modulus. Let $m,e$ be its size and progression count, and $e_q$ the count with step divisible by $q$. The sum of row scores at price $v_+/t$ is at least $m-t e_q/v_+$. A positive gap at $v_+$ therefore requires $e<t e_q$. The row sum is nondecreasing with price, so the increase of the positive gap is at most $t e_q(1/v_- - 1/v_+)$. If the gap ends at zero the same bound is immediate.

All gaps start at zero by restriction of a free maximum. Sum up to each maximizing price and extend the nonnegative bounds to the full subdivision. On each segment a progression with step $d$ incurs weight at most the displayed maximum. The increments $e(1/v_- - 1/v_+)$ telescope to $\Delta$. This proves the theorem.

**What it forces at B1 lengths.** Choose prime weights $\log p$. The maximum divisor weight is at most $\log N$. For $\Delta>0$, at most $2t\log N/(\eta\log P)$ primes in $[\sqrt P,P]$ can have $D_p>\eta\Delta$. On every other prime the shorter scores must recover the full score up to $\eta\Delta$ at **all** prices simultaneously. If the shorter free ranks account for at most $(1-2\eta)\Delta$ of the gain above $r_k(N)$, the row scores must still exceed their free ranks by at least $\eta\Delta$ in total at price $H/t$.

**What this rules out.** [AL.3](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) excludes the AI step assignment at its selected ramp lengths by the parity test $e<2e_2$. A separate test at later lengths rules out the entire two-line score family attached to the nonflat AK.4 ranks independently of step assignments. The later lengths are not assumed to be B1 minimizers.

**What remains open.** AL.4 retains the same numerical ranks and B1 selection gaps but changes the score curve. It passes the boxed comparison for every choice of weights and reduction factor at large lengths. No common set realizing that curve has been constructed. The missing step is to show that genuine optimizers on every hypothetical B1 sequence violate a necessary condition, for example by forcing the weighted shortfalls in (166). The present theorem bounds those shortfalls from above.

## Exactly when a prime satisfies (166)

**Status.** The individual-prime question has an exact answer. The requested contradiction for an entire prime family remains open.

Fix $U=C_H(N)$, $r=r_k(N)$, $\Delta=U-r>0$, $0<\eta<1$, $c=\eta\Delta$ and $t\ge1$. Let $R_p$ be the sum of the free ranks of the actual residue rows modulo $p$. Inequality (166) asks for some $1\le v\le H$ with
$$
             \sum_i C_{v/t}(n_{pi})<C_v(N)-c .
$$
This is impossible if $R_p\ge U-c$. Otherwise let $g_j$ be the minimum number of ordinary progressions on $j$ sites, and $h_j$ the minimum number internal to the rows on $j$ sites. For either table write $L_b(z)=\max_{j:b_j>0}(j-z)/b_j$. Then (166) holds exactly when
$$
 t\,\theta_p(\eta)>1,\qquad
 \theta_p(\eta)=\max_{R_p\le z\le U-c}
                   \frac{L_g(z+c)}{L_h(z)} .
$$
Set $\theta_p=0$ in the impossible case.

**Proof.** A score above free rank equals $z+c$ at reciprocal price $L_g(z+c)$ by solving all the affine score inequalities. For $z>R_p$ the row sum is strictly below $z$ precisely when its reciprocal price exceeds $L_h(z)$. This gives the test in both directions. A strict ratio at the left endpoint persists immediately to its right by continuity. On each common linearity interval the ratio lies between its endpoint ratios, so a finite check suffices.

**A sufficient condition using only free ranks and the full score.** If
$$
 R_p<U-c,\qquad t>H\left(\frac{R_p}{U-c}\right)^{k-1},
$$
then (166) holds at $v=H$. Indeed, set $z=U-c$ and retain sites of an internal-edge minimizer independently with probability $s=R_p/z$. Deletion of one point per surviving internal edge gives $sj-s^k h_j\le R_p=sz$. Thus $L_h(z)\le s^{k-1}$ and $L_g(U)=1/H$, proving the strict comparison.

**A genuine example.** For triples in $[5]$ at $H=524288$, take $p=2,t=10,\eta=1/2$. The full and row scores are $\max(4,5-4/v)$ and $\max(4,5-10/v)$. The gap at $v=10$ is $3/5>\Delta/2$. The gap at $H$ is only $6/H<\Delta/2$. Testing the endpoint alone can miss a qualifying prime.

**The remaining quantifier.** To obtain the requested contradiction, B1 would have to force primes with $\theta_p(\eta)>1/t$ of total log weight greater than $t\log N/\eta$. The preceding all-price theorem forbids that weight at every genuine finite instance. A single qualifying prime cannot resolve the conflict. [AM.4–AM.5](ERDOS_142.md#am-an-exact-threshold-for-166) also prove the simultaneous bound
$$
 \sum_p(\log p)\int_0^1\theta_p(\eta)\,d\eta\le\log N
$$
and derive the rank-only inequality (171). B1 supplies lower bounds on shorter densities, while the sufficient condition above needs upper control of the shorter ranks. That implication is missing.

## A lower bound on qualifying prime weight

**Conditional result.** Fix the same $t,\eta$ for all primes. Write $W$ for their qualifying log weight. A single shorter length $n\ge2$ suffices if, writing $Q=N/n$, we can prove
$$
 (1+\epsilon)Q C_{v/t}(n)<C_v(N)-\eta\Delta
$$
for some $1\le v\le H$ and fixed $0<\epsilon<1$, with $Q$ sufficiently large relative to $t\log N/\eta$. More precisely, as $Q\to\infty$,
$$
 W\ge\left[\epsilon\left(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}\frac1j\right)+o(1)\right]Q.
$$

**Proof.** Split each residue row into at most $\lceil Q/p\rceil$ pieces of length at most $n$. Ignoring edges between pieces gives a row sum at most $p\lceil Q/p\rceil C_{v/t}(n)$. All primes up to $\epsilon Q$ qualify. So do those in each interval $(Q/j,(1+\epsilon)Q/j]$ for the indicated $j$. These ranges are disjoint. Summing their log weights by the prime number theorem gives the bound. See [AN.1](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) for the finite form and the precise contradiction threshold.

**Why B1 has not supplied this witness.** At $v=t=H$ the test needs an upper bound on the shorter free density. At smaller $t$ it needs an upper bound on the shorter score. B1's density gains alone supply neither.

**A stronger obstruction.** [AN.2–AN.3](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) construct a numerical triples model with the B1 excess and minimizer. Each option has integer counts $a_s$ by step, decreasing in $s$. At every subdivision the child counts at step $s$ sum to at most the parent count at step $qs$, and the child sizes cover the parent size. Thus for cost $e=\sum_s a_s$ the internal cost satisfies $e_q=\sum_s a_{qs}\le e/q$. Whenever $q\ge t$, the row score at $v/t$ is at least the parent score at $v$. Every qualifying prime is below $t$, so $W=O(t)$, far below the required weight. The model allows slack when subdividing. It does not realize the rows as restrictions of a common set. **The proof for genuine B1 sequences remains open.**


## Exact occupancy and qualifying primes

**Status under B1 failure.** Equation (238) gives a sufficient prime-weight test directly in the joint residue counts for triples. A separate selection gives a test from the shorter free ranks for every fixed progression length, including reduced prices above one. The rank test may certify an empty family. A restricted-family construction shows why unrestricted optimality matters.

### Prime weight from actual occupied sites

[AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) and [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) give two sufficient tests. Here is the two-row version. Take $F=C_v(N)$, $1\le v\le H$, $w=v/t$, $t\ge1$, $0<\eta<1$, $c=\eta\Delta<F$ and $0<\epsilon<1$. For $Q=2^b$, $b\ge1$, with $(1+\epsilon)Q\le N$ put $n_j=\lceil N/2^j\rceil$ and $g_j=C_w(n_j)$.

At each $j=1,\ldots,b$, take two optimizers $A,C$ on $[n_j]$, allowing $A=C$. Interleave them as $2A$ and $2C+h$ for a positive odd $h$. Delete $U\subseteq A$, $V\subseteq C$ and clip to $[n_{j-1}]$. Write $B_j$ for the number of additional sites lost in clipping and $M_j$ for the number of surviving **mixed** progressions. These alternate between the copies. In the original coordinates their second differences alternate between $h$ and $-h$. Put
$$
 l_j=\min\left\{\frac12,\,
         \frac{|U|+|V|+B_j+M_j/w}{2g_j}\right\}.
$$
Then
$$
 \sum_j-\log(1-l_j)<\log\frac{F-c}{(1+\epsilon)C_w(N)}
 \quad\Longrightarrow\quad
 W(t,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p
$$
with the sum over primes. Indeed internal edges can only disappear and the score after clipping is at most $g_{j-1}$. Inclusion also gives $g_{j-1}\ge g_j$. Thus $g_{j-1}\ge 2g_j(1-l_j)$. Multiply the bounds and split every prime row into pieces of length at most $n_b$. At a common price the contradiction threshold for this sum is $t d_v\log N/(d_v+c)$ with $d_v=e(B)/v$ for a full optimizer $B$ at $v$ and $F>r_k(N)$.

**What failure forces.** Write $F=C_H(N)$ at an original B1 length. For any fixed $\tau>0$ and $1\le w\le H$ with $C_w(N)\le(1-\tau)F$, a chain of $O_k(\log\log N)$ halvings must have one length where every pair of optimizers and every sufficiently small odd shift incur large mixed costs. Equation (233) gives the quantitative bound after deletions. At price one even the first halving works by B1.

In particular let $k=3$, $n=\lceil N/2\rceil$, $g=r_3(n)$, $L=\log\log N$. For **every** maximum free set in $[n]$ and each fixed $\zeta>0$, almost every odd $h\le n/L^{1+\zeta}$ must admit at least $(1-2^{-\sigma})g/48$ pairwise disjoint triples of distinct source sites with $|x+z-2y|=h$, where $\sigma$ is the original B1 exponent. The proof uses actual occupied sites at the ends and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353) to control repetitions. Disjointness is for each height separately.

Reflection also gives a simultaneous residue test in (235)–(236). For any fixed $0<\xi<1$, remove at most $(1-\xi)(1-2^{-\sigma})g$ sites from any such maximum to obtain $A'$. The sums $x+2y+z$ with $x,y,z\in A'$ cover every class modulo every odd $q\le n/L^{1+\zeta}$. This uses the same surviving sites for all moduli. With the smaller deletion allowance $(1-2^{-\sigma})g/4$, AZ.8 gives a stronger conclusion up to $q\le \lfloor n/L^{1+\zeta}\rfloor/(4\lceil\exp(L^{10})\rceil)$. Every class modulo each such odd $q$ contains one exact sum with at least $(1-2^{-\sigma})g/6$ disjoint representations on distinct surviving sites.

**Joint parity constraint.** For odd $q\le n/L^{1+\zeta}$ put $m_{i,0},m_{i,1}$ equal to the even and odd populations in residue $i$ of the original maximum. If $T\cup(c-T)$ is free of nonconstant modular midpoint triples, (237) forces
$$
  \sum_{i\notin T}(m_{i,0}+m_{i,1})
      +\sum_{i\in T}\min(m_{i,0},m_{i,1})
        \ge(1-o(1))(1-2^{-\sigma})g.
$$
Otherwise delete those sites and use the odd target in class $2c$ from (235). The two endpoints would be in the same class modulo $q$ and have the same parity, which is impossible. This uses the actual populations modulo $q$ and $2q$.

**Direct prime test (238).** At each halving take a maximum free source. Group its sites by parity and their joint residue vector in any finite list of odd moduli. For one positive odd $h_j$ discard types containing $D_j$ sites in total so that every remaining triple of types with opposite endpoint parities fails $x+2y+z\equiv 2(n_j-1)+h_j$ in at least one listed modulus. Let $B_j$ count sites clipped in the reflected lift. Then
$$
 r_3(N)+\sum_{j=1}^b2^{j-1}(2D_j+B_j)<\frac{C_H(N)-c}{1+\epsilon}
 \ \Longrightarrow\
 W(H,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p .
$$
Each discarded site is counted once across its congruences. At the B1 parameters in AZ.10 the weighted loss must be at least $\tau C_H(N)/2$. Proving a smaller loss for some choice on every exceptional sequence is open. In the [finite tests](../erdos142-occupancy-2026-12-26/joint.log), 146 of 804 parameter choices met the sufficient test in (238). All 162 certified prime occurrences passed direct comparison. None reached the weight needed for a contradiction.

At $N=30$ a symmetric lift produces 12 sites, the full rank. If its source must be a subset of a maximum free set at length 15, the best such lift at height one gives only ten sites. [AZ.7](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) verifies this by enumeration. The general test (230) permits a smaller starting set with its score deficit included.

The other test (227) works with **one optimizer on one shorter interval**. Its residue labels encode a list of nonzero second differences while allowing at most two label directions per ordered word. Equation (229) shows how many such words must remain after every small deletion on an exceptional sequence. Neither test supplies a cheap repair in general.

### A common price for the rank test

Suppose $C_{H(M)}(M)\ge a r_k(M)$ on an unbounded sequence, $a>1$. Fix $\nu>0$ and $1<b<a^{1/(1+\nu)}$. [AR.1–AR.3](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) give new starting lengths $M$, selected lengths $N$ and $1<v\le H(N)$ with $F=C_v(N)>\sqrt b\,r_k(N)$. This selection need not equal the original B1 minimizer. Write
$$
 T=(21/13)H(M)\log M,\quad \sigma=\frac{\log b}{2\log T},
 \quad s=\frac{\nu\log b}{\log H(M)},\quad
 n_q=\lceil N/q\rceil,\quad Q_q=N/n_q,\quad
 u_q=\frac{q r_k(n_q)}{r_k(N)} .
$$
Take $0<\xi<1-1/\sqrt b$, $\eta=\xi F/\Delta$, $\Delta=C_{H(N)}(N)-r_k(N)$, and $t\ge1$. Then **every prime** in
$$
       \mathcal P=\{p\le N:u_p<(1-\xi)
                        \min(\sqrt b,Q_p^{\sigma/2}t^{s/2})\}
$$
satisfies (166) at $v$. Their total log weight is therefore a lower bound on $W(t,\eta)$.

**Proof idea.** Select near a running maximum or limsup of the best ratio $C_w(l)/(r_k(l)w^{s_l})$ with $s_l=\nu\log b/\log H(l)$. Freeze the price cap at the smallest $H$ in the selection interval and maximize the resulting ratio times $(M/l)^\sigma/\rho_k(l)$. The two factors of inverse density give the square in
$$
 \frac{J_q(v/t)}F\le\frac{u_q^2}{Q_q^\sigma t^s}
$$
when $v/t\ge1$ and $n_q$ is inside the selection interval. At smaller prices use the free rank. Below the interval B1 already forces $u_q>\sqrt b$. These give the strict gap. The full proof checks the floor, the frozen exponent and both ends of the price range.

**Exact occupancy constraint.** Fix one optimizer at $v$. Let $a_j$ count its progressions of step $j$, $e=\sum_j a_j$, $e_q=\sum_{q\mid j}a_j$. Restricting this same set gives $J_q(v/t)\ge F+(e-t e_q)/v$. If $u_q<\sqrt b$, then $e_q>0$ and taking $t=e/e_q$ forces
$$
     \frac{e_q}{e}\ge Q_q^{\sigma/s}u_q^{-2/s}.
$$
In particular
$$
 \boxed{\displaystyle
 \sum_{\substack{p\ \mathrm{prime}\\p\le N,\ u_p<\sqrt b}}
  (\log p)Q_p^{\sigma/s}u_p^{-2/s}
 \le \sum_j (a_j/e)\log\operatorname{rad}(j)\le\log N.}
$$
Here $\operatorname{rad}(j)$ is the product of the distinct primes dividing $j$. For a nonempty certified family the common price also gives
$$
        \sum_{p\in\mathcal P}\log p <
             \frac{t\log N}{1+(k-1)\xi}.
$$
Either inequality would suffice for a contradiction if the shorter ranks forced a violation. Neither violation has been established.

**The same sites in every row.** [AR.5–AR.6](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) strengthen the inverse-power sum by choosing the price separately in every row, with gains from changing occupied sites and vacancies. Set $\Lambda_q=(Q_q/q)u_q^2 Q_q^{-\sigma}$, $t_0=\Lambda_q^{1/s}$. For $u_q<\sqrt b$ and $1<t_0<v$, equality $t_0 e_q=e$ forces every row to be optimal at $v/t_0$ and all row occupancies and costs to be equal. Away from both price endpoints, $t_0 e_q/e=1+o(1)$ forces mean absolute relative occupancy deviation $o(s)$. These are necessary conditions. The argument does not force equality.

### A stronger mixed-prime comparison

For $Q=N/n\to\infty$ and positive prices,
$$
 Q\ge\frac43\frac vw\log N
 \quad\Longrightarrow\quad C_v(N)\le(1+o(1))Q C_w(n).
$$
Thus the B1 cutoff with $v=H(N),w=1$ can use **$4/3$ in place of $21/13$**. The previous constant above also remains valid.

**Proof.** [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) constructs weighted partitions of $D$ slots, $D$ dyadic. At each position and width the covering weight is at most one. Count the first and last blocks to get total weight at most $3D/4+1/2$. The construction attains this by adding pairs of blocks around each successive dyadic center to balance the flow across cuts. Give width $h$ a prime proportional to $\log p$ in $[hQ/D,(h+1)Q/D)$. Each residue row has length at most $n$. A progression can be charged only when both ends are inside the block and its step is divisible by that prime. The disjoint bins and position capacities bound the mean charge per edge by $(4/3+o(1))\log N/Q$. The number of rows in expectation is at most $(1+o(1))Q$ with $D$ growing sufficiently slowly. Apply the row score bound and absorb the remainder by the degree inequality.

**When full optimality helps.** For polylogarithmic $Q\gg\log N$ with $Q/\log N\to\infty$, AW.4 gives actual sets that satisfy all deletion comparisons and force that constant even if a full partition can adapt to the set, with row budget $(1+o(1))Q$. They admit a profitable insertion. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) adds partial partitions through previously unused widths. Two short ends are omitted. Copying a shorter optimizer into ternary residue classes bounds the number of occupied sites lost from a genuine full optimizer. Consequently, for each fixed $\beta_0>0$ there exist $c<4/3$ and $\epsilon>0$ such that if $e/(v C_v(N))\ge\beta_0$ for a full optimizer and $Q\ge c(v/w)\log N$, then
$$
             Q C_w(n)\ge(1+\epsilon-o(1)) C_v(N).
$$
At the $4/3$ cutoff, near equality forces the penalty fraction to vanish. The gain for a positive fraction strengthens a lower bound on shorter scores. Certifying primes still requires upper bounds.

### What the occupied sites add

* [AO](ERDOS_142.md#ao-shared-occupied-runs-and-the-cost-of-a-qualifying-prime) proves $a_{js}\ge(m-j(m-a_s))_+$ and $m-a_s\ge m^2/(2e+m)$ for any nonempty $m$-site set. Split the step-$s$ rows into occupied runs. A run of length $l$ supplies $(l-(k-1)j)_+$ progressions of step $js$. Sum first over runs, then over $j$. This rules out (176) even with $o(m/H)$ changes to its size and first count at cost $O(Hm)$. [Lean checks the inequality from the occupied-site predicate](../erdos142-occupancy-2026-12-26/Occupancy.lean).
* [AQ](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) charges each strict gap to **all** full optimizers along the price curve. Writing $d_H=e(H)/H$ for the endpoint optimizer continued from the left in price, a nonempty qualifying family satisfies
$$
 W<\frac{t\log N}{4\eta}
       \left(1+\min\{1,3\eta\Delta/(d_H+\eta\Delta)\}
                     \frac{d_H}{\Delta}\right).
$$
  The endpoint term matters. The factor approaches one quarter of the old bound if $d_H=o(\Delta)$. [AQ.3](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) gives the exact cost of optimizing the rows separately.
* [AS](ERDOS_142.md#as-when-row-reoptimization-removes-a-prime-entirely) proves for triples that $N\le7q$ implies $C_v(N)\le J_q(v/q)$ for every price, using pairs with the same parity and the missing midpoints. [AU](ERDOS_142.md#au-what-full-interval-optimality-forces-at-a-cluster-boundary) excludes separated equal blocks on common spacing at least $2L$ for $v>\lfloor L/2\rfloor+1$ by inserting one site. For three-site blocks a universal periodic free replacement has mean size at most two. Even when the starts are required to be multiples of five with free labels, the mean is at most $8/3$.
* [AV](ERDOS_142.md#av-the-initial-price-range-supplies-no-primes) proves at the original B1 lengths that no witness can have score at most $r+\eta\Delta+c_0r/\log\log N$ for fixed $0<c_0<(\log a)\log 2/(2(4k-3))$. At $N=23$ the genuine triples optimizer $\{0,5,15,20\}+\{0,1,2\}$ scores 11 at price 4 against rank 9. Every shorter density is larger, but all its rows at every modulus at least two are free. No prime qualifies up to price 4. The original cap $H(23)$ is much higher.

### Why the remaining implication is substantive

[AP](ERDOS_142.md#ap-exact-row-restrictions-still-leave-a-gap) realizes the numerical B1 conditions with integer sites, exact repeated row restrictions and $W=O(t)$. [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight) goes further. It allows every affine restriction and embedding of a subset of any one permitted set. It has unit rank increments, subadditivity and infinitely many B1 minimizers with **zero qualifying primes**. At each selected length the winning set consists of separated consecutive $k$-tuples with no mixed progressions. Every row of stride at least two is free.

Both constructions restrict which sets may compete. Adding a site outside the allowed family can improve the score. They therefore isolate a limitation of the occupancy argument and do not disprove A1. **The unresolved step is to force a cheap repair in AY or AZ, enough ranks below the AR threshold, or another contradiction on every failure sequence.**

## Evidence and limits

| Item | Current scope |
|---|---|
| [AF](ERDOS_142.md#af-a-row-construction-for-every-divisor) | Under (57), the residue comparison holds at every divisor. For triples, cheapness plus small overlap forces many local incidences. The converse has not been established. |
| [Lean checks](../erdos142-fibers-2026-12-26/lean.log) | Twelve arithmetic lemmas from AF. The construction, combinatorial counts and limits have separate written proofs. |
| [AG check](../erdos142-review-2026-12-26/check.py) | 660,036 finite cases for (146) after cancellation of the price term. The range is $2\le N\le12$, $3\le k\le5$, all subsets and all nonempty prime lists. |
| [Joining checks](../erdos142-join-2026-12-26/Join.lean) | Five Lean lemmas cover the finite identity under rank hypotheses, supporting steps, the counterexample arithmetic and the cleared partition bound. [Enumeration](../erdos142-join-2026-12-26/verification.txt) covered 662,862 pairs. The scale argument is a written proof. |
| [Block checks](../erdos142-blocks-2026-12-26/Block.lean) | Six Lean lemmas cover integer telescoping and step charging. [Numerical probes](../erdos142-blocks-2026-12-26/tests.log) test the model. The asymptotic comparison and minimizer arguments are written proofs. |
| [Window checks](../erdos142-windows-2026-12-26/Windows.lean) | Nine Lean lemmas verify parts of the finite argument. [Tests](../erdos142-windows-2026-12-26/tests.log) covered 197,440 cases. The full theorem and asymptotics are written proofs. |
| [Squared deviations](../erdos142-energy-2026-12-26/Energy.lean) | Seven Lean lemmas check arithmetic components. [Window tests](../erdos142-energy-2026-12-26/tests.log) and [plateau checks](../erdos142-energy-2026-12-26/exact.log) supplement the written proof. |
| [All-price checks](../erdos142-prices-2026-12-26/Price.lean) | Six Lean lemmas verify arithmetic steps. [Exact tests](../erdos142-prices-2026-12-26/tests.log) cover 18,948 endpoint comparisons. The full argument and stress tests are written proofs. |
| [Threshold checks](../erdos142-threshold-2026-12-26/Threshold.lean) | Seven Lean arithmetic lemmas and [19,083 exact comparisons](../erdos142-threshold-2026-12-26/verify.log) supplement the written argument. |
| [Prime weight checks](../erdos142-weight-2026-12-26/verify.log) | 29,754 partition comparisons, 136 strict qualifications and 77,124 numerical step comparisons. |
| [Shared occupancy checks](ERDOS_142.md#checks-for-ao-through-az-on-26-december-2026) | Lean checks the site inequality and selected finite price arguments. The [23-site enumeration](../erdos142-occupancy-2026-12-26/v23.log) covers every subset. [Joint residue tests](../erdos142-occupancy-2026-12-26/joint.log) check the input to (238). |
| Remaining work | Prove A1 or find another route to relative error. A result for triples would answer only that case. No external review of the local deductions is claimed. |


**Unsigned recovery.** [CV](ERDOS_142.md#cv-recovery-without-signs-or-designated-middles) removes the signs, designated middles and outside coordinates from the recovery problem on a new large subset for all $k\ge3$. Given the unordered consecutive triples grouped by word and height class, (484) bounds the number of supplied site values, even when the numerical heights are unknown. Three disjoint partner pairs suffice locally and two can fail. The unresolved issue is which incidence systems genuine optimizers realize. [Checks](../erdos142-unsigned-recovery/check.py).


[CW](ERDOS_142.md#cw-recovery-from-unordered-supports) bounds assignments for fixed supports by $\exp(o(|V_*|))$ on restricted BF moduli for $k\ge4$.

[CX. Paired heights](ERDOS_142.md#cx-paired-heights) shows two possible heights per triple permit exponential ambiguity on suboptimal sources. Use genuine rank next.


































[CY](ERDOS_142.md#cy-insertion-witnesses-for-paired-heights-at-true-rank) proves (493)–(495). Exponential ambiguity among genuine triple-free maxima with fixed paired tests forces many sites with almost unanimous directions and few ordinary completions after shifting by twice the modulus. Test these even defects on the same optimizer. One exceptional maximum is still possible.

[CZ](ERDOS_142.md#cz-a-two-translate-count-for-a-single-maximum) uses the shorter-score hypothesis of BS.3 on one triple-free maximum. After negligible trimming, each admissible disjoint double translate contains at least $(4-o(1))g$ triples. At the modified cover scale a cheap odd cover would leave more than $3.32g$ even-defect witnesses. Seek an independent upper estimate on these witnesses. Neither (259) nor B1 is proved.

[DA](ERDOS_142.md#da-two-translates-for-general-lengths) extends (498) to all $k\ge4$. If only alternating words survive, (503)–(504) force many distinct shorter source progressions across heights, without a price hypothesis. A cover in (259) does not automatically ensure alternation in this different lift. Seek a bound on the nonalternating words before applying (504).

[DB](ERDOS_142.md#db-separating-the-two-lifts-by-five-consecutive-sites) proves that for $k\ge5$ a mixed five-site window in ordinary translates cannot reappear in the same order in the doubled lift. Equations (506)–(508) subtract those windows from a direct upper bound on (259). The next issue is bounding the remaining modular windows tightly enough. Four sites do not suffice.

[DC](ERDOS_142.md#dc-modular-windows-unusable-in-either-lift) subtracts windows that neither lift can realize. Equations (511)–(512) show that reversing the earlier (508) on typical BF moduli would require very close balance in each fixed odd prime modulus. This limits the earlier test, not B1. The open estimate is now on the remainder in (510).

[DD](ERDOS_142.md#dd-a-period-three-obstruction-to-510) subtracts (513) from (510) for $k\ge7$. These five-site patterns survive the four-entry test but are impossible in both lifts. Equation (515) limits the earlier bound at $s=O(g/L)$. Control of the remaining windows is open.

[DE](ERDOS_142.md#de-exact-paths-for-the-original-cost) recovers all usable doubled words from paths of source pairs for every $k\ge3$ on an injective modulus. Equation (518) reduces the exact local cost after global pair payments to splitting each run into at most two groups of starts. Test the shared payments in (519) on genuine maxima. No strict saving at the B1 demand is known.

[DF](../erdos142-odd-cut/CJ.md#df-exact-expected-local-cost-for-triples) computes the exact expected local cost after global pair payments for triples via independent sets on classes of at most two sites. The rounded bound matches 438 of 493 exact uncapped costs in the finite test. Control of the remaining gap at the B1 demand is open.

[DG](../erdos142-reverse-cuts/CK.md#dg-choosing-pair-payments-after-local-orders) proves (522)–(524). Choosing pairs after local orders permits an explicit discount for pairs assigned rows at multiple heights. On injective triples a row with a site of degree $d$ contributes a singleton winner with probability at least $1/(24576d^{3/2})$. The adaptive floor matches 471 of 493 finite uncapped optima. A genuine length-23 maximum defeats the local greedy rule without prepayments. Adding $s(m-|J|)$ to (523) bounds $U_s$ from above, but the required comparison in (259) remains open.

[DH](../erdos142-parallel-extensions/CQ.md#dh-one-site-order-across-heights) proves (525)–(526) for BF triples with $R\ge10$. A common random order saves at least a constant times $(1+d)^{-2}$ per two-site overlap among rows of local degrees at most $d$, counting all overlaps simultaneously. The proof uses the exclusion of a third modular triple on four sites. A uniform saving sufficient for (259) remains unproved.

[DI](../erdos142-phase-order/CL.md#di-a-degree-test-for-averaged-covers) proves (527) for all $k$. Sparse free examples separate averaged and optimal covers. The optimizer case remains open.

[DJ](ERDOS_142.md#dj-large-free-sources-and-the-cost-of-reusing-centers) extends DI's separation to free sources of size $n^{1-o(1)}$ on $o(\log\log N)$ selected heights. On the full BF list (531) requires many centers. The remaining question is whether genuine maxima can sustain this concentration after common deletions.

[DK](ERDOS_142.md#dk-separation-at-every-height-for-triples) extends DJ to every BF height for triples. The exact cost is negligible at the constructed demand while the averaged test fails on every nonempty fixed height subfamily. The shared centers can be deleted cheaply, and (535) quantifies the rank deficit. Test concentration after common deletions on genuine maxima.

[DL](ERDOS_142.md#dl-how-many-heights-can-a-common-deletion-clear) proves (536) for genuine sources and shows sharpness on suboptimal examples. The averaged obstruction survives any allowed common deletion on most heights at the constructed demand. A single height can still be cleared. Seek a bound on the cheapest height at genuine rank.

[DM](ERDOS_142.md#dm-a-sharp-bound-for-clearing-several-heights) improves (536) by counting shared sites once. The uniform factor in (541) is sharp on arithmetic triple systems for pair multiplicities two and three, with an upper height band for three. Seek bounds on the site counts in (540) for genuine maxima. This does not force the initial saving in (259).

DM.3 gives a genuine maximum at length eight where the successive bounds for clearing two heights fall from three sites to two to one. The last bound is exact. [All 496 finite checks](../erdos142-phase-order/shared_max.log) passed. The example uses clipping, so extending the saving to the B1 scales requires control of endpoint overlap away from the boundary.

[DN](ERDOS_142.md#dn-a-fourth-triple-forced-by-three-small-heights) proves (544)–(546) for the trimmed full BF list at $k=3$ with $3\nmid q$. A pair used at three small heights forces a fourth support avoiding it. Cubic length weights bound the total charge received by another pair by $17/27$ of its weight. The remaining task is to control short pairs, local payments and the cost of a full cover on genuine maxima. The argument does not establish (259).

[DO](ERDOS_142.md#do-sharpness-of-the-triple-factor-with-every-height-occupied) proves that the factor three in (268) is sharp even with every height occupied to arbitrarily large prescribed minimum demand. Short pairs can form closed fourth-row cycles. These examples have low rank relative to their interval. A uniform improvement needs further hypotheses such as genuine optimality or quantitative density.

[DP](ERDOS_142.md#dp-choosing-primes-to-exclude-outer-cycles) excludes all outer cycles on an admissible BF prime family for genuine triple optimizers. Parity fixes the sign in (550), and (551) charges repeated midpoint heights only once per path. Mixed cycles must be long. The remaining exits through adjacent assignments and out-of-list defects are uncontrolled, as is the initial cost needed in (259).

[DQ](ERDOS_142.md#dq-shared-sites-on-adjacent-transitions) extends the shared midpoint count to both adjacent transitions. Equations (552)–(553) exclude every constant-type cycle from equality in (268) at the selected BF primes. Mixed cycles at equality must change type at least once per $m-1$ arrows on average. Control of frequent changes, terminating paths and the initial covering cost remains open.

[DR](ERDOS_142.md#dr-local-payments-forced-on-a-genuine-optimizer) and [DS](ERDOS_142.md#ds-energy-bound-for-the-full-collision-deletion) repair the exceptional-modulus estimate using additive energy. Under B1 failure for triples, for any prescribed odd index $t<2m$, more than $g(mL\log N)^B$ moduli for every fixed $B>0$ eventually retain $n^{2-o(1)}$ rows at $tq$ after the full BF deletion. This forces (555) for minimum full covers. The modulus can depend on $t$. Simultaneous control across heights and an upper bound in (259) remain open.

[DT](ERDOS_142.md#dt-one-modulus-for-a-growing-set-of-prescribed-indices) now couples up to $(\log n)^{1/10}$ prescribed odd indices at one BF modulus under the triple B1 gap. A single representative-preserving deletion leaves $n^{3/2-o(1)}$ supports at each, forcing $n^{1/2-o(1)}$ local payments per retained index in every minimum subfamily cover. The next issue is to control overlapping site neighborhoods at the original demand. This does not prove (259).

[DU](ERDOS_142.md#du-weighted-simultaneous-covers-and-the-moved-endpoint) raises DT's simultaneous local-payment bound to $n^{1-o(1)}$ even after $mg$ global payments. The explicit fraction of the cap still vanishes. At the actual cap, (567) forces many prescribed indices to be skipped or to rely on centers and stationary endpoints. The unresolved step is to control how those sites also serve other rows, or to obtain an independent cheap cover for (259).

[DV](ERDOS_142.md#dv-exchanging-endpoints-across-moduli) reaches the entire BF list under the triple B1 gap. For almost every admissible modulus one representative-preserving deletion leaves at least $n^{13/10-o(1)}$ supports per height outside each of up to $n^{1/4}$ prescribed site sets of size $s$ per index. Equation (569) quantifies the price of allowing sets to vary across moduli. The next question is whether actual low-cost covers can be restricted to such collections or forced to vary less than $b^2/n$ on average. The unrestricted (259) remains open.

[DW](ERDOS_142.md#dw-sites-chosen-after-the-modulus) allows up to $n^{1-\epsilon}$ prescribed site sets per index plus $\lfloor\eta H/100\rfloor=n^{1-o(1)}$ arbitrary sites chosen after the modulus and the common deletion. A bounded-degree family still leaves $\eta H/84$ disjoint supports after $mg$ global payments. This rules out covers close to the prescribed sets under the triple B1 gap. The allowed distance is $o(s)$, leaving unrestricted (259) open.

[DX](ERDOS_142.md#dx-a-variance-test-for-unrestricted-local-choices) gives a necessary variance threshold for arbitrary local masks of size $s$ with the original BF deletion. A cheap retained height throughout a polynomial-size subfamily at one index requires (577) for every choice of disjoint input lists. The centered overlap sum (578) isolates the unknown correlation. This is a lower test and does not give the upper bound (259).

### Full eight- and nine-term lists

[FP](ERDOS_142.md#fp-balancing-lost-cover-capacity-across-heights) · [Table](RESEARCH_PLAN.md#fp2--counting-other-heights-with-the-physical-parity-constraint)

#### FP.1 · A finite selection lemma

At $m$ heights take finite $k$-set families with cover numbers $\tau_h$. Suppose each candidate's pairs occur at other heights in at most $C$ pair-height incidences. For $\eta>0$, $\alpha=\eta/(C+\eta)^2$, disjoint selections of $s$ per height without pair reuse exist if
$$
 \min_h\tau_h>(k+C+\eta)(s-1)+\alpha^{-1}\log m.               \tag{742}
$$

Start $d_j=0$. At an active height $h$ maximizing $d_h$ take any remaining set. Discard intersecting sets there for $k$ sites and pair-sharing sets elsewhere for $c_j$ endpoints with $\sum c_j\le C$. Add $c_j$ to other active scores, subtract $C+\eta$ from $d_h$, retiring completed heights.

Active exponential mass $\sum e^{\alpha d_j}$ never increases. Dividing by the largest term, other increases total at most $e^{\alpha C}-1$ by superadditivity, offset by the chosen decrease since
$$
 e^{\alpha C}+e^{-\alpha(C+\eta)}
 =2e^{-\alpha\eta/2}\cosh(\alpha(C+\eta/2))
 \le 2e^{-\alpha\eta/2+\alpha^2(C+\eta/2)^2/2}\le2 .
$$
Use $\cosh x\le e^{x^2/2}$ termwise. After $t<s$ choices at active $h$, discarded sets there cost at most $(k+C+\eta)t+d_h$ by updates. Since $d_h\le\alpha^{-1}\log m$, (742) ensures another candidate.

### FQ

FP.1 only needs $C$ sites in total across other heights covering the discarded words. For $10\le k\le15$ use FP.2, enumerating **all** competing words per pair. Normalize $(b,u)$ to $(1,H)$ modulo 16 ($H=ub^{-1}$) by odd scaling, preserving the tests since $2p\le16$. Place competitor index $t$ at $i+d(t-j)/e$. Equal rational positions give equal sites by modular interpolation (denominators are units) and source injectivity. Label sites by parity relative to base site zero. Base labels are $(v+(v\bmod2)H)/2\bmod2$ by (743). Enumerate labels matching both endpoints with $c_{t+2}=1-c_t$ since the two-step source difference is odd.

Within each computed group join options agreeing on all shared labels. Each edge shares at least three positions and each connected component has a common position. Thus realized options form a clique, have one height by (277), and one site hits them all. The checker maintains component intersections by merging all neighbors' components on insertion, rejecting empty intersections. Hence one charge per group suffices. With the bounds in FP.2's addendum FP.3 applies with $\eta=1/2$. This strengthens the forced packing only. (259) remains open.

### FR

For both [lists](ERDOS_142.md#fr-affine-height-lists), at remaining heights word residues are distinct by separation and nonzero modular step (injectivity excludes constant words). Fix $2s$ disjoint words by BA.4.

Each pair occurs at $O_k(g)$ heights by EG, so $O_k(Hsg)$ conflicts give expected internal count $o(s)$ by sampling. Thus almost every FS shift leaves almost every eligible modulus with no missing height and fewer than $s/2$ conflicts by Markov. Fix such a shift. After $J$ lists the probability of hitting used heights is $Jm^{2+o(1)}/H=o(1)$. Earlier pairs spoil in expectation $O_k(Jmsg)$ times the single-height probability, below $s/4$ for small $c_k$ or eventually in FS. Hence some list loses under $s$ words dropping one per conflict. Truncate and iterate. By (255) each has $R_s=\Phi_{s,0}=m$, $U_s=ms$.

<!--                      -->
