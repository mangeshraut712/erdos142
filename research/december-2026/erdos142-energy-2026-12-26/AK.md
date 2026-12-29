### AK. Squared window deviations overcome bounded additive errors

**Conclusion.** On a long enough interval of scales, the largest additive rank excess above the density at the top must grow. This rules out the two-site modification in AJ.3, even allowing any fixed additive error there. The result also applies to genuine optimizers at a single fixed price. It does not exclude B1 sequences in general.

#### AK.1 · A one-sided inequality across all strides

Use $[N]=\{0,\dots,N-1\}$. Let $K,L$ be positive integers, $Q=4K$, and assume $N\ge4Q^2(L+K)$. Take any real function $f$ on $[N]$ of sum zero. Suppose
$$
 \sum_{x\in P}f(x)\le E
$$
for every arithmetic progression $P\subseteq[N]$ with positive step at most $Q$ and at least $L$ terms, where $E\ge0$. Write $g$ for $f$ restricted to $[QL,N-QL)$ and extended by zero on all other integers. Then
$$
 \boxed{\displaystyle Q\sum_x g(x)^2\le96NE^2.}                 \tag{160}
$$
The hypothesis bounds sums from above only. A long negative deviation in one residue row need not have size at most $E$.

**Lower bound from a common function.** For $1\le q\le Q$ put $W_q(x)=\sum_{i=0}^{K-1}g(x+iq)$, with $x$ ranging over all integers. Write $\widehat g(\theta)=\sum_xg(x)e^{2\pi i x\theta}$. Orthogonality of the exponentials on $[0,1]$ gives
$$
 \mathcal W:=\sum_{q=1}^Q\sum_x W_q(x)^2
 =\int_0^1|\widehat g(\theta)|^2
         \sum_{q=1}^Q\left|\sum_{i=0}^{K-1}e^{2\pi i iq\theta}\right|^2d\theta .
$$
For each $\theta$, two of the $Q+1$ fractional parts of $j\theta$, $0\le j\le Q$, lie in a common interval of the partition into $Q$ equal half-open intervals. Their index difference gives $1\le q\le Q$ with distance of $q\theta$ to an integer at most $1/Q$. The $K$ phases for that $q$ span an arc of angle at most $2\pi(K-1)/Q\le\pi/2$. Rotate its midpoint to 1. Every real part is at least $1/\sqrt2$. A second use of orthogonality gives
$$
             \mathcal W\ge (K^2/2)\sum_x g(x)^2 .
$$
This step needs the same $g$ for every stride. Separate sets chosen for the individual moduli do not yield this bound.

**Upper bound by overlapping intervals.** Fix $q$ and one of its rows. Let $T$ be the sum of $f$ over that whole row. It has at least $L$ positions, so $T\le E$. Index the row by consecutive integers. Each window intersecting the retained interior is a segment there of length at most $K$, whose sum of $f$ equals its sum of $g$ on the full window. There are at least $L$ positions of the original row before and after that segment because the trim at either end is $QL$ sites.

Group the starts in row coordinates modulo $L+K$. In one group any two such segments have a gap of at least $L$ positions. Write their sums as $s$. In each group we claim
$$
              \sum_s(s-E)_+\le E-T,\qquad
              \sum_s(-s-E)_+\le E-T .
$$
For the second bound take just the $b$ segments with $s<-E$. Their complement in the full row consists of $b+1$ gaps each of length at least $L$, so $T-\sum s\le(b+1)E$. For the first bound take just the $b$ segments with $s>E$. If $b>0$, cover the row from its start through the end of the first segment, from the start of each selected segment through the end of the next, and from the start of the last through the row end. These $b+1$ intervals each have length at least $L$. They cover each selected segment twice and everything else once, so $T+\sum s\le(b+1)E$. Empty selections use $T\le E$.

Set $w=(|s|-E)_+$. By summing squares separately for the two signs, $\sum w^2\le2(E-T)^2$ within a group. Also $s^2\le2E^2+2w^2$. For the $q$ rows the nonnegative quantities $E-T$ sum to $qE$ by centering. Thus their squares sum to at most $q^2E^2$. For a given $q$, at most $N+(K-1)q$ starting integers can contribute, including windows starting outside $[N]$. Hence
$$
 \mathcal W\le 2Q(N+KQ)E^2+4(L+K)E^2\sum_{q=1}^Q q^2
 \le 3NQE^2 .
$$
Indeed $KQ\le N/16$ and $\sum q^2\le Q^3/2$ for $Q\ge4$. Compare with the lower bound and use $K=Q/4$ to get (160).

#### AK.2 · Consequences for actual ranks and scores

Take either $F(t)=r_k(t)$ with $a=1$, or $F(t)=C_v(t)$ with $a=1-1/k$ and **the same** $v>0$ at every length. Set $\delta=F(N)/N$, assume $\delta\le a/2$, and define
$$
 E_L(F,N)=\max_{L\le t\le N}\{F(t)-\delta t\}.
