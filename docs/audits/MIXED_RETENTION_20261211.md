# Reducing mixed-tent smoothing to one-dimensional frequencies

11 December 2026. A measure on the field of linear frequencies gives a necessary test for every smoothing set in the two-dimensional field. Conversely, a one-dimensional interval intersection that passes the test with sufficient margin gives an actual mixed-host increment at a quantified cost. The reduction uses the original tent at its original radius and sums all its modes. A bounded signed example on a rank-two mixed presentation shows that even unrestricted smoothing sets can fail the test.

## A marginal from the original negative cubics

Use the [signed cubic expansion](CUBIC_SELECTION_20261211.md) for the host of rank $r=d+s$, $k=d+2s$ tent factors, radius $H$ and $\eta=(H+1)/p$. Write $u=1_A-a1_\Omega$, $w=|\Omega|/p$, $U=\mathbb E|u|^2=wa(1-a)$, $\rho=\mathbb E|u|=2U$. Suppose $-Y\ge D>0$. The reachable small-boundary branch supplies $D=a^3 w\mu$.

For each slot triple $S=\{i,j,k'\}$ in increasing order put $d_l=(j-k',k'-i,i-j)_l$. Choose the first adjacent pair $b,b+1$ in $S$. Assign $\theta_b=-\beta$, $\theta_{b+1}=\beta$, and $\theta=0$ at the remaining slot $l_0$. Thus $\sum l\theta_l=\beta$ and $d_{l_0}=-1$. For a mode $\omega=(C,N,\beta)$, the three chirps at parameter $t$ are
$$
 \alpha_l=h_l+(0,d_l t),\qquad h_l=(-\gamma_l,-\theta_l),\qquad
 \gamma_l=\frac{N-(j'+k'')C}{(l-j')(l-k'')},\quad \{j',k''\}=S\setminus\{l\}.
$$
In particular the linear frequency at $l_0$ is exactly $-t$. Let $n_{S\omega t}=(-\operatorname{Re}\prod_{l\in S}Q(\alpha_l))_+$ and define
$$
 \nu(t)=\sum_{S,\omega}\lambda_\omega n_{S\omega t},\qquad
 d_\nu(h)=\sum_t\nu(t)[1-\cos(2\pi th/p)] .
$$
Here $\lambda$ includes all coincidences of tent modes and $\sum_\omega\lambda_\omega=1$. Given nonempty $W\subseteq\mathbb F_p$ define
$$
 E_\nu(W)=\mathbb E_{v,v'\in W}d_\nu(v-v')
 =\sum_t\nu(t)(1-|\mathbb E_W e_p(tv)|^2).
$$
This uses the actual negative weights even if the three curvatures differ.

## Every smoothing set has a one-dimensional slice

For any nonempty $V\subseteq\mathbb F_p^2$ of density $\beta_V$, put $r_V(\alpha)=1-|\mathbb E_V e_p(\alpha\cdot z)|^2$. Write $L(V)$ for the [three-factor negative-mass loss](PARABOLA_SMOOTHING_20261211.md), obtained by weighting $1-\prod_l(1-r_V(\alpha_l))$ with $\lambda_\omega n_{S\omega t}$. There is a vertical slice $W$ of $V$ with
$$
 |W|/p\ge\beta_V/2,\qquad E_\nu(W)\le 2L(V).                         \tag{1}
$$
An intersection of $R$ circular interval conditions on $V$ gives at most $R$ linear circular interval conditions on that slice.

Indeed, condition on the first coordinate $s$ of a uniform point of $V$, so the conditional second coordinate is uniform on its nonempty slice $W_s$. Conditional variance for the unit character with frequency $\alpha_{l_0}$ gives $\mathbb E_s r_{W_s}(t)\le r_V(\alpha_{l_0})$ because its first-coordinate factor is constant on the slice. The loss for the triple dominates this last variance. Thus $\mathbb E_s E_\nu(W_s)\le L(V)$. The slices of size below $\beta_Vp/2$ have total probability less than $1/2$, which gives (1).

There is also a test using only the marginal, without constructing any slices. If $s$ has the above distribution and $v,v'$ are independently uniform on $W_s$, then the probability of any particular difference $h$ is at most
$$
 \sum_s \frac{|W_s|}{|V|}\frac{1}{|W_s|}\le \frac{1}{\beta_V p}.
$$
Consequently $L(V)$ is at least the average of the smallest $\beta_Vp$ values of $d_\nu(h)$, with fractional weight at the last value when necessary. In particular if $d_\nu(h)\ge B$ at every nonzero $h$ then
$$
 L(V)\ge B\,(1-1/(\beta_Vp)) .                                         \tag{2}
$$
These obstructions apply even when $V$ has arbitrary shape.

## Lifting a one-dimensional smoothing set

Let $W$ be any nonempty intersection of $R$ linear interval conditions of density $b_0$. For any integer $J\ge1$ there is an interval intersection $V\subseteq\mathbb F_p^2$ satisfying
$$
 \beta_V\ge\frac{b_0}{2J^k},\quad
 \operatorname{rank}(V)\le R+k,\quad
 L(V)\le56E_\nu(W)+\frac{888 r\rho U}{\eta J}.                         \tag{3}
$$

For $(z,y)\in\mathbb F_p\times W$, record which of $J$ equal half-open arcs contains each coordinate of the phase list
$$
 (6^{-1}c_j) z/p\quad (1\le j\le s),\qquad
 \xi_i y/p\quad(1\le i\le d),\qquad b_j y/p\quad(1\le j\le s).
$$
In the first phase, divide by 6 in the field before taking the angle in turns. Zero generators can be dropped. There are at most $J^k$ nonempty cells. Conditional variance on these cells for $e_p(ty)$ gives their mean marginal loss at most $E_\nu(W)$ when weighted by size. Discard cells with relative size below $1/(2J^k)$ in $\mathbb F_p\times W$. Some remaining cell $V$ has marginal loss $\sum_t\nu(t)r_V(0,t)\le2E_\nu(W)$.

The variance of any character on this cell is its mean $1-\cos$ on differences of two independent cell points. Thus $r_V(a+b)\le2r_V(a)+2r_V(b)$ and $r_V(ma)\le m^2r_V(a)$ for integer $m$, by the triangle inequality for chord lengths. For each slot triple $\sum_l d_l^2\le14$. The sum over the three slots bounds their product loss from above. The contribution from the terms $2r_V(0,d_lt)$ is therefore at most $56 E_\nu(W)$.

For every $S,\omega$ one has $\sum_t n_{S\omega t}\le\rho U$, by bounding one coefficient by $\rho$ and using fixed-curvature Parseval on the other two. It remains to bound the weighted variance of $h_l$. For any fixed difference of points in the cell, write $\|\cdot\|$ for distance in turns to an integer. Every base phase in the partition then has distance at most $1/J$. The exact probability distribution on tent modes is the image of independent multi-indices $(\ell_i,m_j,n_j)$ of laws $\widehat f_H$, with $C=\sum c_jm_j$, $N=\sum c_jn_j$, $\beta=\sum\xi_i\ell_i+\sum b_jm_j$. The characteristic function of one such index at a field argument $z'$ is $f_H(z')=(1-\|z'/p\|/\eta)_+$. Hence the characteristic function of the slot offset is a product of real tents at the corresponding arguments. In the formula for $\gamma_l$ the integer $6/[(l-j')(l-k'')]$ has magnitude at most 6 and $j'+k''\le5$. Each $n_j$ argument is within $6/J$ turns of zero. Each $m_j$ argument is within $(30+1)/J$ turns, including its linear shift. Each $\ell_i$ argument is within $1/J$. Since $1-\prod x_i\le\sum(1-x_i)$ on $[0,1]$, this gives, for each slot and this same cell,
$$
 \sum_\omega\lambda_\omega r_V(h_l)\le(37s+d)/(\eta J)\le37r/(\eta J).
