# Independent audit of the convolution argument

14 December 2026, 13:07 UTC. Private. The audited file is
../../POWER_FLATTENING.tex, SHA-256 e732eac42fa0d0194af734c9f02629b6f8fe063f79a40f194a85331ceffd19ec.
No unresolved mathematical error found in this version. This is a written
audit, not a complete formal verification.

## The variation and mixed estimate

* Page notation uses unnormalized counting norms and probability masses. The
  quantities obey sum f = sum f² = m even for nonuniform p. The energy identity
  for sums and differences is a bijective regrouping of ordered quadruples
  and works in every abelian group, including one with 2-torsion. The derivative
  is 4 q_h even at a repeated-coordinate quadruple, by the polynomial product rule.
* The unweighted sum over v in ω is essential. The summand of V at x,y summed
  in c is exactly m f(x)² f(y), when ω is positive, and zero if it vanishes.
  Costs of zero denominators therefore do not arise. The sum of f(c)b_c
  is m^{-2} times the retained f q_f mass. The fourth moment selection applies
  despite the base measure having infinite total mass, since supports are finite.
  Interpolation sum f^{4/3} ≤ (sum f)^{2/3} (sum f²)^{1/3} = m has the right sign.
* A feasible minimizer is ensured by taking half of h_c before minimizing.
  Variation between any positive coordinate and any unsaturated one is feasible
  with sufficiently small positive step. Averaging gives q_h ≥ Q/B on residual
  support. Its comparison with q_f requires only the support inclusion in U and
  gives Q ≥ α(b/4)^4 m³.
* At the first test at most B/4 of the u mass is lost. The integral of p(S_z)
  is the retained u mass divided by m. Levels of p-mass ≥ b/4 contribute
  ≥ b/8, including b=1. The path map to triples of labels is injective even
  with coincident positions, and the reciprocal-weight Cauchy estimate gives
  W ≥ m Q² z/(4 B V). Integrating the per-sum level bound is valid even if a
  sum has many witnesses. In the final ratio 32 times (1/2) times 4^8 equals
  2^20. The exponent is α^{2−4−1} = α^{-3}.
* The earlier scratch note with a single cutoff only yields coefficient 4 in
  the transfer, because its size estimate lacks the p(S) factor. This was
  corrected with the level integral above. No residual dependence on a positive
  lower bound for point probabilities is needed.

## Extraction in the cyclic group and the interval

* The random bin argument uses independent Haar slope and phase, giving
  independence for distinct sites even at nonunit integer differences. Given
  the middle-site residue, the slope remains uniform. The modular difference
  belongs to a half-open interval of length 2, so marking costs at most 2/s
  per center and possible sum. The collision bound is < |T|/10 and marking
  ≤ 2|T|/5. False progressions of length k ≥ 3 have a consecutive erroneous
  triple except when the original distinct sites already form a progression.
* In the digit construction, each order-(D+1) difference has magnitude at most
  2^{D+1}(u−1) within one digit. Hence modular vanishing gives genuine
  vanishing, allowing induction on the digits. The squared-height polynomial
  has degree twice the largest varying degree, by nonnegative leading terms.
  This is < k since 2^{s−1}< k for s=ceil(log₂ k). The case j=2 needs only
  one height. Higher j lose at most another factor 2 on passing to a translated
  admissible set of heights. Integers q for which u is too small belong to a
  bounded range depending on k. All iteration constants may depend on k.
* Convolution by a law of finite support preserves the mixture representation
  as translated components. Some component therefore captures ≥ w fraction.
  Undoing the invertible dilation preserves sumset cardinality. Cyclic
  reduction is injective on [0,2N−2], including P=2N−1. No cyclic freeness
  is inferred from a cyclic bin set.
* For D≤N/10, q=floor(N/(10D))≥1 and 10D q≤N≤20D q, valid at q=1 too.
  Product gives r_k(q)≤2e^H/w. Since γ<1 the sphere estimate first bounds
  log q by a constant times 1+H+u. Substitution then cancels log w exactly.
  If D>N/10, w≤1 already gives the required bound. No projection into an
  integer interval of length <1 is used.

## Powers and characteristic functions

* For a common mixture, the initial norm estimate follows by convexity.
  If X_{j+1}>0 then u=X_j−X_{j+1} is nonnegative, and otherwise the claimed
  recurrence holds trivially. The inductive constant M exists because both
  1−a and a^γ−a are positive, while M^γ=o(M). For 0≤Z≤1 use
  Z^{γ²}≤1. For Z≥1 use Z^{γ²}≤Z^γ. This justifies the claimed induction
  even at the transition near constant effective density. Parseval integrates
  against probability Haar measure, and Hölder with t equal exponents gives
  the heterogeneous assertion for arbitrary t. Approximation by finite
  mixtures is valid in total variation on either discrete group.
