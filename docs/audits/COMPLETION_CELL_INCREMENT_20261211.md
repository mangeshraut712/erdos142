# Density increment from occupied points near completion tips

Let $A$ be four-term-progression-free in a finite host $\Omega$ of relative density $0<a<1$. Let $m>0$ and let $\nu$ be the [probability distribution of the missing vertex](COMPLETION_TIPS_20261211.md) under the original nonzero-step completion count. Partition the host into $M$ nonempty cells. Write $\lambda_j$ for the host fraction of cell $j$, $b_j$ for its occupied density, and $v_j$ for its probability under $\nu$. Two observable quantities are
$$
 \tau=\frac1a\sum_j v_j b_j,\qquad C=\sum_j v_j^2/\lambda_j .
$$
Thus $a\tau$ is the probability of finding an occupied point by drawing a completion tip and resampling uniformly in its cell. The quantity $C$ measures how unevenly tips are distributed across the cells relative to the host. If $\tau<1$ put $D=a(1-\tau)^2/C$. For **any** choice of positive prior weights $\pi_j$ of sum one, one cell satisfies both
$$
 b_j-a\ge D/2,\qquad \lambda_j(b_j-a)\ge D(\pi_j+\lambda_j)/2 .       \tag{1}
$$
There is also the bound $\max_j(b_j-a)\ge a(1-\tau)^2/(C-1)$, in which $C>1$ whenever $\tau<1$.

To prove (1), set $h_j=(1-b_j/a)_+\le1$. Then $\sum v_j h_j\ge1-\tau$. Weighted Cauchy–Schwarz gives $(1-\tau)^2\le C\sum\lambda_j h_j^2\le C\sum\lambda_j h_j$. The total positive occupied discrepancy equals the total negative discrepancy, so $\sum_j\lambda_j(b_j-a)_+\ge D$. The sum of $\pi_j+\lambda_j$ over the positive cells is at most two. Maximizing the ratio on these cells yields (1). For the second bound note that $\sum\lambda_j(b_j-a)(v_j/\lambda_j-1)=-a(1-\tau)$. The two variances are at most $a\max_j(b_j-a)$ and exactly $C-1$. The first bound follows from $b_j^2\le b_j\max_i b_i$. Cauchy–Schwarz gives the claim.

For interval intersections in degree-at-most-two phases, (1) gives an actual mixed subhost. With $M$ cells, uniform priors guarantee $\lambda_j(b_j-a)\ge D/(2M)$. For bounded $M$ and boundedly many constraints per cell this supplies the divergent gain in the [increment iteration](DIRECT_INCREMENT_TRADEOFF_20261016.md) whenever $1-\tau$ is bounded below and $C=o(a^{-1/2})$ uniformly as $a\to0$. Equivalently the relevant gain ratio for these fixed costs is $(1-\tau)^2/(C\sqrt a)$. There is also an iteration regime with a growing number of cells. Suppose at each step $M\le C_1 a^{-s}$ for fixed $s$, each cell adds at most a fixed number of constraints, $1-\tau\ge c_0>0$, and $C\le C_2a^{-t}$ for fixed $0\le t<1/2$. The same child has gain $\gg a^{1+t}$ and mass $\gg a^{1+t+s}$, since $b_j-a\le1$. While $a$ lies in a dyadic band $[v,2v)$, there are $O(1+v^{-t})$ steps. From $a_0\asymp_\epsilon 1/\log p$ the number of steps is $O_\epsilon((\log p)^t)$ for $t>0$ and $O_\epsilon(\log\log p)$ for $t=0$. Each step costs $O(\log(2/a_0))$ in log inverse mass and a bounded increase in rank. Starting at bounded rank and log inverse mass this keeps both $o(\sqrt{\log p})$ up to the terminal density. The sampling floor can use a smaller fixed $\epsilon$ since the log host size is $(1-o(1))\log p$. This is a sufficient alternative even when $M$ grows polynomially.

