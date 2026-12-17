# Private checkpoint — exterior insertions for triples

Write [n]={0,...,n-1}, n=Qm. Let U be the union of s disjoint increasing three-term progressions (labels), with precisely those progressions on U. Write r(n) for the maximum size avoiding nonconstant three-term progressions. Deleting one site per label gives 2s <= r(n) <= Qr(m), the upper bound by partition into intervals. We seek a fixed fractional improvement uniformly in m for a single Q.

## Single insertion

For y outside U in [n], link sites x,z of U if x,z,y in some order form a progression. Use all links, even within labels. One deletion per label permits y exactly when the deleted sites meet all links, by induction of the matching (there are no other old triples). A perfect pairing of two labels by three disjoint links makes this impossible.

Translate y to zero. On the t incident labels write the sites as formal X_i+jD_i for j=-1,0,1. Impose the homogeneous linear equations corresponding to the actual links, either p+p'=0 or 2p-p'=0 in the applicable order. Call the system flexible if its rational solution space projects onto all t step coordinates. Equivalently the center columns already span the column space, since the center equations must be solvable for every step vector.

**Claim.** In a flexible system a perfect pairing is the only obstruction to one insertion.

Take a smallest subset of labels whose internal collection of links cannot be hit, supposing there is no perfect pairing. Flexibility passes to this subsystem by extending arbitrary step values and restricting a solution. Each label has at least two active sites (sites in remaining links), since otherwise one could cover the other labels first and delete the sole active site if present.

Regard the site coordinates as linear forms on the restricted solution space. None vanishes identically since the actual sites are nonzero. Group active sites whose forms are proportional. Each link lies in one class. The D_i are independent forms by flexibility. For h labels X_i is proportional to D_i, so all their sites lie in their own respective directions, distinct among these h labels. Call the other u labels ordinary. The three forms of an ordinary label are pairwise nonproportional.

Let a ordinary labels have all three sites active. Let q of the 2u+a active ordinary sites lie in the h distinguished classes. The c remaining classes have at least two sites each, so put e=2u+a-q-2c >= 0. Choose one representative form per class. Their span contains all h+u steps by taking differences of two active sites on each label. Each fully active ordinary label gives a relation on three distinct representatives with nonzero coefficients via the progression equation. Let b be the row rank of these a relations in the formal space of h+c columns. Among the c classes, at least (3a-q-e)/2 columns occur in the relations, by counting sites and allowing all e excess sites. A row basis chosen from the relations covers every occurring column and has only 3b entries in its supports. Therefore
     
    h+u <= h+c-b <= h+u-(q+e)/3.

Hence q=e=0 and b=a/2. The distinguished classes are isolated from the ordinary ones. Each distinguished label admits a single deletion hitting its internal links, because the neighbors of a nonzero x among -x,2x,x/2 have no links between them, ruling out a triangle.

Each ordinary class is now a pair, necessarily linked since both sites are active. Exactly 3a/2 columns occur in the relations by the lower bound and 3b upper bound. Thus each such pair consists of two fully active sites from distinct fully active labels. The basis rows have disjoint supports of size three. Any remaining row has size three and hence is a multiple of one basis row. If a>0 there is such a row, giving a perfect pairing, contrary to assumption. With a=0 the remaining ordinary labels form a degree-two multigraph on labels with one edge per link, without loops. Orient each cycle cyclically, including double edges, and delete the site at the tail of each edge. This covers everything, a contradiction.

**Arithmetic consequence.** Failed insertion without a perfect pairing forces a nonzero integer relation on actual steps with coefficients of absolute value at most 6^(t+1). Indeed choose l independent center columns spanning the center columns, one step column extending them and l+1 rows witnessing independence. On these rows the determinant with arbitrary last column annihilates every center column. Applying it to the system gives the relation, nonzero on the chosen step column. Each row has sum of absolute entries at most six even after combining terms on the same label, giving the bound by determinant expansion. A relation alone does not certify failure. Repeated steps may already satisfy small relations.

Two explicit obstructions, with y=0 before translation into the interval, are
     
* (-8,1,10), (2,5,8). The links (-8,8), (1,2), (5,10) pair the labels perfectly despite flexibility.
* (-1,1,3), (4,6,8). The internal links (-1,1), (4,8) force the cross link (3,6) to survive. These steps coincide and flexibility fails.

## Simultaneous gain

