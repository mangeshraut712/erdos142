# Independent check of simultaneous density increments

14 December 2026, 10:02 UTC. This check concerns the version copied privately as `parent_1001.tex` from the main working directory. It fixes an issue noticed in the earlier digest beginning f89c3ab3.

| Input | SHA-256 |
| --- | --- |
| UPPER_BOUND_RESEARCH.tex at 10:01 UTC | f3bb41060a07e5847a430c38f8c7586f29a700a10155804ae56a8fd04715fac7 |
| CB, concentration.tex | 9f0fc32daecc920ff15bb4e81f8173c72659c328f11c948902334778c3cd00e0 |
| TC, twocost.tex | 9ccd7f694fa049f5edbd0ff361be67f078de4c1d067d495986de102e8da991f8 |

**Finding.** I found no remaining faulty implication in the checked version of the local alternative. The review is a mathematical check against the supplied private CB and TC proofs and a separate finite test. It is not a formalization. The estimate still needs quantitative control of the efficiency of the selected neighborhoods and the cost of repeated restrictions to become a stronger interval estimate.

## Finite information argument

The bracket measure has mass \(1/\beta\). For entropy it is important that the probability density is the function integrated against this measure. Each translated density and its mixture has integral one. The entropy loss is the averaged relative entropy to the mixture, so independent convolution contracts this loss by the finite log-sum inequality. Isolated zeros present no problem, since a positive-weight component is absolutely continuous with respect to the mixture. The square loss is the integral of the conditional variance, with no extra \(\beta\) factor. Convolution is a contraction on that squared distance.

When \(0\le X\le M\), \(X\log X-X^2/(2M)\) is convex including the continuous extension at zero. This gives the asserted lower bound by the loss of the smoothed square divided by \(2M\). For the refinement take \(X=A(x-y)\) and \(Y={\rm E}_y X\) in the notation of the manuscript. The set \(Y\ge 2c X/a\) accounts for at most \(a/2\) of the square integral since \(\int XY=\int Y^2\le c\). On the remaining part \(X>0\), and \(X\log(X/Y)-X+Y\ge X(\log(a/(2c))-1)\), where \(Y=0\) is null on this part. If the coefficient is negative one retains the original loss bound. The improvement requires \(c>0\), which holds automatically under the stated hypotheses since \(c\ge[\varphi*\pi*\rho]^2\beta=\beta>0\).

In decreasing order, just before index \(i\) the added shifts all have indices \(j>i\). The support assumption applies to the accumulated law because the missing indices contribute zero in the set sum. The test \(\pi_i\) is used only in the comparison at this step. Including the \(\pi_j\) in the accumulating law would spoil the support argument. The identity and the two contraction steps in the manuscript use the correct order. Only the final accumulated law requires the volume bound for the lower endpoints \(1/(1+\epsilon)\) and \(-\log(1+\epsilon)\). The argument therefore remains valid for all subfamilies, including nonconsecutive ones.

## Applying TC and CB

The price ranges are compatible for sufficiently large \(L\). In particular \(10^8L^2\le L^{21/10}\) eventually, and \(J\ge10^8L^{9/5}\). The TC requirement on the provisional rank fits inside the outer cap even when the inner regularity parameter is used. The outer shell and the inner \(V\) are linked by TC Section 4. Provisional smoothings are supported within the prescribed width of \(V\) on the inherited coordinates. Together with \(V^+\), this is narrower than \(2w_o\), and the support condition for CB sampling on \(B^+\) holds throughout. The construction of the narrow \(V\) needs only the small variation of the logarithm of the cardinality within the outer shell.

**Regularity correction.** The proof in TC Section 4 as written there gives only inner regularity at \(\lambda/1000\). It need not imply regularity at \(\lambda\). Lines 233–243 of the checked version of the new manuscript address exactly this by choosing the regularizing factor of every provisional output at the outer parameter, before testing the gain. The phase bounds in CB Section 2 are upper bounds valid for the whole width interval. The lower width bounds lose at most two. The later TC argument uses support on inherited coordinates and pointwise phase control, so this change is valid. Readjusting a neighborhood after observing its gain could invalidate the gain and its use in the rank estimate.

