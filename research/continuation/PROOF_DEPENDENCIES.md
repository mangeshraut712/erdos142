# Claim dependencies

The arrows below indicate logical inputs. Evidence about individual simulations is kept separate from the asymptotic reasoning.

| Claim | Inputs | Scope |
| --- | --- | --- |
| Stopping upper bound | Heredity, ordered subsets of a free set | Finite, no density assumptions |
| Degree dilation | Carry-free digit sphere, affine circle sampling, remove high-degree vertices | All intervals, all fixed lengths |
| Sparse cover | Bounded pair codegree, degree dilation, deterministic link descent | Covers every independent set |
| Cost of $t$ | Sparse cover before computing counts, ordered lower bound | No knowledge of $r$ in the algorithm |
| Local bounds | Sparse cover, rational fractional packing, crossing-set deletion | All lengths |
| Critical matching obstruction | Local ranks, additivity of a fixed feasible weight and a rank cut | Finite core verified in Lean |
| Full-cut family | Same cut inequality, recursively charging the smaller side | Total gap across several components |
| $F_g$ necessary profile | Counting forbidden extensions, ratio induction, integral comparison | Finite recurrence in Lean, continuous part written |
| Scaled equivalence | Weighted container inequality, degree truncation, extension inequality, concentration | Does not use the construction or upper bound claims |
| Public reciprocal sum | Public quantitative estimate, dyadic summation | Earlier result, separate formal target |
| Previous upper estimate | Convolution inverse estimate and corrected restricted-grid analysis | Prior working paper, independent of the local-certificate path |
| Three-term construction | Corrected torus block, finite comparison and integer transfer | Separate one-sided claim |


## Arithmetic gap construction

1. Markov contraction uses the uniform measure on each block, a bounded transition density, and a strict spectral gap. Matrix trace concentration and independent thinning give a graph with local independent subsets and a global gap.
2. The geometric input is a torus block with null boundary and a bounded midpoint potential. Passing to the quotient by the order-two lifts and approximating the convex remainder on boxes yields common local curvature. This part is independent of the finite witness for any selected rate.
3. The CRT grid and reflected walk give a majorizing probability on shifts with an arbitrarily small cost per dimension. The kernel result in step 1 supplies a sparse graph on the grid.
4. The coarse increment bin, congruence and free-color tests exclude extraneous mixed midpoints. The subdivision and private interiors realize the graph gap arithmetically. The triangle construction covers arbitrary fixed progression lengths.
5. A second grid at slightly larger modulus shows that the constructed set is much smaller than the true maximum. No regularity of that maximum is used. The construction cannot be fed back as a counterexample at the size in the proposed divergence.

## Unconditional statements about the count

1. The short-sample lower proof uses bounded pair degrees, two-root evolution of the greedy process, and relative entropy. It is independent of a matching upper estimate and has explicit overlap with the public JPPS and KP variational methods.
2. The uniform entropy tail estimate uses a test on a maximum-degree subset of a finite set of integers and arithmetic degree dilation. The sizes of these subsets are proof devices. They are absent from the variational definition.
3. Steps 1 and 2 give the unrestricted entropy lower bound. Step 2 also controls the change of the functional for nearby sample sizes.
4. The upper proof uses the public hypergeometric upper theorem KP 1.13 on induced bounded-degree pieces. The small links hypothesis uses the integer progression positions. A weighted version of the shrink lemma, arithmetic dilation, step 2 and a sum over records give the global upper bound.
5. Steps 3 and 4 compare the two adjacent stopping layers with the root of a continuous entropy problem. There is no use of a supersaturation hypothesis or control of density drops. Only the further condition that the root be close to the free size gives the desired asymptotic.

## New criteria and computation

* Finite entropy comparison uses stationarity at the smaller budget, deletion after independent rounding and evaluation of the same vector at the larger budget. It is valid for any finite uniform hypergraph. The large-penalty rate additionally uses the arithmetic affine maps, a graph priority rule, degree dilation and an explicit digit simplex.
* Finite polynomial comparison uses coordinatewise linearity of the mass minus edge sum and a scalar dilation. $D_G\le M_{\lfloor2^kG\rfloor}$ uses a different random sampling rule and greedy degree deletion. This proves the all-scale polynomial test for divergence without the external counting theorem.
* The finite sufficient profile for $F_g$ uses the count formula, stationarity and pairwise independent affine thinning with an extra factor in the survival bound for the third-smallest coordinate. The critical lower coefficient is a separate necessary inequality.
* The linear finite profile for $D_G$ uses only the quadratic budget, pairwise sampling and a uniform restriction. Its calculation uses independent-set cover size, positive correlation of decreasing events, first-order optimality on a simplex and bounded pair degree. These lower-cost targets do not require the external fixed-size theorem.

| Reverse order square-moment loss | Translation averaging, variance identity and partial-sum support | Finite, formalized |
| Reverse order entropy loss | Log-sum inequality, truncating the ratio of two successive averages | Finite, written |
| Gain on every common refinement | CB Sections 2–3 and Theorem 1, TC Theorem 1 and Section 4, both reverse-order inequalities | Conditional on the stated local high moment, no interval improvement follows yet |
| Sharpness of the finite loss | Chinese remainder theorem, disjoint tags | Does not include the absence of cheap tests or AP-freeness |


## Repeated sums and the two conditional arguments

