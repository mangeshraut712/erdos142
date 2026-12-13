# What regular Bohr children give on successive low-mean steps

The [nested localization theorem](LOCAL_INVERSE_NESTED_20261211.md) returns a translate of a regular, equal-width Bohr set, including in its early increment alternative. This allows a sharper conditional iteration. The estimates below distinguish the original prescribed tent from a new tent at a radius proportional to the actual Bohr width. The low-mean test must be evaluated with whichever tent is used.

## The original radius up to a weaker density threshold

Write $L=\log p$, $l_0=\log(2/a_0)$, $S_i=\log(p/|\Omega_i|)$, and $r_i$ for the rank. Start on a constant-rank linear parent with $S_0=O(1)$ and $a_0\le4/5$, and assume each successive parent with $a_i\le 4/5$ satisfies the original low-mean test. The nested localization theorem gives an absolute gain $1+c$ at every eligible step. With $n\le C(1+l_0)$ steps needed to exceed $4/5$, put $D=\max(2,r_0+C'(1+l_0)^9)$. As long as the steps are eligible, increasing the absolute constants if needed,
$$
 r_i\le D,\qquad S_{i+1}\le K D S_i+Q,\qquad
 Q=K[D(\log L+l_0(l_0+\log(2D)))+l_0^{10}].
$$
Here $K\ge2$ is absolute. Induction gives $S_i\le(KD)^i(S_0+Q)$, after absorbing the geometric sum. Thus for a sufficiently small absolute $\delta>0$ and large $p$, the condition
$$
 l_0\le \delta\,\log L/\log\log L
$$
ensures $S_i\le L^{1/2}$ for all $i\le C(1+l_0)$. Indeed $\log(KD)=O(\log(2+l_0))$, $\log(S_0+Q)=O(\log\log L+\log(2+l_0))$, and one can keep their total contribution at most $\frac12\log L$. Also $D\le(\log L)^{O(1)}$, so the T5 product $r_i[S_i+\log(48r_i)+\log L]$ is $o(L)$. The density floor $a_i\ge 1/(2\log|\Omega_i|)$ follows since $a_i\ge a_0=L^{-o(1)}$ and $|\Omega_i|\ge p\exp(-L^{1/2})$. These conclusions bootstrap the eligibility of every step.

For a four-term-progression-free set, the original test must therefore give $m>2a^3T/w$ on some parent before the density crosses $4/5$. At the purported endpoint, write the regular parent as $x+B$. For a sufficiently small absolute $c'$ there is a nonzero $h\in B_{c'/r}$, since the size of this shrink is at least $(c''/r)^r|B|\gg1$. This last bound follows by partitioning each defining arc of $B$ into $O(r)$ parts and taking differences within the largest joint cell. Regularity shows that $x+B_{1-3c'/r}$ contains at least $0.9|B|$ points, each with all four translates of step $h$ in the parent. At most $4(1-a_i)|B|<0.8|B|$ of these starts have a missing occupied slot. This gives a nonconstant occupied four-term progression. If the initial parent is an ordinary interval, the same endpoint argument applies directly by using its generator's unit step. The argument is a conditional escape from this low-mean branch, without an estimate on the high-mean branch.

## Regularity alone cannot remove the original mass loss

There are regular, equal-width, growing-rank parents on which the original rank factor is attained by the actual tent mass. For large primes put $2\le r\le L^{1/10}$, $k=\lfloor p^{1/r}\rfloor$ and take the $r$ nonzero frequencies $1,k,\ldots,k^{r-1}$ modulo $p$. For any product of circular intervals $I_j\subset\mathbb R/\mathbb Z$, with lengths $d_j$, one has uniformly
$$
 \left|\Pr_{x\in\mathbb F_p}[\{k^j x/p\}\in I_j\ (0\le j<r)]-\prod_{j<r}d_j\right|
 \le C(r/k+k^{r-1}/p).                                                     \tag{1}
$$
For a uniform real $t$ replace each interval condition on $\{k^j t\}$ by its inner approximation by complete base-$k$ digit intervals. Their first digits, at positions $j+1$ of $t$, are independent. The omitted measure is at most $2r/k$, and the difference in the products of interval lengths is at most $2r/k$. The intersection of the original real conditions has at most $O(\sum_{j<r}k^j)=O(k^{r-1})$ endpoints. Replacing continuous uniform measure by the $p$-grid changes it by $O(k^{r-1}/p)$, including endpoint conventions. This proves (1).

Choose any regular chordal width $\nu\in[\tfrac12 e^{-L^{1/3}},e^{-L^{1/3}}]$ and let the parent be the corresponding Bohr set. Its single-coordinate arc has length comparable to $\nu$ with absolute constants. The error in (1) is $O(r e^{-L/r})$, negligible even against $\exp[-C r^2 L^{1/3}]$ for every fixed $C$ in this range of $r$. In particular $S=\log(1/w)=rL^{1/3}+O(r)$, and T5 holds. Set $a=\lfloor|\Omega|/2\rfloor/|\Omega|$ and $H=\lfloor a^2wp/(48rL)\rfloor$. The tent is bounded above by its support cube and is at least $2^{-r}$ on the cube of coordinate radii $\lfloor H/2\rfloor$. Another application of (1) yields
$$
 \log(1/\mu)=r[S+2\log(1/a)+\log(48rL)]+O(r).                            \tag{2}
$$
Consequently, even on regular parents, $\log(w/\mu)$ can be as large as $(r-1)S+O(r\log(rL))$. Formula (2) concerns the actual weight. These examples do not assert that a low-mean occupied set exists there or that the inverse theorem must return a child of that small size.

## A width-based radius gives an additive size budget

Here take a translate $x+B$ of a regular equal-width Bohr set, with chordal width $0<\nu\le2$ and rank $r\ge1$. Choose instead
$$
 H_*=\left\lfloor c_* a^2 \nu p/(rL)\right\rfloor
$$
for a small absolute $c_*>0$, and recompute $F_*,\mu_*,T_*,m_*$ from this radius. For regular parents with $S,r\le(\log L)^{O(1)}$ and $a\ge\epsilon/(2\log N)$, all the following estimates are uniform for large $p$ with those fixed polynomial bounds. The product-tent support has coordinate radii at most $H_*$. A displacement of at most $C(H_*+1)$ in each original frequency changes the chordal coordinates by at most $2\pi C(H_*+1)/p$. Set
$$
 \rho=1000(H_*+1)/(\nu p).
$$
If the original center $x_0$ belongs to $x+B_{1-\rho}$, all pertinent centers, color domains and fourth slots in the nested localization proof remain inside $x+B$. Conversely, occupancy in any color implies $x_0\in x+B_{1+\rho}$. For widths beyond 2 interpret the outer set as the whole group. The regularity shell therefore replaces the entire absolute collar cost by $O(r\rho w)=O(a^2w/L)$. For the floor term, $\nu p\gg p\exp(-(\log L)^{O(1)})$ follows from $w\le O(\nu+1/p)$ using any nontrivial frequency. Consequently $r/(\nu p)=o(a^2/L)$. For large $p$, $\rho<1/(100r)$ as required for regularity.

Partition each coordinate arc of $B$ into $O(1+\nu p/H_*)=O(rL/a^2)$ pieces of diameter at most $\lfloor H_*/2\rfloor$ in integer frequency coordinates. A scalar chordal cutoff $\nu\le2$ has arc length $O(\nu)$, including the full circle. Differences within the largest cell map its points injectively into the half-radius cube. It follows that
$$
 \mu_*\ge w(ca^2/(rL))^r,
 \qquad a^2p\mu_*\longrightarrow\infty.                                  \tag{3}
$$
The factor $2^{-r}$ from the tent lower bound is included in $c^r$. Stability under perturbing the adjacent pair is unchanged by (2) of the nested localization theorem. That argument now applies with this relative collar estimate, the diagonal estimate (3), and the actual **width-based low-mean hypothesis** $m_*\le2a^3T_*/w$. It returns a regular translated subhost with the same absolute gain and the bounds
$$
 r_{i+1}\le r_i+O(l_i^8),\qquad
 S_{i+1}-S_i\le O\big(r_i[\log L+l_i(l_i+\log(2r_i))]+l_i^{10}\big).       \tag{4}
$$
A center in the inner shrink keeps the whole returned translate in the parent by the displacement estimate at the end of that proof. In particular, the two occurrences of $B$ here play distinct roles. The present regular parent supplies the outer shell and the baseline in (3). The two-color argument constructs its own smaller regular comparison set.

Starting on any regular parent with $r_0,S_0\le(\log L)^{O(1)}$ and $a_0\ge \epsilon/\log p$, the right-hand side of (4) stays polynomial in $\log L$ throughout the $O_\epsilon(\log L)$ possible gains. The rank bound follows by summing $O(l_0^8)$ per step, and then (4) gives the mass bound by addition. T5 and the size and diagonal hypotheses consequently continue to hold at every step. If the starting density constant is $\epsilon$, the earlier nested proof may use $\epsilon/2$ in its density floor. The endpoint argument above now shows that every such AP-free trajectory encounters a width-based high-mean parent. One can also start with one original low-mean step on a constant-rank parent of $S_0=O(1)$ and only then switch to the width-based test. The two tests can have different answers after switching.

[Finite digit-box, shell, mass and ledger checks](../../verification/scripts/LOCAL_INVERSE_REGULAR_LEDGER_20261211.py)

## All four marked triple counts on one regular parent

Fix $0<\eta<1$. Use the same regular linear starting parent, fixed bounds on $r_0,S_0$, and density assumption $a_0\ge\epsilon/\log p$ as in the width-based iteration. On each parent write $I=1_A$ for the current occupied set, $P=1_\Omega$, and form the tent $F_*$ with that parent's width, density and rank. For $j=0,1,2,3$ define the restored count
$$
 U_j=\mathbb E_{x,h}F_*(h)P(x+jh)\prod_{i\ne j,\;0\le i<4}I(x+ih).
$$
For sufficiently large $p$, any four-term-progression-free input in this domain has a regular parent in its sequence of refinements on which all four **off-diagonal** counts satisfy
$$
 U_j-aw/p\ \ge\ (1-\eta)a^3w\mu_*
 \qquad(0\le j<4).
$$
Here all four slots, the remaining host indicator, and their normalizations are the original ones. The comparison uses the recomputed width-based tent. In particular the conclusion concerns all four counts on the same parent.

To obtain the one-step estimate, suppose a marked restored count satisfies $U_j\le(1-\delta)a^3w\mu_*$ for fixed $0<\delta<1$. Apply the [adjacent-pair localization](LOCAL_INVERSE_NESTED_20261211.md) to the three occupied slots of this particular count. Choose its first shrink constant $c_0$ so that perturbing the pair costs at most $\delta a^3w\mu_*/16$. After normalization the nonnegative count is at most $(1-15\delta/16)a^3w$.

Take a color-density tolerance $0<\theta\le\delta/32$ to be decreased below. If any color in an interior center has density above $(1+\kappa)a$, take that child, with $\kappa=\delta\theta/192$. Otherwise the expected positive shortfall from $a$ on the interior is at most $\kappa aw+O(a^2w/L)$ for each color by the regular shell estimate. For large $p$, the shell term is at most $\delta\theta aw/192$ and the interior has probability at least $(1-\delta/32)w$. Markov's inequality and the union bound leave centers of probability at least $(1-\delta/16)w$ with all three color densities at least $(1-\theta)a$. Averaging the nonnegative count over these centers and restricting the third point to the comparison Bohr set gives a pair of occupied colors with normalized correlation at most
$$
 \frac{1-15\delta/16}{(1-\delta/16)(1-\theta)^3}\,\frac1\beta
 \ \le\ (1-\delta/2)\frac1\beta,
$$
where $\beta$ is the ambient mass of the comparison Bohr set. The denominator before $1/\beta$ is at least $1-5\delta/32$.

Choose the second shrink constant $c_1$ so each of the three reference correlations differs from $1/\beta$ by at most $\delta/(24\beta)$. The centered pairing has magnitude at least $\delta/(4\beta)$. The same even moment $k=O(\log(2/a))$, Hölder's factor $b^{1/k}\ge1/e$ for the small color of density $b$, and the mixed moment comparison with $2^{1/k}\le2$ give one centered autocorrelation of norm at least $\delta/(24\beta)$. Shrink the support of its probability measure as in the localization proof. Bloom–Sisask Proposition 18 with parameter $\delta/24$ gives an uncentered norm at least $(1+\delta/96)/\beta$ at moment $O_\delta(k)$. Proposition 15 with dilation $1$ then gives a translate of relative density at least $(1+g_\delta)a_i$ for one of the two large colors of density $a_i$, with $g_\delta>0$ depending only on $\delta$. The thresholds just obtained apply for every $\theta\le\delta/32$. We may therefore choose $\theta\le g_\delta/[2(1+g_\delta)]$ as well. Returning the translate to the parent gives density at least $(1+g_\delta/2)a$. The two alternatives give the one-step gain $1+\min(\kappa,g_\delta/2)$, with the rank and additive mass bounds (4) carrying constants depending on $\delta$. [Bloom and Sisask, Propositions 15 and 18](https://arxiv.org/pdf/2302.07211)

Now run the iteration with $\delta=\eta/2$, refining whenever at least one marked count is deficient. There are at most $O_{\eta,\epsilon}(\log L)$ gains, and (4) keeps both $r$ and $S$ bounded by a fixed polynomial in $\log L$ throughout. The endpoint argument rules out density above $4/5$. The trajectory must therefore meet a regular parent with $U_j>(1-\eta/2)a^3w\mu_*$ for every $j$. Each restored diagonal is exactly $aw/p$. Its fraction of $a^3w\mu_*$ is $1/(pa^2\mu_*)$, at most $\eta/2$ for sufficiently large $p$ by (3). This proves the four simultaneous inequalities.

For a fixed $\epsilon$ and fixed constants in the initial rank and mass bounds, a diagonal choice also gives a common tolerance $\eta(p)\to0$. Indeed choose increasing thresholds $P_n\ge 2^n$ at which the fixed-$1/n$ conclusion holds for every subsequent eligible prime ($n\ge2$). Use $\eta(p)=1/n$ on $[P_n,P_{n+1})$. The parent may depend on the input and on the tolerance. This argument gives no specified decay rate for $\eta(p)$. [Finite checks of the constants](../../verification/scripts/LOCAL_INVERSE_REGULAR_LEDGER_20261211.py)

## Six upper pair counts and a negative centered fourth-order term

On the same width-based linear domain, write $I_k=I(x+kh)$ and $P_k=P(x+kh)$ for $0\le k<4$. For every fixed $0<\delta<1$, the preceding iteration can produce a regular parent on which all four lower triple tests hold with tolerance $\delta$, and all six restored pair counts satisfy
$$
 V_{ij}=\mathbb E_{x,h}F_*(h) I_i I_j\!\!\prod_{k\notin\{i,j\}}P_k
 \ \le\ (1+\delta)a^2w\mu_*\qquad(0\le i<j<4).
$$
In fact the proof gives this upper bound with the two host indicators omitted.

Fix a pair and put $d=j-i\in\{1,2,3\}$. After moving the uniform starting variable to slot $i$, its bare count divided by $\mu_*$ is $\mathbb E I(x_0)I(x_0+dh_0)$, where $x_0$ is uniform and $h_0$ has law $F_*(h_0)/(p\mu_*)$ independently. Choose a regular Bohr set $B_0$ on the parent frequencies of chordal width comparable to $c\delta a(H_*+1)/(rp)$, with small absolute $c>0$. For independent uniform $s,t\in B_0$, use anchors $X=x_0+ds$ and $Y=x_0+dh_0+dt$. Their recovered step is $(Y-X)/d=h_0+t-s$. Thus for fixed $s,t$ the change in the normalized pair count is bounded by
$$
 \frac{aw}{\mu_*}\mathbb E_h|F_*(h-t+s)-F_*(h)|
 \ \le\ (\delta/4)a^2w .
$$
The change of variables translates $x_0$ and $h_0$. At fixed recovered step, the occupied pair probability in the uniform first anchor is at most $aw$. The last inequality follows from the product-tent translation bound since every coordinate of $t-s$ is $O(c\delta a(H_*+1)/r)$.

Use the inner and outer parent shrinks with $\rho=1000(H_*+1)/(\nu p)$ as above. On each inner center $x_0$ and each supported $h_0$, both whole translates $x_0+dB_0$ and $x_0+dh_0+dB_0$ lie in the parent. If either translate there has occupied density above $(1+\delta/8)a$, take it as the child. It is a regular Bohr translate, since $d$ is invertible. Its rank is at most $r$ and its mass is at least $w(c'\delta a^3/(r^2L))^r$ by the width ratio with the parent and the regular Bohr shrink size bound. This fits (4) with constants depending on $\delta$.

In the other case, conditional independence of $s,t$ bounds the perturbed pair probability at every inner center by $(1+\delta/8)^2 a^2$. If the product is positive at an exterior center, occupancy of the first anchor forces $x_0$ into the outer shrink, so the remaining contributing centers have total probability $O(a^2w/L)$. For sufficiently large $p$ this is at most $\delta a^2w/4$. Adding the translation error bounds the original normalized bare count by
$$
 a^2w\big[(1+\delta/8)^2+\delta/2\big]\le(1+\delta)a^2w .
$$
An excessive pair therefore gives a genuine density increment. On each parent refine if any bare pair exceeds its threshold or any restored triple is below the threshold used in the preceding section (use $\delta/2$ for the triple test to retain the off-diagonal conclusion). Every refinement has fixed positive gain depending only on $\delta$ and obeys (4) with such constants. The same step and terminal-density arguments give all ten inequalities simultaneously.

For each singleton put $W_i=\mathbb E_{x,h} F_*(h)I_i\prod_{k\ne i}P_k$. Every occupied anchor in the inner shrink keeps the other three slots in the host for every supported step, including negative multiples of the step. At most $O(a^2w/L)p$ occupied points lie outside the inner shrink. Consequently $W_i\ge(1-O(a/L))aw\mu_*$. Also $T_*=\mathbb E F_*\prod P_k\le w\mu_*$, and progression-freeness gives $\mathbb E F_*\prod I_k=aw/p$ exactly. Expanding on this parent now yields
$$
 \begin{aligned}
 R_4&=\mathbb E_{x,h}F_*(h)\prod_{k=0}^3(I_k-aP_k)\\
 &=aw/p-a\sum_j U_j+a^2\sum_{i<j}V_{ij}-a^3\sum_iW_i+a^4T_*\\
 &\le aw/p-\big[1-10\delta-O(a/L)\big]a^4w\mu_* .
 \end{aligned}
$$
Here the four triple errors contribute $4\delta$, and the six pair errors contribute $6\delta$. Formula (3) with the fixed polynomial budgets gives $\log(1/\mu_*)=(\log L)^{O(1)}$ as an upper bound. In particular $pa^3\mu_*\to\infty$, which absorbs the displayed diagonal even at the fourth-order scale. For each fixed $\zeta>0$ choose $\delta$ sufficiently small and then $p$ large enough to obtain $R_4\le -(1-\zeta)a^4w\mu_*$. The same threshold diagonalization gives $\zeta(p)\to0$ for fixed starting budgets and $\epsilon$. Converting this signed count on a regular linear parent into a phase with the required correlation remains open. [Finite pair perturbations and quartic expansion](../../verification/scripts/LOCAL_INVERSE_REGULAR_LEDGER_20261211.py)

## Consequence for an integer interval counterexample

If the notebook's logarithmic interval bound were false, there would be a fixed $\epsilon>0$ and arbitrarily large primes $p$ with a regular linear parent of the following kind. Put $L=\log p$. Its rank and log inverse ambient mass obey $r,S\le L^{o(1)}$, and its AP-free occupied set has $a\gg_\epsilon1/L$, $a\to0$. On this same parent the four off-diagonal triple counts are at least $(1-o(1))a^3w\mu_*$, the six host-tested pair counts are at most $(1+o(1))a^2w\mu_*$, and the centered quartic is at most $-(1-o(1))a^4w\mu_*$. The radius in these simultaneous conclusions is determined by the final regular Bohr width.

Indeed a counterexample gives AP-free subsets of $[0,N)$ of size at least $\epsilon N/\log N$ for unbounded $N$. Take a prime $16N<p<32N$ by Bertrand's postulate. An interval of length $N$ fits inside a translate of a rank-one regular Bohr set with frequency one and chordal width in $[1/2,1]$. Regularity follows by choosing the width using Lemma 25, and each such set contains the centered arc $|x|_p\le p/(4\pi)$. An affine translation preserves field progressions. In the original interval every field progression lifts to an integer progression since the two consecutive second differences are divisible by $p$ and have magnitude smaller than $2N$. The regular starting density is therefore $\gg\epsilon/L$ and the initial rank and log inverse mass are bounded. Apply the joint iteration just proved. In its diagonalization, increase the threshold for tolerance $1/n$ until its fixed polynomial rank and mass bounds are at most $L^{1/n}$. This gives $r,S\le L^{o(1)}$ simultaneously with errors tending to zero.

There is also a long integer progression witnessing almost the final density. Write $\Omega=y+B$ and set
$$
 M=\lfloor\exp(L/(8r))\rfloor,\qquad \rho=1/(1000rML^2).
$$
The volume bound $|B_\rho|\ge(\rho/4)^r|B|$ gives a nonzero $h\in B_\rho$, since $r\log(4/\rho)\le L/8+o(L)$ and $S=o(L)$. For $0\le j<M$, translation by $jh$ takes $B_{1-M\rho}$ into $B$. Regularity bounds the fraction of $B$ outside this inner set by $100rM\rho\le1/L^2$. Consequently, for a uniform initial $x\in\Omega$, the probability of $x+jh\in A$ is at least $a-1/L^2$ (apply the same inclusion with $-h$). Some length-$M$ progression has at least $M(a-1/L^2)$ occupied positions. Its index set is integer four-term-progression-free because $h\ne0$, $M<p$ and the original set is cyclically AP-free. In particular $a\le r_4(M)/M+1/L^2\to0$ by the qualitative four-term theorem. The argument uses no quantitative four-term bound. A remaining task is to exclude this particular sequence of regular, near-random lower-order counts with a negative fourth-order term. A criterion from coherent derivative frequencies that supplies an actual mixed child is given in the [completion-cell argument](COMPLETION_CELL_INCREMENT_20261211.md). [Szemerédi's four-term theorem](https://www.cs.umd.edu/users/gasarch/TOPICS/vdw/szdensity.pdf)

## A regular parent with small pair variance

Write $P=1_\Omega$, $u=1_A-aP$, $F=F_*$ and $\mu=\mu_*$. Use normalized real correlation $(f\circ g)(h)=\mathbb E_x f(x)g(x+h)$, and write $\|d\|_F^2=\mathbb E_h F(h)|d(h)|^2/\mu$. For each fixed $0<\tau<1$, the regular iteration above can enforce the additional test
$$
 \|u\circ u\|_F\le \tau a^2 w .                                           \tag{5}
$$
The four triple tests, six pair tests and negative centered quartic hold on this same parent. In the hypothetical interval counterexample sequence the normalized left side of (5), divided by $a^2w$, can therefore tend to zero.

**One-step proof.** Translate the parent to $B$ and let $A'=A\cap B_{1-\rho}$ for the regular inner shrink used above. Put $a'=|A'|/|B|$ and $u'=1_{A'}-a'1_B$. The shell costs $O(a^2w/L)$ in ambient mass, so $a-a'=O(a^2/L)$, $\|u'-u\|_1=O(a^2w/L)$ and, uniformly in $h$,
$$
 |(u'\circ u')(h)-(u\circ u)(h)|\le2\|u'-u\|_1 .
$$
Here and below $L=\log p$. A failure of (5) gives $\|u'\circ u'\|_F\ge(\tau/2)a^2w$ for sufficiently large $p$.

Choose $D_1$ on the parent frequencies at a regular chordal width comparable to $c_\tau a^2(H_*+1)/(rp)$, then take a regular shrink $D_2$ of $D_1$ by a factor comparable to $1/(100r)$. Write $\mu_D=1_D/(|D|/p)$ and
$$
 \sigma=(\mu_{D_1}\circ\mu_{D_1})*(\mu_{D_2}\circ\mu_{D_2}),\qquad
 q(h)=|(u'\circ u')(h)|^2 .
$$
The Fourier coefficients of $\sigma$ and $q$ are nonnegative. For $q$ this follows by multiplying two copies of the real autocorrelation, whose Fourier coefficients are $|\widehat u'|^2$. Thus $(q*\sigma)(h)\le(q*\sigma)(0)=\mathbb E_h\sigma(h)q(h)$ everywhere. Every displacement in the support of $\sigma$ is $O(c_\tau a^2(H_*+1)/r)$ in each integer frequency coordinate. The [product-tent translation estimate](LOCAL_INVERSE_NESTED_20261211.md) gives $\|F*\sigma-F\|_1/\mu\le Cc_\tau a^2$. Cauchy–Schwarz gives $\|q\|_\infty\le (a'w)^2$. Hence
$$
 \mathbb E_h\sigma(h)q(h)\ge \mathbb E_h (F*\sigma)(h)q(h)/\mu
 \ge \|u'\circ u'\|_F^2-Cc_\tau a^4w^2
 \ge (\tau^2/8)a^4w^2
$$
by taking $c_\tau$ sufficiently small. In the first inequality use symmetry of $\sigma$ to move the convolution onto $q$.

Set $f=\mu_{A'}-\mu_B=u'/(a'w)$ and write $Z=w(f\circ f)$, $Y=w(\mu_{A'}\circ\mu_{A'})$. Then $\|Z\|_{L^2(\sigma)}\ge\tau/3$, with $\mathbb E_h\sigma(h) Z(h)\ge0$ by nonnegativity of both Fourier spectra. For every $h\in\operatorname{supp}\sigma$, translation by either sign of $h$ sends $A'$ into $B$. The two cross correlations $\mu_{A'}\circ\mu_B$ and $\mu_B\circ\mu_{A'}$ are therefore exactly $1/w$ there. The parent inner shrink also survives these translations, giving $1-O(a^2/L)\le w(\mu_B\circ\mu_B)(h)\le1$. Expanding $f\circ f$ now gives $|Y-(1+Z)|\le O(a^2/L)$ on the support. In particular
$$
 \|Y\|_{L^2(\sigma)}
 \ge \sqrt{1+2\mathbb E_h\sigma(h)Z(h)+\|Z\|_{L^2(\sigma)}^2}-O(a^2/L)
 \ge \sqrt{1+\tau^2/9}-O(a^2/L)>1+c\tau^2
$$
for an absolute $c>0$ and sufficiently large $p$. Apply the [Bloom–Sisask Proposition 15 input used in the nested proof](LOCAL_INVERSE_NESTED_20261211.md) to $A'$ in $B$, with moment $2$, dilation $1$, small regular sets $D_1,D_2$ and their displayed convolution of autocorrelations. It gives a regular $J_0\subseteq D_2$ and a translate of $A'$-density at least $(1+g_\tau)a'\ge(1+g_\tau/2)a$. This translate meets $A'$ and its internal differences belong to $D_2-D_2\subseteq B_\rho$, so the whole translate is in the original parent. Partitioning the coordinate arcs of $B$ as in (3) gives $|D_2|/p\ge w(c'_\tau a^4/(r^3L))^r$. The rank and additional log size cost of Proposition 15 are within (4) with constants depending on $\tau$. This is a multiplicative linear refinement whenever (5) fails. Including this test in the existing iteration and choosing successive thresholds for fixed tolerances gives the simultaneous conclusions.

## How many derivative frequencies can carry the deficit?

For each $h$, let $D_h(t)=\mathbb E_xu(x)u(x+h)e_p(-tx)$ and allow any set $S_h$ of at most $k$ frequencies, depending on $h$. On the regular counterexample parents just obtained,
$$
 \mathbb E_h F(h)\sum_{t\in S_h}|D_h(t)|^2
     \le (16+o(1))\,k a^4 w^2\mu .                                         \tag{6}
$$
Indeed $|D_h(t)|\le (|u|\circ|u|)(h)$ for every $t$. The Boolean identity $|u|=(1-2a)u+2a(1-a)P$ gives a sharper majorant than the global Cauchy–Schwarz bound. For any $h$ in the support of $F$, the inner shrink remains in $B$ after adding either $h$ or $-h$. Since $u$ has zero sum, both $|(P\circ u)(h)|$ and $|(u\circ P)(h)|$ are at most the omitted shell mass $O(a^2w/L)$. Also $0\le P\circ P\le w$. Expanding the majorant and using the $L^2(F/\mu)$ triangle inequality yields
$$
 \big\||u|\circ|u|\big\|_F
 \le (1-2a)^2\|u\circ u\|_F+O(a^3w/L)+4a^2(1-a)^2w
 \le (4+o(1))a^2w ,
$$
which proves (6). For *horizontal* lines there is a stronger bound. The positive-Fourier Cauchy–Schwarz estimate in the [line argument](COMPLETION_CELL_INCREMENT_20261211.md) gives $L(0,b)\le L(0,0)=\mu\|u\circ u\|_F^2$ for every fixed $b$. In fact its first upper bound there is $\sum_{t,t'}\widehat F(t-t')|\widehat u(t)|^2|\widehat u(t')|^2$, exactly $L(0,0)$. Consequently even the **unsigned** mass on $O(1/w)$ horizontal lines is $o(a^4 w\mu)$.

To carry a fraction $\theta>0$ of $a^4w\mu$ on the general sets $S_h$, (6) requires $kw/\theta\ge 1/(16+o(1))$. This necessary condition applies as well to the magnitude of a signed contribution with factors $\cos(4\pi th/p)$. It excludes the sufficient regime $kw/\theta=o(\sqrt a)$ from the line-count estimate on this sequence of parents. A stronger gain from dispersed derivative energy, or from additional information on individual frequencies, remains open.