* In the four interval collections, adjacent gaps dominate both adjacent lengths,
  and in each triple of blocks the outside sum has no overlap with twice a
  middle site. Counting lengths with weights 1,1,3,1 gives the asserted linear
  combination term by term. Subadditivity supplies the inequality to 7R_12.
* After removing a maximal matching modulo q, the remaining set projects
  injectively to a free set. For each removed configuration the nonzero
  signed error d satisfies |d|/q∈{1,2,3,4,5}. Its phase error uses the
  coefficients (1,−2,1) or (1,−1), and the disjointness bound ensures some
  configuration of cost O_{k,κ}(δ). Here |A|≤r_k(N) supplies the uniform constant.
  Every q in the prescribed range is covered. The lift to (−1/8,1/8) has
  first differences of magnitude <1/4 all congruent modulo one, thus equal.
  Summing across a range of length ≫N then gives the stated O(√δ/N) distance
  to a rational v/60.
* For nontrivial v/60, every residue accounts for at most
  r_k(floor(N/2))+1 elements by translation, rescaling and subadditivity.
  Its complement has fraction at least κ−1/r_k(N). Distinct roots have
  mutual angular distance ≥2π/60, so all but at most one residue incur a fixed
  phase deficit. Lipschitz comparison forces the rational to be integral for
  sufficiently small δ. The denominator 2N+1 gives a fixed uniform gap on all
  nonzero cyclic characters. Inversion uses the unnormalized sum over characters
  after multiplication by P. The residual factors in the estimate have count
  at least 2 floor(t/4), and the term L/t^β is absorbed by ct for sufficiently
  large C when t≥C(1+L)^θ. Constants are uniform over the indicated mixtures.

## Limits

The claim concerns all N with finite k and the stated size restrictions.
For a small constant fraction of r_k(N), nontrivial periodic concentration
can prevent mixing on a composite modulus. The theorem does not imply
asymptotic uniform supersaturation at any of the scales in the user request.


# Mixed powers

14 December 2026, 13:31 UTC. Reviewed ../../MIXING_POWERS.tex,
SHA-256 0103a8e932f187efcbef1fdb9b16a44c825b996c737745c653c996b535d963b7.

* For even j, p_j has Fourier transform |μ̂|^j, so its peak and squared norm
  are H_{j/2}^{−1} and H_j^{−1} respectively. The use of positive real
  j in H_j needs neither a fractional convolution law nor infinite divisibility.
* With t+u+w=2M the retained correlation is ≥GT/2. Summing V_c costs
  exactly the full ℓ² mass of f times its ℓ¹ mass or less. Restriction to
  b_c≥GT/4 and Hölder give the required lower bound H_u(GT/4)^4 for the
  unweighted fourth moment. The capacity cap gives Q≥(BT/2)^4 H_v^3
  by the precise exponent 4(u+w)/3=2v.
* In the unnormalized ω convention the path bound loses its factor m
  and its total cost is Q(G²/H_w)². The ratio is at most
  16 V G^4/(Q H_w²). Substituting B=b/2 and the V,Q estimates cancels
  G and b, giving 16·4^8=2^20 and exactly H_M^8 in the numerator.
  With X_M>0 we have H_M<N. Also H_{w/2}≤H_M, validating the log(1/a)
  error bound. Inserting the ratio bound in the projection gives the seven
  positive moments on the right with the claimed signs, even if v>M and
  log(N/H_v) is negative.
* Rounding t,u down to even integers costs <2 in each. Thus the table
  with five lower ratios is valid at M=10^5 and for larger M. Independent
  integer arithmetic in Python verified A^1000 r^613≥10^7452 and failure
  on replacing A by A−1 in each of the five entries. The weighted sum
  multiplied by 10^4 is exactly 7,999,977,444. Also 62·1613>100000.
  The supremum contraction is valid with the forward index floor(v),
  since the total coefficient 7.0001 is strictly below 8 and all errors
  have already been absorbed. I found no unresolved error.

# Sparse consequences and affine partitions

14 December 2026, 13:31 UTC. Reviewed ../../SPARSE_MIXING.tex,
SHA-256 ab1f1faeb5d2a9863dacaaad0e1cf1059509da5ec2d82b7817103f1435bfb8ec,
and the initial note ../../notes/affine-cuts.md,
SHA-256 7f046603340520ca07dbbe5ba5dc0a11e3a2b40f0acbd1debbca8c0f3c07cf9f.

