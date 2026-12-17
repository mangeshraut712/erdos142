# Dense conflicts via implication paths

Private working proof, triples only. Based on 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. No assumption on step displacements, repetitions or conflict degrees.

## Setup and a deletion bound

In [n]={0,...,n-1} suppose U consists of s>0 disjoint triples (labels) and no other increasing three-term arithmetic progressions. Let Y be any exterior triple-free set. Write r(n) for free rank. For every old site x use a variable d_x meaning delete x. Put in the clauses

* not both d_x and d_z for two sites on one label,
* d_x or d_z for a mixed triple with old sites x,z and one new site,
* d_x for a mixed triple with old site x and two new sites.

Keep the actual target sites attached to each mixed clause. The first clauses allow at most one free deletion per label. Unused choices can be filled arbitrarily, since the mixed clauses are monotone. As in the two-row formulation in abundance17, paying for an old variable means deleting that site and removing all clauses mentioning it. One still has up to one free deletion among the remaining sites of that label. If all sites were paid for this accounting overcharges, which is safe. Paying for a target means omitting that target and removing every clause it supplied. Thus a satisfiable remainder after a total payment p gives

    r(n) >= 2s + |Y| - p.                                         (1)

For clause a or b draw implications from not-a to b and not-b to a, duplicating the literal for a unit clause. Use a separate arc witness when several clauses give an arc. Every path from a to b reverses under negation to one from not-b to not-a. A contradiction consists of two paths from a literal to its negation and back. Such a pair prevents any assignment, since either truth value propagates to its opposite.

Fix an integer L>=1. A short contradiction uses at most 2L arcs on each path. Its support consists of the old variables visited and every target witnessing its arcs. One may enlarge the old part to whole labels when counting disjointness as specified below.

**Ball bound.** If there is no short contradiction, a payment of at most

    3s ((3s)^(1/L) - 1)

old sites suffices. In fact replace 3s by the remaining variable count v>0 throughout, or use zero for the empty problem.

To see this, choose any remaining variable and a literal a of it with no path to its negation of length at most 2L. Such a direction exists by hypothesis. The out-ball B_L of literals reachable from a within L arcs contains no complementary pair, since otherwise the two paths concatenate after negating and reversing one to reach not-a. Hence |B_L|<=v. For some 0<=i<L,

    |B_(i+1)| <= v^(1/L) |B_i|,

by multiplication from |B_0|=1. Pay for the variables in the outer layer B_(i+1) minus B_i, and set the literals in B_i true. No variable is both paid and assigned. Every clause falsified on one literal by this assignment either has its other literal true by an outgoing arc or is removed by payment. This includes unit clauses. Drop the assigned variables and all satisfied clauses. No arcs are introduced and no short contradiction appears. Iterate with the original v as upper bound, charging the layer cost against the number assigned at that step. At most v variables are assigned. This proves the bound without needing an external satisfiability algorithm.

## A uniform sufficient condition and a necessary packing

For n=Qm let Delta=Qr(m)-2s>=0, using subdivision into m-blocks. Suppose a set of p old variables and targets meets every short support. Pay for it. Apply the ball bound to what remains, using the original s. Thus

    Delta >= |Y| - p - 3s ((3s)^(1/L)-1).                        (2)

Touching an old variable of a path removes at least one required clause, and touching a target removes its chosen witnessing clause. Conversely any surviving short contradiction was an original one with surviving witnesses. This is why the support includes targets even for unit clauses.

For instance choose L=ceil(log(3s)/log(25/24)), so the last term is at most s/8. If |Y|>=s/2 and p<=s/4, (2) gives Delta>=s/8 and

    2s/(60 r(m)) <= 16/17    for Q=60.

This holds for all m in the indicated class, including dense graphs. The hypothesis is not proved for all matchings.

Take any maximal family of short contradictions with pairwise disjoint supports, even requiring the old labels, rather than only variables, disjoint. Pay for all old sites of those labels and all witnessing targets. Each contradiction involves at most 4L labels, since it is a closed walk of length at most 4L, and at most 8L targets. Thus if the family has size b then p<=20Lb suffices. In particular

    20Lb >= |Y| - Delta - 3s ((3s)^(1/L)-1).                      (3)

