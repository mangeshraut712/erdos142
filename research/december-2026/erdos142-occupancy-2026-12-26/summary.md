## Exact occupancy and qualifying primes

**Status under B1 failure.** Equation (238) gives a sufficient prime-weight test directly in the joint residue counts for triples. A separate selection gives a test from the shorter free ranks for every fixed progression length, including reduced prices above one. The rank test may certify an empty family. A restricted-family construction shows why unrestricted optimality matters.

### Prime weight from actual occupied sites

[AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) and [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) give two sufficient tests. Here is the two-row version. Take $F=C_v(N)$, $1\le v\le H$, $w=v/t$, $t\ge1$, $0<\eta<1$, $c=\eta\Delta<F$ and $0<\epsilon<1$. For $Q=2^b$, $b\ge1$, with $(1+\epsilon)Q\le N$ put $n_j=\lceil N/2^j\rceil$ and $g_j=C_w(n_j)$.

At each $j=1,\ldots,b$, take two optimizers $A,C$ on $[n_j]$, allowing $A=C$. Interleave them as $2A$ and $2C+h$ for a positive odd $h$. Delete $U\subseteq A$, $V\subseteq C$ and clip to $[n_{j-1}]$. Write $B_j$ for the number of additional sites lost in clipping and $M_j$ for the number of surviving **mixed** progressions. These alternate between the copies. In the original coordinates their second differences alternate between $h$ and $-h$. Put
$$
 l_j=\min\left\{\frac12,\,
         \frac{|U|+|V|+B_j+M_j/w}{2g_j}\right\}.
$$
Then
$$
 \sum_j-\log(1-l_j)<\log\frac{F-c}{(1+\epsilon)C_w(N)}
 \quad\Longrightarrow\quad
 W(t,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p
$$
with the sum over primes. Indeed internal edges can only disappear and the score after clipping is at most $g_{j-1}$. Inclusion also gives $g_{j-1}\ge g_j$. Thus $g_{j-1}\ge 2g_j(1-l_j)$. Multiply the bounds and split every prime row into pieces of length at most $n_b$. At a common price the contradiction threshold for this sum is $t d_v\log N/(d_v+c)$ with $d_v=e(B)/v$ for a full optimizer $B$ at $v$ and $F>r_k(N)$.

**What failure forces.** Write $F=C_H(N)$ at an original B1 length. For any fixed $\tau>0$ and $1\le w\le H$ with $C_w(N)\le(1-\tau)F$, a chain of $O_k(\log\log N)$ halvings must have one length where every pair of optimizers and every sufficiently small odd shift incur large mixed costs. Equation (233) gives the quantitative bound after deletions. At price one even the first halving works by B1.

In particular let $k=3$, $n=\lceil N/2\rceil$, $g=r_3(n)$, $L=\log\log N$. For **every** maximum free set in $[n]$ and each fixed $\zeta>0$, almost every odd $h\le n/L^{1+\zeta}$ must admit at least $(1-2^{-\sigma})g/48$ pairwise disjoint triples of distinct source sites with $|x+z-2y|=h$, where $\sigma$ is the original B1 exponent. The proof uses actual occupied sites at the ends and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353) to control repetitions. Disjointness is for each height separately.

Reflection also gives a simultaneous residue test in (235)–(236). For any fixed $0<\xi<1$, remove at most $(1-\xi)(1-2^{-\sigma})g$ sites from any such maximum to obtain $A'$. The sums $x+2y+z$ with $x,y,z\in A'$ cover every class modulo every odd $q\le n/L^{1+\zeta}$. This uses the same surviving sites for all moduli. With the smaller deletion allowance $(1-2^{-\sigma})g/4$, AZ.8 gives a stronger conclusion up to $q\le \lfloor n/L^{1+\zeta}\rfloor/(4\lceil\exp(L^{10})\rceil)$. Every class modulo each such odd $q$ contains one exact sum with at least $(1-2^{-\sigma})g/6$ disjoint representations on distinct surviving sites.