The criterion admits a finite check without spectral estimates. Put $g=q/m$ on $\Omega$ and $g_{\cal P}(x)=v_j/\lambda_j$ on cell $j$. Then $C=\mathbb E_\Omega g_{\cal P}^2$, and, by Boolean exclusion, $g(x)=0$ on $A$. It follows that $a\tau=\mathbb E_\Omega 1_A |g-g_{\cal P}|$. For nested partitions $\mathcal P\subset\mathcal R$, write $e_{\cal P}=\mathbb E_\Omega(g-g_{\cal P})^2$. Conditional expectation gives the exact identity $C_{\cal R}-C_{\cal P}=e_{\cal P}-e_{\cal R}$. If $e_{\cal P}\le a/4$, Cauchy–Schwarz gives $\tau\le1/2$. The weaker weighted error measured only on $A$ suffices in (1).

As a finite mixed example take the protected-seed construction with $A_+$ above and partition by the additional quadratic condition $x^2\in[0,10)$ and its complement. Every tip has $x^2=9$. The tip cell contains the three occupied seeds. It has at most 20 points, so $b_j\ge3/20\gg a$ on that cell, a direct density increase on a very small child. For the opposite behavior, put a singleton cell at $3$ using one linear interval and take its complement. Then $\tau=0$ and $C=|\Omega|$. The complement has density $a/(1-1/|\Omega|)$. Its gain is exactly $a/(|\Omega|-1)$, attaining the second bound. In particular a test based solely on zero occupied probability in the tip cell still needs a bound on $C$ or on the mass of a better child. At fixed logarithmic density the existence of an inexpensive partition satisfying the joint conditions remains open.

## A derivative frequency line gives an actual denser child

On a linear parent of mass $w$, write $u=1_A-a1_\Omega$, $U=wa(1-a)$ and let $F(h)=\prod_{j=1}^r f_H(\xi_j h)$ be a product of the original linear tents at any common admissible radius. Set $\mu=\mathbb E F$. With normalized field Fourier coefficients define
$$
 L(c,b)=\mathbb E_h F(h)\left|\mathbb E_x u(x)u(x+h)e_p(-(2ch+b)x)\right|^2,
 \qquad P_2=\mathbb E_{x,h} F(h)u(x)u(x+h).
$$
If $L(c,b)\ge s>0$ and $P_2\le s/(4U)$ then there is a subhost $C$ with at most $r+1$ added interval constraints, with **both**
$$
 \frac{|C|}{p}\ge\frac{s}{32Uw},\qquad
 \frac{|A\cap C|}{|C|}-a\ge\sqrt{\frac{s}{32Uw\mu}}.                 \tag{2}
$$
The extra quadratic constraint, when needed, has curvature $c$ up to sign. The hypothesis concerns the amount of squared derivative coefficient on a single affine frequency line, weighted by the current tent.

