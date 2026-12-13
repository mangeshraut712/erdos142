# Moment matrices, changes of law and the overlap threshold

This review covers six working papers dated 13 December 2026. Equation numbers are local to each paper. The principal corrections affect the width assumptions in the two-cost application, the mass hypothesis in the prescribed-moment application and the local-law range after rounding a cardinality. The interval growth exponents in the statements are unchanged. The review tests arguments within these papers and their stated local dependencies. It gives neither a formal proof of the papers nor an external assessment of priority.

## Positive moments at every fixed order

[Source](../../output/erdos142_dec13/positivity.tex) · [Matrix checks](../../output/erdos142_dec13/check_positivity.py) · [Size checks](../../output/erdos142_dec13/check_slice.py)

**Sections 2–5, equations (1)–(4).** The stationary operation inequality is valid for a matrix-dependent choice because a single nonnegative summand is bounded by the sum over the fixed list of operations. Extracting the squarefree product of the first $s$ coefficient variables counts every ordering once, even for equal columns. Row selection preserves the fibers over the rationals for integer sites and over the prime field for vector sites. This argument uses a field and does not extend by the same rank calculation to arbitrary composite moduli.

For a forbidden cross-equation the first label recovers the singleton by injectivity of multiplication by $1$ or $2$, up to sign. The proof now explicitly conjugates when it switches sides of a complex quadratic form. The singleton is outside the common subset $D$. Enlarging $D$ by that singleton produces a factor $p$ and counts each enlarged set at most $d$ times. Cauchy–Schwarz therefore gives $\sqrt{dp}$, leaving relative error at most $R^{31d}\sqrt p\le R^{-4d}$. The strict lower bound on free coefficients follows by choosing an inclusion-maximal nonzero coefficient.

**Sections 7–10, equations (6)–(8).** The limsup argument bounds positive discrepancies on each short progression. The total zero discrepancy controls the negative part after accounting for at most $qh$ leftover sites. For record lengths, concavity gives the simultaneous forward estimate. In the packed product, each additional record pays at most $3L(N_i)/4$ in the forward estimate against a saving of at least $7L(N_i)/8$. In the affinity proof each hole spoils at most one start of fixed parity and at most one choice for each prescribed midpoint. In the gap induction the missing interior contributes at least $\lfloor a/2\rfloor$ holes of the opposite parity. These counts justify the strict threshold $M>6b+6$. The single family in Section 10 has fixed order and a growing allowance. The near-exact families in Section 9 vary with the chosen length.

**Sections 11–13, equations (9)–(12).** The removal argument uses the row bound separately for each common subset, costing at most $R^{32D}$, absorbed by $pN\ge R^{50D}$. In the Newton expansion the tested polynomial has degree at most $d+\lfloor d/2\rfloor\le D-1$, including the odd powers that need (9). The earlier $6m/N$ extension bound proved the stated $N/(16m)$ range but did not by itself recover the $1/(8p)$ guarantee from Section 9 after rounding. The revised union bound loses at most $6D^3/N<1/4$. Dividing $3/N$ by the remaining success probability gives $4/N$, so the inclusion-exclusion tail at $N/(8m)$ is at most $e^{1/2}-1<1$. Since $m/N\le(1+\delta)\beta_N$, this covers the original range.

## Exponential lower bound

[Source](../../output/erdos142_dec13/masks.tex) · [Tree and constant checks](../../output/erdos142_dec13/check_masks.py)

**Sections 2–7, equations (2)–(12).** The two ordered equations have injective projections even on odd composite groups. Distinct entries rule out the resonances at frequencies $1,2$ and their negatives. Higher resonances remain possible. The two marked Fourier tails bound their cost by $1/3$, and the sum over positive frequencies on unmarked entries costs at most $1/6$. The inverse series thus has cost at most two. Summing over assignments at the root produces the correction factor itself, so the tree count needs no additional $k!$. Integrating the leaf phases **before** applying the Dirichlet kernels restricts the degree at vertex $v$ to $rQ_r$. This ordering is essential.

