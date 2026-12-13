# Boundary density increments and signed cubic Fourier sums

11 December 2026. On a reachable low-mean host, either a boundary interval gives a density jump, or a negative cubic Fourier sum survives with the original tent. A sparse set of negatively aligned frequencies then gives a single selected phase. The argument below uses no four-term progression density theorem.

## The boundary alternative

Use the mixed host `Ω`, indicator `P`, ambient host density `w`, subset indicator `B`, relative density `a`, and `u=B−aP`. The tent `F` has rank `r=d+s`, `k=d+2s` factors, persistent Fourier mass `μ`, original radius `H=floor(a²wp/(48r log p))`, and `σ=p^(−1/2)`. All averages here include `h=0`. Let `∂Ω` be the portion of the host lost by eroding each interval by `12H` at each end. Write `b=|∂Ω|/p` and `d_A=|A∩∂Ω|/p`. Let `Y` be the signed cubic sum with its fourth host indicator removed from each of the four placements,

    Y = Σ_(|S|=3) E_(x,h) F(x,h) ∏_(i∈S)u(x+ih).

For the original cubic residual `R₃` one has

    |Y−R₃/a| ≤ 4[(μ+σ)(d_A+a b)+1/p].                      (1)

Indeed, fix any occupied slot index `i∈S` (a slot carrying `u`). The difference vanishes unless `x+ih∈∂Ω`, since an interior anchor and `F>0` keep the fourth point inside `Ω`. Bound the other two factors by one. On `∂Ω`, `|u|≤B+aP` and `|u|≤1`. The anchored tent degree is `μ+R_i(v)+E_i(v)` with `R_i≥0`, `E_v R_i≤1/p` and `|E_i|≤σ`. Integrating against `|u|1_(∂Ω)` gives one quarter of (1). [Anchored tent degree, (M6)](MIXED_QUADRATIC_TERMINAL_20261016.md)

The boundary is covered by at most `2r` subhosts, each formed by replacing one defining interval by one of its two end segments of length at most `12H`. Count overlaps in the sum of sizes. Each linear coordinate has one preimage per value and each genuine quadratic has at most two, hence

    Σ_j |Ω_j|/p ≤ 24kH/p ≤ a²w/log p.                        (2)

If `d_A>a³w/16`, some one of those actual mixed subhosts satisfies both

    |A∩Ω_j|/|Ω_j| ≥ a log p/32,       |Ω_j|/|Ω| ≥ a³/(64r).   (3)

The occupied mass in the union of the segments of density below `a log p/32` is at most the sum of their occupied masses, which by (2) is at most `a³w/32`. Every other occupied boundary point belongs to a high-density segment. The sum of the occupied masses of the high-density segments therefore exceeds `a³w/32`, so one high-density segment has occupied mass greater than `a³w/(64r)`. Its total mass is at least its occupied mass. Repetition and overlap preserve these inequalities, and clipped end segments of short or wrapped intervals are still circular intervals. The rank does not increase. On successive reachable hosts `r,log(1/w)=o(sqrt(log p))` with `a≥ε/(2log|Ω|)`, (3) places relative density at least `ε/64` on a subhost which remains reachable. Its extra log size cost is at most `log(64r/a³)=O_ε(loglog p)`. Thus both the child rank and the child log inverse density of the host remain `o(sqrt(log p))`, which implies T5 there for large `p`. On a general finite T5 input the same proof preserves T5 if its slack is at least `r log(64r/a³)`; a possibly saturated T5 inequality alone gives no such guarantee.

Suppose `m≤2a³T/w`, `|R₁|=o(a⁴T)`, `R₂≥−o(a⁴T)` in this reachable regime. The exact completion balance, including the diagonal, gives

    −R₃/a ≥ 2a³T − 3|R₁|/a − 2 max(−R₂,0)/a − 4aw/p.

Here `T∼wμ`, `μ=p^(−o(1))` and `w=p^(−o(1))`. If `d_A≤a³w/16`, then (1) and (2) give `−Y≥(7/4−o(1))a³wμ`. In particular `−Y≥a³wμ` for all sufficiently large instances on any such sequence. This removes the original-radius boundary loss in the [October cubic bound](O2_QUANTIFIERS_CUBIC_BOUND_20261017.md) by allowing the same-rank density increment (3) as the other outcome. It preserves the weight in the measured completion count.