Choose any exterior pool Y. Join a pair in Y if it completes a progression with any site in U. Also join one selected pair of each progression inside Y. Use a simple graph with degrees d_y. Independently delete one uniformly random site per label. Let p_y be the exact probability of hitting every link of y. Independently assign iid continuous priorities to Y and use successful sites with priority smaller than all their neighbors. They are independent in the graph and yield a free union with retained old sites by considering the number of exterior sites in each possible triple. Consequently

    r(n) >= 2s + ceil(G),    G = sum over Y of p_y/(1+d_y).

For any insertable y with at most L links, fixing one witness deletion per link from a successful assignment suffices, so p_y >= 3^(-L). For |Y| >= c s of such sites and mean degree <= D, convexity gives G >= c s / (3^L (1+D)). Thus 2s/(Qr(m)) <= 2/(2+c/(3^L (1+D))) for s>0. For example c=1,L=3,D=2 gives 162/163. These are conditional estimates for any Q including 60.

For a deterministic deletion the same argument takes p_y equal to its success indicator and only needs edges involving retained old sites or triples in Y. In particular try extending each label x,x+b,x+2b to x+3b in range, deduplicating sites. Such extensions cannot already belong to U, as they would give overlapping triples. Delete all last sites, discard extensions with surviving links and apply the graph test. Reflection gives the other end. No decomposition of U is needed.

## Check on the family avoiding short patterns in rank17

Use the notation of ../rank17/proof.md. Extend the middle words to j=3. All words are below 3W+4H < 4W, hence the extensions fit in the block of size 16VM with M=3W. The low coordinate discrepancy in a progression is below 2t<V. The middle discrepancy is below 8W<16M. Thus the two outside coordinates are separately constant by shell freeness. The middle band discrepancy from the x terms is below 8H<W, so indices form a progression or are constant. Digit arithmetic is exact since 8(a-1)<B. The middle digit vector is a positive weighted average of the outer vectors with weights proportional to their indices plus one. Their equal norms force identical vectors. Thus the only triples are at indices 012 and 123 within one extended label. Deleting index 2 and inserting 3 on every label gives 3s free sites. This recovers a fixed gain for this example by the direct extension test, weaker than the existing vanishing ratio for that family.

## Isolated lengths and missing implication

Under the prior joint17 isolated-cutoff hypotheses as specialized in rank17, take k=3, f=2/3 and a good prime with p/T in a compact subinterval of (0,f/60). Use the trimmed residue rows padded to 60m, m=ceil(N/(60p)). The inputs here are S=sum s_i ~ B0/3 and 60p r(m) ~ f B0. For any choices of the tests above in each row,

    sum G_i <= 60p r(m)-2S = o(S).

In particular a positive fraction of S cannot lie in rows satisfying the displayed fixed c,L,D test. More generally for each fixed L, on any pools consisting of insertable sites with at most L links, if the total pool size is at least cS, the combined mean graph degree must diverge by convexity. This holds also for the subset certified by flexibility without perfect pairings. These deductions assume the stated row asymptotics. They do not establish them for arbitrary lengths.

Missing is a lower bound of order s for compatible gain in every candidate near-tight matching, or another uniform source of rank loss. The argument allows sites with many links, dependent systems, perfect pairings and dense conflicts. It neither proves the unrestricted fixed-Q inequality nor rules out all isolated lengths. No higher-k conclusion follows.

## Arithmetic classification of the flexible obstruction

Orient the two labels arbitrarily as (a,b,c) and (d,e,f), still relative to y. Suppose a perfect pairing is flexible (it suffices that just its three equations are flexible on these two labels). Express each second-label site as a factor in {-1,2,1/2} times its paired first-label site. After substitution the two progression equations on a,b,c must be proportional. Otherwise the joint space has dimension at most one, insufficient for two independent steps. If middle pairs with middle, all factors are equal, again making steps dependent. Thus reverse labels as needed so a maps to d, b to f, c to e. Proportionality forces the three factors to be lambda,-2 lambda,-lambda/2 respectively. Only lambda=-1 works. Hence d=-a, f=2b, e=c/2.

In original coordinates write A=c-b and B=f-e for signed steps. Solving y=2e-c=2b-f gives the common point

    w=b+A/3=e+B/3,    y=w-2(A+B)/3.

Conversely a shared trisection point of this form gives precisely these three links at the displayed y whenever it is an exterior integer in range. In fact the labels are w+(-4,-1,2)A/3 and w+(-4,-1,2)B/3. Substitution proves all three links, and taking arbitrary signed steps with w=y+2(A+B)/3 proves flexibility of those equations alone. Other links can destroy flexibility. Each label has two such trisection points. If each point occurs on at most H labels, at most s(H-1) distinct exterior sites can have a flexible perfect pairing, by summing binomial(multiplicity,2) over the points. Also, within one common-point group, a signed step occurs at most once because the label is then determined.