$$
The bound holds after averaging over differences. There are twelve slots across the four triples, and each offset variance occurs with a factor of two. This gives the second term of (3), including all repeated or dependent generators.

For example take
$$
 E_\nu(W)\le D/448,\qquad J=\max\{1,\lceil7104r\rho U/(\eta D)\rceil\}.
$$
Then $L(V)\le D/4$. The smoothing argument allows arbitrary translated intervals in $V$ because the autocorrelation kernel formed from $V,-V$ is positive, has the same Fourier and norm bounds, and its translated or reflected cells still pull back to allowed intervals. Whenever $b_0/(2J^k)\ge p^{-1/2}$, the asymptotic T5 conclusion of that argument gives a subhost of additional rank at most $R+k$, relative mass greater than $a b_0/(2000J^k)$, and density greater than $(1+1/1000)a$. [Smoothing lemma and finite hypotheses](PARABOLA_SMOOTHING_20261211.md)

To see the price at fixed $r$, put $S_0=\log(1/w)$. For $D=a^3w\mu$, $\rho U\le2a^2w^2$, $\eta\ge a^2w/(48r\log p)$, and $\mu\ge\eta^k$. Consequently $\log J=O_r(S_0+\log(2/a)+\log\log p)$ for sufficiently large $p$. At the T5 density floor and on a reachable fixed-rank parent this extra log cost is $o(\sqrt{\log p})$. Growth of $r$ requires the explicit $k\log J$ cost. A low completion mean alone has not supplied a $W$ satisfying the marginal test at the required size and rank.