## Signed frequency selection with the original mixed tent

For each field element pair `(c,z)`, define `Q(c,z)=E_v u(v)e_p(−cv²−zv)`, with `U=E u²=wa(1−a)>0` and `δ=max |Q(c,z)|/w`. The constant mode vanishes. Use the positive Fourier expansion `F=Σ_ω λ_ω e_p(2Cxh+Nh²+βh)`, with `ω=(C,N,β)` and `Σ λ=1`. For a slot triple `S={i,j,k}` in increasing order, let `d=(j−k,k−i,i−j)`. Choose curvatures `γ_l` solving `Σγ_l=0, Σlγ_l=C, Σl²γ_l=N`, and shifts `θ_l` solving `Σθ_l=0, Σlθ_l=β`. For `t∈F_p` put

    V_(S,ω,t) = ∏_(l∈S) Q(−γ_l,d_l t−θ_l).

Expanding the three chirp-modulated functions in linear characters gives `Y=Σ_(S,ω,t) λ_ω Re V_(S,ω,t)`. Orthogonality leaves precisely the one-parameter line of frequencies `d_l t`. These identities use the unrestricted field sum furnished by (1). The single-curvature Parseval identity is `Σ_z |Q(c,z)|²=U` for every `c`. [Cubic phase absorption](O2_QUANTIFIERS_CUBIC_BOUND_20261017.md)

Take any known `D>0` with `−Y≥D` and set `τ=D/(24U)`. For each `(S,ω)` count those `t` with all three coefficient magnitudes at least `τ` and `Re V<0`. Let `N₋` be the sum of these counts over `S,ω`, weighted by `λ_ω`. This is a weighted count of signed frequency triples, with multiplicities. The following finite alternatives hold:

    N₋>0,        δ ≥ (D/(2w³ N₋))^(1/3).                      (4)

For a specified factor smaller than `τ`, the sum of absolute products along the line is at most `τU` by Cauchy–Schwarz on the two remaining factors, since each `d_l` is nonzero. Summing over the three factors, four triples and the probability weights costs at most `12τU=D/2`. At least `D/2` of negative real mass remains among the counted triples. Each contributes magnitude at most `(wδ)³`. This proves (4). Bounding `N₋` above by counting all triples with the three magnitude cutoffs drops the need to measure phases at the price of a weaker estimate.

For a prescribed positive function `Φ(a)` and `D=a³wμ` in the small-boundary branch, it suffices to show

    N₋ ≤ μ/(2w² a^(3/2) Φ(a)³)

in order to select a phase of correlation `δ≥a^(3/2)Φ(a)`. This is an independently checkable support and sign condition. It does not assert that every sparse arithmetic set has a sparse Fourier spectrum. If the condition fails, the deficit requires many negatively aligned triples at coefficients at least `a²μ/[24(1−a)]`.

On the unweighted full field one may take `D=2a³−4a/p` when `m≤2a³` since `T=w=1` and `R₁=R₂=0`. Here all selected phases are linear. If `pa²≥4`, choosing the weaker `D=a³` gives the sufficient threshold `N₋≤1/(2a^(3/2)Φ(a)³)`. In the genuine mixed case the factors `μ` and `w²` remain in the threshold. Dense aligned frequency triples in the small-boundary branch remain the unclosed case.

## Reducing the count to additive triples of chirps

Let `Σ={α=(c,z)∈F_p²: |Q(α)|≥τ}`. For each ordered pair `α₁,α₂∈Σ` form `α₃=−α₁−α₂`. Retain it if `α₃∈Σ` and `Re[Q(α₁)Q(α₂)Q(α₃)]<0`. Denote the number of retained ordered pairs by `J₋`. It is the same set of pairs for each of the four slot triples. Then

    N₋ = Σ_(retained pairs) Σ_(S={i,j,k}) λ(−Σ_l l c_l, −Σ_l l²c_l, −Σ_l l z_l)
       ≤ 4 μ J₋.                                             (5)

