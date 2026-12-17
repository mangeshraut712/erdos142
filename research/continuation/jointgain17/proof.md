# Simultaneous insertions with dense mixed progressions

Private working proof. Triples only. Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d.

## Joint linear test

Let U in [n]={0,...,n-1} consist of s disjoint triples (labels) with no other nonconstant arithmetic progression of length three. Let Y be any disjoint triple-free set in [n]. Keep the actual positions for testing progressions. Give each old site on label i a formal displacement X_i+jD_i in left-to-right order j=-1,0,1. Give Y zero displacements. For every mixed progression impose the homogeneous equation that the displacements have zero second difference. These are rational equations. For one new site the two old sites form a link, for two new sites the old site is pinned to displacement zero. Let d be the codimension of the projection of the solution space to the s step displacements D_i. It is the rank of the full matrix minus the rank of its X columns by elimination. Equal numerical steps do not impose any extra equations.

A pair of labels is blocked if some *single* y in Y gives three disjoint links between them. When d=0 the minimum number of deletions from U needed to insert all Y is exactly

    s + number of blocked pairs.

In particular these pairs are label-disjoint. This generalizes the single-target argument of exchange17. The number of mixed progressions and the degrees on Y do not enter.

### Proof

When d=0 the D_i are independent linear forms on the solution space. Removing any labels and their incident constraints preserves surjectivity onto the remaining steps, by extending step values and restricting solutions. Repeatedly remove a label with at most one site active in the remaining constraints (pinned or linked). A blocked pair survives this process. In reverse order delete the unique active site or an arbitrary site if none. This hits all constraints lost in peeling, so it suffices to solve the remaining system. Use forms on its own solution space.

A special label has X_i proportional to D_i, allowing zero. Its nonzero sites have direction D_i, distinct between special labels. At most one site is zero as a form. All other labels are ordinary, with three nonzero pairwise nonproportional forms. A link imposes proportionality by a factor in {-1,2,1/2}, so zero sites link only to zero sites. Pins are zero. Each active nonzero ordinary site therefore shares its direction with another site.

Write h for the number of special labels, u for ordinary labels, a for ordinary labels with all three sites active. Among 2u+a active ordinary sites let q have special directions, and let the other c directions have 2c+e sites with e>=0. Representatives of the h+c directions span all h+u steps, using differences of two active sites for each ordinary label. The a fully active ordinary labels yield formal three-column relations between representatives by the progression identity. Let b be their row rank. At least (3a-q-e)/2 nonspecial columns occur, by counting fully active sites with at most e excess over two per column. A basis selected from the rows covers all occurring columns with at most 3b entries. Hence

    h+u <= h+c-b <= h+u-(q+e)/3.

Thus q=e=0 and b=a/2. Among ordinary sites each active direction is paired, with an actual link because neither site can be pinned. Exactly 3a/2 columns occur in the fully active relations, so both sites of every such column are fully active. Basis rows have disjoint supports of size three. Every other three-entry row is supported on one basis support, since any combination using two or more has at least six entries. Each support therefore corresponds to exactly two labels, linked in a perfect pairing. The other ordinary labels form cycles (parallel double edges allowed), each with two active sites. Orient cycles cyclically and delete the site on the outgoing link of each label. Repeated constraints on a site pair cost just one hit.

On a special label with a zero site, delete that site. There is no link between the remaining two sites. Their displacement ratio would be the ratio of their actual offsets from the deleted site, since the displacements on that label are proportional to these offsets. A link with y would impose this same ratio on offsets from y, forcing y equal to the deleted site since the two sites are distinct. On a special label without zero sites the link graph has no triangle, since the three possible neighbors of a nonzero scalar x, namely -x,2x,x/2, have no permitted ratios between them. One deletion thus suffices. No nonzero special direction links to another label.

Finally, take any perfect pairing on the ordinary labels and choose a target witnessing each of its three links. On displacements the second triple is a permuted rescaling of the first with factors in {-1,2,1/2}. Its progression equation after substitution must be proportional to the first progression equation, since the first label spans two dimensions. Pairing middles together would make all factors equal and the two steps dependent. Orient the actual labels (a,b,c) and (d,e,f) so a pairs to d, b to f and c to e. Comparing coefficients in d+f-2e gives factors lambda,-2 lambda,-lambda/2, forcing lambda=-1. In actual positions

    d=2y1-a,   f=2b-y2,   2e=c+y3.

