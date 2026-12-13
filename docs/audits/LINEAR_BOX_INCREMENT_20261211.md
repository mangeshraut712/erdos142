# A low completion mean gives a density increment for arbitrary fixed linear rank

11 December 2026. The linear generators can wind around the field in any directions. Averaging over independently translated coordinate intervals finds one cell with a cubic deficit and almost the original density. A lattice model for that cell lets the three-term almost-periodicity theorem produce a denser subhost in the original field.

## Statement

Fix $r\ge1$ and $\epsilon>0$. Let $\Omega\subseteq\mathbb F_p$ be an intersection of $r$ linear circular-interval constraints, with nonzero generators $\xi_j$, $N=|\Omega|$, $w=N/p$, satisfying T5. Let $\epsilon/(2\log N)\le a=|A|/N\le4/5$, let $H=\lfloor a^2 N/(48r\log p)\rfloor$, and use the original product tent $F(h)=\prod_j f_H(\xi_jh)$, $\mu=\mathbb E_h F(h)$, with $f_H(s)=(1-|s|_p/(H+1))_+$. Write $T$ for the weighted four-slot host count and $m$ for its off-diagonal completion mean. If $m\le2a^3 T/w$, then for all sufficiently large $p$ there is a subhost $C$ defined by linear interval constraints with
$$
 \frac{|A\cap C|}{|C|}\ge(1+c_r)a,\qquad
 \operatorname{rank}(C)\le r+O_r(\log^8(2/a)),\qquad
 \log(N/|C|)\le O_r\big(\log^{10}(2/a)+\log\log p+\log(1/w)\big).        \tag{1}
$$
Here $c_r>0$ depends only on the fixed rank. The result needs no progression-freeness beyond the displayed low-mean assumption. It includes repeated generators. On reachable parents of fixed linear rank, the child rank and log inverse ambient mass remain $o(\sqrt{\log p})$. Its rank may grow with $1/a$, so the fixed-rank constants cannot be used uniformly across all later steps. The [single-interval and common-direction results](LINEAR_TENT_INCREMENT_20261211.md) have an absolute gain in their respective regimes.

## From the original mean to a cubic deficit

Put $P=1_\Omega$, $B=1_A$, $u=B-aP$ and $Y_S=\mathbb E_{x,h}F(h)\prod_{i\in S}u(x+ih)$ for the four three-slot sets $S\subset\{0,1,2,3\}$. The part of $\Omega$ within $3H$ of a defining interval endpoint has ambient measure $b\le6rH/p=O(a^2w/\log p)$, using at most $2r$ end slivers and counting overlaps. Full-interval constraints may be ignored in this boundary operation. Denote its occupied measure by $b_A$. If $b_A>a^3w/1000$, discard slivers of density below $2a$. Their total occupied measure is at most $2a\cdot6rH/p=o(a^3w)$. One remaining sliver then has both density at least $2a$ and relative mass at least $a^3/(4000r)$ for large $p$. This gives (1) by a same-rank replacement. Suppose henceforth $b_A\le a^3w/1000$.

Restoring the diagonal and removing the fourth host indicator in the four three-occupied counts costs at most $4aw/p+4\mu b_A$. Indeed an occupied anchor can lose a host neighbor on the support of $F$ only on the boundary just defined. The tent has anchored mean $\mu$ at each vertex. Thus the sum of unrestricted three-occupied counts is at most $2a^3w\mu+4aw/p+4\mu b_A$, since $T\le w\mu$. In their expansion using $B=aP+u$, each constant term is at least $a^3(w-b)\mu$. In the one- and two-$u$ terms the cost of removing the remaining host factors is at most $\mu(b_A+ab)$ per term before its powers of $a$. The unrestricted one-point terms vanish. The unrestricted two-point terms are nonnegative by Fourier positivity of $F$ and the formula $\sum_t|\widehat u(t)|^2\widehat F((i-j)t)$. Consequently
$$
 \sum_S Y_S\le-2a^3w\mu+4aw/p+4\mu b_A+4a^3b\mu
                    +12(a+a^2)\mu(b_A+ab)\le-a^3w\mu .