In this display assign the three chirps in order to `i<j<k`. Indeed their curvatures and frequencies sum separately to zero. The definitions preceding (4) give exactly the displayed `C,N,β`. Conversely, each triple of zero-sum curvatures solves the unique Vandermonde system for its `C,N`; having recovered `β`, the zero-sum frequencies form the corresponding one-dimensional line for a unique `t`. This proves the exact formula with every multiplicity, including repeated chirps. For the inequality, the tent-mode weights are the Fourier coefficients of the following nonnegative function on three independent residue variables:

    G(v,y,z) = ∏_i f(ξ_i v) ∏_j f(c_j y+b_j v) f(c_j z).

Expanding the factors shows that its coefficient at `(β,C,N)` is `λ(C,N,β)` and its zero coefficient is `μ`. Positivity of `G` gives `λ≤μ` even for dependent and repeated generators; the positive expansion gives `λ≥0`. [Tent coefficients](MIXED_QUADRATIC_TERMINAL_20261016.md)

In the original small-boundary branch, (4) and (5) yield the sufficient condition

    J₋ ≤ 1/(8w² a^(3/2) Φ(a)³)   ⇒   δ ≥ a^(3/2) Φ(a).

The explicit factor `μ` cancels from this threshold. The cutoff `τ=a²μ/[24(1−a)]` still depends on `μ`. For pure linear tents the only contributing triples have all curvatures zero, since the original modes have `C=N=0`. In that case it suffices to count triangles in the one-dimensional linear spectrum. For mixed tents the exact weight in (5) can discard triangles whose three curvatures correspond to a mode of zero weight.

There is a finite size guarantee for the count. The parabola fourth-moment identity gives `Σ_α |Q(α)|⁴ = 2U²−E_p|u|⁴/p`, hence `|Σ|≤2U²/τ⁴`. A stronger bound comes from comparing the curvatures. Distinct unit chirps are orthogonal within one curvature and have inner products of magnitude `σ=p^(−1/2)` at different curvatures. The normalized Gauss sum gives this last value. For any `m` such chirps the Gram matrix has operator norm at most `1+(m−1)σ`, by Cauchy–Schwarz on its off-diagonal quadratic form. The analysis operator therefore obeys `Σ_(α∈Σ)|Q(α)|²≤U[1+(|Σ|−1)σ]`. When `τ²>Uσ`,

    |Σ| ≤ (1−σ)U/(τ²−Uσ).

For the prescribed cutoff in the reachable regime, `τ≥p^(−o(1))` and `U≤1`. Hence `|Σ|≤(1+o(1))U/τ²=p^o(1)` as an upper bound. This improvement applies simultaneously across the curvatures. [Cross-curvature Gauss estimate](CR26_CANONICAL_CEILING_20261211.md)

Once this list, its coefficient values and a tent-weight lookup are available, (5) uses at most `4|Σ|²` such lookups and a quadratic number of field operations. This count excludes the cost of finding the list and preparing the weights. The moment bound alone does not establish the triangle-count threshold. [Chirp fourth moment](CR26_CANONICAL_CEILING_20261211.md)

## What the signed count and Gram bounds alone can miss

There are bounded real fields on the original tent for which the negative deficit has the full required size and the maximum chirp coefficient is only `O(a²)`. These fields have the mean and variance of centered indicators. The missing condition is pointwise Booleanity. Their completion statistic below is a signed-function statistic, not a count of progressions in a subset.

For all sufficiently large primes `p`, take a rank-one full interval `Ω=F_p` with generator one, `a=1/(64 log p)`, `U=a(1−a)`, the prescribed `H=floor(a²p/(48log p))`, and `μ=(H+1)/p`. This presentation satisfies T5 and the density lower bound, for example with `ε=1/64`. Its tent has Fourier coefficients `λ_b=|Σ_(x=0)^H e_p(bx)|²/[p(H+1)]`, `λ_0=μ`. Write

    M=floor((1−a)/(36a³)),   κ=sqrt(U/(4M)) ∼ 3a²,
    s_j=100M³+(4M²+1)j+j²,   1≤j≤M.

