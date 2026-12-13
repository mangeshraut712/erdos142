# Three terms · audit and a sharper rank estimate

The reference throughout is [forecast.tex](../tex/forecast.tex), with its original equation labels. I checked the chain needed below locally. This is a mathematical review, with finite checks as diagnostics. It does not certify historical priority.

## What survives the audit

I found no gap in (K11)–(K17). Some points where the argument could have failed deserve explicit checks.

* In (K10) both conditioned marginals are mixtures on the **same** enlarged domain. The common power is the floor of the smaller level divided by $32u$. Its order is comparable to the smaller level divided by $u$, since $x_0/u$ diverges. The positive kernel is the integer power of the normalized autocorrelation. Its Fourier coefficients are nonnegative, so the two distinct marginals are valid inputs to the Cauchy–Schwarz bound. A marginal of mass below $e^{-x/4}$ suffices by itself, since the other level is at most $2H_0$ and $1+E\ll u$.
* In (K11) the two observed sums are conditionally independent given the common shift. The conditional means of the truncated surprise are identical, so the expected product is at least the square of the marginal mean. Only the difference event uses (K9), and its failure costs at most $32H_0^2 e^{-p^2}$. Under the product law, each dyadic rectangle costs at most the exponential with **half** the rate in (K10) because each endpoint ratio is at most two. The number of rectangles is $O(p^2)$. The entropy inequality absorbs the bounded normalization loss because $(1+E)x_0^2/(H_0u)$ diverges. No independence is used for the two observations after the shift is integrated out.
* Every consistent shift after $i$ observations has likelihood $|Y|^{-i}$, proving the posterior description. The two differences in (K12) follow by the chain rule. Nonnegativity gives monotonicity in the direction required for (K14). Joint Markov selection uses failure probabilities at most $1/10$ and $1/4$, respectively.
* In (J5) independent retention coins for distinct labels also work when positions coincide. Additional diagonal weight is at the maximum of $Z_F$. The common subset in (K9) follows by two Markov bounds and the small-set estimate. In (J14)–(J15), the discarded fraction is at most $e^{-2qu}$ and each normalized vector has norm at most $e^{u/2}$. The pointwise inner-product lower bound on the retained fibers uses the **first** line of (K9). Using only its averaged second line here would leave a gap. The score bound for the fiber energy is at order one and needs no additional thinning.
* In (11a) and the volume induction after (17), there is no need to invert $k_\xi$. A coarse arc for each unmarked coordinate gives phase at most its original width $w$ and $k_\xi w\le 1/8$, so multiplying its signed representative by $k_\xi$ involves no wraparound. The phase of the remainder is controlled on all consecutive multiples up to the prescribed cutoff using inherited axes. Passing from the child to its half dilate doubles **all** the frequencies in a relation. Width comparisons are relative on inherited axes.

The core dependencies used below are (2)–(4), the entropy inequality in the proof of (6), (11)–(11b), the volume proof after (17), (J3), (J5)–(J8), (J14)–(J15) and (K4)–(K16). The local three-term input in (3) is the midpoint identity in the odd cyclic group of order $2N+1$. A set avoiding length $k>3$ can contain nonconstant triples, so this input has no such extension.

## Modified step

Here is a way to eliminate the high-event and terminal truncation tests entirely and reduce the dependence of the rank on the penalty. Use a sufficiently large **absolute** $L_*$, put
$$
 L=\max(L_*,\log(4/a)),\quad p=\log L,\quad H=10^{50}L^2,
 \qquad R_c=100L/p .
$$
Use the proof of (4) at the least even order at least $1000L$, so its conclusion holds also with the floor on $L$. In (K4) replace $H_0$ by $H$ and take
$$
 t_*=\lceil\log_2(100L)\rceil,\quad
 u_j=\max(1/100,L2^{-j}),\qquad z_j=j/(4t_*).
$$
Every bound below applies uniformly, by choosing $L_*$ once. Write $A_0=1+\min(E,R_c)$, avoiding confusion with the maximizing set $A$.

The initial score is still above $0.055$ by (4), (J5)–(J8). At a positive score, $E\le P\le\log b\le u\le L$ by the supremum bound on $F$. This replaces (K3). It also supplies the total variation bound for selecting $z,z'$. At deficit $0.7H$ the argument of $G_c$ is at least $2.5p-t_*>1.05p$, whereas $w_c=\log(1000 R_c)<p$. Thus $G_c>0.05 pR_c=5L$ there and every maximizing deficit is below $0.7H$.

