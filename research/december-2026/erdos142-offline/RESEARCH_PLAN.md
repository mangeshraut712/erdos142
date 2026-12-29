# Erdős #142 research plan

**29 December 2026 · Open** · [Proof summary](FINAL_SOLUTIONS_AND_PROOFS.md) · [Full working record](ERDOS_142.md)

### Test a fixed set under fresh thinning

[Conditional reduction](../erdos142-binary-join/persistent_parent.md). Under fixed A1 failure a single bounded-degree set chosen before half-sampling captures the child optimum within o(R/L). The next question is whether its internal progressions force a larger loss uniformly. The sampling probability can be non-dyadic. Inequality (259) remains open.

### Sparse induced obstruction at a sampled rank

The [two-stage covering argument](../erdos142-binary-join/sparse_parent.md) reduces fixed A1 failure to excess of order R divided by log log n in a typical sampled parent, with maximum degree at most a fixed power of log log n. The initial interval pools must be intersected with the sample before the second counting stage. The missing comparison is to the sampled rank at this smaller degree scale, uniformly over the dyadic grid.

### Separated families forced by rank loss

The [conditional thinning argument](../erdos142-binary-join/thinning_entropy.md) converts any fixed A1 excess into an exponential lower bound for approximate covers of large free sets in a typical sampled parent, at a deterministic density selected by telescoping. The next comparison must bound pool size relative to the sampled rank with error smaller than the one-step gain. The earlier score-based containers do not establish this.

### Joint optimization on random layers

The [balanced layer argument](../erdos142-binary-join/layer_rank.md) determines all small union ranks simultaneously at a selected price. In particular free repairs of random full-block representatives typically retain only a vanishing fraction when the blocks can each contain one winner site. The gap is to control how the normalized rank declines as the number of layers grows beyond the small-union range. A telescoping identity on its own does not control this decline.

### Column choices at every fixed progression length

The [interpolation and distance bound](../erdos142-binary-join/column_repairs.md) handles arbitrary positive retained fractions for each fixed k without AG.2. Independent uniform representatives typically require a linear number of replacements to recover low degree. Coordinated choices remain possible. For k above three the obstruction involves several simultaneous insertions, with the original endpoints retained.

### Midpoint abundance after heavier deletions

The [rough modulus argument](../erdos142-binary-join/midpoint_abundance.md) handles every positive retained fraction, even certain vanishing fractions. Each resulting hole has many disjoint pairs of retained endpoints. The proof uses a price with a bounded score ratio. The missing step is forcing contact between these holes and a repair or a comparison set large enough to bound the score excess.

### Low-cost insertions under isometries

The [two-copy inequality](../erdos142-binary-join/isometry_insertions.md) improves the deletion threshold to any fixed fraction below one half at a new selected price. It gives a positive fraction of all interval sites with large insertion cost and is uniform over deletions. The weighted form also compares different sources. The outstanding issue is coupling this to sites that an actual repair must use.

### Balanced insertion witnesses

The [degree-capped selection](../erdos142-binary-join/balanced_insertions.md) gives simultaneous resilience to deletions and pair payments and avoids every pair in an original progression. It controls many candidate holes per surviving root, but a repair selecting a single low-weight option can evade the aggregate estimate. Test whether these witnesses can be coupled to necessary moves in a rank repair.

### Insertion gap at a pair of comparable scores

The [price selection and column argument](../erdos142-binary-join/insertion_gap.md) forces many distinct holes with insertion degrees exponentially larger in the square root of log log n than the occupied degree cap. It applies to genuine triple score maximizers, including any selected with fixed excess. Investigate whether their ordinary edges and these completing pairs can coexist under near-optimality at the higher price. For (259), the local lower bound already rules out a gain from rounding constants alone under B1.

### Upper bound on unchanged rows

The [common threshold and pair ordering](../erdos142-binary-join/nested_cover.md) give an upper bound for the triple case with coefficients one for caps, three for sites and 89/35 for pairs. The more precise residual expression rewards shared payments. A strict test needs actual feasible prices on genuine optimizers. DZ still permits a smaller fractional saving when enlarging the common deletion.

### Quadratic bound for distant pairs

The [three-role count](../erdos142-binary-join/outer_quadratic.md) improves the distance penalty from cubic to quadratic, and improves the noninterior fraction for cubic weights to 10/27. The short cycles of DO.1 prevent a direct extension to every distance. The remaining gaps include the boundary and the local payments.

### The outer row of a three-use pair

The [weighted inequality](../erdos142-binary-join/outer_growth.md) bounds how much a pair-only cover can rely on distant pairs used three times away from the list boundary. The unknowns are the weight on short pairs, the boundary terms, and local payments on the forced rows. This lower-bound argument does not supply the upper estimate required by (259).

### Fractional saturation at the integral threshold

The [bounded-degree selection](../erdos142-binary-join/cap_degree.md) lowers the fractional sufficient threshold to three times the cap for triples. Use the improved constant in the fixed-pivot results. A sharp five-site example shows why further improvement of this general lower bound needs additional structure. The required upper bound for exact optimizers is still missing.

### Half-list saturation at the B1 size scale

The [largest pivot](../erdos142-binary-join/fixed_pivot.md) gives half the list up to lower-order losses with one move. For integral cost this fits inside the B1 cardinality allowance but changes the sites. The cost-only iteration now pays a fixed multiple of the demand per round. Almost full coverage with uniformly bounded loss and the exact-optimizer case remain unresolved.

### Almost all odd heights on one near-maximum

The [dense pivot iteration](../erdos142-binary-join/almost_list.md) raises the one-third guarantee to any fixed coverage below one at a loss bounded by a coverage-dependent multiple of the demand plus a lower-order trim. A diagonal choice gives almost full combined cost with vanishing relative size loss. This rules out a fixed proportional saving uniformly on all near-maxima. It leaves a strict saving on genuine optimizers open, including savings smaller than a fixed fraction.

### Positive fraction of the full BF list

The [one-pivot argument](../erdos142-binary-join/whole_list.md) improves the near-maximum saturation count from order square root of m to at least one third of m up to lower-order losses. It uses the common prime denominator for every input, with only one actual deletion and move. The obstruction to (259) on exact optimizers is still the rank loss and the restriction to a sublist.

### Quantitative midpoint gap

The [finite chain count](../erdos142-binary-join/midpoint_gap.md) gives a logarithmic correction and residue histogram stability by controlling irregular sites linearly. At the B1 deletion scale the loss term may overwhelm the correction. The next useful test is whether many heights on one optimizer can share the required long chains despite pair separation.

### Near equality in the even midpoint count

The [chain stability argument](../erdos142-binary-join/midpoint_chain.md) forces alternating gaps growing by three near the two-sided lower bound, assuming no odd supports remain. A useful next comparison is between these chains at different heights on the same source. The argument gives no upper bound on the even count and cannot assume near equality in (259).

### Short defects on actual rank maximizers

The [local sieve](../erdos142-binary-join/local_sieve.md) gives almost spanning matchings and high degree at many distinct short defect magnitudes after BF.3 cleanup. The even-only version achieves the same order. Any use toward (259) must distinguish the endpoint parity classes on actual residue progressions or exploit the even families independently.

### Limit of a common cancellation set

The [digit bound](../erdos142-binary-join/shift_palette.md) rules out reaching positive rank fraction by averaging a single set of allowed shifts whose every discrepancy cancels. The test loses information about which triples occur. Further work on this route needs to use realized triples or index-dependent restrictions.

### Divisibility constraints on coordinated shifts

The [affine filter](../erdos142-binary-join/shift_sieve.md) forces many nonzero shift discrepancies divisible by every modulus up to a constant times the quotient rank ratio. It rules out bounded perturbations of affine shifts at the low-digit scale on half the indices. The remaining question is intersection with the pattern discrepancy set, since divisibility alone does not ensure a physical triple.

### Random shifts at positive rank fraction

The [matching estimate](../erdos142-binary-join/shift_probability.md) excludes typical independent shifts for fixed block indices at positive rank fraction. It does not exclude coordinated shifts. A deterministic approach must exploit additional constraints on the assignment, since an exponentially small fraction of assignments can still be nonempty.

### Progressions of occupied intervals

[Independent shifts](../erdos142-binary-join/quotient_mass.md) defeat the fixed residue test for the signed examples. In an exact winner, a positive fraction in comparably sparse blocks forces a high minimum degree among block indices. The next question is how the allowed low-digit discrepancies on these index progressions interact with one shared shift per block.

### Excluding repeated boxes in winners

The [residue estimate](../erdos142-binary-join/box_escape.md) rules out concentration of exact rank and score winners on the preceding construction even with arbitrary low digits. Under A1 failure the joint degree argument survives removal of a prescribed union of these boxes. The remaining issue is whether any structural constraint forces such concentration or limits families distributed across many different residues.

### Size threshold for the sign obstruction

The [three-box construction](../erdos142-binary-join/dense_signed.md) reaches a subpower of log factor of the maximum with arbitrarily large fixed polylogarithmic degrees. A size argument must track the actual loss. Test simultaneous dilations or exact optimizer conditions before inferring a contradiction from high defect degrees.

### Opposite signs alone are insufficient

The [two-layer example](../erdos142-binary-join/signed_layers.md) has high minimum degrees per defect and many common midpoints with opposite defects but no exact triple. Retire the sign-only implication suggested below. A useful strengthening would exploit near-full size or the score insertion condition at holes, which this example does not provide.

### Simultaneous defects at each site

The [joint stripping argument](../erdos142-binary-join/joint_score.md) gives many defects per site on one large subset, with high degree at every retained incidence, even after forbidding a sparse graph. For triples a positive fraction of sites work on many disjoint magnitude ranges. Next test whether repeated representations at opposite signs force actual zero-defect tuples. The current bound does not guarantee opposite signs at the same site or the same slot.

### High degree at nonzero defects

The [score argument](../erdos142-binary-join/score_core.md) forces many defect covers even after low-degree tuples are stripped from every score winner at a selected scale. Next compare these cores across different q on the same winner. A contradiction needs an upper bound on their joint cover mass at the stated threshold. The zero-defect degree bound alone is insufficient. Keep this separate from (259) for exact progression-free optimizers.

### Simultaneous deletion costs across records

The graph of all attached pairs gives an exact slack identity using disagreement with a cut. Odd cycles crossing records can improve the local triangle count. This is a necessary obstruction to insertion, not a way to produce an improvement in rank. A successful exchange must also address all unselected blockers and progressions involving multiple new sites.

### Two outward completions identify a localized tuple

The three attached completions have pair multiplicity at most six over the entire cube. Either there are at least N/(2R) distinct holes or a surviving family of more than N/2 records has at least R/2 disjoint original blockers at each of its holes. The pair incidence estimate does not yet control overlap among old blocker sites across holes.

### Regrouped blockers are automatic

The energy estimate already forces many missing points with large disjoint blocker matchings near any sufficiently large trimmed subset. This works without block loss, so further counts must preserve the original tuple or modulus incidence. Regrouping centers does not settle the localized alternative.

### Two disjoint blockers per outward completion

The graph of blocking pairs at a missing site is bipartite by sign and 2-adic valuation. An upward extension of an old pair has two disjoint blockers on a maximum-sum optimizer. Either many resulting holes are distinct or at least half the selected triples are localized within 4QB. Investigate the localized case separately. The sum of matching sizes does not count distinct sites across holes.

### The missing points have blockers

The original rooted-box holes cannot improve rank on their own because their blocking pairs are disjoint. On a maximum-sum triple optimizer the integral midpoint construction forces a second blocker outside each tuple, with no repeated midpoint across the global selection. Only the midpoint is guaranteed to move upward. Determine when the extra blocker can share the larger endpoint before attempting simultaneous exchanges.

### Full boxes with common roots

After shrinking the mesh exponent, each fixed box dimension admits one normalized vector and many common roots. The missing completions lie inside the interval and are disjoint translates of the root set. On every face the alternating slot sums are affine in the slot index. Investigate whether these forced coincidences provide an exchange on genuine optimizers, distinguishing triple completion from a full k-term obstruction.

### A cube of moduli with global pair control

One deletion of o(g) sites supports simultaneous matchings on every subset sum shift. A single normalized vector occurs frequently on vertices spanning at least half the dimension. This need not give a full face. Investigate additive configurations among the successful vertices and which of their source sites can coincide without violating the common exclusions.

### Simultaneous exclusions at a common site

One matching per modulus can be chosen on order log(n/g) moduli so every incident set of differences avoids short relations, with a surviving core of comparable minimum degree. The elementary subset sum bound is too weak. Look for additional restrictions across different roots using the common modulus of a matching. Relations inside one root alone leave a logarithmic gap.

### Rigid matchings without pair reuse across moduli

Under inverse-logarithmic density, block failure forces many moduli with order D linear-sized matchings each. Small normalized coefficients and absence of short translation-invariant relations coexist. Pair counts alone still leave room. Investigate interactions involving one site across the different matchings and moduli, accounting for the allowed degree D in each physical matching.

### Distinct slopes and tuples without short integer relations

Admissibility permits at most one repeated pair of slots. In the larger offset range and under inverse-logarithmic density, a block loss forces a linear matching even after excluding all short translation-invariant integer relations among sites. This applies to triples. The next issue is controlling the rank cost of these generic tuples without reverting to counting all tuples in the large range.

### Spread of signed vectors under fixed block loss

Using a row count coprime to k! makes all k labels distinct. Each signed vector has probability at most B^(2−k). Even after excluding η B^(k−2)/(8D) vectors and all short homogeneous relations, substantial cover mass remains necessary. Seek upper bounds on the remaining vectors after removing the largest costs. For triples the ratio test is stronger on relations between different vectors.

### Block test without doubled coefficients

Shortening the sparse mesh by a fixed factor permits a random representative per row. The exact list excludes every ratio with numerator and denominator at most D, and any prescribed D² magnitudes. Under A1 failure, the individual triple covers sum to order at least Dg on each successful list. Look for an independent upper bound using that each coefficient identifies its modular rows up to the repeated-endpoint exchange. The aggregate bound on the full coefficient interval alone may still see doubled pairs.

### A block loss forces a fixed fraction of disjoint tuples

The progression-free representatives amplify a mesh drop to a constant fraction of disjoint supports at every allowed odd modulus. Track the exact coefficient set, since the broad family containing both q and 2q is automatically large on separated sources. Cyclic color classes and palette spacing four exclude those two coefficients. Determine which larger doubling relations remain unavoidable before attempting a cover estimate.

### A weaker sufficient target for the estimator

It suffices to show vanishing total log density drop over disjoint blocks of ⌈(8k+8)log₂ j⌉ doublings starting at recursively spaced j. Isolated losses larger than the old pointwise target are allowed. The abstract profile separates the two tests under elementary rank bounds only. Focus on fixed cumulative loss, including the case in which no one doubling loses a fixed fraction.

### Source budget alone does not exclude collective savings

The cycle construction matches s=⌈G/(48L)⌉ by reusing a baseline at every height. Its local costs are asymptotic to s, far below the B1 lower bound of roughly 36s. At local cost at least 3s the separated pair bound already forbids any saving. Further collective-search examples will not address this gap. Prioritize independent upper bounds on a single local cost or a different joining construction.

### Collective savings can require every height

Separated triple-free sources realize arbitrary simple graphs of shared payments. The complete graph requires every height and quadratically many shared pairs for a strict saving. The example lacks extremality and uses many separate sites per height. Investigate whether the smaller source budget at B1 scale forces reuse of these sites across heights in a way that precludes the example.

### Branch on purchases that cover two matched words

The combined cost has an exact recursion using capped projected matchings. A strict saving requires a purchase covering at least two selected words even if the matching size drops by only one. Finite optimizers exhibit collective savings. Check whether the BF separation constraints exclude such examples or force a bounded collection of purchases with a strict saving.

### One-row test at short odd heights

For triples, fixing one row gives an exact physical minimum and a discounted source minimum via bipartite matching, even with prior shared pair purchases. For (259) seek an explicit first-row deletion rule that drives the forced set and residual matching below the remaining budget. Minimizing over all first-row deletions still includes the original source-cover search when rows coincide.

### Exact middle-site optimization for triples

In two adjacent copies, choosing the surviving middle sites leaves forced endpoints and a bipartite matching on the outer quarters. The doubled odd lift admits a forced-endpoint formula alone. At short heights almost all sites can remain marked. Seek a larger unmarked set meeting each triple at most once, with a bound on the number of forced completions.

### Exact crossing cost and a counterexample to fixed crossing pairs

Minimizing bipartite matching over choices of one cross pair per progression gives the exact cost. Even at constant-factor rank size the last-left and first-right choice overestimates the cost by an unbounded factor for triples, including after summing over heights. Avoid inferring deletion cost from that matching alone. Seek a structural reason for many progressions to share interior sites in a genuine optimizer.

### Crossing graph and long runs

A matching of size at least Δ minus twice the trimming loss is necessary at every height near n. Its edges are determined by two opposite runs. Charging to a long side caps each site's contribution by the number of heights. Investigate whether deletion of interior run sites, which can hit many different crossing pairs, gives a stronger upper bound than the crossing graph.

### One-wrap words without repeated sites

For every maximum a common trimmed subset works on both sides of n. Coprimality removes repetitions and selection gives order w/r_k(w) heights with globally distinct pairs at demand ⌊Δ/(4k)⌋. This uses one parameter. Investigate a small cover for one height, exploiting that each word has one descent. For triples this is exactly the absolute-defect family at that height.

### Removing separation for a growing subfamily

The fixed-slot calculation bounds each remaining coordinate by O_k(r_k(m)) choices even for q=1. Under dyadic loss this forces order (m/r_k(m))^(k−2) independent-offset tests with no pair repeated across the selection. The doubled lift separately gives order m/r_k(m) heights. For distinct sites throughout, the current argument needs the stated density comparison. Investigate whether repeated-site words can be controlled through a different choice of offsets.

