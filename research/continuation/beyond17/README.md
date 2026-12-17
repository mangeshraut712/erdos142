# Private working note, beyond17

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. Internal derivation and finite checks only. No independent review, priority or formal verification claimed. Keep private. Run python3 test.py from this directory.

## A bound using longer strides

Use tile17 notation with h=k-1, n=Qm, s>0 induced labels, steps b_j and Delta=Qr(m)-hs. Write x=Delta/s. For each positive integer d set

* a_d=1 for d<=Q, and a_d=max(0,1-h(d-Q)/Q) otherwise.
* c_d=1 for divisors of Q, 1+1/floor(Q/d) for remaining d<Q, and d/Q for d>Q.

At least s(a_d-c_d x) labels have step divisible by d. Indeed for d<=Q place floor(Q/d) blocks of length dm and insert the leftover run of length (Q mod d)m in each possible slot in turn. Split blocks modulo d and the run into m-intervals. Each partition has at most Delta crossing labels since deleting a point per internal label leaves a free set in each row, of total size hs plus the number crossing. For nonzero remainder the possible runs are disjoint, so each nondivisible label starts outside the run in at least floor(Q/d) partitions and crosses there. With no remainder one partition suffices.

For d>Q split the entire interval modulo d. Every row has length at most m, including empty rows. Deleting one point per internal label gives ks minus the number of divisible labels at most d r(m). Rearranging gives the claim when a_d>0, and otherwise the claim is trivial. No interpolation is needed.

Sum over prime powers d=p^j with j>=1 and hd<kQ. Write A=sum a_d log p, B=sum c_d log p, and L=lcm(1,...,ceil(kQ/h)-1). Then

    A-Bx <= mean_j log gcd(b_j,L) <= log(m/h)+x log Q.

For the upper bound at most Delta labels cross standard m-blocks. Internal labels have hb_j<=m-1 and all have hb_j<=Qm-1. This works also if m<=h, when no internal label is possible. Thus

    hs/(Qr(m)) <= h / (h + max(0,(A-log(m/h))/(B+log Q))).

For h=2,Q=60 the exact comparison 50(A-log(5*10^30))>B+log 60 is checked by integer powers with common denominator 840 in test.py. Hence for all 1<=m<=10^31 the ratio is at most 100/101, including s=0 separately. For unbounded m the same conclusion holds whenever the mean log gcd is at most A-B/50. That extra assumption is unproved.

For fixed h as Q tends to infinity, A/Q tends to 1+1/(2h), by the prime number theorem (psi(y)~y), integrating the linear ramp from 1 to 0 on [1,1+1/h]. B<=2 psi(kQ/h). This improves the exponential range but still depends on Q.

## How far the divisibility information alone can go

