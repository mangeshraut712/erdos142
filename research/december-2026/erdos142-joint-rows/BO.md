### BO. A joint selection and a test for sparse rows

The cost of an unusually sparse row can be larger than its contribution in (62). We retain the full price function before taking a tangent. This gives a logarithmic penalty in the ratio of the row's shares of sites and progressions. We also select the length so that this test and a B1 size of halving loss hold together. The price may exceed $H(N)$, so this is a separate selection from BN.

#### BO.1 · Choosing one interval and one price

Assume A1 fails, with $C_{H(M_0)}(M_0)\ge a r_k(M_0)$ for fixed $a>1$ along unbounded $M_0$. Freeze $H_0=H(M_0)$, $L=\log H_0$, $J=\lfloor\sqrt L/\log L\rfloor$, $D=J+1$ and $0<\lambda<1$ small enough that $a/(1+2\lambda)>1$. Fix $1<b<b'<a/(1+2\lambda)$. Use
$$
 W(t)=1+\lambda\left(\frac{\log(1+t^{1/J})}{\log(1+H_0^{1/J})}
                 +(t/H_0)^{1/J}\right),\qquad
 P(y)=\sup_{t>0}\frac{C_t(y)}{r_k(y)W(t)} .
$$
Use $\rho(y)=r_k(y)/y$. There exist $M\le M_0$, $M/T<N\le M$ and $v>1$ such that
$$
 \log(M_0/N)=O_{k,a,\lambda}(L^{5/2}),\quad
 T=\tfrac{21}{13}H_0\exp(BJ^2)\log M_0,\quad
 \sigma=\frac{\log b}{2\log T},\quad
 C=C_v(N)>\sqrt b\,r_k(N),\quad v\le H_0\exp(BJ^2).             \tag{297}
$$
Here $B$ is a sufficiently large fixed constant depending on $k,\lambda$. For $K=\lceil\log\log M_0\rceil$ call a length eligible if it is at most $M/K$ or is $\lceil M/i\rceil$ for a positive integer $i$. For all eligible $M/T<l\le M$ and **every** $t>0$,
$$
 C_t(l)\le C\,w(l)\frac{W(t)}{W(v)},\qquad
 w(l)=\left(\frac lN\right)^{1+\sigma}
                  \left(\frac{\rho(l)}{\rho(N)}\right)^2 .       \tag{298}
$$
For all $l\le M/T$ one has $\rho(l)>\sqrt b\,\rho(N)$.

**Proof.** For $P(y)>1$ the supremum is attained above one, by the limits at zero and infinity. Comparing the winning price to $H_0$ and using (54) gives $\lambda\exp(u/J)\le (1+2\lambda)\exp(O_k(\sqrt{1+u}))$ for $u=\log^+(t/H_0)$ at a winner. This proves the cap in (297). By (54) from price one, $\log P(y)=O_{k,\lambda}(\sqrt L)$ uniformly. Start at $M_0$ where $P(M_0)>b'$. Whenever $M/T<l\le M$ has $P(l)>e^{1/L}P(M)$, replace $M$ by $l$. There are $O_{k,\lambda}(L^{3/2})$ such steps, each shrinking the log length by at most $\log T=O_k(L)$.

At termination maximize $P(l)(M/l)^\sigma/\rho(l)$ on the eligible list in $(M/T,M]$ and take its maximizer $N$. By the comparison with $M$ and the stopping rule,
$$
 \rho(N)/\rho(M)\le\sqrt b\,e^{1/L},\qquad
 P(N)\ge P(M)\rho(N)/(\sqrt b\,\rho(M))>\sqrt b .
$$
The last strict inequality holds eventually since partition into lengths at most $N$ gives $\rho(N)/\rho(M)\ge1-o(1)$ by eligibility as in (291). Choose a winning $v$ there. Expanding maximality gives (298). At $M$ use its own winning price in (219) with shorter price one. The choice of $T$ gives $\rho(l)\ge(1-o(1))P(M)\rho(M)$ for $l\le M/T$, proving the outside bound. This argument freezes the price function throughout the descent.

For any optimizer at $v$ write $m$ for its size, $e$ for its edge count, $d=e/v$, $\beta=d/C$. Since (298) holds on both sides at $l=N$, the differentiable branch of that optimizer touches the upper bound, giving $\beta=vW'(v)/W(v)$. The argument of N.2 gives (57) at this same length. In particular $v\ge D$, and $\beta\le1/J$. Also $H_0/H(N)=1+o(1)$ by (297). Thus the allowed upper price is $H(N)^{1+o(1)}$, without an assertion of excess at $H(N)$.

#### BO.2 · The cost of a row with few internal progressions

Partition this optimizer by partitioning the interval into arithmetic progressions. For part $i$ one may pad its length to any eligible $l_i$ in the range of (298). Put $a_i=m_i/m$ and $p_i=e_i/e$ for its shares of sites and internal progressions. Write $\pi=\sum_i p_i$ and set
$$
 Z_i=\left(\log\frac{a_i}{\max(p_i,a_i/v)}-1\right)_+
 \quad(a_i>0),\qquad Z_i=0\quad(a_i=0).
$$
There is a constant $c_\lambda>0$ independent of the partition such that
$$
 \boxed{\displaystyle
 w(l_i)\ge a_i+\beta(a_i-p_i)+\frac{c_\lambda}{L}a_i Z_i,\qquad
 \sum_i w(l_i)\ge1+\beta(1-\pi)+
                   \frac{c_\lambda}{L}\sum_i a_i Z_i .}         \tag{299}
$$
The term for $p_i=0$ uses the cutoff $\log v$, even when $v$ is above $H_0$.

