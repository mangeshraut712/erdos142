### AQ. Testing a qualifying prime against every full optimizer

**Result.** One prime witnessing (166) at one price imposes inequalities on every other optimizer. Integrating these inequalities gives a strict improvement on the upper bound (163) for the qualifying family, without assuming long runs. A second calculation expresses the missing lower bound in terms of the exact price of reducing internal edges while keeping the size high.

#### AQ.1 · The simultaneous bound

Fix $U=C_H(N)$, $r=r_k(N)$, $\Delta=U-r>0$, $c=\eta\Delta$ for $0<\eta<1$. Use reciprocal price $x\in[h,1]$, $h=1/H$, and write
$$
 F_*(x)=C_{1/x}(N),\qquad G_p(x)=\sum_i C_{1/x}(n_{pi}).
$$
On each linearity segment of $F_*$ take a fixed optimizer of size $m(x)$ with $e(x)$ edges and $e_p(x)$ edges of step divisible by $p$. At vertices choose an adjacent segment optimizer. Thus $F_*=m-xe$, $F_*'=-e$ off the vertices, and $e$ is nonincreasing. Put
$$
 A_p=\int_h^1 e_p(x)\,dx,\quad B_p=h e_p(h),\quad
 d_H=h e(h),\quad d_*=\sup_{h\le x\le1} x e(x).
$$
Here $\int_h^1 e(x)\,dx=\Delta$, and $0<d_H\le d_*\le U/(k-1)$ by the degree bound. Let $\theta_p(\eta)$ be the threshold of AM. Then
$$
 \boxed{\displaystyle
 (2c+c^2/d_*)\theta_p(\eta)
            \le A_p+\frac{c B_p}{d_H+c}.}                        \tag{186}
$$
All primes use the same full optimizers. Their witnessing prices and reduction factors may differ.

**Proof.** Suppose $F_*(x_0)-G_p(t x_0)>c$. Set $z=F_*(x_0)-c$ and $q=h/x_0$. Here $r\le R_p<z$ and $0<q\le1$. For **every** $x$ the actual rows of its chosen optimizer give
$$
               t x_0 e_p(x)>m(x)-z=F_*(x)-z+xe(x).             \tag{187}
$$
Choose $x_1>x_0$ with $F_*(x_1)=z$. Integrating (187) from $h$ to $x_1$ and integrating the piecewise affine function by parts gives
$$
 t x_0 A_p>2\int_h^{x_1} x e(x)\,dx-h(U-z).
$$
The minus sign is important. On $[h,x_0]$ the integral without the factor two is at least $h(U-F_*(x_0))$. On $[x_0,x_1]$ the mass of $e$ is $c$, with density at most $e_0=e(x_0)>0$. Therefore
$$
       \int_{x_0}^{x_1} x e(x)\,dx\ge x_0 c+c^2/(2e_0).
$$
Indeed compare with density $e_0$ on the first interval of width $c/e_0$ and zero thereafter. The difference has integral zero and, after multiplication by $x-x_0-c/e_0$, is nonnegative pointwise. Substitution gives
$$
 t A_p> 2c+\frac{c^2}{x_0 e_0}+q(U-F_*(x_0)-c)
                   \ge 2c+c^2/d_*-qc.
$$
At $h$ itself (187) implies $t B_p>q(d_H+c)$. This pays for the endpoint term. Thus the right side of (186) times $t$ strictly exceeds $2c+c^2/d_*$. By AM the qualifying factors are exactly $t>1/\theta_p$ when $\theta_p>0$ (at $t=1$ restriction precludes a gap). Let $t$ decrease to that boundary. A zero threshold is immediate.

#### AQ.2 · Consequences for the required weight

