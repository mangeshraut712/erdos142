# Private checkpoint — step multiplicities and rank

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. Working proof, local checks only. No independent review or priority claim. Keep private. All-length inequality and exclusions remain open.

## A finite test for dispersion, uniform in the base length

Let h=k-1, n=Qm. Write r for the k-AP free rank. Take an induced matching of s>0 labels in [0,n), with positive steps b. Put x=(Qr(m)-hs)/s. Deletion of one point per label leaves a free set, so x>=0 by cutting into m-blocks. Call a label internal if it lies in a single standard m-block.

For any nonempty subfamily T of internal labels let l=|T|, c_b its multiplicities, and
    C(T)=sum_b c_b^2/l.
This is the mean number of occurrences of the step of a uniform random label in T, counting itself. It is at most the maximum multiplicity. Fix x<=X and l>=t s for 0<t<=1. The following are genuine all-m implications for triples, Q=60.

| X | t | strict lower bound on C(T) |
|---|---|---|
|1/500|9/100|10^24 r(m)/m|
|1/500|1/10|4 times 10^24 r(m)/m|

In particular if there exists such a T violating its bound, then 2s/(60r(m))<1000/1001. These conditions become vacuous once the right side is below one. They do not rule out all sequences having maximum multiplicity o(s).

Here is the verification. For d<=Q let a_d=0, and c(d)=1 if d divides Q or 1+1/floor(Q/d) otherwise. For d>Q let a_d=h(d-Q)/Q and c(d)=d/Q. The total number of labels with d not dividing the step is at most s(a_d+c(d)x) by beyond17. To recap, in any partition into Q arithmetic rows of length m, at most xs labels cross, because one deletion per internal label leaves a total of hs plus the number crossing, free within rows. For d<=Q use floor(Q/d) runs of length dm split modulo d and insert a leftover run made of m-blocks in all slots. If the leftover is nonempty its possible positions are disjoint, so each nondivisible label crosses in all but at most one partition. With zero leftover use just one. For d>Q use the d residue rows of length at most m, with total capacity d r(m). Subtracting hs gives the asserted bound.

Choose any pairwise coprime d>1 and weights w_d>=1. Write W(b) for the product of w_d over d dividing b, Z=product(1+(w_d-1)/d). For each d let 0<=u_d<=1-(a_d+c(d)X)/t, omitting d with a negative upper bound. At least fraction u_d of T has step divisible by d. Thus the geometric mean G of W on T is at least product w_d^u_d. Expansion over subsets and counting multiples gives
    sum_{1<=b<=m/h} W(b) <= (m/h) Z.
Here coprimality makes the joint divisor the product, and no rounding term is needed. On the support of T the geometric mean over labels of W(b)/c_b is at most its arithmetic mean, at most mZ/(hl). The geometric mean of c_b is at most C(T). Hence
    C(T) >= h l G/(m Z) >= [h t Q/(h+X)] (G/Z) r(m)/m.
The same proof for arbitrary labels uses n instead of m in the first bound and gives C(T)>=h l G/(n Z).

Run python3 test.py. It takes the lower fraction rounded down to a multiple of 1/3000 whenever positive, and for each prime chooses at most one power with u_d>1/d. With w_d=u_d(d-1)/(1-u_d), it checks the claimed strict comparisons after raising to power 3000 in rational arithmetic. Both chosen lists end at 61. No numerical logarithms enter the certificates.

## Even the steps outside local pairs must repeat

Split [60m] into six groups of length 10m, choose a separate pair {d,2d} per group and let E count internal labels outside these pairs. By the compression proof in beyond17, 2s<=58r(m)+(2/3)E. Therefore
    E/s >= 1/10 - (29/20)x.
For x<=1/500 this is at least 971/10000. Fewer than 0.09s internal labels can have global internal multiplicity <=10^24 r(m)/m, by applying the first table row to that very subset. Thus more than 71s/10000 escaping labels have global internal multiplicity above this threshold. Further, by taking just the escaping labels with multiplicity IN THE ESCAPING FAMILY below or equal to this threshold we get the same conclusion even counting repetitions only among escaping labels. No assumption on how the six choices were made is required.

## Scale where dispersion forces a density loss

Take any n,k,s>0 as above (Q not needed). Write R(d) for the sum of ranks of residues modulo d in [0,n), including empty rows. For any family T of l labels, let C=C(T). Suppose R(d)<=hs+l/2 for every prime d<=y, y>=2. Then at least half of T has step divisible by each such prime, by deleting one per label internal to that modulus. Use w_p=p in the unrestricted bound. With theta(y)=sum_{p<=y} log p and pi(y) the prime count,
    log(n C/(h l)) >= theta(y)/2 - pi(y) log 2.
This is finite and exact (each factor of Z is 2-1/p). In particular, using theta(y)~y and pi(y)=o(y) as in the prime number theorem used in joint17, for an absolute constant y0 there is always a prime
    d<=max(y0, 4 log(n C/(h l))) with R(d)>hs+l/2.
Indeed take y0 large enough that the RHS of the preceding lower bound exceeds y/4 at every y>=y0. The log is nonnegative since hl<=n and C>=1.

For l>=t s, hs~r(n), this forces R(d)/r(n)>=1+t/(2h)-o(1). If C is bounded, the scale is O_t(1+log(n/r(n))), at most O_{k,t}(sqrt(log(2n))) by the elementary sphere lower bound in band17. This improves the scale O(log n) obtainable by bounding a step by n alone in this dispersed regime. It need not yield any fixed d. Along a sequence satisfying band17 (4) all fixed d have R(d)/r(n) tending to one, so this particular witness prime must diverge. There is no contradiction with a single exceptional loss at such moving scales.

