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