Thus 2y1=y2+y3, forcing all three targets equal by freedom of Y. These are exactly the blocked pairs. They require at least three deletions each, and three suffice by choosing one endpoint of each link, split two and one between labels. All other labels require at least one deletion. This proves the formula including the empty core.

## Deficient systems

Select s-d labels whose step forms are independent by taking a coordinate basis of the projected dual. Discard all sites of the other d labels. The retained system is surjective on the selected steps by restriction. Let P be the blocked pairs on retained labels, and F a set containing one witnessing target for each such pair. For a given pair the three links between paired sites have unique targets once the ratios are fixed. Moreover there is only one pairing of these labels since each active ordinary direction occurs twice and the two labels survive peeling. Thus removing F kills every blocked pair, and preserves surjectivity. Writing r for free rank gives

    r(n) >= 2s + max(0, |Y| - 2d - |F|).                         (1)

A rank calculation alone can overcharge. One may first delete any subset of labels, rerun the test and pay two per discarded label. Similarly one may optimize over subpools before computing the matrix.

For n=Qm let Delta=Qr(m)-2s>=0 by subdivision. Every Y and every basis choice satisfy |Y|<=2d+|F|+Delta. In particular a pool with |Y|-2d-|F|>=c s for fixed c>0 gives 2s/(Qr(m))<=2/(2+c), uniformly in m for any Q including 60. This is a sufficient criterion. For any hypothetical sequence with 2s/(Qr(m))->1, every free exterior pool without single-target perfect pairings has d>=|Y|/2-o(s), uniformly. For a pool of size 2s-o(s) even allowing perfect pairings, |F|<=(s-d)/2 gives d>=s-o(s). Such a large exterior pool exists asymptotically if a near-full free set can be placed off U. The next argument produces one under near saturation and sparsity.

## A necessary rank condition including boundary effects

For s>0 put l=ceil(sqrt(sn)), u=1+floor((n-l)/(2l-1)). Take any free A of size 2s in [n], for example two sites per label. For shifts t=0,...,l-1 put Y_t=((A+t) intersect [n]) minus U. Loss at the right end is at most r(l). The sum of overlaps with U is at most 6s^2 by counting ordered pairs. Also r(l)r(u)<=r(n) by taking a free set of low digits below l and free high digits below u in base 2l-1. Second differences force exact equality in the low digits since their magnitude is at most 2l-2, then both coordinates are constant. The maximum index fits by the definition of u. From (1), or just the exact formula on any flexible restriction of j labels, we have

    (3/2) j <= 2s+Delta-|Y_t|.

Here j may be the largest number of labels whose *own* mixed equations with Y_t are flexible, even allowing removal of arbitrary other labels before writing the matrix. Thus for uniform t,

    E max j <= (2/3)(Delta + (2s+Delta)/r(u) + 6s^2/l).           (2)

This works for fixed Q too. Along any sequence with Delta=o(s), s=o(n), the right side is o(s), since u tends to infinity and powers of three give unbounded free rank. Sparsity follows for triples from the usual qualitative Roth theorem applied to two retained sites per label, or can be assumed separately. Thus at almost every such shift no positive fraction of the labels even *in isolation* can retain step independence. In particular every subsystem of j labels has projected step dimension o(s) uniformly, since a basis of those coordinates gives a flexible restriction. The maximum in (2) is taken after seeing the shift. The test does not say that every individual step is pinned.

In the joint17 isolated-cutoff setting use its trimmed residue rows and the choice p/T in a fixed compact subinterval of (0,f/60), f=2/3, as in exchange17. Pad each row to n=60m with m=ceil(N/(60p)). With B0 the optimizer size, the assumed conclusions are S=sum s_i ~ B0/3 and 60p r(m) ~ f B0. Hence sum Delta_i=o(S). Formula (1) summed over rows forbids total positive gain of order S, with arbitrary row-dependent pools. In (2) all nonempty rows have s_i/n <= r(n)/(2n)=o(1) uniformly, so min u_i grows and sum s_i^2/l_i=o(S). Empty rows contribute zero. Thus even the expected sum of the largest flexible subsystem sizes is o(S). An order-S lower bound here would contradict the isolated-cutoff assumptions. No such lower bound is known from this argument.

