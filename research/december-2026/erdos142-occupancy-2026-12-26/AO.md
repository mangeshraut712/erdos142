### AO. Shared occupied runs and the cost of a qualifying prime

**Result.** Exact occupancy excludes the high step counts in AN, even after substantial perturbation. For genuine optimizers a decomposition by occupied runs gives a smaller prime budget than charging every prime divisor of every step separately. It can lower the sufficient weight for a contradiction. The missing direction is still to force that weight.

#### AO.1 · A high count forces its multiples

Let $B\subseteq[N]$ have size $m>0$ and let $a_s$ count its increasing $k$-term progressions of step $s$. Fix $s\ge1$. In the residue rows of stride $s$, split the occupied positions into maximal consecutive runs, of lengths $l_1,\ldots,l_b$. For every integer $j\ge1$,
$$
 a_{js}\ge \sum_i(l_i-(k-1)j)_+
          \ge \big(m-j(m-a_s)\big)_+.                            \tag{180}
$$
The first count uses only progressions inside individual runs. At $j=1$ it is exact, so $m-a_s=\sum_i\min(l_i,k-1)$. Use $\min(l_i,(k-1)j)\le j\min(l_i,k-1)$ and nonnegativity for the second inequality. With $e=\sum_s a_s$ this gives
$$
                 m-a_s\ge \frac{m^2}{2e+m}.                      \tag{181}
$$
Indeed $b'=m-a_s>0$. The integral of the convex function $(m-b'x)_+$ on $[0,\infty)$ is $m^2/(2b')$. Integrating its secant on each unit interval bounds this by $m/2+\sum_{j\ge1}(m-jb')_+\le m/2+e$.

**Application to AN.** Option (176) has $m-a_1\le3$ and $a_{\lceil n/h\rceil}=0$. Hence it cannot be realized if $m>3\lceil n/h\rceil$. More generally any set of the indicated size with $e\le Hm$ needs $m-a_s\ge m/(2H+1)$ for every $s$. At the selected lengths the full nonfree maximizing options of (176) have $e<Hm$ and $m\ge R_*(n)=n^{1-o(1)}$, whereas $H$ is polylogarithmic. Even deviations $o(m/H)$ in the first count and size with total cost $O(Hm)$ do not resolve this obstruction.

#### AO.2 · Accounting for edges shared by runs

Work at one length and one price segment from AL.1. Use an actual optimizer $B$ active there. A run here may be any arithmetic progression of $l\ge k$ occupied sites of step $s$, including a subrun. Its internal edges at step $js$ number $(l-(k-1)j)_+$. Assign nonnegative weights to runs so that **each actual edge** receives weight at most one from the runs containing it. Complete each edge to weight one with its own length-$k$ run. For example one may use all maximal runs for a fixed $s$, of length at least $k$, with unit weights, and then complete the uncovered edges. Different steps may be combined subject to the same edge constraints. There is always the choice of counting every edge alone.

Let $E_l=\sum_{j\ge1}(l-(k-1)j)_+$. For a prime $p$ write
$$
     b_p=\sum_{R:\ p\mid s_R} w_R E_{l_R},\qquad
     \sum_R w_R E_{l_R}=e .
$$
Here $s_R$ is the generating step of the run. If $p\nmid s_R$, an internal edge of the run has step divisible by $p$ exactly when $p\mid j$. Grouping the nonincreasing counts in blocks of $p$ gives at most $E_{l_R}/p$ such edges. Otherwise every internal edge contributes. Thus for the true count $e_p$,
$$
                 e_p\le e/p+(1-1/p)b_p .                         \tag{182}
$$
This also holds for a decomposition of the step table into nonnegative sums of the same run profiles. Occupied runs give a certificate without solving that numerical decomposition problem.

#### AO.3 · A bound simultaneous in primes and prices