The auxiliary price is nonnegative and continuous. The squared collision mass contracts by Jensen after convolution and grows by at most the square of a domination factor. In the random posterior the averaged law of a pair has density \(Z^q/b_q(\mu_V)^q\) by the second-power bias in CB Section 3. For fixed \(t,t'\) the equation \(y+t=y'+t'\) makes the differences negatives, and \(Z\) is even in the difference. The collision estimate therefore holds without assuming a symmetric prior. Markov bounds the probability of \(R>.001J\) by at most \(2e^{-.0019J}\). The probability of the sampler's weight cutoff failing vanishes. The expected posterior mass on the bad pairs is at most \((1.055/1.06)^q\), so one can take that mass below \(1-1.05/1.055\) at the same time. The score exceeds
\[
 \log(1.05)-300001/10^8-.001>.044.
\]

The stopping phase in TC Section 3 yields \([Q^2]\ge(1-2p^{-8})b\) and relative spectral mass outside the selected set at most \(24p^{-6}b\). CB Section 2 supplies the pointwise character bound, not just the Fourier multiplier for the uniform law. The remainder contributes at most \(4\epsilon p^{-8}\), and the signed sum contributes at most \((2\pi/100)\epsilon p^{-8}\). Thus an arbitrary law on \(U+U\) loses at most \(20\epsilon p^{-8}\) upon squaring the absolute multiplier. The surviving square integral is at least
\[
 b(1-2p^{-8}-24p^{-6})(1-20\epsilon p^{-8}).
\]
For large \(p\), its logarithm is at least \(\log b-100p^{-6}\). Removing the preceding provisional smoothing by Jensen gives the claimed assertion for \(\varphi*C*\nu\), even when \(\nu\) is a point mass. The change from the score of the optimizing law to \(C=P_Y\) costs at most \(8T_0/J\le8p^{-16}\) by TC. This and the spectral loss are below \(p^{-4}\) for large \(p\), including at the final stage. Earlier losses sum to \(O(L^{-1/150})\) by TC's geometric progression. The gap between .044 and .04 absorbs the sum. Taking \(\nu=\mu_U\) gives \(a\le e^g\) by the mean one condition. The lower bound \(g\ge .01\) is conservative.

For \(A=C*\rho\) the mass of atoms above \(\exp(2R(C)+3L)/|V_o^+|\) is bounded by \(\exp(-3L)\) by the sum of squares. Its contribution to the square norm, before squaring, is at most \(e^{-2L}\) by the pointwise height and the mean. The remaining normalized law has deficit at most \(2R(C)+3L+1\). The cheap test applies because of \(V^++\operatorname{supp}\rho\subseteq V_o\). Taking logs after adding the tiny error gives at most
\[
 .002+.004R(C)/J+(3L+1)/(500J)+2e^{-2L}
    \le .004+.01\log a .
\]
The gain and rank consequences when the cheap test fails use \(500J\) in CB Theorem 1. The ratio of logarithms in the distinguished rank bound is uniformly bounded since \(J\gg L^{9/5}\).

## Failure of the prior test

Here \(A_0=10^{-4}J/q\ge 0.1L^{1-\omega}\). If it exceeds the absolute cap \(L\), the failure cannot occur. Otherwise the CB lift on \(W\) uses only the support condition \(B+W\subseteq B^+\), which is available. The covering by translates of \(D_0^-\) costs at most \((1+\epsilon)/(1-\epsilon)\), since \(B+W-D_0^-\subseteq B^+\) on the inherited list. The square integrals must use the two different normalizations before and after this covering, as the manuscript does.

In the absence of a direct gain, \(2\log d\le .02A_0+2\log2\). Since \(D(P)\le 3qL+1\) relative to \(W^+\), the new score is at least \(.98A_0-O(1)-3\cdot10^5\). This is at least \(.9A_0\) uniformly for sufficiently large \(L\). The lower price threshold in CB holds for \(L^2\) and height \(L+1\) eventually. Regularity of both \(D_0,W\) at the outer parameter and the width relation are supplied explicitly. The estimate \(e^{g'}/2\le d e^{g'}-1\) gives \(g'/2\) on the log scale once \(g'\) is large. If desired, the gain on this branch can be strengthened to \(g'\ge .9A_0-\delta/2\) by the last-stage observation in TRANSFER.tex. No additional gain here is needed for the stated local alternative.

## Common refinement and costs

The numbers \(m,T\) give \(mT\le L^{7/12}=o(L^{1-\omega})\). All earlier lists stay inside one layer of relations on the original list, also after replacing widths by smaller inverse-polynomial widths. Only a test after failure on \(D_0\) needs a second layer. The new rank cost on that branch is \(O(L^2g\log L)\) and the total distinguished cost \(O(L^2g)\) for the additional layer, both admissible because \(H^2/J\ge 10^8L^2\). The number of earlier additions is \(O(L^{11/5+7/12}\log L)=o(L^{10})\), so the stated room and both regularity caps suffice.

At index \(j\), choosing \(W\) with widths at most \(1/(10m)\) times each preceding \(U_i\) width is possible with fixed polynomial bounds since each \(U_i\) separately comes from the original scale. The sets \(V_i\) with half-widths need no regularity for the finite theorem. The same choices work for \(W_S\) keeping only the selected lists. In the support bound for \(\varphi*\bar\sigma\) one has at most \(m+1\) narrow summands, each using \(\lambda v/(100m)\). Even including one \(C_i\) and \(U_i\) keeps the sum within the allowed shell. Crucially a prior \(\rho_{i-1}\) may depend on earlier omitted restrictions, but it is just an auxiliary convolution in the inequality. Its missing frequencies are not constraints on \(W_S\).

Finally \(\exp(.004-.99\cdot .04)<.97\), and \(\log(a_i/(2c_i))-1=.99\log a_i-.004-\log2-1\). These are precisely the stated constants. An arbitrarily small ratio \(a_i/e^{g_i}\) can leave the entropy lower bound much smaller than the rank payment. Applying this lemma alone repeatedly does not settle that discrepancy.

## Independent tests

Run `PYTHONDONTWRITEBYTECODE=1 python3 audit_parent.py` in this directory. The output is recorded in `parent_result.json`. All logarithms are enclosed using the positive series for \(2\,\operatorname{atanh}(x)\) after reduction to \(0\le x\le1/3\), with a rational remainder. The checks cover 69 nontrivial contractions, 52 cyclic subfamilies with 80 steps, and 36 posterior collision estimates integrating 1,007 nonempty and 1,365 empty words. Small models exercise identities, including nonuniform laws and nonconsecutive subsets. They do not verify large-\(L\) existence or replace the proofs of CB and TC.