## Isolated cutoff, a stronger necessary pattern for triples

Use the exact joint17 hypotheses and its conclusions, retaining its notation N,T,X=log N,e and writing b for the optimizer size. This paragraph is conditional on that prior argument. Take k=3, f=2/3 and any fixed 0<gamma<1/9. For good primes near p/T=f/60 we can demand the following simultaneously.

* Trim to a matching in each residue class as in joint17. Pad each normalized class on the right to 60m positions for m=ceil(N/(60p)). In each class make six groups of 10m. In every group independently choose any pair of steps {d,2d} in normalized coordinates.
* In all but o(p) groups out of 6p, at least (1/10-o(1)) of the standard-block internal labels escape the chosen pair AND have at least N^gamma occurrences of their step among escaping internal labels in that very group.

Precisely, primes may be selected in shrinking windows about (f/60)T with relative exceptional log weight o(1), provided the windows shrink sufficiently slowly. To see this, choose gamma<u<1/9. By joint17 p.4, outside o(e) edges the global steps belong to a list of at most N^(1-u+o(1)) values. This uses its prime log budget saturation and squarefree product count, not the finite table above. The discarded edges across all p contribute at most X o(e)=o(bT) in prime log weight counting incidences, since a step is <N. Thus outside o(T) prime log weight, only o(b) p-internal edges are off-list, by Markov with slowly decreasing thresholds. Also e_p=b/3+o(b) near the specified point by joint17 (2), and trimming loses o(b) edges by joint17. For fixed windows use (2) relative to its continuous profile, then shrink the windows by a diagonal argument using the prime number theorem at each fixed width. This avoids asserting a prime theorem at prescribed shrinking widths.

The total retained count S~b/3, and 60p r(m)~fb by joint17 (1) applied at N/m~60p, since T is polylogarithmic. The padding fits because ceil(N/p)<=60m. At most 60p r(m)-2S=o(b) labels cross standard m-blocks by the row count. In each group the number of internal labels is at most 5r(m), by deletion in its ten blocks. The sum of the deficiencies from 5r(m) is o(b), so outside o(p) groups that count is (5-o(1))r(m). Compression in beyond17 bounds the number captured by any chosen pair by 9r(m)/2 in a group. Among the escaping labels, the number with on-list step occurring fewer than N^gamma times within their group is at most
    6p N^(1-u+o(1)) N^gamma = o(b)
in total because p=N^o(1), b=N^(1-o(1)). For fixed p, dividing original steps by p in a residue class is injective on step values. Add the o(b) off-list exceptions. Markov over the groups gives the assertion with errors uniform in the choices; the exceptional groups can initially depend on the choices. Choosing a worst pair separately in each group makes the assertion simultaneous there (only finitely many different captured subsets). No claim that one set of labels works for every choice of pair or every prime.

This excludes an isolated cutoff with a genuinely low-multiplicity remainder in many groups. It does not exclude a large number of different steps each occurring polynomially often.

## Counterexample to using the exponent of the size alone

For fixed k>=3 let D tend to infinity, a=2^D, B=2ka, W=3k B^D, L=lcm(1,...,D). Choose the largest squared-norm shell of D digits in [0,a), read as base B integers A. For each x in A use the label
    L(jW+(j+1)x), 0<=j<k.
Every step L(W+x) is distinct and divisible by L. Labels are disjoint since the bands do not overlap and each map is injective. For any three consecutive sites of a k-AP, the second difference of their band indices is zero since the low parts are nonnegative and below k B^D and twice this bound is less than W. Thus indices are either constant or run from 0 to k-1 in order. In either case the middle digit vector in any consecutive triple is a strictly positive weighted average of its neighbors, with weights proportional to the end indices plus one. There are no carries because both sides of the equality have each digit coefficient sum at most 2k and digits at most a-1. Equal squared norms force all three vectors equal by strict convexity. Consequently the entire progression comes from one label, and the constant band case cannot be nonconstant.

Take ambient n=60 D k W L times 2^ceil(D^(3/2)), a multiple of 60. Spans are o(n), and s>=a^D/(1+D a^2)=n^(1-o(1)), using log L<=D log D. But s<=a^D and r(n)>=n exp(-O_k(sqrt(log n))) imply s/r(n)->0. Hence even a matching with distinct highly divisible steps, short spans and this size exponent need not be close to saturation. Padding deliberately ensures the rank loss. This is not a counterexample to the requested inequality.

## Verification and open point

The finite replay checks rational certificates, the divisibility inequalities for all induced matchings through length 17 at k=3,...,6 for each factorization Qm with Q>=2, a sample weighted bound on their internal subfamilies, and fifteen digit examples. It does not verify asymptotic statements or the prior proofs formally. The rank threshold at moving primes, and the highly repetitive remainder distributed over many steps, remain uncontrolled. Neither the fixed-Q supremum nor the general all-length asymptotic has been established.

The separate audit.py recomputes both inequalities with integer weights instead of rational odds and enumerates sets in lengths through 18. With at least two labels of pairwise distinct even steps, the maximum (k-1)s/r_k(n) in that search is 1/2, 2/3 and 4/7 for k=3,4,5 respectively. This compares to r_k(n), not Qr_k(m), and gives no asymptotic inference. Both scripts were written in this session.