At each stage before the last, use the following schedule. The letters $f_*,d_*$ below denote numerical parameters.
$$
\begin{array}{c|c|c|c}
 &\epsilon & d_* & f_*\\ \hline
 E\le p^2 &10^{-8}p^{-4}&p^5&\sqrt{\log p}\\
 E>p^2 &10^{-8}&p&\sqrt{\log A_0}+p^5 A_0/L
\end{array}
$$
$$
 q=\left\lfloor\frac{10^{-13}H}{u d_* A_0}\right\rfloor,
 \quad x_0=\frac{H f_*}{d_* A_0},\quad
 n=\lceil C u d_* f_*\rceil,\qquad T_0=qu .
$$
Here $C$ is an absolute constant chosen sufficiently large after the constant in (K11).

### Checks needed before the entropy recurrence

* The raw order tends to infinity in the first row. It exceeds $10^{34}$ in the second, since $A_0\le 1+100L/p$. In both rows the floor costs at most a factor two, $100(v+1)\le\epsilon q$ for $v=\log(10^4/\epsilon^2)$, and $T_0/x_0\le10^{-13}/f_*=o(1)$. In particular $x_0/u\to\infty$. Also $L^{-2}=o(x_0/H)$.
* Both entries of the minimum in (K6) are at least a fixed positive multiple of $L f_*/(d_*^2 A_0)$, using $1+E\ge A_0$. In the first row this is $\gg L/p^{12}$. In the second row it is at least $p^3$ before the fixed multiplier, by the second summand of $f_*$. The number of dyadic rectangles is still $O(p^2)$. The other estimate there follows since
$$
 \frac{x_0^2}{Hu\epsilon q}\ll\frac{f_*^2}{d_*\epsilon A_0}=O(1).
$$
Indeed in the second row $f_*^2/A_0\le2\log A_0/A_0+2p^{10} A_0/L^2$.
* For (K7) the change of argument is at most $200pT_0/H=o(1)$ in both rows. Throughout this change the slope of $G_c$ is at most $2(A_0-1)$, so
$$
 \Pi_j(D+20T_0)-\Pi_j(D)
 \le [0.02+400p(A_0-1)]T_0/H<\epsilon/10.
$$
The lower bound in (K7) uses convexity unchanged. For (K8), $u\ge0.01$ suffices since $(1+10^{-9})^2\le e^u$. The weighted probability of too small a set is at most $e^{-3ru}$, and its discarded contribution is at most $e^{-2ru}$ at order $r$. The error $2e^{-2ru}$ is used only for $ru\to\infty$ and the order-one bound is direct. In (K10) one now uses $1+E\le101u$. These checks justify (K8)–(K12) with adjusted absolute constants.

### Cost of the posterior

The reciprocal bound after (K12) yields $e_n\le4x_0$, since $Hu/((1+E)n x_0)\le 1/(C f_*^2)$. Sum the minimum in that bound starting the harmonic sum at order $u/(1+E)$, instead of order $u$. Integral comparison gives
$$
 K_{2n}\ll H+n x_0+
 \frac{Hu}{1+E}\log\left(2+\frac{2n(1+E)}{u}\right)
 \ll \frac{Hu f_*^2}{A_0}.
$$
Indeed $A_0\le101u$. In the first row the logarithm is $O(\log p)$. In the second it is $O(\log A_0)$, since $p^2<A_0$ and $1+E\le A_0(1+p)$. The mean information over the sampling interval is at most
$$
 4x_0/n\le 4H/(C u d_*^2 A_0)\le\epsilon q/100
$$
for sufficiently large $C$, as $d_*\epsilon\ge 10^{-8}p$. Equations (K14)–(K15) now hold with $K(U)\ll Hu f_*^2/A_0$. The extra $T_0$ term fits this estimate. All negligible errors are uniform, since $qu\gg L/p^7$ in the first row and $u>p^2$ in the second.

### Transfer to a child

Keep precisely the two thresholds of (K16), splitting at $p^2$ here. In the second row the penalty decrease is at least $(1-e^{-1})p^2$. In the first row the same $10^{-6}/p^2$ error bound holds. Their sum over the stages is $o(1)$. If no child has been obtained by the terminal stage, then (J3) and $F\le de^{0.01}$ give $\log B_1(F,A)\le0.01$ for every $A$, contradicting the score above $0.05$. Thus one smoothing test must yield a child, unless a direct test already did. At the first successful stage the log gain satisfies
$$
 g\ge u/2+\log(0.999)\ge u/4
$$
because $u\ge0.01$. The earlier temporary lists are discarded. All new parameters governing the widths and relations are polynomially bounded in $L$ and the rank cap. In particular the endpoint change in $u$ costs no extra power of $L$.

