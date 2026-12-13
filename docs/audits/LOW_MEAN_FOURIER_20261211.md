# Positive endpoint completion mass on growing mixed-host progressions

11 December 2026. This note gives a finite estimate for the original weighted endpoint completion count. It also transfers an external four-term progression bound to the full T5 domain.

## A finite sampling inequality

Use the [mixed-window tent and normalizations](MIXED_QUADRATIC_TERMINAL_20261016.md). There are `d` linear and `s` quadratic constraints, `r=d+s`, `k=d+2s`, `w=|Ω|/p`, and `a=|A|/|Ω|`. Write `F_H` for the original tent of radius `H`, and let `q_3` be the completion field anchored at the last slot. Thus, with `B=1_A` and `P=1_Ω`,

    Q = w E_Ω q_3 = E_(y,e) 1_(e≠0) F_H(y,e) B(y)B(y+e)B(y+2e)P(y+3e).

This definition and the next estimates apply to arbitrary `A⊆Ω`. Assume `r≥1`, `3≤M`, `2M<p` and `8M²≤H<p/2`. Put `D=floor(H/(8M²))` and use the same generators with the narrower radius `D`. Let `μ_D` be their persistent Fourier mass (M3). Write `σ=p^(−1/2)`, `K=2+log p` and `E=2M(2M−1)D`. Erode every defining interval by `E` on each side. The fraction `b` of the whole group lost from the host obeys

    b ≤ 2rE/p + 2sKσ ≤ rH/p + 2sKσ.

Indeed `E≤H/2`, and (M7) bounds the preimage of the two boundary intervals of each constraint. Let `r_3(M)` be the largest three-term-progression-free subset of `{0,…,M−1}`. Define

    l = max(aw−b, 0) max(μ_D−σ−1/p, 0),
    u = w(μ_D+σ)+1/p,
    J = sum_(t=1,…,floor((M−1)/2)) (M−2t).

Then

    Q ≥ max(0, M l − r_3(M) u)/(2^k J).                    (1)

Whenever `l>0`, some nonzero-difference progression of `2M` consecutive slots inside `Ω` has at least `M l/u` occupied points in its first `M` slots.

**Proof.** Weight `(x,h)` by `G=1_(h≠0) F_D(x,h) ∏_(j=0,…,2M−1)P(x+jh)`. Its total normalized mass is at most `u` by (M6) at slot zero. Write `X=∑_(i<M)B(x+ih)`. For each slot `i<M`, fixing `v=x+ih` in the eroded host and taking `F_D(x,h)>0` forces every slot into `Ω`. The change of each quadratic coordinate between slots `i,j` is `(j−i)(2cx+b_0)h+(j²−i²)ch²`, of centered-lift size at most `E`; the linear change is at most `(2M−1)D`. Formula (M6) applies at every integer slot, since the quadratic coefficient in `h` is still `N−2iC`. It gives average degree at least `μ_D−σ`, before deleting `h=0`, which costs `1/p`. The eroded host contains at least `max(aw−b,0)p` occupied vertices. Consequently `E[GX]≥M l`. Weighted averaging proves the occupied-block assertion.

**Checks on the Fourier and boundary estimates.** In (M2)–(M3), each radius-`D` tent has nonnegative Fourier coefficients of total mass one and coefficient `(D+1)/p` at zero. The all-zero tuple in the persistent class contributes `((D+1)/p)^k`. At a fixed anchor `v`, a Fourier mode of `F_D(v−ih,h)` has phase `(N−2iC)h²+(2vC+β₀)h`. The modes with `C=N=β₀=0` contribute `μ_D` for all `v`. Every other mode has difference-average of absolute value at most `σ` unless both displayed coefficients vanish. Exceptional modes then have `C≠0`, each with a single exceptional `v`. Their total weight `R_i(v)` is nonnegative and `E_v R_i(v)≤1/p`. Hence the degree is at least `μ_D−σ` **at every vertex**, and the upper bound after integration against `P` is `w(μ_D+σ)+1/p`. No pointwise upper bound on the exceptional mass is needed. The erosion calculation uses (M7) with removed width `E` at each end. A linear generator is bijective; for each quadratic generator the union of at most two boundary intervals has density at most `2E/p+2Kσ` by the interval Fourier norm bound and the quadratic Gauss sum. A union bound gives the stated inequality for `b`. These statements allow repeated constraints and arbitrary circular interval positions. [Source estimates (M2)–(M7)](MIXED_QUADRATIC_TERMINAL_20261016.md)

