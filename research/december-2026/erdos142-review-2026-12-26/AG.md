### AG. Transferring an absolute bound to the score

**Purpose.** The [OpenAI manuscript on arithmetic progressions](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) states an upper bound for the free rank. The [associated formalization notes](https://github.com/openai/math/blob/main/lean/docs/159.md) specify the reciprocal-sum consequence as the selected theorem. We isolate the quantitative estimate as an external input. The transfer below is a local deduction.

#### AG.1 · Exact finite inequality

Fix $N\ge2$, $k\ge3$, $v>0$. Let $\mathcal P$ be a nonempty set of $s$ distinct primes at most $N$. Write $b$ for the largest number of these primes dividing any one integer in $[1,N-1]$. For every $B\subseteq[N]$,
$$
 |B|-e_k(B)/v
 \le \frac1s\sum_{p\in\mathcal P} p\,r_k(\lceil N/p\rceil)
 -\left(\frac1v-\frac bs\right)e_k(B).                          \tag{146}
$$
For each prime $p$, the edges internal to its rows are precisely those with step divisible by $p$. Delete one point per such edge, taking a union of the chosen points. Each remaining row scales to a free subset of an interval of length at most $\lceil N/p\rceil$. Thus $|B|\le p r_k(\lceil N/p\rceil)+e_p(B)$. Sum this inequality. Each step contributes to at most $b$ counts, so $\sum_p e_p(B)\le b e_k(B)$. Division and subtraction give (146). The deleted points may differ for each prime.

#### AG.2 · Consequence under the manuscript bound

Assume for the fixed $k$ and constants $C,c,\epsilon>0$ that
$$
 r_k(n)\le Cn\exp(-c(\log n)^\epsilon)\qquad(n\ge2).
$$
This is the [quantitative input stated in the manuscript](https://github.com/openai/math/blob/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/build/sections/09-consequences.tex). For any fixed $0<\delta<1$, all large $N$ and every $0<v\le N^{1-\delta}$,
$$
 C_v(N)\le 2CN\exp\!\big[-c(\delta/2)^\epsilon(\log N)^\epsilon\big]. \tag{147}
$$

Take all primes in $(\sqrt N,X]$ with $X=N^{1-\delta/2}$. Two distinct such primes have product exceeding $N$, so $b\le1$. There are at least $2v$ primes here eventually. Indeed with $n=\lfloor X/2\rfloor$, the central binomial coefficient is at least $4^n/(2n+1)$ and at most $(2n)^{\pi(2n)}$. For the upper bound each prime power at most $2n$ contributes at most one to the factorial valuation difference, so the entire factor for one prime is at most $2n$. Hence $\pi(X)\gg X/\log X$, and both $\sqrt N$ and $N^{1-\delta}$ are $o(X/\log X)$. Now $\lceil N/p\rceil\ge N^{\delta/2}$ and $p\lceil N/p\rceil\le N+p\le2N$. Insert the external bound into (146), discard the nonpositive edge term and maximize. This proves (147).

For any optimizer $B$ the degree argument in I.1 gives $|B|\le k C_v(N)/(k-1)$. For fixed $k$, eventually $H\le N^{1/2}$, so (147) with $\delta=1/2$ also bounds $D_G$ by A2. This gives absolute decay at the original price.

**Where the transfer stops.** A1 needs $C_H-r_k=o(r_k)$. Dividing two upper bounds does not control that quotient. In (146) a sufficient new input would be a family with $s\ge bH$ and average $p r_k(\lceil N/p\rceil)\le(1+o(1))r_k(N)$ at the relevant lengths. Each summand is itself at least $r_k(N)$ by row partition. The manuscript estimate alone gives no such relative comparison. This is a second expression of the smoothness issue in B.