**Proof.** At $t=v$ the optimizer restricted to a part scores $C[a_i+\beta(a_i-p_i)]$, proving the baseline. If $0<p_i<a_i$ choose $t=v p_i/a_i$. Its score is then $a_i C$, so (298) gives $w(l_i)\ge a_i W(v)/W(t)$. For $p_i=0<a_i$ use the limit $t\downarrow0$. To estimate this quotient set $G(z)=W(v)/W(ve^{-z})$ for $z\ge0$. Concavity of $W$ in $t^{1/J}$ implies
$$
 G'(z)\ge\beta e^{-z/J}.
$$
Indeed $tW'(t)\ge vW'(v)(t/v)^{1/J}$ for $t\le v$, and $W(v)/W(t)^2\ge1/W(v)$. Furthermore $tW'(t)/W(t)\ge c_0/L$ for all $t\ge1$ with fixed $c_0>0$ depending only on $\lambda$. For $1\le t\le H_0$ use the log term as in (55). For $t\ge H_0$ the log ratio is at most $(t/H_0)^{1/J}$ by concavity, so the power term gives a bound $\gg_\lambda 1/J$. Thus $G'(z)\ge c_0/L$ up to $\log v$. For $z\ge1$ and $J\ge2$ we have $\beta e^{-z}\le e^{-1/2}G'(z)$. Integrating the baseline $\beta e^{-z}$ everywhere and the remaining $(1-e^{-1/2})c_0/L$ from 1 up to $\min(z,\log v)$ proves
$$
 G(z)\ge1+\beta(1-e^{-z})+
  (1-e^{-1/2})c_0(\min(z,\log v)-1)_+/L .
$$
Use $z=\log(a_i/p_i)$ or its infinite limit, multiply by $a_i$ and sum. No comparison of edge counts from different optimizers is needed.

#### BO.3 · Consequence for the first halving and (259)

Fix $q\ge2$, put $n=\lceil N/q\rceil$ and $u=q r_k(n)/r_k(N)$. If $n>M/T$, pad each part of any partition into $q$ arithmetic progressions of lengths at most $n$ to $n$. The iterated ceiling identity ensures eligibility. Equation (299) gives
$$
 (N/n)^{-\sigma}\frac{N}{qn}u^2
 \ \ge\ 1+\beta(1-\pi)+\frac{c_\lambda}{L}\sum_i a_i Z_i.       \tag{300}
$$
If $n\le M/T$, we already have $u>\sqrt b$. In either case $u\ge q^{\sigma/2}$ eventually, since $qn/N\ge1$ and $\sigma<1$. Hence the two-copy loss at $q=2$ is at least $\delta_0=1-2^{-\sigma/2}\asymp1/L$. Equations (242), (258) and the target (259) may use this $\delta_0$ and $s=\lceil\delta_0 g/(16k)\rceil$ with their stated clipping and deletion hypotheses. Their halving arguments use only the rank gap. No assertion about the original price is needed for those arguments.

Suppose now $u\le1+C_1/L$ for fixed $C_1>0$. Then **every part** of every such partition has
$$
 m_i/m=1/q+o(1),\qquad e_i/e\ge c(q,C_1,\lambda)>0.             \tag{301}
$$
Indeed $n>M/T$ and $w(n)\le(1+O(1/L))/q$. The baseline of (299) bounds $a_i\le w(n)+\beta$, and summing the other $q-1$ bounds gives the matching lower limit. In (300) the sum of $a_i Z_i$ is bounded by a constant. Since $a_i\ge1/(2q)$ eventually and $v\ge D\to\infty$, the cutoff cannot hide an unbounded logarithm. This proves (301) uniformly, including the parity and consecutive partitions when $q=2$.

In particular, on a subsequence where one half carries $o(e)$ internal progressions, $L(1-r_k(N)/(2g))\to\infty$. In (296) one can then use the actual loss $1-r_k(N)/(2g)$ in place of $\delta_*$ by the same deletion proof, retaining the $\delta_0$ budgets. For bounded $D$ in the **pair multiplicity** sense of (256), the saturated cover demand then exceeds the original demand by a factor tending to infinity. Here that multiplicity is unrelated to the supporting exponent $J+1$. This is a necessary condition. To finish via (259) still requires an independent upper bound, including when all four halves in the two partitions contain many edges. The optimizer in (301) is a priced parent, whereas the cover uses a free maximum at the shorter length.

#### BO.4 · Stability at the smallest permitted slope

There is also a quadratic estimate without the threshold in $Z_i$. Since $J\ge2$, for $z\ge0$ one has
$$
 G'(z)-\beta e^{-z}\ge\beta e^{-z}(e^{z/2}-1)
                  \ge(\beta/2)e^{-z}(1-e^{-z}).
$$
Integration yields the additional term $\beta a_i(1-p_i/a_i)^2/4$ above the baseline for $0\le p_i<a_i$. Use zero for the other rows. With $E=\sum_i w(l_i)-1$, Cauchy–Schwarz therefore gives
$$
 E/\beta\ge 1-\pi+\tfrac14\left(\sum_i(a_i-p_i)_+\right)^2 .
                                                                    \tag{302}
$$
This is an alternative to the logarithmic remainder in (299). The two remainders cannot simply be added at full strength.

Thus for fixed $q$, if $u=q^{\sigma/2}(1+o(1/L))$, (300) has left side $1+o(1/L)$ and $\beta\ge c_0/L$. It follows that $\pi\to1$ and $\sum_i|a_i-p_i|\to0$, since $\sum_i(a_i-p_i)=1-\pi\ge0$. Each part has edge share $1/q+o(1)$. For $q=2$ this forces almost every optimizer edge to have even step **and** to lie in one consecutive half, by intersecting the two events for a uniformly chosen edge. Both properties can hold for an ordinary progression. Ruling them out jointly at optimality is a separate problem.
