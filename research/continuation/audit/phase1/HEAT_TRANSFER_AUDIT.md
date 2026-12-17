# Adversarial review of the Gaussian heat transfer

14 December 2026. This uses [heat_1204.tex](heat_1204.tex), the 520-line source at SHA-256
`22025c56e2cb6396e33c891d580ce5c8a7be8f655efe647f9c6b5003b252027d`,
together with [gaussian_1200.tex](gaussian_1200.tex), SHA-256
`1c292103c3872f0a5b6cd007b7a464721bdd88ce7dc00767691d412d7ea26e3e`.
The small-scale part is reviewed in [GAUSSIAN_TRANSFER_AUDIT.md](GAUSSIAN_TRANSFER_AUDIT.md).

## Outcome and limits

I found no invalid inference in the local transfer theorem. The proof uses
the two prescribed experiments only, with no shared observation required.
The heat argument preserves the physical law in the outer variable while
returning an independent inner Gaussian on a lattice translate. This
review does not establish an interval bound. That requires a separate
iteration, including input costs, stopping conditions and the action of
the arithmetic projection.

## Lift of the shift and noisy rank test

* **Lines 11–44.** Conditional on the old point, the law of the added
  coordinates is the scalar Gaussian on a translated product mesh.
  The difference of the actual and reference log densities is the
  stated constant plus quadratic form and a negligible normalizer
  error. Its mean equals
  \(h(\theta/t_C-1-\log(\theta/t_C))/2\) up to a negligible error,
  hence \(O(h)\). The projected comparison differs uniformly by
  negligible factors for arbitrary centers. The reweighting to the
  exact prior keeps the conditional law of \(C\) given \(T\) and
  changes its own marginal. For a joint pair \(P,Q\) and
  \(P'=aP\), \(e^{-\epsilon}\le a\le e^\epsilon\), the inequality
  \[
     D(P'\mid Q)\le e^\epsilon D(P\mid Q)
                   +(e^\epsilon-e^{-\epsilon})/e+\epsilon
  \]
  follows by separating the negative log part. Dropping the
  divergence of the new observation marginal is therefore valid.
  Applying the old predictor to the two projected variables gives
  the same risk up to uniform negligible factors.
* **Lines 49–83.** At any residual scale \(S\), the observation model
  on the fiber reads
  \(B\mid T_E\sim N((I-S/\theta)T_E,S-S^2/\theta)\).
  The linear rescaling of a measurement with precision
  \(S^{-1}-\theta^{-1}I\) gives exactly that kernel. Conditional on
  \(t,B\), the actual lattice law has center \(B\) and covariance
  parameter \(S\). On \(W\), the conditional second moment about that
  center is \(sI\) to negligible relative error, regardless of the
  translate. Conditional Jensen bounds the explained matrix in
  operator order. The matrix has a bounded measurable representative
  because the original spaces are standard Borel.
* **Lines 85–153.** The adaptive choices depend on the joint law,
  not on any realized history. At a violated direction the unconditional
  mean residual is at most \(.251s\) by subtracting its explained
  component. The additional noisy variance satisfies
  \(\nu/s\le 2L^{-100}\). Combining old and new measurements in
  that direction gives exactly the new precision, with the remaining
  noise independent of the combined statistic and latent variables.
  This is valid even on the affine lattice because the measurement
  noise is ordinary Gaussian. For the reference law the new scalar
  parameter before adding this measurement is
  \((s^{-1}+t_C^{-1}-\theta^{-1})^{-1}\ge8s/9>.88s\).
  Integrating the added noise gives the factor
  \((1+\nu/s)^{-1/2}\). Completing the remaining square multiplies it
  by \((1+\sigma_e^2/(s+\nu))^{-1/2}\) times a factor at most one
  from the center difference and a negligible normalizer ratio.
  All parallel covariances are at least \(\epsilon_0 I/4\).
  Thus the scalar entropy test gives
  \(\frac12\log(1.88)-.13-o(1)>.1\).
  For each scale separately one must retain measurements also when a
  direction was added at another scale. The text does this, so the cost
  at any one scale is bounded by data processing from the same full
  conditional divergence. This is the reason for a single factor
  \(O(\ell)\) in the rank of the refined directions.
  The subspace \(V\) contains every projected auxiliary vector, so
  \(W\perp V\) inside \(E\) implies \(W\subset D\).

## Matrix concentration and conditional rounding

* **Lines 157–217.** For a fixed vector \(v_0\),
  Gaussian first-degree Bessel bounds the sum of squared derivative
  norms by
  \(\|D_0\|^2(1-\|D_0\|^2)^{-1}4|v_0|^2
     \le(16/3)\|D_0\|^2|v_0|^2\).
  The derivative identity follows by integration by parts in the
  two independent Gaussian inputs for \(0<\rho<1\). The resulting
  bounded expression extends the integral to both endpoints.
  At \(\rho=0\) independence gives zero after centering.
  At \(\rho=1\) the value is \(\mathbb E\operatorname{tr}F^{2k}\).
  For each of the \(2k-1\) derivative terms diagonalize \(F(Y)\)
  pointwise. At entries \(a,b\) one uses
  \[
    |R_{j,ab}S_{j,ba}|\,|\lambda_a|^i|\lambda_b|^{N-i}
    \le \frac{R_{j,ab}^2+S_{j,ba}^2}{2}
       \left(\frac iN|\lambda_a|^N+
                   \frac{N-i}{N}|\lambda_b|^N\right)
  \]
  with \(N=2k-2>0\). For \(N=0\) use one for the last factor.
  The row and column sums of the first factor over the remaining
  index and \(j\) are each at most \(6\|D_0\|^2\).
  This step uses symmetry and the operator inequality, and does
  not require the derivative matrices to commute. Iteration gives
  the claimed moment estimate with \(C_1=12\).
  The finite sum argument is also checked in Lean below.
* **Lines 220–302.** Replacing the joint law of \(t,B\) by the two
  indicated independent variables changes expectations of bounded
  matrices by negligible operator norm. In the fully continuous
  model the standardized conditional correlation is at most
  \(2\sqrt\theta\), by the two displayed variance ratios. Since
  \(k=\lceil200(u+\ell)\rceil\), \(k\theta=o(1)\) uniformly from
  \(w=u(u+\ell^{500})^{1/4}\). The even moment bound at threshold
  \(.04\) absorbs both \(L^{16}\) and the desired exponential tail.
  For the transverse conditioning, completing the square yields the
  exact lattice parameter \(r\theta/v\) at the claimed center.
  For every observed sum the standard deviations in question exceed
  \(L^{-6}\). The cell radius \(L^{-60}\) changes the exponent on the
  central region by \(O(L^{12+6-60})=O(L^{-42})\). The sum of all other
  cells has negligible mass. Translating the ordinary hidden law by
  the difference caused by rounding the observed sum changes it by
  \(O(L^{-54})\) in total variation. This comparison is uniform in
  the other observed continuous coordinates and applies to a bounded
  measurable matrix field with no continuity assumption. A violation
  of the discrete \(.9I\) bound therefore forces a continuous deviation
  exceeding \(.04\) throughout that observed cell. Crucially, the
  probability comparison for this exceptional set uses multiplicative
  central-cell estimates, with only negligible tails added. A bare
  additive error \(O(L^{-40})\) in the exceptional probability would
  not justify the later gradient estimate for large \(u\).

## Heat differentiation and discrete residuals

* **Lines 307–338.** The heat transform convolves with an ordinary
  centered Gaussian exactly. Differentiating its two copies in the
  energy contributes \(\mathbb E f\operatorname{tr}(P\nabla^2 f)\).
  The outer density contributes
  \(-\frac12\mathbb E\operatorname{tr}(P\nabla^2 f^2)\).
  The sum equals \(-\mathbb E|P^{1/2}\nabla f|^2\).
  The same calculation applied to each directional derivative gives
  the second and third signs. The periodic majorants on a fundamental
  domain dominate all the differentiated lattice sums independently
  of the fiber, since the input has a uniform cap. This suffices for
  each fixed finite-dimensional derivative calculation.
* **Lines 340–372.** The conditional law of \(T_E,C\) at fixed
  \(t,B\) is unchanged by the replacement with the product experiment.
  The full law of \(X,T,C\) has only negligible relative changes.
  Averaging the predictor and target over \(X_E\) at fixed
  \(x,X_0,C,T\) gives the asserted heat transform divided by
  \(\Theta_R^{\Gamma_x}(X_0)\). The predictor so averaged has no
  dependence on \(T\) beyond \(C\). The normalizer error is absorbed
  by the cap and the lower bound on \(b\).
* **Lines 374–433.** For an ordinary residual with covariance \(S\)
  the squared error after projecting onto constants and linear
  functions is
  \({\cal B}(R)-{\cal B}(U)+\partial_S{\cal B}(U)\).
  The derivative has the negative sign here. For
  \(g(l)={\cal B}(R+lS)\), the difference is
  \(\int_0^1 l g''(l)\,dl\le g''(0)/2\).
  Since \(R\ge AS\), all earlier covariances down to \(l=-A/2\)
  are valid. In fact
  \[
       g(-A/2)-g(0)\ge A^2g''(0)/8 ,
  \]
  giving the stated bound. In the discrete comparison the exponent
  after completing \(j\) additional Gaussian factors has covariance
  \((S^{-1}+jR^{-1})^{-1}\ge S/3\) for \(j=0,1,2\).
  Coefficients of degree at most two in the residual are bounded by
  fixed powers of \(L\) times \(e^{O(u)}\), from the derivative
  estimate and the uniform cap. If all \(|n-Z|\le L^{30}\),
  translate by the common center and apply the moment comparison.
  Summing the product integrals without the polynomial gives at
  most a fixed constant by normalization of the independent lattice
  sums. If an offset is larger, split at \(|y|=L^{15}\).
  The large-\(y\) tail is negligible with all needed moments.
  Otherwise the large offset gives a negligible inner Gaussian tail.
  This argument controls normalization even for lattices of arbitrarily
  small covolume.
* **Lines 435–465.** The conditional second-moment estimate in \(V\)
  gives at most \(2\epsilon_0(-\partial_{\Pi_V}{\cal B}(U))\).
  The derivative bound by convexity at the preceding \(V\)-variance
  \(t_0/2\) costs \(O(b/t_0)\), so this term is absorbed.
  The unconditional second moment of the linear test in \(W\) uses
  the complete conditional second moment about the center. Its
  squared conditional mean, averaged in \(C\), uses \(M_s\).
  The gradient depends only on the two sums. Hence the matrix
  estimate applies directly. Choosing the direction of that gradient
  in the scalar derivative bound yields \(|D_1|^2\le4e^{2u}\)
  with no factor of the dimension. The discarded expectation
  relative to \(b\) is at most \(4e^{-50(u+\ell)+4u}\),
  smaller than every fixed inverse power of \(\ell\).
  This proves the gradient estimate.

## Return to an independent law

The heat drop per dyadic interval is bounded by the negative derivative
at its left endpoint times \((A+1)s\) by convexity.
The total loss is \(O(\ell(A\eta+A^{-1}))b=O(\ell^{-19})b\).
A nonzero lattice vector in the kernel of \(p\) lies in the auxiliary
space and in \(E\), hence in \(V\). Its measured length is at least
\(L^{-100}t_0^{-1/2}\ge L^{195}\) eventually.

In lines 489–520, conditional on the transverse coordinate of \(Z'\),
the sum \(Z'_E+y\) has a continuous density. Its relative difference
from the claimed broad Gaussian is a ratio of periodizations obtained
by completing squares, with smallest relevant variance bounded below
by a constant multiple of \(\theta\). This is uniform in the transverse
fiber. The transverse sum also has the target law up to negligible
factors. Thus the two inputs of the terminal heat transform jointly
have the target law to that accuracy. Fixing \(d_2,y\) by averaging
retains the lower bound. Subtracting any lattice point over \(d_2\)
then gives a fixed translate and the stated Gaussian on \(\Gamma\).
The projection uses only the broad Gaussian of the other variable.
The gap from \(\ell^{-19}\) to \(\ell^{-10}\) absorbs constants.

## Local reproduction and scope

Run in the assigned audit directory.

```sh
set -eu
umask 077
PYTHONDONTWRITEBYTECODE=1 python3 gaussian_check.py | cmp - gaussian_check.json
PYTHONDONTWRITEBYTECODE=1 python3 heat_check.py | cmp - heat_check.json
sh lean_check.sh HeatMatrix.lean
shasum -a 256 -c checkpoint_1206.sha256
shasum -a 256 -c checkpoint_1211.sha256
```

The first script uses exact finite Fourier products, rational lifts and
primitive cuts. The second checks Gaussian completions, noisy sufficient
statistics, matrix derivative sums and polynomial heat identities.
For the latter the derivatives are compared as full rational polynomials
in the covariance and the nonlinear residual is separately integrated
via Gaussian moments. These checks provide independent examples.
[HeatMatrix.lean](HeatMatrix.lean) proves the finite eigenbasis sum estimate
under the row and column bounds, including its scalar power inequality.
The four declarations print only the three standard axioms. The Gaussian
calculus and the conditional probability spaces remain written arguments.