This forces many separate obstructions even when high degrees are concentrated. For example, at Delta=o(s) every exterior free pool of size at least s/2 must have b >= (3/8-o(1))s/(20L) with the displayed choice of L. Requiring just disjoint variables and targets improves 20 to 12. A dense set of conflicts supported through a few sites or targets cannot alone explain near saturation.

There is an even more local implication. A whole label with no site whose two literals are mutually reachable within 2L need not itself be paid for in hitting short contradictions if all possible starting variables with both paths are paid for instead. Consequently at least |Y|-Delta-3s((3s)^(1/L)-1) distinct old variables must individually have both short paths. This counts starting sites, not disjoint witnesses.

## Availability of pools and isolated lengths

For l=ceil(sqrt(sn)) and u=1+floor((n-l)/(2l-1)), translate any two sites per label together by t uniform in [l]. Clip to [n] and remove U. The surviving pool Y is free. Boundary loss is at most r(l), and the expected overlap is at most 6s^2/l by counting ordered pairs. Free low digits of length l and high digits of length u in base 2l-1 give r(l)r(u)<=r(n), since a low second difference divisible by the base has to vanish and the maximum point fits. Thus a shift exists with

    |Y| >= 2s - (2s+Delta)/r(u) - 6s^2/l.

For Delta=o(s), s=o(n), this is 2s-o(s), as u tends to infinity and powers of three give unbounded free rank. The sparsity condition follows for growing n from the usual qualitative Roth theorem applied to two sites per label, or can be retained explicitly. At this shift (3) forces at least (15/8-o(1))s/(20L) disjoint obstructions and at least (15/8-o(1))s distinct starting variables.

Under the joint17 isolated-cutoff inputs used in jointgain17, take k=3 and good primes p/T in a compact subinterval of (0,(2/3)/60). For padded trimmed rows n=60m, m=ceil(N/(60p)), use S=sum s_i ~ B0/3 and 60p r(m) ~ (2/3) B0, with B0 the optimizer size. Hence sum Delta_i=o(S). Use the above pools separately and L=ceil(log(3n)/log(25/24)) in every nonempty row. Since s_i/n<=r(n)/(2n)=o(1) uniformly, the total pool size is at least 2S-o(S) by the same bound (empty rows contribute zero). Thus there must be at least (15/8-o(1))S distinct starting variables and at least (15/8-o(1))S/(20L) disjoint contradictions across these rows. Neither bound asserts a contradiction with the cutoff. The earlier prime and rank hypotheses are conditional.

## Counterexample to a constant-radius repair principle

Here is a family of actual integer matchings, all steps equal, on which the logarithmic order of path lengths is needed for a general sublinear repair bound. It concerns cost of inserting a prescribed free pool, not near-extremal rank.

Start with a consistently directed cycle on s vertices numbered 0,...,s-1. Take g=floor(log(s)/log(4)) and assume s>=64. Greedily add a chord between any two vertices not yet on a chord whose current undirected distance is at least g-1, until no such pair remains. Orient chords arbitrarily. The graph stays simple of girth at least g because each added cycle uses a preexisting path of length at least g-1. If any vertices remain unmatched by chords, all of them are within distance g-2 of any one of them. At maximum degree three this ball has size at most 1+3(2^(g-2)-1)=O(sqrt(s)), by exposing at most two forward neighbors after the first step. Hence the final graph has e=3s/2-O(sqrt(s)) edges. No randomness is needed.

### Integer realization

Let w_i=16^i. Use sites 20w_i+j, j=-1,0,1 for vertex i. For a directed cycle edge i to h use port +1 at i and -1 at h. For a chord use port 0 at each end. Write x,z for the two sites in tail and head order and install target 2x-z. Shift every site and target by 40 times 16^s to put them in [100 times 16^s]. Each port is used at most once. The same construction works with fewer edges and with a common positive integral scaling.

To verify all progressions, each number before translation has high vector 2e_i-e_h in the unit vector basis, evaluated at the w_i and multiplied by 20, and residual of magnitude at most three. Old sites have h=i. A second difference of residuals has magnitude at most 12, hence must be zero separately. High vector equality holds coordinatewise because each second difference coefficient has magnitude at most 12, below 16 (reduce at the first nonzero digit). Pairwise equalities are treated the same way. The vectors identify the ordered pairs uniquely, so all positions are distinct.

