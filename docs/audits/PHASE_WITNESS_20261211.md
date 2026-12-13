# A deterministic zero-completion witness with an explicit quadratic phase

11 December 2026. Write $e_p(y)=\exp(2\pi i y/p)$. Present $\Omega=\mathbb F_p$ by the single linear constraint $x\in[0,p-1]$. Thus $r=w=1$. For $A\subset\Omega$ of density $a$ let

$$D_1=\max_{t\ne0}|\mathbb E_x(1_A-a)e_p(tx)|,\qquad
D_2=|\mathbb E_x(1_A-a)e_p(-x^2)|.$$

At $p=2^{3217}-1$ and $\epsilon=2^{-1600}$, there is a cyclically four-term-progression-free set with the following simultaneous properties.

- The host satisfies (T5), and $\epsilon/(2\log |\Omega|)\le a\le4/5$.
- The prescribed tent radius $H=\lfloor a^2p/(48\log p)\rfloor$ exceeds $2^{300}$. The original nonzero-step completion mean is exactly $m=0$.
- All nonconstant linear correlations satisfy $D_1\le a^{3/2}/100$. The specified quadratic satisfies $D_2\ge a/3$.

The construction below specifies the set by deterministic finite decisions. The accompanying verifier checks the numerical implications using integer and rational arithmetic. The set at the specified prime has not been enumerated. This instance satisfies the displayed finite hypotheses (T5) and the density and radius inequalities. The asymptotic quantifier $p\ge p_\epsilon$ in DIRECT-Q-GAIN has an unspecified threshold. [Full domain of the selection problem](DIRECT_INCREMENT_TRADEOFF_20261016.md) · [Definition of the completion mean](LOW_MEAN_MOMENT_CONE_20261023.md)

The same construction for all sufficiently large primes gives $a=(1+o(1))p^{-9/20}$, $m=0$, $D_1=o(a^{3/2})$, and $D_2\ge(1/2-o(1))a$. These densities fall below $\epsilon/(2\log p)$ for each fixed positive $\epsilon$ as $p\to\infty$.

## The algebraic construction

Put $b=p^{-9/20}$, $d=16$, $t=b^{3/2}p^{-1/256}$ and $K=\lfloor pb^2/12\rfloor$. Take independent indicator variables $X_x$ with success probabilities $b_x=b(1+\operatorname{Re}e_p(x^2))$. For the primes considered here $0<b_x<1$. We use these probabilities to specify a deterministic choice of bits below.

Count each of the following occupied patterns in $X$, with multiplicities, and let $Z$ be their total count.

1. For each $x$ and $h\ne0$, all four points $x,x+h,x+2h,x+3h$.
2. For each $x$, $1\le |h|\le K$ in centered residue lifts, and each of the four omitted slots, all three other points of that progression.

Since $p>3$ and $2K<p$, all vertices in each counted pattern are distinct. Therefore

$$\mathbb E Z\le 16p^2b^4+64pKb^3\le(16+16b/3)p^2b^4<22p^2b^4.$$

To bound the Fourier fluctuations, take the real and imaginary parts $S$ of $\sum_x (X_x-b_x)\chi(x)$ for every $\chi=e_p(ux)$, including $u=0$, and for $\chi=e_p(-x^2)$. This gives at most $4p$ scalar tests. For each test, a summand $Y_x$ is centered, $|Y_x|\le1$, and $\mathbb E|Y_x|^2\le2b$. In expanding $S^{2d}$, any term with a singleton index has expectation zero. A term with $k$ distinct indices, all appearing at least twice, has absolute expectation at most $(2b)^k$. Choosing those indices and then assigning the $2d$ positions gives

$$\mathbb E S^{2d}\le \sum_{k=1}^d {p\choose k}k^{2d}(2b)^k
\le d^{2d+1}(2pb)^d,$$

where $2pb\ge1$. Consider the nonnegative polynomial evaluated on the bit vector

$$\Phi=\frac{Z}{100p^2b^4}+\sum_S\left(\frac{2S}{pt}\right)^{32}.$$

The expectation of the spectral part is at most $4p(2/(pt))^{32}16^{33}(2pb)^{16}=2^{182}p^{-19/40}$. At the specified prime this is below $1/4$, and it tends to zero along the prime sequence. Thus $\mathbb E\Phi<1$ in both regimes.

