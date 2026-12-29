### BQ. One length for the original cap and the whole price interval

The price in BO can exceed the original cap. We give a different selection which keeps an excess at the original cap and constrains **all** prices below it. The argument weighs the logarithmic score at the cap and its average in log price. It gives a direct condition on the first halving, without assuming that (309) selects the first index.

#### BQ.1 · A selectable slope and its remaining budget

Assume $C_{H(M_0)}(M_0)\ge a r_k(M_0)$ on unbounded lengths for fixed $a>1$. Write $\rho(y)=r_k(y)/y$. Choose any $0<c<\log a$. Fix $\gamma,\alpha>0$ sufficiently small that
$$
 B=(1-\gamma)\log a-(1+\alpha)c>0.
$$
Freeze $h=H(M_0)$, $L=\log h$, $T=(21/13)h\log M_0$, $K=\lceil\log\log M_0\rceil$, $\omega=c/\log T$. Then there are $M/T<N\le M\le M_0$ with $\log(M_0/N)=O_{k,\alpha,\gamma}(L^3)$ and
$$
 \log\frac{C_{H(N)}(N)}{r_k(N)}\ge B-o(1),\qquad
 \log\frac{\rho(l)}{\rho(N)}\ge B-o(1)\quad(l\le M/T).            \tag{310}
$$
For $q\ge2$ integral, $n=\lceil N/q\rceil>M/T$, set
$$
 u=\frac{q r_k(n)}{r_k(N)},\qquad
 D_q(x)=\log\frac{q C_{\exp x}(n)}{C_{\exp x}(N)},\qquad
 R_q=\log u-\omega\log q .
$$
Here $D_q$ is a function of log price, distinct from the maximum shortfall in AL.1. Partitioning into $q$ intervals gives $D_q(x)\ge0$. We have
$$
 \boxed{\displaystyle
 (1+\alpha)R_q\ge
 \alpha(1-\gamma)D_q(L)+\frac{\alpha\gamma}{L}\int_0^L D_q(x)\,dx
 +(1-(1+\alpha)\omega)\log(qn/N) .}                             \tag{311}
$$
Take $\gamma<1$. All three right-hand terms are nonnegative for large lengths.

**Proof.** At each length $y$ define
$$
 P(y)=\left(\frac{C_h(y)}{r_k(y)}\right)^{1-\gamma}
 \exp\left(\frac{\gamma}{L}\int_0^L
           \log\frac{C_{\exp x}(y)}{r_k(y)}\,dx\right).
$$
Then $P(M_0)\ge a^{1-\gamma}$ and $1\le P(y)\le C_h(y)/r_k(y)\le h$. The last bound follows by independent thinning at probability $h^{-1/(k-1)}$ to price one. As in BO, descend from $M_0$ whenever some $M/T<l\le M$ has $P(l)>e^{1/L}P(M)$. At most $L^2$ steps are possible. At termination maximize
$$
           P(l)^\alpha (M/l)^{(1+\alpha)\omega}/\rho(l)
$$
over the B1 list in $(M/T,M]$, including $M$. The winner $N$ satisfies
$$
 \rho(N)/\rho(M)\le\exp(\alpha/L+(1+\alpha)c).
$$
Use (291) to transfer the score from $M$ to $N$, with initial price $h$ and final price $H(N)$, whose ratio is $1+o(1)$ by the log displacement. Eligibility gives a partition loss $1+o(1)$. For $l\le M/T$ use (219) from $M$ at price $h$ to $l$ at price one. Both comparisons yield (310) since $C_h(M)/r_k(M)\ge P(M)\ge a^{1-\gamma}$. The comparison with the shorter $n$ uses the iterated ceiling identity. Since $\log(P(n)/P(N))=(1-\gamma)D_q(L)+(\gamma/L)\int_0^L D_q-\log u$, expanding maximality gives exactly (311).

#### BQ.2 · What first-halving equality would cost across prices

Take $A=\log(C_h(N)/r_k(N))\ge B-o(1)$. At $t=e^x$, choose any optimizer on $[N]$, with $e(x)$ edges, and put $\beta(x)=e(x)/(t C_t(N))$. Apart from finitely many switch prices, $\beta$ is the derivative of $\log C_{\exp x}(N)$. Every optimizer has the same edge count there because two affine branches in inverse price coinciding on an interval have equal slopes. Thus $0\le\beta\le1/(k-1)$ by deletion, and $d\mu(x)=\beta(x)\,dx/A$ is a probability law on $[0,L]$. This law measures where the score grows. At a given price one may choose the optimizer with the **largest** fraction of bad edges.

Call an edge bad if its step is odd or it crosses between the two consecutive slots of length $\lceil N/2\rceil$, with right padding. Let $b(x)$ be the largest such fraction, zero at zero edge count. Among the parity and consecutive partitions at least one loses half the bad edges. Consequently, when $n=\lceil N/2\rceil>M/T$,
$$
 D_2(x)\ge\log(1+\beta(x)b(x)/2)
 \ge\frac{k-1}{2k}\beta(x)b(x),\qquad
 R_2\ge\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}\int b\,d\mu .
                                                                    \tag{312}