* The circle test picks each site with probability r_k(m)/(4m). A surviving
  progression has second differences of labels equal to zero, because their
  integer residues modulo 2m must have angular error strictly below 1 unit
  and their magnitudes are <2m. Its labels are therefore all equal. Two
  site images are independent so its probability is ≤p/(4m). Deleting one
  point per surviving edge costs at most p|T|/8 in expectation. The free
  thinning conclusion follows using γ<1 and log m≤O(1+h+log(1/w)+log(2+D)).
* The projection cost uses log⁺(r/n), avoiding a negative loss if n>r.
  For finite mixtures a component meets the full mass threshold, and allowing
  half the mass suffices for countable mixtures as well. On exponentiating
  the power test for the level set, 2su balances L/s^{β_*} for the chosen
  s if u≤L. Taking s=1 otherwise is valid. On a prime cycle every nonzero
  character parametrizes all roots without repetition. The no-wrap condition
  on ordinary sums and J=o(log N) allow absorption of the extra +1 in the
  arc test. The gap exponent can be enlarged enough to absorb both J and
  L/s^{β_*} uniformly at the indicated scale. In the mixed collision bound
  the normalized input law has Fourier probability b'|μ̂_B|². Jensen and
  |μ̂_B|≤1 give the displayed comparison, including the minimum with 1.
* For each fixed list of rational lines, clear denominators first, with
  the exceptional unions of torus arcs interpreted after clearing them.
  Writing y_i=x+id, B_i=b−ai gives the exact identity
  B_i y_j−B_j y_i=(j−i)(ax+bd). Zero B_i captures one vertex in a small
  arc. Nonzero coefficients have bounded multiplicative box boundary,
  after including signs. Averages over c=1,...,J suppress all off-diagonal
  terms for all but a small fraction of vertices and of independent pairs,
  by the prime-arc bound. The two endpoints of a retained edge have close
  sphere vectors by matching equal frequencies first and bounding each
  boundary vector in ℓ². The order H,J,M before the width and N is valid
  for a fixed coefficient list. Random hyperplanes give a partition into
  small cells with few crossing edges. This supplies a fixed positive
  exceptional mass depending only on the expansion data. The width of the
  arcs may depend on the finite coefficient list. It does not establish
  an atomless law or uniformity for growing rational coefficients with a
  fixed approximation width.
* For exact lines over a prime field with arbitrary slopes, repeated products
  in the multiplicative box can be handled by taking the square root of its
  pushed-forward mass. The squared norm of the weight change is at most the
  ℓ¹ difference of the masses. Many admissible simultaneous multipliers M
  are obtained by pigeonholing and taking differences. Parseval in M gives
  off-diagonal control already for a support of n arbitrary distinct labels,
  so admissibility costs may be measured against log n. A full draft is under
  development separately, outside this audit.


# Full affine argument

14 December 2026, 13:49 UTC. Reviewed ../../AFFINE_CUTS.tex at
f53f522fe06ffba94baf91dc8665211710d9888046c94b06c463f0801d04c249.
The final matching subsection has since repeated the expansion assumption
explicitly at e1aa0e2e7f8a915b763fdab685a4c0481a38951ea58fd80a8e2262dd1fac87d1.

* Grouping connected components of the surviving relation after deletion
  gives at most 2/λ+1 groups. A crossing edge for a group must meet the
  deletion. Thus matching expansion, without a bound on individual degrees,
  suffices. Deleting one site of each split surviving edge is enough here.
* A Gaussian linear form separates two unit vectors with probability θ/π.
  Concavity of sin on [0,π/2] gives θ/π≤distance/2. Markov allows both
  the quadratic pair count and the split edge count tests after choosing
  parameters in the order ρ, h, α, δ.
* Matching exponents shifted by ±1 yields ℓ¹ loss at most 4/H even if
  some factors coincide or have small order. The squared sum of unmatched
  excess coefficients on one side is at most half this bound by conservation
  of mass. The off-diagonal error is at most ζS=τ². Matching the smaller
  coefficients first therefore controls both endpoint vectors after
  normalization. Empty products and the case of all degenerate forms obey
  the same estimates.