For any nonnegative weights $\lambda_p$ put $b=\max_{1\le s\le\lfloor(N-1)/(k-1)\rfloor}\sum_{p\mid s}\lambda_p$. Weighting each edge by its own prime divisors gives $\sum_p\lambda_p A_p\le b\Delta$ and $\sum_p\lambda_p B_p\le b d_H$. Consequently
$$
 \sum_p\lambda_p\theta_p(\eta)
 \le \frac{b}{\eta}\,
       \frac{1+\eta d_H/(d_H+c)}{2+c/d_*}
 \le \frac{b}{\eta}\,
       \frac{1+\eta/(1+(k-1)c/U)}{2+(k-1)c/U}.                  \tag{188}
$$
With weights $\log p$, $b\le\log N$. At any common $t$, each qualifying prime has $t\theta_p>1$. Thus for a nonempty qualifying family
$$
 W<\frac{t\log N}{\eta}\,
       \frac{1+\eta/(1+(k-1)c/U)}{2+(k-1)c/U}.                  \tag{189}
$$
In particular the factor multiplying the old target is strictly less than $(1+\eta)/2$. At B1 lengths one may replace $c/U$ in (189) by $\eta(1-1/b_0)$ for any eventual lower bound $U/r\ge b_0>1$. The factor decreases as $c/U$ increases. A lower bound meeting (189) would already suffice. This is an upper bound, not evidence that the lower bound holds.

A second version uses $e_0\le e(h)$, hence $1/(x_0e_0)\ge q/d_H$. The same calculation yields
$$
          2c\,\theta_p(\eta)\le A_p+
             \frac{c(1-c/d_H)_+}{d_H+c} B_p.                    \tag{190}
$$
For $c\ge d_H$ this halves the old weight target. Equations (186) and (190) may be minimized prime by prime. For an actual set the two sums of weighted charges can be evaluated directly in place of $b\Delta$ and $bd_H$.

**A consequence for one short witness.** In AN.1 let $K_\epsilon=\epsilon(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}1/j)$. At selected lengths with $U/r\ge b_0$, if (172) holds and $Q\to\infty$, then necessarily
$$
 \limsup\frac{Q}{t\log N}
 \le\frac{1+\eta/(1+\delta)}{\eta K_\epsilon(2+\delta)},\qquad
              \delta=(k-1)\eta(1-1/b_0),                        \tag{191}
$$
for fixed $\eta,\epsilon$ and $n\ge2$. Combine (174) with (189). The same argument applies to a union of certified prime ranges counted without duplication. The existence of a violating witness is open.

#### AQ.3 · Exact cost of the row reoptimization

For a real size $y\le N$ define the internal cost at a price cap $P>0$ by
$$
 {\cal H}_{p,P}(y)=
  \min_{\mu}\left\{\mathbb E_\mu e_p(Y)+
                P(y-\mathbb E_\mu|Y|)_+\right\},
$$
where $\mu$ ranges over distributions on subsets $Y$ of the full interval. The sites in each sample are shared by all its rows. In this minimum a different distribution is allowed for each prime. Then
$$
 {\cal H}_{p,P}(y)=\max_{0\le w\le P}
       \{wy-\max_Y(w|Y|-e_p(Y))\}.                              \tag{192}
$$
For a fixed $w$ the right side is bounded above by the cost of any distribution, since $0\le w\le P$. Conversely maximize the piecewise linear concave expression in braces. At an interior maximum the active sizes bracket $y$ by the two one-sided slopes. Mix two such active sets to give mean $y$. At $w=0$ choose an active size at least $y$ by the right slope. At $w=P$ choose an active size at most $y$ by the left slope. In each case equality holds. For $w>0$ the inner maximum is $wJ_p(w)$ by independent optimization in the rows.

Let $(m_j,e_j)$ be the full segment sizes and edge counts from AQ.1. For fixed $t\ge1$ one has the exact test
$$
 p\text{ qualifies}\quad\Longleftrightarrow\quad
      \exists j:\quad t{\cal H}_{p,H/t}(m_j-c)>e_j.              \tag{193}