All frequencies below are ordinary integers of size `O(M³)=O((log p)^9)`. For sufficiently large `p` the triple relations and all relevant small multiples have no wraparound. The only zero-sum triples from `±s_j,±2s_j` are permutations of `(s_j,s_j,−2s_j)` and their negatives. In fact the common offset `100M³` forces the three integer coefficients, each in `{±1,±2}`, to sum to zero, since their remaining terms have absolute total at most `36M³`. Two coefficients must be equal units with the remaining one their negative double. In `s_i+s_j=2s_l`, the quadratic-digit discrepancy has magnitude at most `2M²`, so the linear digits give `i+j=2l`. The equality of the squared digits gives `i=j=l`.

Choose phases `θ_j`. Set the normalized linear Fourier coefficients of a real function `u` to `κ exp(iθ_j)` at `s_j`, `−κ exp(2iθ_j)` at `2s_j`, their conjugates at negative frequencies, and zero elsewhere. Then `E u=0`, `E u²=U`, and every nonvanishing additive triple product is exactly `−κ³`. At every nonzero curvature the Gauss bound gives `|Q(c,z)|≤4Mκ/sqrt(p)=o(κ)`, hence the maximal chirp correlation is `κ`. One can choose the phases with `|u|≤1` everywhere. With independent uniform phases, each pointwise block is independent, centered and in `[−4κ,4κ]`. Hoeffding and the union bound give probability at most `2p exp(−1/(8U))<1` that any point exceeds one in absolute value.

For each block, there are six ordered additive triples at each of four slot choices. Exactly four of these 24 contributions have step frequency `b=0`: the two signs at each of the two consecutive slot triples with the doubled coefficient at the middle. Each remaining `b` is a nonzero bounded integer multiple of `s_j`. The geometric-sum bound gives `λ_b/μ≤1/(4μ² |b|_p²)`. Set `η=1/(4μ²s_1²)=O(a¹²)`. Thus

    κ U μ ≤ −Y ≤ (1+5η)κ U μ,      N₋ ≥ 4M μ.

The count bound holds for the prescribed threshold `τ=a³μ/(24U)<κ`. Thus `−Y∼3a³μ`, while `N₋/(μ a^(−3/2))→∞` and `κ/a^(3/2)→0`. Even the purely collinear, zero-step-frequency triangles already violate the sufficient count bound. The fourth moments, Gram inequalities and true Fourier relations all hold, since this is an actual real function.

There is also a positive total signed completion statistic. For `B=a+u`, the sum of its four tent-weighted triple averages is `4a³μ+2a Σ_(i<j)E F u_i u_j+Y`. Each pair term is between `0` and `Uμη`: after the `x` average its coefficients are `|û(t)|²λ_((i−j)t)` on the same support. Since `η=o(a)`, the total is `(1+o(1))a³μ`. Omitting `h=0` changes this by `O(1/p)` for the bounded realization. This lies strictly between zero and `2a³μ` for sufficiently large `p`. The signed field also illustrates the exact pointwise obstruction to Booleanity: an indicator of mean `a<1/2` would satisfy `E u³=U(1−2a)>0`, while summing its six negative Fourier triples per block here gives `E u³=−6Mκ³<0`.

## A restriction estimate on each frequency line for genuine indicators

A set `Λ⊂F_p` is dissociated if `Σ_(s∈Λ) ε_s s=0` with `ε_s∈{−1,0,1}` forces all coefficients to vanish. A translate of a dissociated set will also be allowed as a set of line parameters. For each slot triple `S` and tent mode `ω`, cover its negatively aligned parameters counted in (4) by `K_(S,ω)` such translates. Put `K_tot=Σ_(S,ω) λ_ω K_(S,ω)`, allowing zero on empty lines. No bound on the number of triangles containing any individual chirp is assumed. Write `ρ=E|u|=2wa(1−a)`. Then

    δ ≥ D / [128 w ρ² log(e/ρ) K_tot].                       (6)