### All k−2 second differences

A prime above k and polynomial row offsets allow m^(k−2) additional tests with unique recovery, including when k−1 is composite. This saturates the exponent available from bounded normalized second differences. The remaining issue is the multiplicity of modular windows per vector. Investigate whether a sparse set of vectors carries most windows for genuine optimizers, keeping the density hypothesis explicit.

### Independent prime-row offsets

The source gap range and the repeated label at position p recover all p−1 independent offsets for each prime p below k. This allows all primes together with the original odd heights. Investigate whether the forced vectors overfill modular windows after conditioning on the repeated row and the common physical step. The total pair bound alone is insufficient.

### Joint prime periods on the short height lists

The p rows px+ih force periodic source gaps at every admissible prime p below k. Prime periods with pairwise sums at most k share the same pair multiplicity bound, including periods two and three for k at least five. Investigate how many of these modular windows can coexist on an optimizer. Longer periods require a separate ambiguity count.

### Arithmetic lists for the cut construction

Prime separation gives a full list of consecutive odd multiples near half length on the same optimizer if m g L³ log n / n tends to zero. The range of consecutive source steps recovers the height even after reversal. For triples the position bound is three. For longer words distinguish one transition from the alternating lift. The missing issue is an independent upper bound.

### Duplicating one block forces macroscopic odd defects

Two half-length steps force a loss of at least (3/7−o(1))Δ on one fixed length. For triples this gives (1/14−o(1))Δ disjoint witnesses per typical odd height near n/2. A greedy selection reaches cap ⌊Δ/30⌋ with no repeated pair on ⌊w/(100|A|)⌋ heights. Investigate the cut constraint on step order to enlarge this sublist. Prime separation is unavailable on this full interval. The direction remains a necessary condition under failure.

### Local midpoint tests

After clearing defect h the two directions give exact matching products at opposite even defects. Uniform integration gives a weaker constant than the existing charge-tail estimate. Avoid repeating this average. Seek arithmetic subsets of candidate sites with few distinct opposite midpoints, checking whether they remain individually insertable.

### Two slopes and uniform extension constraints

A steeper final penalty reserves an interval of length n/(2L²) up to rounding for extensions while retaining the dense ends and dyadic loss. At this same rank jump the admissible gain after arbitrary deletions is at most the deletion count plus the integer part of μh. For triples compare the graph of candidates surviving single-site insertion tests with the shared odd-defect pair cover. Keep track of whether the forced edges use even defects.

### Reduction to rank jumps with dense ends

Maximizing the tilted rank preserves a dyadic loss of order g/L up to relative o(1) and forces lower bounds on both ends at every scale. At those lengths all but O(nL²/g) multipliers per large prime expand the span for every phase regardless of defect equations. A positive-proportion compression strategy therefore fails here. Investigate the remaining multipliers via boundary Fourier coefficients or use the two-sided occupancy directly in the joining problem.

### Rank jumps with unrestricted label counts

The signed sum bound now works for every admissible prime at least five by including centers and increments and using a maximal dissociated subset. Boundary offsets can already span all residues cheaply. The next question is whether the actual order constraints on the two ends can prevent such automatic representations from explaining failed compression. The signed sum alone loses those inequalities.

### Rank jumps for all k

A failed compression now gives a bounded modular representation of the endpoint difference from boundary offsets and selected defect increments when the list is short. Investigate replacing the list by a small generating set with controlled coefficient sums. Check whether boundary offsets alone already explain the relation before inferring anything about (259).

### Shared centers and boundary phases

The new simultaneous approximation argument allows unboundedly many equations at shared centers of one sign. It also reduces the span requirement when boundary residues can be controlled cheaply. At zero slack, the end phases need an ordering. Look for an obstruction to that ordering forced by extremality, and distinguish it from a mere failure of the sufficient box condition.

### Exact phase switch under span and sparsity assumptions

The common map permutes residue classes even on an untrimmed maximum. With H units of span slack and at most three relevant equations it can preserve rank while transferring many witnesses. At a rank jump there is no slack. Investigate the joint set of phases that keep the span within n and avoid forbidden carries, especially for many equations sharing one site. A bound for one switched optimizer still leaves the universal upper bound open.

### Simultaneous transfers along progressions of indices

A cheap endpoint j permits one move to create witnesses at every opposite endpoint t with cheap midpoint (j+t)/2. The proof bounds the stage count by 8 times the progression-free independence number of the list. To reach exact optimizers, investigate whether the move can be made without clearing sites, by excluding carries on all existing j-witnesses while retaining the transfers. The present union bound controls only large matchings.

### Prescribed-list saturation without cheap input assumptions

A fixed prime phase denominator and varying displacement let us create one new matching while preserving earlier defects by zero carry. The inverse square root estimate reaches a prescribed list of order log L with rank deficit O(g/√L). This exceeds the B1 accuracy. Distinguish the cost of clearing a new defect from the loss of old witnesses in future attempts to improve it.

### Both odd neighbors from an even matching

Random phase transfer now misses an O(s/g + 1/L²) fraction of prescribed cheap indices, even with repeated steps. One common image works at both odd neighboring multiples. For s of order g/L this covers a complete list from o(L) consecutive cheap odd inputs. The existence of such a cheap input list is not established.

### A limit on uniform upper tests for near-maxima

Even at stable dyadic lengths with joining loss o(s), one near-maximum can saturate integral costs at order sqrt(m) heights with deficit at most 3s plus negligible trim. The fractional version uses 9s. This uses transfer from even defects at multiples of a cheap base. It does not cover exact maxima or the whole list. Keep those distinctions in any proposed universal upper bound.

### Full retention for triples

At unit slope all image midpoint equations are genuine odd defects on the separated source. The fractional comparison loses a factor four. At lower slopes the phase interval test supplies a Fourier lower bound on the deletion bill without separation. To use the upper direction one needs bounds on image cover costs, not merely the size of the ambient rank.

### Exact phase images for all fixed k

Two phase intervals force every image progression to come from an alternating physical word. Even steps shorter than the height are covered by the probability formula. At slope 4/3 the fractional comparison has leading loss 9(k−1). Investigate arithmetic upper bounds on the image bills, remembering that contraction reduces the retained density as well as the interval length.

### Odd defects at all step lengths

Two contractions at each dyadic scale detect every remaining triple after distance-h pairs are covered. Keep the source residue modulo h unless h and q−1 are coprime. For prime heights outside the explicit divisor exceptions, the integer contractions alone work. Seek a common small deletion for the nonextreme image triples. A bound on the size of a maximum image subset alone does not construct that deletion.

### Joint rounding on the unchanged BF instance

The expected residual payment gives factor 119/50 for triples and saves an additive term growing like twice log log of the pair multiplicity bound for large k relative to (581). This changes the cost of rounding only. DZ already handles strict fractional savings after enlarging the common deletion. The remaining task is to construct prices with a strict saving, or avoid this cover formulation.

### Physical cover correction and the limit of label sharing

The designated label determines one physical copy. This halves the joining term and extends the argument to marked consecutive triples for every fixed k. After BF separation each label determines a single sign and height. Seek savings through pooling physical roles or actual shared source pairs. The three labels alone no longer couple the heights.

### A rank-sensitive upper test using labels across heights

Use the weighted three-part cover of endpoint sums and the two extrapolated values. At dyadic first-loss scales a failure forces order n/log log n rows disjoint in these labels, exceeding the source size. Investigate constraints on this joint packing, particularly whether rows with many common source sites force repeated labels. At BF moduli the sufficient bill is below 2ms/3. No upper estimate yet reaches it.

### Simultaneous windows from a single starting modulus

The diagonal shift gives many common nearby moduli with quadratic-exponent support counts from one modulus carrying disjoint matchings. It pays an exponential loss in the index count. This handles smaller index lists without assuming a B1 gap across the window. It does not extend to the whole BF family or give a cover upper bound.

### Window counts from a single matching

One matching forces a cubic-in-b lower bound on total supports across nearby odd heights, even under adaptive deletions of order b²/n per height. The proof uses independent replacements within three disjoint slot pools. Test whether small gaps in an available height set can absorb this mass. Do not assume the output heights lie in the same BF list.

### Prime-modulus version and comparison to iteration

The earlier iterative proof already gave the quadratic exponent. For one common mask, selecting one bad height per prime lets the finite two-exchange bound use Q/(log Q)^2 lists with no index union loss. Class reweighting gives a linear conflict cost. The budget is still o(s) even before conflicts, so improving only the representative selection cannot settle (259).

### Adaptive deletion at the quadratic support exponent

The second exchange loses at most twice the directed mask difference per record because a fixed endpoint sum gives a matching. This retains the quadratic exponent after a larger adaptive budget than raw degree counting. DW still tolerates larger masks at a lower exponent. The persistent loss is the ratio of occupied endpoint sums to ambient length and the need for representatives at all heights.

### Two exchanges eliminate the near-equality regime of DV

The fixed-reference injection and equal-sum substitution force n^(2−o(1)) supports simultaneously at every listed height for almost all good moduli under triple B1 failure, including after common priority deletion. Retire the sparse rectangle question. The explicit lower bound still loses density factors. Investigate whether rank constraints on the pair sums yield an incompatible upper estimate, or whether the many resulting supports permit a different joining construction.

### A fixed source can saturate consecutive moduli

Any subpower block of consecutive odd moduli can support simultaneous packings through nearly one third of the constructed source size. Even restricting to many distinct primes does not force a contradiction. The source has negligible rank ratio and the block has negligible relative length. A modulus-averaging proof should exploit the full range or quantify the rank loss.

### One-modulus dispersion does not suffice for triples

The four-square construction retains full projected flow through nearly one third of its size and reproduces the vanishing-fraction dispersion bounds at its chosen modulus. Retire the proposal to force concentration from those bounds alone. Its rank ratio is at most m^(−1+o(1)). Investigate a fixed source across many moduli or use the rank ratio quantitatively.

### Rank forces dispersion even within the demanded packings

The translation argument rules out concentration on R^(1−ε) bands of relative width 1/R at each height, independently of the unit multiplier for each band. It also excludes concentration on residue sets with small B+B−2·B. To use this for (259), one would need a structural result forcing a positive proportion of the disjoint words to touch such a collection or a different argument for dispersed systems.

### A barrier for triple projections

The quadratic construction saturates all projections simultaneously on one chosen family of odd heights, even after sublinear deletions. Its size has exponent one but negligible ratio to rank. Focus on rank-sensitive arguments or averaging over moduli for a single fixed source. An argument using only separation, freeness and size exponent cannot work.

### Test joint local and global projections

The combined cost equals the minimum projected flow, with all height caps inside the network. Relative to any fixed full projection a closest successful one has deficit exactly one. Each changed original arc joins the source-reachable region to the region reaching the sink. Seek arithmetic constraints on these two regions using the ordered positions of the marked sites.

### Shared phase bound on the original combined cost

The BF modulus permits simultaneous correlated rounding. For triples use exact inclusion-exclusion over lists sharing a designated pair. The important unresolved case is when only a small proportion of sites can have substantial deletion probability. Seek a structural bound on supports surviving those concentrated deletions.

### Stronger capped packing at the selected price

The correlated deletion argument raises the constant in (59) at unchanged edge cap. Check whether an upper obstruction can use the distribution of this packing across differences. The price is selected by N.2 and the edges are ordinary progressions, so a transfer to (259) would require a further argument.

### Local energy excludes the proposed constant fraction for k ≥ 4

The shorter progression count is o(g²/D) at the simultaneous scales. Retire the constant-fraction target. Only a decaying fraction a with aD tending to infinity could yield a vanishing penalty via this estimate. For B1 the improved joining cutoff leaves the larger penalties uncontrolled. The next question is whether optimal rows, after deletions, admit a comparable estimate on the remaining progression counts over that range.

### Strict improvement obstruction on the full interval

Variable translation steps give many expensive shifts of a common maximum. Penalization then produces N^(1−o(1)) separated sets for which even one net gain requires exp(Ω(√log N)) deletions. These sets are already within the target accuracy. A useful local improvement theorem must have a stopping threshold or apply only to a more structured family, such as the two-row joining competitors.

### Full-interval conversion costs can exceed the deficit

Chaining closest repairs rules out a universal constant times the deficit even for clipped translates of genuine triple maxima. The absolute lower bound remains below the B1 scale. Focus on additive loss bounds or on joining near-maxima directly. The obstruction is for exact rank and does not exclude a cheap strict improvement.

### Exact rank can require many changes in full intervals

For triples, at infinitely many rank jumps a translated near-maximum needs at least g²/(100N) deletions to reach any maximum. This is below the B1 scale and does not compare the deletions with the actual deficit. Separate the cost of reaching exact rank from that of retaining all but o(g/log log N) sites. The latter, not exact conversion, suffices for joining.

### Long internal paths are realizable at fixed k=3

The component bound is attained with deficit one on a permutation construction, even allowing deletion of the fixed sites. Its scale is below r₃(N)/log log N. Any bound relevant to B1 must exploit proximity to the full interval rank or permit replacements outside the chosen pool. Test elements outside a long alternating path for simultaneous insertion before trying to bound its length from freeness alone.

### Cost of committing to maximum rows

Weighted bipartite covers compute the exact retained-site loss of converting a simultaneous join to subsets of row maxima. Four strict cases occur in 120 orientation tests. Check whether the active deficient internal components have small total matching size. No fixed-row restriction is justified by the empirical matching equality.

### Separate deficits precede coloring

The optimized matching relaxation agrees with the exact constrained join in the finite zero-deficit search through n=34. Yet zero separate deficits exclude every optimum at several small lengths even with freely chosen fixed parities. Track the budget needed to make both slices extendible inside free pools. The exact threshold uses global maxima and cannot serve as an independent asymptotic estimate.

### Arithmetic coloring with retained fixed sites

The affine coloring controls the excess over matching for low-dimensional edge labels. In its asymptotic range deleting those labels outright is already cheap for unrestricted joining. A useful extension must allow many labels, for example by centering independently on connected components and paying for only the edges between components. Check whether the matching surplus itself is small before pursuing this.

### Four residue classes for triples

Two internal bipartite matchings convert the simultaneous row change into a two-literal system with paid group deletions. Seek a bound on conflicting implication paths using the explicit additive edge rules. Neither full-row nor quarter-pool maximality is safe as an exact restriction. Account for both internal deficits when testing a proposed cover.

### Neither parity row can be fixed in general

The stride p construction forces both rows to change, with many insertions and just one unit of net deficit per row. It varies k. At k=3 even choosing the best of 97 maxima at n=18 fails. Seek simultaneous changes to two near-maximum rows, allowing their deleted and restored sites to nearly cancel. The finite obstruction does not exclude asymptotic control at fixed k.

### Switching beyond maximum rows

Unique maximum rows can need a deletions when the true loss is one, with at least a−1 insertions needed to attain rank. This family varies k. At fixed k=5 even the best tie among crossing-count minimizers can lose. Allow a near-maximum row to move many sites at small net deficit. A promising target is a bound on the simultaneous gain from restoring old holes while paying for the crossing cover, with constants depending on fixed k.

### Calibration and fixed-pair obstruction

An exact budget for the pooled mean uses the full score curve. Fixed free pairs on m^(1+o(1)) sites of ambient length can agree up to penalty 1/m while the losses differ by factor m. Even the worst asymptotic truncation factor occurs for such pairs. Stop refining the pooled normalization without new optimizer input. Investigate row switching or the constraints imposed by rank maximality on the low-penalty branch.

### Check the cost of truncation before using it

The pooled optimum is exactly a maximum of integrals of the original score deficit. A transition near a log(1/a) can inflate the required mean by order 1/(a log(1/a)) on abstract profiles. Check the size jumps of actual parity winners in this range or select a fixed cutoff to avoid that growing factor. The earlier low-penalty test remains sufficient only.

### Truncated parity joining test

The chord estimate reduces the upper test to the normalized residual count on [a p₁,a] with a=1/H and p₁=D^(1/84)/(g L²). It permits a deletion budget multiplier asymptotic to log H. Check whether the residual degree cutoff at this larger budget forces a small average for genuine two-row winners. The mean must be o(g/L), so a short interval alone is insufficient.

### Arithmetic low-penalty cutoff

Short odd translations of a maximum source make the parity joining integral negligible up to n/(g² L²), with an additional nD^(1/42)/(g² L⁶) for k at least four. Here D=n/g and L=log log(2n). The remaining interval still reaches inverse polylogarithmic penalties. Seek a bound there using how the two free rows change as the crossing penalty increases.

### Upper test using two free rows

Control the integral of the remaining crossing counts after high-degree deletion on restricted score winners. The interval below 1/(g (log log N)^2) is negligible. The range up to inverse polylogarithmic penalty still needs a bound. Try to compare winners there with the actual two row maxima, tracking all replacement losses. This targets B2 directly.

### Parent or child at the BS price

The fixed BS selection now gives strictly improved rank gains at every fixed subdivision after at most one halving, preserving the same score margin. This bypasses near equality at the parent for rank comparisons only. Do not assume the child maximizes the selection functional. The remaining target is an upper estimate for a joining loss or a direct score bound. Further lower bounds for adaptive cover costs alone cannot establish (259).

### Separate priority loss from exchange concentration

The priority step now costs only the closed degree of each paid site. Even with all paid sites isolated, the exchange factor K^r prevents the adaptive budget from reaching s. Focus on the preselection site distribution in DX. Improving the priority rule alone cannot close this estimate.

### Adaptive payments after repeated exchange

Global site mass is nonincreasing without renormalization. The nearly quadratic family now survives arbitrary extra payments up to H_* and all mg global pairs, for the empty prescribed mask. The loss relative to s comes from local concentration and the priority deletion. Separate these two losses before seeking a constant fraction at the original cap. DW still gives a larger adaptive budget for a smaller support exponent.

