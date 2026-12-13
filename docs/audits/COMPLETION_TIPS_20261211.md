# Selecting a phase from the distribution of missing fourth vertices

11 December 2026. Let the four completion fields, their sum $q$, their host mean $m$, the host density $w$ and the tent mass on host progressions $T$ have the [original normalizations](LOW_MEAN_MOMENT_CONE_20261023.md). A tip is a possible missing vertex of a nonconstant progression with three occupied vertices, counted with the original weight. On an AP-free set every positive tip is outside $A$.

## A pair of mixed examples differing by one point

Take the [mixed witness host](PHASE_WITNESS_20261211.md) at $p=2^{4253}-1$, with $x$ in the first $\lfloor3p/4\rfloor$ residues and $x^2$ in the first $\lfloor15p/16\rfloor$ residues. Set $\epsilon=2^{-2000}$. There are deterministically specified nested AP-free sets $A_-\subset A_+$ with $A_+\setminus A_-=\{1\}$. Both satisfy the T5 host condition and the logarithmic relative density floor. For each set, using its own relative density $a$ and its own prescribed radius $H$, one has
$$
 \max_{s\ne0}|\mathbb E_\Omega(1_A-a)e_p(sx)|<a^{3/2}/100,
 \qquad \operatorname{Re}\mathbb E_\Omega(1_A-a)e_p(-x^2)>2a/5 .
$$
For $A_+$, $wm>2a^3 T$ and the entire completion field is supported at $3$. For $A_-$, $m=0$. These are finite instances. The construction does not meet a fixed logarithmic floor indefinitely as $p$ increases.

Put $b=p^{-9/20}$, $t=b^{3/2}p^{-1/256}$ and $K=\lfloor pb^2/12\rfloor$. Force the seed set $S=\{0,1,2\}$ into the sample. Elsewhere use the independent probabilities $b_x=b(1+\operatorname{Re}e_p(x^2))1_\Omega(x)$. Count all occupied nonconstant four-term progressions, and all occupied triples of slots of a progression with $0<|h|_p\le K$, except when those three points equal $S$. Write $Z$ for this count with multiplicity. Patterns disjoint from $S$ have total expectation at most $22p^2b^4$ by the original bound. Four-term patterns meeting $S$ in exactly one point contribute at most $12p(2b)^3$. Those with at least two seeds number at most $72$, since two specified ordered seed values in distinct specified ordered slots determine the pair $(x,h)$. Short triples meeting one seed contribute at most $72K(2b)^2$ and those with at least two seeds number at most $144$ by the same count with four possible omitted slots. Hence
$$
 \mathbb E Z\le22p^2b^4+96pb^3+288Kb^2+216<23p^2b^4 .
$$
Use the [degree-32 conditional-expectation construction](PHASE_WITNESS_20261211.md), with the fluctuations centered only on the unforced variables. Its potential has expectation at most $23/100+2^{182}p^{-19/40}<1$. From each counted pattern choose its least nonseed representative, and remove the union of the chosen points to form $A_+$. Every counted pattern has a nonseed point. Put $A_-=A_+\setminus\{1\}$. For each tested character and either set the ambient normalized error against $b_x$ is less than $t+100pb^4+4/p<2t$. The last two terms account for all deletions, including the optional one, and the three forced variables. The density, centered spectra, T5 and radius calculations in the mixed witness now apply with exactly the same error bounds. In particular $0.92b<a<1.08b$ and $2^{400}<H\le K$.

Every positive original tent direction has $|h|_p\le H$. A surviving triple for $A_+$ must therefore equal $S$. Among the occupied pairs is $(0,1)$, so a signed integer multiple $jh$, with $1\le |j|\le3$, equals $1$ modulo $p$. Since $3K<p/2$, the equality holds over the integers and $h=\pm1$. The only fourth vertices are $-1$, excluded by the linear host interval, and $3$, included in the host and unoccupied by four-term exclusion. The two contributing oriented progressions are $(x,h)=(0,1),(3,-1)$. With $f$ the original radius-$H$ tent, their weights sum to $f(1)^2(1+f(6))>1$. Thus $wm>1/p^2$. On the other hand $T\le(2K+1)/p$, so $2a^3p^2T\le16b^3p(pb^2/6+1)<1$. Removing $1$ destroys the only surviving triple and the new radius is still at most $K$. These arguments certify the construction without enumerating the huge sets.

