# Independent check of the paired-slot descent

14 Dec 2026 UTC, private working audit. The preliminary source is
'../../notes/paired-slots.md' through its 14:54 clean form, together
with the parent's optimized tree proposal at 14:57. This file records
my independent derivation and the checks needed when reviewing the
full source. In all comparisons constants may depend on fixed k.

## Starting estimates

Let Ω be the circle or the dual of a cycle of size P≥2N−1 with
probability Haar area denoted by vertical bars. A base probability μ
has support in [0,N). Use Γ_a={|μ̂|≥exp(−a)}, m(a)=log(N|Γ_a|),
and J≥1 from SPARSE_MIXING. Let h be entropy relative to Haar and
h_N=log N+h for a scalar. The only mathematical inputs needed after
Parseval and the derivative bound are the following.

* For T⊂Γ_a, r=1_T*1_{−T}, one has
  ∫√r ≥ exp(−C(J+a)) √N |T|². This is the weighted inequality
  in spectrum_energy.tex with weight √r+ε, sending ε to zero.
  Dominance r/(√r+ε)≤√r handles the limit, including r=0.
* For bounded joint density of U,X with U supported on Γ_b,
  h_N(X)≤C(J+b)+2I(X;U)+2I(X;U−X).
  This is equation sb:info in spectral_bridge.tex.
* Variables used below can be conditioned on arbitrary additional
  scalar outputs W with bounded joint densities for (U,X,W).
  For almost every W with positive density, (U,X) has bounded
  conditional density, possibly with a bound depending on W. Apply
  the preceding estimate there, then integrate. The necessary
  entropy differences are finite by boundedness of the initial
  marginals and joint laws. If b itself is random with finite mean,
  also condition on T=⌈b⌉. Deconditioning costs at most 5H(T)
  by the mutual information chain rule. Relative entropy against
  the geometric masses 2^(−1−l) shows H(T)≤(1+ET)log 2.

## Thickening and choice of triples

Use a partition into cells with diameter at most exp(−a)/(100N),
consisting of equal intervals on the circle. On the cycle use
singleton cells when the mesh is coarser, and otherwise contiguous
runs of comparable sizes. More explicitly with H=⌈100N exp(a)⌉,
if P≥H use H consecutive cells of sizes ⌊P/H⌋ or ⌈P/H⌉, hence
diameter <1/H and area between 1/(2H) and 2/H. For P<H take singletons.
The union G of cells touching Γ_a lies inside Γ_{a+1} by the
2πN Lipschitz bound on μ̂. If ν=|G|>0 then M=log(Nν)≥m(a) and
|G−G|≤C N exp(a) ν². Indeed, if P≥H or Ω is the circle, there
are at most 2Hν cells, and each ordered pair has a difference
set of area at most 4/H. If P<H the bound follows by counting
at most (Pν)² differences of area 1/P each. The original draft
needed this estimate on the continuous group. Lower bounds for ∫√r
alone give no direct mass estimate at the desired scale.

Take X,A uniform independently on G,−G, respectively. Then
Pr(X+A∈Γ_b)≥c exp(−2a) for b=2a+3. Expand the second moment of
the phase-corrected average over G as in sb:event, keeping a
reflected summand since G need not be symmetric. The mean of the
Fourier modulus is at least exp(−2a−2), enough by subtraction.
Thus T_v=G∩(Γ_b−v) has area at least exp(−C(1+a))ν for v in
a subset V of −G of area at least exp(−C(1+a))ν.

