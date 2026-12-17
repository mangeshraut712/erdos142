# Adversarial review of the small-scale Gaussian transfer

14 December 2026. This file uses the 396-line snapshot [gaussian_1200.tex](gaussian_1200.tex),
SHA-256 `1c292103c3872f0a5b6cd007b7a464721bdd88ce7dc00767691d412d7ea26e3e`.
The review below concerns the proof through the initial energy estimate.
The larger shift and the final translation step require the separate heat proof.

## Outcome

No invalid inference found through line 396. The first transfer consumes the
tiny shift experiment only. No relationship between the two observations
is needed. The initial lattice can have arbitrarily small covolume.
Neither a group-size factor nor a dimension factor is hidden in the
two frequency selections. The dimension bound is used explicitly in
the tails, covering estimates and central-cell comparisons.

## The application and dimension conventions

* Lines 29–64 are compatible with the mixed posterior theorem in
  [ODD.tex](ODD.tex) at \(\zeta=\eta\). Indeed
  \(M\le3L\), \(u\le2L\), \(\eta\le\ell^{-125}\),
  \(\ell^{125}\le w\le L^{3/2}\), and
  \(H_*\ll L^{5/4}+L\log L\) eventually. For \(H\asymp L^2\) one
  has \(1\le K=6\cdot10^6Hu\log w\le L^{13}\) eventually.
  The target mean variance is \(100\eta b_*\) and ODD gives
  \(65\eta b_*\). The radius from line 150 satisfies
  \(R\le L^{-1900}\le\theta_f^2w^{-12}\).
  [TWO_SHIFTS.tex](TWO_SHIFTS.tex) ensures one common optimizer
  and both required shift experiments. In particular the expectation
  of the conditional shift laws equals the shift prior exactly.
* The assumptions on \(Q\) and the use of \(b\ge e^{-2u}\) permit an
  absolute error \(e^{-L^2}\) to be absorbed as a relative
  \(e^{-L^2+4L}\), or better if the original exponential margin is used.
  Up to \(h\ll K\) auxiliary dimensions leave the ambient dimension
  at most \(L^{16}\) for sufficiently large \(L\).
  The zero-dimensional case uses trace zero for empty matrices,
  a point mass on the zero space and a trivial dual. All small-scale
  estimates remain valid.

## Normalization on any lattice translate

For an affine lattice \(c_0+\Lambda\), the Fourier coefficient of its
normalized periodization at \(\xi\in\Lambda^*\) is the phase from \(c_0\)
times \(\exp(-2\pi^2\langle S\xi,\xi\rangle)\).
Integrate over the quotient against its probability Haar law and unfold
the sum, cancelling the covolume. In shell \(j\ge1\), the disjoint-ball
packing bound has logarithm at most \(2dj^2\).
Writing \(a=\lambda_{\min}(S)\), the product \(a\lambda(\Lambda)^2\)
is at least \(L^{1290}\) or \(L^{180}\) in the two cases of lines
111–118. A first or second derivative costs at most
\(1+(2\pi|\xi|)^2\). This is absorbed in half the Gaussian exponent
with prefactor \(O(1+a^{-1})\), even for an unboundedly large dual
minimum. Thus summing all shells gives the claimed \(e^{-L^{30}}\).
The same argument works for the covering estimate at variance
\(L^{-150}\) and dual minimum \(L^{100}\), since the first exponent
has order \(L^{50}\). The variance \(L^{-4000}\) at dual minimum
\(L^{4000}\) has more room still.

The centered second moment and mean on a translate follow by
differentiating the same periodization. Products of densities reduce
to one new density with precision equal to the sum of the input
precisions. The derivative estimates apply provided the resulting
covariance is in the stated range. For the tail estimate, doubling
the covariance only improves the absolute Fourier bound, so the upper
endpoint of the displayed covariance range poses no problem.
For a continuous center with a discrete residual, the regression
kernel times the exact discrete prior has density proportional to
\(g_{R-S}(B-c)g_S(U-B)\) in the center and lattice point.
The conditional law at fixed center is exactly the stated residual
Gaussian and the marginal density of the center acquires the factor
\(\Theta_S(B)/\Theta_R(c)\). This proves lines 162–173
also for large translated centers.

## The tiny shift and counting-measure Fourier transform

* In lines 183–193 the three Markov failure probabilities total at
  most \(2/5+\exp(-L^{22}+L^3)\). The tail uses the exact prior
  for \(T\). It is important not to replace this prior by a
  conditional comparison measure having a moving center.
* On \(|n-a|\le2L^{12}\), \(|t|\le L^{-88}\), the change in the
  log Gaussian weights is bounded by
  \(O(dL^{-200}+L^{24}L^{-200}+L^{12}L^{-88}+L^{-176})\),
  plus the negligible normalizer difference. This gives the stated
  \(O(L^{-60})\) relative error. Squaring the error against the
  translated broad weight costs \(O(L^{-120})b\), since translating
  permutes the counting lattice. Both Gaussian tails still dominate
  \(e^{2u}/b\). For the exceptional shifts the squared error is
  bounded by \(2b+2e^{2u}\), which the selected tail absorbs.
  Taking distance to the functions constant in the shift coordinate
  is an orthogonal projection estimate in the product of counting
  measure and the selected shift law. Parseval then gives exactly
  the factor \(1-|\widehat\sigma|^2\) in line 206.
