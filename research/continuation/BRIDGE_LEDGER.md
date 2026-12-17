# Every-length comparison and its dependencies

Private working ledger, 14 December 2026, revised 18:09 UTC. This ledger supersedes the order of proposed research directions in earlier notes.

## Current target

Fix an integer $k\ge3$ first, set $h=k-1$, $r=r_k(N)$, $b=\lceil\log_2(2N)\rceil$, $g=b^4$, $G=b^{4h}$ and $H=2^k G$. Count each increasing, nonconstant progression once. For fixed $0<\eta\le1$, the target is

\[
\liminf_{N\to\infty}\min_{|B|=\lceil(1+\eta)r\rceil}\frac{e_k(B)}{r G}\ge 2^k\eta.
\]

An empty minimum is infinite. The target is **open** here. At $k=3$, $G=b^8$ and $H=8b^8$. Disproof requires some fixed $k,\eta,\delta>0$ with sets at the stated cardinality and $e_k(B)\le (2^k\eta-\delta)rG$ on an unbounded sequence. The ceiling is taken only after multiplication by $r$. No convergence rate uniform in the excess is required.

## Why this profile matters

The three files [unweighted profile](UNWEIGHTED_PROFILE.tex), [quadratic budget](QUADRATIC_TEST.tex) and [finite algorithm](SAMPLE_OPTIMIZER.tex) agree with the versions in the [independent proof review](audit/sparse/PROFILE_AUDIT.md) by SHA-256 on recheck. In particular $q(z)=\sum z_x(1-z_x)$, coordinates may exceed one in $D_G$, and the edge polynomial sums one product per increasing progression. There is also a direct proof.

* Let $C_T=\max_B(|B|-e_k(B)/T)$. Applying the linear criterion of [flat scores](audit/sparse/flat_budget.tex) with $T=H$ shows that the target is equivalent to $C_H/r\to1$. In that criterion the variable called $g$ is $H^{1/h}$ and need not be an integer. Equivalently use its proof with score denominator $H$ throughout. The criterion needs just $0<\eta\le1/h$. For larger excess the same conclusion follows by uniform sampling using $(n)_k/(m)_k\le(n/m)^k$ and the maximum of $(u-1)/u^k$ at $u=k/h$. For necessity, testing each set gives $e_k(B)\ge H(|B|-C_H)$.
* For each feasible $z$ of mass $s$ in $D_G$ select independently with $p_x=\min(1,2z_x)$. Then $\sum p_x\ge s+q(z)$ and $\mathbb E e_k(B)\le 2^kG q(z)$. The expected score in $C_H$ is at least $s$. Hence
\[
r\le D_G\le C_H\le D_H .
\]
The final inequality follows by constant weights on a positive-score set. This route needs no concentration and no count asymptotic.
* The integer input to [the algorithm](SAMPLE_OPTIMIZER.tex) remains $g=b^4$. The algorithm enumerates sparse records, short lists and a rational derivative grid, using no extremal number in the definition. It gives $Z_g\le D_G$ and $Z_g/D_G\to1$ unconditionally. Thus the target would imply $r/Z_g\to1$ at all lengths and all fixed $k$. Supersaturation of this strength has not been shown necessary for such an equivalent.
* The [first crossing](MATCHING_COUNT.tex) requires a different comparison with an entropy optimum. The linear profile above is sufficient for the quadratic statistic. There is no deduction here from that profile to the original first crossing.

## Research priorities and controls