* The exact budget first makes J(2B+1)^R ≤ n^a with a<1 and makes A
  polynomial in log n. For large n this is smaller than the prime P, and
  all nonzero multipliers l m and l(m−m′) in use are invertible. The
  simultaneous box count costs O(JSR(log S+log(1+B)+1)) in the logarithm,
  yielding at least P n^{-1/4} candidates. Parseval discards at most
  1+O(S²A³ P/n) choices. The off-diagonal second moment 2/A handles
  vertex and pair tests after Markov and union over S² labels.
* For real lines one may first pass to fixed limiting coefficients, using
  compactness after normalizing and omitting lines far from the square.
  Vanishing factors c_i of the limiting forms are handled by the marginal
  phase estimate, even if the original approximating forms were nondegenerate.
  Integer approximants p_m allow use of u+jv without taking its fractional
  part. Simultaneously approximating the finitely many products and offsets
  with one M before choosing the strip width controls every phase error.
  Frequencies p_m ξ become distinct and nonzero for large P. The open-set
  inequality for weak convergence is used with the right sign and yields
  the fixed lower mass outside countable unions, not zero line mass.
* For the last assertion, bounded degree is again required. Squares of
  the edge intersection graph have bounded degree. An extra edge in
  the union of the selected vertices would have to meet two distinct
  selected edges, since the hypergraph is simple and uniform. Changing
  one mark affects only its closed conflict neighborhood. The bounded
  differences tail is exponentially small and dominates the test counts
  including primes and all frequencies. N=n^{1+o(1)} follows from the
  elementary density lower construction under n≥η r. The fixed finite
  net and then diagonalization in J preserve a positive width per fixed J.

I found no remaining gap in the section. Finite independent checks of the
matched phases appear in check_steps.py. Further consequences are recorded
separately in intercept_entropy.tex and variance_growth.tex.


# Transport and a signed Fourier band

14 December 2026, 14:28 UTC. Reviewed ../../TRANSPORT.tex at
025f5b9449f361fd1d9fffb03810101cbf69e7a0284623e5dab4e127897ac3f9
against ../phase1/SHANNON.tex at
eab4891d8f89ab58c4c2360188909185128090670c3897f214c536e91f2f47bf,
and ../../BAND_POWERS.tex at
71adb5e459432bfea2d430deba19e172080bb1c22c4880acef35ee12b7eaf327.

* The actual class in SHANNON.tex has finite mixtures as required by
  compactness in the LP. Transposition preserves the sum law, and every
  positive entry in the symmetrized table has both dual terms tight
  before averaging. For S={x:u_x>b/2}, every sum from S+S has mass
  strictly greater than b and every pair producing the high tail meets S.
  Thus when w>0 the strict left inequality and the non-strict right
  inequality both hold. This also handles b exactly at a mass level.
  At w=0 the tail is empty. The bound at t=log(2N) implies the pointwise
  claim without any need to bound the size of the ambient group.
* Integrating the exponential stochastic upper bound gives exactly the
  exponent γ/(1−γ) in the logarithm of the normalized ℓ^a norm. At a=1
  the norm is one. The coupled entropy triangle follows under independence
  of the external noise only. None of these bounds can immediately be used
  for independent sums.
* The graph selection weight uses just one orientation of each unordered
  pair. Since the remaining table is symmetric and loop-free this gives the
  intended row means, and their shortfalls are exactly the removed table
  mass times N/B₀. Choices for distinct sums are independent. Charges to
  vertices initially above 2m cost at most the original absolute deviation
  even if another vertex caused intervening removals. Multiplying the
  original absolute deviation by three still gives <δ²nm for fixed δ and
  sufficiently large m. The growth hypothesis m→∞ is essential.
* In BAND_POWERS, g is real and bounded by one. The translate sums in the
  cost argument and the path count can use nonnegative summation even on
  ℤ. The signed average is needed only for the cutoff, where the average
  of |g| is at least that of g. The fourth moment Q is at least
  (BT/2)^4 ν exp(4u(a−Δ)), so the cost ratio is at most
  2^20 exp((8t+4u)a+4uΔ)/(H_t H_u ν³).
* The tail after ℓ>2X_m+5 sums to <1. The coefficients satisfy 4c+2d=3
  and the endpoint induction retains the full linear term with slack in
  the concave power. The denominator shift 8 covers even rounding and
  j<M throughout the induction. Exact signs for z^10000 compared with
  2^3816 and 2^3815 and for z^16170,z^16171 compared with 2^6170,2^6171
  were −,+,+,− respectively. The comparisons are in check_spectrum.py.
* I found no substantive gap. The separate proof in spectrum_energy.tex
  gives a stronger exponent by testing on the dual group first.