## A dense family where the exchange works, and a change that blocks it

Use even t>=6. Words have t base-10 digits in {0,1,2}. Put W=10^t, B={0,2}^t in this encoding, and take s=2^t centers C having exactly t/2 digits equal to one, including the first (least significant) digit. There are enough choices since binomial(t-1,t/2-1) times 2^(t/2) is at least 2^t (at t=6 it is 80 and the binomial factor grows by more than two every increment of two). Put D=10W and use labels c,c+D,c+2D for c in C in [3D]. Band indices and digit vectors separately satisfy every progression equation by the size of D and the radix. C is free because its vectors have fixed squared distance from the all-ones vector. B is free digitwise. Thus the old matching is induced.

First take Y=D+B. Two old sites cannot complete a triple with one new site. A new endpoint is impossible by parity in the first digit, and a new midpoint would have first digit one. For each center there are exactly 2^(t/2-1) unordered pairs of B averaging to it, by choosing opposite digits at its ones. These give all mixed triples, each pinning the old middle. Hence even with s^(3/2)/2 mixed triples the step projection is full. Deleting the middles gives 3s free sites and ratio 2s/(Qr(m))<=2/3 whenever n=Qm contains the example.

Now take Y=B union (2D+B), still free. The same first-digit argument precludes links. Both outer sites of every label are pinned by pairs in their bands and every middle by opposite-band pairs. Thus retaining all Y requires removal of all old sites, giving no gain and d=s. This defeats any claim of step freedom for every large free pool even on a repeated-step matching, despite the absence of links. Taking just the bottom band works. Neither example approaches rank saturation. Multiplying all positions and the host length by a common positive integer allows arbitrary step divisibility.

## Defect can overcharge even without pins

Use labels (0,1,2),(5,6,7) and targets 8,12. The only mixed triples are (0,6,12),(2,5,8),(2,7,12),(6,7,8). There are no pins. The four independent equations force zero displacements on both labels: writing v for displacement, v(0)=2v(6), v(2)=2v(5)=2v(7), v(6)=2v(7). The second label forces v(5)=v(6)=v(7), hence all vanish. Yet deleting 2 and 6 inserts both targets without extra cost. Repeat at offsets 25a with a in any finite free set. Low second differences have magnitude <=24, so every progression stays in a single copy. This gives d=s with no loss of old capacity after one deletion per label, even for arbitrarily many equal steps. It disproves a converse to the rank test, not the desired gap.

## Separating rank loss due to dense links from pins

For the same shifts, let V_t be all old sites not pinned by two targets from Y_t. Join sites in V_t linked by a target and also join all pairs on each original label. Let v_t be its size and e_t its number of simple edges. For every choice of the starting A and every shift,

    v_t^2/(v_t+2e_t) <= 2s+Delta-|Y_t|,

taking zero for the empty graph. Indeed the sites earlier than all their neighbors in a random order give an independent set of expected size sum 1/(1+degree), at least the left side by Cauchy. They can all be adjoined to Y_t. This estimate is useful even if every step is dependent. Under the same near-equality and sparsity hypotheses, all but a vanishing proportion of shifts have right side o(s), by the overlap and endpoint bounds. If v_t is at least a fixed fraction of s there, e_t/s must diverge. In fact for every fixed degree threshold only o(s) unpinned sites can have degree below it. This follows by retaining their terms in the expected size sum. These conclusions are uniform in A in the sense of a common bound on the exceptional fraction, not a common set of shifts.

No upper bound on this dense graph has been obtained. Nor is there a proof that a large flexible subsystem must exist for any useful pool. The fixed-Q bound for unbounded m, exclusion of the isolated sequence and the full-sequence question remain unresolved. The isolated application is conditional on the earlier cutoff inputs only.