$$
For the diagonal, $a^2p\mu\to\infty$ by T5 and the [original tent mass bound](TRIANGLE_MOMENT_SELECTION_20261211.md). Fix a slot triple $S$ with $Y_S\le-a^3w\mu/4$.

## A cell selected with probability proportional to its squared size

Write $D=\max S-\min S\in\{2,3\}$, $L=D(H+1)$ and $I=[0,L)$. For uniform independent starts $t_j\in\mathbb F_p$ let $W_t=\{x:\xi_jx\in t_j+I\text{ for every }j\}$, $n_t=|W_t|$, and $M=p\mu_L$, where here $\mu_L=\mathbb E_h\prod_j f_{L-1}(\xi_jh)$. Give the starts probability proportional to $n_t^2$, denoted $\pi$. Zero-size cells have no weight. For one coordinate, the probability that all three points of a slot triple lie in the chosen interval is exactly $(L/p) f_H(\xi_jh)$: there is an adjacent pair of slots, and $6L<p$ excludes wrapped alternatives. For two points the analogous factor is $(L/p)f_{L-1}$ at their difference. Independence gives
$$
 \mathbb E_t n_t^2=(L/p)^r pM,\qquad
 \mathbb E_\pi \left[\frac{1}{n_t^2}\sum_{x,h}\prod_{i\in S}(u1_{W_t})(x+ih)\right]
 =Y_S/\mu_L.                                                               \tag{2}
$$
Sampling a uniform point of $W_t$ after $t\sim\pi$ gives a uniform point of the field. This follows also by translation invariance of starts under $t_j\mapsto t_j+\xi_j y$. In particular $\mathbb E_\pi a_t=aw$ for $a_t=|A\cap W_t|/n_t$.

Let $B_s=\{x:\max_j|\xi_jx|_p\le s\}$. Partition the coordinate cube $[-R,R]^r$ into boxes of side $s+1$. Subtracting any one point of a box takes every field point of that box into $B_s$. Thus $|B_R|\le\lceil(2R+1)/(s+1)\rceil^r |B_s|$. Also $\mu\ge2^{-r}|B_{\lfloor H/2\rfloor}|/p$ and $\mu_L\ge2^{-r}|B_{\lfloor(L-1)/2\rfloor}|/p$. It follows that $|B_{L-1}|\asymp_r M$ and $\mu_L/\mu\le C_r$. By (2) the expected negative of the displayed statistic is at least $c_* a^3w$, with fixed $c_*=1/(4C_r)>0$.

Here are the selection details. Denote the negative of the statistic by $Z_t$. It is at most one, since any two of the three slots determine $x,h$. More precisely $Z_t\le a^3+3a a_t^2$: a negative product has either three negative factors of magnitude at most $a$, or two occupied positive factors and a negative one. For $b_0>0$,
$$
 \pi(n_t\le b_0 M)\le b_0,\qquad
 \pi(W_t\subseteq\Omega,\ n_t\le b_0 M)\le b_0 w .
$$
These follow from $n_t^2\le b_0 M n_t$ on the event, (2), $\mathbb E_t n_t=p(L/p)^r$, and $\mathbb E_t |\Omega\cap W_t|=wp(L/p)^r$.

Choose a small constant $\eta>0$ as in the padding step below and $0<\kappa\ll_r\eta$. If some $n_t\ge M a^3w\lambda$, $a_t>(1+\kappa)a$, where $\lambda>0$ is a sufficiently small constant depending on $r,\eta$, then $\Omega\cap W_t$ gives the gain immediately and has size at least $a^4 w\lambda M$. Its at most $2r$ constraints fit the fixed-rank bound in (1). Otherwise this density cap holds outside a collection of $\pi$-mass at most $\lambda a^3 w$. Its contribution to $\mathbb E_\pi Z_t$ is at most that mass; on the capped cells use $Z_t\le13a^3$.