Put K=C(J+a), sufficiently large independently of the tree size.
Write r_v=1_{T_v}*1_{−T_v}. Then ∫√r_v≥exp(−K)√N ν². Remove
the part with r_v>exp(4K)/N. Its square-root integral is at
most exp(−2K)√N ν² since ∫r_v≤ν². By Cauchy on G−G the remaining
pair mass is at least exp(−C'K)ν². Thus a number ρ=exp(−C''K)
can be chosen so that |V|≥ρν and for each v∈V the pairs
z=(x,x′)∈T_v² with r_v(x−x′)≤exp(4K)/N occupy area ≥ρν².
Write S_z⊂V for the set of v compatible this way with z. The
sets and fiber integrals here are measurable by Fubini on
compact metric groups using the Borel integral representatives.


## The optimized common law

Write φ(s)=|μ̂(s)|², the transform of the probability λ=μ*μ̃.
Sample 2n inputs uniform on V, n=2^r, and pair them in order.
In a binary tree on these 2n inputs, use alternating signs +,−
to define B_I at each internal node. A node of level j=0,…,r
has 2^(j+1) inputs. Let Q be the law tilted by the product of
φ(B_I) over all internal nodes.

For nonnegative real f_i on the input space define R_I(y) as
the unnormalized integral restricted to the subtree I of the
product tilt there, times the product of f_i at the input
leaves and the character e(y B_I). At a singleton use its
signed input for B_I. At every internal split I=L∪R,
R_I(y)=∫R_L(y+z) R_R(y+z)dλ(z).
Use R_I[f] for the expression with every f_i=f. Then
R_I[f](y)=∫|R_L[f](y+z)|²dλ(z) for every internal I.
At the first split this follows by leaf conjugacy, and above
it by nonnegative real responses and identical child shapes.
Consequently, pointwise in y,
|R_I(y)|≤∏_{i∈I}|R_I[f_i](y)|^(1/|I|).
Indeed apply the two child bounds, then take Hölder in λ with
|I| equal exponents. At the root and y=0 this proves
Q(all inputs in S)≥Q(first input in S)^(2n)
using one marked indicator and the rest constant. The argument
does not assume uniform one-input marginals of Q.

Let Q_j be the normalized tilted law on one level-j subtree,
Q_{−1} uniform on V. The normalizer relative to two independent
Q_{j−1} children is z_j=E φ(B_I). Each z_j≥exp(−C2^j K).
For j=0, averaging in v and then x shows there is an x such
that E_{A∈V} φ(x+A)≥ρ exp(−2b). Cauchy over λ gives the square
of this lower bound for E φ(A−A′). After tilting, the mean of
φ is at least its unweighted mean. Each B_I has symmetric law
by swapping A,A′ in every input pair, so its transform is real.
For identical independent children the mean of φ on their sum
is at least the square of the child mean by Jensen over λ.
This proves z_j≥z_{j−1}².

Take w(z)=Q(first input in S_z). Then ∫_{G²}w≥ρν² since the
first input lies in V. The set Z₀={z∈G²:w(z)≥ρ/2} has area
≥ρν²/2. Let Z=(X,X′) be uniform there and D=X−X′. Its density
on G² is bounded by 4 w(z)/(ρ²ν²). Therefore for any measurable
set H of differences, Fubini gives
Pr(D∈H)≤4 exp(4K)|H|/(ρ² N ν²),
by integrating the pointwise multiplicity cutoff against the
first-input marginal. In particular h_N(D)≥2M−O(K). Conditional
on Z, sample the inputs from Q conditioned on all lying in S_Z.
Call the joint law P*. Its conditional normalization factor
is at most (2/ρ)^(2n) by the root inequality. All joint densities
are bounded for fixed n, including those of (D,B_L,W) where
W=D+B_L+B_R, by Haar-preserving changes of coordinates using
one free input in each difference and one in Z.


## Relative entropies by levels

For 0≤j≤r, compare P* with
T_j=P_Z ⊗ Q_{j−1}^{⊗(2n/2^j)}. Dropping factors above the cutoff
and taking logarithms gives
D(P*∥T_j)+E∑_{level I≥j} −log φ(B_I)
  ≤2n log(2/ρ)+∑_{l=j}^r (n/2^l) log(1/z_l)
  ≤C n(r−j+2)K.
All logarithms in the expectation are integrable because the
density is proportional to the product including those factors.
The probability-zero sets where a factor vanishes can be omitted.
For one fixed level j≥1, let I=L∪R run over its nodes. Then
∑_I I(B_L;D,B_R)≤D(P*∥T_j), and the same with L,R swapped.
Indeed first disintegrate with respect to Z, drop the nonnegative
correlations between different node pairs given Z, and expand
each remaining conditional divergence by first taking the right
child then the left. The bound includes I(inputs_L;Z,inputs_R)
and data processing suffices. The total expected costs −log φ(B_L)
are bounded using T_{j−1} rather than T_j, which changes r−j+2 to
r−j+3. This is why the optimized proof costs only a summable
factor in the distance from the top.

For each leaf pair let R_i denote the divergence of P* on
(Z,A_i,A′_i) against the product of P_Z and two independent
uniform V inputs. Then ∑R_i≤D(P*∥T_0), and
I(D;D+B_i)≤I(Z;X+A_i,X′+A′_i)≤2(m(b)−M)+O(K)+R_i.
The first inequality follows by taking differences. To check
the second, the output has area at most |Γ_b|² and conditional
entropy given Z equal to 2log|V|−R_i by translation invariance.

## Chain identities at every node

Write W_I=D+B_I, Δ_I=h_N(D|W_I), i_I=I(D;W_I). At I=L∪R
the side information W_I and the slot −D in sb:info yield
Δ_I≤C(J+1+E[−log φ(B_L)])+2I(D;B_L|W_I)+2I(D;D+B_L|W_I).
For the first conditional information term,
I(D;B_L|W_I)=I(D;B_L,D+B_R)−i_I
≤i_R−i_I+I(B_L;D,B_R).
Here I(D;B_L|D+B_R)≤I(B_L;D,D+B_R)=I(B_L;D,B_R).
For the second conditional information term swap L,R and use
W_I−(D+B_L)=B_R. As i_R−i_I=Δ_I−Δ_R, this gives
3Δ_I≥2Δ_L+2Δ_R−C(K+E[−log φ(B_L)]+I(B_L;D,B_R)+I(B_R;D,B_L)).
No positivity of differential conditional entropies was used.

Let d_j average the Δ_I over level j. We conclude
d_{j−1}≤(3/4)d_j+CK 2^j(r−j+3).
As ∑_{j=1}^r (3/4)^(j−1) 2^j(r−j+3)≤C(3/2)^r, we have
d_0≤q h_N(D)+O(K(3/2)^r), q=(3/4)^r.
The leaf inequality gives d_0≥h_N(D)−2(m(b)−M)−O((r+1)K).
Use the lower bound for h_N(D) with coefficient (1−q) and
(r+1)≤C(3/2)^r to obtain
(2−q)m(a)≤(2−q)M≤m(b)+C K(3/2)^r.
In particular an upper bound on h_N(D) is unnecessary even for
the continuous group.


## Comparison with the full paper, 15:04 UTC

Reviewed all 414 lines of ../../PAIRED_SPECTRUM.tex,
SHA-256 b0f7003a6ab7089f3fef98f0a0d13ca3bdd85e3c16916aac8048ca3836d48c75.
The proof agrees with the preceding independent calculations.
In particular its 3H(R) allowance in ps:cond is sufficient since R
is measurable in U, so I(D;U|W,R)≤I(D;U|W). The common divergence
c_I bounds both residuals in the chain equations. The claim
∑c_I≤R_j follows by applying the conditional product inequality
before grouping and then comparing each induced product reference
with the product of the three correct marginals. Multiplying the
R_j right side by an absolute factor absorbs the +1 difference
between its r−j+1 and the r−j+2 in the independent calculation.

For the horizon optimization, choosing the minimal positive r_i
with (4/3)^{r_i}≥min(i²,j) gives ∑q_i≤∑i^(−2)+1 uniformly.
The reciprocal products are thus O(2^−v) uniformly in the horizon
and partial length v. The expressions (3/2)^{r_i} are bounded
both by O(i^{2κ−2}) and O(j^{κ−1}), yielding the claimed charges
for J and a separately. At 0<a<1, choosing the least positive
even t≥1/a gives 2≤2ta<6. At a=0 continuity from above for the
finite Haar measure controls also a possible null level.

For mixtures, the physical atom bound need only be used on
the original components. Convexity of absolute moments and
Hölder pass the conclusion to mixtures before estimating their
levels. The P=2N+1 pointwise argument uses pf:char on a fixed
positive fraction of the summands. The prime case absorbs the
remaining O_k(J) by an additive exp(C_k J) summands since the
character gap there is exp(−O_k(J)). For bounded average degree
at size ≳r the same criterion has J=O_k(1) with dependence on
the fraction and degree bound. The mixed collision comparison
has the correct normalization by |Y|² |B|.

I found no remaining mathematical gap under the hypotheses and
prior estimates above. This review is an internal human-readable
audit, not a complete formalization.


## Exact small checks

check_paired.py removes logarithms from the entropy comparisons
by exponentiating integer multiples of the information identities.
On cyclic groups of orders two through five it checks 894 chain
identities and 447 implications of the entropy descent. On order
four it compares 5,440 marked response inequalities and 3,760
pointwise Hölder bounds after squaring Fourier magnitudes, as
well as 4,500 partial normalizer formulas, 1,200 child bounds
and 1,200 one-pair Jensen tests. It also checks 228 arbitrary
weighted fiber selections and 42,848 grid-cell pairs. A first
scratch check on geometric charges conjectured the constant 16.
At horizon 24 the charge is about 17.565, refuting that trial
constant. The valid uniform bound is at most 39 by
(3/2)^{r_i}≤(3/2)i^3 and ∑i³/2^i=26. The manuscript uses only
a big-O bound. The revised exact tests passed 256 schedules and
128 depths in paired.json.