## An obstruction at the prescribed rank-two mixed radius for signed functions

Use the full field with the two full-interval generators $x$ and $x^2+x$, and take $a=1/(64\log p)$, $U=a(1-a)$. This rank-two presentation satisfies T5 for large primes and $a\ge\epsilon/(2\log p)$ with $\epsilon=1/64$. The original radius is $H=\lfloor a^2p/(96\log p)\rfloor$ and $\mu=\eta^3$ because the three independent indices give $(C,N,\beta)=(m,n,\ell+m)$. Although the host is full, its original weight depends on both $x$ and $h$.

Let $M=\lfloor(1-a)/(36a^3)\rfloor$ and $q=\sqrt{U/(4M)}\sim3a^2$. For sufficiently large $p$ choose residues $s_1,\ldots,s_M$ with the following properties.

- The $4M$ elements $\{\pm s_j,\pm2s_j\}$ are distinct and nonzero. The only zero-sum triples on this support are permutations of $(s_j,s_j,-2s_j)$ and their negatives.
- For every $h\ne0$, $M^{-1}\sum_j\cos(2\pi s_j h/p)\le1/4$.

Independent uniform residues give such a choice. All unintended coincidences and triples are nontrivial linear equations on the residues, each of probability $1/p$, and there are $O(M^3)$ of them. The formal equalities involving three signed coefficients from $\{1,2\}$ on a single variable are precisely the listed triples. For each $h\ne0$ the independent cosines have mean zero and lie in $[-1,1]$. Hoeffding and a union bound give failure probability at most $p\exp(-M/32)=o(1)$.

Assign Fourier coefficients $q e^{i\theta_j}$ at $s_j$, $-q e^{2i\theta_j}$ at $2s_j$, and their conjugates at the negatives. The resulting real field $u$ has mean zero and variance $U$, and every supported zero-sum triple has product $-q^3$. Independent uniform phases $\theta_j$ make the contribution from each block to a field value independent, centered, and of magnitude at most $4q$. Hoeffding and a union bound give probability at most $2p\exp(-1/(8U))<1$ that any $|u(x)|>1$. Fix a bounded realization. At every nonzero curvature the normalized Gauss estimate gives $|Q(c,z)|\le4Mq/\sqrt p=o(q)$. Thus the largest normalized chirp correlation on this host is $q\sim3a^2$.

For the persistent mode the two consecutive triples each have the two contributing signs at $t=\pm s_j$ for every block, giving total negative mass $4M q^3\mu$. For any other mode with $C=N=0$, all nonvanishing linear products are also negative by the support construction. For $(C,N)\ne(0,0)$ at least one slot curvature is nonzero. Bound that coefficient by the Gauss estimate and sum the remaining two in $t$ by Cauchy–Schwarz. The absolute contribution of all such modes over all triples is at most $16MqU/\sqrt p=o(a^3\mu)$. Therefore the original signed deficit obeys
$$
 -Y\ge 4M q^3\mu-o(a^3\mu)=(3-o(1))a^3\mu .