**Joint parity constraint.** For odd $q\le n/L^{1+\zeta}$ put $m_{i,0},m_{i,1}$ equal to the even and odd populations in residue $i$ of the original maximum. If $T\cup(c-T)$ is free of nonconstant modular midpoint triples, (237) forces
$$
  \sum_{i\notin T}(m_{i,0}+m_{i,1})
      +\sum_{i\in T}\min(m_{i,0},m_{i,1})
        \ge(1-o(1))(1-2^{-\sigma})g.
$$
Otherwise delete those sites and use the odd target in class $2c$ from (235). The two endpoints would be in the same class modulo $q$ and have the same parity, which is impossible. This uses the actual populations modulo $q$ and $2q$.

**Direct prime test (238).** At each halving take a maximum free source. Group its sites by parity and their joint residue vector in any finite list of odd moduli. For one positive odd $h_j$ discard types containing $D_j$ sites in total so that every remaining triple of types with opposite endpoint parities fails $x+2y+z\equiv 2(n_j-1)+h_j$ in at least one listed modulus. Let $B_j$ count sites clipped in the reflected lift. Then
$$
 r_3(N)+\sum_{j=1}^b2^{j-1}(2D_j+B_j)<\frac{C_H(N)-c}{1+\epsilon}
 \ \Longrightarrow\
 W(H,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p .
$$
Each discarded site is counted once across its congruences. At the B1 parameters in AZ.10 the weighted loss must be at least $\tau C_H(N)/2$. Proving a smaller loss for some choice on every exceptional sequence is open. In the [finite tests](../erdos142-occupancy-2026-12-26/joint.log), 146 of 804 parameter choices met the sufficient test in (238). All 162 certified prime occurrences passed direct comparison. None reached the weight needed for a contradiction.

At $N=30$ a symmetric lift produces 12 sites, the full rank. If its source must be a subset of a maximum free set at length 15, the best such lift at height one gives only ten sites. [AZ.7](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) verifies this by enumeration. The general test (230) permits a smaller starting set with its score deficit included.

The other test (227) works with **one optimizer on one shorter interval**. Its residue labels encode a list of nonzero second differences while allowing at most two label directions per ordered word. Equation (229) shows how many such words must remain after every small deletion on an exceptional sequence. Neither test supplies a cheap repair in general.

### A common price for the rank test

Suppose $C_{H(M)}(M)\ge a r_k(M)$ on an unbounded sequence, $a>1$. Fix $\nu>0$ and $1<b<a^{1/(1+\nu)}$. [AR.1–AR.3](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) give new starting lengths $M$, selected lengths $N$ and $1<v\le H(N)$ with $F=C_v(N)>\sqrt b\,r_k(N)$. This selection need not equal the original B1 minimizer. Write
$$
 T=(21/13)H(M)\log M,\quad \sigma=\frac{\log b}{2\log T},
 \quad s=\frac{\nu\log b}{\log H(M)},\quad
 n_q=\lceil N/q\rceil,\quad Q_q=N/n_q,\quad
 u_q=\frac{q r_k(n_q)}{r_k(N)} .
$$
Take $0<\xi<1-1/\sqrt b$, $\eta=\xi F/\Delta$, $\Delta=C_{H(N)}(N)-r_k(N)$, and $t\ge1$. Then **every prime** in
$$
       \mathcal P=\{p\le N:u_p<(1-\xi)
                        \min(\sqrt b,Q_p^{\sigma/2}t^{s/2})\}
$$
satisfies (166) at $v$. Their total log weight is therefore a lower bound on $W(t,\eta)$.

**Proof idea.** Select near a running maximum or limsup of the best ratio $C_w(l)/(r_k(l)w^{s_l})$ with $s_l=\nu\log b/\log H(l)$. Freeze the price cap at the smallest $H$ in the selection interval and maximize the resulting ratio times $(M/l)^\sigma/\rho_k(l)$. The two factors of inverse density give the square in
$$
 \frac{J_q(v/t)}F\le\frac{u_q^2}{Q_q^\sigma t^s}
$$
when $v/t\ge1$ and $n_q$ is inside the selection interval. At smaller prices use the free rank. Below the interval B1 already forces $u_q>\sqrt b$. These give the strict gap. The full proof checks the floor, the frozen exponent and both ends of the price range.

**Exact occupancy constraint.** Fix one optimizer at $v$. Let $a_j$ count its progressions of step $j$, $e=\sum_j a_j$, $e_q=\sum_{q\mid j}a_j$. Restricting this same set gives $J_q(v/t)\ge F+(e-t e_q)/v$. If $u_q<\sqrt b$, then $e_q>0$ and taking $t=e/e_q$ forces
$$
     \frac{e_q}{e}\ge Q_q^{\sigma/s}u_q^{-2/s}.
$$
In particular
$$
 \boxed{\displaystyle
 \sum_{\substack{p\ \mathrm{prime}\\p\le N,\ u_p<\sqrt b}}
  (\log p)Q_p^{\sigma/s}u_p^{-2/s}
 \le \sum_j (a_j/e)\log\operatorname{rad}(j)\le\log N.}
$$
Here $\operatorname{rad}(j)$ is the product of the distinct primes dividing $j$. For a nonempty certified family the common price also gives
$$
        \sum_{p\in\mathcal P}\log p <
             \frac{t\log N}{1+(k-1)\xi}.
$$
Either inequality would suffice for a contradiction if the shorter ranks forced a violation. Neither violation has been established.

**The same sites in every row.** [AR.5–AR.6](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) strengthen the inverse-power sum by choosing the price separately in every row, with gains from changing occupied sites and vacancies. Set $\Lambda_q=(Q_q/q)u_q^2 Q_q^{-\sigma}$, $t_0=\Lambda_q^{1/s}$. For $u_q<\sqrt b$ and $1<t_0<v$, equality $t_0 e_q=e$ forces every row to be optimal at $v/t_0$ and all row occupancies and costs to be equal. Away from both price endpoints, $t_0 e_q/e=1+o(1)$ forces mean absolute relative occupancy deviation $o(s)$. These are necessary conditions. The argument does not force equality.

### A stronger mixed-prime comparison

For $Q=N/n\to\infty$ and positive prices,
$$
 Q\ge\frac43\frac vw\log N
 \quad\Longrightarrow\quad C_v(N)\le(1+o(1))Q C_w(n).
$$
Thus the B1 cutoff with $v=H(N),w=1$ can use **$4/3$ in place of $21/13$**. The previous constant above also remains valid.

**Proof.** [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) constructs weighted partitions of $D$ slots, $D$ dyadic. At each position and width the covering weight is at most one. Count the first and last blocks to get total weight at most $3D/4+1/2$. The construction attains this by adding pairs of blocks around each successive dyadic center to balance the flow across cuts. Give width $h$ a prime proportional to $\log p$ in $[hQ/D,(h+1)Q/D)$. Each residue row has length at most $n$. A progression can be charged only when both ends are inside the block and its step is divisible by that prime. The disjoint bins and position capacities bound the mean charge per edge by $(4/3+o(1))\log N/Q$. The number of rows in expectation is at most $(1+o(1))Q$ with $D$ growing sufficiently slowly. Apply the row score bound and absorb the remainder by the degree inequality.

**When full optimality helps.** For polylogarithmic $Q\gg\log N$ with $Q/\log N\to\infty$, AW.4 gives actual sets that satisfy all deletion comparisons and force that constant even if a full partition can adapt to the set, with row budget $(1+o(1))Q$. They admit a profitable insertion. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) adds partial partitions through previously unused widths. Two short ends are omitted. Copying a shorter optimizer into ternary residue classes bounds the number of occupied sites lost from a genuine full optimizer. Consequently, for each fixed $\beta_0>0$ there exist $c<4/3$ and $\epsilon>0$ such that if $e/(v C_v(N))\ge\beta_0$ for a full optimizer and $Q\ge c(v/w)\log N$, then
$$
             Q C_w(n)\ge(1+\epsilon-o(1)) C_v(N).