Process the coordinates $x=0,1,\ldots,p-1$. At each step choose whichever bit gives the smaller conditional expectation of $\Phi$, choosing zero in a tie. Its conditional expectation cannot increase because the preceding value is the weighted average of both options. These comparisons require only real algebraic arithmetic. For example, expand $\Phi$ as a polynomial, use $X_x^k=X_x$ for every positive integer $k$, and in each monomial replace the remaining unrevealed bits by their probabilities. This algorithm specifies a bit string with $\Phi<1$. Its occupied set has $Z<100p^2b^4$, and every tested complex fluctuation has magnitude below $pt$ because both components have magnitude below $pt/2$.

In each occupied pattern choose the point with least representative in $[0,p-1]$. Delete the union of these chosen points to form $A$. Removing points creates no new patterns. At most $Z$ points are removed, so the deleted mass is at most $100pb^4<t$ whenever $100p^{-31/256}<1$. Together with the sampling error this gives

$$\left|\mathbb E_x(1_A-b_x)\chi(x)\right|<2t$$

for all the tested characters, including the constant and the specified quadratic.

## The density and the spectra

For prime $p>2$, every nonconstant-leading quadratic exponential $e_p(vx^2+ux)$ with $v\ne0$ has normalized sum of magnitude $p^{-1/2}$. To see this, square the unnormalized sum and write one variable as the other plus $h$. The inner linear character has zero sum for every $h\ne0$ and contributes $p$ at $h=0$.

The expectation of $b_x$ differs from $b$ by at most $b/\sqrt p<t$. For each nonconstant linear character the constant part of $b_x$ has zero correlation and its cosine part has magnitude at most $b/\sqrt p$. Since such a character also pairs to zero with $a$, this proves

$$|a-b|<3t,\qquad D_1<3t.$$

Writing $z=e_p(x^2)$, the exact identity $\mathbb E(b_x-a)\bar z=(b-a)\mathbb E\bar z+(b/2)(1+\mathbb E\bar z^2)$ gives

$$D_2\ge b/2-(b/2+|a-b|)/\sqrt p-2t\ge b/2-6t.$$

At the specified prime $t<b^{3/2}/1024$, hence $a\in[(1-3/1024)b,(1+3/1024)b]$. Since $3/1024<1/(100\sqrt8)$ and $a>b/2$, one gets $D_1<a^{3/2}/100$. Also $1/2-6/1024>(1+3/1024)/3$, giving $D_2>a/3$. For the sequence of increasing primes, $t/b^{3/2}\to0$ gives the stronger little-o claim above.

For the rank-one presentation the original tent weight is positive exactly at $|h|\le H$. Because $a<2b$ and $\log p>1$, one has $H\le K$. For each such nonzero $h$, each placement of three occupied vertices was deleted. Thus every off-diagonal summand of each completion field $q_j$ vanishes, yielding $q_j\equiv0$ and $m=0$. The full four-term exclusions hold at every nonzero difference, including those outside the tent.

## Arithmetic at the designated prime

The verifier first confirms that 3217 is prime by trial division. Starting from $s_0=4$, compute $s_{j+1}=s_j^2-2\bmod p$. The verifier finds $s_{3215}=0$ exactly. For completeness, if a prime $\ell\mid p$, then $\ell\ne2,3$. Taking $u=2+\sqrt3$ in $\mathbb F_{\ell^2}$ gives $u^{-1}=2-\sqrt3$ and $s_j=u^{2^j}+u^{-2^j}\bmod\ell$. The zero residue implies $u^{2^{3216}}=-1$, so its order is exactly $2^{3217}$. Frobenius fixes $u$ or sends it to $u^{-1}$. Its order divides $\ell-1$ or $\ell+1$, hence $\ell\ge2^{3217}-1=p$. This proves primality from the computed residue.

The elementary bounds $2/3<\log2<7/10$ follow from the series $\log2=2\sum_{j\ge0}(1/3)^{2j+1}/(2j+1)$ by bounding the terms after the first by a geometric series. Thus $3216(2/3)<\log p<3217(7/10)$. The following inequalities suffice.