| Conclusion | Inputs | Scope |
|---|---|---|
| Extraction of a set with controlled sums per mass | Finite variation, translated costs, Cauchy, integral over levels | Lean for finite abelian groups. Finite-support proof on any abelian group |
| Initial decay of log collision probability | Extraction, projection, digit product, sphere, thinning | Written |
| Separation of a nontrivial character from one | Arithmetic matching if the set exceeds the half-length bound, or sumset projection on prime cycles | No claim on all characters for arbitrary composite moduli |
| Weighted inequality on the dual | Physical sumset projection, alignment, Cauchy, Parseval | Does not need extraction |
| Mutual information bound | Weighted inequality, translate integration, two Jensen bounds | All bounded dual densities |
| Logarithmic length for uniformity | Choice of two frequencies, spectral alignment, entropy comparison on binary subtrees, horizon iteration, single-character bound | The common-law version uses frequency cells. The independent variant uses fractional tilts. Neither needs the Gaussian transfer |
| Rapid Shannon entropy growth | Same physical projection, coupling or direct Jensen argument, sign averaging | No control of the largest atom from Shannon alone |
| Clipped terminal inputs | CE initial data, 49 forms, two clipped edges, moving plane, exact profiles, induction on dimension | Replaces earlier growth comparisons. Does not use the upper bound |
| Asymmetric entropy estimate | Coupling or Jensen, signed erasure, independent columns, bounded overflow, binary carry coupling | Entropy and one-sided residue counts |
| Simultaneous derivative count | ER Sections 2–4, Hermite interpolation, prime valuations, constrained logarithmic energy | Written with some algebra formalized |
| Discrete interpolation | Weighted consecutive gradient, Cauchy–Binet, gap-closing in ER (4) | Energy theorem in Lean, pointwise and determinant steps written |
| Changed times and transposition | Two preceding counts, binomial residues, joint denominators, precision control across copies | Gives stage cost for almost all doubled degrees |
| Dependence on progression length | Changed times, ER Sections 6–9, product optimization | $B_k\ll(\log k)^{5/2}$, with fixed-k limsup taken first |

## Longer sums at every integer and counting for growing k

1. The paired-frequency estimate and the single-character gap yield the two-sided tilted local expansion. The entropy estimates via exact integer columns and a two-stage truncation give a shorter one-sided bound. Coupling three matching pairs uses the transport moment result and the gap. Adding independent blocks to the first member of each pair allows comparison to ordinary independent sampling by [a finite inequality](lean/BlockComparison.lean). The nonzero count after deleting a small fraction of the sites implies the disjoint count by greedy iteration.
2. The long circle chain gives simultaneous rectification and high marginal selection. Combining with digit exclusion at a large prime gives improved degree comparison. The singleton conditioning method plus the fragment switch bounds the terminal container size. Integrating the derivative of the pressure sharpens the count. The [inverse switch](lean/FragmentSwitch.lean) and [inverse enumeration](certificates/high_k.py) use independent encodings. No interval maximum at a nearby length enters the uniform finite-set pressure bound.


## Cost in the construction as k grows

A short proof path for the quadratic logarithmic upper coefficient is

1. Encoding (13 December, ER) §§2–3 gives an unrestricted recording count and integer weights. Use the simultaneous jet version of the weight test and the elementary Hermite depth bounds through the residue test in [jet_encoding](audit/geometry/jet_encoding.tex).
2. [JET_VALUATIONS](JET_VALUATIONS.tex) uses only these facts and a finite cap minimization. The excess is charged to a change of the quadratic minimum. The moderate values use root counts on slightly larger residue balls. For small primes the deep tail is charged to the index of a second lattice by multiplying a witness.
3. [resistance_real](audit/geometry/resistance_real.tex) is self-contained. [resistance_transfer](audit/geometry/resistance_transfer.tex) combines it with steps 1–2 and the interpolation-on-half lemma in [jet_folding](audit/geometry/jet_folding.tex). It leaves an exact finite group with controlled annihilator.
4. [EXACT_TORSION](EXACT_TORSION.tex) treats this group without assuming any earlier construction bound. Combine with ER §§5–9 including its original estimate outside the new degree range. The earlier powers $3$, $5/2$ and $2$ with a $\log\log k$ factor are separate intermediate bounds and are not required as hypotheses in the improved range.


## Exact-profile path and the role of machine checking

* Profile as fixed-excess liminf $\Longleftrightarrow C_{2^k G}([N])\sim r$ uses [finite grid and degree sum](lean/FlatProfile.lean) or [subsequence sampling](CRITICAL_SCORE.tex). The formal equivalence allows every fixed real excess up to one, the sampling proof also shows sufficiency up to $1/(k-1)$.
* The [pinning proof](lean/FlatBridge.lean) plus that equivalence gives an eventual uniform upper bound on every feasible quadratic vector. Free indicators give the reverse bound. [Short-list recovery](SAMPLE_OPTIMIZER.tex) is needed for the stated deterministic approximation and complexity. No published asymptotic enumeration theorem enters this path.
* Hypothetical failure $\Longrightarrow$ first contact $\Longrightarrow$ both [partition and valuation restrictions](SCALE_CONTACT.tex) and degree-independent expansion. The pressure transfer uses the elementary separated product with the smaller cost parameter confined to the low digit. The high digit remains free. The optional repeated-sum bounds use the dual inequality and paired spectrum, which do not feed back into the selection.