**Restricted energy.** For any `0≤g≤1` of mean `m>0`, let `ν=g/m`. For `s∈Λ` choose a unit scalar `v_s` so that `Re E_ν v_s e_p(sx)=|ĝ(s)|/m`, and take `t_s=|ĝ(s)|/(2m)≤1/2`. Write `f=Σ_s t_s Re(v_s e_p(sx))`. The inequality `exp(y)≤(1+y)exp(y²)` for `|y|≤1/2` and dissociation give `E exp(f)≤exp(Σ_s t_s²)`: expanding `∏_s [1+t_s Re(v_s e_p(sx))]`, only the constant term has average different from zero. Jensen applied under `ν` to `exp(f)/ν` on its support gives `E_ν f≤E_ν log ν+log E exp(f)`. Since `ν≤1/m`, this yields `Σ_(s∈Λ)|ĝ(s)|²≤4m² log(1/m)`. The zero function has zero restricted energy. This is the Riesz-product proof of the dissociated-spectrum estimate.

For a signed or complex function bounded by one and with `L¹` norm at most `ρ≤1`, split its real and imaginary parts into positive and negative pieces, each of mean at most `ρ`. The function `m²log(e/m)` increases on `[0,1]`. The triangle inequality of the four restricted `ℓ²` vectors therefore gives restricted energy at most `64ρ²log(e/ρ)`. For any translated/dilated packet of line parameters, the master formula preceding (4) makes each coordinate frequency a translate of a nonzero dilate of `Λ`. Absorb the linear shift and curvature into a unit-modulus modulation of `u`, and use that a nonzero dilate preserves dissociation. Thus this restricted energy bound applies separately to both unfactored coefficients along the packet, with their actual curvatures. Factoring out `wδ` from the third coefficient and using Cauchy–Schwarz bounds the absolute contribution of one packet. Summing the covers with multiplicity costs `K_tot`. At least `D/2` of adverse real mass remains by (4), proving (6).

In the mixed case (6) gives `δ≥a μ/[512 w² log(e/(wa)) K_tot]` under `D=a³wμ`. Thus it is sufficient that `K_tot/μ=o(1/[w² sqrt(a) log(e/(wa))])` along a small-density sequence. Sets of line parameters can overlap, and distinct tent modes can have different coverings. If only a few lines contribute, one may bound `K_tot/μ` by the sum of their packet counts using `λ_ω≤μ`. A logarithmic-density conclusion for all mixed tents would still require control of this quantity.

For the unweighted full group the collinear parameters have no frequency shift and all curvatures are zero. Suppose the negative parameters on each of the four lines can be covered by `K` dissociated sets themselves. Here `û(z)=B̂(z)` at `z≠0`; every contributing parameter is nonzero. Use the positive-function restricted energy bound `4a² log(1/a)` for `B`, avoiding the four-way splitting. If `D=a³` is available, the maximal **linear** coefficient is at least

    a/[32 K log(1/a)].                                       (7)

In particular `K=o(1/[sqrt(a) log(1/a)])` suffices for a supercritical phase. The estimate controls the joint energy of all parameters in a packet through Boolean positivity, even when individual coefficients recur on other lines. The real signed obstruction above lacks this positivity.

The verifier checks exact boundary comparisons and reconstructs the cubic sums numerically (absolute tolerance `10⁻¹⁰`) on nine cases. Four have negative cubic sums, including a proper mixed host and the cyclic four-term-free low-mean set `{0,1,2,4,5}` modulo `13`. The verifier checks the Gram bound at distinct coefficient magnitudes on all nine cases. On the four negative cases it independently enumerates the additive pairs in (5) and checks the two weighted counts agree to absolute tolerance `10⁻⁹`. It separately checks (3) by rational bounds on a prescribed-radius interval, both with one generator and with its defining constraint repeated. The latter example has many four-term progressions and tests only the boundary mechanism. For the radial signed model the verifier counts the integer frequency relations at four packet sizes and brackets the positive completion statistic using rational arithmetic at `p=2²²⁰³−1` and `a=1/(64·1536)`. For the indicator estimate it checks a Riesz constant coefficient exactly and tests the restricted energies and a collinear packet covering numerically. [Arithmetic verifier](../../verification/scripts/verify_cubic_selection_20261211.py)
