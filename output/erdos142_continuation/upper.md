# Three terms · charging the marked rank to the observed energy

## Result

This note modifies the optimization in [the previous audit](../erdos142_hybrid/upper.md). Equation labels refer to [forecast.tex](../tex/forecast.tex). The revised estimate applies even when the exponential penalty in (K4) is tiny.

Use the local setup (2)–(4) with parent density $a$ and $|B_1|\ge100/a^3$. Fix $0<\delta<1$, choose $\eta=(1+\delta)/2$, and take a sufficiently large constant $L_*$ depending only on $\delta$. Write
$$
 L=\max(L_*,\log(4/a)),\quad p=\log L,\quad H=10^{50}L^2.
$$
When the direct tests fail, use the $\varphi,d,\beta,V$ of (4), taking the least even order at least $1000L$ in (3). Define the following number **before** the smoothing stages, with $D(C)=\log(|V^+|/|C|)$ and $B_1$ as in (J3).
$$
 R=1+\max_{\varnothing\ne C\subseteq V,\ D(C)\le H/4}
       \log\frac{\int(\varphi*\mu_C)^2}{d^2\beta}.
$$
There is a child with log density gain $g$ and a list of $h$ new frequencies, $h_0$ marked, satisfying
$$
 g\gg R,\qquad
 h_0\ll_\delta \frac{L^2g}{\min(R,L^\delta)},\qquad
 h\ll_\delta L^2g\min\!\left(\log p,\frac{p}{\min(R,L^\delta)}\right).
 \tag{A}
$$
The inherited widths, new widths and relations obey the conditions after (17). A successful direct test instead has fixed positive minimum log gain and zero new frequencies. All the estimates here are local and unconditional. An improved exponent for $r_3(N)$ requires additional information about the sequence of steps.

For example, (J6) also gives $R\ge 1+\log B_r(\varphi,V)-o(1)$ for every integer $1\le r\le H/(16L)$, uniformly in $r$. In fact $D(V)\le\log(1+10^{-9})$ and $D(V)+3rL<H/4$. Thus a low value of $R$ controls a whole range of moments, including (4).

## An energy-dependent comparison

Use (K4) with $H_0=H$, $R_c=100L/p$, and the same function $G_c$ and $w_c=\log(1000R_c)$. Set
$$
 t_*=\lceil\log_2(100L)\rceil,\qquad u_j=\max(1/100,L2^{-j}),\quad
 z_j=j/(4t_*),\qquad E_j(x)=G_c(10p(x/H-0.45)-j).
$$
Replace the score from (J8) by
$$
 S_j(F,z)=\max_{\varnothing\ne C\subseteq V_z,\ D(C)<H}
    \{e^{-D(C)/H}\log B_1(F,C)-E_j(D(C))\}.
$$
The factor multiplying log energy is the change that matters. When a test set is enlarged by a factor $e^x$, its log energy must fall on the scale $(\log b)x/H$ at a maximizer of energy $b$. This holds even if the $E_j$ term is negligible.

Initially $S_0(\varphi,0)>0.055$ by (4) and (J5)–(J8), since the set obtained there has deficit at most $10^5 L^2$. The same score is at least $e^{-1/4}(R-1)-o(1)$ since $E_0(H/4)=10^{-3}L^{-2}$. In particular $S_0(\varphi,0)\ge0.04R$ for large $L$.