If a cell meets both $\Omega$ and its complement, some coordinate interval contains a parent endpoint. Every point of that cell then lies within $L$ of such an endpoint. The uniform-point marginal shows that the total $\pi$-mass of crossing cells is $O(rL/p)=o(w)$, in fact $O(a^2w/\log p)$. Interior cells have probability between $w-O(rL/p)$ and $w$. The total interior shortfall of $a_t$ below $a$, counting only positive shortfalls, is at most $\kappa aw+O(rL/p)+\lambda a^3w$. To see this, use $\mathbb E_\pi a_t=aw$, bound the contributions of crossing cells by their probability, and bound positive surpluses on capped interior cells by $\kappa a$ and on exceptional cells by one. Thus interior cells with $a_t<(1-\eta)a$ have mass at most $(\kappa/\eta+o(1)+\lambda/\eta)w$. Finally, interior cells with $n_t<sM$ have mass at most $sw$. Choose $s,\kappa/\eta,\lambda/\eta$ sufficiently small in terms of $c_*$. The discarded contributions to $\mathbb E_\pi Z_t$ are then below $c_*a^3w/2$, using the cap and its separately bounded exceptions. After discarding all exceptional uncapped cells as well, some interior cell $W=W_t$ therefore has
$$
 |W|\ge sM,\qquad |a_t-a|\le\eta a,\qquad Z_t\ge c_*a^3/2 .               \tag{3}
$$
In particular the chosen cell contains a fixed-$r$ fraction of the centered difference box $B_{L-1}$ and also of $B_L$ by the same box covering, regardless of where its coordinate intervals meet the cyclic line.

## Return from a prime-order model

A field-linear change of variable gives $\xi_1=1$, preserving every count and the form of the conclusion. Since $H/p=O(1/\log p)$, the chosen $L<p/12$ for large $p$. The [lattice box model](LINEAR_BOX_MODEL_20261211.md) embeds $W$ injectively in an auxiliary cyclic group of prime order $q\asymp_r |W|$. It preserves and reflects the linear equation of the selected slot triple. (Each solution corresponds to a unique ordered $x,h$.) Every character there pulls back on $W$ to a constant times $e(\sum_j \theta_j z_j)$, where $z_j$ is the integer coordinate of $\xi_j x$ in the lifted interval for $W$. Constants are allowed in the lifted coordinates.

