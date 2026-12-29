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
