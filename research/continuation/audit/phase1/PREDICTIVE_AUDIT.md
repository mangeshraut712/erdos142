# Independent audit of the two prediction experiments

14 December 2026, private review. Line numbers refer to the saved source
[predictive_1139.tex](predictive_1139.tex), SHA-256
`1c896990d1ff10e2f1e5586cb01c55781cdc10832822449b7b55d2a41c3609e4`.

## Outcome

I found no remaining invalid inference in this version, including the changes to
\(H\), the likelihood bins, the lattice argument and the new arithmetic input.
The full result here is a written theorem. Six scalar or finite deductions
were checked with Lean, as detailed below. The Gaussian and measure-theoretic
steps are written mathematics.

Two issues in the earlier source
`e0dbe8e31a894709e6051f00b137cb3917d35d662a8ceaa159d2427ac00307fb`
have been fixed. First, the assertion
\(e^{\delta+2u/H}-1\le4u/H\) is false for unrestricted \(H\ge w^2\).
For \(u=1,H=w^6\) the left side exceeds \(w^{-4}\).
Line 185 now has \(2\delta+4u/H\).
Second, the full-measure sets of the comparisons must work simultaneously
for every trial law. Lines 151–152 now specify this. I read the hypothesis
on each conditional comparison pair at line 143 in the same sense, with
all test functions allowed at a given history. Both Gaussian constructions
do satisfy the uniform reading.

A minor cross-reference at line 605 could point to the posterior construction
in lines 81–85. The proof of the log-mean equation contains its one-sample
special case.

## Dependence on the scaling and entropy estimates