* The small mass bound off the large spectrum follows by dividing
  by \(p_0^{-2}\). For the comparison transform outside
  \(\mathcal T\), the modulated Gaussian has Fourier mass only at
  points in a translated dual. All such lengths are at least
  \(L^{130}\) and their pairwise separations exceed \(L^{130}\).
  The first shell exponent is of order \(L^{60}\) because
  \(t_C\ge L^{-200}/2\). This beats both the logarithm of the
  packing count and the asserted \(L^{40}\) exponent.
  Neither the entropy center nor its magnitude enters.

## Both list selections

The two lists must be used in the indicated order. The first gives
bounded signed representations of all tested frequencies. The second
gives integer relations for dimension removal.

1. For a product with formal constant coefficient one and all other
   multi-indices outside \(\mathcal T\), the previous transform bound
   gives mean at most \(1+\exp(L^{20}-L^{40})\) under the reference.
   Jensen with the density ratio gives the stated logarithmic test.
   It is valid for each positive test independently, including a test
   chosen from the actual posterior law.
2. For a signed list, every logarithm of a factor has mean at least
   \(\frac14\sqrt{1-p_0^{-2}}-\frac1{16}\ge1/16\) eventually.
   Already \(200(K+1)\) factors exceed the entropy test, and the
   product's absolute coefficient sum is at most
   \((5/4)^{\lceil200(K+1)\rceil}\). Hence greedily adjoining
   frequencies terminates. A violation on appending a new frequency
   has nonzero coefficient on that frequency, necessarily \(1\)
   or \(-1\), so the desired signed representation follows.
3. For a sublist using integer coefficients bounded by \(m\), the
   Fejér test has absolute coefficient sum \((m+1)/2\) per factor,
   and all nonconstant exponents have size at most \(m-1\).
   Its full product remains below the required coefficient budget
   since \(h\ll K\le L^{13}\). On \(|z-1|\le1/(4m)\)
   each \(z^j\) for \(0\le j<m\) has real part at least \(3/4\).
   The factor is at least \(9m/32\). Outside this event the factor
   remains at least \(1/2\), and the probability is at most
   \(32m^2p_0^{-2}\le32/p_0\). The expected log is eventually
   at least \((\log m)/2\). Since \(\log m\ge(\log M)/128\)
   eventually and \(\log w\le(5/4)\log M\), the sublist has
   \(h_0\ll K/\log w\) entries.
4. For any signed-list entry outside the sublist, adjoining it
   violates the enlarged exclusion condition. Such a relation
   has a nonzero coefficient on that entry and involves only the
   sublist otherwise. This particular property supplies independence
   of all the resulting auxiliary vectors. It is stronger than
   just the claim of an integer generating set.

## Lift, primitive cuts and loss of initial energy

The shear in lines 276–287 has covolume \(\det\Lambda L^{-100h}\).
Testing a dual vector on the pure auxiliary fibers forces its second
part to be \(L^{100}b\) for \(b\in\mathbb Z^h\). The first part
then differs from \(-\sum b_j\xi_j\) by an old dual vector.
Each relation from the second list has norm at most
\(L^{130}+L^{100}m\sqrt h\le L^{140}\), and uniqueness of its
nonzero auxiliary entry outside the sublist proves real independence.
Summing the scalar lift over all auxiliary coordinates on their
translated mesh incurs the already controlled periodization error,
uniformly in the old point.

A shortest nonzero dual vector is primitive as otherwise its pairing
with the primal lattice could be divided by a common integer.
The covolume of its kernel lattice is the old covolume times its
length by the spacing of parallel layers. Thus if \(k=d+h-d'\)
dimensions are removed the total log cost is at most
\((5000k-100h)\log L\). The projection onto the final span of any
short relation is still dual to the final lattice. Its norm is below
the stopping threshold, hence it must vanish. This gives
\(d'\le d+h_0\). The basis argument establishes both discreteness
and the dual identity for the orthogonal projection \(\Delta\),
so \(\lambda(\Delta)\ge L^{100}\).
The conditional fiber distributions in lines 317–325 then follow
exactly from orthogonality.

For the initial energy, \(t_0=(\ell^{20}+1)L^{-600}\) lies in
\([L^{-600},L^{-590}]\) eventually. A short shift
\(j\in\Gamma,\ |j|\le L^{-270}\) has phase at most
\(hL^{-170}+L^{-140}\) turns at every frequency in the large
spectrum. The last summand is the bounded remainder in \(\mathcal T\).
Multiplication by \(2\pi\) still gives the claimed \(L^{-100}\).
Parseval, \(\eta p_0^2=M^{-3/16}\le\ell^{-93.75}\), and the
earlier change of square-root weights give the \(O(\ell^{-90})b\)
loss uniformly for each fixed such shift.

For the two residual draws at a common center \(Z\), the difference
\(j\) belongs to \(\Gamma\) even on a translated fiber.
The exact product before the negligible normalizer ratios is
\[
 g_{t_0}(n_E-Z)g_{t_0}(n_E+j-Z)
   =g_{2t_0}(j)g_{t_0/2}(n_E+j/2-Z).
\]
Integration in \(Z\) gives the displayed variance \(v-t_0/2\).
All tail probabilities survive multiplication by \(e^{2u}/b\).
On the remaining central region the change of the last log weight
is \(O(d't_0+L^{24}t_0+L^{12}|j|+|j|^2)\ll L^{-100}\).
Since the squared differences are nonnegative, one can extend the
inner sum over all \(n\) at each fixed \(j\) after this comparison.
The residual sum \(\sum_j\det\Gamma\,g_{2t_0}(j)\)
is \(1+o(e^{-L^2})\). This proves the initial estimate with the
claimed \(O(\ell^{-80})\) loss, including its use of the absolute
second moment \(b\) rather than a normalized counting measure.