| Route | Exact issue | Decision |
|---|---|---|
| Minimum unweighted count and $C_H$ | Exclude a fixed positive score surplus over $r$ for every large $N$. Any inclusion-minimal maximizer has internal degrees below $H$ and external degrees at least $H$. | Primary, because it tests the requested inequality directly and gives a lower-complexity conditional estimator. |
| Density drops and affine restrictions | A failure at $N$ forces an actual loss between a shorter interval and $N$. Controlling the sum of losses over a long range permits isolated exceptions. | Test the necessary loss and simultaneous structure at the shorter scales. The previously constructed scalar examples cannot refute the arithmetic statement. |
| Entropy and divergence | Divergence implies the requested bound. A single-scale sufficient test for the first crossing loses a squared logarithm at small excess. | A stronger requirement risks treating an unnecessary obstruction as decisive. |
| Adaptive cut statistic | A nontrivial alternative if the linear profile fails. It can handle induced clusters with many progressions as long as small cuts separate them. | Keep as a fallback. Induced examples with linear gaps relative to their own ranks have not met the required ambient scale. |
| New upper or lower rate alone | The required precision in $\log(N/r)$ is additive $o(1)$. | Preserve the proofs. The unmatched powers leave this comparison open. |

A finite arithmetic example, a model hypergraph, or a subset whose size is $o(r)$ is not an asymptotic counterexample. The cutoff $H$ grows so rapidly that a whole range of finite tests has no possibility of satisfying the proposed bound. Such tests can verify implementations, floor and ceiling rules, and limitations of a proposed finite implication. They cannot certify the limit. Only private internal audit is authorized.


## Verification of the direct finite implication

[FlatBridge.lean](lean/FlatBridge.lean) implements the inequality $D_G\le C_{2^kG}$ as a universal statement with the upper bound on the flat scores left explicit. The proof pins each probability to zero or one using multilinearity. Its [clean log](logs/FlatBridge02.log) lists only propext, Classical.choice and Quot.sound. The first attempt needed the ordered real product lemma and a different arithmetic tactic. No statement in this file asserts the limiting bound on $C_{2^kG}$.

The [finite profile replay](certificates/interval_profile.sh) uses independent generation by increasing lists and a Boolean zeta transform of the indicators of all arithmetic sets. Both compute the minimum at every cardinality on every integer interval of length 1 through 26 for $k=3,4,5$. C++ under the undefined-behavior sanitizer and NumPy on exact bounded unsigned integers agree. Every bit mask, score, ceiling and empty case is available in [the certificate](certificates/interval_profile.json). For example at $N=26$, $r_3=11$, $b=6$, $\eta=1/2$, the test size is $17$ and the minimum $23$. One minimizing set is $\{1,2,3,4,5,7,8,9,10,18,19,20,21,23,24,25,26\}$. The ratio is $23/18475776$ versus the eventual target $4$. This rules out extending the pointwise threshold to every finite length. It presents no obstruction to the liminf.


## Contact reduction and dependency check, 18:42 UTC

The exact fixed-excess claim now has a second formal bridge in [FlatProfile.lean](lean/FlatProfile.lean). Its convention is $H=2^kG$ and eventual lower bound $(\eta-u)rH$ for every fixed positive tolerance $u$. The mesh does not grow with the length. In the terminal comparison, a subset of $2r$ vertices of a pruned set would have score at least $(2-2/k)r$, inconsistent with the mesh upper bound $(1+2u)r$ for $0<u<1/6$. No outside compactness theorem is needed. [Independent review](audit/sparse/SCALE_CONTACT_AUDIT.md) covered its assumptions and conclusion.

A genuine failure allows a simultaneous choice of $N,t,B,\delta$ satisfying [the first-contact inequalities](CRITICAL_SCORE.tex) and [the local comparisons](SCALE_CONTACT.tex). These are more restrictive than a generic sparse induced example. The proof uses the flat-score equivalence, a continuous increasing comparison function of the cost, the elementary product comparison and a minimization over lengths with a weak penalty on log distance. The additional sumset conclusion uses an injective projection with marked sites, and only the spectral corollary needs the earlier dual estimates. The Lean computation of the implication to the quadratic estimator is independent of those analytic inputs.

The missing statement can now be phrased as exclusion of these actual contacts for every fixed $\delta>0$ along every unbounded sequence. Even ruling out all contacts with $t$ tending to infinity would leave the case of bounded $t$. Scalar models permitting density drops do not exhibit the required sets. Three exact algorithms cross-checked 1,131 minima, including the empty-set entries, and a finite contact at $N=26$ is certified in [the audit](audit/phase1/FIRST_CONTACT_REVIEW.md).