The field recursion contracts uniformly by at most $1/8$. The interpolation loss uses $8\cdot600^6<10^{18}$ per level of degree. In Section 10 the product $4\cdot32\cdot200\cdot3\cdot10^{11}<10^{16}$ controls the sum of tree coefficients with test norms. Bessel's inequality followed by the mixture bound and composition of the two operations fits $C_0=10^{110}$.

**Sections 8–11, equations (13)–(15).** The revised erasure argument explicitly retains pairwise disjointness of $D,J,K$. This is needed to replace $p^{-|D|}$ by $p^{|K|}p^{-|D\cup K|}$. With $p=10^{-120d}$ each nonempty summation index costs at most $10^{-5d}$ after taking the geometric mean. For exact size the new order $D=2d+2\le3d$ gives $pN\ge10^{350d}$ under the stated stronger explicit size hypothesis. The common constant $710\log 10$ is sufficient.

The text now identifies the first degree where the chosen extension fails. For free $|S|=2d$ and $m>2d$, setting higher moments to zero gives $\mathcal L((T-m)X_S)=(2d-m)\mathcal L(X_S)\ne0$. The cardinality equation holds through the tested degree on the generator. The closure argument uses the record and affinity results in the preceding paper. Only the final numerical comparison of levels invokes [Convolution bounds, Section 8](../../output/erdos142_dec13/concentration.tex).

## Converse for positive moments

[Source](../../output/erdos142_dec13/positive_upper.tex) · [Fourier checks](../../output/erdos142_dec13/check_positive_upper.py)

**Sections 1–2, equations (1)–(2).** Conditioning by a linear polynomial consumes one order. Null conditions obey the same unnormalized estimates by positivity of the squares with $X_x$ and $1-X_x$. The revised proof handles order one separately before using cubic moments. In the ternary group the off-zero sum is at least $0.9\alpha^3$ in absolute value, while polarization and the polynomial Parseval identity bound the sum of absolute values by $0.1\alpha^3$ under the failed-increment hypothesis.

**Sections 3–5, equations (3)–(6).** The width average reaches $(1-\lambda)v/2$, below the original comparison at $v/2$. The revised proof packs the entire interval of widths using five cells per coordinate, as in [the convolution review](REVIEW_GRIDS.md). The regression exhibits a jump below $v/2$ in an odd cyclic group. For the interval comparison, each smoothed phase uses its own extra frequency, with repeated entries counted separately. The crucial common expression after polarization is $U-A+4\epsilon$ at the same center for every frequency. Parseval can therefore be applied before taking expectations. The boundary error in the main term is at most $\epsilon$, because every pair moment lies in $[0,1]$. Only $x=h$ contributes a diagonal. The resulting lower bound $0.89\alpha^3$ exceeds $16c\alpha^2 U+8\epsilon U$. There are $O(a_0^{-1})$ steps, each adding at most one frequency and costing $O(\log(2/a_0))$ in each inherited log width. The resulting size loss is $O(a_0^{-2}\log(2/a_0))$ in the logarithm. The exponential lower bound and reciprocal-order upper bound still leave a substantial gap as the order grows.

## Increasing a prescribed moment

[Source](../../output/erdos142_dec13/advancement.tex) · [Sampler and minimax checks](../../output/erdos142_dec13/check_advancement.py)

**Sections 1–5, equations (1)–(9).** The convex hull in the minimax argument is taken after squaring. Sampling with the square of the mean weight cancels both denominators of the reweighted pair. The centered kernel can be negative, but every integer moment is an integral of a square. The outer exponent must be odd to compare signed entries. The earlier numerical justification used only $v\le1$, insufficient after replacing $\log4$ by $4/3$. The corrected gap is $v(1-4v)/960>0$ for the actual $v\le1/64$. Each increase costs at most $10^5 RTL^2$ and gains at least $1/(2048RT)$, consistent with (9).

**Section 6, equation (10).** The application now requires $|\Omega|\le2|B|$, so the normalization gives the model's total mass bound. The changed-side edge uses $z=y-h$ and diagonal $x=h-z$. Both applications to [Convolution bounds, Theorem 1](../../output/erdos142_dec13/concentration.tex) now use a common tolerance and include the cost of reflecting and changing the reference law. The gain concerns the normalized input. Without excluding concentration, the nested moment increases do not iterate as density increases.