$$
At the $4/3$ cutoff, near equality forces the penalty fraction to vanish. The gain for a positive fraction strengthens a lower bound on shorter scores. Certifying primes still requires upper bounds.

### What the occupied sites add

* [AO](ERDOS_142.md#ao-shared-occupied-runs-and-the-cost-of-a-qualifying-prime) proves $a_{js}\ge(m-j(m-a_s))_+$ and $m-a_s\ge m^2/(2e+m)$ for any nonempty $m$-site set. Split the step-$s$ rows into occupied runs. A run of length $l$ supplies $(l-(k-1)j)_+$ progressions of step $js$. Sum first over runs, then over $j$. This rules out (176) even with $o(m/H)$ changes to its size and first count at cost $O(Hm)$. [Lean checks the inequality from the occupied-site predicate](../erdos142-occupancy-2026-12-26/Occupancy.lean).
* [AQ](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) charges each strict gap to **all** full optimizers along the price curve. Writing $d_H=e(H)/H$ for the endpoint optimizer continued from the left in price, a nonempty qualifying family satisfies
$$
 W<\frac{t\log N}{4\eta}
       \left(1+\min\{1,3\eta\Delta/(d_H+\eta\Delta)\}
                     \frac{d_H}{\Delta}\right).
$$
  The endpoint term matters. The factor approaches one quarter of the old bound if $d_H=o(\Delta)$. [AQ.3](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) gives the exact cost of optimizing the rows separately.
* [AS](ERDOS_142.md#as-when-row-reoptimization-removes-a-prime-entirely) proves for triples that $N\le7q$ implies $C_v(N)\le J_q(v/q)$ for every price, using pairs with the same parity and the missing midpoints. [AU](ERDOS_142.md#au-what-full-interval-optimality-forces-at-a-cluster-boundary) excludes separated equal blocks on common spacing at least $2L$ for $v>\lfloor L/2\rfloor+1$ by inserting one site. For three-site blocks a universal periodic free replacement has mean size at most two. Even when the starts are required to be multiples of five with free labels, the mean is at most $8/3$.
* [AV](ERDOS_142.md#av-the-initial-price-range-supplies-no-primes) proves at the original B1 lengths that no witness can have score at most $r+\eta\Delta+c_0r/\log\log N$ for fixed $0<c_0<(\log a)\log 2/(2(4k-3))$. At $N=23$ the genuine triples optimizer $\{0,5,15,20\}+\{0,1,2\}$ scores 11 at price 4 against rank 9. Every shorter density is larger, but all its rows at every modulus at least two are free. No prime qualifies up to price 4. The original cap $H(23)$ is much higher.

### Why the remaining implication is substantive

[AP](ERDOS_142.md#ap-exact-row-restrictions-still-leave-a-gap) realizes the numerical B1 conditions with integer sites, exact repeated row restrictions and $W=O(t)$. [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight) goes further. It allows every affine restriction and embedding of a subset of any one permitted set. It has unit rank increments, subadditivity and infinitely many B1 minimizers with **zero qualifying primes**. At each selected length the winning set consists of separated consecutive $k$-tuples with no mixed progressions. Every row of stride at least two is free.

Both constructions restrict which sets may compete. Adding a site outside the allowed family can improve the score. They therefore isolate a limitation of the occupancy argument and do not disprove A1. **The unresolved step is to force a cheap repair in AY or AZ, enough ranks below the AR threshold, or another contradiction on every failure sequence.**

