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