Use $U=C_H(N)$, $\Delta=U-r>0$, $t\ge1$ and $D_p=D_p(t)$ of AL. Define $c=(k-1)/U$, $\alpha_p=1-t/p$ and
$$
 \Phi_p(x)=\int_0^x(\alpha_p+cy)_+\,dy
       =\frac{(\alpha_p+cx)_+^2-(\alpha_p)_+^2}{2c}\quad(x\ge0).
$$
On each mesh segment $j$ of AL.1 choose the preceding decomposition independently. Denote its prime masses by $b_{pj}$ and its reciprocal-price width by $h_j$. Then
$$
       \boxed{\displaystyle
       \Phi_p(D_p)\le t(1-1/p)\sum_j h_j b_{pj}.}                 \tag{183}
$$
For $p\ge t$ the left side is $(1-t/p)D_p+(k-1)D_p^2/(2U)$, including a positive quadratic cost at $p=t$.

**Proof.** Use a mesh containing all maxima. At its vertices let $y$ be the positive part of $F(v)-J_p(v/t)$. On a segment with increase from $y_-$ to $y_+>y_-$ and right endpoint $v$, one has $y_+-y_-\le e_j h_j$. By restriction of the segment optimizer and (182),
$$
 v y_+\le t e_{pj}-e_j
    \le t(1-1/p)b_{pj}-\alpha_p e_j .
$$
Deleting one site shows its degree is at most $v$, since a larger degree would improve the score. Therefore $ke_j\le v m_j$ and $(k-1)e_j\le v F(v)\le vU$. Consequently $(\alpha_p+c y_+)_+e_j\le t(1-1/p)b_{pj}$. Multiply by $h_j$ and use the increasing integrand to bound the increment of $\Phi_p$. Nonincreasing segments require no payment. Start at $y=0$ at price one, sum up to a maximum, and extend the nonnegative charges to the entire mesh. This proves (183).

For a chosen prime set $\mathcal P$ and nonnegative weights $\lambda_p$ set
$$
  \mathcal B=\frac1\Delta
    \sum_j h_j\sum_R w_{jR}E_{l_R}
                      \sum_{\substack{p\in\mathcal P\\p\mid s_R}}\lambda_p .
$$
For $d_0=\eta\Delta$ and qualifying primes $\mathcal Q=\{p:D_p>d_0\}$,
$$
 \sum_{p\in\mathcal P\cap\mathcal Q}
          \frac{\lambda_p\Phi_p(d_0)}{(1-1/p)\Delta}
                       \le t\mathcal B .                         \tag{184}
$$
This follows by summing (183). For $p\ge t$ with positive weight the substitution is strict on a qualifying prime. With $\lambda_p=\log p$, $\mathcal B$ is at most $\log\lfloor(N-1)/(k-1)\rfloor$ since $\sum_j e_jh_j=\Delta$. Each run pays for primes of its generating step only. One can minimize its segment cost over all permitted decompositions and tied optimizers.

**Using the result.** Restrict $\mathcal P$ to $p\ge ut$ for $u\ge1$. The qualifying weight in that range satisfies
$$
 \sum_{p\in\mathcal Q\cap\mathcal P}\log p
 \le\frac{t\mathcal B}
  {\eta(1-1/u)+(k-1)\eta^2\Delta/(2U)}.                          \tag{185}
$$
Use the smaller of this bound and AL's original upper bound. With $u=1$ the denominator is bounded below for fixed $\eta$ along B1 selected lengths since $\Delta/U$ is bounded away from zero. If all nonzero segment costs are covered by runs with steps at most $N^{o(1)}$ uniformly, this gives $o(t\log N)$ there. If they are all covered by step-one runs, (183) even gives $D_p\le (t/p-1)_+/c$ for every prime. No such decomposition is assumed for general optimizers.

AN.1 can now be tested against (184) by using its certified prime ranges as a subset of $\mathcal Q$. One must establish (172) or another source of qualifying primes independently. The improvement is on the upper bound and does not establish that missing input.