For one block with `X` occupied slots, its first `M` indices have at least `X−r_3(M)` occupied three-term progressions with positive index difference. Deleting one point from each of the original triples leaves a three-term-progression-free set and removes at most the original triple count. For each of the `J` possible triples `(i,i+t,i+2t)`, the map `(x,h)↦(y,e)=(x+ih,th)` is bijective. Its fourth vertex lies in the block since `i+3t<2M`. On the support of `F_D` the linear arguments of `F_H(y,e)` have size at most `MD`. The quadratic derivative and second-order arguments have sizes at most `(M+2M²)D` and `M²D`, respectively. Each tent factor is at least `1/2`, so `F_H(y,e)≥2^(−k)`. The weighted count of this triple is at most `2^k Q`. Summing and using `E[G]≤u` proves (1).

## Application to the zero-mean endpoint

Set `L=log p`, `S=log(1/w)` and `H=floor(a²wp/(48rL))` as in the original progression count. Suppose `r,S=o(sqrt L)` and `a≥ε/(2 log |Ω|)` for fixed `ε>0`. Choose an absolute exponent `B` sufficiently large and `M=ceil(exp((log L)^B))`. The quantitative Roth bound gives `r_3(M)/M=o(1/L)`. Any bound of the form `r_3(n)/n≤C exp(−c(log n)^β)` suffices with `Bβ>1`. [Kelley and Meka, *Strong Bounds for 3-Progressions*](https://arxiv.org/abs/2302.05537)

Here `M=p^o(1)`, `H=p^(1−o(1))`, and `D≥1`. The zero Fourier mode alone gives `μ_D≥((D+1)/p)^k`. Taking logarithms gives

    log(1/μ_D) ≤ k[S+2 log(1/a)+log(96rL)+log(8M²)] = o(L).

We used `H≥a²wp/(96rL)` for large `p`. The boundary estimate gives `b=o(aw)`, because `rH/(awp)≤a/(48L)` and `sKσ/(aw)→0`. Consequently `l=(1−o(1))awμ_D` and `u=(1+o(1))wμ_D`. For large `p`, (1) yields

    w E_Ω q_3 ≥ M aw μ_D/(2^(k+1) J) > 0.               (2)

In particular the exact zero-completion case is impossible in this regime, even for arbitrary occupied subsets of the stated density. The lower bound retains the original radius `H` in the measured count. Its size depends on the narrower radius through `μ_D`. It does not give the threshold `2a³T/w` needed to eliminate the whole low-mean alternative. The earlier [one-edge obstruction](LOW_MEAN_MOMENT_CONE_20261023.md) concerns local probability laws and is consistent with (2).

## Four-term consequence on every T5 host

Assume the external estimate `r_4(n)/n≤C exp(−c(log n)^β)` for fixed positive constants. This is the `k=4` case of Theorem 1.1 in the September 2026 preprint. With this input, **for each fixed ε>0, every sufficiently large T5 host and every subset at relative density `a≥ε/(2 log |Ω|)` contains a nonconstant cyclic four-term progression**. This uses a growing block because the ambient density `aw` may be much smaller than `a`. [OpenAI, *Quasipolynomial Bounds for Arithmetic Progressions*](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026)

To see this, put `γ=min(1,β)/2`. The host condition is `r[S+log(48r)+log L]≤L/100`. It implies `w≥p^(−1/100)` and `a≥ε/(2L)`. When `S≤L^γ`, the lower bound `aw≥ε exp(−L^γ)/(2L)` exceeds `r_4(p)/p` for sufficiently large `p`. Integer representatives in `[1,p]` then contain four equally spaced points with positive difference less than `p`.

When `S>L^γ`, one has `r≤L^(1−γ)/100` and `rS≤L/100`. Choose fixed `B>1/β` in the same block length as above. Then `log M=O((log L)^B)` and `r(log M+log L)=o(L)`. The displayed estimate for `μ_D` now gives `log(1/μ_D)≤L/50+o(L)`. The conditions `8M²≤H` and `2M<p` hold eventually, since `w≥p^(−1/100)` and `r≤L`. Also `b=o(aw)` as before, and `σ/μ_D`, `1/(pwμ_D)` both tend to zero. The occupied-block assertion therefore supplies a block with at least `(1−o(1))aM` occupied slots among its first `M`. Since `r_4(M)/M=o(1/L)`, four of them form a nonconstant index progression. Multiplication by the block step preserves its nonzero difference in the prime field. All estimates are uniform in the generators and intervals.

This corollary excludes putative AP-free witnesses asymptotically using the external estimate. The finite sampling inequality and (2) do not depend on that four-term input. Neither argument proves the November coefficient inequality or an asymptotic formula for `r_4`.

The verifier enumerates seven small cases with linear, quadratic, mixed and repeated constraints. Five have positive occupancy surplus. It also checks a strictly positive instance of the explicit lower bound by exact rational arithmetic at `p=2³¹−1`. [Finite arithmetic verifier](../../verification/scripts/verify_low_mean_fourier_20261211.py)