$$
Indeed the sum of restricted scores equals the original score plus the lost edge penalty. Use $\log(1+s)\ge s/(1+s)$ and (311). In particular the actual first halving satisfies
$$
 \ell=1-\frac{r_k(N)}{2r_k(\lceil N/2\rceil)}
 \ \ge\ 1-2^{-\omega}
  \exp\left(-\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}\int b\,d\mu\right).
                                                                    \tag{313}
$$
Outside the eligible range use $\ell\ge1-e^{-B+o(1)}$ by (310) instead.

Suppose $R_2=o(1/L)$. The outside case is impossible. Then $\int b\,d\mu=o(1)$, and (311) also gives $D_2(L)=o(1/L)$ and $\int_0^L D_2(x)\,dx=o(1)$. In fact $\max_{[0,L]} D_2=o(1)$, since $D_2$ is nonnegative and $1/(k-1)$-Lipschitz by the derivative bounds at both lengths. A fixed positive peak would force a fixed area on at least one side. Moreover
$$
 \int_{\beta>0} \frac{D_2(x)}{\beta(x)}\,d\mu(x)
          \le \frac1A\int_0^L D_2(x)\,dx=o(1).                 \tag{314}
$$
Thus on a set of prices of $\mu$-measure $1-o(1)$, **every** optimizer has $o(e(x))$ bad edges and, simultaneously in both partitions, the sum of the two row score deficits from $C_t(n)$ is $o(e(x)/t)$. For the latter subtract the restricted scores from $2C_t(n)$, giving at most $C_t(N)(\exp D_2(x)-1)$. Apply Markov's inequality to (314) and to $b$. The uniform bound on $D_2$ applies also at switching prices, though the probability statement need not constrain an isolated tie.

#### BQ.3 · Simultaneous stride test and the original cover scale

For any eligible subdivision as in (311), apply (303) at identical parent and child prices. For each $2\le j\le q$ we may take the minimum retained fraction $\pi_j(x)$ over optimizers, setting it to one when there are no edges. The first bound of (312) holds with $D_q$ and $1-\pi_j$ in place of $D_2$ and $b$. It even holds for $\max_{2\le j\le q}(1-\pi_j(x))$ because the left side does not depend on the stride. With $r_*$ from (304) this proves
$$
 R_q\ge\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}
        \int\max_{2\le j\le q}(1-\pi_j(x))\,d\mu(x)
 \ge\frac{\alpha\gamma(k-1) A}{2k(1+\alpha)L}(1-r_*).          \tag{315}
$$
Here (304) is applied separately at each price. Neither the worst stride nor the optimizing set has to be fixed across prices.

For the free cover at the **selected parent itself**, take $g=r_k(\lceil N/2\rceil)$ and $\delta_c=1-2^{-\omega}$. For large lengths $\ell\ge\delta_c$ in either case. Removing a cover from both copies as in BD.4 gives, with the same clipping and deletion conventions,
$$
 \tau_h\ge \ell g-b_h/2-|S|-|Z_h|.
$$
In this last display $h$ is a height, independent of the price cap. Thus one may use $\delta_c$ in the demand $\lceil\delta_c g/(16k)\rceil$ of (259), subject to the stated deletion and multiplicity hypotheses. For example the no-prior-deletion test would suffice at a single height with $\tau_h+b_h/2<\delta_c g$. Equation (313) provides a larger threshold if a positive fraction of the price growth involves bad edges.

The coefficient satisfies $(\log T)\delta_c\to c\log 2$ for **any fixed** $c<\log a$, compared to $(\log a)\log 2/2$ in the original B1 selection at the same initial excess. The retained excess $B$ is smaller when $c$ is chosen close to $\log a$. This does not improve the constant at fixed retained excess or assert that the original B1 minimizer has the new property. The uniform upper bound on the cover is still missing, and small bad-edge mass in a priced parent does not by itself construct a free half-set.

#### BQ.4 · A single price retaining excess and both row comparisons

Under the near-equality assumption $R_2=o(1/L)$ one can select an actual $1<t\le H(N)$ for (314) at which
$$
 C_t(N)\ge e^{A/2}r_k(N),\qquad
 \frac{e(x)}{tC_t(N)}\ge\frac{A}{4L},\qquad x=\log t.           \tag{316}
$$
Indeed the set $\log(C_{\exp x}(N)/r_k(N))\ge A/2$ has $\mu$-measure $1/2$ by integrating its derivative from the first contact with that value. The set with $\beta<A/(4L)$ has measure at most $1/4$. The interval above $\log H(N)$ has measure $o(1)$ since $h/H(N)=1+o(1)$ and $A$ stays positive. This leaves positive measure after the exceptions in (314) are discarded.

Consequently both parity restrictions and both consecutive restrictions are near optimal at the same price, and the shorter optimum itself has
$$
 \frac{C_t(\lceil N/2\rceil)}{r_k(\lceil N/2\rceil)}
 \ge \frac{e^{A/2}}{u}\ge e^{B/2-o(1)} .
$$
Here $u$ is for $q=2$ and $u\to1$. The price meets the parent cap. There is no claim that it meets the shorter cap, or that this particular optimizer satisfies the supporting power (57). This reduction isolates a genuine optimizer with a definite normalized degree sum even if its odd-step and boundary-crossing edges are scarce.