Apply the [padding and three-term increment argument](LINEAR_TENT_INCREMENT_20261211.md) to this model with $W$ in place of the padded interval. Only the cardinality ratio, equation preservation and (3) are used before the final rounding of characters. In detail the centered triple on $G$ extended by zero is at most $-c'_r a^3$, since $|W|/q\gg_r1$. Fill $G\setminus W$ with independent Bernoulli variables of mean $a$. With positive probability the triple deficit persists after centering at its actual mean, and the outside discrepancy is at most $\eta a|J|$ on every candidate large Bohr translate $J$. The bounds needed for the bounded-differences and union estimates hold uniformly: $q\gg_r p\mu\ge p^{0.95}$ eventually, $a\gg_\epsilon1/\log p$, the allowed rank is $O_r(\log^8(2/a))$, and the minimal relative mass is $\beta=\exp(-O_r(\log^{10}(2/a)))$. Choose $\eta$ in terms of the fixed gain constant from the model deficit $c'_r$. There is no dependency cycle here: $s$ in (3) can be fixed in terms of $c_*$ alone, so the bound for $q/|W|$ is fixed before choosing $\eta$. The independent three-term input is [Bloom and Sisask, Lemma 7 and Proposition 15](https://msp.org/ent/2023/2-1/ent-v2-n1-p02-s.pdf).

Eliminating the outside fill gives a translate $J$ of a regular Bohr set of rank $d=O_r(\log^8(2/a))$ on $G$, of size at least $\beta q$, with discrepancy from $a$ on $J\cap W$ at least $c''_r a|J|$. Write its chordal width as $\nu$. Since $q$ is prime, a nontrivial defining frequency takes every value, and $\nu\ge\beta$ for large $q$. Put $\zeta=c''_r a/(1000d)$, with $c''_r\le1$. Shrinking the width by $1-\zeta$ loses at most $100d\zeta |J|$ points by regularity. Round each real coefficient $\theta_j$ of each character to the nearest multiple of $1/p$. Partition each of the $r$ lifted coordinate intervals into subintervals of length at most $\zeta\nu p/(4\pi r)$; this bound tends to infinity. On each resulting chart, align the constant of each rounded phase at its coordinate corner. The chordal phase error is at most $\zeta\nu/2$ throughout the chart. The rounded phases are field-linear because $z_j-\xi_j x$ is constant modulo $p$ on the chart. Their cutoff $(1-\zeta/2)\nu$ gives a union sandwiched between $J_{1-\zeta}\cap W$ and $J\cap W$. The number $K$ of charts has $\log K=O_r(\log^{10}(2/a))$, and each uses $r$ field-linear interval conditions. The surviving discrepancy is at least $c''_r a|J|/2$; all cells together have cardinality at most $|J|$. Discard cells of density below $(1+c''_r/4)a$. One remaining cell has both this density gain and at least $c''_r a |J|/(4K)$ points. This is an actual subhost of $W\subseteq\Omega$.

Finally $M\ge p\mu$ and $\log(1/\mu)\le r[\log(1/w)+2\log(1/a)+\log(48r)+\log\log p]$. Using this in (3), in the immediate-cap branch, and in the final cell-size estimate proves (1). Uniform gains for arbitrarily increasing rank or for quadratic defining constraints remain open. [Linear box localization checks](../../verification/scripts/verify_linear_box_localization_20261211.py)


## A rank-independent deficit on occupied pairs

There is a further reduction valid even when the linear rank $r$ grows within T5. Here the density gain and the deficit fraction have *absolute* constants. On the same low-mean input, for all sufficiently large $p$ at fixed $\epsilon$, one of the following holds:

* A subhost obtained by intersecting the parent with $r$ intervals of width $H+1$ has density greater than $(1+10^{-4})a$ and relative mass at least $10^{-5}a^3\mu$.
* There is a cell $W\subseteq\Omega$ cut out by $r$ intervals of width $H+1$, with $|W|\ge p\mu/50$ and $0.9a\le |A\cap W|/|W|\le(1+10^{-4})a$. There is an integer $j\in\{-2,-1,2,3\}$ such that for independent uniform $X,Y\in A\cap W$,
  $$
       \Pr[(1-j)X+jY\in A]\le 3a/4.                                      \tag{4}
  $$
  For every pair of points in $W$, all four corresponding slots lie in $\Omega$.

To prove this, restore the diagonal to the *nonnegative* four three-occupied counts with the missing host slot retained. Their sum is $wm+4aw/p\le2a^3 w\mu+4aw/p$, because $T\le w\mu$. As $a^2p\mu\to\infty$ uniformly under T5, some triple has count at most $0.51a^3 w\mu$. Choose two adjacent slots $i,i+1$ of that triple and call their entries $x,y$. The third is $(1-j)x+jy$ for one of the listed $j$. Take independent uniform starts for the original coordinates, now with window width $H+1$ in each. Put $n_t=|W_t|$, $M=p\mu$, and again bias the starts by $n_t^2$. The probability of the **adjacent pair** lying in a given translated box, averaged over its starts, is $((H+1)/p)^r F(y-x)$. Thus the $\pi$-average of the following nonnegative quantity is at most $0.51a^3 w$ with no rank-dependent factor:
$$
 C_t=\mathbb E_{x,y\in W_t}B(x)B(y)B((1-j)x+jy)P(\text{remaining slot}).
$$
As before, the uniform-point marginal is uniform in the field, $\pi(n_t\le bM)\le b$, and the interior version is bounded by $bw$.

Let $\lambda=10^{-5}$ and $\kappa=10^{-4}$. If the cap $a_t\le(1+\kappa)a$ fails on a cell with $n_t\ge\lambda a^2wM$, then $\Omega\cap W_t$ gives the first alternative, since it contains more than $a n_t$ occupied points. All exceptional uncapped cells otherwise have total probability at most $\lambda a^2w$. Call a cell safe if every pair in it extrapolates to four host slots. A point of $\Omega$ farther than $4H$ from each exterior in its defining coordinates forces every cell containing it to be safe: the other anchor differs by at most $H$ per coordinate, and the extrapolation departs by at most $3H$ more. Whole-field constraints have no exterior. The omitted host mass is $b\le 8rH/p=O(a^2w/\log p)$. Safe cells are inside $\Omega$ (use diagonal pairs), so $w-b\le\pi(\mathrm{safe})\le w$. The contribution of their complement to $\mathbb E_\pi a_t$ is at most $b$ by the uniform marginal and the same interior argument.

Consequently $\mathbb E_\pi[(a-a_t)_+1_{\mathrm{safe}}]\le b+\kappa aw+\lambda a^2w$, by subtracting the safe mean from $a\pi(\mathrm{safe})$ and bounding positive surpluses on capped and exceptional cells. Safe cells with $a_t<0.9a$ therefore have total probability at most $10(b/a+\kappa w+\lambda aw)$. Safe cells with $n_t<M/50$ have probability at most $w/50$. Discard those two sets and the uncapped exceptions. The survivors have probability at least $0.94w$ for large $p$, with all constants independent of $r$. On one surviving cell, $C_t\le(0.51/0.94)a^3$. There the host test is identically one. Conditioning the two anchors on occupation divides by $a_t^2\ge0.81a^2$, proving (4).

This removes the factor $\mu_L/\mu$ from the deficit at growing rank by using a common window only for the two adjacent slots. The third point can lie outside $W$. Converting this particular deficit into a uniform, inexpensive increment requires an estimate for the distribution of occupied pair sums on that larger set. The fixed-rank padding proof uses a common window for all three slots and does not give that estimate at growing rank.

The deficit can also be measured against a local probability distribution on the **same** cell. Allow the gain alternative to use a translate of a nonzero scalar dilate of the width-$H+1$ box before intersecting with $\Omega$. This still adds only $r$ linear interval constraints and gives the same mass and gain. Otherwise one may choose the good cell above so that
$$
 \theta=\Pr[(1-j)X+jY\in A]\le0.70a,\qquad
 \theta_0=\Pr[(1-j)X_0+jY\in A]\ge0.95a,                                \tag{5}
$$
where $X_0$ is independent and uniform on $W$, and $X,Y$ are independent and uniform on $A\cap W$.

Indeed the unrestricted two-occupied count at slots $i+1,i+j$ is at least $(1-o(1))a^2w\mu$. Expand $B=aP+u$. The unrestricted $u,u$ term is nonnegative by Fourier positivity of the original linear tent. The $P,P$ term before its $a^2$ factor is at least $(w-b)\mu$; dropping the host test from a cross term costs at most $(1+a)b\mu$, where $b=O(a^2w/\log p)$ is the collar mass above. The single-point centered mean is zero. These errors are $o(a^2w\mu)$ after restoring the density factors, uniformly in $r$. The adjacent-window identity turns this two-occupied estimate into $\mathbb E_\pi[a_t\theta_{0,t}]\ge(1-o(1))a^2w$. Set the contribution to zero on cells with no occupied point. For each fixed $y$, as $x$ runs over $W$, $(1-j)x+jy$ runs bijectively over a translate of a dilate of $W$. Thus $\theta_{0,t}\le(1+\kappa)a$ outside the tiny-cell event, unless one such translate already gives the allowed gain. Using $\pi(\mathrm{tiny})\le\lambda a^2w$ and $\mathbb E_\pi a_t=aw$ gives
$$
 \mathbb E_\pi a_t [(1+\kappa)a-\theta_{0,t}]_+
       \le(\kappa+\lambda+o(1))a^2w .
$$
Among the previous survivors with $a_t\ge0.9a$, those with $\theta_{0,t}<0.95a$ therefore have mass below $0.004w$ for sufficiently large $p$. The others have mass at least $0.93w$. On one of them $C_t\le(0.51/0.93)a^3$, which yields the first inequality of (5).

In particular let $\lambda_W$ be the distribution of $(1-j)X_0+jY$ and $\nu_W$ that of $(1-j)X+jY$. Define $f=\nu_W/\lambda_W$ on the support of $\lambda_W$. Then $0\le f\le1/a_t$ and $\mathbb E_{\lambda_W}f=1$. Equations (5) give $\mathbb E_{\lambda_W}[(1-f)1_A]\ge a/4$, while $0.95a\le\lambda_W(A)\le(1+\kappa)a$. For $k=\lceil\log(2/a)\rceil$, conditional Jensen therefore yields
$$
 \|(1-f)_+\|_{L^k(\lambda_W)}
 \ge \lambda_W(A)^{1/k}\frac{a}{4\lambda_W(A)}
 \ge \frac{1}{4e(1+\kappa)} .
$$
The last step uses $\lambda_W(A)\ge a/2$. This positive constant for the ratio of two actual convolution measures is uniform in the rank. It identifies a local inverse question: does the deficit force an inexpensive increment on the parent when the number of linear generators grows? The normalization by $\lambda_W$ is essential. Existing unbalancing results for spectrally nonnegative functions cannot directly be applied to this ratio without a further argument.

One may center **both** occupied anchors on the same window. In the gain alternative, allow the two nonzero dilations $1-j$ and $j$ in addition to the original window. Write $\theta_{uv}$ for the target probability with source choices $u,v\in\{0,1\}$, where 0 is uniform on $W$ and 1 is uniform on its occupied subset. Interchanging the two anchors in the two-occupied count gives the identical estimate for $\theta_{10}$. This uses Fourier positivity of $F$ for the other nonzero slot difference. On all nontiny cells the dilated-window cap gives $\theta_{00}\le(1+\kappa)a$. Discard at most $0.004w$ for each reference probability below $0.95a$; at least $0.93w$ of the original $0.94w$ survives both discards. Selecting by the same nonnegative three-occupied average gives one window with
$$
 \theta_{11}\le0.70a,\qquad
 \min(\theta_{10},\theta_{01})\ge0.95a,\qquad
 \theta_{11}-\theta_{10}-\theta_{01}+\theta_{00}<-0.19a.                   \tag{6}
$$
The last expression is the mass assigned to $A$ by the convolution of two dilates of the *same centered signed probability measure*, namely the probability measure of $A\cap W$ minus that of $W$. If $\lambda_{00}$ denotes the probability law of the extrapolated point for two uniform anchors, this convolution is supported on its support. Its density with respect to $\lambda_{00}$ has mean zero, and its negative part has $L^k(\lambda_{00})$ norm at least $0.19/[e(1+\kappa)]$ for the same $k$. Indeed $\theta_{00}^{1-1/k}\le[(1+\kappa)a]^{1-1/k}$ in Hölder's inequality and $a^{1/k}\ge e^{-1}$. This stronger form leaves the actual convolution fibers and the rank-independent deficit explicit.

There is also a formulation with uniform measure on $W$ itself. Put $U=A\cap W$, $b=|U|/|W|$, and $H_W(x)=\mathbb E_{y\in U}1_A((1-j)x+jy)$. This is an ordinary additive cross-correlation after scalar changes of variables. Its means on $W$ and $U$ are respectively $\theta_0$ and $\theta$. Jensen on $U$ and $b\ge a/2$ give
$$
 \|(1-H_W/\theta_0)_+\|_{L^k(W)}
       \ge b^{1/k}(1-\theta/\theta_0)\ge 5/(19e).
$$
The variance on $W$ is at least $b(\theta_0-\theta)^2/(1-b)$ by conditioning on membership in $U$. This version uses a single scalar normalization. The cross-correlation has two different inputs, so its Fourier transform need not be nonnegative.