There are actual induced matchings realizing the zero-slack marginal requirements (# divisible by d at least Q a_d for every d), with Q labels, and log m <= A+O_k(log Q). Zero slack here refers only to the requirements, not the actual rank deficit.

Initialize Q steps at lcm(1,...,Q). For each prime power Q<d=p^j<kQ/h multiply the Q-h(d-Q) smallest current steps by p, breaking ties arbitrarily. No prime occurs twice in this extra range since k/h<=3/2. Each d in that range, even composite, has at most one maximal prime power factor exceeding Q, and its other prime power factors divide the initial lcm. If that factor is e>Q, at least Q-h(e-Q)>=Q-h(d-Q) steps are divisible by d. All smaller d<=Q are automatic. Larger d with a_d=0 impose nothing. The geometric mean of the steps is exp(A) exactly. The ratio of largest to smallest stays at most 2Q by induction, since only a bottom segment is increased by a common factor at most 2Q. Thus max b <= 2Q exp(A).

Let W=2h max b+1. Start label i at W times the integer obtained by reading the binary digits of i in base three, for 0<=i<Q. These indices are below 2Q^2 (the sum of 3^j for j below the bit length is <3Q^2/2). They are triple-free by digitwise addition without carries. Offsets lie in [0,h max b], so their second differences have magnitude <W. Any consecutive triple in a progression projects to a constant index, hence all sites belong to the same label. Disjointness follows from spacing. Take m=2WQ^2, so all labels fit even in the first block and spans are o(m). This proves the assertion. Conversely the zero-slack marginal requirements alone force mean log b >= A by factoring. The examples do not saturate rank. In fact s=Q and r(m) grows without bound, so hs/(Qr(m)) tends to zero. They cannot refute the matching conjecture. At fixed Q one can also extend the ambient interval indefinitely, retaining all the same divisibilities.

## Conditional implication for one isolated cutoff

Use only the hypotheses and conclusions of joint17 (1)-(2) in the private companion directory. Denote the original optimizer size by b, f=h/k. Fix Q>=2 before the limit. Choose primes p with p/T tending to f/Q and e_p/b tending to 1/k by shrinking fixed relative windows slowly using (2) and the prime number theorem. For each d with hd<kQ the proportion of p-internal edges whose step divided by p is divisible by d is e_(pd)/e_p. Since e_(pd)>=b(1-v(pd)), its liminf is at least k(1-max(f,df/Q))=a_d. Thus the same lower bound A-o(1) applies to the mean log gcd of the quotient steps with L. Trimming o(b) edges as in joint17 changes this by o(1) for fixed Q. No rate permits taking Q comparable to log N. This is a necessary condition, not an exclusion. The construction above does not realize simultaneous prime restrictions in an optimizer.

## Next obligation

A proof using only the individual lower counts and the span ceiling cannot reach arbitrary m. Seek a rank-sensitive incompatibility between the simultaneous divisibilities and the large number of labels. A strict gap at one Q would contradict the joint17 cutoff via band17 and joint17, but other exceptional regimes would still need separate treatment.

## A separate obstruction at positive relative size

For any step b>=1 and n=(2h+1)bt with t a positive integer, there is an induced matching of step b with at least r(n)/(2(2h+1)) labels. This is a direct digit construction. Let A be a maximum free subset of [bt]. Write each point as bx+y with 0<=y<b. Keep the more populated half of residues cut at ceil(b/2), and subtract its first residue from each retained y, getting z. Thus 0<=2z<b. Use the labels

    b((2h+1)x+j)+z,    0<=j<=h.

They fit in [n] and are disjoint by quotient and remainder. In any k-term progression, the second difference of z is divisible by b and has absolute value <b. It vanishes. The second difference of j is then divisible by 2h+1 and has magnitude at most 2h, so also vanishes. Hence the original points bx+y form a progression, possibly reversed or constant. Freedom forces it to be constant, so all sites are on a single label. The number of labels is at least r(bt)/2 and r(n)<= (2h+1)r(bt) by partition.

Take b=lcm(1,...,ceil(kQ/h)-1), m=(2h+1)b Q^i, n=Qm. Even for arbitrarily large fixed Q the limsup over i of hs/(Qr(m)) for these matchings is at least h/(2(2h+1)). Indeed r(Qm)/(Qr(m))<=1 and its limsup is one by the power iteration in tile17 (a fixed initial factor does not affect the exponent). Spans divided by m tend to zero. The same holds along a diagonal sequence of growing Q by choosing i large for each Q. Thus even full divisibility and short steps cannot force a vanishing normalized ratio. This does not refute any uniform strict gap near one. It uses only one step, already a restricted case for triples in compress17.

## A uniform local restriction for triples, including arbitrarily divisible steps

Set k=3, Q=60 and split [60m] into six consecutive groups of length 10m, subdivided into standard m-blocks. In each group choose an arbitrary positive integer d, independently. Let E count labels wholly within a standard block whose step is outside the pair {d,2d} chosen for its group. Then for every m

    2s <= 58 r(m) + (2/3) E.

In particular if all internal labels meet the local pair condition, the ratio is at most 29/30. If E<=s/20, then (2-1/30)s<=58r(m) and the ratio is at most 58/59. A sequence tending to ratio one must miss at least (1/10-o(1)) of all labels even with optimal choices per group.

Proof. At most Delta=60r(m)-2s labels cross a standard boundary. Apply compress17 separately to the retained labels in each group, after translating the group to start at zero. For clarity, a label centered at x of step b maps to the two integers y congruent to x modulo b with -b <= 7x/8-y < b. These outputs are all distinct and triple-free. Here are the details. For a collision between labels or a triple use coefficients c=(1,-1) or (1,-2,1), respectively. Then Z=sum c_i x_i/d is integral by the congruences and |Z|<(8/7)S where S=sum |c_i| b_i/d. For pairs S<=4 and for triples with at least one end step d, S<=7. Thus |Z|<=S. Both ends of step 2d instead give even Z and S<=8, again |Z|<=S. For pairs the signed sums with multipliers in {-1,0,1} of the two weights cover all integers up to S in magnitude, or all even ones if both weights are 2. In the triple case end weights 1,1 or 1,2 cover [-2,2] or [-3,3] respectively, and adding zero or plus or minus the middle weight 2 or 4 covers the full range. For end weights 2,2 divide by two and use middle weight 1 or 2. Thus the input sites can cancel Z by independent offsets within their labels. This contradicts disjointness or gives a forbidden mixed progression, since a triple of outputs uses at least two labels even when an input label repeats.

For retained labels b< m/2, and b<=x<=10m-1-b. Consequently outputs lie between -m/16 and 7(10m-1)/8+m/16. The diameter is strictly below 9m. The integer outputs fit after translation in [9m], so number at most 9r(m) per group by subdivision. Thus 2(s-Delta-E)<=54r(m), yielding the claim. No uniform choice of d across groups or lengths was used.

At the joint17 isolated cutoff for triples take good primes with p/T tending to f/60. In each trimmed residue matching pad at the right to 60m sites with m=ceil(N/(60p)). The padding is nonnegative since 60m>=ceil(N/p). In the notation of the preceding conditional implication, p*60*r(m)~fb by joint17 (1) at N/m, and the sum of s across rows is asymptotic to b/3. Summing the inequality proves at least (1/10-o(1)) of labels escape even row- and group-dependent pairs. Here b denotes the optimizer size, not the step. This excludes only concentrated isolated candidates. It does not handle unrestricted dispersed steps.