### Triple counts are large on one common representative choice

Iterated endpoint exchange under triple B1 gives nearly quadratic supports at every prescribed index simultaneously for almost all admissible moduli. Stop treating a small raw count as an automatic consequence of separation. The next issue is adaptive masks. Control the exchange mass lost to modulus-dependent paid sites at the original cap or identify a genuinely different choice of representatives. Fixed masks and exponents alone do not resolve (259).

### Midpoint matching and long runs

Lengths four through six have unique consecutive triples. At nine and ten, midpoint matching leaves an error only for runs longer than k+4. Before refining that coefficient further, test whether genuine optimizers can support the requisite number of extendible triples. The unrestricted triple count remains the central gap.

### Repeated site incidences

Decreasing stride order gives the exact universal coefficient for primes and powers of two. For composite lengths compare the penalty for repeated incidences with the cost of the missing digit classes. Keep the principal target on the optimizer-specific size of V after subtracting the repetition penalty.

### Digit deletion reaches the universal leading constant

The digit argument removes the logarithmic loss, and an isolated progression attains the leading constant for arbitrary free sources. Focus on the optimizer-specific upper bound for V_p or on a saving forced by the absence of isolated progressions. For fixed k retain the explicit prime and endpoint count. Increasing k does not resolve the fixed-length gap.

### Count distinct extendible triples before rounding

Direct midpoint sampling replaces the factor k by a logarithmic factor. Count distinct physical triples across all odd subdivisions, retaining the ratio of consecutive to total triples. Distinguish the regime with many repeated triples, where sampling helps, from the regime of almost disjoint triple lists, where the number of maximal runs controls the bill. Neither count is yet small enough on genuine optimizers.

### Joint stride test

For k at least seven, the odd subdivisions of disjoint physical words compete for the same source pairs at strides T and T/3. Restrict R_T to pairs whose recovered physical triple extends to a full word at some eligible divisor. Determine whether the weighted test improves on the one-stride bound on actual optimizers. The seven-free example attains the local capacity, so any further saving needs more than the local triple count.

### Cross-stride reuse and changes of height

Odd lengths at least five now force two separate maximal source runs per physical run, with no repeated source site at fixed stride. Count repeated sites across strides, where the remaining loss occurs. For even lengths a same-height chain has at most k−2 runs. Bound height-changing contacts before summing that improvement.

### Restrict the odd strides to participating columns

Two columns are required per lifted run, and only a source run of maximum possible length can be used twice. For odd k the longer column is always singly used. Seek a bound on the number of participating long columns via optimizer exchanges at their missing extensions. Check for repeated extension sites across strides before charging them separately.

### Count only compatible terminal progressions

For k at least four the ordinary lift now requires at least (2−o(1))Mδg maximal runs of length at least floor(k/2) across positive source strides. Restrict these terminals to those whose forced interleaved column is present with the correct height. Test whether optimizer exchanges can bound that restricted count. The unrestricted terminal estimate alone leaves the contradiction open.

### Period-three words and shorter ordinary progressions

The sharp nonalternating area for at least fourteen gaps comes from period three. Count those words jointly over all tested heights by ordinary progressions with step three in the index sequence. A useful improvement would bound the subset of shorter progressions admitting both remaining columns in the same optimizer. The current count includes many that may have no extension.

### Long-word phase costs

The CM average has an explicit alternating coefficient and an asymptotically halved upper coefficient for the remaining words. Seek an upper bound on the latter contribution after a cheap original cover, exploiting shared source triples. Phase counts alone give a necessary inequality only.

### Parity reservations at the score-selected length

The two-direction constraint now holds at the smooth B1 length with fixed score excess. Random parity reservations leave the odd cover saturated, by a bounded-branching cover argument. A cheap repair must account for this robustness. The elementary integral threshold applies through six terms, while capped saturation holds for all fixed k.

### Both pure directions with prescribed odd heights

At P=2r the new offsets realize every odd multiplier up to 2r−1. Even after reserving all their pair payments and physical sites, both parity rows must still support large matchings at most base heights (all but a vanishing fraction). For triples the odd rounds exceed the demand computed from the selected rank gap. Seek an incompatibility using both directions on the same source.

### Joint physical disjointness

The rank comparison at every divisor yields simultaneous quotas by prime direction on one physical matching at each height, with no source pair repeated anywhere. An assigned word may vary in several directions. Compare this flexible assignment with the single-direction per-residue theorem, especially the mixed words that supply deficits in the latter.

### All-k composite expansion using published density bounds

Use the composite expansion to constrain a single maximum across every prime direction and residue group. The physical words are disjoint in each group and no source pair repeats globally. This avoids AG.2 at the smaller scale. To progress, compare the direction requirements jointly or show that a coordinated filling violates one of them. The total pair count alone is insufficient.

### Pair-disjoint packings over many encoded lifts

The two-sided rank maximum and AY labels force simultaneous high-volume packings across distinct prime multiples of one modulus. Pair multiplicity is bounded even across heights, thanks to source interpolation and recovery of the prime factor. Investigate upper bounds exploiting the encoded second differences. For general k track the separate density hypothesis, and distinguish the growing physical site capacity from original disjoint rounds.

### Fixed list of periodic assignments

Thirty-wise independent labels and the local priority rule retain a 7/6 margin above demand on every triple BF.3 height. The list has size polynomial in the period bound and is fixed before the optimizer. An upper obstruction can use the linear form of the labels, but priorities are only existential witnesses. This does not make exhaustive optimizer enumeration feasible.

### Integral periodic packings above the original demand

For triples the compatible conflicts form paths or long cycles. Sliding windows and a balanced greedy choice give simultaneous integral rounds of size asymptotic to at least delta times g divided by 36, without the computer-assisted matching constant. Seek an arithmetic obstruction for periodic images, retaining the surplus above demand and all heights.

### Original demand in a single periodic image for triples

On BF.3 one assignment now preserves full combined cost at every height under B1 failure. Equal-bit pairs have one possible center, opposite-bit pairs have at most two completions. Seek an obstruction to 2s locally disjoint surviving words at every height for all periods up to the stated bound. This is a fractional certificate, not an integral packing across heights.

### Periodic choices cover both step ranges

After repeated-site payments, the expected cost of choosing one copy per residue controls the full combined cost up to a constant depending only on k. A single period at most log-squared n preserves a fixed fraction of a full packing at nearly all heights. Investigate whether arithmetic restrictions in these periodic images bound the average cost, accounting for the loss factor and omitted heights.

### Reverse contraction cover

A logarithmic family catches every mixed step above h. At h=1 the remaining step is covered by adjacent pairs and for triples the union-cost test is exact. Control the union of payments shared across the selected bands. At larger heights examine steps at most h separately.

### Adjacent residue classes

Contracting one boundary modulo q confines all surviving progressions to the merged column after deleting unit defects. The new bound controls the sum of improvements from mixing adjacent columns and their occupancy differences. It is necessary for a cheap deletion. A useful reverse direction would need to account for unit defects lost under contraction.

### One optimizer at every expansion factor

Under A1 failure the maximum of a tilted rank gives a single length n with the exact upper bound g(y/n)^p at every shorter length and up through a polylogarithmic multiple of n. Use the external plateau and the required constant relative loss at the largest expansion together. The optimizer need not retain the score excess or the smooth divisibility of the other selection.

### A rank obstruction with controlled shorter densities

Failure forces dyadic parents with a next gap at least c/L and preceding density growth at most (1+c/L) per doubling on average back to every scale. This controls all progression partitions of every parent maximum, and transfers the mixed-energy packings for triples to rank obstructions. Seek a single cheaper mixed cover for these parents. Keep the smooth score selection separate since the new parents need not retain score excess.

### Full B1 tests on a smaller smooth grid

The grid of order J log J restores the full shorter-length comparisons, using a slope margin to absorb rounding down. All smooth divisors up to the stated cutoff still partition N exactly, even for the newly allowed lengths that do not divide M. Apply the original B1 arguments on this grid while keeping track of which score has been transferred.

### Smooth lengths replace the preliminary dyadic rank hypothesis

The new A1 selection retains fixed excess and exact equal subdivisions for every modulus up to a constant times log N, and for smooth moduli up to a polynomial in log N. Test compatibility of the resulting exact residue partitions on one optimizer. No unconditional halving hypothesis is needed for this reduction. The rounded comparisons have an asymptotic loss for larger divisors.

### Two dyadic tests for A1

It suffices to show vanishing dyadic relative joining loss without a rate everywhere, and the logarithmic rate only on dyadic lengths retaining a fixed score excess. The score comparison uses a binary split and a price correction. The selected dyadic lengths preserve all dyadic subdivisions, with general rounded subdivisions still unproved.

### Reduce B2 to powers of two for every fixed k

Binary carries give an all-length scaled limsup at most six times its dyadic counterpart. It now suffices for the joining route to bound the loss at exact powers of two. Use the equal halves and equal parity classes of a dyadic optimizer. A dyadic rank gap alone does not carry the original B1 score hypothesis.

### Common steps on typical dyadic lengths

Using two windows of dyadic rank increments gives many disjoint groups of three-term lists with a common step in each group, for all but a vanishing fraction of exponents. One may prescribe a divisor of the steps. A direct extension to exceptional B1 lengths would need local rank control there. Three-term groups do not imply longer lists.

### Progressions inside the packed heights

For triples, the average mixed energy of pairs of blocks controls the demand. Since the resulting height set exceeds the local triple-free rank, all but a vanishing fraction group into disjoint three-term progressions. Congruent heights can be imposed within each group. The step can vary. To extend this to the prescribed lists, a rank bound for three terms alone is insufficient.

### Block energy and the demand scale

The cross-block argument improves the odd packing size by the inverse normalized block energy, capped at $H/m$. Energy at most $Lm^4/H$ already supports order $g/L$ on unstructured heights in the dyadic regime. Examine whether high-energy blocks force a different joining strategy. This is a lower bound on packing, so it cannot establish (259) directly.

### Overlap deletion and odd packings

The energy argument preserves high midpoint counts after the BC.1 overlap deletion and gives simultaneous odd rounds of order $g^2/n$ on many heights at the dyadic lengths. The open gap is the distribution of local degrees at the larger demand in (259), including on prescribed lists. Further arbitrary deletions at that demand are not covered.

### Uniform midpoint estimate fails before height-dependent deletions

On infinitely many dyadic lengths every optimizer retains large average square-root sums on a small odd shift interval after any common negligible deletion. Do not assume a linear mean on raw shifts. The next question is whether removal of overlaps and odd defects at each height specifically suppresses the high counts, or whether B1 lengths have a different distribution.

### Midpoint multiplicity after deleting heavily used centers

The insertion tail bound now reduces the directional question in BC.3 to a linear bound on the sum of square roots of midpoint multiplicities. Try to obtain this on a common family of shifts, or identify a genuine optimizer violating it. The bound is sufficient and remains unproved.

### Directional insertion and midpoint multiplicity

The new insertion inequality strengthens BC.3 when the even representation count is linear. A cheap odd cover would leave almost all centers witnessed in both directions or force superlinear multiplicity along a subsequence with a positive directional deficit. Check whether common-source rotations constrain those high multiplicities before using a linear estimate.

### Combined payments and full selections

At pair multiplicity three the combined bound now saves at least one payment per three selected triples, up to rounding. Full selections still certify equality. Focus on an obstruction to simultaneous full selections in an optimizer, since any further comparison solely to packing size leaves that case intact.

### Five-thirds pair-cover bound

The proof summary now gives a factor of $5/3$ for rational triples via three-coloring and matching. Next bound the actual packing number after preliminary payments at the demand in (259). A better conversion factor alone cannot rule out exceptional sequences.

### Pair payments from shortest rational progressions

The pair-only cost on rotation lists is at most $(2+o(1))$ times the maximum pair packing after arbitrary local choices. To improve (259), seek preliminary caps and local payments with a provably small residual pair packing. A packing is allowed to reuse sites within a height, so the simultaneous site-disjoint packing number is not an upper bound for it.

### Full odd-multiple lists with simultaneous rational realizations

The same rotation yields both arbitrary-start lists and fewer primitive odd-multiple lists. Every small system of selected midpoint rows now admits distinct simultaneous rational labels across heights. Use this to test local configurations obstructing a shared pair payment, counting local sites separately by height. Only subsets of at most $s_0$ sites have a guaranteed common labeling.

### One rotation for many simultaneous height progressions

The rotation proof gives one common source and ordered-slot uniqueness on a union of long height progressions. Use the anchored exclusion budget once across this union. Exact congruence arguments still require separate justification. Seek an upper bound on the resulting global incidence count using arithmetic of the common source. The rotation does not force the prescribed odd-multiple starts of BF.

### A per-list bound for adaptive difference and sum exclusions

On each BF modulus list one can now exclude source distances or steps in arbitrary arithmetic progressions of total rank $o(m/L)$, losing only $o(m)$ heights. This includes triples. Test dispersed choices against the simultaneous-modulus estimates. Per-list incidence control does not bound global repetition of the same value on other moduli.

### Repeated projections on an entire list of four-term heights

Unweighted repetition and disjointness of pairs can coexist on a full four-term list. The example spends four separate sites per row across all heights. At B1 demand each site must instead serve many heights on average. Use this reuse requirement together with the repeated projections, retaining their multiplicities and the available common source size.

### Height-dependent exclusions and repeated projections

The new estimate allows moving exclusions and reduces arbitrary choices to records with every projection repeated many times, provided the per-height count is controlled. Test the feasibility of such high-multiplicity families with $H=D-2t$ and all four differences represented. The polynomial case is covered. Controlling the total number of contributing exceptional values at each height remains necessary.

### Four-term pair recurrence and simultaneous exclusions

For four terms treat the step, offset and sum separately. Arbitrary common collections of up to any fixed power of $m$ values can be excluded on almost all disjoint candidate lists. The remaining obstruction is height-dependent concentration on a much larger set of popular values. For $k\ge5$ the same fixed-collection estimate applies to steps alone.

### Frequent pairs reduce to a sparse set of steps for five or more terms

For $k\ge5$ the second moment removes frequent opposite-row pairs by deleting very few sites. Same-row pairs reduce to a common sparse step set. To eliminate the second branch, control the site-cover cost on that step set at every height of most lists. The argument uses two spare slots of the same parity and does not give the triple result.

### Keeping every height by controlling collisions between lists

The energy argument now gives full BF lists at order $Q/(g\log(2m))$ under the same inputs. Its key restriction is site-disjointness in the competing height, which permits deduplicating the linear forms in the pair pool. It does not control arbitrary unselected words. The raw pair budget remains too large. Look for a restriction on simultaneous use of the same sites across many moduli or a different joining construction.

### More simultaneous BF lists forced by the original B1 gap

The strengthened EG count uses all multipliers for full lists and a separate multiplicity truncation for almost full lists. A packing contradiction now has to use arithmetic beyond the number of available pairs. The full triple lists already attain the cap under B1. Look for constraints on repeating a site across many moduli with different partners. Retain the distinction between the two list counts.

### A shared-payment bound at unchanged local caps

Compare the maximum total capped packing with (259) via the two-payment rule. The new bound uses no intersecting-family assumption and preserves the cap. The outstanding issue is an upper bound on the total packing or a cheaper joint choice of payments, particularly when the list already fills every height. Do not confuse the total packing with the count of full heights in (255).

### A uniform improvement on the factor three for residual triples

The two-color decomposition now gives a strict uniform improvement on three for residual triple covers under the hereditary two-site condition. For B1 the stronger matching demand still exceeds the cap. Focus on the tradeoff between a single shared payment $P$ and the residual matching numbers $v_h(P)$. Account for exceptional-site costs at the target fraction. Further constant improvements alone cannot yield (259).

### A linear saving from disjoint replacements

A near-tight factor-three cover forces only $o(v)$ disjoint replacements. Pay their blocks and external sites, then study the residual edges with at least two matched sites. Split them into those wholly inside the matching and pairs of matched sites completed by a single external site. A uniform improvement needs to control the latter without charging the same external site repeatedly.

### A sharp odd-defect example and simultaneous removal of exceptions

The exact height-13 optimizer rules out a universal two-site cover. On arithmetic lists discard the rational-separation witnesses simultaneously and compare their total cost with the actual target fraction. After this removal focus on the matching sizes and links. The discarded mass estimate is uniform over subsequent pair payments but need not be negligible at a shrinking target fraction.

### Two-site covers of intersecting arithmetic triples

For the local residual triples, the intersecting-family certificate saves one site per independent good matching index. On injective prime lists every index is good for primes above 31. For general heights quantify repeated rational-separation witnesses and seek a sparse choice of links. The bound is only useful for (259) if it survives the caps and shared pair costs.

### Removing mandatory pairs before the odd-defect cut

For (259) account first for unpaid distance-$h$ pairs and the separate cost on unmatched sites. The remaining component choices give an upper bound via the smaller projected cost on each side. Seek control of the components with conflicting orientation requirements. On heights without repeated sites this decomposition gives no savings.

### Sparse blocks force cross-block progressions or pair costs

Use the sparse-bin inequality to distinguish costly shared pairs from numerous genuine cross-bin defects. For odd triples the relevant mass is the sum of the smaller parity counts per bin. The bound loses a factor when converting triples to local deletions. Test whether a local degree bound or a sharper sampling argument can reach (259). Occupancy and parity mixing remain separate conditions.

### Almost complete phase matchings with no cycles

The digit example attains nearly complete matchings in all phases with no cycles. Its ratio to the optimum tends to zero, even after the high-digit extension. Avoid trying to force many paths solely from margin and third-site equations. A useful strengthening would derive a density loss from acyclic incidence structure for general sources without assuming a product decomposition.

### Three simultaneous rounding tests for adjacent pairs

