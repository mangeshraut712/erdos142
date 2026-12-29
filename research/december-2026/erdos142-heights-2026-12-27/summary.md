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