For a proof put $g(x)=u(x)e_p(-cx^2)$, $e(t)=|\widehat g(t)|^2$. After removing a unit phase depending on $h$, the derivative coefficient is the Fourier series in $h$ with coefficients $\widehat g(t)\overline{\widehat g(t-b)}$. Expand its squared modulus against $F$. Since $\widehat F\ge0$, absolute values and Cauchy–Schwarz in the pair $(t,t')$ give
$$
 L(c,b)\le\sum_{t,t'}\widehat F(t-t')e(t)e(t')
 \le U\max_v\sum_t\widehat F(v-t)e(t).
$$
The second squared factor in the Cauchy–Schwarz argument is the first with both indices shifted by $b$. Choose a maximizing $v$. Take independent uniform translations of the $r$ intervals of length $H+1$ in the parent frequency coordinates, with common preimage $W$. Put $\rho=((H+1)/p)^r$ and $z_W=|W\cap\Omega|/p$. Two points at difference $h$ belong to $W$ together with probability exactly $\rho F(h)$. Hence for $s_W=|\mathbb E_p g(x)e_p(-vx)1_W(x)|$ and $d_W=\mathbb E_p u1_W$,
$$
 \mathbb E s_W^2\ge\rho s/U,\quad \mathbb E d_W^2=\rho P_2,\quad
 \mathbb E z_W=\rho w,\quad \mathbb E z_W^2\le\rho w\mu .
$$
The coefficient in the first equation is localized on $W\cap\Omega$ because $u$ vanishes off the parent. On every window let $D_W$ be the largest nonnegative discrepancy $\mathbb E_p u1_W1_{cx^2+vx\in I}$ over rotated semicircles $I$, allowing the empty cell. The [signed semicircle inequality](LOCAL_PHASE_SELECTION_20261211.md) gives $s_W\le2D_W-d_W\le2D_W+|d_W|$, including for constant phase. The $L^2$ triangle inequality and the assumed upper bound for $P_2$ imply $\mathbb E D_W^2\ge\rho s/(16U)$. For one maximizing cell on each window put $z_C=|C|/p$, taking zero if empty. Since $D_W\le z_C\le z_W$, cells of size $z_C<s/(32Uw)$ contribute at most $[s/(32Uw)]\mathbb E z_W=\rho s/(32U)$ to this second moment. On the remaining cells $\mathbb E z_C^2\le\rho w\mu$, so one also has $D_W/z_C\ge\sqrt{s/(32Uw\mu)}$. This proves (2).

For the [regular linear parent reached by the width-based tests](LOCAL_INVERSE_REGULAR_LEDGER_20261211.md), the centered quartic statistic is the sum over $h,t$ of the squared derivative coefficients times $F(h)\cos(4\pi th/p)$, with normalized average in $h$ and ordinary sum in $t$. Fourier inversion for the autocorrelation of $u(x)u(x+h)$ at shift $2h$ proves this exactly. If a collection of $k$ affine lines carries at least $\theta a^4 w\mu$ of the negative real contribution, some line has $s\ge\theta a^4w\mu/k$. Thus (2) gives a density gain of at least $\sqrt{\theta a^3/[32kw(1-a)]}$ when its pair condition holds. In particular, if $P_2\le\delta a^2w\mu$ and $4\delta k w(1-a)\le\theta a$, that condition holds. On the width-based parent (3) of the linked ledger bounds the mass cost in (2). The quartic deficit alone supplies the total negative contribution. A positive fraction on sufficiently few lines and the stated relation to the pair error still require proof.

## Handling a large pair count on the same windows

There is a second way to use the line in (2) when $P_2$ is large. Put
$$
 J=\mathbb E_{x,h}F(h)u(x)1_\Omega(x+h).
$$
If $T_0=P_2+aJ>0$, one of the linear windows above satisfies
$$
 z_W\ge T_0/(2w),\qquad
 \Delta_W(\Delta_W+a)\ge T_0/(2w\mu),\quad
 \Delta_W=|A\cap W|/|\Omega\cap W|-a>0.                         \tag{3}
$$
Indeed $\mathbb E z_W d_W=\rho J$, so $\mathbb E d_W(d_W+a z_W)=\rho T_0$. The second factor is the ambient occupied mass of the window. Terms with $d_W<0$ are nonpositive. Positive terms with $z_W<T_0/(2w)$ contribute at most $[T_0/(2w)]\mathbb E z_W=\rho T_0/2$ since the product is at most $z_W^2$. On the remaining positive windows the product equals $z_W^2\Delta_W(\Delta_W+a)$. Use $\mathbb E z_W^2\le\rho w\mu$ to obtain (3).

Consequently $L(c,b)\ge s>0$ and **just the boundary estimate** $a|J|\le s/(8U)$ give one linear or mixed child such that
$$
 |C|/p\ge s/(32Uw),\qquad \Delta(\Delta+a)\ge s/(32Uw\mu),\qquad\Delta>0.    \tag{4}
$$
When $P_2\le s/(4U)$ use (2). Otherwise $T_0>s/(8U)$ and (3) applies. On the regular parent at its width-based radius, the mean-zero identity changes $J$ into $\mathbb E F(h)u(x)(1_\Omega(x+h)-1_\Omega(x))$. The inner regular shrink contains all but $O(a^2w/L)$ ambient mass of the host and has $x+h\in\Omega$ for every $h$ in the tent support, where $L=\log p$. Thus $a|J|\ll a^3w\mu/L$. For $s=\theta a^4w\mu/k$ the boundary estimate holds uniformly whenever $kw/(\theta L)\to0$, in particular for fixed $k$ and $\theta>0$. Under this line capture one has
$$
 \Delta\ge\frac{\sqrt{a^2+\theta a^3/[8kw(1-a)]}-a}{2}.
$$
If $kw=O(\theta a)$ this is a multiplicative density increase. The surviving host has the explicit mass in (4). It may include a quadratic interval. Applying another linear-parent step after such a choice would require a further argument. The signed quartic bound does not yet imply the needed concentration on lines.

Cauchy–Schwarz in $x$ bounds each derivative coefficient by $U$, so an individual line has $L(c,b)\le\mu U^2$. Capturing $\theta a^4w\mu$ necessarily requires $kw\ge\theta a^2/(1-a)^2$. Thus the relevant count of lines can grow on small hosts. More generally the gain in (4) is $\gg\min\{\theta a^2/(kw),\sqrt{\theta a^3/(kw)}\}$, so $kw/\theta=o(\sqrt a)$ suffices for $\Delta/a^{3/2}\to\infty$ as $a\to0$. Even $kw/\theta\le\sqrt a$ gives $|C|/|\Omega|\ge a^{5/2}\mu/(32w)$ from (4). The $r$ new linear intervals use the original parent directions. The intersection of two circular intervals in each such coordinate has at most two interval components, so $C$ splits into at most $2^r$ cells, each using at most $r$ linear intervals and one further degree-at-most-two interval. Components with density below $a+\Delta/2$ account for at most half the total positive signed discrepancy $|C|\Delta$ when summing their signed contributions. Some remaining component $C'$ has $\Delta_{C'}\ge\Delta/2$ and $|C'|/|\Omega|\ge(|C|/|\Omega|)\Delta/2^{r+1}$. In the displayed regime the width-based bound $\mu/w\ge(ca^2/(r\log p))^r$ thus gives log relative size loss $O(r\log(2r\log p/a)+\log(2/a))$. This controls the complexity of the individual refinement even for growing $k$.

## Cancellation within a nonhorizontal frequency line

The line criterion measures nonnegative squared derivative mass. The signed contribution of the whole line to the quartic has a separate upper bound. For $c\ne0$ let
$$
 Z(c,b)=\mathbb E_h F(h)e_p(2h(2ch+b))
       \left|\mathbb E_x u(x)u(x+h)e_p(-(2ch+b)x)\right|^2 .
$$
Then $|Z(c,b)|\le U^2/\sqrt p$. Indeed after removing its unit phase the inner derivative has Fourier coefficients $\widehat g(t)\overline{\widehat g(t-b)}$ in $h$, of absolute sum at most $U$ by Cauchy–Schwarz and Parseval. Its squared modulus has Fourier absolute sum at most $U^2$. Multiplying by $F$ preserves that bound since the Fourier coefficients of $F$ are nonnegative and sum to one. The remaining quadratic phase has nonzero curvature $4c$, so each complete Fourier average has magnitude $p^{-1/2}$.

For a union of $k$ distinct such lines the signed contribution has absolute value at most $kU^2/\sqrt p+\binom k2 U^2/p$. Two different lines meet in at most one point. The omitted multiplicity when passing to their union is bounded by the number of intersecting pairs, and each point carries at most $U^2/p$. On the regular counterexample parents in the linked ledger $\mu/w\ge\exp[-L^{o(1)}]$ and $a\gg_\epsilon1/L$. Therefore a union with $k\le p^{1/2-\delta}$ for any fixed $\delta>0$ contributes $o(a^4w\mu)$ to the **signed** quartic. A few nonhorizontal lines can supply the nonnegative mass required by (2) or (4) while their positive and negative terms nearly cancel. They cannot account for the net deficit by summing their entire signed contributions. The [regular-parent pair variance bound](LOCAL_INVERSE_REGULAR_LEDGER_20261211.md#a-regular-parent-with-small-pair-variance) now also controls horizontal lines and more generally rules out the sufficient sparse regime above on the selected counterexample parents.

## The negative quartic requires many different products of step and frequency

In the signed quartic every point with the same product $ht=q$ has exactly the same phase $e_p(2q)$. How much *unsigned* derivative mass can such products carry? Write
$$
 Q(h,t)=|\widehat{u(\cdot)u(\cdot+h)}(t)|^2,\qquad
 K_q=\frac1p\sum_{h\ne0}F(h)Q(h,q/h),\qquad M=\sum_{q\in\mathbb F_p} K_q .
$$
For a product tent on a linear parent, every set of $k$ nonzero products satisfies
$$
 \sum_{q\in E}K_q\le \frac{kM}{p}
       +\left(\frac{3}{p-1}\right)^{1/4} k^{3/4}
          \left(U^2-\frac{\mathbb E u^4}{p}\right),\qquad k=|E|.                 \tag{5}
$$
In particular, on the regular parents of the [width-based reduction](LOCAL_INVERSE_REGULAR_LEDGER_20261211.md), any $k\le p^{1/3-\delta}$ with fixed $\delta>0$ accounts for $o(a^4w\mu)$ even before taking signs. Hence a fixed fraction of the negative quartic contribution requires at least $p^{1/3-o(1)}$ distinct products. This is a restriction on the location of the deficit. One affine line can traverse many products.

To prove the bound, introduce the difference $d$ between the two variables when expanding the square in $Q$. The sum at fixed $d$ is the autocorrelation at displacement $h$ of $x\mapsto u(x)u(x+d)$. Fourier inversion in $h$ and Parseval give the exact identities
$$
 Q(h,t)=\frac1p\sum_{d,s}Q(d,s)e_p(sh-dt),\qquad
 \frac1p\sum_{d,s}Q(d,s)=U^2,\qquad \sum_s Q(0,s)=\mathbb E u^4 .
$$
Thus the squared derivative coefficients equal their own Fourier transform for the pairing $sh-dt$, with the factor $1/p$ in two dimensions. Define $C_0(h)=\mathbb E_x u(x)^2u(x+h)^2=\sum_t Q(h,t)$. For $S\subseteq\mathbb F_p$, write $M_S=\mathbb E_h1_S(h)F(h)C_0(h)$. On an arbitrary graph $t=\phi(h)$ over $S$, the $d=0$ term contributes exactly $M_S/p$. If
$$
 \max_{d\ne0,s}\left|\mathbb E_h1_S(h)e_p(sh-d\phi(h))\right|\le\eta ,
$$
then the remaining contribution has magnitude at most $\eta(U^2-\mathbb E u^4/p)$. Indeed expansion of $F$ merely shifts $s$, and $\sum_v|\widehat F(v)|=F(0)=1$. For instance a full graph of a quadratic polynomial of nonzero leading coefficient has $\eta=p^{-1/2}$ by the complete quadratic Gauss sum. This graph test applies to real $u$ without progression-freeness.

For the stronger joint estimate on nonzero products, put $B(m,n)=p^{-1}\sum_{h\ne0}e_p(mh+n/h)$. Orthogonality gives
$$
 \sum_{m,n}|B(m,n)|^4=\frac{3(p-1)(p-2)}{p^2}<3 .
$$
Indeed the numerator counts nonzero $x,y,z,v$ with equal sums $x+y=z+v$ and equal reciprocal sums. There are $(p-1)^2$ solutions with zero common sum. Otherwise the two products are equal and the pairs agree up to order. Each nonzero common sum gives $2(p-2)-1$ ordered solutions. Scaling $h$ shows that $\sum_{q\ne0}|B(m,-dq)|^4\le3/(p-1)$ for every $d\ne0,m\ne0$, since each nonzero $m$ gives the same sum. For $m=0$ each term has modulus $1/p$, also giving the bound.

Now $M=M_{\mathbb F_p^\times}$. Insert the Fourier identity for $Q$ in $K_q$ and expand $F$. After subtracting the $d=0$ term $M/p$, the result is a sum over $d\ne0,s,v$ of $B(s+v,-dq)$ with nonnegative weights $Q(d,s)\widehat F(v)/p$. The weights sum to $U^2-\mathbb E u^4/p$. The triangle inequality in $\ell^4(q\ne0)$ bounds the norm of $K_q-M/p$ by this sum times $(3/(p-1))^{1/4}$. Hölder on $E$ proves (5).

Finally $M\le\mu U$ since $|u|\le1$, and $U^2/(a^4w\mu)\le w/(a^2\mu)=p^{o(1)}$ under the regular-parent budgets. The two terms of (5) are therefore negligible at the claimed cutoff. The omitted steps $h=0$ and the product $q=0$ contribute with positive sign to the quartic, so neither can supply its deficit.

## Additive structure of a set carrying derivative mass

Let $\Gamma$ be any subset of the step-frequency plane. Define its additive energy $E^+(\Gamma)$ to be the number of ordered quadruples in $\Gamma$ satisfying $z_1+z_2=z_3+z_4$. Its covered mass satisfies
$$
 L_\Gamma=\frac1p\sum_{(h,t)\in\Gamma}F(h)Q(h,t)
 \ \le\ U^2\left(\frac{E^+(\Gamma)}{p^3}\right)^{1/4}.                  \tag{6}
$$
Indeed, put $B_\Gamma(d,s)=p^{-1}\sum_{(h,t)\in\Gamma}e_p(sh-dt)$. Orthogonality in the two coordinates gives $\sum_{d,s}|B_\Gamma(d,s)|^4=E^+(\Gamma)/p^2$. The Fourier identity for $Q$ expresses $L_\Gamma$ as $p^{-1}\sum_{d,s}Q(d,s)\sum_v\widehat F(v)B_\Gamma(d,s+v)$. Translation in $s$ preserves the $\ell^4$ norm, and the nonnegative coefficients $\widehat F(v)$ sum to one. Also $Q(d,s)\le U^2$ by Cauchy–Schwarz, and $\sum_{d,s}Q(d,s)=pU^2$, giving $\|Q\|_{4/3}\le p^{3/4}U^2$. Hölder proves (6), with all norms here taken using counting measure.

For the graph of a function $t=\phi(h)$ on $S$, (6) gives a statement about repeated differences. Suppose $U>0$ and $L_\Gamma\ge\gamma U^2$ with $\gamma>0$. Write $r_v(b)$ for the number of $h,h+v\in S$ with $\phi(h+v)-\phi(h)=b$. Then
$$
 \sum_v\max_b r_v(b)\ \ge\ \frac1p\sum_{v,b}r_v(b)^2
 =\frac{E^+(\Gamma)}p\ \ge\ p^2\gamma^4.
$$
Here $\sum_b r_v(b)\le p$ for each $v$. Consequently at least $p\gamma^4/2-1$ nonzero shifts $v$ have some value $b$ repeated for at least $p\gamma^4/2$ starting points. Indeed the maximum for any one shift is at most $p$, and shifts below the stated threshold contribute at most half the lower bound for the sum.

On the regular counterexample parents, if one graph carries at least $p^{-o(1)}a^4w\mu$, then $\gamma=L_\Gamma/U^2\ge p^{-o(1)}$. Such a graph has $p^{3-o(1)}$ additive quadruples and $p^{1-o(1)}$ nonzero shifts with a difference repeated $p^{1-o(1)}$ times. The same conclusion applies to at least one member of a union of $p^{o(1)}$ graphs carrying this amount, by nonnegativity and averaging. The quartic deficit by itself gives no such graph. Equation (6) applies to the union at any size, while the repeated-difference conclusion uses the single-valued graph property.

High additive energy alone permits very small intersection with every affine line. Take $m=\lfloor\sqrt p\rfloor$, $S=[0,m^2)\subset\mathbb F_p$, and $\phi(i+mj)=j$ for $0\le i,j<m$. The invertible linear map $(i,j)\mapsto(i+mj,j)$ sends the square $[0,m)^2$ bijectively onto this graph. Every line meets the square in at most $m$ points, by fixing one coordinate and solving for the other. The square has additive energy $[(2m^3+m)/3]^2$, since each coordinate contributes $m^2+2\sum_{i=1}^{m-1}i^2$ and the pair sums in that coordinate do not wrap. Thus the graph has energy $(4/9+o(1))p^3$, and any $k$ affine lines cover at most $km$ graph points. This example concerns the information in (6) alone. Whether an actual progression-free input puts substantial derivative mass on a graph of this shape remains open.

[Finite cell, derivative and tip checks](../../verification/scripts/verify_completion_cell_increment_20261211.py)
