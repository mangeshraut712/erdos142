## A comparison for nonflat density profiles

**Theorem.** Fix $N\ge k\ge3$, $H>1$ and a price reduction factor $t\ge1$. Let $n_{qi}$ be the lengths of the residue rows modulo $q$ in $[N]$. Set
$$
 D_q=\max_{1\le v\le H}
 \left(C_v(N)-\sum_{i=0}^{q-1}C_{v/t}(n_{qi})\right)_+,\qquad
 \Delta=C_H(N)-r_k(N).
$$
For every choice of nonnegative weights $\lambda_q$ on $2\le q\le N$,
$$
 \boxed{\sum_q\lambda_q D_q\le t\Delta
 \max_{1\le d\le\lfloor(N-1)/(k-1)\rfloor}\sum_{q\mid d,\ q\ge2}\lambda_q .}
$$
No density regularity is assumed. The maximizing price may differ for every modulus.

**Proof.** Take a common price subdivision including the maxima and all breakpoints of the score curves, which are piecewise affine in reciprocal price. On each segment $[v_-,v_+]$ use one full-interval optimizer for every modulus. Let $m,e$ be its size and progression count, and $e_q$ the count with step divisible by $q$. The sum of row scores at price $v_+/t$ is at least $m-t e_q/v_+$. A positive gap at $v_+$ therefore requires $e<t e_q$. The row sum is nondecreasing with price, so the increase of the positive gap is at most $t e_q(1/v_- - 1/v_+)$. If the gap ends at zero the same bound is immediate.

All gaps start at zero by restriction of a free maximum. Sum up to each maximizing price and extend the nonnegative bounds to the full subdivision. On each segment a progression with step $d$ incurs weight at most the displayed maximum. The increments $e(1/v_- - 1/v_+)$ telescope to $\Delta$. This proves the theorem.

**What it forces at B1 lengths.** Choose prime weights $\log p$. The maximum divisor weight is at most $\log N$. For $\Delta>0$, at most $2t\log N/(\eta\log P)$ primes in $[\sqrt P,P]$ can have $D_p>\eta\Delta$. On every other prime the shorter scores must recover the full score up to $\eta\Delta$ at **all** prices simultaneously. If the shorter free ranks account for at most $(1-2\eta)\Delta$ of the gain above $r_k(N)$, the row scores must still exceed their free ranks by at least $\eta\Delta$ in total at price $H/t$.

**What this rules out.** [AL.3](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) excludes the AI step assignment at its selected ramp lengths by the parity test $e<2e_2$. A separate test at later lengths rules out the entire two-line score family attached to the nonflat AK.4 ranks independently of step assignments. The later lengths are not assumed to be B1 minimizers.

**What remains open.** AL.4 retains the same numerical ranks and B1 selection gaps but changes the score curve. It passes the boxed comparison for every choice of weights and reduction factor at large lengths. No common set realizing that curve has been constructed. The missing step is to show that genuine optimizers on every hypothetical B1 sequence violate a necessary condition, for example by forcing the weighted shortfalls in (166). The present theorem bounds those shortfalls from above.