Consequently in a pool of at least (H-1+c)s flexible sites with at most L links each, at least cs are insertable. The graph bound applies on those survivors. For unbounded H a more precise subtraction uses the number of distinct in-range exterior values w-2(A+B)/3 over common-point pairs.

## Why linear bounds on the number of blocked sites need hypotheses

For h>=2 use parameters t_i=100*100^h+100^i, 0<=i<h, and w=500*100^h. Take h labels w+(-4,-1,2)t_i in [800*100^h]. All h choose two distinct sites y=w-2(t_i+t_j), i<j, are exterior and have exactly the three pairing links and no others.

To check, divide expressions into bands by writing each coordinate as w + (100*100^h)k + residual. Band indices are -4,-1,2 with y in -4. Each residual has magnitude <=4*100^(h-1), so progression equations hold separately in bands and residuals. In residual equations coefficients of individual powers after collecting terms have magnitude at most 16. Using base 100, the least nonzero coefficient cannot vanish modulo the base. Within an old band a progression must be constant. Across old bands the equation is -4*100^i+2*100^j+2*100^k=0, forcing equal indices. The y sites are distinct and exterior by coefficient uniqueness. Within the low band y can only be the midpoint of the two corresponding low sites (an endpoint y gives odd multiplicity after division by two at its two indices). Across bands the indices of the middle and high sites must be i,j in either order. Thus each y has just those three links, forming a flexible perfect pairing. This realizes quadratically many failed insertions even with just three links per site. The construction is sparse and gives no near-rank counterexample.

## Paying for one additional deletion across many blocked sites

Here is a coordinated exchange that does not require flexible systems or a pattern for the old labels. Delete all label middles, leaving the endpoint set E. For each old endpoint v define Y_v to consist of exterior sites having just one surviving link on E, with v one of its ends. The same site can be in two pools. For any set C of endpoints delete C too. On the union of the Y_v for v in C, take a subset Z that is free and has no pair completing a progression with E minus C. Every single new site has had its link hit, so

    r(n) >= 2s + |Z| - |C|.

The exact same statement works when Z consists of arbitrary exterior sites whose surviving links are all hit by C. In particular, for a pool whose sites each have a unique surviving link, minimize the cost by taking a vertex cover of the graph of those links. The gain estimate from random priorities also works after subtracting this cost. In a flexible perfect pairing with only three links, precisely the endpoint-endpoint link survives removal of middles. Thus this method directly attacks the obstruction to the first test.

A more local uniform criterion follows. Form a list of g disjoint pairs of exterior sites, each pair in some shared Y_v and not completing any progression with E. Disjoint means no exterior site reused. The charged v may repeat. On the g pairs put an edge whenever sites from two different pairs complete a progression with E, and for each progression wholly among exterior sites put an edge between any two distinct pairs it meets. Such pairs exist since each has size two. For an independent set of j pairs delete their at most j charged endpoints. All 2j exterior sites work together by the preceding test. Thus if g>0 and the mean degree is D, then

    r(n) >= 2s + ceil(g/(1+D)).

In particular g>=c s and D bounded give 2s/(Qr(m)) <= 2/(2+c/(1+D)). This criterion can be used in the isolated-length summation above with G_i=g_i/(1+D_i), or zero for empty lists. Thus for lists totaling at least cS the combined mean degree must diverge in that regime. This does not bound D for arbitrary such lists.

For the exponential example take C to be all h low endpoints and Z all binomial(h,2) blocked sites. Only high endpoints remain. There is no mixed progression by band indices. Within Z, the residual vectors divided by -2 are indicators of two-element subsets in base 100. A progression would hold digitwise and hence be constant. High endpoints are free. This yields h+binomial(h,2) free sites, a strict gain for h>=4. Even charging just one low endpoint allows the whole star of h-1 sites if no interfering low endpoints remain in mixed triples. In this example the latter condition holds: two star sites indexed by {i,j} and {i,k} cannot complete a progression with a remaining low endpoint indexed by l. After division by -2 the three vectors are e_i+e_j, e_i+e_k and 2e_l. The unit vector coordinates j,k have odd total multiplicity, impossible in a progression modulo two if both are endpoints of the progression. If one star site is the midpoint, the other star site and 2e_l are unequal modulo two. Thus the gain from a single charged endpoint is at least h-2.

The uncontrolled cases include multiple surviving links per candidate and dense conflicts between proposed insertions. This exchange need not gain on every finite matching, for instance two labels (0,1,2),(5,6,7) already attain 2s=r(8) after one deletion each. A finite failure at length eight does not settle the fixed-Q question.