Suppose $j<t_*$, $u=u_j$, $F\le d e^u$, and $S_j(F,z_j)>0.05$. The support and normalization of $F$ are those of (J3). The score is at most $L$ since $Z_F\le e^u$. Divide $[z_j,z_{j+1}]$ into $\lceil L^4\rceil$ equal intervals. By monotonicity there is one $[z,z']$ on which the score increases by at most $L^{-2}$. Write $A$ for a maximizing set at $z$, and put
$$
 D=D(A),\quad b=B_1(F,A),\quad B=1+\log b,\quad E=E_j(D),\quad B_c=\min(E,R_c).
$$
Then $0.05<\log b\le u$, $E\le\log b$ and $B\le21\log b\le21u$. We have $D<0.7H$ since $2.5p-t_*>1.05p$ and $w_c<p$ for sufficiently large $L$. At $0.7H$ the tangent part of $G_c$ exceeds $5L$.

For every nonempty $C\subseteq V_{z'}$ with $D(C)<H$, the score comparison gives
$$
 \log B_1(F,C)\le e^{(D(C)-D)/H}\log b+
 e^{D(C)/H}\big(E_j(D(C))-E+L^{-2}\big).
 \tag{B}
$$
In particular for $D(C)\le D-x$, $0\le x\le D$, the upper bound is
$$
 \log b-\frac{Bx}{42H}+3L^{-2},
 \tag{C}
$$
using $1-e^{-x/H}\ge x/(2H)$. We will use (C) on a subset from (J6) as well as (B) on the original sets.

## Choice of parameters

The two rows split at a power of $L$. The letter $P$ in the first row means $\max(p,B^{(1-\eta)/20})$. Use
$$
\begin{array}{c|cccc}
 & A_0 & \epsilon & d_* & f_*\\ \hline
 B\le L^\eta & B &10^{-8}P^{-4}&P^5&\sqrt{\log P}\\
 B>L^\eta & \min(B,L/p)&10^{-8}&p&\sqrt{\log A_0}+p^5 A_0/L
\end{array}
$$
and
$$
 q=\left\lfloor\frac{10^{-18}H}{u d_* A_0}\right\rfloor,\quad
 T_0=qu,\quad x_0=\frac{H f_*}{d_* A_0},\quad
 n=\lceil C_0 u d_* f_*\rceil,\quad v=\log(10^4/\epsilon^2).
$$
The absolute constant $C_0$ is sufficiently large after the constant in the entropy inequality below. The error $\epsilon$ is separate from the regularity error $\varepsilon=10^{-9}$.

Here are uniform checks. In the first row $A_0P^{10}\le L^{(1+\eta)/2}$ for large $L$, by considering the two terms defining $P$. Thus the raw order tends to infinity and $\epsilon q\gg L/(A_0P^9)\gg L^{(1-\eta)/2}$. In the second row the raw order is at least $10^{32}$. Both rows give $100(v+1)\le\epsilon q$ and $T_0/x_0\le10^{-18}/f_*=o(1)$. Also $x_0/H=o(1)$, $x_0/u\to\infty$, $L^{-2}=o(x_0/H)$ and $T_0/p\to\infty$. For the latter assertion in the second row, $u\ge B-1>L^\eta-1$. The key bounds for the two observation tests are
$$
 \min\left(\frac{q A_0 x_0}{H},\frac{A_0 x_0^2}{Hu}\right)
 \gg\frac{L f_*}{d_*^2 A_0}\gg p^3 .
 \tag{D}
$$
In the first row use the power saving just proved. In the second use the second summand in $f_*$. The floor costs at most a factor two.

For every nonempty $C\subseteq V_{z'}$ with $D(C)\le D+20T_0$ we have $D(C)<H$ and
$$
 \log B_1(F,C)\le\log b+\epsilon/10. \tag{E}
$$
Indeed the argument of $G_c$ increases by at most $200p T_0/H=o(1)$, so its slope on the increasing interval is at most $2B_c$. By (B) the increase in log energy is at most
$$
 50 B T_0/H+1600 p B_c T_0/H+4L^{-2}.
$$
Use $B_c\le100A_0$, $B\le 2p A_0$ and $p/d_*\le P^{-4}$ in the first row or $p/d_*=1$ in the second. The small multiplier $10^{-18}$ in $q$ covers these constants.

## Entropy and recovery of the energy

We spell out how (C) and (E) replace the prior penalty tests. The thinning calculation (J5)–(J7) works for $u\ge0.01$. By (J3), $B_r(F,C)\ge(1+\varepsilon)^{-1}$. Thus under the size-squared bias the probability of a retained set smaller than $e^{-3ru}|C|$ is at most $e^{-3ru}$, since $(1+\varepsilon)^2\le e^u$. Its contribution to the mean of $Z_F$ is at most $e^{-2ru}$. For $ru\to\infty$ this gives a subset with log energy at least $\log B_r(F,C)-2e^{-2ru}$. The same calculation holds for labels with repetitions, using independent coins per label.

Use (J5) on $A$ at order $q$. Markov's inequality on the two failure proportions at $v,p^2$ and the size bound give one set of size at least $e^{-3T_0}|A|$ with failure proportions at most $4e^{-v},4e^{-p^2}$. Remove points with first failure proportion exceeding $\epsilon/2$, losing at most $8e^{-v}/\epsilon$ of this set. The survivor $Y$ satisfies both lines of (K9), and $D\le D(Y)\le D+4T_0$.

Let $W$ and the laws $\nu,\pi$ be as in (K10)–(K11), for any nonempty $T\subseteq W$. In particular $W$ has initial widths $(z'-z)\lambda w_V/8$, and $\nu$ is the sum law of independent uniform elements of $Y,T$. Under $\pi$ the two observations share the shift from $T$. We claim that (K10) holds with $A_0$ in place of $1+E$. For levels $x,x'\in[x_0,2H]$ with either tail smaller than $e^{-x/4}$ or $e^{-x'/4}$ respectively, use $A_0\le21u$. Otherwise decompose the conditioned marginals into uniform laws on sets of size $\lfloor e^{3x/4}|Y|\rfloor$ and $\lfloor e^{3x'/4}|Y|\rfloor$ as in (K10). Each such $C$ at level $x$ has
$$
 D(C)+3ru\le D+4T_0-3x/4+\log 2+3x/32\le D-x/2
$$
for the common integer $r=\lfloor\min(x,x')/(32u)\rfloor$. Apply (C) to the size-controlled subset from thinning at this order. It follows that
$$
 \log B_r(F,C)\le \log b-c A_0 x/H,
$$
since $ru\gg x_0$ and $L^{-2}=o(x_0/H)$. The other level has the same bound with $x'$. Cauchy–Schwarz for the positive Fourier kernel $Z_F^r$ and $p^2/q=o(A_0x_0/H)$ from (D) give
$$
 (\nu\otimes\nu)(\mathcal S\cap(D_x\times D_{x'}))\le
 \exp(-c' A_0xx'/(Hu)),
$$
with $\mathcal S,D_x$ defined as in (K10).

The entropy argument (K11) now gives $I_T\ge c'' A_0(e_T-3x_0)_+^2/(Hu)$. Indeed $|V_{z'}|/|Y|\le e^H$, so truncating the surprise above $2H$ and dropping levels below $x_0$ loses at most $x_0+e^{-H}$ in mean. Under the product law there are $O(p^2)$ dyadic rectangles, whose exponential contributions at one eighth of the preceding rate sum to $o(1)$ by (D). Under $\pi$ the expected product of the truncated surprises is at least the square of their mean by conditioning on the common shift. The failure in the second line of (K9) costs at most $32 H^2e^{-p^2}=o(x_0^2)$. The entropy inequality in (6) and (D) absorb the bounded normalization error when $e_T\ge3x_0$.

The posterior remains uniform on each nonempty consistent set, so (K12) applies without changes. Its reciprocal estimate, summed as in the prior audit, gives
$$
 e_n\le4x_0,\qquad
 K_{2n}\ll H+n x_0+\frac{Hu}{A_0}\log(2+2n A_0/u)
 \ll_\delta \frac{Hu f_*^2}{A_0}.
 \tag{F}
$$
For the first estimate use $Hu/(A_0 n x_0)\le1/(C_0 f_*^2)$. For the second, $A_0\le21u$. In the first row $\log A_0\le20\log P/(1-\eta)$. In the second $A_0>L^\eta$ for large $L$ and $f_*\ll p^4$, so the logarithm is $O(\log A_0)$. Also
$$
 4x_0/n\le 4H/(C_0 u d_*^2 A_0)\le\epsilon q/100
$$
by the floor bound and $d_*\epsilon\ge10^{-8}p$. Thus (K14) holds by the same simultaneous Markov selection.

For clarity, this uses only the *mean* information on $[n,2n)$ to choose the realized set $T$. For that $T$, (K9) and the binary entropy inequality in the recovery step of (K15) give probability at least $e^{-\epsilon q/2}$ for $Z_F(s-t)\ge b e^{-v/q}$ under $\nu\otimes\nu$. The labelled set $Y\times T$ at the sum positions therefore has $q$-moment at least $b^qe^{-v-\epsilon q/2}$. Thinning yields (J14) since $2e^{-2T_0}=o(\epsilon)$. Discarding fibers smaller than $e^{-5T_0}|Y|$ costs at most $2e^{-2T_0+u/2}=o(\epsilon)$ in norm. Each retained fiber has deficit at most $D+9T_0$. Use (E) for its energy and that of $Y$, and the pointwise first line of (K9) for its inner product with the mean on $Y$. This gives exactly (J15), hence (K15) with
$$
 K(U)\le4(K_{2n}+1)+3T_0+\log2\ll_\delta Hu f_*^2/A_0.
$$

## The child and the iteration

Apply (11) with $m=\lceil100/\epsilon\rceil$. In the first row use $\theta=1-P^{-2}$ and degree $\lfloor\sqrt P\rfloor$. As in (11a)–(11b), the bad phase probability is at most $32\lfloor\sqrt P\rfloor^2/P^2$, and the expected log of each marked factor is at least half the log of the degree for large $P$. This divides the bound for marked additions by $\log P$. In the second row take $\theta=1/2$, degree one and mark every addition. With $J'$ as in (11) and $F'=\varphi*\mu_{J'}^{*2}$, (K15) gives
$$
 B_1(F',Y)\ge(1-20\varepsilon/m^3)
      (1-2\epsilon-28\epsilon/(1-\theta))b .
$$
Consequently the loss in log energy is at most $100\epsilon P^2$ or $100\epsilon$ in the respective rows.

To verify score propagation, write $D'=D(Y)\in[D,D+4T_0]$ and $s=S_j(F,z)$. The cost of changing the exponential weight is at most $4BT_0/H$. The penalty increase at stage $j$ is at most $80pB_cT_0/H$. Their sum is less than $\epsilon/10$ by the calculation in (E). From stage $j$ to stage $j+1$ the penalty at $D'$ decreases by at least $(1-e^{-1})B_c$ by (K4). We obtain
$$
 S_{j+1}(F',z_{j+1})\ge s+(1-e^{-1})B_c-
 \begin{cases} 2\cdot10^{-6}/P^2 & B\le L^\eta,\\
 2\cdot10^{-6} & B>L^\eta.
 \end{cases}
$$
In the second row with $E\ge1$ the penalty decrease absorbs the error. If $E<1$ in that row then $s\ge e^{-0.7}(B-1)-1\gg L^\eta$, so its relative loss is $O(L^{-\eta})$. In all cases the next score is at least
$$
 (1-O(L^{-\eta}))S_j(F,z_j)-2\cdot10^{-6}/p^2.
$$
Over $O(p)$ stages the total multiplicative loss and the total additive loss both tend to zero. In particular every reached score stays above $0.05$ and at least $0.03R$. This also validates the induction assumption used to choose the nested interval.

If $\|\varphi*\mu_{J'}\|_\infty>de^{u_{j+1}}$ we take the child from the translate observation after (12), with $g\ge u/2+\log(0.999)\ge u/4$. Otherwise $F'\le d e^{u_{j+1}}$ and the induction continues. The terminal bound $u_{t_*}=0.01$ would give every score at most $0.01$ by (J3). Thus some stage wins. At this stage $u\ge\log b\ge0.03R$, and the earlier temporary lists can be discarded.

In the first row (F) and the marked selection give $h\ll_\delta Hu\log P/B$ and $h_0\ll_\delta Hu/B$. Here $\log P/B\ll\log p$ by the definition of $P$, and $\log P\ll p$. In the second row both counts are bounded by a constant depending on $\delta$ times
$$
 Hu\left(\frac{\log A_0}{A_0}+\frac{p^{10}A_0}{L^2}\right)
 \ll Hu\left(p L^{-\eta}+p^9/L\right)\ll_\delta Hu L^{-\delta}.
$$
These inequalities prove (A). All prospective lists cost $O_\delta(L^3\log p)$ by the same estimates before a child is selected. The parameters $m$, degree, the reciprocal of $z'-z$ and the frequency counts are polynomially bounded in $L$. Hence (11a) and the proof after (17) give the same width and relation conditions, including when the host is divided by two. The regularity scale $\lambda$ depends on the rank cap. The estimate for the number of frequencies is uniform in this scale.

## Resulting volume estimate

Write $X=\max(L_*,\log(4M/r_3(N)))$, $p_X=\log X$, with $M=2N+1$. Use a sufficiently large rank cap $C_\delta X^3\log p_X$ including prospective tests, since $\sum_i g_i\le X$. Continue until the first candidate $B_1$ that fails the size test, which must occur because gains are bounded below and density is at most one. Let $i$ index completed steps, let $s_i$ count all completed steps strictly after $i$ plus one, and write $\mathcal I$ for the non-direct steps. The proof after (17) gives
$$
 \log M\ll_\delta X+
 p_X\sum_{i\in\mathcal I}
 \frac{L_i^2 g_i}{\min(R_i,L_i^\delta)}(p_X+s_i).
 \tag{G}
$$
For the dependence on $s_i$, use the partition there with $\tau=1$ and with $\lceil Q_0^{T-i+2}\rceil$ arcs for each marked coordinate added in step $i$, counting the final candidate as step $T$. Its initial error is at most $Q_0^{-(T-i+2)}$. This is at most its initial width times $Q_0^{-(T-i)}$, and is at most $Q_0^{-(T-i+1)}$ as required for the marked sum in the induction for unmarked coordinates born in the same step. The inherited-coordinate induction and coarse arcs are unchanged. Thus a marked coordinate costs $O((s_i+2)\log X)$, while unmarked additions cost $O(\log X)$ each. Failure of the size test adds $\log(100/a^3)=O(X)$.

Two conditional consequences illustrate the difference between the number of steps and the cost of a step.

* If every non-direct step at sufficiently large local $L_i$ has $R_i\gg L_i^\delta$, then (G) gives $\log M\ll X^{4-\delta}p_X$. Here $s_i=O(X)$ and $\sum L_i^{2-\delta}g_i\le X^{3-\delta}$. Bounded local $L_i$ can be included by changing the implied constant.
* Under the same assumption, if the total number of direct steps is $O(X^{1-\delta})$, then $\log M\ll X^{4-2\delta}p_X$. Indeed $g_i\gg L_i^\delta$ at the non-direct steps. Their number is $O(X^{1-\delta})$ by integrating $t^{-\delta}$ over the intervals with disjoint interiors $[\log(4/a_i)-g_i,\log(4/a_i)]$. Thus $s_i=O(X^{1-\delta})$ for all $i$.

For either exponent $d=4-\delta$ or $4-2\delta$, the corresponding conditional density loss is $\log(N/r_3(N))\gg (\log N/\log\log N)^{1/d}$ for sufficiently large $N$, by separating $X>\log M$ and absorbing the fixed embedding factor. These are implications for the specified iteration. **No argument here rules out many steps with bounded $R_i$.** Without a further estimate, (G) and (A) recover $\log M\ll X^4 p_X$. The unconditional exponent in (K1) remains unchanged. The local input (3) uses progressions of length three. There is no conclusion for larger $k$ or a relative equivalent.

## Checks

From the repository root run

~~~sh
python3 -B verification/scripts/official142_predictive.py
python3 -B verification/scripts/official142_forecast_cost.py
python3 -B output/erdos142_continuation/upper_schedule.py
~~~

The first two are archived checks of the underlying identities and the earlier schedule. The last script checks rational comparison inequalities and numerical instances of both new rows and the cap, using half the raw order as the conservative lower bound for its floor. The numerical multiplier for $n$ is illustrative. Its proof value follows the absolute constant in (K11). Finite tests do not establish uniformity, which follows from the estimates above.
