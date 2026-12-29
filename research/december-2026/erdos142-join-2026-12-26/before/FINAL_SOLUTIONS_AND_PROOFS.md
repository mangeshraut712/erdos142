# Erdős #142 · Solution and proof status

**26 December 2026 · Open.** No complete asymptotic formula has been established here. This file collects the claims that can currently be defended and the precise steps still missing.

[Research plan](RESEARCH_PLAN.md) · [Full proofs and evidence](ERDOS_142.md) · [Latest finite checks](../erdos142-review-2026-12-26/checks.txt)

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

## The next proof obligation

**Joining two free pieces would suffice.** Put $n=\lceil N/2\rceil$, $r=r_k(N)$ and $u=r_k(n)$. Suppose on a subsequence of the B1 selected lengths we can place free sets in $[0,n)$ and $[n,N)$ of sizes at least $u-a_N$ and $u-b_N$. Suppose at most $c_N$ sites meet every crossing progression in their union, with $a_N+b_N+c_N=o(r/\log\log N)$ and all three errors nonnegative. Include any rounding loss in $b_N$.

Deleting that hitting set leaves a free set, so $2u\le r+a_N+b_N+c_N$. Hence
$$
 \log\frac{\rho_k(n)}{\rho_k(N)}
 =\log\frac{Nu}{nr}
 \le \log\!\left(1+\frac{a_N+b_N+c_N}{r}\right)
 =o(1/\log\log N).
$$
This contradicts [B1](ERDOS_142.md#b-exceptional-lengths) at $j=2$ for fixed excess. The **existence** of these pieces and a small hitting set on every required failure sequence is open. The implication is a written proof.

## Evidence and limits

| Item | Current scope |
|---|---|
| [AF](ERDOS_142.md#af-a-row-construction-for-every-divisor) | Under (57), the residue comparison holds at every divisor. For triples, cheapness plus small overlap forces many local incidences. The converse has not been established. |
| [Lean checks](../erdos142-fibers-2026-12-26/lean.log) | Twelve arithmetic lemmas from AF. The construction, combinatorial counts and limits have separate written proofs. |
| [AG check](../erdos142-review-2026-12-26/check.py) | 660,036 finite cases for (146) after cancellation of the price term. The range is $2\le N\le12$, $3\le k\le5$, all subsets and all nonempty prime lists. |
| Remaining work | Prove A1 or find another route to relative error. A result for triples would answer only that case. No external review of the local deductions is claimed. |