## Keeping every global quadratic coefficient small on both branches

On the very same host at $p=2^{4253}-1$ and $\epsilon=2^{-2000}$, a **second pair** of AP-free sets also differs by one seed, with the same high and zero completion conclusions. For this pair the maximum over **all** nonconstant degree-at-most-two phases is less than $a^{3/2}/10000$ for each set. Thus even when the entire high-mean law is supported at the specific tip $3$, the quadratic bias can be very different on this host.

Use the preceding construction with constant probability $b$ at every unforced host vertex. Test both real components (real and imaginary parts) for every $e_p(cx^2+ux)$, for a total of $2p^2$ scalar tests. Use moment $64$ in the potential. With $d=32$ the sum of their expected contributions is at most
$$
 2p^2(2/(pt))^{2d}d^{2d+1}(2pb)^d
 =2^{422}p^2\left(\frac{b}{pt^2}\right)^{32}
 =2^{422}p^{-19/20}<1/4 .
$$
The centered moment bound is the singleton-index argument in the [original witness](PHASE_WITNESS_20261211.md). The constant coefficient is among the tests. With the same forced variables and deletion costs, $|a-b|<2t/w$ and all host-centered correlations have modulus at most $4t/w$. Here $a>0.99b$, $w>0.70$ and $t/b^{3/2}<2^{-16}$, which give the stated factor. The density, prescribed radius, and both counts follow as before. No enumeration of the $p^2$ frequencies is involved in this large-prime certificate.

There is a quantitative constraint on any proposed uniformity in $\epsilon$. For primes tending to infinity put $L=\lceil\log_2 p\rceil$, choose a fixed rational $0<\gamma<1$, and now take
$$
 b=p^{-2/5}L^{-\gamma},\qquad t=b^{3/2}L^{-\gamma},\qquad
 \epsilon_p=b\log p.
$$
Use the same two host intervals, protected triple, $K=\lfloor pb^2/12\rfloor$, uniform sampling probabilities and moment $64$. The spectral potential bound is $2^{422}p^{-22/5}L^{128\gamma}=o(1)$. The number of altered points obeys the same budget because $p^2b^4\to\infty$ and the extra terms in the seed count are $o(p^2b^4)$. The alteration satisfies $(100pb^4+4/p)/t=o(1)$ since $pb^{5/2}L^\gamma=L^{-3\gamma/2}$. Thus $a=(1+o(1))b$ and the maximum correlation on **each** branch is $O(a^{3/2}L^{-\gamma})$. The original radius is $\asymp p^{1/5}L^{-1-2\gamma}$ and is at most $K$. For the high-mean comparison $p^2b^5=L^{-5\gamma}$ and $pb^3=o(1)$, so the same two positive orientations exceed the threshold. T5 holds, and $2a\log|\Omega|/\epsilon_p\to2$.

If a proposed theorem uses a lower bound $c_\epsilon a^{3/2}F_\epsilon(a)$ with $F_\epsilon\ge1$, then on this sequence either its prime threshold $p_{\epsilon_p}$ exceeds $p$ or $c_{\epsilon_p}F_{\epsilon_p}(a)=O(L^{-\gamma})$ for each applicable witness. In particular a common positive lower bound for $c_\epsilon$ requires $p_{\epsilon_p}>p$ eventually, where $p\asymp\epsilon_p^{-5/2}(\log(1/\epsilon_p))^{5(1-\gamma)/2}$. The parameter $\epsilon_p$ tends to zero. The fixed-$\epsilon$ eventual statement remains open in the independent proof.

## A phase test for the positive completion field