The three phase matchings impose a count and path condition on a putative paired join. To obtain an obstruction, bound the eligible defect-three and defect-four triples or force many path endpoints using the actual third sites. The near-cycle conclusion requires a separate rank comparison at two thirds of the source length. It is not available unconditionally on B1 lengths.

### An exact test for two residues in a shortest-span counterexample

For a two-residue improvement, test paths from the last point to the first in the unit-defect graph of a shortest free configuration. Every separating successor-closed set must trigger an oppositely oriented defect-two obstruction. A proof that such a separation is impossible would still leave the three-residue case.

### A persistent gap when midpoint signs are fixed

The five-block construction disproves sign-preserving factor-three equality at unbounded sizes. Its spans grow too fast to compete with genuine shortest sources. For unrestricted spans, now checked through 20 points, study sign changes that compress a configuration, or prove a restriction specific to patterns minimizing the margin-three span. Independent floor and ceiling choices already fail at four points.

### Joining by adjacent pairs from two ordered configurations

The exact paired construction for triples reduces to finding two near-maximal configurations with the same defect signs and few common unit conflicts. The finite equality $S_3=3S_1$ through size 16 warns that a factor-three dilation may be hard to improve. A structural bound on the common conflicts, or a counterexample to that span equality, would clarify this approach. Paired configurations are only a sufficient construction for the full joining estimate.

### A shared budget for odd and even defects in triples

At triple heights compare the full odd covers with the even residual using the joint role count. Once full odd covers are cheap, each paid even occurrence excuses only one physical progression. A route requiring both families cheaply covered with the same bounded activity budget fails. Target a construction avoiding the even family entirely or prove independent restrictions on its unavoidable occurrence count.

### Intersections of competing residue covers

For each fixed payment and height, $k+1$ cheap coprime alternatives yield an unrestricted cover of order $t/L^2$. The global exceptional primes depend only on the source. Look for competing covers of the same residual words, or a way to exploit the at most $k$ cheap single primes on a height where this fails. Check the resulting cost against the actual multiplicity factor in (259).

For polynomial multiplicity $D\le L^d$, target $k(a-1)+1$ alternatives for fixed $a>d+1$ using higher intersections.

### Cost of residue covers after a fixed shared pair payment

For fixed shared pairs the new estimate rules out cheap whole-class payments on most heights with substantial residual cover, simultaneously over products of surviving primes. To attack (259), study whether low-cost pairs can force the residual cover below $t/L^2$ on the required fraction of heights, or construct covers selecting individual sites within classes. The exceptional primes depend on the pairs.

### Prescribed divisible lengths preserve the full halving gap

Use the explicit $S_j$ in the proof file to study the uniform joining rate. The scaled limsup is unchanged even for factorial divisibility. For those sources investigate a simultaneous residue occupancy bound using equal ambient capacities. Account separately for the actual occupied counts and for deletions shared across moduli. Do not assume the shortest-source endpoint property. No improvement in the asymptotic bound or priority claim follows from this reduction alone.

### Halving at prescribed source sizes with both endpoints forced