For this winning stage the total number $h$ and the marked number $h_0$ of new axes therefore satisfy
$$
\begin{array}{c|cc}
 &h/(L^2 g)&h_0/(L^2 g)\\ \hline
 E\le p^2 & O(\log p/A_0)& O(1/A_0)\\
 E>p^2 &O(\log A_0/A_0+p^{10}A_0/L^2)&
 O(\log A_0/A_0+p^{10}A_0/L^2).
\end{array}
$$
Direct tests need zero axes. There is no circular rank cap. Each prospective smoothing test needs $O(L^3\log p)$ new axes, since the posterior estimate precedes the selection in (11).

## Consequences and limitation

Write $X=\max(L_*,\log(4M/r_3(N)))$, $p_X=\log X$. The sum of the gains is at most $X$. Thus the cumulative total rank, including allowance for prospective tests, is $O(X^3\log p_X)$ in place of $O(X^3p_X)$. The cumulative marked rank remains $O(X^3)$. The volume estimate after (17) now gives
$$
 \log(1/\beta)\ll X^3 p_X\log p_X + X^4 p_X .
$$
This reduces the first cost in (K17). The leading unconditional estimate is unchanged. For $L=\log N$ it gives $\log(N/r_3(N))\gg (L/\log L)^{1/4}$, whereas (T71) in [the construction paper](../../docs/manuscript/official142_contact_transport.tex) states an upper estimate for this loss with leading term $2.2022129624\sqrt L$. The unspecified constant in the former estimate is absolute. This audit does not rederive the construction or its decimal constant.

There is a stronger **conditional** implication. Fix $0<\delta<1$. If the iteration can always use direct tests or winning stages with $E\ge L^\delta$ at every sufficiently large local $L$, the marked rank is $O_\delta(X^{3-\delta}p_X)$. Bounded local $L$ costs at most a constant per step. The same rank cap and volume proof would then give
$$
 \log M\ll_\delta X^{4-\delta}p_X^2,\qquad
 \log(N/r_3(N))\gg_\delta
 \left(\frac{\log N}{(\log\log N)^2}\right)^{1/(4-\delta)}.
$$
The implication uses the usual size test at each candidate and the contradiction from density exceeding one. The **missing hypothesis** is control of the gains charged to small-penalty stages. The schedule permits $E=o(1)$ repeatedly. No claim here proves the density-drop limit or a relative equivalent.

## Reproduction

I reran the archived checks from the repository root. The first uses exact arithmetic and the second is a numerical diagnostic of the original schedule.

~~~sh
python3 -B verification/scripts/official142_predictive.py
python3 -B verification/scripts/official142_forecast_cost.py
~~~

Here is a separate numerical diagnostic for the modified schedule. The finite samples test both regimes and the capped slope. They do not supply a constant for (K11). The trial multiplier for the information bound is purely numerical. For the proof choose the absolute multiplier after (K11) as explained above.

~~~python
from decimal import Decimal as D, localcontext, MAX_EMAX, MIN_EMIN

if not __debug__:
    raise RuntimeError("Assertions must be enabled")
with localcontext() as ctx:
    ctx.prec, ctx.Emax, ctx.Emin = 70, MAX_EMAX, MIN_EMIN
    checked = 0
    for p in map(D, (10**6, 10**8, 10**10)):
        L = p.exp()
        H, R = D("1e50")*L*L, 100*L/p
        assert (1000*R).ln() < p
        assert D("2.5")*p-(p+D(100).ln())/D(2).ln()-1 > D("1.05")*p
        for E in (D(0), p, p*p, p*p+1, p**3, R/2, R, L):
            A = 1+min(E, R)
            for u in (max(E, D(".01")), L):
                if E <= p*p:
                    eps, d, f = D("1e-8")/p**4, p**5, p.ln().sqrt()
                else:
                    eps, d, f = D("1e-8"), p, A.ln().sqrt()+p**5*A/L
                    assert f*f/A < 4*p.ln()/(p*p)
                raw = D("1e-13")*H/(u*d*A)
                x, n = H*f/(d*A), 10**28*u*d*f
                assert raw > 2 and raw*eps/2 > 100*((D(10000)/eps**2).ln()+1)
                assert x > 1000*raw*u
                assert raw/2*(1+E)*x/H > p**3 and (1+E)*x*x/(H*u) > p**3
                assert 4*x/n <= eps*raw/200
                assert (D(".02")+400*p*(A-1))*raw*u/H < eps/10
                assert (2+2*(n+1)*(1+E)/u).ln() < 16*f*f
                checked += 1
    print(checked, "schedule tests passed")
~~~
