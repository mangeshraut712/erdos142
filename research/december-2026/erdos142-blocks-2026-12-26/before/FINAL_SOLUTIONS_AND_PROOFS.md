# Erdős #142 · Solution and proof status

**26 December 2026 · Open.** No complete asymptotic formula has been established here. This file collects the claims that can currently be defended and the precise steps still missing.

[Research plan](RESEARCH_PLAN.md) · [Full proofs and evidence](ERDOS_142.md) · [Latest finite checks](../erdos142-join-2026-12-26/verification.txt)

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

### Why the selected-length case remains open

Under fixed excess $a_0>1$, [B1](ERDOS_142.md#b-exceptional-lengths) forces
$$
 \liminf(\log\log N)\frac{J_k(N)}{r_k(N)}
 \ge \frac{\log a_0\,\log2}{2(4k-3)}>0
$$
on its selected sequence. By AH.4 such lengths can occupy only $O_{a_0}(\sqrt J\,\log J\log\log J)$ blocks in the above range. This still permits an unbounded sequence. Proving the small cost on a subsequence of **those same lengths** would contradict B1. No such subsequence has been established.

## Evidence and limits

| Item | Current scope |
|---|---|
| [AF](ERDOS_142.md#af-a-row-construction-for-every-divisor) | Under (57), the residue comparison holds at every divisor. For triples, cheapness plus small overlap forces many local incidences. The converse has not been established. |
| [Lean checks](../erdos142-fibers-2026-12-26/lean.log) | Twelve arithmetic lemmas from AF. The construction, combinatorial counts and limits have separate written proofs. |
| [AG check](../erdos142-review-2026-12-26/check.py) | 660,036 finite cases for (146) after cancellation of the price term. The range is $2\le N\le12$, $3\le k\le5$, all subsets and all nonempty prime lists. |
| [Joining checks](../erdos142-join-2026-12-26/Join.lean) | Five Lean lemmas cover the finite identity under rank hypotheses, supporting steps, the counterexample arithmetic and the cleared partition bound. [Enumeration](../erdos142-join-2026-12-26/verification.txt) covered 662,862 pairs. The scale argument is a written proof. |
| Remaining work | Prove A1 or find another route to relative error. A result for triples would answer only that case. No external review of the local deductions is claimed. |