[Prescribed source sizes](ERDOS_142.md#halving-at-prescribed-source-sizes-with-both-endpoints-forced) return to two rows. At an original B1 parent the slightly smaller shortest maximum has both endpoints and enough unused space for all heights through $n/(\log\log N)^{1+\zeta}$ for any fixed $\zeta>0$. Seek a cheap mixed cover on one of those heights. This retains the original triple demand. No parent score rise is assumed.

### A subdivision gap at a strict rise

[Subdivision at a strict rise](ERDOS_142.md#a-subdivision-gap-at-a-strict-rise) recovers the B1 slope order at a mandatory-endpoint length for one of $O(\log L)$ nearby counts between $q$ and $2q$, with $q$ the next dyadic integer at least $L=\log\log M$. Investigate a join of $d$ free rows at the selected length. No extra halving gap is available at the rise. A dyadic factorization of $d$ need not preserve the endpoint condition.

### A halving gap at an endpoint or a simultaneous flat interval

[Halving dichotomy](ERDOS_142.md#a-halving-gap-at-an-endpoint-or-a-simultaneous-flat-interval). If all high-ratio rises miss the B1 halving scale, the descent forces both rank and score to be nearly unchanged across a relative length of order $1/\log\log M$. Investigate alternatives obtained by translating the shorter optimizers within this slack. No disjointness between placements follows.

### A strict record for the score ratio inside an exceptional region

[Strict record selection](ERDOS_142.md#a-strict-record-for-the-score-ratio-inside-an-exceptional-region). Work with the same frozen price for every shorter length. A selected failure has flat rank, mandatory endpoints in every score winner and simultaneous boundary inequalities for all cuts. There are at least $M^{1-o(1)}$ distinct such records at slightly reduced excess. Seek a joint restriction across these lengths, without assuming they are consecutive. The $1/L^2$ slope here cannot be replaced by B1's $1/L$ without another argument.

### Two score values certify a whole interval of lengths

[Two-score certificate](ERDOS_142.md#two-score-values-certify-a-whole-interval-of-lengths). The critical sampling estimate and the extension test now hold simultaneously outside a list of $O_k(J^{7/8})$ marked dyadic blocks in $J\le j<2J$. The test uses two fixed-price scores and does not use the desired ranks. Work on marked blocks must distinguish a drop anywhere in the comparison window from a score excess at the actual target length. A better count alone cannot exclude an exceptional sequence.

### The critical sampling obstruction

[Endpoint counterexample and interval test](ERDOS_142.md#the-critical-sampling-obstruction). A score comparison on induced arithmetic sources cannot justify the endpoint. Even exact equality and all supercritical sampling estimates are compatible with a fixed sampling excess. For intervals, first address whether adjoining a fixed fraction of the rank to any maximum must create $\omega(Hr)$ progressions. If only the A1-scale lower bound is available, do not assume that the critical sampling estimate follows.

### A test using only free sets in random subsets of the interval

[Site sampling criterion](ERDOS_142.md#a-test-using-only-free-sets-in-random-subsets-of-the-interval). The bounded-price case is equivalent to a fixed sampling probability with a nonvanishing integrated fraction of replaceable sites in maximum free sets. In its absence, any A1 failure forces that mass into probabilities tending to zero. Seek an arithmetic estimate on sites that can be omitted from one maximum by switching to another. At the critical probability the upper comparison has a scale gap, so an excess there alone would not disprove A1.

### What failure forces at a single price

[Single-price alternative](ERDOS_142.md#what-failure-forces-at-a-single-price). Separate bounded-degree excess from diverging prices. In the latter case every optimizer at a selected price contains a subset of large minimum progression degree after high-degree deletions and arbitrary forbidden steps. Test changes of the optimizer on this subset that also account for progressions crossing its boundary. The induced trees alone use too few sites to contradict the rank.

### A positive penalty survives high-degree deletions

[High-degree deletion theorem](ERDOS_142.md#a-positive-penalty-survives-high-degree-deletions). Concentration exclusively on high-degree sites throughout every bounded extension of the price range cannot account for a fixed A1 failure. Test the surviving low-degree edges after removing $c$ times the penalty in sites. A sufficient goal is an integrated residual of $o(C_H)$ for a single fixed $c>1$ on $0\le x\le\log H+B$ for every fixed $B$. Control beyond the original endpoint is necessary for this argument.

### Integrating the entropy of a single winner

Use the sampled model below. Let $H$ be the A1 price, $L=\log H$, $\ell=\log L$, $I=I_{N,D}$ and $B(Y)$ the normalized integral of the active penalty of **one** sampled winner chosen by any fixed tie rule. For all sufficiently large $N,D$,
$$
 0\le I-B(Y)\ll_k \frac{(1+I)\ell}{\sqrt D}.
$$
Consequently A1 is equivalent to $B(Y)\to0$ already for $D/\ell^2\to\infty$. This reduces the previous sufficient copy scale from above $\log H$ to above $(\log\log H)^2$. The improvement is for a winner, with no size assumption on the intersection of all winners.

[Proof in the notebook](ERDOS_142.md#integrating-the-entropy-of-a-single-winner)

The estimate controls the additional cost of ties. It does not bound $B(Y)$ itself. In particular, a chosen winner with a large active penalty on a significant range of prices remains compatible with the entropy estimate.

Use the smaller copy count for a single winner. In a hypothetical failure, test whether the active penalty is spread among many sites of small sampled degree or concentrated near the degree cap. The active-core statement below still uses the larger copy count.

### Bounding all switching losses by one sampling error

[Switching estimate](ERDOS_142.md#bounding-all-switching-losses-by-one-sampling-error). At $D/\log H\to\infty$ it suffices to show that the integrated active penalty in one winner vanishes. At any fixed failure margin, $D=c\log H$ with a sufficiently large constant already forces a linear expected number of active copies in the common core at some probability. Investigate arithmetic restrictions on these copies. The union over tied winners no longer needs a separate estimate at these scales.

### Progressions forced in every sampled optimizer

[Exact integral criterion](ERDOS_142.md#progressions-forced-in-every-sampled-optimizer) for the original A1 price. Test whether the intersection of all sampled winners can contain many progressions with missing copies. The binomial threshold identity is proved. The estimate above controls ties when enough copies are used. A uniform small integral would resolve A1. The derivative identity alone gives no such upper bound.

### One physical deletion for a group of competing words

**Claim.** In the strengthened lists below, require $q$ coprime to $((k-1)^2)!$ as in BI.2. This leaves a positive proportion of the modulus interval for fixed $k$. Let $C$ bound the number of FQ groups per base word. The original demand $s=\lceil\delta g/(16k)\rceil$ is attainable on every one of the $B_+$ lists with the tag exclusions whenever
$$
 C<30k .
$$
This doubles the permissible group count. All assumptions about the B1 gap and BF.3 scale remain in force.

[Proof](ERDOS_142.md#one-physical-deletion-for-a-group-of-competing-words). The next issue is an upper bound on simultaneous packings using the actual source. Extending a finite group table by itself cannot resolve (259).

| $k$ | Groups $C$ | $2k+C$ | $32k$ |
|---:|---:|---:|---:|
| 16 | 270 | 302 | 512 |
| 17 | 305 | 339 | 544 |
| 18 | 374 | 410 | 576 |
| 19 | 419 | 457 | 608 |
| 20 | 506 | 546 | 640 |

[Group checker](../erdos142-rounding/slots.py) with `--physical` · [Counts by residue](../erdos142-rounding/physical.log) · [Small signed-row check](../erdos142-rounding/physical_rows.py)

**Scope.** This reaches the original demand through $k=20$ on the enlarged collection of lists, conditional on B1 failure and the stated density input. These are necessary packings. Their existence under the failure assumption does not establish the upper bound (259). No uniform bound $C<30k$ for all fixed lengths has been proved.

### More full lists with no repeated pair values

[Strengthened EG](ERDOS_142.md#more-full-lists-with-no-repeated-pair-values) permits advance exclusions and globally distinct tags across words on more full BF lists. Test whether the arithmetic of the surviving low-representation pairs bounds the number of admissible lists below $B_+$. The total number of possible tags is still too large for a counting contradiction.

The EH and EI.1 selection also brings these larger collections to the original demand through five terms. The physical deletion argument above extends this range through twenty.

### Charging pair values by the rank of the signed heights

[Improved test](ERDOS_142.md#charging-pair-values-by-the-rank-of-the-signed-heights). Use the dyadic list size and $T=8g^2/(\delta n)$ in place of the earlier threshold. Count physical matchings after excluding the popular tags. The next question is whether genuine optimizers permit these matchings on half the heights, even when their total number of residual words is large.

### A constructive test using pair values

[Physical deletion bound](ERDOS_142.md#a-constructive-test-using-pair-values) for all fixed $k$. At the selected bad doubling, test whether the words avoiding popular sums and differences on every consecutive triple can number less than $(3/2-\epsilon)\delta gM$ for one maximum. This would suffice directly without (259). If too many remain, the next test is whether their incidences concentrate on a small number of physical sites per height. Energy alone does not resolve either test.

### Local energy required by cheap height-dependent covers

[The full odd list test](ERDOS_142.md#local-energy-required-by-cheap-height-dependent-covers) permits separate payments at every height. It forces large additive energy in almost every short block if (259) succeeds, for any valid activity bound. Before seeking such covers, test for concentrated representation counts on those blocks. Large energy alone is insufficient, since the representations may miss the required parities. Sparse lists require separate analysis.

### Common deletions on a progression of heights

[Proved for triples](ERDOS_142.md#common-deletions-on-a-progression-of-heights) under the shorter rank bounds below. A common site cover needs asymptotically half the optimizer even with $o(g^2/(md))$ pair payments. Stop pursuing small common covers in this regime. For (259), test whether height-specific covers can be constructed with controlled total capped cost. Any transfer must justify the length selection and the actual pair budget.

### Before a bad doubling

[Selection](ERDOS_142.md#before-a-bad-doubling) reduces the direct joining task to dyadic lengths with a common upper threshold on all the preceding $(\log\log n)^2$ losses. The target is a join losing $o(r_k(n)/\log\log n)$ on these sources. A test needing B1's simultaneous lower bounds at shorter lengths cannot assume them at these new indices. The independent residue obstruction now applies to these indices for every fixed polylogarithmic range of moduli.

### Limit of independent residue-class joins

[Barrier for varying moduli](ERDOS_142.md#limit-of-independent-residue-class-joins). Adding more levels or mixing moduli cannot give a uniform near-lossless join if the classes exclude all mixed progressions before filling and their minimum size grows. A proposed improvement should identify how it coordinates the actual occupied sites, or why it only needs to work on exceptional lengths outside the record argument. The proof uses qualitative density decay.

### A direct joining bound

[Proof](ERDOS_142.md#a-direct-joining-bound-from-omitted-residue-classes). Drop the proposed odd-defect strengthening for arbitrary positive fractions of the source. For $k\ge4$ a direct rank test uses a cover of shorter odd-step progressions in just one row. The omitted-class construction alone incurs a constant loss for fixed $k$. It cannot supply a vanishing halving deficit without another estimate. The triple case needs both rows.

### Many defects through almost every site

[Residue argument](ERDOS_142.md#many-defects-through-almost-every-site). The ambient rank forces many nonzero vectors at actual sites, even after restricting to a positive fraction of an optimizer. Counting total multiplicity cannot distinguish zero from nonzero defects on its own. A further argument for the doubling route must address parity and the alternating pattern. For the score variant verify both the density condition and the degree condition before invoking the conclusion.

### Ambient rank test

[Quantitative exclusion](ERDOS_142.md#ambient-rank-test-for-block-constructions). The restricted digit example is negligible at ambient rank. Enlarging its high set while keeping sparse blocks and few progressions among their indices cannot repair that defect. For any proposed block argument check both occupancy and the number of index progressions first. The missing arithmetic input is control of which tuples of offsets can occur jointly in blocks with progressing indices.

### A gap at the original counting scale

[Proof and insertion test](ERDOS_142.md#a-gap-at-the-original-counting-scale) · [Enumeration](../erdos142-rounding/role_digits.py) · [Results](../erdos142-rounding/role_digits.log). The columns give $k$, repetitions, sites, progressions and degree. The finite check enumerates low blocks independently of the asymptotic estimate.

For a full interval the insertion test requires a maximum $A$ and a linear-size external pool $U$ with no edges using multiple pool sites and at most $2H$ completions per pool site. The block construction only establishes these properties in a restricted universe. In particular an argument for the original first crossing based on $C_H\sim r$ would have to use information beyond the uniform score inequality on the available sites. The smaller sample parameter in the preceding comparison remains valid.

### Small-set counts

[Comparison with A1](ERDOS_142.md#small-set-counts-and-the-penalized-optimum). The first-crossing and score questions agree when quantified over all polylogarithmic powers. The proof leaves a gap at a prescribed power. To exclude A1 failure directly, it now suffices to upper-bound $F_{64kg}$ at every length. The weighted encoding currently pays $o(M/w)$ only when $G/w$ diverges. Invoking the same comparison at a larger price would require a stronger unproved hypothesis.

### Typical sampling prices

[What the sampling argument establishes](ERDOS_142.md#typical-sampling-prices-and-a-later-drop). The shape of the sampled maximum and the small number of winners are generic. A genuine triple example has both properties before an unbounded relative drop. Do not infer persistence to full retention from either property. The distinguishing input would have to address the polylogarithmic scale or the precise supporting-price selection. The covering lemma also identifies the sharp free-set counting consequence required by A1.

### Sampled free sets

[Supporting-price test](ERDOS_142.md#sampled-free-sets-at-a-supporting-price). At N.2 prices one can use the unpenalized sampled maximum because (55) makes deletion cheap on the original witness and (56)–(57) control every competing size. This is more specific than the general fixed-price transfer below. The outstanding issue is whether an interval of nearly constant sampled maxima above rank can occur for the progression system. Monotonicity alone allows a later drop. No implication from a bound at one arbitrary sampled price to A1 is assumed.

### Counting at the score scale

[New comparison](ERDOS_142.md#counting-at-the-score-scale). A1 now reduces to the expected sampled score at fixed $D$ followed by $D\to\infty$. The counting proof uses N.1 and P.2 and supersedes the earlier external entropy input for this transfer. The key unresolved comparison is between the sampled optimum and the original rank. A bound on the largest subset avoiding all retained edges runs in the wrong direction for that comparison. Any construction using the degree cap must account for the original edges omitted by sampling.

### Random thinning

[Uniform transfer](ERDOS_142.md#random-thinning-at-the-a1-price) applies directly to A1. The probability $p=D/H$ and price $D$ are coupled. A new argument must bound the sampled optimum by the original free rank, uniformly over lengths in probability. Simply resampling at a lower price and treating the sampled edge family as the original arithmetic system would invalidate the entropy input. The induced degree bound applies to the retained edges only.

### Weighted subset sum

[All-length comparison](ERDOS_142.md#weighted-subset-sum-at-all-lengths). The random coloring argument controls the entropy cost of allowing progressions, using the published all-length bound on the number of free sets. The remaining difficulty for this approach is obtaining a growth estimate without encoding the extremum. Merely changing temperature or rewriting the same exponential sum would leave that issue intact. For A1 the penalty coefficient tends to zero and the degree-two step fails.

### Elementary selection

The [self-contained selection proof](ERDOS_142.md#elementary-selection-with-a-variable-slope) removes dependence on the archived mixed-prime argument for the first halving. Use fixed $\lambda$ if the proposed contradiction needs persistent score excess. Use the limiting slope only if the rank gap alone suffices. The proof does not validate the sharper finite cutoff in AW. A constant-factor slope improvement cannot exclude arbitrarily small fixed excess on its own.

### Critical path audit

Use the [direct loss comparison](ERDOS_142.md#critical-path-audit) to assess any proposed continuation. The outstanding proof needs an estimate for actual optimizers at selected exceptional lengths. Further improvements in small-instance cover accuracy or the largest tested progression length do not address that estimate.

Prioritize a construction giving a free subset of the parent interval larger than $2(1-\delta)g$ on a selected failure sequence, or an independent proof of the A1 score bound. A new cover approach should first explain why its cost is controlled on those lengths. The earlier experiments below are archived evidence. The current audit checks the implications from B1 and does not reverify the source proof of B1.

### FX

[Proof](ERDOS_142.md#fx-sharing-local-and-global-payments-between-paths) · [Genuine maximum](FINAL_SOLUTIONS_AND_PROOFS.md#fx) · [Checker](../erdos142-rounding/path_cover.py) · [Results](../erdos142-rounding/path_cover.log)

Run `python3 erdos142-rounding/path_cover.py`. On FW's 1,234 nonempty filtered instances with all heights uncapped, exhaustive set cover checks the private costs, a fixed forest and the unrestricted optimum. The fixed forest orders resources by decreasing path count and joins all their paths when acyclic. It attains the optimum 1,066 times. The adaptive rule takes a largest available tight merge using previously unmerged resources. It attains the optimum 1,228 times. Starting afresh with batches of size at most two recovers five of its six misses. These are counts with multiplicities and do not estimate asymptotic frequencies. In the additional examples at lengths 18 and 20 the four- and five-term sources are genuine maxima. The six-term test removes one site for residue injectivity.

Investigate the cost of simultaneous purchases beyond two. The obstruction is that a payment may become useful only after other windows have been hit. A proof needs a lower bound on the total savings available on some actual optimizer list, or an independent way to exclude its residual cover requirements. No bound on the number of payments needed to break cycles is assumed.

### FW

[Path proof](ERDOS_142.md#fw-odd-strides-and-shared-payments-across-runs) · [Upper bound](FINAL_SOLUTIONS_AND_PROOFS.md#fw) · [Checker](../erdos142-rounding/odd_paths.py) · [Output](../erdos142-rounding/odd_paths.log)

Run `python3 erdos142-rounding/odd_paths.py`. For $3\le k\le6$ and $k\le n\le15$ it enumerates all maxima and retains first or last representatives for eligible odd moduli through $n$. The filtered sets need not remain maxima. It checks the path property using every odd stride, and compares consecutive-pair greedy cost and the chain formula to exhaustive covering. Counts include repeated filtered instances. Only triples show savings in this small sweep. The separate two-run construction tests the mechanism at longer lengths.

The consecutive-pair test alone saves at most half the runs. When $R(J)\ge2s|J|$, investigate local payments first, then the exact odd-stride formula on the residual words. A useful next bound must control how many disjoint projected intervals remain after affordable payments on an actual optimizer. The chain formula assumes complete windows and cannot simply be applied after arbitrary deletions.

### FV

[Adjusted grid proof](ERDOS_142.md#fv-removing-the-shift-from-grid-comparisons) · [Payment argument](FINAL_SOLUTIONS_AND_PROOFS.md#fv) · [Checker](../erdos142-rounding/shift_grids.py) · [Output](../erdos142-rounding/shift_grids.log)

Run `python3 erdos142-rounding/shift_grids.py` from the workspace root without disabling assertions. Normalize the odd base step to one modulo 16 as in FQ. For $k\le14$ every even competitor distance has two-part at most eight. Thus all required tests are preserved, with eight possible normalized odd signed heights. The greedy ranking affects only the choice of groups. Exact rational intersections, common endpoints within each valuation and a partition of every enumerated option are checked separately. The last columns compare $k+C$ with $16k$. The fourteen-term run misses the target and gives no impossibility result.

The opposite orientations in FU are now handled together. For an upper bound in (259), investigate where distinct original sites project to the same adjusted value. Their exact differences lie in a finite set of rational multiples of the prescribed shift. Any savings argument must pay for the original sites separately unless a common original endpoint or another admissible payment is proved. At zero shift this discrepancy disappears and the optimizer obstruction remains.

### FU

[Prescribed shifts](ERDOS_142.md#fu-every-prescribed-shift) remove FS's exceptional shifts at the original demand for $k\le5$ and cover zero through $k=15$. For $k=6$ the two signs allow ten heights per pair, giving $6+15\cdot9=141>96$. Investigate whether exact differences between opposite-sign witnesses force enough common site payments to reduce this bound. Separately, a proof of (259) needs a genuine optimizer restriction ruling out the resulting packings. The selection argument supplies only a lower bound under failure.

### FT

[FT](ERDOS_142.md#ft-disjoint-translates-at-prescribed-heights) gives $m^3(m-1)$ simultaneous tests. Their combined cost with cap $s$ per test, local sites per test and global original pairs is exactly $m^3(m-1)s$ under failure. Each uncapped selected word needs a distinct payment by disjointness and global pair uniqueness. Capping all tests attains equality.

Seek a saving for **any** ordered pair of distinct copies, or across tests with shared pair payments. This would refute failure. The case of one copy in both rows remains separate since its shift coefficients vanish. In fact any nonzero shift $d$ loses at least $g/(k-1)$ sites of overlap with $A$. Partition $A$ into maximal runs at stride $|d|$. Each has at most $k-1$ sites and contributes one missing endpoint. Thus near-total overlap cannot transfer FT to the diagonal by negligible deletion. Inequality (259) remains open.

#### Earlier results

**Seven terms at the original demand.** [FO](ERDOS_142.md#fo-full-seven-term-lists-by-balancing-the-conflict-graph) proves full simultaneous lists under B1 failure at $s=\lceil\delta g/112\rceil$ on the same two scales as FN. A rational certificate and eigenvector clock rates replace the insufficient 120 by a bound below 110. Seek an upper obstruction or a uniform estimate for larger lengths. [Exact certificate](../erdos142-rounding/slide7.log).

Six terms at the original demand. [FN](ERDOS_142.md#fn-full-six-term-lists-by-grouping-shifted-words) · [Checks](../erdos142-rounding/slide6.log)

Joint lists at the original demand. [FM](ERDOS_142.md#fm-joint-lists-of-odd-and-even-rows-across-heights) · [Checks](../erdos142-rounding/jointheights.log)

Counting all sites of supporting rows. [FL](ERDOS_142.md#fl-charging-the-omitted-sites-of-the-even-rows) · [Weighted checks](../erdos142-rounding/weightedpaths.log)

Opposite-parity paths. [FK](ERDOS_142.md#fk-opposite-parity-terminals-at-distance-at-least-two-along-a-path) · [Graph checks](../erdos142-rounding/paritypaths.log)

<!--                                                                                                                                                                                                                                                                                                                                           -->

**Avoiding direct odd pairs.** [FJ](ERDOS_142.md#fj-avoiding-direct-odd-pairs-in-the-even-links) proves an arithmetic exclusion and forces at least $(1/80-o(1))T$ site-disjoint terminal paths of length at least two for every allowed choice of even links at the triple threshold. Seek choices that confine those paths to few intermediate sites. [Arithmetic checks](../erdos142-rounding/nonoverlap.log).

**Moving an odd payment.** [FI](ERDOS_142.md#fi-which-odd-payments-can-move) shows that a single additional deletion can separate at most one protected odd pair for fixed links. If it does, that slot can replace either endpoint in an optimum with all other payments fixed. Bound the number of possible replacements or force many payments into the preliminary even cover. [Checks](../erdos142-rounding/robustpairs.log).

**Paths from minimum payments.** [FH](ERDOS_142.md#fh-paths-from-the-payments-of-a-minimum-cover) proves a separator inequality without the component-count loss in (716). If $c$ of $D$ paired payments beyond pins lie outside the odd pairs, (718) forces $D+c$ paths disjoint on surviving slots. Investigate the case of many deleted odd endpoints, where the two-sided requirement is weakest. [Checks](../erdos142-rounding/pairedpaths.log).

**Simultaneous restorations.** [FG](ERDOS_142.md#fg-restoring-deleted-slots-by-changing-component-bits) gives a two-literal obstruction for every payment in a minimum paired cover. Before identifying connected sites, the binary clauses form paths of at most three edges. Inequality (716) bounds how many payments can lose their conflicting paths after common deletions. Seek small separating sets with few requested components per payment. [Checks](../erdos142-rounding/restore.log).

**Disjoint physical paths.** [FF](ERDOS_142.md#ff-two-successive-searches-and-disjoint-physical-slots) confines the paths to a reverse search inside a fixed forward region and enforces disjointness on every slot including terminals. Each downward step in (714) consumes both slots of a site. Seek terminal choices that leave too few such sites for the required span. [Packing checks](../erdos142-rounding/twosided.log).

**Directed growth.** [FE](ERDOS_142.md#fe-directed-growth-from-one-end-of-each-odd-pair) forces at least $(1/4-o(1))T$ short paths at the triple threshold without a cover-size hypothesis. An endpoint-to-center step requires both endpoints in the generated set. Equation (711) bounds total half-span using cancellation at doubly used sites. Seek seed choices or prepayments that make this budget insufficient. [Checks](../erdos142-rounding/directedgrowth.log).

**Shared endpoint payments.** [FD](ERDOS_142.md#fd-shared-endpoint-payments-and-reachable-covers) replaces the large center count in FC with a large minimum slot cover. Otherwise (707) forces many site-disjoint rows connected to odd endpoints, allowing extra steps between endpoint partners congruent modulo four. Test whether the arithmetic of those steps limits reach for a minimum cover. The private-row result in FD.1 requires paired optimality. [Checks](../erdos142-rounding/sharedreach.log).

**Connections to odd endpoints.** [FC](ERDOS_142.md#fc-recoloring-away-from-the-cut-endpoints) proves a dichotomy at the triple threshold. For fixed $\rho>0$ the parity switch either activates more than $(1-\rho)T$ signed centers or forces at least $(\rho/2-o(1))T$ centers with all three row sites connected to odd endpoints in $O_\rho(\log\log N)$ inactive group steps. Seek agreeing links that limit this reach and account separately for large center supply. [Checks](../erdos142-rounding/anchors.log).

**Whole-source interval test.** [FB](ERDOS_142.md#fb-two-parity-thresholds-on-the-whole-source) removes the joint equality assumption at the cost of a half-mass threshold. At the triple threshold an interval containing a fraction $1/2+\eta$ of odd endpoint incidences requires at least $\eta T-o(T)$ eligible signed centers with spans below twice its width. Equation (700) optimizes two thresholds and credits shared payments. Test whether genuine optimizers can supply these centers across all such intervals. [Sweep checks](../erdos142-rounding/nearest.log).

**Short even rows.** [FA](ERDOS_142.md#fa-short-even-rows-near-odd-endpoints) proves that under both triple equalities of EP.3, at least $T_l-o(T)$ distinct signed centers must support residual even rows of span $o(n)$, with at least $T_l/18-o(T)$ site-disjoint rows. The interval bound (696) also tests each region separately. Use (698) to compare the odd span tail with the number of eligible signed centers at each width. The joint equality hypothesis and the missing upper bound limit this route to (259). [Exact checks](../erdos142-rounding/intervals.log).

**A cut with shared slot payments.** [EZ](ERDOS_142.md#ez-a-minimum-cut-that-shares-slot-payments) gives an exact network formula for fixed-middle paired loss. For every choice of even endpoints the triple threshold requires at least $(1/4-o(1))T$ paths through distinct signed center groups with $O(\log\log N)$ groups per path. Seek a link choice with a small separating cut. The contradiction remains open. [Checks](../erdos142-rounding/routing.log).

**Local thresholds for the odd pairs.** [EY](ERDOS_142.md#ey-local-thresholds-inside-even-row-components) chooses a separate cut in each group connected by even rows. Only centers within $h$ of the threshold can need payment. Equation (687) combines these savings with a matching between groups. At the triple threshold (690) bounds the total local overlap excess by compensating deficits and a boundary term. Seek partitions where compensation is impossible. The rank contradiction remains open. [Checks](../erdos142-rounding/localcut.log).

**Separating the uncut pairs.** [EX](ERDOS_142.md#ex-separating-physical-slots-inside-the-uncut-pairs) eliminates the three-pair term in EW using the physical midpoint order. At the triple threshold, any coloring cutting at least three quarters of the odd pairs must leave at least $T/8-o(T)$ even rows meeting fewer than three uncut pairs. Equation (685) also forces a cover cost on their unpaired slots. Seek a coloring violating this cost on genuine optimizers. The general gap remains open. [Checks](../erdos142-rounding/threshold.log).

**Reusing odd payments.** [EW](ERDOS_142.md#ew-reusing-odd-payments-before-contracting-any-links) reduces the exact complementary cost at fixed colors to a family of even rows with maximum matching deficiency. Only odd pairs whose two slots are both requested need remain in the choice problem. Equation (680) constrains the residual incidence counts at the triple threshold. Seek a coloring violating either bound on a genuine optimizer. The contradiction remains open. [Checks](../erdos142-rounding/choices.log).

**Exact complementary costs.** [EV](ERDOS_142.md#ev-exact-complementary-costs-by-contracting-even-rows) links each surviving even center to one endpoint. After the disjointness trim the exact paired cost becomes a maximum cut problem on the resulting parts. Near the triple threshold every such contraction must satisfy (676). Seek links keeping many odd pairs between distinct small parts, so the matching weight beats the loop count. The rank contradiction remains open. [Checks](../erdos142-rounding/contract.log).

**Coordinating odd endpoint components.** [EU](ERDOS_142.md#eu-coordinating-choices-on-the-odd-endpoint-graph) gives a computable upper bound on the full fixed-middle loss. Opposite assignments cancel odd terms and a weighted matching gives a saving in (672). At the triple threshold every preliminary slot set must satisfy (673). Seek a violation using actual even rows and their required signs. This does not yet establish (259). [Checks](../erdos142-rounding/components.log).

**Whole-source switches.** [ET](ERDOS_142.md#et-a-whole-source-switch-with-the-middle-copy-fixed) gives the exact minimum loss (666) when every middle copy is retained. At the triple threshold every cover of residual even rows must force at least $(1/4-o(1))T$ vertex-disjoint paths of length zero or one. Seek a cover reducing the explicit bipartite matching test (669). This modified lift has not yet contradicted B1 failure. [Checks](../erdos142-rounding/middle.log).

**Original rank and even witnesses.** [ES](ERDOS_142.md#es-even-witnesses-forced-by-the-original-rank) shows that near the triple threshold some translated pool of odd endpoints forces physical cover cost at least $(1/8-o(1))T$ from even defects alone. This uses the original source rank. The witnesses can involve sites forbidden in ER. Control the cost of losing those witnesses before transferring the estimate to a switch. The contradiction remains open. [Checks](../erdos142-rounding/endpoint_rank.log).

**Even witnesses at odd endpoints.** [ER](ERDOS_142.md#er-where-the-even-defect-witnesses-must-occur) gives an exact graph formula for a fixed switch and a lower bound for choosing the switch adaptively. At joint equality, if a positive fraction on the $T$ scale of odd endpoints lack enough even center witnesses, then the graph of even rows joining those deficient sites must have more than any fixed multiple of $T$ edges. Seek an upper bound on this restricted graph together with a deficit of center witnesses. The contradiction remains open. [Tests](../erdos142-rounding/ports.log).

**Switching one residue class.** [EQ](ERDOS_142.md#eq-independent-switches-inside-one-residue-class) proves the finite bound (655) by changing individual copy positions and pairing complementary assignments. At joint equality, every parity cut must leave even-defect covers satisfying (656), after excluding copies already paid by odd rows. Seek an upper bound for the residual covers or a more profitable cut in (654). This does not yet contradict the gap or establish (259). [Checks](../erdos142-rounding/switch.log).

**Joint divisibility at one height.** [EP](ERDOS_142.md#ep-joint-divisibility-at-one-height) proves (645)–(650) for composite moduli and prime powers. At the triple threshold with $225\mid h$, at least $1/24-o(1)$ of the same rows have all sites congruent modulo 15. At equality up to vanishing error, all but a vanishing fraction of rows sharing any prime factor with the modulus must have sublinear span. The sharp symmetric law for the zero-drift residue tests is unique. Check its compatibility with actual signed centers and slot intersections. No contradiction to the B1 gap is established. [Checks](../erdos142-rounding/joint.log).

**Divisibility of short spans.** [EO](ERDOS_142.md#eo-divisibility-of-short-spans-at-square-multiples) combines a modular ordering with a staircase drift. At $p^2\mid h$ for fixed odd prime $p$, near the triple threshold at that height, at least $1/(p+1)-o(1)$ of rows must lie within residue classes modulo $p$. Equation (643) also localizes this to short spans. Compare the actual counts with (642) before assuming near equality. A uniform residue model meets the lower test and (259) remains open. [Checks](../erdos142-rounding/shear.log).

**Opposite residue orders.** [EN](ERDOS_142.md#en-opposite-residue-orders-and-a-signed-center-test) proves a pointwise cut inequality (637) and a signed Fourier bound (638). Near the triple threshold, a multiplier cutting half the endpoint pairs on average forces small signed center imbalance. Look for an admissible multiplier violating (639), keeping the common slot savings. These rank tests use modified lifts and leave (259) open. [Checks](../erdos142-rounding/opposite.log).

**Endpoint spans at the triple threshold.** [EM](ERDOS_142.md#em-a-staircase-lift-and-a-restriction-on-short-spans) proves (633) by shifting both copies by a common staircase function of their source. At $T\sim(8/3)\delta g$ under B1 failure, for every fixed $0<a\le1$ at least an asymptotic fraction $a/32$ of the rows must have span at most $an$. Combine this with EL's disjointness test and the locations of genuine optimizer sites. The span distribution alone admits continuous models and (259) remains open. [Checks](../erdos142-rounding/stairs.log).

**Shared physical copies.** [EL](ERDOS_142.md#el-sharing-physical-copies-under-unit-averaging) proves the joint probability (629) for two rows sharing an endpoint. With $T$ defect rows and minimum physical slot cover $\rho$, the mean bill is at most $T/2+\rho/4+o(T)$. Near equality at the triple threshold $T\sim(8/3)\delta g$ under B1 failure forces almost all rows to have disjoint physical copies after discarding $o(\delta g)$ rows. Seek a quantitative overlap bound or control of larger row counts on genuine optimizers. This does not establish (259). [Checks](../erdos142-rounding/shared.log).

**Averaging the lift over units.** [EK](ERDOS_142.md#ek-averaging-the-signed-center-cost-over-units) bounds the mean center cost by $H-H^2/(4T)+o(H)$ for $T$ assigned local triples grouped into $H$ signed centers on a separated source. At a triple B1 gap this forces at least $(8/3-o(1))\delta g$ odd-defect supports per trimmed height. Seek a smaller weighted count using the actual endpoint increments in (623)–(626). This tests rank through a modified lift. The original (259) remains open. [Exact checks](../erdos142-rounding/units.log).

**Full lists or a sparse remainder.** [EJ](ERDOS_142.md#ej-a-sparse-remainder-if-simultaneous-packing-fails) shows that the EI weight obstruction already requires a local matching below $\lceil4s/3\rceil$. For every fixed $k$, a common random marking gives the full simultaneous packing if each height still has $16ds$ supports after any $k(s-1)$ site deletions, where $d=\binom k2(\binom k2-1)$. Under B1 failure, failure of this packing forces an induced family of bounded degree and large cover number in (622). Test that alternative using optimizer structure. The upper estimate (259) remains open. [Search checks](../erdos142-rounding/exposure.log).

**Five terms and dense height sets.** [EI](ERDOS_142.md#ei-counting-admissible-slots-and-retaining-dense-height-sets) rules out simultaneous left or right extensions of a shared pair at different heights. This lowers the five-term bound to $75<80$, reaching the original demand on full lists under the hypotheses of EH. For every fixed length the weighted coloring argument (619) retains a fixed fraction of any nonnegative height weights with no pair reused. See EJ.1 for a restriction on this weight test. The upper bound (259) remains open. [Slot counts](../erdos142-rounding/slots.log).

**Four-term crossing words.** [EH](ERDOS_142.md#eh-site-capacities-before-selecting-crossing-words) extends EG to the original per-height demand for $k=4$. A maximal collection with site degrees at most four has at least as many members as the minimum site cover. Random priorities then select disjoint supports without reusing a pair across lists. The closed neighborhood bound is $43$, below the threshold $64$. The BF.3 scale retains its density hypothesis. Equation (616) gives shorter lists without AG.2. Seek an independent obstruction to these simultaneous packings. This establishes a necessary lower bound under B1 failure, leaving (259) open. [Finite checks](../erdos142-rounding/capacity.log).

**Full height lists for (259).** [EG](ERDOS_142.md#eg-simultaneous-crossing-packings-on-full-height-lists) proves that under the triple B1 gap, every height on each of $B=\lfloor Q/(m^2gL)\rfloor$ disjoint BF lists must support $s$ site-disjoint crossing words with no original pair reused anywhere. Averaging over moduli avoids earlier pairs. Within one list, random priorities in a graph of degree at most six suffice simultaneously at all heights. For larger $k$ the result uses BF.3 and a reduced demand. An independent upper bound on how many lists admit such packings would be needed for a contradiction.

**Repeated bases and pair avoidance.** [EF](ERDOS_142.md#ef-repeated-residues-and-pair-avoidance-across-moduli) proves (609)–(612) for every fixed $k\ge3$. Injection modulo $pT$ suffices for the lift. A fixed pair has some nonzero completion error in every eligible tuple, so averaging over $T$ bounds the expected number of its completions by $O_k(\eta)$. Under B1 failure, even with one divisor repeated, $J=\lfloor R/(L\eta)\rfloor$ distinct moduli must each support $(1-o(1))\delta g/k$ disjoint surviving tuples without any repeated pair across lists. This statement takes no initial exclusions. The proof allows exclusions at a quantified cost. The ordinary pair count still accommodates these lists. Seek an upper bound using simultaneous constraints on the errors (610) within each list. The crossing-word estimate (259) remains open. [Checks](../erdos142-rounding/repeated.log).

**Original levels and divisibility.** [EE](ERDOS_142.md#ee-restricting-ordinary-orders-by-the-original-levels) eliminates mixed words by moving all sites to even representatives. For each $p\le R/2$ only even-step base progressions whose original level second differences are all divisible by $p$ survive, with exact probability $1/((k-1)R)$. Equations (606)–(608) give a rank test and necessary fractional packings. No divisor with a sufficiently small surviving family has yet been proved to exist. [Checks](../erdos142-rounding/slopes.log).

**Coloring the base representatives.** [ED](ERDOS_142.md#ed-coloring-the-base-representatives) proves that lifting by colors from a progression-free palette at spacing $3T$ leaves exactly monochromatic base progressions before clipping. This gives a direct sufficient rank test and forces the edge lower bound (603) under B1 failure. The maximum-degree test can succeed where EC.2 stalls. Control of the ordinary base edges for genuine optimizers is still missing. [Checks](../erdos142-rounding/palette.log).

**Repeated residues across optimizer choices.** [EC](ERDOS_142.md#ec-a-common-allocation-when-the-union-has-repeated-residues) proves the shared pair budget remains valid for alternative representatives modulo $(2m+1)q$. Each ordered progression forbids at most one choice for its last site. Equation (600) gives a direct rank test if successive low-degree removals leave no mixed order. The remaining mixed orders have not been eliminated. [Checks](../erdos142-rounding/levels.log).

**One-height test across optimizer choices.** [EB](ERDOS_142.md#eb-a-single-height-test-without-fixing-a-projection) assigns pair capacities before choosing an optimizer. A strict saving in (593) at one height on one maximum suffices for (259) after common deletion. Under B1 failure, fractional packings of actual rows at demand $8s$ would obey (596) even for different maxima selected at different heights within the separated family. This removes the projection choice for the actual-row test. It leaves the strict saving unproved. [Finite certificates](../erdos142-rounding/quotas.log).

**Switch conflicts for all fixed lengths.** [EA](ERDOS_142.md#ea-fractional-switch-conflicts-at-every-fixed-k) extends BZ.3 to every fixed $k\ge3$ on the common BF modulus. B1 failure forces simultaneous fractional packings of the same-height conditions (370) at demand $4s$, for every directed switch system of two genuine parents. This concerns fractional conditions, not integral words. The upper test now needs only a strict fractional saving on same-height conflicts. No such uniform saving is proved. [Exact checks](../erdos142-rounding/conflicts.log).

**Full fractional threshold.** [DZ](ERDOS_142.md#dz-strict-fractional-savings-suffice-after-common-deletion) proves for every fixed $k\ge3$ that any strict saving $F_1(H_q)<ms$ on the original BF system yields (259) after an allowed common deletion. The proof checks the harmonic cost bound by [integer arithmetic](../erdos142-rounding/harmonic.py) below 16,000 and analytically thereafter. It remains to exclude the simultaneous fractional packing (588) by independent arithmetic, or find a saving directly. This is a reduction, with the general BF density hypothesis unchanged.

**Constructive upper bound for (259).** [DY](ERDOS_142.md#dy-a-constructive-upper-bound-for-the-combined-cost-at-every-length-k) rounds fractional local, shared pair and height payments together for every fixed $k\ge3$ on the BF source. Equation (580) gives an explicit cover cost from any feasible weights. The worst-case factor in (581) is at most $k/2+1+H_{\binom k2}$ with $H_d$ the harmonic sum. The outstanding step is to find weights giving a strict saving at the original demand on genuine optimizers. [Numerical checks](../erdos142-rounding/check.log).

**Binary recovery under B1 failure.** [CU](ERDOS_142.md#cu-binary-recovery-on-a-large-set-of-endpoints) shows that (475) requires savings of order at least $\delta g|J|$ on BF.3. Even after $ms$ global pair payments a large endpoint set remains. Given its ordered equations with signed heights, one root per component determines all endpoint coordinates by (480), with outside middles supplied for triples. The next issue is to restrict the possible equations and signs independently of those coordinates. This does not prove (259). [Checks](../erdos142-binary-recovery/check.py).

**Combined payments in (259).** [CT](ERDOS_142.md#ct-a-bounded-search-for-savings-over-a-matching) proves that a saving of $b$ over the two-row matching cost, if attainable, can be witnessed by larger payment groups involving at most $6b$ rows plus a residual matching. A first saving can require two simultaneous triples. This applies to all $k\ge3$ for fixed uncapped heights. Estimate the deficit (475) on genuine optimizers and seek disjoint groups meeting it. No uniform saving has been proved. [Arithmetic examples](../erdos142-row-matching/checks.log).

**Same-parity payments in (259).** [CS](ERDOS_142.md#cs-a-matching-formula-for-same-parity-payments-in-259) gives an exact residual matching problem for four terms after fixing local payments, opposite-parity pairs and capped heights. On the injective moduli the graph splits into two families of paths and cycles. For $k>4$ the first four positions give an upper test. Seek a bound on the component imbalance or matching deficiency in (471) at the original demand. [Checks](../erdos142-parity-pair-graph/check.py).

**Independent parity rows.** [CR](ERDOS_142.md#cr-independent-parity-rows-and-nearby-source-blocks) gives a distinct-start cover (465) and a source-only alternative (468) for $k\ge6$. Either long blocks are numerous or the two parity classes support many nearby pairs of shorter blocks with equal step. Test whether overlapping height sets in (465) keep the mixed cost small when the ordinary row costs are small. The alternative remains compatible with B1 failure. [Checks](../erdos142-row-alignment/check.py).

**Parallel extensions over long intervals.** [CQ](ERDOS_142.md#cq-counting-parallel-extensions-over-a-long-interval) proves (459)–(463). Under B1 failure for $k\ge5$, even after deleting $\delta g/4$ source sites, at least $\delta n/(\log\log N)^\varepsilon$ ordinary blocks must have surviving extensions for each fixed $\varepsilon>0$ eventually. This uses no AG.2. For $k\ge7$ both step classes require parallel pairs. The next step is to bound the weighted sum in (462) using the locations of these pairs. Neither (259) nor B1 is proved. [Finite checks](../erdos142-parallel-extensions/check.py).

**One test for both step classes.** [CP](ERDOS_142.md#cp-paying-for-both-step-classes-with-ordinary-source-triples) replaces the separate even-step cost in CO by a weighted count of shorter source progressions for $k\ge5$. On one BF modulus an eligible even-step progression can serve only one test and an odd-step progression at most two. Seek a small preliminary deletion for which the residual counts violate (458). This upper bound remains open. [Checks](../erdos142-triple-anchors/check.py).

**Period-four lift.** [CO](ERDOS_142.md#co-a-period-four-lift-and-ordinary-four-term-progressions) removes compulsory change payments for $k\ge6$. For $k\ge7$, (451) separates the two shorter parity-row costs from a weighted count of ordinary four-term progressions. Seek a mean even-step cost below the gap and test the residual blocks against (452). Neither bound is settled. [Checks](../erdos142-period-four/check.py).

**Compulsory centers and matchings.** [CN](ERDOS_142.md#cn-counting-the-compulsory-centers-in-the-phase-construction) splits the phase-specific change payments for $k\ge4$ into compulsory copies and a bipartite matching cost. Count the displaced extensions of ordinary $(k-1)$-term progressions in (443), then test the required mean matching size (445). The uniform estimates remain open. [Offset checks](../erdos142-change-centers/check.py).

**Phase intervals for all lengths.** [CM](ERDOS_142.md#cm-exact-phase-intervals-for-every-fixed-length) characterizes lifted progressions by two gaps and a starting interval. Equation (440) charges one forced center copy per signed site and phase. Seek a unit and assignment with total interval size strictly below the B1 threshold. The uniform estimate remains open. [Checks](../erdos142-phase-words/check.py).

**Ordering residues before doubling.** [CL](ERDOS_142.md#cl-ordering-residues-before-doubling) gives an exact survival criterion (433) and a direct rank test (434) for triples. Seek a unit and a common phase minimizing the number of charged center copies, allowing for the boundary. A trimmed finite example saves two deletions. The target construction changes, so this does not prove (259) on the original family. [Checks](../erdos142-phase-order/check.py).

**Reverse cuts for triples.** [CK](ERDOS_142.md#ck-reverse-cuts-cyclic-windows-and-the-second-rank-difference) separates long crossings from local cyclic triples and pairs at distance $h$. Any cheap cover must satisfy the two-sided window and rank tests (426)–(430). For an upper estimate in (259), seek a common cover of the reverse crossings and cyclic windows in (425). This remains open. [Finite checks](../erdos142-reverse-cuts/check.py).

**Interval cuts for odd defects.** [CJ](ERDOS_142.md#cj-odd-defects-as-crossings-of-interval-cuts) represents all triple supports of odd defect $h$ by cuts in length $n+h$. The upper test (422) requires only crossing covers. Seek a small union of projected payments across the grid, counting repeated sites once. The intermediate rank gives lower bounds (423)–(424), but the required upper bound remains open. [Checks](../erdos142-odd-cut/check.py).

**Distinct centers for triples.** [CI](ERDOS_142.md#ci-distinct-old-centers-after-removing-an-odd-defect) shows that after deleting an odd defect, the remaining translated candidates must support a forest with distinct old centers and at most the rank deficit many components. Test (420) with the actual local deletions. The pools may be empty, so this gives no uniform saving yet. [Finite checks](../erdos142-midpoint-core/check.py).

**Weighted local covers.** [CH](ERDOS_142.md#ch-deterministic-local-costs-and-slack-at-the-original-demand) brackets the pair cost using one fixed collection of bounded groups for every residual list. On the BF family, (415) for a nonempty set of heights suffices for a strict saving after enlarging the common deletion within its allowance. For the unchanged instance use the upper sum in (413). The missing arithmetic step is to prove (415) independently of the assumed gap. [Finite checks](../erdos142-ticket-average/check.py).

**Bounded groups for every fixed length.** [CG](ERDOS_142.md#cg-bounded-groups-for-all-pair-payments) proves (406)–(411) on the BF injective family. For any fixed tolerance the residual pair cost is approximated by summed exact costs on bounded sublists with no shared pair across sublists. Local payments and caps stay shared globally. Seek a preliminary choice for which every such collection falls below the threshold in CG.3. The relative error can miss a one-payment saving, and (259) remains open. [Overlap checks](../erdos142-affine-cells/check.py).

**Triple pair payments.** [CF](ERDOS_142.md#cf-opposite-parity-pairs-form-a-pseudoforest-for-triples) gives the exact cost (402) after local payments. Each opposite-parity component has at most one cycle. A prime choice makes the relative matching error in (405) $O(Q^{-1/3})$ under BF.3. Seek local and same-parity payments that reduce the remaining matching size by more than their cost plus the cycle allowance. This saving is unproved. [Checks](../erdos142-pair-forest/check.py).

**Common-step covers.** [CE](ERDOS_142.md#ce-covering-arithmetic-segments-with-the-same-step) gives the matching upper bound (398) for (259) and the step-count test (400)–(401) for independent shifts. On BF moduli the chosen within-row pairs cannot pay across heights. Test other index distances first, then bound the residual matching. A uniform strict saving remains open. [Checks](../erdos142-step-runs/check.py).

**Independent row shifts.** [CD](ERDOS_142.md#cd-independent-parity-shifts-in-the-two-rows) proves (390)–(395). For $k\ge5$ five entries recover both shifts and the height. Under B1, either more than half the shifts require large ordinary covers or the array forces order at least $M^3\delta g$ distinct five-entry prefixes. For $k=4$ the corresponding lower bound is of order $M^2\delta g$. Test the first alternative by bounding ordinary covers and the second by counting extensions with the common step in (392). Neither exclusion is established. [Finite checks](../erdos142-independent-shifts/check.py).

**Counting full words without a modulus.** [CC](ERDOS_142.md#cc-a-larger-translation-array-for-counting-actual-progressions) proves (385)–(389). Under the B1 gap and the density condition of CC.3 one can use order $n/(\log\log N)^{1+\zeta}$ tests, even repeating one height. Each test forces disjoint full words. Their consecutive triples cannot recur across tests, though pairs can. Seek an upper bound on the participating sites after removing repeated indices by (387). The combined upper bound (259) remains open. [Finite checks](../erdos142-parity-array/check.py).

**Translation arrays, (381)–(384).** [CB](ERDOS_142.md#cb-many-translations-at-each-height) separates the defects of different tests. Under the BF density and B1 gap hypotheses, for fixed $0<\eta<1/2$ and $\rho=g/n$ this gives $M\sim\rho^{-1/2+\eta}$ tests with at least $(1-o(1))\delta g/3$ paths each and globally distinct marked pairs. The tests use separate switches. To contradict the gap, seek an upper bound below $M(b-|Z|)$ in (383) by counting only triples extending to active progressions. This bound and (259) remain open. [Checks](../erdos142-shift-grid/checks.log).

**Translation checkpoint.** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) separates two tests. For (377) keep one translation for all heights and count the forbidden choices caused by the frozen boundary. For (378) discard the boundary, use $t=4h$ separately and seek a separator smaller than the rank gap. In the parity trial separate ordinary crossings of defect $8h$ from mixed crossings of defects $3h,5h$. Target the number of distinct path indices needed to intercept both kinds. The marked pairs in (380) alone need not be mixed payments.

**Conflict checkpoint.** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) returns to the original cost (259). Seek two maxima with few rows confined to the intersection. After covering those rows, try to concentrate incompatible omission pairs on a small set of actual payment resources in (370). Use the residual perfect matching test in BZ.5 to change the ordinary projection. A global pair can pay only when both sites occur in one constituent row. Without a common projection use (375), including larger obstructions. The conditional packing (374) is a lower bound that the independent upper estimate must contradict.

**Parity checkpoint.** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) gives two tests at budget $J=d_0-2d$. First choose the odd omissions to reduce the cost of hitting pin labels. For $k=3,4$, look for a small cover of ordinary labels projecting to equal-parity pairs on paths joining the ends of mixed terminals. Every surviving odd cycle needs such a pair. In (368) weight common sites twice. For larger $k$ account for the extra pins in BY.4 or use (367) directly. The target is a total below $J$ in BS near equality. The larger-loss branch and the identical-copy cost (259) remain separate.

**Insertion checkpoint.** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) gives a test before choosing any omissions. Start with the new even sites $X$. Separate singleton obstructions, including blockers avoiding every label. For the remaining $u$ sites compare the distinct minimal external supports with $u^2/(4d)$ when $u\ge2d>0$. For (360) seek a set of $o(G)$ physical sites after whose removal every remaining minimal obstruction uses only ordinary progressions. Keep the original labels fixed while removing blockers. This targets BS near equality only.

**Simultaneous packing checkpoint.** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) reaches the original demand on all BF heights for triples and four terms under the BF hypotheses. Seek a compatible even set $C$ and a projection for which every candidate packing has some representatives $T$ and some $U\subseteq W$ with $|N_H(U)\setminus T|<|U|$. This would contradict the rematching conclusion. Alternatively find a cheap terminal cover in (352). For $k\ge5$ the full-family constant in (356) still loses too much. The subprogression result BG remains available.

**Restoration checkpoint.** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) applies without assuming large overlap. For each ordinary projection fix its matching before testing mixed conflicts. Seek a set of $o(G)$ physical sites meeting all witnesses of depth $\lceil4s/G\rceil$ in (349). Count the progressions that supply each arc and terminal. A site used only in defining the matching does not remove the routed arc. The larger-loss case remains separate.

**One-row checkpoint.** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) recovers an allowance $G/2+o(G)$ in the BS near-equality case. At height one put a genuine free maximum in the even row. Test the remaining odd-row cost (341) against $G-d_1$. For (343), first measure $s$ for a maximum with largest overlap with the old even row. If $s=o(G)$, seek a positive fraction of available sites with bounded conditional degree. If overlap is poor, (341) still applies. This is a separate route from the identical-source bound (259).

**Shorter-rank checkpoint.** [BT](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) yields a test at reselected lengths. In the many-step alternative compare the actual crossing counts in (330) with the deficit $d_i$ in (334). Seek a step where the deficit fits the BR budget, or a cover using both copies with different omissions. In the complementary case (336) excludes BS near equality but leaves growing-price excess unresolved. The fixed positive loss alternative also requires a separate argument.

**Transition checkpoint.** [BS](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) uses the additional price in (324). At near equality test the induced matching against F, using (328) for larger multipliers only with the extra dyadic hypothesis. Check whether the disjoint parent edges, with $o(G)$ crossing either partition, admit a local enlargement. At the shorter length the BR price has only $o(g)$ omission indices, which can still exceed the demand. For prices above the transition subtract the full deficit in (326). Separately seek a cover in the larger-loss branch where this matching conclusion is unavailable.

**Omission checkpoint.** [BR](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) supplies a matching test on shorter optimizers. At price one seek a grouping in (318) below the threshold in (259). At the price in (321) charge the size deficit first and test (320) with the actual clipping and pair counts. Inspect which groups share eligible omission indices. A large matching requires many independent choices, and BQ does not guarantee these choices at the shorter length. Separate that sparse case from the case of many ordinary edges.

**First-halving checkpoint.** [BQ](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) retains the original cap and allows any fixed $c<\log a$ at starting excess $a$. Use the actual loss in (313) when testing the one-height cover. At near equality test (316) by comparing parity and consecutive restrictions of the same optimizer. Both have deficits negligible on the scale $e/t$. A contradiction limited to this case leaves larger losses unresolved. Do not impose (57) on this price without an additional argument.

**Two-partition checkpoint.** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) excludes near equality at every $q$ above $(1+\epsilon)\log N$ through $T$ on BO lengths. Use (309) to select a halving with a certified gap. Test covers at that actual pair of lengths with its own clipping costs. A cheap first height only at the original length need not occur at the selected index. For smaller $q$, test the simultaneous divisor conditions (307) against occupancy of the same optimizer. The fixed-$q$ cases and the upper bound in (259) remain open.

**Joint selection checkpoint.** [BO](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) gives the row penalty (299) and stability estimate (302) at the same length as a halving gap. In the small-loss case test whether a priced maximizer satisfying (57) can have positive edge shares in both parity rows and both consecutive halves. At the minimum slope, focus on steps divisible by two inside the two halves. Outside the small-loss case, seek an upper bound at the enlarged demand using the actual loss. Keep the priced parent distinct from a free half-set. BN and BO need not choose the same length.

**29 December checkpoint.** [BN](ERDOS_142.md#bn-restarting-b1-at-a-short-row) allows any fixed row floor $b<1$ close to one under A1 failure. Choose $b$ before the excess $a$ and the sequence. Do not assume the archived low prime mean at a fixed threshold below $b$ on that selection. Test (166) at the actual gap $\Delta$, which may shrink relative to the chosen floor as $b$ changes.

For (259), separate the two cases in (296). When $A(N)>1+\epsilon$ and $b>1/(1+\epsilon)$, seek a single height with cover $o(g)$ or a cost below the enlarged cap for $D$ bounded. When $A(N)\le1+\epsilon$, retain the original demand and test directed switches on genuine maxima with the exact clipping loss. A contradiction in only one case leaves A1 unresolved. [Review and checks](../erdos142-review-2026-12-29/README.md).

**Switching checkpoint.** [BM](ERDOS_142.md#bm-a-directed-cut-bound-over-genuine-optimizers) lets a directed cut choose among genuine maximum sources. Test both parents and the allowed switches. Use the true height multiplicity after switching. The first target is a cut in (288) with the height payments included and total below (259). Alternatively seek the bound (287) using grouped payment events. The examples in BK and BL rule out recovering the exact cost from marginal residue counts alone.

**Combined cost checkpoint.** [BF](ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion) restricts the search to a source with distinct residues where a pair is active on at most $k$ heights. Seek a direct arithmetic construction covering the realized crossing words at one height for less than $ks$ sites before using up the common deletion budget. On other moduli use [BH](ERDOS_142.md#bh-the-exact-saving-from-sharing-deletions) to measure savings net of both excess costs. Optimizing one side first can lose the only saving. [BG](ERDOS_142.md#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) shows what any proof via lack of simultaneous packings must overcome.

**Testing (259).** [BE](ERDOS_142.md#be-testing-259-by-residue-classes) separates costs at heights divisible by one odd modulus. Use the same retained heights across columns. Bound the realized crossing words directly and allow them to share sites with internal words. By (264), restricting the occupied residues to a modular free set would already cost too much on most moduli under the stated sampling scheme. A modular witness alone gives no prescribed ordinary lift.

**Odd heights checkpoint, 27 December.** [BD](ERDOS_142.md#bd-odd-defects-and-bipartite-matchings) optimizes projections onto opposite-parity pairs. The exact identity (253) means that replacing a cover by a matching still requires an arithmetic estimate. Seek a specific projection and cut costing less than $\delta g-b_h/2$ on one full clipped height, or a common pair set and cuts meeting (259). Use (257) for consecutive odd heights in the triple case.

**Packing checkpoint, 27 December.** Use [BB](ERDOS_142.md#bb-pair-covers-and-the-cost-of-stopping-the-rounds) to seek prices with $T_s=o(M/r_k(M))$ at the original demand $s=\lceil\delta g/(16k)\rceil$. The converse uses $2ks$ and cannot be applied at unchanged demand. For triples check any proposed argument against [BC](ERDOS_142.md#bc-what-optimality-alone-forces-for-three-terms). A successful small odd packing bound must accommodate (252) and distinguish the two multipliers in (251).

**27 December checkpoint.** [BA](ERDOS_142.md#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) bounds how many heights can use a fixed pair of sites. The next test is to bound the number of rounds of (243) on an actual maximum free half-set. A useful upper bound must beat the proved lower bound, even after one common deletion. Retain the forced relations of (240) when testing configurations. The quantitative assumption in AG.2 enters only the strengthened version.

**Next proof target, 26 December.** [AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) gives a one-length test (227). [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) gives a single-height test per doubling in (231). The first free halving alone would suffice for a contradiction if two optimal sets could be interleaved at one odd height with total repair and clipping cost $o(r_k(\lceil N/2\rceil)/\log\log N)$. For triples, AZ.8 forces disjoint representations of a common exact sum for every prescribed class over a range of odd moduli. Use (238) to count each site only once across different moduli. The missing estimate is an upper bound on the weighted losses from discarding types and clipping. Keep the dependence of the exceptional heights on the set explicit.

**Exact occupancy checkpoint, 26 December.** [AR](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) obtains a rank-only test at a common price and bounds a weighted sum of inverse powers of the rank ratios in (199). Check any proposed proof against [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight). Affine restrictions of real sets alone permit zero qualifying primes. Use the freedom to insert or exchange sites outside the generating sets, as in AU, and retain the reoptimization saving from (193). The missing step is to force a violation of (197) or (199), or rule out a failure by a different argument. The initial scores excluded by AV cannot supply the prime family. [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) permits the cutoff $(4/3)H\log N$. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) uses partial partitions to beat the full-partition obstruction at positive penalty fractions. Track the fraction $e/(v C_v)$ explicitly when applying these results.

**Prime weight checkpoint, 26 December.** [AN](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) counts the primes certified by one shorter interval. Seek witnesses at common $t,\eta$ and count their union without multiplicity. The model (176) survives comparisons of integer step counts even under repeated subdivision. A possible next test is to retain the exact occupancy and edge counts of the restricted parent set in each row, including how the same occupied pairs determine triples across different moduli.

**Threshold checkpoint, 26 December.** [AM](ERDOS_142.md#am-an-exact-threshold-for-166) separates the individual strict test from the required prime weight. An endpoint test is only sufficient. Use the exact inverse ratios in (168) and compare the same tolerances with (170). The next missing input is an upper bound on enough shorter rank or row-score curves under B1. A single successful prime or another upper bound on the qualifying weight does not prove that input.

**Nonflat checkpoint, 26 December.** [AL](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) proves a common comparison across all prices. The earlier two-line score model fails it. Use AL.4 for a new numerical test. The immediate target is a lower bound on the missing row score in (166), or a contradiction from the simultaneous row optimizers when that shortfall stays small. Keep the rank gain and the reduced-price score gain separate.

**Squared-window checkpoint, 26 December.** [AK](ERDOS_142.md#ak-squared-window-deviations-overcome-bounded-additive-errors) excludes the bounded perturbation of AJ.3. Stop using that profile as a surviving test. Use AK.4 to test any argument based only on the largest rank deviation. The open problem is to control nonflat profiles on the same selected lengths, possibly by retaining the individual stride contributions before taking the maximum over lengths.

**Shared-site checkpoint, 26 December.** [AJ](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) rules out the exact AI profile using sliding windows. Use the perturbed profile in AJ.3 for the next test. A single unit of slack in the middle rank can absorb the entire free-set charge. Seek a bound that controls multiple window deficits jointly without paying that unit per window. The selected-length argument must work without assuming a plateau.

**Block checkpoint, 26 December.** [AI](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) proves the sharper score count and exhibits a numerical model saturating its order. For any proposed contradiction, check first whether it also applies to the model in (157). A useful next test must use additional information. For instance derive restrictions on how the same occupied sites can support the joint counts for intersecting residue classes, before summing away their identities.

**Joining checkpoint, 26 December.** [AH](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces) proves the finite minimum and the desired rate on most dyadic blocks. Both halves must be allowed to lose sites. Focus next on why fixed score excess could or could not concentrate in AH.4's exceptional blocks. A result about typical lengths alone cannot finish step 1.

**First question.** If an interval really has a fixed excess at price $H$, can the same interval retain it after every useful subdivision? Start with B1 and B2. Keep a separate search for examples that defeat the proposed estimator. The immediate deliverable is a proof or obstruction at the scale below.

## What the public evidence supports

These are distinct published examples. The plan below is our adaptation. The reports do not establish a single internal OpenAI procedure.

| Public example | What happened | Action for #142 |
|---|---|---|
| [OpenAI and collaborators, early science experiments, §§II.2 and IV.1](https://cdn.openai.com/pdf/4a25f921-e4e0-479a-9b38-5367b47e8fd0/early-science-acceleration-experiments-with-gpt-5.pdf#page=54) | Literature searches used mathematical statements. For #848 an AI suggestion about one exceptional element combined with prior public comments and human arguments. The authors also describe missed obstructions. | Search by inequality and regime. Ask what one exceptional interval forces on all its subdivisions. Preserve failed steps with witnesses. |
| [OpenAI, unit-distance problem](https://openai.com/index/model-disproves-discrete-geometry-conjecture/) | A general reasoning model found an infinite construction using algebraic number theory. External mathematicians checked the proof and wrote companion remarks. | Give disproof of A1 its own track. Require an unbounded family and an independent check of its denominator. |
| [OpenAI, AI as a Scientific Collaborator, p. 9](https://cdn.openai.com/pdf/f4b4a5da-b2de-418d-9fcd-6b293e9dc157/oai_ai-as-a-scientific-collaborator_jan-2026.pdf#page=9) | The report describes informal proof generation followed by formalization and correction in Lean. | Write down the exact theorem before formalization. Compare the checked statement with the intended quantifiers and assumptions. |
| [OpenAI, Quasipolynomial Bounds for Arithmetic Progressions](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) and [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) | The manuscript states a quantitative bound on $r_k$. The selected formal statement concerns divergent reciprocal sums. | Use the quantitative estimate as a named external hypothesis in AG. Test separately whether any argument controls ratios at nearby lengths. |

## What must be proved

Fix $k\ge3$ before taking limits. Specify $f_k$ independently of the unknown optimum. Require $r_k(N)/f_k(N)\to1$ over all integers. The [formal-conjectures entry](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/142.lean) labels the problem open. Its displayed answer placeholder has only an $N$ argument. Our formal target must explicitly allow dependence on $k$. The original problem page was inaccessible during this review.

Use the notation of [A](ERDOS_142.md#a-the-estimator). The local candidate is $D_G$. A1 would imply its asymptotic correctness by the finite squeeze in A2. A3 supplies the separate approximation algorithm. Keep these obligations separate.

Two nearby results delimit the search. [Morris, Ortega and Rué, Theorems 1.3–1.4](https://arxiv.org/html/2607.17746v1) distinguish a sharp counting exponent on a subsequence for $k\ge5$ from a constant-factor exponent for every length. [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21) addresses typical lengths. Check the exceptional lengths themselves before using any counting theorem. A statement on logarithmic density one can miss every member of an unbounded exceptional sequence.

## Work in priority order

### 1. Try to close B2 on the lengths chosen by B1

Assume $C_H(M_0)\ge a r_k(M_0)$ along unbounded $M_0$ for one fixed $a>1$. Reproduce B1's selection, including its change of price and rounding. At the selected $N$ put
$$
 T_j(N)=\frac{\log\log N}{\log j}
 \log\frac{\rho_k(\lceil N/j\rceil)}{\rho_k(N)} .
$$
B1 gives $\liminf T_j\ge\log a/(2(4k-3))$ for every fixed integer $j\ge2$. Start at $j=2$. Seek a subsequence with limsup strictly below this constant. A bound tending to zero suffices.

* First write the exact subdivision deficit $2r_k(\lceil N/2\rceil)-r_k(N)$ as the loss from joining two free pieces, allowing edits in both pieces. For odd $N$ remove the single overhanging site and account for it.
* Try to construct two pieces of size $r_k(\lceil N/2\rceil)-o(r_k(N)/\log\log N)$ each, with a hitting set of size $o(r_k(N)/\log\log N)$ for all crossing progressions. Their union after deletion would meet the rate. Count all positions of a crossing progression. A failure for one chosen pair cannot exclude other pairs.
* Test each proposed scalar argument against the profiles in B2. Stop if the proof only gives $o(1)$ in the unscaled logarithm or changes to lengths where the excess disappears.

**Deliverable.** A joining lemma with explicit errors, or a counterexample to a precisely stated joining rule. Record the retained excess and subdivision on the same line.

### 2. Try to disprove the estimator in parallel with the proof idea

Seek $N_i\to\infty$, fixed $\delta>0$ and actual sets $B_i\subseteq[N_i]$ with
$$
 |B_i|-e_k(B_i)/H(N_i)\ge(1+\delta)U_i,\qquad U_i\ge r_k(N_i).
$$
The comparison needs a certified interval upper bound. A lower-bound construction for $r_k$ cannot serve as $U_i$. Start with the digit examples in L and the paired constructions in AC. Enumerate carry cases, boundary edges and outside insertions. Discard a family if its gap vanishes or only compares with the free rank inside $B_i$. A valid family would refute A1. Reassess $D_G$ separately in that event.

### 3. Use the optimizer route only with a quantitative target

For all $k$, N.12 asks for $L_0\sum_{x\in B}\deg_B(x)/(vm)=o(1)$ under (57) and the fixed excess. Since the sum equals $ke$, this conflicts with (55). AG bounds absolute size and leaves this normalized ratio uncontrolled.

For triples, a sufficient objective under Y.6 is one grid satisfying (118) with $M_t\le(\log 2-\eta)e$ at every height for fixed $0<\eta<\log 2$. Prefer a grid contained in $[a,2a)$ to avoid (125). Use the same optimizer, price, original screen and height cap throughout. Deletions may depend on height.

**Direction check.** AF proves cheapness implies many incidences at $2t$. Proving few incidences there rules out the cheap height. It cannot supply the cheap grid required by Y.6. Use AF to eliminate failed constructions early. Pursue this branch further only with a mechanism producing cheap repairs, or with a separate argument forcing cheapness from excess.

### 4. Verify the shortest complete chain

1. Save a statement, its negation, every hypothesis, the error scale and the exact downstream step. Separate external inputs from local deductions.
2. Start the next Lean work with AG's residue partition and double count. Then formalize the joining implication from step 1. For AF the missing formal step is the construction and count of the image sets in (143)–(144).
3. Enumerate small instances independently, retain ties and test one deliberately false strengthening. Report ranges, failures and hashes. A finite pass supplies no limit theorem.
4. Review each implication from the conclusion backwards. Check $k$, length, price, optimizer, screen, rounding, order of quantifiers and uniformity. Obtain independent mathematical review before announcing a resolution. Record any external feedback only after it exists.

**Completion criterion.** Update the [proof summary](FINAL_SOLUTIONS_AND_PROOFS.md) only with proved implications and clearly labeled assumptions. Mark #142 solved only after an independently specified candidate has a complete all-length relative-error proof in the claimed range of $k$.


### CV. Unsigned recovery

Repeat CU at (477), peeling all sites of degree below $d$, including middles. This loses at most $g(d-1)$ words, leaving at least $(11/16-o(1))\delta g$ sites by disjointness per height. Retain unordered consecutive triples grouped by word and height class. Supply three coordinates per class to recover its height by the unique modular midpoint ($q$ coprime to six).

Three disjoint known partner pairs at distinct heights determine a site. Each pair $y,z$ permits $2y-z\pm h,2z-y\pm h,(y+z\pm h)/2$. Two solutions equal modulo $q$ use the same middle, so their distance is $h$ or $2h$, determining the odd height. For distinct residues $X,U$ put $a=(U-X)/3$. Solving the two midpoint equations gives only $\{X-a,X+a\},\{X+2a,X+4a\},\{X+a,X+2a\}$. These cannot be disjoint by injectivity.

Pick one triple through each site per incident word. Each partner occurs at most three times by the three possible third residues and unique middle. Greedily retain $l=\lceil d/5\rceil$ disjoint pairs per site. In random uniform priority order supply sites with fewer than three earlier pairs. The squared pair maxima are independent uniforms, so the third smallest square has mean $3/(l+1)$ by equal expected spacings. Thus the expected supplied fraction is at most $\sqrt{3/(l+1)}$ by Cauchy–Schwarz, plus at most $3m$ class representatives in total. Recover the others in order. This gives subexponential assignment count for fixed data on BF.3, leaving the incidence systems themselves uncontrolled. [Check](../erdos142-unsigned-recovery/check.py).


[CW](ERDOS_142.md#cw-recovery-from-unordered-supports) bounds assignments for fixed supports by $\exp(o(|V_*|))$ on restricted BF moduli for $k\ge4$.

[CX. Paired heights](ERDOS_142.md#cx-paired-heights) shows two possible heights per triple permit exponential ambiguity on suboptimal sources. Use genuine rank next.


































[CY](ERDOS_142.md#cy-insertion-witnesses-for-paired-heights-at-true-rank) proves (493)–(495). Exponential ambiguity among genuine triple-free maxima with fixed paired tests forces many sites with almost unanimous directions and few ordinary completions after shifting by twice the modulus. Test these even defects on the same optimizer. One exceptional maximum is still possible.

[CZ](ERDOS_142.md#cz-a-two-translate-count-for-a-single-maximum) uses the shorter-score hypothesis of BS.3 on one triple-free maximum. After negligible trimming, each admissible disjoint double translate contains at least $(4-o(1))g$ triples. At the modified cover scale a cheap odd cover would leave more than $3.32g$ even-defect witnesses. Seek an independent upper estimate on these witnesses. Neither (259) nor B1 is proved.

[DA](ERDOS_142.md#da-two-translates-for-general-lengths) extends (498) to all $k\ge4$. If only alternating words survive, (503)–(504) force many distinct shorter source progressions across heights, without a price hypothesis. A cover in (259) does not automatically ensure alternation in this different lift. Seek a bound on the nonalternating words before applying (504).

[DB](ERDOS_142.md#db-separating-the-two-lifts-by-five-consecutive-sites) proves that for $k\ge5$ a mixed five-site window in ordinary translates cannot reappear in the same order in the doubled lift. Equations (506)–(508) subtract those windows from a direct upper bound on (259). The next issue is bounding the remaining modular windows tightly enough. Four sites do not suffice.

[DC](ERDOS_142.md#dc-modular-windows-unusable-in-either-lift) subtracts windows that neither lift can realize. Equations (511)–(512) show that reversing the earlier (508) on typical BF moduli would require very close balance in each fixed odd prime modulus. This limits the earlier test, not B1. The open estimate is now on the remainder in (510).

[DD](ERDOS_142.md#dd-a-period-three-obstruction-to-510) subtracts (513) from (510) for $k\ge7$. These five-site patterns survive the four-entry test but are impossible in both lifts. Equation (515) limits the earlier bound at $s=O(g/L)$. Control of the remaining windows is open.

[DE](ERDOS_142.md#de-exact-paths-for-the-original-cost) recovers all usable doubled words from paths of source pairs for every $k\ge3$ on an injective modulus. Equation (518) reduces the exact local cost after global pair payments to splitting each run into at most two groups of starts. Test the shared payments in (519) on genuine maxima. No strict saving at the B1 demand is known.

[DF](../erdos142-odd-cut/CJ.md#df-exact-expected-local-cost-for-triples) computes the exact expected local cost after global pair payments for triples via independent sets on classes of at most two sites. The rounded bound matches 438 of 493 exact uncapped costs in the finite test. Control of the remaining gap at the B1 demand is open.

[DG](../erdos142-reverse-cuts/CK.md#dg-choosing-pair-payments-after-local-orders) gives a quantitative discount in (523). At the original B1 demand, fix initial pairs and seek disjoint pairs of residual rows at different heights sharing a source pair. Assign both rows to that pair. Each such match with site degrees at most $D$ saves at least $1/(24576^2 D^3)$ in expectation by independence, even if several matches use the same pair (replace each successful pair of singleton groups separately). Compare this weighted matching bound against the excess over demand. The length-23 example excludes relying on exact local greedy selection.

[DH](../erdos142-parallel-extensions/CQ.md#dh-one-site-order-across-heights) removes the matching requirement in DG on BF triples. For (526) count the distinct used pairs by midpoint and extension roles after selecting low-degree rows. Test whether the excess $3w-p_0-p_1$ can overcome the gap to $s|J|$ in (525). If most rows have high degree, the overlap estimate deteriorates. Seek local covers on those sites first and recompute degrees. Neither alternative has been forced for genuine maxima.

[DI](../erdos142-phase-order/CL.md#di-a-degree-test-for-averaged-covers) screens out averaged certificates violating (528). Test concentrated local covers first. Determine whether maximality excludes the sparse arm mechanism.

[DJ](ERDOS_142.md#dj-large-free-sources-and-the-cost-of-reusing-centers) extends DI's separation to free sources of size $n^{1-o(1)}$ on $o(\log\log N)$ selected heights. On the full BF list (531) requires many centers. The remaining question is whether genuine maxima can sustain this concentration after common deletions.

[DK](ERDOS_142.md#dk-separation-at-every-height-for-triples) extends DJ to every BF height for triples. The exact cost is negligible at the constructed demand while the averaged test fails on every nonempty fixed height subfamily. The shared centers can be deleted cheaply, and (535) quantifies the rank deficit. Test concentration after common deletions on genuine maxima.

[DL](ERDOS_142.md#dl-how-many-heights-can-a-common-deletion-clear) proves (536) for genuine sources and shows sharpness on suboptimal examples. The averaged obstruction survives any allowed common deletion on most heights at the constructed demand. A single height can still be cleared. Seek a bound on the cheapest height at genuine rank.

[DM](ERDOS_142.md#dm-a-sharp-bound-for-clearing-several-heights) improves (536) by counting shared sites once. The uniform factor in (541) is sharp on arithmetic triple systems for pair multiplicities two and three, with an upper height band for three. Seek bounds on the site counts in (540) for genuine maxima. This does not force the initial saving in (259).

DM.3 gives a genuine maximum at length eight where the successive bounds for clearing two heights fall from three sites to two to one. The last bound is exact. [All 496 finite checks](../erdos142-phase-order/shared_max.log) passed. The example uses clipping, so extending the saving to the B1 scales requires control of endpoint overlap away from the boundary.

[DN](ERDOS_142.md#dn-a-fourth-triple-forced-by-three-small-heights) proves (544)–(546) for the trimmed full BF list at $k=3$ with $3\nmid q$. A pair used at three small heights forces a fourth support avoiding it. Cubic length weights bound the total charge received by another pair by $17/27$ of its weight. The remaining task is to control short pairs, local payments and the cost of a full cover on genuine maxima. The argument does not establish (259).

[DO](ERDOS_142.md#do-sharpness-of-the-triple-factor-with-every-height-occupied) proves that the factor three in (268) is sharp even with every height occupied to arbitrarily large prescribed minimum demand. Short pairs can form closed fourth-row cycles. These examples have low rank relative to their interval. A uniform improvement needs further hypotheses such as genuine optimality or quantitative density.

[DP](ERDOS_142.md#dp-choosing-primes-to-exclude-outer-cycles) excludes all outer cycles on an admissible BF prime family for genuine triple optimizers. Parity fixes the sign in (550), and (551) charges repeated midpoint heights only once per path. Mixed cycles must be long. The remaining exits through adjacent assignments and out-of-list defects are uncontrolled, as is the initial cost needed in (259).

[DQ](ERDOS_142.md#dq-shared-sites-on-adjacent-transitions) extends the shared midpoint count to both adjacent transitions. Equations (552)–(553) exclude every constant-type cycle from equality in (268) at the selected BF primes. Mixed cycles at equality must change type at least once per $m-1$ arrows on average. Control of frequent changes, terminating paths and the initial covering cost remains open.

[DR](ERDOS_142.md#dr-local-payments-forced-on-a-genuine-optimizer) and [DS](ERDOS_142.md#ds-energy-bound-for-the-full-collision-deletion) repair the exceptional-modulus estimate using additive energy. Under B1 failure for triples, for any prescribed odd index $t<2m$, more than $g(mL\log N)^B$ moduli for every fixed $B>0$ eventually retain $n^{2-o(1)}$ rows at $tq$ after the full BF deletion. This forces (555) for minimum full covers. The modulus can depend on $t$. Simultaneous control across heights and an upper bound in (259) remain open.

[DT](ERDOS_142.md#dt-one-modulus-for-a-growing-set-of-prescribed-indices) now couples up to $(\log n)^{1/10}$ prescribed odd indices at one BF modulus under the triple B1 gap. A single representative-preserving deletion leaves $n^{3/2-o(1)}$ supports at each, forcing $n^{1/2-o(1)}$ local payments per retained index in every minimum subfamily cover. The next issue is to control overlapping site neighborhoods at the original demand. This does not prove (259).

[DU](ERDOS_142.md#du-weighted-simultaneous-covers-and-the-moved-endpoint) raises DT's simultaneous local-payment bound to $n^{1-o(1)}$ even after $mg$ global payments. The explicit fraction of the cap still vanishes. At the actual cap, (567) forces many prescribed indices to be skipped or to rely on centers and stationary endpoints. The unresolved step is to control how those sites also serve other rows, or to obtain an independent cheap cover for (259).

[DV](ERDOS_142.md#dv-exchanging-endpoints-across-moduli) reaches the entire BF list under the triple B1 gap. For almost every admissible modulus one representative-preserving deletion leaves at least $n^{13/10-o(1)}$ supports per height outside each of up to $n^{1/4}$ prescribed site sets of size $s$ per index. Equation (569) quantifies the price of allowing sets to vary across moduli. The next question is whether actual low-cost covers can be restricted to such collections or forced to vary less than $b^2/n$ on average. The unrestricted (259) remains open.

[DW](ERDOS_142.md#dw-sites-chosen-after-the-modulus) allows up to $n^{1-\epsilon}$ prescribed site sets per index plus $\lfloor\eta H/100\rfloor=n^{1-o(1)}$ arbitrary sites chosen after the modulus and the common deletion. A bounded-degree family still leaves $\eta H/84$ disjoint supports after $mg$ global payments. This rules out covers close to the prescribed sets under the triple B1 gap. The allowed distance is $o(s)$, leaving unrestricted (259) open.

[DX](ERDOS_142.md#dx-a-variance-test-for-unrestricted-local-choices) gives a necessary variance threshold for arbitrary local masks of size $s$ with the original BF deletion. A cheap retained height throughout a polynomial-size subfamily at one index requires (577) for every choice of disjoint input lists. The centered overlap sum (578) isolates the unknown correlation. This is a lower test and does not give the upper bound (259).

### Extending FP

[FQ](FINAL_SOLUTIONS_AND_PROOFS.md#fq) extends [FP](ERDOS_142.md#fp-balancing-lost-cover-capacity-across-heights) to 15.

#### FP.2 · Counting other heights with the physical parity constraint

Under BI.2 join position types $(i,d)$ ($0\le i<i+d<k$) if their grids $R_{i,d}=\{(t-i)/d:0\le t<k\}$ intersect exactly in $\{0,1\}$. Orient competitors along the specified pair. One witness per other height gives a clique of distinct neighbors by (277) and modular interpolation.

For odd physical step $b$ and signed offset $u=\pm h$, alternating rows give source difference
$$
 \Delta_{i,d}=(db+(-1)^i(d\bmod2)u)/2 .                       \tag{743}
$$
For competitor $(j,e)$ with even $e$ this equals $e/2$ times an odd signed step, so require $\Delta_{i,d}\equiv p/2\bmod p$ for the two-part $p$ of $e$. Sum remaining neighborhood clique numbers over base pairs, then maximize jointly over odd $b,u$ modulo twice the least power of two $\ge k$ to bound FP.1 incidences.

| $k$ | $C$ | $k+C$ | $16k$ |
|---:|---:|---:|---:|
| 3 | 5 | 8 | 48 |
| 4 | 15 | 19 | 64 |
| 5 | 25 | 30 | 80 |
| 6 | 47 | 53 | 96 |
| 7 | 62 | 69 | 112 |
| 8 | 109 | 117 | 128 |
| 9 | 122 | 131 | 144 |
| 10 | 176 | 186 | 160 |

The following exact verification branches on excluding a vertex or including it and retaining only its neighbors. The grid arithmetic uses rational numbers throughout.

```python
"""Exact pair-height bounds for FP using normalized grids."""
from itertools import combinations
from fractions import Fraction
from functools import lru_cache
for k in range(3,11):
    types=[(i,j-i) for i,j in combinations(range(k),2)]
    grid={a:frozenset(Fraction(t-a[0],a[1]) for t in range(k)) for a in types}
    adj={a:frozenset(b for b in types if len(grid[a]&grid[b])==2) for a in types}
    @lru_cache(None)
    def clique(S):
        if not S:return 0
        a=min(S)
        return max(clique(S-{a}),1+clique(S&adj[a]))
    def bound(a,delta):
        return clique(frozenset(b for b in adj[a] if b[1]%2 or
                                delta%(b[1]&-b[1])==(b[1]&-b[1])//2))
    M=1<<(k-1).bit_length()
    def prices(h,g):
        return [bound((i,d),(d*g+(-1)**i*(d%2)*h)//2)
                for i,d in types]
    cases=[(sum(prices(h,g)),h,g) for h in range(1,2*M,2) for g in range(1,2*M,2)]
    C,h,g=max(cases)
    print(k,"C",C,"total",k+C,"demand denominator",16*k,"worst residues",h,g)
    if k in (8,9):print("  pair charges",prices(h,g))
    if k<=9:assert k+C<16*k
```


#### FP.2 addendum for FQ

Run `python3 erdos142-rounding/slots.py --joint` from root. For $k=10,...,15$ the group bounds are $85,102,136,162,209,224$. At 15 reversing the base negates $b$ and preserves $u$, so use $H=1,3,5,7$ up to sign.

### FR

FR samples $x+2id$, independent uniform odd $H/2\le x\le3H/4$ and integer $1\le d\le H/(8m)$. FS samples independent uniform $q,r$ with $d=q$. Condition on $d$ having at most $\log^2(2m)$ divisors up to $2m$, losing $o(1)$ by harmonic summation. Half a gap $td$ allows $m^{o(1)}$ choices of $t<m$ since any alternative divides $td$ and splits between factors, giving $\le\tau(t)\log^2(2m)$ choices by the divisor bound. Each fixes $d$, then FR allows $m$ starts and FS one since $R<q$. Thus pair probabilities are $\le m^{2+o(1)}/H^2,m^{1+o(1)}/(HR)$ respectively. Single heights cost $O(m/H)$ in FR and $m^{1+o(1)}/H$ even for fixed FS shift by splitting divisors of $(2i+1)q$ likewise. Seek control at zero shift.

<!--                                                                    -->
