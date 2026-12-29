# Erdős #142 · Solution and proof status

**29 December 2026 · Open.** No complete asymptotic formula has been established here. This file collects the claims that can currently be defended and the precise steps still missing.

[Research plan](RESEARCH_PLAN.md) · [Full proofs and evidence](ERDOS_142.md) · [Combined cover checks](../erdos142-combined-259/README.md) · [Column checks](../erdos142-columns-259/checks.log) · [Odd heights](../erdos142-odd-2026-12-27/checks.log) · [Pair cover checks](../erdos142-paircover-2026-12-27/checks.log) · [December 26 log](../erdos142-occupancy-2026-12-26/v23.log)

**Translation arrays, (381)–(384).** [CB](ERDOS_142.md#cb-many-translations-at-each-height) separates the defects of different tests. Under the BF density and B1 gap hypotheses, for fixed $0<\eta<1/2$ and $\rho=g/n$ this gives $M\sim\rho^{-1/2+\eta}$ tests with at least $(1-o(1))\delta g/3$ paths each and globally distinct marked pairs. The tests use separate switches. To contradict the gap, seek an upper bound below $M(b-|Z|)$ in (383) by counting only triples extending to active progressions. This bound and (259) remain open. [Checks](../erdos142-shift-grid/checks.log).

**Translated switches, (376)–(380).** [CA](ERDOS_142.md#ca-switching-a-single-maximum-by-translation) starts with one maximum and allows individual sites to move by a fixed offset. Retaining boundary constraints gives an exact test for (259) within this family. At length 12 moving 7 to 11 lowers the combined cost from six to five while all three local costs stay two. In a separate trimmed network, under the BF density and B1 gap assumptions, every prescribed height admits the original demand of index-disjoint paths for every fixed $k\ge3$. Each path marks a pair in a triple of absolute second difference $3h,5h$ or $8h$, with no marked pair repeated globally. Other sites can recur and ordinary progressions can supply marks. A uniform upper bound remains open. [Checks](../erdos142-shift-flow/README.md).

**Optimizer conflicts and (259), (370)–(375).** [BZ](ERDOS_142.md#bz-paying-for-conflicts-between-two-rows-in-259) computes the best combined cost over genuine maxima between the intersection and union of two parents. Fix an ordinary projection and one proposed omission per mixed row where possible. Pay for unavoidable rows and at least one row of each incompatible pair. Minimizing over the choices gives the exact cost. Without a fixed projection, obstructions of size three are already necessary at length seven. Under the BF density and B1 gap assumptions the same-height conflicts give a fractional certificate of the original demand for $D_k<8$. The independent upper bound needed to prove (259) remains open. [Finite checks](../erdos142-conflict-cover/README.md).

**Two choices for the replacement row, (361)–(369).** [BY](ERDOS_142.md#by-splitting-the-new-sites-by-parity) splits new sites by parity. Under BS near equality, at least $(1-o(1))G/[4(2k-1)]$ physically disjoint witnesses are necessary, each a mixed progression or two progressions sharing a displaced site. Both progressions of a pair may be ordinary. Allowing an arbitrary split gives an exact minimum deletion formula (367) with the common sites fixed. For $k=3,4$ every odd cycle in that formula uses both a mixed progression and an ordinary progression. The compulsory single-site deletions can already exhaust the gap. A uniform upper bound on their cost together with the cycle cost remains open, as does (259). [Checks](../erdos142-parity-switch/README.md).

**Insertions into genuine price optimizers, (357)–(360).** [BX](ERDOS_142.md#bx-insertion-obstructions-for-a-genuine-price-optimizer) considers all new progressions created by inserting external sites. If at most one omission per old progression clears them, the insertion has size at most the rank deficit $d$. Every minimal obstruction has more incident blockers than labels on every nonempty subset of its active labels. In the BU row replacement, hitting the unions of just the minimal obstructions involving a mixed progression costs at least $d_0-d$, asymptotic to $G/2$ in BS near equality. A contrary arithmetic upper bound would exclude that branch. It remains open. [Checks](../erdos142-insertion/README.md).

**Packing at every height, (351)–(356).** [BW](ERDOS_142.md#bw-leaving-one-site-of-each-mixed-progression-unmatched) shows that a row gap $\Delta$ forces at least $\Delta/k$ disjoint mixed progressions. Choose any one eligible even site from each. A matching saturating the old sites can leave all those representatives unmatched. Under the BF.3 density estimate and B1 failure, for $k=3,4$ all $m$ prescribed heights simultaneously admit $s=\lceil\delta g/(16k)\rceil$ words each, disjoint within heights with no pair reused anywhere, even after a common deletion of size up to $\delta g/8$ containing $S_q$. The matching can vary with the height and choices. For four terms the conflict degree is at most 11 by parity. This certifies $U_s=ms$ under the gap. The independent upper bound (259) remains open. [Finite checks](../erdos142-routed/README.md).

**Restoring the old row, (344)–(350).** [BV](ERDOS_142.md#bv-restoring-old-sites-along-directed-paths) gives an exact optimization when the odd row and the shared even sites are kept. The cost of displaced old sites depends on a directed boundary. In BS near equality, every choice of even maximum and omissions forces $\gg_k g/(\log\log N)^2$ short conflicts, even for poor overlap. Different witnesses have disjoint sites on the progressions supplying their arcs and terminal constraints. The matching used to route paths is held fixed.

An upper bound of $o(G)$ on the sites needed to hit these short conflicts for one choice would exclude this branch. That bound and the larger-loss case remain open. [Finite checks](../erdos142-restoration/README.md).

**Replacing one row, (337)–(343).** [BU](ERDOS_142.md#bu-replacing-one-row-and-keeping-the-other-flexible) restores a repair allowance of $G/2+o(G)$ in the BS near-equality case, where $G=2r_k(\lceil N/2\rceil)-r_k(N)$. Keep one parity row of the priced parent and use a genuine free maximum in the other. Equation (341) computes the remaining cost by optimizing omissions and bipartite matchings. Equation (343) bounds how many new sites can survive together when the previously occupied sites are retained.

A cost below the allowance at one height would give a contradiction. Finding that cost uniformly remains open. This test permits different sources in the two rows and does not establish (259) for identical copies. [Exact checks](../erdos142-asymmetric/README.md).

**Transferring the matching.** [BT, (330)–(336)](ERDOS_142.md#bt-transferring-a-matching-to-many-first-halving-tests) shows that the near-equality case of BS forces shorter lengths $M$ with fixed excess at $H(M)$ and
$$
 \liminf (\log\log M)\left(1-\frac{r_k(M)}{2r_k(\lceil M/2\rceil)}\right)
 \ge c\log 2
$$
for any fixed $0<c<\log(k/(k-1))$. The length sequence can depend on $c$. For the smaller range in BT.4, either a fixed positive halving loss occurs along a subsequence or increasingly many steps have the displayed scale of loss and every shorter optimizer in a fixed price range below two has linearly many disjoint progressions. The deficit after omissions may still exceed the allowance for (259). [Exact finite checks](../erdos142-short-transfer/README.md).

**A transition near price one.** [BS, (322)–(329)](ERDOS_142.md#bs-a-transition-near-price-one-at-the-first-halving) adds a price to the BQ selection. If the first halving is within $o(1/L)$ of its prescribed log slope, the parent has an induced matching of size $(1-o(1))r_k(N)/(k-1)$ and the original score ratio is at least $k/(k-1)-o(1)$. This connects that branch to the matching question in F at multiplier two.

The shorter optimizer has $o(g)$ ordinary progressions at the BR price. Above the transition it has $(1-o(1))g/(k-1)$, but the size deficit after omissions is asymptotic to the whole halving allowance. The estimate leaves the larger-loss case and the strict saving in (259) open. [Finite verification](../erdos142-price-transition/README.md).

**An upper bound for the combined cover.** [BR, (317)–(321)](ERDOS_142.md#br-using-ordinary-progressions-to-pay-for-mixed-words) uses a shorter optimizer at price one. Its ordinary progressions are disjoint. Omitting one site per progression produces a maximum free set. A weighted matching assigns groups of mixed words to these omissions, leaving only unmatched groups to pay for. Optimizing the grouping gives the exact minimum over those free outcomes. At prices just above one, (321) bounds the possible size deficit and (320) gives a test against the halving gap.

At length eight, one choice of omissions and shared pairs costs three against a cap of four, while each height separately reaches its cap. [Finite checks](../erdos142-omission/README.md) verify all nine outcomes. This example uses test demand two. Finding a sufficiently cheap grouping at the asymptotic demand of (259) remains open.

**First halving across prices.** [BQ, (310)–(316)](ERDOS_142.md#bq-one-length-for-the-original-cap-and-the-whole-price-interval) shows that if the original score ratio reaches $a>1$ infinitely often, then for any fixed $0<c<\log a$ there are lengths retaining fixed excess at $H(N)$ with
$$
 1-\frac{r_k(N)}{2r_k(\lceil N/2\rceil)}
 \ge 1-2^{-c/\log T},\qquad \log T\sim(4k-3)\log\log N .
$$
The original B1 coefficient was $(\log a)/2$. The retained excess here depends on $c$ and can decrease as $c$ increases. The proof weights the full score curve in log price. Near equality forces a price below or at the parent cap with a fixed score excess, normalized edge penalty at least $A/(4L)$, and negligible fractions of odd-step or boundary-crossing edges. At that price both partitions have small row deficits relative to the edge penalty. The priced optimizer is distinct in role from the free source needed for (259). [Checks including price ties](../erdos142-price-integral/README.md).

**Two partitions, (303)–(309).** [BP](ERDOS_142.md#bp-testing-all-smaller-strides-at-one-rank) shows that the rank at $\lceil N/q\rceil$ tests all strides up to $q$. For each stride use two partitions with the same row count, starting from opposite ends. An edge internal to both has step divisible by that stride. Averaging over prime powers gives the finite comparison
$$
 q C_{v(1+r_*)/2}(\lceil N/q\rceil)\ge C_v(N),\qquad
 r_*=\min\left(1,\frac{\log\lfloor(N-1)/(k-1)\rfloor}{\log\operatorname{lcm}(1,\ldots,q)}\right)
$$
for $N\ge k$, $2\le q\le N$ and $v>0$. On BO lengths, throughout $(1+\epsilon)\log N\le q\le T$ the ratio $q r_k(\lceil N/q\rceil)/r_k(N)$ exceeds the baseline $q^{\sigma/2}$ by a relative amount $\gg_\epsilon\beta$. This forces extra loss at some halving in (309). It does not identify the first halving or prove the upper bound (259). [Exact checks](../erdos142-two-partitions/README.md).

**Joint length and price selection.** [BO, (297)–(302)](ERDOS_142.md#bo-a-joint-selection-and-a-test-for-sparse-rows) shows that failure of A1 would give a halving gap of order at least $1/\log\log N$ and a genuine optimizer at a supporting price $v\le H(N)^{1+o(1)}$ on the same interval. If the loss $1-r_k(N)/(2r_k(\lceil N/2\rceil))$ is $O(1/\log\log N)$, each parity row and each consecutive half must contain a positive fraction of its progressions. At the smallest slope in (300), almost every progression has even step and stays in one consecutive half.

The proof prices each restricted row according to its shares of sites and edges. Keeping the full price function gives the logarithmic penalty (299) for sparse rows. The parent price may exceed $H(N)$. The free half-set in (259) is a different optimizer. The required upper bound remains open. [Finite checks](../erdos142-joint-rows/README.md).

**29 December · Simultaneous row bounds.** [BN, (289)–(296)](ERDOS_142.md#bn-restarting-b1-at-a-short-row) proves a selection theorem under failure of A1. For any fixed $0<b<1$ there would be B1 lengths retaining a fixed excess, depending on $b$, with
$$
 \min_{2\le q\le N}\sum_{i\bmod q} r_k(|I_i|)\ \ge\ (b-o(1))C_{H(N)}(N),
$$
where $I_i$ are the residue classes in $[N]$ modulo $q$. Thus a prescribed prime mean cutoff strictly below one can be excluded on a suitable selection. This gives no uniform exclusion for cutoffs approaching one.

**Proof.** Choose $1<a<1/b$ below the limsup of the score ratio. If a B1 test length has rank density below $b$ times the selected score density, partition and transfer the price to restart there with ratio greater than $a$. Every block shrinking by the mixed-prime scale increases score density by a fixed factor. The digit bound limits total logarithmic shrinkage to $O((\log\log M)^2)$ from the starting length $M$. At termination rounded subdivisions give the displayed estimate. For every fixed $\epsilon>0$ choose $b>1/(1+\epsilon)$. Either infinitely many selected ratios are at most $1+\epsilon$, or (296) forces a positive fraction of the half-set as local cover cost. Both cases remain open. [Workspace audit and exact checks](../erdos142-review-2026-12-29/README.md).

**Inequality (259) remains open.** The [switching argument, (279)–(288)](#a-combined-cover-after-switching-optimizers) shows that switching between genuine maximum sets can turn equality into a strict saving at finite test demand. The [common-deletion argument, (265)–(278)](#the-combined-cost-in-259) shows that, under the density estimate and a hypothetical B1 failure, the crossing words alone force the entire cap on selected heights. A proof of the required upper bound still has to contradict that conclusion using optimality at the same length.

**Testing (259).** [The column comparison](#testing-inequality-259-on-genuine-optimizers) gives an exact cost formula and a new restriction on all maximum half-sets under B1. The upper bound needed for a contradiction remains open.

**Odd heights.** [A matching upper bound](#an-upper-bound-at-the-prescribed-odd-heights) applies directly to (243). It improves finite examples. The quantitative estimate needed for all B1 sequences is open.

**Packing test.** [Equations (244)–(252)](#can-genuine-optimizers-support-the-rounds-in-243) show what would follow if a maximal packing stopped early. A maximum set on 15 sites supports three odd rounds. Excluding the required asymptotic packings is still open.

**27 December update.** [Packings across heights](#what-a-b1-exception-forces-across-different-heights) give a necessary condition for every B1 exception. The same pair of sites need never be reused. Under the quantitative hypothesis in AG.2 the words can also be chosen with distinct entries for every fixed $k$.

**Exact occupancy.** [The tests on actual sets](#prime-weight-from-actual-occupied-sites) give sufficient conditions for the required weight. Every exceptional sequence must satisfy the packing bounds (229) and (233). [The rank test](#exact-occupancy-and-qualifying-primes) uses a common price and shorter free ranks. The earlier numerical assignment cannot come from actual occupied sites. A different family with all affine restrictions has zero qualifying weight but excludes unrestricted competitors. [Mixed strides](#a-stronger-mixed-prime-comparison) improve the B1 constant to $4/3$, with a further saving for positive penalty fractions. For triples, (238) tests the joint residue populations across multiple moduli. The proof for all genuine optimizers remains open.

**Qualifying primes.** [One shorter score](#a-lower-bound-on-qualifying-prime-weight) can certify several disjoint prime ranges. The B1 numerical conditions still permit only $O(t)$ qualifying weight even with consistent upper bounds on child step counts. Exclusion for actual sets remains open.

**Inequality (166).** [The exact threshold](#exactly-when-a-prime-satisfies-166) characterizes each prime and gives a sufficient test using shorter free ranks. The weighted contradiction required for all B1 sequences is still missing.

**Nonflat profiles.** [The all-price comparison](#a-comparison-for-nonflat-density-profiles) rules out the earlier two-line score family. A different numerical curve passes this comparison, leaving the general exclusion open.

**Squared deviations.** [The squared window bound](#a-bound-that-survives-the-two-site-perturbation) rules out every bounded additive perturbation of the model's flat intervals. A proof for general B1 sequences remains open.

**Shared-site update.** [The window theorem](#what-shared-residue-incidences-rule-out) excludes the exact numerical rank profile in AI.2. Its conclusion is sensitive to additive errors of only two sites. The general B1 exclusion remains unproved.

**Exception count.** [The score bound](#how-tightly-b1-lengths-must-cluster) confines all fixed-excess lengths to $O(\sqrt J\log J)$ blocks among $J\le j<2J$. An explicit numerical model attains that order. Exclusion for genuine interval optimizers remains open.

**Joining update.** [The two-piece theorem](#two-piece-joining-theorem) achieves the required rate simultaneously for every length in most dyadic blocks. The proof does not control a sequence confined to the exceptional blocks.

## The target and the proposed answer

For fixed $k\ge3$, let $r_k(N)$ be the largest size of a subset of $[N]=\{0,\ldots,N-1\}$ containing no nonconstant $k$-term arithmetic progression. We seek an independently specified $f_k$ such that $r_k(N)/f_k(N)\to1$ along **all** integers.

Write $e_k(B)$ for the number of increasing progressions in $B$. Let $G=\lceil\log_2(2N)\rceil^{4(k-1)}$, $H=2^kG$, and $C_v(N)=\max_{B\subseteq[N]}(|B|-e_k(B)/v)$. The candidate in [A2](ERDOS_142.md#a-the-estimator) is
$$
 D_G=\max_{z\ge0}\left\{\sum_x z_x:
 \sum_{F}\prod_{x\in F}z_x\le G\sum_x z_x(1-z_x)\right\},
$$
where $F$ runs over the increasing progressions in the full interval.

### Finite theorem

For every $N$ and $k\ge3$, $r_k(N)\le D_G\le C_H(N)$.

**Proof.** A maximum free set supplies its indicator. Every feasible vector satisfies $\sum z_x^2\le\sum z_x$, hence $\sum z_x\le N$ by Cauchy–Schwarz. The feasible set is closed and bounded. For a feasible vector retain sites independently with probabilities $\min(1,2z_x)$. Each probability is at least $2z_x-z_x^2$. The expected size is therefore at least $\sum z_x+\sum z_x(1-z_x)$. The expected progression penalty divided by $H$ is at most $\sum_F\prod_{x\in F}z_x/G$, which by feasibility is at most $\sum z_x(1-z_x)$. Some realization scores at least $\sum z_x$. Maximizing proves the inequality.

**Missing step A1.** Prove $C_H(N)-r_k(N)=o(r_k(N))$. This would give the claimed ratio by squeezing. It is sufficient for this route. Refuting it would leave the original problem open.

## What the OpenAI result changes

[OpenAI’s arithmetic-progression manuscript](https://github.com/openai/math/tree/main/preprints/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026) states $r_k(N)\le C_k N\exp(-c_k(\log N)^{\epsilon_k})$. Its [Lean scope](https://github.com/openai/math/blob/main/lean/docs/159.md) covers the reciprocal-sum consequence. We keep the quantitative input explicit.

[AG, equations (146)–(147)](ERDOS_142.md#ag-transferring-an-absolute-bound-to-the-score) proves a finite prime-row inequality unconditionally. Assuming the displayed external estimate, it yields
$$
 r_k(N)\le D_G\le C_H(N)\le
 2C_k N\exp\!\left[-c_k4^{-\epsilon_k}(\log N)^{\epsilon_k}\right]
$$
for all sufficiently large $N$. The proof charges each ordinary progression to primes dividing its step. Primes greater than $\sqrt N$ charge a given step at most once. This upper bound leaves the ratio $C_H/r_k$ undetermined.

## A combined cover after switching optimizers

**A strict finite case.** [BM, equation (288)](ERDOS_142.md#bm-a-directed-cut-bound-over-genuine-optimizers) allows the source to change while certifying it remains maximum. At $n=18$, $N=36$, put $C=\{0,1,6,13,14,17\}$. With heights $3,9,15$ and test demand two, the exact combined costs are

| Maximum source | Costs at the three heights | Combined capped cost |
|---|---|---:|
| $C\cup\{4,16\}$ | 3, 2, 2 | 6 |
| $C\cup\{5,8\}$ | 3, 3, 3 | 6 |
| $C\cup\{5,16\}$ | 3, 2, 2 | 5 |

The third source beats the cap although each parent saturates it. Pay the cap two at height 3, site 5 at height 9, site 1 at height 15 and the pair $\{6,13\}$ once. [Exact enumeration](../erdos142-combined-259/switches.log) verifies the ranks and costs.

**Why switching works.** Each ordinary progression in the union of two maximum sets meets both differences. Choose one opposing pair per progression. The resulting bipartite graph must have a perfect matching, since otherwise some group of sites on one side could replace fewer neighbors on the other and improve the maximum. Keep one endpoint per matched pair and forbid selecting both members of any chosen opposing edge. These implications preserve freeness and size. A directed cut implements the implications and charges a shared resource only once. The cut bound still requires a suitable choice of graph at B1 scale.

**A second exact comparison.** [BL](ERDOS_142.md#bl-exchanging-sites-while-preserving-genuine-optimality) gives two maximum sets on 19 sites differing by moving 6 to 0. This preserves the occupancies modulo six, all clipping losses, all individual height costs and the separate costs for internal and crossing words. The combined cost at test demand three drops from nine to eight. Equation (287) bounds the cost by sampling legal replacements and grouping payments triggered by the same event.

**Asymptotic tests.** [BJ](ERDOS_142.md#bj-a-direct-upper-bound-by-removing-low-degree-sites) gives a direct upper bound. After paying for global pairs, repeatedly remove sites in fewer than $d$ remaining rows across heights. Charge each disappearing row to its first removed site. Cover the surviving rows at each height by the less frequent parity, since odd defects use both parities. Equation (279) gives the resulting price. A surviving system with minimum degree $d$ satisfies the linear dimension bound (281).

[BK](ERDOS_142.md#bk-identical-joint-residues-can-give-opposite-combined-costs) constructs two unbounded families of triple-free sources with identical residues modulo $2q$ and no clipping. One has zero cost and the other saturates every tested height at the same demand based on their size. Both use maximum sets as seeds. Equation (285) proves that the constructed sources themselves fall short of the final rank. They demonstrate a limitation of the residue data.

**Unresolved.** The finite demands above are chosen tests. None of these arguments proves a cost strictly below (259)'s threshold for some genuine maximum at every hypothetical B1 length.

**Demand check.** The [integer packing audit](../erdos142-combined-259/saturation.log) found full packings at demand one for all 2,469 maximum triple-free sets at lengths 16–47 tested with heights $3,9,15$, and all 394 maximum four-term-free sets at lengths 26–38 with heights $5,15,25$. It uses the version allowing repeated entries. Here $g\le21$, so $\lceil\delta g/(16k)\rceil=1$ for every $0<\delta\le1$. Thus none of those unmodified instances gives a strict saving at that demand. The lengths have not been shown to satisfy the B1 hypotheses. The [full audit](ERDOS_142.md#combined-cost-search-and-demand-audit) describes the other demands.

## The combined cost in (259)

**Partial result.** [BF](ERDOS_142.md#bf-eliminating-internal-words-with-one-common-deletion) removes all internal words for a large family of heights. [BG](ERDOS_142.md#bg-simultaneous-saturation-on-a-whole-arithmetic-progression) strengthens the necessary packing. [BH](ERDOS_142.md#bh-the-exact-saving-from-sharing-deletions) computes exactly how much two separate covers can save by sharing sites and pairs. We use the research plan’s separation of finite identities, external estimates and the asymptotic claim.

**One common deletion.** Put $L=\log\log N$, $n=\lceil N/2\rceil$, $g=r_k(n)$ and $s=\lceil\delta g/(16k)\rceil$. Under AG.2, or the triple estimate in AY.4, fix $m=\lceil\exp(L^\gamma)\rceil$ for sufficiently large fixed $\gamma$ and $Q=\lfloor n/(4mL^{1+\zeta})\rfloor$. For any maximum free $A\subseteq[n]$ we can choose an odd $q\in[Q,2Q)$ coprime to $(k-1)!$ and delete $o(\delta g)$ sites so that the survivors have distinct residues modulo $q$. Indeed, averaging over such $q$, at most $O_k(g^2n/Q^2)$ sites participate in collisions, by counting the possible quotients $|x-z|/q$. The strengthened deletion (265) also enforces (240).

At heights $q,3q,\ldots,(2m-1)q$ only crossing words survive. Fix two sites and orient a word to put the first chosen site before the second. Their index distance fixes the modular step. For distance at least two, three consecutive sites between them are fixed by injectivity and determine the height. For distance one, extension to the left or right gives at most two heights. **A pair can therefore occur at at most $k$ heights.**

Write $\tau_h$ for the minimum site cover at height $h$ and $U_s$ for the minimum combined left side of (259). Replace each paid pair by an endpoint at each height where it occurs. With $\epsilon=1$ and $D=k$ the target is $U_s<ms$, and
$$
 \sum_h\min(s,\tau_h/k)\ \le U_s\le\ \sum_h\min(s,\tau_h).
$$
If any $\tau_h<ks$, we can additionally delete that cover from the common source within the budget, making one height empty and proving the strict bound on the resulting instance. Conversely $U_s<ms$ already forces some $\tau_h<ks$ on the tested source. Under the B1 gap, however, deletion from both rows gives $\tau_h\ge(1-o(1))\delta g$ and hence $U_s=ms$. This is a necessary consequence of the assumed failure. To reach a contradiction we still need an independent upper estimate on the realized crossing words.

**Stronger packing requirement.** On a suitable subprogression of $\lfloor m^{1/4}\rfloor$ heights a hypothetical B1 exception has $s$ disjoint words at **every height**, without reusing a pair anywhere. Starting from $2s$ words per height, count conflicts by (266). A random subprogression from the family in BG.1 has only $o(s)$ conflicts in expectation. Remove one word per conflict on a suitable choice.

**When both kinds of words occur.** At fixed retained heights $J$, let $b_I,b_X$ be the costs of covering the internal and crossing words separately. Let $e_I(T),e_X(T)$ be the additional costs of requiring both covers to include the same set $T$ of shared resources, each charged in full on both sides. Taking unions and then intersections gives the exact identity
$$
 B(J)=b_I+b_X-\max_T(|T|-e_I(T)-e_X(T)).
$$
A maximum triple-free set on 19 sites, $\{0,1,4,5,11,12,15,16\}$, has separate costs four and five at heights $3,9,15$ in $[38]$. The combined optimum is eight. Fixing either side at its separate minimum costs nine. At **test demand three**, only all three heights together beat the cap. At demand one the bound is saturated. The [integer verification](../erdos142-combined-259/witness.py) checks maximal size and every one of the 1,024 choices of shared resources. This finite example does not prove (259) at the B1 scale.

The [second exact calculation](../erdos142-combined-259/exact.log) gives a maximum set of length 35 for which the first unit of saving requires eight shared choices. Testing only smaller exchanges misses the saving there.

**Which pairs can be shared?** [BI](ERDOS_142.md#bi-which-crossing-words-can-share-a-pair) proves that the index distances of a common pair at different heights must be coprime. Otherwise the modular subdivisions coincide, and an odd index stride recovers the height on at least one side. With the stronger modulus choice in BI, three shared sites would give proportional index triples by a small determinant. The common reduced denominator would contradict coprimality. Thus different heights can share at most two sites. Equation (278) tests the remaining words after site deletions by charging each global pair at most $\binom{k}{2}$ labelled supports.

## Testing inequality (259) on genuine optimizers

**Partial result.** [BE, equations (260)–(264)](ERDOS_142.md#be-testing-259-by-residue-classes) separates the exact cost from the estimate still needed. Let $m$ count the heights and $\theta=\min(1,(12k-\epsilon)/D)$. On any subset $J$ of the heights let $B(J)$ be the least cost of covering every word by paying once for a global pair or once for a site at a specific height. By (253) the minimum left side of (259) is exactly
$$
 \min_{J\subseteq H}\{s(m-|J|)+B(J)\}.
$$
This follows by deciding at each height whether to pay the cap $s$ or cover all residual words. Pairs active at just one height can be replaced by one endpoint there.

At heights $h=qt$ for fixed odd $q$, the source coordinates of each word form a progression modulo $q$. Constant-residue words are shorter instances at the same $t$ in each column, with the exact clipping in BE.2. If their costs are $B_i(J)$ and the cost of the remaining words is $B_*(J)$, then
$$
 \sum_i B_i(J)\le B(J)\le \sum_i B_i(J)+B_*(J).
$$
Thus the upper sum below $s(|J|-(1-\theta)m)$ proves (259). Separate solutions can overcharge shared sites, as the example at $N=19$ shows.

**A restriction on every B1 exception.** Let $e_q(A)$ be the fewest sites one must delete from a maximum half-set $A$ to leave occupied residues containing no modular $k$-term progression of nonzero step. Write $L=\log\log N$. In any $W$ consecutive dyadic levels within $[L^6,n/L^6]$, choose a level uniformly and then an odd modulus uniformly in that level. For fixed $0<\eta<1$,
$$
 \Pr_q\{\exists\text{ maximum }A:\ e_q(A)<(1-\eta)\delta g\}
 \ll_{k,\eta}\frac{1}{\delta\sqrt W}.
$$
This tends to zero if $W/L^2\to\infty$. At each good modulus every maximum half-set therefore supports at least $(1-\eta)\delta g/k$ disjoint modular witnesses.

**Proof outline.** Each retained class contributes at most $r_k(\lceil n/q\rceil)$ sites. Populate those same classes independently in the parent with $r_k(\lfloor N/q\rfloor)$ sites each. Modular freeness prevents crossings. A small $e_q(A)$ would force a proportional rank loss at this shorter scale by B1. The transitions $q\mapsto2q\pm1$ preserve the uniform distribution on odd integers in successive levels. The rank losses telescope along these paths, with summable rounding errors. The density estimate (152) bounds their total by $O(\sqrt W)$, giving (264).

**Remaining gap.** Modular witnesses need not lift to actual mixed progressions at a prescribed odd height. The argument excludes cheap restriction to modular free residues on most of these moduli. It does not prove the required upper bound on the combined cost, so (259) and the general B1 exclusion remain open.

## An upper bound at the prescribed odd heights

**Partial result for genuine optimizers.** [BD, (253)–(259)](ERDOS_142.md#bd-odd-defects-and-bipartite-matchings) gives a finite upper bound for the rounds in (243). We separate the exact parity constraint from the quantitative estimate needed to contradict B1, following the research plan.

In each mixed word $y_0+y_2-2y_1=\pm h$. At odd $h$, the first and third sites have opposite parity. Fix any global set $P$ of pairs. Discard supports containing a pair in $P$. From each remaining support choose one even and one odd site and join them. Let $c_h(P)$ be the smallest possible maximum matching size over all such choices at height $h$. Then for demand $s$,
$$
 \boxed{\displaystyle
 s R_s\le |P|+\sum_h\min(s,c_h(P)).
 }
$$
Indeed selected words containing a pair in $P$ consume distinct pairs globally. At each height the others project to disjoint edges. Any explicit choices give a valid upper bound. Optimizing the choices gives exactly the minimum number of sites hitting the remaining supports, by bipartite matching duality and choosing one covered site in every projected pair.

**A strict improvement.** Take $A=\{0,1,3,4\}$, maximum triple-free on $[6]$, with $N=12$, heights $1,3,5$ and $s=2$. The empty $P$ gives three as the upper bound for $R_2$. Taking $P=\{\{0,1\}\}$ leaves cover costs $1,2,1$. Thus $2R_2\le5$ and $R_2\le2$. Heights 1 and 3 attain two rounds with supports $\{0,1\},\{3,4\}$ and $\{0,3\},\{1,4\}$ respectively. This example uses the version permitting repeated entries. BD.1 gives a separate improvement with distinct entries.

**What would finish the argument.** For one height on the full clipped set, with no prior deletions and $P=\varnothing$, a projected graph with a vertex cover of size below $\delta g-b_h/2$ would suffice. Delete those sites from both copies. The remaining free set would have size greater than $2g-2\delta g$, contradicting B1. Here $b_h$ counts the clipped occupied sites. For many heights, (259) gives an alternative threshold including global pair costs. For triples on consecutive odd heights the new bounds on pair multiplicity are $3r_3(2M)$ for opposite parity and $2r_3(2M)$ for equal parity.

**Open step.** Neither the required small cover nor (259) has been proved for every exceptional sequence. Equation (253) shows why merely optimizing the choice of pairs cannot by itself supply the missing estimate.

## Can genuine optimizers support the rounds in (243)?

**Partial result.** [BB, (244)–(248)](ERDOS_142.md#bb-pair-covers-and-the-cost-of-stopping-the-rounds) gives a finite upper bound and an inverse statement. [BC, (249)–(252)](ERDOS_142.md#bc-what-optimality-alone-forces-for-three-terms) shows why the prescribed odd height matters. We follow the method described in BA of separating exact constraints from quantitative losses.

Let $s=\lceil\delta g/(16k)\rceil$ and let $\tau_h$ count the fewest source sites meeting every remaining mixed word at height $h$. A round chooses $s$ disjoint supports. If $I$ is the set of heights in any maximal collection of rounds with no repeated pair, then
$$
 \sum_{h\notin I}(\tau_h-k(s-1))_+
 \le \binom{k}{2}s|I|\big(2k(k-1)r_k(M)-1\big).
$$
Indeed at each unused height discard words containing an already used pair. The union of a maximal disjoint family of remaining words meets all of them and costs at most $k(s-1)$ sites. For discarded words add one endpoint per active used pair. Each such pair is active at most $2k(k-1)r_k(M)-1$ times outside the selected heights by BA.5.

Consequently if even one maximal collection stops at $o(M/r_k(M))$ rounds, then almost every good height has $\tau_h\le k(s-1)+o(s)$. Delete this cover from both rows. Counting the two source deletion allowances of $\delta g/8$ each and the clipping loss gives
$$
 2g-r_k(N)\le(5/8+o(1))\delta g,
$$
contradicting the B1 lower bound $2\delta g$. **Early termination is the unproved premise.** The bound in (244) can certify it using site prices at each height and pair prices shared by all heights.

For triples, even without B1, a genuine maximum $A$ forces $\gg M/r_3(M)$ rounds of $\lceil g/100\rceil$ disjoint triples with one fixed multiplier $j\in\{1,2\}$ and $|x+z-2y|=jh$ under BC.1's size conditions. Indeed after small deletions the two translates $Y_h,Y_h+h$ are disjoint in $[n]$. A cover of both defect families must cost at least $|Y_h|-g/2$, since deleting it from both rows leaves a free set. At least half the good heights therefore have the same multiplier with cover size at least $g/5$. Apply the preceding pair count. Only $j=1$ gives the prescribed odd lift. If odd rounds are scarce at sublinear demand, (252) forces at least $(1-o(1))g$ midpoint incidences in the two directions combined.

**Finite witness.** On $[15]=\{0,\ldots,14\}$ the set $\{0,1,3,4,9,10,12,13\}$ is maximum triple-free. At $N=30$ the following supports give actual mixed triples of $2A$ and $2A+h$ after clipping. Entries in a support are listed in numerical order, with no prescribed midpoint role.

| Odd height | First support | Second support |
|---|---|---|
| 3 | 1, 4, 10 | 0, 3, 9 |
| 5 | 0, 4, 13 | 1, 9, 12 |
| 7 | 9, 10, 13 | 3, 4, 12 |

All 18 pairs are distinct. The [enumeration](../erdos142-paircover-2026-12-27/check.py) verifies maximal size and the lifts. This example concerns the finite incidence requirements alone. It supplies no B1 sequence and no asymptotic upper bound.

## What a B1 exception forces across different heights

**27 December 2026.** [BA, equations (239)–(243)](ERDOS_142.md#ba-removing-repeated-sites-and-extra-linear-relations-at-every-fixed-length) applies the separation of exact constraints and quantitative losses illustrated in [OpenAI’s research summary, §§31 and 38](https://github.com/openai/math/blob/main/reasoning_traces/quasipolynomial-arithmetic-progressions.pdf). The deduction here concerns #142.

Fix $k\ge3$ and an original B1 length $N$. Let $n=\lceil N/2\rceil$, $g=r_k(n)$ and $\delta=1-2^{-\sigma}$ with B1’s exponent. Then $2g-r_k(N)\ge2\delta g$ and $\delta\gg1/\log\log N$. Fix any maximum free set $A$ on $[n]$. Choose any arithmetic progression of $M$ odd heights in
$$
                  1\le h\le n/(\log\log N)^{1+\zeta}
$$
for fixed $\zeta>0$. One can select $\gg_k M/r_k(M)$ different heights. Each selected height has at least $\lceil\delta g/(16k)\rceil$ words on $A$ whose second differences alternate between $h$ and $-h$. Their supports are disjoint within each height. **No pair of distinct sites is used twice across the entire selection.** The conclusion survives any one common deletion of at most $\delta g/8$ sites. This version allows repeated entries within a word.

**Proof.** Interleave $2A$ and $2A+h$ as in AZ.4. A maximal packing that is too small would let us delete its source sites from both copies, leaving a free set larger than $r_k(N)$ even after clipping. Each word has the form $y_i=y_0+i d+h u_i$ with $u_0=u_1=0$ and $u$ having alternating second differences $\pm1$. Fix two distinct sites and their positions. Some other coordinate varies with nonzero slope in $h$, since $u$ is not affine. Its integral values form an arithmetic progression of at most $M$ terms, of which at most $r_k(M)$ belong to $A$. Thus a fixed pair occurs in at most $2k(k-1)r_k(M)$ candidate words across heights. Greedy selection from twice the requested number per height proves the claim.

**What the quantitative input adds.** Assume the manuscript estimate in AG.2, $r_k(M)/M\le C_k\exp(-c_k(\log M)^{\varepsilon_k})$. For $M\ge\exp((\log\log N)^\gamma)$ with $\gamma>1/\varepsilon_k$, the number of selected heights exceeds every fixed power of $\log N$ eventually. Each word can now be required to have **$k$ distinct entries**. For any fixed $D>0$, every relation $\sum_i\lambda_i y_i=0$ with integer coefficients $|\lambda_i|\le(\log N)^D$ and $\sum_i\lambda_i=0$ must satisfy $\sum_i i\lambda_i=\sum_i u_i\lambda_i=0$. These are exactly the relations forced by the pattern.

The key is to remove sites separated by a nonzero rational multiple $ah/b$ with bounded numerator and denominator. Equation (239) controls the total deletion cost averaged over heights. Equation (241) also extends the distinct-site obstruction for the prime test (227) to every fixed $k$. The [finite checks](../erdos142-heights-2026-12-27/checks.log) cover the arithmetic and small examples. They do not prove the asymptotic comparison.

**Remaining gap.** The available pair budget still allows this many rounds. Neither the estimate above nor the disjointness argument forces the low repair cost needed for the prime-weight contradiction. A1 and the requested all-length asymptotic remain open.

## Two-piece joining theorem

Write $n=\lceil N/2\rceil$, $u=r_k(n)$, $r=r_k(N)$. For free $A\subset[0,n)$ and $B\subset[n,N)$ let $\tau$ be the fewest sites of their union meeting every progression that crosses the split.

### Exact cost at every length

$$
 J_k(N):=\min_{A,B}\big((u-|A|)+(u-|B|)+\tau\big)=2u-r.
$$

**Proof.** Deleting a crossing cover leaves a free set, so $|A|+|B|-\tau\le r$. Splitting a maximum free set of $[N]$ attains equality with $\tau=0$. The right half is shorter by one for odd $N$, and its deficit already includes that loss. In particular
$$
 \log(1+J_k(N)/r)=
 \log\frac{\rho_k(n)}{\rho_k(N)}+\log(2n/N),\qquad
 0\le\log(2n/N)\le1/N .
$$
Since $0\le J_k(N)/r\le1$, the requested small joining cost is equivalent to the B2 halving estimate. The identity alone gives no upper bound of the required order.

**Why both halves must be allowed to change.** At $k=5,N=15$ the ranks of the two halves are 7 and 6, and the full rank is 12. The minimum cost is 2. Requiring each piece to be maximum raises the cost to 3. [AH.2 gives the complete case check](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces).

### Uniform construction on most scales

**Theorem.** For large integer $J$, among $J\le j<2J$ at most $O(\sqrt J\,(\log J)^2\log\log J)$ indices need to be excluded. For every other $j$ and **every** integer $2^j\le N<2^{j+1}$ there are free pieces with no crossing progressions and
$$
 (u-|A|)+(u-|B|)=O\!\left(\frac{r}{(\log\log N)^2}\right).
$$

**Proof.** Put $d_i=r_k(2^i)/2^i$ and $h=\lceil3\log_2\log J\rceil$. Take one maximum free set of length $b=2^{j+h}$. Divide its interval into blocks of length $N$ with a possible shorter last block. Translate the fullest block to zero, pad with empty sites, and split at $n$. Its size satisfies $s\ge Nd_{j+h}/(1+N/b)$. Both pieces together remain free. Partitioning the half interval into blocks of length at most $a=2^{j-h}$ gives $u\le(n+a)d_{j-h}$. Therefore
$$
 \frac{2u-s}{r}
 \le (1+1/N+2^{1-h})(1+2^{1-h})\frac{d_{j-h}}{d_{j+h}}-1 .
$$

The $d_i$ decrease weakly by halving. The digit construction in [AH.3](ERDOS_142.md#ah-the-exact-cost-of-joining-two-free-pieces) proves $\log(d_l/d_{l+m})\le C\sqrt m$ by copying a maximum free set into residue classes containing no nonconstant modular midpoint. Summing $\log(d_{j-h}/d_{j+h})$ counts each nonnegative consecutive log drop at most $2h$ times. The sum is at most $2Ch\sqrt{J+2h}$. Hence at most $2Ch\sqrt{J+2h}(\log J)^2$ indices exceed $(\log J)^{-2}$. Elsewhere the displayed bound gives the result since $2^{-h}\le(\log J)^{-3}$ and $\log\log N=\log J+O(1)$.

### How tightly B1 lengths must cluster

**Result.** The earlier AH.4 bound can be sharpened. Fix $k\ge3$ and $\delta>0$. Among $J\le j<2J$, at most
$$
                   O_{k,\delta}(\sqrt J\log J)
$$
blocks $[2^j,2^{j+1})$ contain even one $N$ with $C_{H(N)}(N)\ge(1+\delta)r_k(N)$. They can be covered by $O_{k,\delta}(\sqrt J)$ intervals of $O_k(\log J)$ consecutive block indices. This applies both to original excesses and to B1 selected lengths by taking $1+\delta<\sqrt{a_0}$.

**Proof.** Let $X_j$ be the largest log score ratio in block $j$. Take $P=J^{4k-2}$, $h=\lceil2\log_2 J\rceil$, $w=h+\lceil\log_2 P\rceil$. Apply (146) using all primes up to $P$. There are $\gg P/\log P$ primes by AG.2, each step has at most $2J$ distinct prime divisors, and $H(N)=O_k(J^{4k-4})$. The progression term is therefore nonpositive for large $J$. Partition each shorter interval into pieces of length at most $2^{j-w}$ and the interval of length $2^{j+h}$ into pieces of length at most $N$. The two rounding factors are each at most $1+2^{1-h}$, giving
$$
 X_j\le\log(d_{j-w}/d_{j+h})+2^{2-h}.
$$
Each consecutive drop appears at most $h+w$ times. Equation (152) bounds their total over the union by $O(\sqrt J)$. Thus $\sum X_j=O_k(\sqrt J\log J)$, and each counted block contributes at least $\log(1+\delta)$. If indices are separated by at least $h+w$, their drops are disjoint and each contributes at least $\tfrac12\log(1+\delta)$ for large $J$. Taking a maximal such subfamily proves the covering assertion.

**Why this still allows every selected length to be exceptional.** B1 itself forces, along its selected sequence,
$$
 \liminf(\log\log N)\frac{J_k(N)}{r_k(N)}
 \ge\frac{\log a_0\,\log2}{2(4k-3)}>0 .
$$
By (154), every sufficiently late selected length must therefore lie in a discarded block. Proving that this cannot happen would exclude the assumed unbounded fixed-excess sequence and establish A1. A vanishing proportion of exceptional blocks is compatible with this concentration.

**Test of the method.** [AI.2–AI.3](ERDOS_142.md#ai-counting-blocks-with-genuine-score-excess) construct an artificial integer rank and score model attaining $\Omega(\sqrt J\log J)$ selected blocks. It obeys the stated subadditivity and product tests, uses one integer step profile for every aggregate row test, and makes the displayed B1 minimization select the starting length itself on those blocks. This shows that those numerical conditions alone cannot prove the desired exclusion. The following result shows why the exact rank profile cannot come from actual subsets.

## What shared residue incidences rule out

**Finite theorem.** Let $F$ be a maximum free subset of $[N]$, $m=|F|$, $\delta=m/N$. For integers $Q,\ell\ge1$ with $4Q\ell<N$ put
$$
 D=(r_k(\ell)-\delta\ell)_+,\qquad
 E=\max_{\ell\le t<2\ell}(r_k(t)-\delta t)_+ .
$$
Then
$$
 \boxed{(m-4Q\ell)_+\big(1-r_k(Q)/Q\big)\le ND+\ell(Q+1)E.}
$$

**Proof.** Fix an occupied site $x$ at least $2Q\ell$ places from the ends. The indices $1\le q\le Q$ for which $x+q\ell\in F$ are free, since an index progression would give an actual progression in $F$. Thus at least $Q-r_k(Q)$ translates are missing for each such $x$.

Fix $q$ and consider consecutive windows of length $\ell$ in each row modulo $q$. If $x+q\ell$ is missing, moving the window starting at $x$ forward one position loses one point. The new window is at least one below rank. Distinct starting sites charge distinct windows at this stride.

To count the deficits, partition each row with a prefix of length $\ell+a$, full middle windows, and a suffix of length between $\ell$ and $2\ell-1$. As $a$ runs from $0$ through $\ell-1$, every charged window occurs exactly once. In one partition with $z$ middle windows the two ends in each row exceed their combined density allowance by at most $2E$. The total middle deficit is at most $zD+2qE$ since the whole set has density $\delta$. Sum over all phases using $z\le N/\ell$, then over $q$, and divide by $Q$. This proves the inequality. [AJ.1](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) also gives the correction terms for a set containing progressions, retaining the same original sites across strides.

**Consequence for the AI model.** Before ramp $i$, take $N=2^{i^2-1}$, $A=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$. The model prescribes $r_3(t)=\lceil\alpha t\rceil$ at $N$ and throughout $[A,4A]$. The rounding argument in AJ.2 finds $\ell\in[A,2A]$ with $D\le\alpha/4$, while $E\le1$. Use $Q=9$ and $r_3(9)\le6$ from three disjoint triples. The theorem forces $\alpha N\le264\ell$, contradicting $\alpha N/\ell\to\infty$. Thus these exact large-length rank prescriptions cannot occur for actual progression-free sets.

**Why the exceptional blocks remain possible under this test.** B1 requires no exact rounded plateau. In AJ.3, raising the artificial ranks by at most two sites preserves the model's fixed excess and selected blocks while making $ND\ge m$ in the free-set inequality. This modified numerical profile has no claimed realization by actual sets. The argument eliminates the original profile but does not exclude an unbounded B1 sequence.

## A bound that survives the two-site perturbation

**Theorem.** Let $K,L\ge1$ be integers, $Q=4K$ and $N\ge4Q^2(L+K)$. Take $F(t)=r_k(t)$ and $a=1$, or $F(t)=C_v(t)$ and $a=1-1/k$ at one fixed price $v>0$. If $\delta=F(N)/N\le a/2$, then
$$
 \boxed{\displaystyle
 \left(\max_{L\le t\le N}\big[F(t)-\delta t\big]\right)^2
       \ge Q\delta(a-\delta)/192 .}
$$

**Proof.** Call the maximum $E$. For the rank use the indicator $u$ of a maximum free set. For the score give each occupied site of an optimizer weight $1-\deg(x)/(kv)$ and all other sites zero. One-site deletion gives $\deg(x)\le v$. In either case the weights sum to $F(N)$, their nonzero values are at least $a$, and their sum on any progression of length $t$ is at most $F(t)$. In the score case all internal progressions are fully charged. Thus $f=u-\delta$ has zero total and every progression of length at least $L$ has sum at most $E$.

Restrict $f$ to $[QL,N-QL)$, extending by zero to obtain $g$. For the sums of $g$ on all length-$K$ windows at strides $1\le q\le Q$, denote the sum of squares by $\mathcal W$. [AK.1 gives the full counting argument](ERDOS_142.md#ak-squared-window-deviations-overcome-bounded-additive-errors) for
$$
 \frac{K^2}{2}\sum_x g(x)^2\le\mathcal W\le3NQE^2 .
$$
For the lower bound each Fourier frequency has a stride with all $K$ phases in a quarter circle. For the upper bound group starts in each residue row modulo $L+K$ in row coordinates. The gaps between selected windows have at least $L$ positions. Complementary gaps bound the negative excesses, while overlapping intervals bound the positive ones. Both totals are at most $E$ minus the full row sum. Squaring before combining rows preserves the gain missing in AJ.

Put $V=\delta(a-\delta)$. The inequality $u^2\ge au$ and the upper bounds on the two trimmed ends give $\sum g^2\ge3NV/4-2E$. If $E\le NV/8$, inserting $\sum g^2\ge NV/2$ proves the theorem. Otherwise $E^2>N^2V^2/64\ge QV/192$ since $NV\ge1/3$ and $N\ge Q$.

**What this excludes.** For $N=2^{i^2-1}$, $L=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$, suppose $|r_3(t)-\alpha t|\le B_i$ throughout $[L,N]$. Then $E\le2B_i$. Taking $K=\lfloor2^{i/2}/32\rfloor$ forces $B_i\gg2^{15i/64}$ by AK.3. The perturbed ranks of AJ.3 have $B_i\le3$, so they cannot be genuine ranks. The same proof rules out every fixed additive tolerance on these intervals.

**Why this does not exclude every B1 sequence.** B1 itself gives $E\gg r_k(N)/\log\log N$ at a selected length by testing $t=\lceil N/2\rceil$. That already exceeds the scale required here, which is at most $O(N^{1/6})$. The contradiction above uses a long flat interval *before* the selected length. B1 does not force one. AK.4 also gives a numerical rank profile with a growing additive correction that passes the displayed rank inequality and retains the B1 selection gaps. No actual sets realizing that profile are known from this work.

## A comparison for nonflat density profiles

**Theorem.** Fix $N\ge k\ge3$, $H>1$ and a price reduction factor $t\ge1$. Let $n_{qi}$ be the lengths of the residue rows modulo $q$ in $[N]$. Set
$$
 D_q=\max_{1\le v\le H}
 \left(C_v(N)-\sum_{i=0}^{q-1}C_{v/t}(n_{qi})\right)_+,\qquad
 \Delta=C_H(N)-r_k(N).
$$
For every choice of nonnegative weights $\lambda_q$ on $2\le q\le N$,
$$
 \boxed{\sum_q\lambda_q D_q\le t\Delta
 \max_{1\le d\le\lfloor(N-1)/(k-1)\rfloor}\sum_{q\mid d,\ q\ge2}\lambda_q .}
$$
No density regularity is assumed. The maximizing price may differ for every modulus.

**Proof.** Take a common price subdivision including the maxima and all breakpoints of the score curves, which are piecewise affine in reciprocal price. On each segment $[v_-,v_+]$ use one full-interval optimizer for every modulus. Let $m,e$ be its size and progression count, and $e_q$ the count with step divisible by $q$. The sum of row scores at price $v_+/t$ is at least $m-t e_q/v_+$. A positive gap at $v_+$ therefore requires $e<t e_q$. The row sum is nondecreasing with price, so the increase of the positive gap is at most $t e_q(1/v_- - 1/v_+)$. If the gap ends at zero the same bound is immediate.

All gaps start at zero by restriction of a free maximum. Sum up to each maximizing price and extend the nonnegative bounds to the full subdivision. On each segment a progression with step $d$ incurs weight at most the displayed maximum. The increments $e(1/v_- - 1/v_+)$ telescope to $\Delta$. This proves the theorem.

**What it forces at B1 lengths.** Choose prime weights $\log p$. The maximum divisor weight is at most $\log N$. For $\Delta>0$, at most $2t\log N/(\eta\log P)$ primes in $[\sqrt P,P]$ can have $D_p>\eta\Delta$. On every other prime the shorter scores must recover the full score up to $\eta\Delta$ at **all** prices simultaneously. If the shorter free ranks account for at most $(1-2\eta)\Delta$ of the gain above $r_k(N)$, the row scores must still exceed their free ranks by at least $\eta\Delta$ in total at price $H/t$.

**What this rules out.** [AL.3](ERDOS_142.md#al-one-set-of-residue-tests-for-the-entire-price-interval) excludes the AI step assignment at its selected ramp lengths by the parity test $e<2e_2$. A separate test at later lengths rules out the entire two-line score family attached to the nonflat AK.4 ranks independently of step assignments. The later lengths are not assumed to be B1 minimizers.

**What remains open.** AL.4 retains the same numerical ranks and B1 selection gaps but changes the score curve. It passes the boxed comparison for every choice of weights and reduction factor at large lengths. No common set realizing that curve has been constructed. The missing step is to show that genuine optimizers on every hypothetical B1 sequence violate a necessary condition, for example by forcing the weighted shortfalls in (166). The present theorem bounds those shortfalls from above.

## Exactly when a prime satisfies (166)

**Status.** The individual-prime question has an exact answer. The requested contradiction for an entire prime family remains open.

Fix $U=C_H(N)$, $r=r_k(N)$, $\Delta=U-r>0$, $0<\eta<1$, $c=\eta\Delta$ and $t\ge1$. Let $R_p$ be the sum of the free ranks of the actual residue rows modulo $p$. Inequality (166) asks for some $1\le v\le H$ with
$$
             \sum_i C_{v/t}(n_{pi})<C_v(N)-c .
$$
This is impossible if $R_p\ge U-c$. Otherwise let $g_j$ be the minimum number of ordinary progressions on $j$ sites, and $h_j$ the minimum number internal to the rows on $j$ sites. For either table write $L_b(z)=\max_{j:b_j>0}(j-z)/b_j$. Then (166) holds exactly when
$$
 t\,\theta_p(\eta)>1,\qquad
 \theta_p(\eta)=\max_{R_p\le z\le U-c}
                   \frac{L_g(z+c)}{L_h(z)} .
$$
Set $\theta_p=0$ in the impossible case.

**Proof.** A score above free rank equals $z+c$ at reciprocal price $L_g(z+c)$ by solving all the affine score inequalities. For $z>R_p$ the row sum is strictly below $z$ precisely when its reciprocal price exceeds $L_h(z)$. This gives the test in both directions. A strict ratio at the left endpoint persists immediately to its right by continuity. On each common linearity interval the ratio lies between its endpoint ratios, so a finite check suffices.

**A sufficient condition using only free ranks and the full score.** If
$$
 R_p<U-c,\qquad t>H\left(\frac{R_p}{U-c}\right)^{k-1},
$$
then (166) holds at $v=H$. Indeed, set $z=U-c$ and retain sites of an internal-edge minimizer independently with probability $s=R_p/z$. Deletion of one point per surviving internal edge gives $sj-s^k h_j\le R_p=sz$. Thus $L_h(z)\le s^{k-1}$ and $L_g(U)=1/H$, proving the strict comparison.

**A genuine example.** For triples in $[5]$ at $H=524288$, take $p=2,t=10,\eta=1/2$. The full and row scores are $\max(4,5-4/v)$ and $\max(4,5-10/v)$. The gap at $v=10$ is $3/5>\Delta/2$. The gap at $H$ is only $6/H<\Delta/2$. Testing the endpoint alone can miss a qualifying prime.

**The remaining quantifier.** To obtain the requested contradiction, B1 would have to force primes with $\theta_p(\eta)>1/t$ of total log weight greater than $t\log N/\eta$. The preceding all-price theorem forbids that weight at every genuine finite instance. A single qualifying prime cannot resolve the conflict. [AM.4–AM.5](ERDOS_142.md#am-an-exact-threshold-for-166) also prove the simultaneous bound
$$
 \sum_p(\log p)\int_0^1\theta_p(\eta)\,d\eta\le\log N
$$
and derive the rank-only inequality (171). B1 supplies lower bounds on shorter densities, while the sufficient condition above needs upper control of the shorter ranks. That implication is missing.

## A lower bound on qualifying prime weight

**Conditional result.** Fix the same $t,\eta$ for all primes. Write $W$ for their qualifying log weight. A single shorter length $n\ge2$ suffices if, writing $Q=N/n$, we can prove
$$
 (1+\epsilon)Q C_{v/t}(n)<C_v(N)-\eta\Delta
$$
for some $1\le v\le H$ and fixed $0<\epsilon<1$, with $Q$ sufficiently large relative to $t\log N/\eta$. More precisely, as $Q\to\infty$,
$$
 W\ge\left[\epsilon\left(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}\frac1j\right)+o(1)\right]Q.
$$

**Proof.** Split each residue row into at most $\lceil Q/p\rceil$ pieces of length at most $n$. Ignoring edges between pieces gives a row sum at most $p\lceil Q/p\rceil C_{v/t}(n)$. All primes up to $\epsilon Q$ qualify. So do those in each interval $(Q/j,(1+\epsilon)Q/j]$ for the indicated $j$. These ranges are disjoint. Summing their log weights by the prime number theorem gives the bound. See [AN.1](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) for the finite form and the precise contradiction threshold.

**Why B1 has not supplied this witness.** At $v=t=H$ the test needs an upper bound on the shorter free density. At smaller $t$ it needs an upper bound on the shorter score. B1's density gains alone supply neither.

**A stronger obstruction.** [AN.2–AN.3](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) construct a numerical triples model with the B1 excess and minimizer. Each option has integer counts $a_s$ by step, decreasing in $s$. At every subdivision the child counts at step $s$ sum to at most the parent count at step $qs$, and the child sizes cover the parent size. Thus for cost $e=\sum_s a_s$ the internal cost satisfies $e_q=\sum_s a_{qs}\le e/q$. Whenever $q\ge t$, the row score at $v/t$ is at least the parent score at $v$. Every qualifying prime is below $t$, so $W=O(t)$, far below the required weight. The model allows slack when subdividing. It does not realize the rows as restrictions of a common set. **The proof for genuine B1 sequences remains open.**


## Exact occupancy and qualifying primes

**Status under B1 failure.** Equation (238) gives a sufficient prime-weight test directly in the joint residue counts for triples. A separate selection gives a test from the shorter free ranks for every fixed progression length, including reduced prices above one. The rank test may certify an empty family. A restricted-family construction shows why unrestricted optimality matters.

### Prime weight from actual occupied sites

[AY](ERDOS_142.md#ay-a-prime-weight-test-on-one-actual-shorter-optimizer) and [AZ](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) give two sufficient tests. Here is the two-row version. Take $F=C_v(N)$, $1\le v\le H$, $w=v/t$, $t\ge1$, $0<\eta<1$, $c=\eta\Delta<F$ and $0<\epsilon<1$. For $Q=2^b$, $b\ge1$, with $(1+\epsilon)Q\le N$ put $n_j=\lceil N/2^j\rceil$ and $g_j=C_w(n_j)$.

At each $j=1,\ldots,b$, take two optimizers $A,C$ on $[n_j]$, allowing $A=C$. Interleave them as $2A$ and $2C+h$ for a positive odd $h$. Delete $U\subseteq A$, $V\subseteq C$ and clip to $[n_{j-1}]$. Write $B_j$ for the number of additional sites lost in clipping and $M_j$ for the number of surviving **mixed** progressions. These alternate between the copies. In the original coordinates their second differences alternate between $h$ and $-h$. Put
$$
 l_j=\min\left\{\frac12,\,
         \frac{|U|+|V|+B_j+M_j/w}{2g_j}\right\}.
$$
Then
$$
 \sum_j-\log(1-l_j)<\log\frac{F-c}{(1+\epsilon)C_w(N)}
 \quad\Longrightarrow\quad
 W(t,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p
$$
with the sum over primes. Indeed internal edges can only disappear and the score after clipping is at most $g_{j-1}$. Inclusion also gives $g_{j-1}\ge g_j$. Thus $g_{j-1}\ge 2g_j(1-l_j)$. Multiply the bounds and split every prime row into pieces of length at most $n_b$. At a common price the contradiction threshold for this sum is $t d_v\log N/(d_v+c)$ with $d_v=e(B)/v$ for a full optimizer $B$ at $v$ and $F>r_k(N)$.

**What failure forces.** Write $F=C_H(N)$ at an original B1 length. For any fixed $\tau>0$ and $1\le w\le H$ with $C_w(N)\le(1-\tau)F$, a chain of $O_k(\log\log N)$ halvings must have one length where every pair of optimizers and every sufficiently small odd shift incur large mixed costs. Equation (233) gives the quantitative bound after deletions. At price one even the first halving works by B1.

In particular let $k=3$, $n=\lceil N/2\rceil$, $g=r_3(n)$, $L=\log\log N$. For **every** maximum free set in $[n]$ and each fixed $\zeta>0$, almost every odd $h\le n/L^{1+\zeta}$ must admit at least $(1-2^{-\sigma})g/48$ pairwise disjoint triples of distinct source sites with $|x+z-2y|=h$, where $\sigma$ is the original B1 exponent. The proof uses actual occupied sites at the ends and the [Bloom–Sisask bound](https://arxiv.org/abs/2309.02353) to control repetitions. Disjointness is for each height separately.

Reflection also gives a simultaneous residue test in (235)–(236). For any fixed $0<\xi<1$, remove at most $(1-\xi)(1-2^{-\sigma})g$ sites from any such maximum to obtain $A'$. The sums $x+2y+z$ with $x,y,z\in A'$ cover every class modulo every odd $q\le n/L^{1+\zeta}$. This uses the same surviving sites for all moduli. With the smaller deletion allowance $(1-2^{-\sigma})g/4$, AZ.8 gives a stronger conclusion up to $q\le \lfloor n/L^{1+\zeta}\rfloor/(4\lceil\exp(L^{10})\rceil)$. Every class modulo each such odd $q$ contains one exact sum with at least $(1-2^{-\sigma})g/6$ disjoint representations on distinct surviving sites.

**Joint parity constraint.** For odd $q\le n/L^{1+\zeta}$ put $m_{i,0},m_{i,1}$ equal to the even and odd populations in residue $i$ of the original maximum. If $T\cup(c-T)$ is free of nonconstant modular midpoint triples, (237) forces
$$
  \sum_{i\notin T}(m_{i,0}+m_{i,1})
      +\sum_{i\in T}\min(m_{i,0},m_{i,1})
        \ge(1-o(1))(1-2^{-\sigma})g.
$$
Otherwise delete those sites and use the odd target in class $2c$ from (235). The two endpoints would be in the same class modulo $q$ and have the same parity, which is impossible. This uses the actual populations modulo $q$ and $2q$.

**Direct prime test (238).** At each halving take a maximum free source. Group its sites by parity and their joint residue vector in any finite list of odd moduli. For one positive odd $h_j$ discard types containing $D_j$ sites in total so that every remaining triple of types with opposite endpoint parities fails $x+2y+z\equiv 2(n_j-1)+h_j$ in at least one listed modulus. Let $B_j$ count sites clipped in the reflected lift. Then
$$
 r_3(N)+\sum_{j=1}^b2^{j-1}(2D_j+B_j)<\frac{C_H(N)-c}{1+\epsilon}
 \ \Longrightarrow\
 W(H,\eta)\ge\sum_{p\lceil Q/p\rceil\le(1+\epsilon)Q}\log p .
$$
Each discarded site is counted once across its congruences. At the B1 parameters in AZ.10 the weighted loss must be at least $\tau C_H(N)/2$. Proving a smaller loss for some choice on every exceptional sequence is open. In the [finite tests](../erdos142-occupancy-2026-12-26/joint.log), 146 of 804 parameter choices met the sufficient test in (238). All 162 certified prime occurrences passed direct comparison. None reached the weight needed for a contradiction.

At $N=30$ a symmetric lift produces 12 sites, the full rank. If its source must be a subset of a maximum free set at length 15, the best such lift at height one gives only ten sites. [AZ.7](ERDOS_142.md#az-one-odd-height-at-a-time-and-all-pairs-of-shorter-optimizers) verifies this by enumeration. The general test (230) permits a smaller starting set with its score deficit included.

The other test (227) works with **one optimizer on one shorter interval**. Its residue labels encode a list of nonzero second differences while allowing at most two label directions per ordered word. Equation (229) shows how many such words must remain after every small deletion on an exceptional sequence. Neither test supplies a cheap repair in general.

### A common price for the rank test

Suppose $C_{H(M)}(M)\ge a r_k(M)$ on an unbounded sequence, $a>1$. Fix $\nu>0$ and $1<b<a^{1/(1+\nu)}$. [AR.1–AR.3](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) give new starting lengths $M$, selected lengths $N$ and $1<v\le H(N)$ with $F=C_v(N)>\sqrt b\,r_k(N)$. This selection need not equal the original B1 minimizer. Write
$$
 T=(21/13)H(M)\log M,\quad \sigma=\frac{\log b}{2\log T},
 \quad s=\frac{\nu\log b}{\log H(M)},\quad
 n_q=\lceil N/q\rceil,\quad Q_q=N/n_q,\quad
 u_q=\frac{q r_k(n_q)}{r_k(N)} .
$$
Take $0<\xi<1-1/\sqrt b$, $\eta=\xi F/\Delta$, $\Delta=C_{H(N)}(N)-r_k(N)$, and $t\ge1$. Then **every prime** in
$$
       \mathcal P=\{p\le N:u_p<(1-\xi)
                        \min(\sqrt b,Q_p^{\sigma/2}t^{s/2})\}
$$
satisfies (166) at $v$. Their total log weight is therefore a lower bound on $W(t,\eta)$.

**Proof idea.** Select near a running maximum or limsup of the best ratio $C_w(l)/(r_k(l)w^{s_l})$ with $s_l=\nu\log b/\log H(l)$. Freeze the price cap at the smallest $H$ in the selection interval and maximize the resulting ratio times $(M/l)^\sigma/\rho_k(l)$. The two factors of inverse density give the square in
$$
 \frac{J_q(v/t)}F\le\frac{u_q^2}{Q_q^\sigma t^s}
$$
when $v/t\ge1$ and $n_q$ is inside the selection interval. At smaller prices use the free rank. Below the interval B1 already forces $u_q>\sqrt b$. These give the strict gap. The full proof checks the floor, the frozen exponent and both ends of the price range.

**Exact occupancy constraint.** Fix one optimizer at $v$. Let $a_j$ count its progressions of step $j$, $e=\sum_j a_j$, $e_q=\sum_{q\mid j}a_j$. Restricting this same set gives $J_q(v/t)\ge F+(e-t e_q)/v$. If $u_q<\sqrt b$, then $e_q>0$ and taking $t=e/e_q$ forces
$$
     \frac{e_q}{e}\ge Q_q^{\sigma/s}u_q^{-2/s}.
$$
In particular
$$
 \boxed{\displaystyle
 \sum_{\substack{p\ \mathrm{prime}\\p\le N,\ u_p<\sqrt b}}
  (\log p)Q_p^{\sigma/s}u_p^{-2/s}
 \le \sum_j (a_j/e)\log\operatorname{rad}(j)\le\log N.}
$$
Here $\operatorname{rad}(j)$ is the product of the distinct primes dividing $j$. For a nonempty certified family the common price also gives
$$
        \sum_{p\in\mathcal P}\log p <
             \frac{t\log N}{1+(k-1)\xi}.
$$
Either inequality would suffice for a contradiction if the shorter ranks forced a violation. Neither violation has been established.

**The same sites in every row.** [AR.5–AR.6](ERDOS_142.md#ar-a-lower-bound-from-a-joint-choice-of-length-and-price) strengthen the inverse-power sum by choosing the price separately in every row, with gains from changing occupied sites and vacancies. Set $\Lambda_q=(Q_q/q)u_q^2 Q_q^{-\sigma}$, $t_0=\Lambda_q^{1/s}$. For $u_q<\sqrt b$ and $1<t_0<v$, equality $t_0 e_q=e$ forces every row to be optimal at $v/t_0$ and all row occupancies and costs to be equal. Away from both price endpoints, $t_0 e_q/e=1+o(1)$ forces mean absolute relative occupancy deviation $o(s)$. These are necessary conditions. The argument does not force equality.

### A stronger mixed-prime comparison

For $Q=N/n\to\infty$ and positive prices,
$$
 Q\ge\frac43\frac vw\log N
 \quad\Longrightarrow\quad C_v(N)\le(1+o(1))Q C_w(n).
$$
Thus the B1 cutoff with $v=H(N),w=1$ can use **$4/3$ in place of $21/13$**. The previous constant above also remains valid.

**Proof.** [AW](ERDOS_142.md#aw-a-sharp-partition-bound-for-mixed-prime-strides) constructs weighted partitions of $D$ slots, $D$ dyadic. At each position and width the covering weight is at most one. Count the first and last blocks to get total weight at most $3D/4+1/2$. The construction attains this by adding pairs of blocks around each successive dyadic center to balance the flow across cuts. Give width $h$ a prime proportional to $\log p$ in $[hQ/D,(h+1)Q/D)$. Each residue row has length at most $n$. A progression can be charged only when both ends are inside the block and its step is divisible by that prime. The disjoint bins and position capacities bound the mean charge per edge by $(4/3+o(1))\log N/Q$. The number of rows in expectation is at most $(1+o(1))Q$ with $D$ growing sufficiently slowly. Apply the row score bound and absorb the remainder by the degree inequality.

**When full optimality helps.** For polylogarithmic $Q\gg\log N$ with $Q/\log N\to\infty$, AW.4 gives actual sets that satisfy all deletion comparisons and force that constant even if a full partition can adapt to the set, with row budget $(1+o(1))Q$. They admit a profitable insertion. [AX](ERDOS_142.md#ax-an-improvement-using-the-end-occupancies-of-a-genuine-optimizer) adds partial partitions through previously unused widths. Two short ends are omitted. Copying a shorter optimizer into ternary residue classes bounds the number of occupied sites lost from a genuine full optimizer. Consequently, for each fixed $\beta_0>0$ there exist $c<4/3$ and $\epsilon>0$ such that if $e/(v C_v(N))\ge\beta_0$ for a full optimizer and $Q\ge c(v/w)\log N$, then
$$
             Q C_w(n)\ge(1+\epsilon-o(1)) C_v(N).
$$
At the $4/3$ cutoff, near equality forces the penalty fraction to vanish. The gain for a positive fraction strengthens a lower bound on shorter scores. Certifying primes still requires upper bounds.

### What the occupied sites add

* [AO](ERDOS_142.md#ao-shared-occupied-runs-and-the-cost-of-a-qualifying-prime) proves $a_{js}\ge(m-j(m-a_s))_+$ and $m-a_s\ge m^2/(2e+m)$ for any nonempty $m$-site set. Split the step-$s$ rows into occupied runs. A run of length $l$ supplies $(l-(k-1)j)_+$ progressions of step $js$. Sum first over runs, then over $j$. This rules out (176) even with $o(m/H)$ changes to its size and first count at cost $O(Hm)$. [Lean checks the inequality from the occupied-site predicate](../erdos142-occupancy-2026-12-26/Occupancy.lean).
* [AQ](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) charges each strict gap to **all** full optimizers along the price curve. Writing $d_H=e(H)/H$ for the endpoint optimizer continued from the left in price, a nonempty qualifying family satisfies
$$
 W<\frac{t\log N}{4\eta}
       \left(1+\min\{1,3\eta\Delta/(d_H+\eta\Delta)\}
                     \frac{d_H}{\Delta}\right).
$$
  The endpoint term matters. The factor approaches one quarter of the old bound if $d_H=o(\Delta)$. [AQ.3](ERDOS_142.md#aq-testing-a-qualifying-prime-against-every-full-optimizer) gives the exact cost of optimizing the rows separately.
* [AS](ERDOS_142.md#as-when-row-reoptimization-removes-a-prime-entirely) proves for triples that $N\le7q$ implies $C_v(N)\le J_q(v/q)$ for every price, using pairs with the same parity and the missing midpoints. [AU](ERDOS_142.md#au-what-full-interval-optimality-forces-at-a-cluster-boundary) excludes separated equal blocks on common spacing at least $2L$ for $v>\lfloor L/2\rfloor+1$ by inserting one site. For three-site blocks a universal periodic free replacement has mean size at most two. Even when the starts are required to be multiples of five with free labels, the mean is at most $8/3$.
* [AV](ERDOS_142.md#av-the-initial-price-range-supplies-no-primes) proves at the original B1 lengths that no witness can have score at most $r+\eta\Delta+c_0r/\log\log N$ for fixed $0<c_0<(\log a)\log 2/(2(4k-3))$. At $N=23$ the genuine triples optimizer $\{0,5,15,20\}+\{0,1,2\}$ scores 11 at price 4 against rank 9. Every shorter density is larger, but all its rows at every modulus at least two are free. No prime qualifies up to price 4. The original cap $H(23)$ is much higher.

### Why the remaining implication is substantive

[AP](ERDOS_142.md#ap-exact-row-restrictions-still-leave-a-gap) realizes the numerical B1 conditions with integer sites, exact repeated row restrictions and $W=O(t)$. [AT](ERDOS_142.md#at-all-affine-restrictions-and-zero-qualifying-weight) goes further. It allows every affine restriction and embedding of a subset of any one permitted set. It has unit rank increments, subadditivity and infinitely many B1 minimizers with **zero qualifying primes**. At each selected length the winning set consists of separated consecutive $k$-tuples with no mixed progressions. Every row of stride at least two is free.

Both constructions restrict which sets may compete. Adding a site outside the allowed family can improve the score. They therefore isolate a limitation of the occupancy argument and do not disprove A1. **The unresolved step is to force a cheap repair in AY or AZ, enough ranks below the AR threshold, or another contradiction on every failure sequence.**

## Evidence and limits

| Item | Current scope |
|---|---|
| [AF](ERDOS_142.md#af-a-row-construction-for-every-divisor) | Under (57), the residue comparison holds at every divisor. For triples, cheapness plus small overlap forces many local incidences. The converse has not been established. |
| [Lean checks](../erdos142-fibers-2026-12-26/lean.log) | Twelve arithmetic lemmas from AF. The construction, combinatorial counts and limits have separate written proofs. |
| [AG check](../erdos142-review-2026-12-26/check.py) | 660,036 finite cases for (146) after cancellation of the price term. The range is $2\le N\le12$, $3\le k\le5$, all subsets and all nonempty prime lists. |
| [Joining checks](../erdos142-join-2026-12-26/Join.lean) | Five Lean lemmas cover the finite identity under rank hypotheses, supporting steps, the counterexample arithmetic and the cleared partition bound. [Enumeration](../erdos142-join-2026-12-26/verification.txt) covered 662,862 pairs. The scale argument is a written proof. |
| [Block checks](../erdos142-blocks-2026-12-26/Block.lean) | Six Lean lemmas cover integer telescoping and step charging. [Numerical probes](../erdos142-blocks-2026-12-26/tests.log) test the model. The asymptotic comparison and minimizer arguments are written proofs. |
| [Window checks](../erdos142-windows-2026-12-26/Windows.lean) | Nine Lean lemmas verify parts of the finite argument. [Tests](../erdos142-windows-2026-12-26/tests.log) covered 197,440 cases. The full theorem and asymptotics are written proofs. |
| [Squared deviations](../erdos142-energy-2026-12-26/Energy.lean) | Seven Lean lemmas check arithmetic components. [Window tests](../erdos142-energy-2026-12-26/tests.log) and [plateau checks](../erdos142-energy-2026-12-26/exact.log) supplement the written proof. |
| [All-price checks](../erdos142-prices-2026-12-26/Price.lean) | Six Lean lemmas verify arithmetic steps. [Exact tests](../erdos142-prices-2026-12-26/tests.log) cover 18,948 endpoint comparisons. The full argument and stress tests are written proofs. |
| [Threshold checks](../erdos142-threshold-2026-12-26/Threshold.lean) | Seven Lean arithmetic lemmas and [19,083 exact comparisons](../erdos142-threshold-2026-12-26/verify.log) supplement the written argument. |
| [Prime weight checks](../erdos142-weight-2026-12-26/verify.log) | 29,754 partition comparisons, 136 strict qualifications and 77,124 numerical step comparisons. |
| [Shared occupancy checks](ERDOS_142.md#checks-for-ao-through-az-on-26-december-2026) | Lean checks the site inequality and selected finite price arguments. The [23-site enumeration](../erdos142-occupancy-2026-12-26/v23.log) covers every subset. [Joint residue tests](../erdos142-occupancy-2026-12-26/joint.log) check the input to (238). |
| Remaining work | Prove A1 or find another route to relative error. A result for triples would answer only that case. No external review of the local deductions is claimed. |