| Requirement | Finite bound |
|---|---|
| Host budget | $\log(48\log p)<17\log2<12<\log p/100$ |
| Density floor | $p^9<2^{1448\cdot20}$ implies $a>b/2>2^{-1449}>\epsilon/(2\log p)$ |
| Radius | $p^{1/10}/(192\log p)>2^{300}+1$ and $a>b/2$ give $H>2^{300}$ |
| Spectral potential | $p^{19}>2^{184\cdot40}$ implies $2^{182}p^{-19/40}<1/4$ |
| Deletion and tolerance | $p^{31}>100^{256}$ and $p>2^{2560}$ give $100pb^4<t<b^{3/2}/1024$ |

For all sufficiently large primes, the rank-one T5 budget and the lower radius condition follow from $\log(48\log p)=o(\log p)$ and $p^{1/10}/\log p\to\infty$. For the particular $\epsilon=2^{-1600}$, one can delimit the density floor more closely. Throughout $p\ge 2^{3216}$ the above construction gives $(1-3/1024)b<a<(1+3/1024)b$. Since $(\log p)p^{-9/20}$ decreases there, every prime in $[2^{3216},2^{3582}]$ satisfies $2a\log p>\epsilon$, whereas every prime $p\ge2^{3583}$ satisfies $2a\log p<\epsilon$. The lower endpoint of the upper-exclusion range comes from the rational comparison

$$[2(1+3/1024)3583(7/10)]^{20}<2^{9\cdot3583-20\cdot1600}.$$

The inclusion up to $2^{3582}$ uses the reverse strict inequality with $1-3/1024$, $3582$, and $2/3$ on the lower side. These bounds leave a transition interval between the demonstrated ranges. For any fixed $\epsilon>0$ the family eventually fails the floor because $2a\log p\to0$.

## A proper mixed host with a selected quadratic and small linear bias

Now take $p=2^{4253}-1$, $\epsilon=2^{-2000}$, $I=[0,\lfloor3p/4\rfloor)$, $J=[0,\lfloor15p/16\rfloor)$ in least residue lifts, and

$$\Omega=\{x:x\in I,\ x^2\bmod p\in J\},\qquad w=|\Omega|/p.$$

This host has $0.70<w<0.71$ and cannot be represented as an intersection of 170 or fewer linear residue intervals. It has a rank-two mixed presentation satisfying (T5). On it there is a cyclically four-term-progression-free set $A$ with $\epsilon/(2\log|\Omega|)\le a=|A|/|\Omega|\le4/5$ and, in the **relative host normalization**,

$$m=0,\qquad H=\left\lfloor\frac{a^2wp}{96\log p}\right\rfloor>2^{400},\qquad
\max_{s\ne0}|\mathbb E_\Omega(1_A-a)e_p(sx)|<a^{3/2}/100,\qquad
|\mathbb E_\Omega(1_A-a)e_p(-x^2)|>2a/5. \tag{1}$$

**The host distribution.** Write $i=|I|/p$, $j=|J|/p$, $g(y)=\operatorname{Re}e_p(y)$, $L=2+\log p<3000$, and $E=L^2/\sqrt p<10^{-6}$. The normalized Fourier coefficients of any circular interval have absolute sum at most $L$, by the geometric-series bound and the harmonic sum. The Fourier absolute sums of $g$ and $g^2$ are one. If $h$ on the residue field has mean zero, expanding both $I$ and $h$ gives, for every $s$,

$$|\mathbb E_p 1_I(x)h(x^2)e_p(sx)|\le L\|\widehat h\|_1/\sqrt p.$$

Indeed every term has nonzero quadratic coefficient and its magnitude is bounded by the quadratic Gauss estimate. Taking $h=1_J-j$ gives $|w-ij|\le E$, hence $0.70<w<0.71$. In particular the linear and quadratic cuts both matter: $i>0.74$ and the quadratic cut alone has mass $j+O(L/\sqrt p)>0.93$.

Put $\bar g_J=\mathbb E_{y\in J}g(y)$. The function $h=1_J(g-\bar g_J)$ has zero mean and $\|\widehat h\|_1\le2L$. The identical statement holds for $g^2$ centered at its own $J$-average. Consequently each of the first two moments on $\Omega$ differs from the corresponding $J$-average by at most $2E/w$. In addition, at every frequency $s$,

$$|\mathbb E_\Omega (g(x^2)-\mathbb E_\Omega g(x^2))e_p(sx)|\le 4E/w.$$

