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