## Selecting shifts with two costs

[Source](../../output/erdos142_dec13/twocost.tex) · [Price checks](../../output/erdos142_dec13/check_twocost.py)

**Sections 2–3, equations (4)–(7).** The label density saves $a/H$ in the first price only. The independent conditional pair estimate uses moment order proportional to $xJ/(Hu)$, yielding a tail exponent proportional to $x^2J/(H^2u)$. The posterior recurrence charges $O((H^2/J)u\log L)$ in entropy. The equal likelihood of consistent shifts follows from uniform sampling on the labelled set. Contraction removes the earlier smoothing, so the argument pays the rank for the final neighborhood only. The relation multiplier uses $s=2$, $\Lambda=J$, so $\lfloor\sqrt p\rfloor\le(8J/\delta)^{1/120}$ independently of the rank cap. The frequency and sampling steps rely on [Convolution bounds, Sections 2–3](../../output/erdos142_dec13/concentration.tex).

**Sections 4–5, equations (8)–(14).** Replacing the rank cap everywhere by $1000R_*$ would require $w\le\lambda_i v/8$, which can fail for $w_o=\lambda v/8$ and $w$ just below $w_o$. The revised proof keeps the original outer shell and uses the smaller parameter only inside it. The translated support needs at most $(1+\lambda_i)w+2\lambda_i w/8\le2w\le\lambda v$. The output is regular at the inner parameter. The union bound for the collision price now records its exponentially decaying failure probability.

The weaker center estimate $d\ge0.999a$ alone would lose more than the smallest claimed log gain $10^{-3}/4$. The full shortfall estimate in [Convolution bounds, Section 7](../../output/erdos142_dec13/concentration.tex) gives $d/a\ge1-10^{-6}$, which suffices. The zero-denominator case is handled multiplicatively. A starting moment by itself supports the unweighted application with $R=0$. Comparing prescribed prior laws still requires the additional assumptions of Theorem 2.

## Limit of the overlap criterion

[Source](../../output/erdos142_dec13/edge_limit.tex) · [Digit and Fourier checks](../../output/erdos142_dec13/check_edge_limit.py)

**Sections 2–4, equations (1)–(5).** The Fourier estimate applies to restricted subprobabilities without dividing by their mass. Interpolation costs at most $\exp((-2B+(s-2)L)/s)\le e^{-20L}$ for $B=20sL$. The group orders are coprime. The possible carries at a simultaneous zero digit are exactly among $-1,0,1$. Label zero is allowed and has probability $1/R$, so the edge hypothesis is a small-overlap estimate. Conditional on lower prefixes, the two required digits are permutations because the base is odd. The chain rule and Pinsker give mean total variation at most $\sqrt{2H/n}<1/20$.

The revised statement gives the scope of the example. Using $u\le10030H/L$ and $H\le L^3$ gives the explicit constant $10^{-11}$. At $H=L^{17/10}$ this contradicts a proposed relaxation to $L^{-b}$ for each fixed $b>7/5$. The endpoint and the intervening range remain unresolved. The example respects the actual [short-grid obstruction, Section 2](../../output/erdos142_dec13/powers.tex), which requires a much larger overlap. The example contains progressions, and its edge estimate concerns a prescribed subgroup of centers.

## Verification

All seven linked check scripts produced the saved outputs. All six TeX files compiled with Tectonic. I inspected the rendered pages and checked for unresolved references. The new [exact regression](../../output/erdos142_dec13/check_review_moments.py) can also be run independently from the repository root.

~~~sh
python -B output/erdos142_dec13/check_review_moments.py
~~~

The regression checks 93 size identities and all 70 first excluded cases on a binary cube in $\mathbb F_3^3$, 29,584 weighted erasure pairs in $\mathbb F_3^2$, 18 one-frequency examples at the outer width boundary and the rational margins in the signed-moment and overlap estimates. These finite cases test the algebra and its scope. They do not establish existence or convergence for arbitrary orders.