Suppose the outer vectors are indexed by (i,j),(a,b) and the middle by (k,l). Reduction modulo two forces j=b. The remaining equation is

    e_i + e_a + e_l = 2e_k + e_j.

If i=a=k then l=j and all vectors coincide. Otherwise one of i,a is k, the other is j, and l=k. Thus a nonconstant vector triple consists of one target, one old site from its head and a middle old site from its tail. For a cycle target the residual equation 2u-v=3 has the unique solution (1,-1) in {-1,0,1} squared. For a chord target 2u-v=0 has only (0,0). Constant vector triples are just the original labels. This proves that Y is free, U is induced and the only mixed triples are exactly the designated links. In particular there are no pins.

### Repair cost and scope

Any subset of fewer than g targets gives a forest of edges. Root each tree and charge each edge to the deletion at its child port. This is satisfiable without payment. More generally every graph component with at most one cycle works, orienting its cycle consistently and its trees away from that cycle. For the full graph, a free deletion per label hits at most s links. Each omitted target or paid site can cover at most one further link. Thus the payment must be at least e-s. Equality follows by orienting the original cycle consistently, covering it at one site per label, and omitting all chords. With the whole pool compulsory one can instead delete one additional endpoint per chord. Even in this latter exchange the old labels keep at least one site.

Every contradiction with two paths of length at most 2L uses at most 4L targets since each mixed clause uses just one target. Hence 4L<g gives no such contradiction, even though payment is (1/2-o(1))s. A uniform argument using only absence of bounded-length contradictions to guarantee o(s) cost therefore fails, and the same is true for length o(log s). Conversely this family gives a gain of s, so it does not refute the desired gap. Its rank is far from tight, for instance the host contains a free set of all binary words of length s read in base three. A large payment compared with s need not mean a small gain compared with |Y|.

## Remaining obstacle

For a fixed Q one needs a positive gain proportional to s at every near-tight matching. The ball argument works when a pool has relatively cheap short-path coverage. Near equality forces the opposite cost bound by (2). No independent upper bound on that cost for an appropriate pool has been derived, even with the freedom to change the translations. The construction above only refutes the unrestricted short-radius repair shortcut. No all-length gap or exclusion of isolated exceptions has been proved.

## Dense success at full linear defect

The following combines the two different examples of jointgain17 to test whether either of those hypotheses is needed. For even t>=6 set M=2^t. Use t base-ten digits and put B={0,2}^t. Choose M words C in {0,1,2}^t with exactly t/2 ones including the first digit. There are binomial(t-1,t/2-1) times 2^(t/2) possibilities, enough at six and growing by a factor greater than four per two digits thereafter. Both sets are free, by digitwise equality on B and by equal squared distance from the all-ones vector on C. Encode in [25 times 10^t]. In every block 25c for c in C put old labels with offsets (0,1,2),(5,6,7) and targets 8,12. In each block 25b for b in B put just targets 2,6.

Low second differences are below 25 in magnitude. High progressions therefore hold digitwise. With both high types present the first digit forces the two ends in B and the middle in C. Indeed unlike ends have odd sum, and two C ends would require digit one in B. There are exactly 2^(t/2-1) unordered B pairs averaging to each c, by the choices on its ones. The two endpoint offsets average to 2,4 or 6, and 4 is absent in C blocks. Thus precisely two extra progressions per such pair occur, pinning sites 2 and 6. With constant high coordinate the only mixed triples are (0,6,12),(2,5,8),(2,7,12),(6,7,8) inside C blocks, by inspection. Hence the old matching is induced, the new set is free and there are M^(3/2)+4M mixed triples. All are hit by deleting sites 2 and 6 on each C block, exactly one per label. No payment is needed. The gain is 4M for s=2M, so 2s/r(n)<=1/2 on these hosts. The implication graph admits an assignment and no contradiction at any length.

Even before adding pins, the four mixed triples force all old step displacements to vanish with targets held fixed. The equations give v(0)=2v(6), v(2)=2v(5)=2v(7), v(6)=2v(7), and the progression identities give v(5)=v(6)=v(7)=0 then all other v zero. Thus the jointgain17 projection has codimension s. In this combined example the crude bound |Y|-2s is zero despite full actual gain. All steps can again be multiplied by an arbitrary common integer. This verifies scope beyond the linear bound but gives no evidence of near saturation.