This extra centering is essential because a linear character can have nonzero mean on $I$. The deleted part $J^c$ has mass $1-j$. Since the unrestricted first two moments are $0,1/2$, one has $|\bar g_J|\le (1-j)/j$ and $\mathbb E_J g^2\ge(j-1/2)/j$. The host variance therefore satisfies

$$\operatorname{Var}_\Omega(g(x^2))\ge (j-1/2)/j-((1-j)/j)^2-6E/w>0.45.$$

Every residue in $J^c$ has $g(y)\ge1/2$ since its circular distance to zero is at most $1/16+1/p$. Thus $\bar g_J\le-(1-j)/(2j)\le-1/30$, and $|\mathbb E_p1_\Omega g(x^2)|>1/50$. In contrast, the indicator of an intersection of $d$ linear intervals has Fourier absolute sum at most $L^d$ by convolution. Its pairing with $g(x^2)$ has magnitude at most $L^d/\sqrt p$, which for $d\le170$ is less than $2^{-86}$. This proves the asserted restriction on purely linear presentations.

**Sampling and the original completion mean.** Use $b=p^{-9/20}$, $t=b^{3/2}p^{-1/256}$, the same deletion cap $K=\lfloor pb^2/12\rfloor$, and set the success probabilities to $b(1+g(x^2))$ on $\Omega$ and to zero elsewhere. The earlier degree-32 potential and the rules for deterministic conditioning and deletion apply verbatim, skipping deterministic outside coordinates. The bad-pattern expectations and all centered moment upper bounds still hold because each individual success probability is at most $2b$. Normalize the resulting estimates by the host size. If $b_x=b(1+g(x^2))$ on $\Omega$, then for each tested phase $\chi$, including the constant,

$$|\mathbb E_\Omega(1_A-b_x)\chi|<2t/w.$$

Now $|\mathbb E_\Omega g(x^2)|\le (1-j)/j+2E/w<0.068$, so $0.92b<a<1.08b$. Subtracting $a$ from the output instead of the mean of $b_x$ changes each centered pairing by at most another $2t/w$. In particular the linear coefficients satisfy $D_1\le4bE/w+4t/w<7t<a^{3/2}/100$. For the designated quadratic the real part of the centered pairing of $b_x$ with $e_p(-x^2)$ is $b\operatorname{Var}_\Omega(g(x^2))$. Hence $D_2\ge0.45b-4t/w>2a/5$. The integer comparisons used here include $p>2^{4096}$, giving $t<b^{3/2}/65536$, and $(4\cdot3000^2/0.70)^4<p$, giving $4bE/w<t$ since $11/40-1/256>1/4$.

The linear factor of the original mixed tent forces $|h|\le H\le K$ whenever the tent is nonzero. The deletion rule removes every three-occupied placement at these nonzero steps throughout the field, so every $q_j$ vanishes also on the mixed host. Four-term exclusion holds for all steps independently of the weight. For the domain checks one has $b>2^{-1914}$, $2\log|\Omega|>1$, and $w p^{1/10}/(384\log p)>2^{400}+1$. The T5 left side is $2\log(96\log p/w)<38\log 2<\log p/100$. Trial division for 4253 and the same primality recurrence for $p$ return the required exact results, with terminal residue zero after 4,251 steps.

The construction also supplies mixed examples as $p$ tends to infinity through sufficiently large primes. In this extension $a\asymp p^{-9/20}$, $D_1=o(a^{3/2})$, $D_2>2a/5$, and $m=0$. The density therefore eventually falls below the logarithmic floor for every fixed positive $\epsilon$. The set in (1) is specified by the deterministic decisions above and has not been enumerated.

## Reproduction

Run `python3 verification/scripts/verify_phase_witness_20261211.py`. It checks both Mersenne primality recurrences, the large-prime inequalities, the mixed-host covariance margins and the exclusion of low-rank linear presentations. It also reconstructs all 98 tested frequencies for the centered mixed cutoff at primes 31 and 67, using a tolerance of $10^{-10}$. It verifies four conditional-expectation decisions with exact rational arithmetic. An explicitly listed 25-point example modulo 257 tests the deletion rule for all cyclic four-term progressions and for triples up to a separately imposed cap of two. The 19-point result has quadratic correlation approximately $0.043753$ and maximal nonconstant linear correlation approximately $0.036808$. Those two illustrative values use floating point. The large-prime guarantees above follow from the proof and its exact bounds. [Verifier](../../verification/scripts/verify_phase_witness_20261211.py)