* **Lines 23–85.** On bounded measurable functions modulo constants,
  fixing mean zero makes the oscillation norm equivalent to the supremum
  norm. For each direction the derivative integrates against the negative
  of a probability. The overlap of all those probabilities dominates
  \(e^{-4mu}e^a\nu/\nu(e^a)\). The oscillation contraction follows by
  integrating on a line segment. The fixed class implies
  \(e^{a(o)}\int K(o,o')e^{a(o')}\,d\nu(o')\) is constant.
  Normalization gives the prescribed marginal and
  \(d\xi/d\nu=c/(K\xi)\in[e^{-4mu},e^{4mu}]\).
  Starting the normalized iteration at zero supplies measurable versions
  at every history. Countable groups and Euclidean space furnish the
  required regular conditional distributions. Biasing the experiment by
  \(\xi(h)^2/c\) cancels both posterior normalizers in a pair of draws.
  This proves the exact first marginal, as well as the pair law.
* **Lines 87–109.** In the comparison inequality the exponent \(4rmu\)
  covers both \(h^r\le e^{rmu}\) and
  \(\xi(h)^{-2r/(1+r)}\le e^{2rmu/(1+r)}\).
  Writing \(D_\nu=D(\nu\mid\lambda)\), the actual lower estimate is
  \[
  J\ \ge\ m\int\log Z\,(d\pi-dR) + I(R)
       -\frac{2r}{1+r}D_\nu
       +\frac{2r}{1+r} D(\nu\mid\xi) - 4rmu-\kappa .
  \]
  To see the sign, the test contributes
  \(2(D_\nu-D(\nu\mid\xi))/(1+r)\) before subtracting
  \(2D_\nu\), and
  \(I(R)=m\int\log Z\,dR-2D(\nu\mid\xi)-\log c\).
  All logarithms against \(\nu\) are integrable by finite entropy and
  the bounded ratio with \(\xi\). The stated \(-12rmu\) is conservative.
  Taking only \((d\nu/d\lambda)^{1/(1+r)}\) gives the direct bound.
* **Lines 168–191.** If \(P_{x,t}\) denotes the one-point tilt of \(P\),
  the second moment at fixed \(t\) is exactly
  \[
  {\mathbb E}_{x\sim X} Q_P(x+t)^2 B(P_{x,t};X'+t)
  \]
  with a fresh copy \(X'\). The density cost increases by at most \(2u\).
  Also \(V\ge e^{-4u}\). For \(v\ge1/2\) one can use
  \(-\log v\le v^{-1}-1=1-v+(v-1)^2/v\).
  For smaller \(v\), the floor gives \(-\log v\le4u\).
  In the corrected line 191,
  \(40u\delta+80u^2/H\le(40w^{-3}+80\eta)\eta<\eta\).
  This checks the claimed \(H\ge w^2\) even for arbitrarily large \(H\).

## The two chains of observations

* **Lines 193–210.** Subtracting the common shift is invertible when the
  shift is retained. Write \(C_i\) for the divergence of the two observed
  history laws. The full divergence is \(iD=C_i+K_i\).
  Thus \(e_i=D-C_{i+1}+C_i\) and
  \(J_i=C_{i+2}-2C_{i+1}+C_i=e_i-e_{i+1}\).
  Nonnegativity and finiteness of each conditional term after averaging
  follow from \(0\le C_i\le iD\). No assumption that the \(e_i\) are
  nonnegative is used.
* **Lines 212–242.** On a nonempty bin,
  \(d(A_j\mid\lambda)\le j+1+6mu+\log(1/p_j)\).
  On a pair of bins the mean of \(Z\) is the inner product of the two
  physical averages. Jensen on that pair and Cauchy–Schwarz give the
  weighted sum of the logarithms of their squared norms. The positive
  floor handles logarithms before summation. Binning the likelihood
  under \(A\) preserves its averaged mean under \(\nu\).
  Under \(\nu\), the negative part of its log has integral at most \(1/e\).
  Hence \(\mathbb E|j|\le(i+1)D+1+2/e\).
  Since \(i+1\le2n\le w^2\le H\), \(u\le\sqrt H\) and
  \(D\le5Hu\), this is below \(H^4\).
  The reference mass proportional to \(\exp(-|j|/H^4)\) has normalizer
  at most \(1+2H^4\). Nonnegative divergence gives mean entropy at most
  \(1+\log(1+2H^4)\le6\log H\). The new fourth power works.
* **Lines 244–279.** Monotonicity of \(\log w/w\) above \(10^{10}\)
  gives \(4n\le w^2\), including the ceiling. Thus
  \(2w^{-6}(i+1)D+w^{-8}\le5Hu w^{-4}+w^{-8}\le10Hu w^{-4}\).
  The function \((1+6\log H)/H\) is decreasing here. Substituting
  \(H=w^2\) verifies the displayed bound \(3\eta\).
  Put \(x=e_i/(\eta H)\), \(y=mw/H\). Above \(x=16\) the floor permits
  \(x/48\le y\le x/24\). In units \(Hu/w^2\), the lower bound is
  \(yx-4y-6y^2-10/w^2\ge x^2/96-10/w^2\ge x^2/200\).
  Below \(16\eta H\) the crude possible upward step costs less than
  \(4\eta H\). The barrier at \(20\eta H\) follows. Until it is reached,
  reciprocals grow by \(1/(200Hu)\) whenever the successor is positive,
  giving \(e_i\le200Hu/(i+40)\) in that range.
  Summing the resulting weaker global bound gives
  \(K_j\le20\eta H(2n+1)+210Hu(1+\log(2n+1))\le5\cdot10^6Hu\log w\).
  The weighted sum telescopes to
  \(n e_n+K_{n+1}-K_{2n+1}\) with exactly those indices.
  Its weights total \(n(n+1)/2\), so some term is at most
  \(.002 Hu/(w^2\log w)\), stronger than needed.
* **Lines 281–325.** With \(m=\lfloor H/w\rfloor\), dividing the selected
  bound by \(m\) costs at most \(2\eta\). The extra correction is at most
  \(20u/w^3+12u/w^6\le\eta\). Jensen gives the lower bound on the mean
  of \(B(A;X)\). The lifted density at \(t+y\) lies in
  \([e^{-6mu},e^{6mu}]\). Conditional normalization on a fiber hence
  costs at most \(12mu\). Averaging the product
  \(\sigma(dt)P_t(dy)\) first over \(A\) restores the old posterior
  times \(P\). Averaging over actual histories restores the original
  prior times \(P\). This justifies the physical comparison even if
  individual posteriors are singular relative to the initial shift law.
  The same averaging splits the mean divergence to \(\tau_i^0\) into
  \(K_i\) and the mean cost from \(\tau_i\).
  In the squared difference, the cross term integrates to \(b\).
  The resulting error is at most \(14\eta b\), using
  \(e^x\le 1/(1-x)\) for \(0\le x<1\) and \(x=\delta+12\eta\).
  The triangle inequality on the joint space gives the stated mean
  lower bound. The two Markov failure probabilities are at most
  \(0.06\) and \(0.10\), so one choice works. The variance is bounded
  by \(b(e^\delta-1+100\sqrt\eta)\le101\sqrt\eta b\).

## Continuous and lattice shifts

* **Lines 329–396.** Differentiating \(U_t^p\) yields the displayed heat
  equation, and the cross-covariance term in the derivative of \(A\)
  is \(r\mathbb E\langle\nabla U_t(x),\nabla U_t(y)\rangle\), with
  the positive sign needed for the negative squared difference.
  The endpoint \(r=1\) also follows from Cauchy–Schwarz. Smooth positive
  approximants converging almost everywhere under the marginal converge
  in both coordinates almost everywhere under the pair law, sufficient
  for Fatou. The optimization range stays inside the asserted bounds as
  \(j_{\max} w^{-6}\le10u/w^2+w^{-6}<1/2\). Its total possible increase is
  \(4u\), giving an adjacent increase at most \(.4\delta\).
  Approximation within \(\delta/2\) gives \(d_0\le5Hu\).
  Completing the square in the common shift yields the stated conditional
  Gaussian. Moving the predictive center into the physical center is
  valid in Euclidean space where every translation is allowed.
* **Lines 408–456.** The Voronoi cell is centrally symmetric up to null
  boundaries. Jensen in the linear part of the exponent gives the
  upper estimate for \(\Theta_s\). Unfolding the autocorrelation with
  probability Haar measure gives the normalized \(\Theta_s\) with no
  residual volume. Its oscillation about one is bounded by
  \(\Theta_s(0)-1\le R^2/s\), enough for the logarithmic bound.
  In the joint Gaussian square completion each estimate has log loss
  at most \(4R^2(1/t+j/s)\le40R^2 w^6\), below \(w^{-16}\).
  The same works for the stated widened range of \(s\).
* **Lines 458–485.** The lower bound on the eigenvalues is \(s\), so
  the log loss on a pair of cells is at most \(R^2/s\) in addition
  to the pointwise error. The marginal density comparison after the
  \(q\)-th root costs at most
  \(\epsilon+(\epsilon+2R^2/v)/q+qR^2/(2v)\le3\epsilon\).
  For \(p=1+t/v\) and \(r=w^{-6}\) the required Hölder exponent
  \((1+r)/(1+r-p)\) is positive and below \(4w^6\). This proves the
  claimed \(8\epsilon\) combined loss.
* **Lines 487–525.** Free reference centers are essential because
  nonlattice translations need not preserve the group.
  The posterior follows by completing the square exactly, and the
  two comparison errors consume at most
  \(2w^{-16}+2w^{-16}/H<\delta/2\).
  The final \(b\)-conversion fits both unit margins in the constants.

## Arithmetic application

* **Lines 534–580.** Adding an independent summand shifts its uniform
  multiplicity by one. Each endpoint probability is at most \(U\)
  by conditioning all but one elementary sample. The expected sum of
  the three shortfalls from \(U\) is less than \(10^{-6}\alpha\).
  Some center therefore works for all three. A discarded label lies
  at least \(.001\) below its common upper bound and the mean shortfall
  is at most \(1.1\cdot10^{-6}\), leaving less than \(.002\) removed.
  The lost edge probability is at most \(.004U\), so the claimed
  lower bound before and after renormalization follows.
* **Lines 582–611.** At an edge the two sites sum to twice the stated
  midpoint and coincidence requires \(2X=-y-z\), with at most one solution.
  The floor error is bounded by two single-label means times \(e^{-u}\)
  plus \(e^{-2u}\). The negative correlation gives the \(j\)-norm
  lower bound \(.99(.99e^{-L})^{1/j}>.8\).
  All tensor products are integrable by boundedness. The selected
  self moments are nonnegative, including the odd ones.
  The odd outer exponent permits raising even a negative base.
  Use \(\binom qj\ge(q/j)^j\) and
  \(12.8(.998/1.1)^{17}>1\) for the final comparison.
  The experiment weighted by the squared mean product has posterior
  expected second moment \(\mathbb E Z_f^{q+1}/\mathbb E Z_f^q\), at
  least \((\mathbb E Z_f^q)^{1/q}\). Here \(q<160L+33<160u\),
  so the stated domination budget suffices.
* **Lines 613–646.** The initial price at \(H=w^2\) is at most
  \(450\eta^2\). The numerical margins follow from
  \((1-101\cdot10^{-5})1.09>1.08\) and
  \((1.03+2^{-20})^2<1.08\).
  After selecting the physical sample and label, the free translate
  gives the asserted probability. This result leaves the passage from
  a nonuniform variance to iteratable arithmetic restrictions open.

## Reproduction

Run these commands in the audit directory with the existing toolchain.

```sh
set -eu
umask 077
PYTHONDONTWRITEBYTECODE=1 python3 predictive_check.py | cmp - predictive_check.json
sh lean_check.sh PredictiveAudit.lean
shasum -a 256 -c checkpoint_1143.sha256
```

The finite checks use symbolic prime factorizations of rational likelihoods
for the chain identities on 4,011 histories, and directly compare both
sides of the two posterior mixture identities on 834 draws.
They also verify 1,296 rational square completions, 72 parameter combinations
and 12 elementary arithmetic estimates. Lean 4.34.1 reports only
`propext`, `Classical.choice` and `Quot.sound` for all six declarations,
including the finite log-mean bound under the variance input.
The audit does not rely on a prior result about an interval exponent.