$$
Set $D=a^3\mu$. For every $h\ne0$, the persistent contribution alone gives
$$
 d_\nu(h)\ge 4M q^3\mu\left[1-M^{-1}\sum_j\cos(2\pi s_j h/p)\right]
       \ge (9/4-o(1))D .
$$
By (2), every $V$ with $|V|/p^2\ge2/p$ has $L(V)>D$ for large $p$. In particular none meet the $D/4$ retention threshold, even with unlimited rank. The example has the mean and variance of a centered indicator, and its third moment is $-6Mq^3$. Centered indicators of mean $a<1/2$ have positive third moment. The construction leaves open the marginal test for actual progression-free subsets. [Related signed-field construction and Boolean restriction](CUBIC_SELECTION_20261211.md)

The signed field can also satisfy the original low-completion inequality. In choosing the residues, additionally require $|j s_i|_p\ge p/M^2$ for every $1\le j\le18$ and $1\le i\le M$, with $|\ | _p$ the least absolute residue. The failure probability is at most $18M(2/M^2+1/p)=o(1)$. Put $\Delta=M^4/(4\eta^2p^2)$. The modes with $C=N=0$ have $\lambda(0,0,b)=\eta^2\widehat f_H(b)$. For each nonzero step frequency $b$ involved in a pair or linear-spectrum cubic, $b$ is one of the above signed multiples, and the geometric sum gives $\lambda(0,0,b)\le\mu\Delta$. The four persistent products per block have weight $\mu$, and the other twenty products over all placements have total weight at most $20\mu\Delta$ per block. Thus the contribution to $Y$ from the curvature-zero modes differs from $-4Mq^3\mu$ by at most $20Mq^3\mu\Delta$.

Set $B=a+u$, $T=\mathbb E F$, $\sigma=p^{-1/2}$ and $X=4Mq$. Define the signed off-diagonal completion statistic $m=\sum_{|S|=3}\mathbb E_{x,h}1_{h\ne0}F(x,h)\prod_{i\in S}B(x+ih)$. For a mode with $(C,N)\ne(0,0)$ the field average of $e_p(2Cxh+Nh^2)$ times any linear phase has magnitude at most $\sigma$ by averaging first in $x$ when $C\ne0$ and using the quadratic Gauss bound in $h$ when $C=0$. Hence $|T-\mu|\le\sigma$. For any occupied slot or slot pair the absolute contribution from these modes to $\mathbb E F u_i$ or $\mathbb E F u_i u_j$ is at most $X\sigma$ or $X^2\sigma$, respectively, by expansion in linear frequencies. In the modes $C=N=0$ the single-slot average vanishes, and a pair requires two opposite frequencies, so its total is bounded by $U\mu\Delta$. Restoring or removing the diagonal costs at most $32/p$ since $|B|\le2$. Expansion of the four triple products gives
$$
\begin{split}
|m-(4a^3-4Mq^3)\mu|
&\le 4a^3\sigma+12a^2X\sigma+12a(X^2\sigma+U\mu\Delta)\\
&\qquad +16MqU\sigma+20Mq^3\mu\Delta+32/p=o(a^3\mu).
\end{split}
$$
In particular $m=(1+o(1))a^3\mu$ is positive and satisfies $m\le2a^3T$ for sufficiently large $p$. Here $m$ is a signed statistic, and the indicator case remains open.