Suppose $m>0$ and let $Y$ have probability $q(y)/(m|\Omega|)$ at $y\in\Omega$. Put $\Phi(x)=(x^2,x)$. Take any real even kernel $K$ on $\mathbb F_p^2$ whose Fourier coefficients are nonnegative and sum to one. Let $M_A$ and $M_\Omega$ be the expectations of $K(\Phi(X)-\Phi(Y))$ for independent $X$ uniform on $A$ and $\Omega$, respectively. Put $C=\mathbb E K(\Phi(Y)-\Phi(Y'))$ for an independent copy $Y'$, and $k_0=\widehat K(0)$. When $(1-k_0)(C-k_0)>0$, some nonconstant frequency in the Fourier support of $K$ gives
$$
 \max_{\alpha\ne0:\widehat K(\alpha)>0}
 |\mathbb E_\Omega(1_A-a)e_p(-\alpha\cdot\Phi)|
 \ \ge\ \frac{a|M_A-M_\Omega|}{\sqrt{(1-k_0)(C-k_0)}} .                 \tag{1}
$$
Indeed the constant Fourier term cancels. Each occupied-minus-host Fourier mean is the centered host coefficient divided by $a$. The remaining weighted sum of absolute characteristic functions of $\Phi(Y)$ is at most $\sqrt{(1-k_0)(C-k_0)}$ by Cauchy–Schwarz and the expansion of $C$. A vanishing denominator forces the numerator to vanish. With $|M_A-M_\Omega|\ge c\beta$ and $C-k_0\le C_0\beta$, this gives correlation at least $ca\sqrt{\beta/C_0}$. A uniform choice with $\beta/a\to\infty$ would reach the requested scale.

In the positive example above, choose $K(z)=(1+\cos(2\pi z_1/p))/2$. Then $Y=3$, $k_0=1/2$ and $C=1$. The signed numerator $a(M_A-M_\Omega)$ is half the real part of the centered negative-curvature pairing multiplied by $e_p(9)$. This rotation changes the real part by at most $18\pi\,\mathbb E_\Omega|1_A-a|/p\le36\pi a/p$. Hence (1) detects a coefficient of size at least $(2/5-36\pi/p)a$ at curvature $1$ or $-1$. Here the kernel singles out a frequency already identified from the construction. A uniform kernel choice for arbitrary AP-free inputs remains open.

## Many disjoint completions on growing hosts

Use the symbols $M,D,k,\mu_D,\sigma,\ell,u,J$ in the [finite block sampling inequality](LOW_MEAN_FOURIER_20261211.md), with $\ell$ computed for the occupied subset under consideration and $u$ for the original host. For any $Z\subseteq\Omega$, write $z=|Z|/p$ and let $Q_{\Omega\setminus Z}$ be the original ambient endpoint count with the last slot in $\Omega\setminus Z$. Then
$$
 2^k J Q_{\Omega\setminus Z}\ge
 M\ell-r_3(M)u-J\big[z(\mu_D+\sigma)+1/p\big].                    \tag{2}
$$
For each of the $J$ index triples, subtract from the original block triple count at most the narrow-tent block mass with $x+(i+3t)h\in Z$. Applying the anchored estimate (M6) at slot $i+3t$ bounds this by $z(\mu_D+\sigma)+1/p$. The other terms, including the factor $2^k$ from comparing the weights, follow from the original sampling proof.

Suppose $r,\log(1/w)=o(\sqrt{\log p})$ and $a\ge\epsilon/(2\log|\Omega|)$ with fixed $\epsilon>0$. Choose $M=\lceil\exp((\log\log p)^{B_0})\rceil$ with the fixed exponent in the [sampling proof](LOW_MEAN_FOURIER_20261211.md), which uses the quantitative three-term theorem of Kelley and Meka. Keep the radius $H$ of the original set. Uniformly for occupied subsets of relative density $a'\ge a/2$, one has $\ell=(1-o(1))a'w\mu_D$, $u=(1+o(1))w\mu_D$, $r_3(M)/M=o(a)$, $\mu_D=p^{-o(1)}$ and $M=p^{o(1)}$. These estimates also apply to the three-term counts of the subset at the fixed original radius, since the eroded boundary has mass $o(aw)$. If $|Z|\le a|\Omega|/(16M)$, the subtracted term in (2) is at most $(1+o(1))Maw\mu_D/16+J/p$ using $J\le M^2$. Consequently $2^kJ Q_{\Omega\setminus Z}\ge Maw\mu_D/4$ for all sufficiently large $p$.

For AP-free $A$, start with $Z=\varnothing$. Choose a positive endpoint progression, remove its three occupied vertices from the available subset, and put its tip in $Z$. Every tip lies outside the original $A$, and the retained density exceeds $a/2$ as long as fewer than $a|\Omega|/(16M)$ progressions have been chosen. Equation (2) supplies another completion with a fresh tip. This constructs at least $\lfloor a|\Omega|/(16M)\rfloor=p^{1-o(1)}$ vertex-disjoint nonconstant four-term progressions, each with exactly three original occupied vertices and positive original tent weight. It bounds the number of available tips. Their weights may vary, and (2) does not give the neighborhood gap $|M_A-M_\Omega|$ in (1).

## Matching size and collision probability on the high-mean branch

Write $n=|\Omega|$, $M_q=nm=pwm=\sum_v q(v)$ and $\sigma=p^{-1/2}$. For any AP-free set with $m>0$, every inclusion-maximal vertex-disjoint family of positive-weight nonconstant host progressions with three occupied slots has size
$$
 t\ge \frac{M_q-4}{16(\mu+\sigma)}.                                      \tag{3}
$$
For any set of tip vertices $Z$, and for independent tips $Y,Y'$ from the actual weighted distribution,
$$
 \Pr(Y\in Z)\le\frac{4(\mu+\sigma)|Z|+4}{M_q},\qquad
 \Pr(Y=Y')\le\frac{4(\mu+\sigma)}{M_q}+\frac{16aw}{M_q^2}.               \tag{4}
$$

Indeed, let $D_i(v)=\mathbb E_h F(v-ih,h)$ be the unrestricted anchored degree. Its bound is $D_i(v)\le\mu+\sigma+R_i(v)$ with $R_i\ge0$ and $\sum_vR_i(v)\le1$. Every eligible progression has exactly one missing slot by Booleanity and AP-freeness, so its oriented weight $F(x,h)/p$ occurs exactly once in $M_q$. The $4t$ vertices of a maximal disjoint family meet every such progression. Summing their four anchored degrees dominates $M_q$ even when a progression is met twice or has two positive-weight orientations. This proves (3). At a tip vertex $v$, its four terms in $q(v)$ are each at most $D_i(v)$ for the corresponding slot, giving the first bound in (4). Each term is also at most $|A|/p=aw$ since fixing $v$ and another occupied slot allows at most $|A|$ possible steps. Multiplying $q(v)\le4(\mu+\sigma)+\sum_i R_i(v)$ by $q(v)$ and summing over $v$ gives the collision bound. On pure linear tents $D_i=\mu$, so all terms involving $\sigma$ or $R_i$ can be dropped. [Anchored estimate (M6)](MIXED_QUADRATIC_TERMINAL_20261016.md)

For all sufficiently large T5 inputs at the fixed logarithmic density floor, $T=(1+o(1))w\mu$ uniformly. The eroded boundary has mass at most $48rH/p=o(w)$ by the degree-two fiber bound. For the lower bound use (M8) on the eroded host. For the upper bound apply the original anchored estimate to $1_\Omega$. Both use $\mu\ge p^{-1/25-o(1)}$, $w\ge p^{-1/100}$. In particular on the branch $wm>2a^3T$,
$$
 t\ge(1/8-o(1))a^3 n,\qquad |\operatorname{supp}q|\ge(1/2-o(1))a^3 n,
 \qquad \Pr(Y=Y')\le\frac{2+o(1)}{a^3 n}.
$$
For the last estimate the exceptional term is smaller than the leading term by $O(1/(pa^2\mu^2))=o(1)$. These bounds use only the original radius and apply throughout T5, with its fixed density parameter. For any nonconstant polynomial $P$ of degree $d\le2$, Parseval and the fiber bound also give $\sum_{j\in\mathbb F_p}|\mathbb E e_p(jP(Y))|^2\le dp\Pr(Y=Y')$. This limits the number of large tip coefficients along a single line of chirps. [Host count (M8)](MIXED_QUADRATIC_TERMINAL_20261016.md) · [Uniform T5 tent-mass estimate](TRIANGLE_MOMENT_SELECTION_20261211.md)

## How many large tip coefficients are possible

Let $v(c,t)=\mathbb E e_p(-cY^2-tY)$, $\gamma=\sum_y\nu(y)^2$ and $Q_\Omega(c,t)=\mathbb E_\Omega(1_A-a)e_p(-cx^2-tx)$. Across **all** curvatures and linear frequencies,
$$
 \sum_{c,t}|v(c,t)|^4=p^2\left(2\gamma^2-\sum_y\nu(y)^4\right).
$$
Indeed, in the expansion the equations $y_1+y_2=y_3+y_4$ and $y_1^2+y_2^2=y_3^2+y_4^2$ determine the unordered pair over an odd prime field, by equality of the sum and product. The two orderings coincide precisely on the diagonal. Thus the set $L_\theta$ of frequencies with $|v|\ge\theta>0$ has size at most $2p^2\gamma^2/\theta^4$. On the high-mean branch of T5 this is at most $(8+o(1))/(a^6w^2\theta^4)$. In particular, for $\theta$ fixed or an inverse fixed power of $\log p$ this list has size at most $p^{1/50+o(1)}$ uniformly on T5.

The disjointness of tips and occupied points gives, separately at every curvature,
$$
 \sum_t Q_\Omega(c,t)\overline{v(c,t)}=-pa/n.
$$
Linear Fourier orthogonality equates the two physical vertices and cancels the curvature at that vertex. Summing over $c$ gives the full pairing $-p^2a/n$. Since $|Q_\Omega|\le2a(1-a)$, the fraction of its magnitude available from the large tip coefficients, even after taking absolute values, satisfies
$$
 \frac{\sum_{(c,t)\in L_\theta}|Q_\Omega(c,t)v(c,t)|}{p^2a/n}
 \le \frac{4(1-a)n\gamma^2}{\theta^3}
 \le \frac{16+o(1)}{a^6 n\theta^3}
$$
on the same branch. The first inequality follows from $|v|\le|v|^4/\theta^3$ on the list. For any fixed fraction $d>0$, at most this upper bound divided by $d$ of the curvatures can have their own absolute large-mode sum exceed $dpa/n$. For the thresholds above this fraction tends to zero. An individual exceptional curvature or a differently weighted test may still detect a large phase. Truncating the full sum to large tip coefficients loses almost all of the exact hole pairing in this regime.

## Optimizing the kernel test

Write $Q_\Omega(\alpha)=\mathbb E_\Omega(1_A-a)e_p(-\alpha\cdot\Phi)$ and $v(\alpha)=\mathbb E e_p(-\alpha\cdot\Phi(Y))$. The maximum of the right side of (1) over admissible kernels with positive denominator is exactly
$$
 \max_{\alpha\ne0,\ v(\alpha)\ne0}
 \frac{|\operatorname{Re}(Q_\Omega(\alpha)\overline{v(\alpha)})|}{|v(\alpha)|}.
$$
The Fourier expansion expresses the numerator of (1) as the absolute value of the weighted sum of these real products over nonconstant frequencies. Bounding each product by the displayed maximum times $|v(\alpha)|$, and applying weighted Cauchy–Schwarz to $\sum_{\alpha\ne0}\widehat K(\alpha)|v(\alpha)|$, gives the upper bound. At a maximizing frequency, $K(z)=(1+\cos(2\pi\alpha\cdot z/p))/2$ realizes equality and is pointwise nonnegative. Some nonconstant $v$ is nonzero because the law of $\Phi(Y)$ is supported on a proper subset of $\mathbb F_p^2$. Selecting a useful kernel therefore requires a frequency whose tip coefficient has a suitable phase relative to the centered occupied coefficient, or a physical-space certificate for their collective pairing.

[Verifier for the protected seeds, Fourier test and robust block inequality](../../verification/scripts/verify_completion_tips_20261211.py)

## An occupied neighbour bounds the mass at each tip on a regular linear parent

Use the [width-based linear iteration](LOCAL_INVERSE_REGULAR_LEDGER_20261211.md). Write $I=1_A$, $n=|\Omega|$, $\mu=\mathbb E F$ and let $m$ be the mean on the parent of the sum of the four **off-diagonal** completion fields. For any linear tent with $\mu>0$, put
$$
 b=\max_{v\in\mathbb F_p,\ d=1,2,3} \frac{\mathbb E_h F(h) I(v+dh)}{\mu}.
$$
The evenness of $F$ gives the same bound for negative $d$. At a missing vertex $v$ in a given slot, one specified neighbour is occupied. Thus $q(v)\le4b\mu$. At an occupied vertex, a progression contributing to the completion count has two occupied vertices among the three remaining slots. Its indicator is at most half the sum of their indicators. Summing over the four anchor slots bounds the total incident weight at an occupied vertex by $6b\mu$. Both statements use oriented weights $F(h)/p$, including host tests in the completion count.

It follows that any family of vertices meeting every contributing progression, with $z$ holes and $s$ occupied points, satisfies $nm\le(4z+6s)b\mu$. In particular, if $m>0$, then
$$
 \max_v\nu(v)\le\frac{4b\mu}{nm},\qquad
 \Pr(Y=Y')\le\max_v\nu(v),\qquad
 t\ge\frac{nm}{22b\mu}
$$
for the size $t$ of **every** inclusion-maximal vertex-disjoint family of these progressions. Such a family meets every contributing progression and its union contains exactly $t$ holes and $3t$ occupied points.

For a hypothetical interval counterexample, the regular-parent reduction can enforce $b\le(1+o(1))a$ together with all the pair, triple and centered quartic tests. This assertion concerns existence of a regular parent and uses a refinement that may extend beyond its predecessor. Fix $0<\delta<1$ and add the following test to each step. Choose a regular shrink $D$ of the parent Bohr set on its own frequencies, of chordal width comparable to $c\delta a(H_*+1)/(rp)$, with small absolute $c>0$. For $s\in D$ the [translation bound for product tents](LOCAL_INVERSE_NESTED_20261211.md) gives $\mathbb E_h|F(h-s)-F(h)|\le\delta a\mu/2$. Hence
$$
 \left|\mathbb E_h\mathbb E_{s\in D} F(h) I(v+d(h+s)) - \mathbb E_h F(h)I(v+dh)\right|\le \delta a\mu/2 ,
$$
where $h$ is uniform on the whole field and $s$ is uniform on $D$, independently. If $b>(1+\delta)a$, averaging first over $s$ exhibits a translate of $dD$ of occupied density greater than $(1+\delta/2)a$. The dilation is invertible. Its rank is at most $r$ and its mass is at least $w(c'\delta a^3/(r^2\log p))^r$ by the regular-parent volume bound. These costs fit the additive size estimate (4) in the linked iteration.

Use the fixed original cyclically progression-free set restricted to this entire translate as the next occupied set. It includes the points counted in the increment. This choice preserves progression-freeness, produces a regular linear parent, and allows each test to use its actual restricted indicator and its recomputed tent. The other tests can still produce nested children. For fixed $\delta$, each step multiplies the density by at least $1+c_\delta$ for some $c_\delta>0$. The size and terminal arguments depend only on the current parent, so the iteration terminates at a parent passing every test. Apply the ledger's diagonal choice of tolerances and prime thresholds. There $m\ge(4-o(1))a^3\mu$ by the simultaneous off-diagonal triple tests, and $b\le(1+o(1))a$. The preceding inequalities give
$$
 |\operatorname{supp}\nu|\ge(1-o(1))a^2 n,\qquad
 n\Pr(Y=Y')\le(1+o(1))a^{-2},\qquad
 t\ge(2/11-o(1))a^2n .
$$
These bounds apply to the selected width-based **linear** parent. They give a required spread of the actual missing vertices. Extracting a density increment from their distribution still requires an estimate of where those vertices fall relative to occupied points.