$$
For the size conditions of AK.1,
$$
 \boxed{\displaystyle E_L(F,N)^2\ge Q\delta(a-\delta)/192.}       \tag{161}
$$

For the rank take the indicator $u$ of a maximum free set. For the score take a maximizing set $B$ at $v$ and on each occupied site set $u(x)=1-\deg_B(x)/(kv)$, with zero elsewhere. Removing a single site gives $\deg_B(x)\le v$. Thus in both cases every nonzero value belongs to $[a,1]$ and $\sum u=F(N)$. On a progression of length $t$ the mass of $u$ is at most $F(t)$. In the score case each internal edge has all $k$ of its charges in the progression, and all additional charges only decrease mass. The affine pullback preserves all internal progressions. Consequently $f=u-\delta$ satisfies AK.1 with $E=E_L(F,N)$, which is nonnegative at $t=N$.

Write $V=\delta(a-\delta)$. Since $u^2\ge au$, we have
$$
 f^2\ge V+(a-2\delta)f.
$$
Each discarded end interval has length $QL\ge L$, hence sum of $f$ at most $E$. The interior sum of $f$ is therefore at least $-2E$. Using $0\le a-2\delta\le1$ and $2QL\le N/4$ gives $\sum g^2\ge3NV/4-2E$. If $E\le NV/8$, (160) now gives (161). Otherwise $E^2>N^2 V^2/64\ge QV/192$, since $NV=F(N)(a-\delta)\ge1/3$ by the singleton test and $Q\le N$.

#### AK.3 · Applying the bound to the two-site perturbation

Use the pre-ramp interval of AJ.2. Set $N=2^{i^2-1}$, $L=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$. For all sufficiently large $i$, every $t\in[L,N]$ lies on the same AI plateau. Suppose actual triple-free ranks there satisfy $|r_3(t)-\alpha t|\le B_i$. Then
$$
 E_L(r_3,N)\le 2B_i,\qquad |\delta-\alpha|\le B_i/N .
$$
Take $K=\lfloor 2^{i/2}/32\rfloor$, $Q=4K$. We have $K\le L$ and $4Q^2(L+K)\le N$ eventually. If $B_i\le\alpha N/2$, then $\alpha/2\le\delta\le 3\alpha/2\le1/2$, so (161) forces
$$
                 B_i\gg\sqrt{Q\alpha}\gg 2^{15i/64}.            \tag{162}
$$
The same conclusion is immediate when $B_i>\alpha N/2$. The exponent follows from $(1/2-1/32)/2=15/64$. In particular AJ.3 has $B_i\le3$ on these intervals and cannot be the rank function of actual sets. This conclusion also tolerates growing errors $o(2^{15i/64})$. The argument requires no special fractional part of $\alpha L$.

#### AK.4 · Why the remaining implication is different

The maximum in (161) is an **additive** deviation, not a relative upper bound on the density change. B1 already demands a positive relative change at halving. More precisely, whenever $N$ is a late B1 selected length, $L\le\lceil N/2\rceil$ and $n=\lceil N/2\rceil$, B1 gives
$$
 E_L(r_k,N)\ge r_k(n)-(n/N)r_k(N)
            \gg_{k,a_0} r_k(N)/\log\log N ,
$$
where $a_0>1$ denotes the original fixed excess. This greatly exceeds the right scale of (161), which requires at most order $N^{1/6}$ in additive error because $Q^3\le N$. Thus (161) at the selected length points in a direction compatible with B1. AK.3 instead exploits the earlier plateau, whose existence B1 does not require.

**Numerical stress test for the rank conclusion.** In the notation of AI.2 take
$$
 R_*(n)=\min\{n,\lceil nD(n)+n^{1/3}\rceil\},\quad R_*(0)=0.
$$
This is only a numerical profile. It still increases by zero or one. Indeed the real expression before rounding, capped at $n$, is increasing and has derivative at most one where uncapped, since $D(n)+n^{-2/3}\le1$ there and $D$ is nonincreasing. On bounded intervals the expression is piecewise smooth with the cap changing at most once. Its density before rounding is nonincreasing, giving subadditivity, which survives taking ceilings. The correction is a vanishing relative error $n^{-2/3+o(1)}$. Keeping the AI step profile and changing its free branch to $R_*$ preserves the row lower-capacity tests and the AI.3 selection gaps since the correction is uniformly $o(1/w_i)$ over that selection range.

For $n=\lfloor N/2\rfloor$ and all large $N$, the caps are inactive. By monotonicity of $D$,
$$
 R_*(n)-(n/N)R_*(N)
 \ge n^{1/3}-(n/N)(N^{1/3}+1)\gg N^{1/3}.
$$
This passes the rank inequality (161) at every admissible $L,Q$ eventually. It makes no claim about realizability, the full window constraints in AK.1 or the simultaneous score inequalities at all prices. The test isolates what is lost by retaining just the largest rank deviation. A proof excluding all B1 sequences must also handle nonflat profiles.