$$
Indeed substitute $v=tw$ into (167) and multiply by $w$. One full line suffices for a strict gap and at a witnessing price some segment line is active. A positive witness in (192) cannot come from $w=0$, or from $tw\le1$ since $F(tw)=r\le J_p(w)$. This proves both directions including the price cap.

For example let $B_j$ be an optimizer on a segment, and compute $e_{pj}=e_p(B_j)$. The nonnegative saving
$$
       L_{pj}=e_{pj}-{\cal H}_{p,H/t}(m_j-c)
$$
is the best improvement over using that very set in the minimum. Qualification requires and suffices that $t(e_{pj}-L_{pj})>e_j$ on some segment. Measuring only the internal edges of the full optimizer gives an upper bound on the minimized cost. To use this identity for a lower bound one must limit the saving against **all** competing row assignments, including mixtures. This identifies the missing quantifier without assuming that a full optimizer is row-optimal.

#### AQ.4 · A factor of four away from the upper endpoint

There is a further saving by retaining the optimizer **sizes** on the earlier part of the reciprocal-price interval. With the notation of (186),
$$
 \boxed{\displaystyle
  4c\,\theta_p(\eta)\le
      A_p+\min\{1,3c/(d_H+c)\} B_p .}                            \tag{AQ4}
$$
In particular if $d_H=o(\Delta)$, the sufficient weight for a contradiction becomes at most $(1/4+o(1))t b/\eta$. The small endpoint cost is an extra hypothesis for that asymptotic statement. The finite bound holds without it.

**Proof.** At the witness $x_0$ from (187) put $d_0=x_0 e_0>0$. For $x<x_0$ the two optimality inequalities give $e(x)\ge e_0$ and $m(x)\ge m(x_0)$. Thus the portion $[h,x_0]$ pays at least $(1-q)(c+d_0)$ in $t A_p$, and $t B_p\ge q(c+d_0)$ (at $h=x_0$ take the same optimizer). The interval $[x_0,x_1]$ pays at least $c+c^2/d_0$ by the moment bound of AQ.1. For a discrete verification, on a segment $[x,y]$ of slope $-e'$ put $u=F_*(x)-z$, $w=F_*(y)-z$. Then $u-w=(y-x)e'$, $0\le w\le u$ and
$$
 (y-x)(u+xe')=xu-yw+(y-x)(u+w)
                 \ge xu-yw+(u^2-w^2)/e_0.
$$
Use (187) and telescope. Therefore
$$
 tA_p\ge (1-q)(2c+d_0+c^2/d_0)+q(c+c^2/d_0)\ge (4-3q)c.
$$
The last step uses $(d_0-c)^2\ge0$. Paying $3qc$ by $3ct B_p/(d_H+c)$ gives one bound. Alternatively add $t B_p\ge q(c+d_0)$ directly to the two original portions to obtain $t(A_p+B_p)\ge 2c+d_0+c^2/d_0\ge4c$. Pass to the threshold as before. This proves (AQ4).

For any nonempty qualifying family with weights $\log p$ this gives
$$
 W<\frac{t\log N}{4\eta}
       \left(1+\min\{1,3c/(d_H+c)\}\frac{d_H}{\Delta}\right).
$$
Use the smaller of this and the earlier bounds. The endpoint term cannot just be discarded. For instance, when $k=3$, $N=6$, $H=3$, $p=2$, $\eta=4/5$, the full score on $[1,3]$ is $\max(4,5-2/v)$ and the row score is $\max(4,6-2t/v)$. Here $\theta_2=11/30$ by the threshold test, $c=4/15$, and every winning five-site mask has exactly one step-two triple. Hence $A_2=1/6<4c\theta_2$. Indeed $\{0,1,3,4\}$ is free, and a single deletion from the six-site interval destroys at most four of its six triples, with equality at 2 or 3. The arithmetic gives $U=13/3$ and the critical reduction factor $30/11$ at $v=3$.