The same existence proof has a finite instance at the known Mersenne prime $p=2^{4253}-1$, taking $a=1/(64\cdot3000)$. Here $2800<\log p<3000$, so $2\log(96\log p)<26<\log p/100$ verifies T5, and the density floor at $\epsilon=1/64$ holds. The union bound for unintended relations is below $1/10$, $M/32>4260$, and $1/(8U)>4260$. With $D=a^3\mu$ at the prescribed radius, the persistent mass exceeds $2.99D$, and the absolute contribution from all nonzero-curvature modes is below $D/100$. Consequently $L(V)>1.1D$ for every $V$ of density at least $2/p$. The additional frequency-separation failure probability is below $1/10$. The displayed estimate for $m$ has error below $D/100$, and $0.98D<m<1.02D<2a^3T$. The rational inequalities use $q^2=U/(4M)$ and $\eta\ge a^2/(96\cdot3000)$, so they do not require computing a Fourier transform of length $p$.

## Proper mixed hosts

A small alteration gives the same asymptotic obstruction on a host where both constraints remove points. For $L=\lfloor p^{9/10}\rfloor$ exclude a circular interval of length $L$ starting at $(p-1)/2$ in the coordinate $x$, and an interval of length $L$ starting at zero in the coordinate $x^2+x$. Each allowed set is a circular interval. The two constraints are nonredundant for large $p$. The vertex zero violates only the quadratic constraint, and $(p-1)/2$ violates only the linear constraint since its quadratic value is $-1/4$ in the field, of least absolute residue at least $(p-1)/4$. The missing density $b=1-w$ is at most $3L/p$ by the fiber bound. T5 and the density floor still hold. Use the new original radius $H=\lfloor a^2wp/(96\log p)\rfloor$ throughout. The preceding estimates for the uncut signed field use only the tent at this radius, and still have $\mu=\eta^3$.

Choose the phases of $u$ with $\|u\|_\infty\le1/2$, using the sharper event bound $2p\exp(-1/(32U))<1$. Here $U=a(1-a)$ denotes the uncut variance. Set $m_0=\mathbb E_\Omega u$, $v=P(u-m_0)$, $V_0=\mathbb E v^2$ and $u'=\sqrt{wU/V_0}\,v$. Since $w\ge1/2$, $|m_0|\le b/(2w)\le b$. We have $0\le U-V_0=\mathbb E(1-P)u^2+w m_0^2\le b$. For $b\le U/4$ the scale differs from one by at most $3b/U$, since $|wU-V_0|\le2b$ and $V_0\ge3U/4$. It follows that $\mathbb E|u'-u|\le4b/U$ and $\|u'\|_\infty\le1$ for large $p$. The new field is supported on the proper host, with host mean zero and ambient variance exactly $wa(1-a)$.

Every chirp coefficient changes by at most $4b/U=o(q)$. At $t=\pm s_j$ each of the persistent cubic products therefore has negative real mass at least $(1-o(1))q^3$, uniformly in $j$. After division by $w$ the largest chirp correlation is still $(3+o(1))a^2$. With $D'=a^3w\mu$, the marginal estimate (2) gives $L(V)>1.1D'$ whenever $\beta_V\ge2/p$ for sufficiently large $p$. The signed cubic $Y$ itself changes by $O(b/U)=o(D')$ by telescoping its three bounded factors inside the physical average. For the completion comparison use $B'=aP+u'$ and $B=a+u$, which differ by $O(b/U)$ in ambient $L^1$. The proper-host statistic satisfies $wm'=\sum_j\mathbb E_{x,h} 1_{h\ne0}F P_j\prod_{i\ne j}B'_i$. Restoring $P_j$ costs at most $8b$ per placement, and replacing the three bounded factors costs $O(b/U)$ since every slot is uniform. Similarly the proper-host four-slot tent count $T'$ differs from $\mathbb E F$ by at most $4b$. Consequently $0<m'\le2a^3T'/w$ and $-Y(u')\ge(3-o(1))D'$ along these proper mixed presentations. These statements concern signed functions with the specified first two moments.

The [verifier](../../verification/scripts/verify_mixed_retention_20261211.py) independently reconstructs four finite signed cubics, checks 3,216 Fejér characteristic identities, and tests the slice and lifting estimates on 18 grid cells and 16 arbitrary sets, including oblique slices. It independently expands the signed completion statistic, enumerates modular packet relations at three sizes, and checks the probability, T5 and deficit inequalities of the finite signed example by rational arithmetic. The small-field tests use specified test radii.
