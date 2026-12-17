# Private checkpoint — the cost of covering concentrated regions

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. Working derivation. This identifies an obstruction and gives conditional exclusions. It does not prove the unrestricted gap or exclude all isolated exceptions.

## Sharp coverage at fixed Q

Let h=k-1, k>=3, n=Qm, [n]={0,...,n-1}. Write r(l) for the maximum k-AP-free size in [l]. Let U be the union of s>0 disjoint increasing k-term progressions, called labels, with no other progression on U. Put
    alpha=hs/(Qr(m)),  mu(E)=|E intersect U|/(ks),  nu(E)=|E|/n.
Write C_j for the maximum mu of a union of j arithmetic progressions in [n], each of length at most m. For 0<=j<=Q,
    j/Q <= C_j <= min(1,j/(alpha Q)).                           (1)
For the lower bound use the j fullest standard blocks. For the upper bound restrict to a single row. If t sites of U are in that row, deleting one per whole label leaves at least ht/k free sites. Hence t<=kr(m)/h. Sum over the rows. Intersections can only decrease the union size. The upper bound also applies to nonnegative fractional row covers with total weight j by integrating the coverage function against mu. Equality of the lower and upper bounds is approached if alpha tends to one, conditionally on any such sequence existing.

Consequently for fixed 0<lambda<=1 the minimum number of these rows covering at least lambda of the sites lies between ceil(lambda alpha Q) and ceil(lambda Q). Along any sequence alpha->1 these integers eventually agree, including when lambda Q is integral. This statement optimizes over subsets of U. For covering all of a prescribed subset of mass at least lambda, only the lower bound is automatic.

In particular with Q=60, alpha>56/57 forces at least 57 rows for 95 percent. Exactly 57 suffice for some such selection even if alpha is much lower. With alpha>18/19 a 54-row cover of 95 percent is impossible. Claiming the latter cover for all alpha>18/19 is logically equivalent to excluding all such matchings, since the claimed cover would immediately contradict (1) and conversely the claim would hold vacuously. This is not a counterexample to the uniform gap. No witness of alpha tending to one is asserted.

## A two-sided estimate for arbitrary strides and lengths

For every nonempty progression I inside [n], of any positive stride d and length l, we have
    nu(I)-2/Q-(1-alpha) <= mu(I) <= nu(I)+1/Q+(1-alpha).          (2)
For the upper bound partition I into ceil(l/m) rows. More precisely alpha mu(I)<=ceil(l/m)/Q. Use mu(I)<=1.

For the lower bound write I={x+id:0<=i<l}, y=x+(l-1)d. Let a be the least multiple of m at least x, and take
    j=max(0,floor((y+1-a)/(dm))).
When j>0 the interval [a,a+jdm) lies in [x,y+1). Split it into j blocks of length dm, each split into d residue rows of length m. Its complement consists of two intervals of lengths divisible by m, tiled by ordinary m-blocks. Of these Q rows, j are contained in I by taking the residue of x in each long block. Therefore alpha(1-mu(I))<=(Q-j)/Q. The same inequality for j=0 follows from alpha<=1, even if a=n. Since a-x<=m-1,
    (y+1-a)/(dm) >= l/m - (d+m-2)/(dm) >= l/m - 1.
The last comparison uses (d-1)(m-1)+1>=0. Thus j>l/m-2. Combining alpha mu(I)>=j/Q-(1-alpha) with mu(I)>=alpha mu(I) proves (2). It also covers a singleton with arbitrarily large assigned stride. The empty set is immediate.

For a union W of j arbitrary progressions, intersections are empty or progressions, by intersection of intervals and congruences. Hence
    |mu(W)-nu(W)| <= (2^j-1)(2/Q+1-alpha).                       (3)
This is a coarse bound. If the rows are disjoint, or have the same stride and are merged into disjoint runs, the one-sided bound improves to
    alpha mu(W) <= nu(W)+j/Q.                                   (4)
It also holds with total row length divided by n replacing nu(W) when overlaps are allowed. A useful sharper form for disjoint rows uses the sum of ceil(l_i/m)-l_i/m in place of j. In particular arbitrarily long rows with lengths divisible by m have no rounding cost.

Thus along any failure sequence with Q increasing and alpha tending to one, every union of a bounded number of arithmetic progressions has vanishing discrepancy, uniformly even with arbitrary growth of the strides. For disjoint rows, (4) gives a one-sided bound for j=o(Q). For the lower bound summing (2) also requires j(1-alpha)=o(1). Such sequences would exist under failure of the uniform fixed-Q gap, by choosing witnesses separately at each Q. For fixed Q the estimates retain explicit errors.

## The joint error of the adaptive tests matters

For triples let S be any selected host region. Write a=1-mu(S), b=nu(S), and suppose a+b<epsilon as in multi17. If S itself is a disjoint union of j progressions of unrestricted lengths, then
    j/Q >= alpha(1-a)-b > alpha-epsilon.                         (5)
This also works for a superset of S if b is replaced by that superset's host measure and the joint error remains small. It need not hold for a loose cover of the matching sites whose union contains many unrelated points.

For Q=60, epsilon=1/20 and alpha->1, (5) gives at least 57 runs in every stride eventually. It does not force 58 by rounding when the positive slack in a+b<epsilon may shrink along the sequence. If the joint error is at most 1/40, at least 59 runs are needed eventually. If S is defined by the tests of multi17 the run count at stride d is at most d+sum ||d a_i||_p by the cyclic interval boundary argument there. Thus small simultaneous residues cannot simply be assumed for the selected tests. For instance, 53 or fewer runs at joint error <1/20 would imply alpha<14/15. These implications apply also to progressions much longer than m by (4).

## Original isolated-cutoff optimizer: runs at many prime strides

Here assume exactly the profile and matching conclusions of joint17 for the original optimizer B of size b in [N], with f=(k-1)/k and T as there. These are conditional hypotheses. Write X=log N. For primes p/T in a fixed compact interval [c,d] contained in (0,f), outside o(T) prime log weight there is a trimmed B_p losing o(b) sites such that in each p residue row the induced edges form a matching with possible isolates. The errors can be taken uniform on these good primes. The rank profile is v(q)=q r(N/q)/b, with linear interpolation and v(tT)=max(f,t)+o(1) locally uniformly for 0<t<=1.

Let S be ANY subset of [N], allowed to depend on p. Write a=1-|B intersect S|/b, beta=|S|/N. Let J_p(S) count the maximal runs of S at stride p, summing over the p rows. We claim
    J_p(S) >= (1-a-beta-o(1)) f T.                               (6)
This lower bound has an additive o(T) error uniform in S. More generally if B intersect S is covered by J progressions each having stride a multiple of p, and the total number of sites in those progressions, counting overlaps, is beta' N, the same conclusion holds for J with beta' in place of beta.

Indeed let L=N/(fT) and let l be the length of such a piece, at most ceil(N/p). If l>=L then v(N/l)=f+o(1) uniformly by the profile, as (N/l)/T lies between c-o(1) and f. Thus r(l)=(f+o(1))bl/N. If l<L then r(l)<=r(ceil L)=(1+o(1))b/T by the same endpoint estimate. All these pieces are contained in a single p-row apiece. A piece contains at most r(l)/f sites of B_p by deleting one point per whole internal edge, even with isolates. Sum over the pieces and add the single global trimming error. This gives
    1-a <= o(1)+(1+o(1))(beta'+J/(fT)).
Rearranging gives the claimed lower bound, without multiplying the trimming error by J. For runs take beta'=beta. The use of total length for overlapping covers is essential.

For k=3, a+beta<1/20 requires at least (19/30-o(1))T runs at every good prime in the band. The same S may be used simultaneously: the trimmed sets can depend on p, but the conclusion refers to B itself. For each fixed band as above the sum of J_p(S) log p on that band is at least ((19/30)(d-c)-o(1))T^2 by the prime number theorem. If the joint tests of multi17 on B use a prime modulus P>2N and multipliers a_i, then
    sum_i ||p a_i||_P >= (19/30-o(1))T-p
at every good p. This is an obstruction only to choices with small total movement. In particular, for p/T between 1/4 and 1/2 the right hand side is at least (2/15-o(1))T. The tests are not known to have a conflicting upper bound.

## Outstanding point

Near-extremality forces *expensive* covers by the elementary rank capacity bound. To prove a gap this way one needs a second, independent structural theorem forcing a conflicting upper bound. Equations (2)–(6) restrict which versions could work. They do not by themselves exclude a matching sequence or an isolated cutoff. The actual example of multi17 with ratio tending to 1/5 already excludes a proof using just size exponent, common divisibility, short spans and concentration. That example cannot disprove an implication requiring near equality. This note makes no priority, independent review or machine verification claim.

## Stronger lower bound: fragmentation at small total length

The preceding run estimates can be substantially strengthened. Suppose a fraction lambda of the sites of an induced matching is covered by J arithmetic progressions of positive lengths l_i, with sum beta n. Here beta counts overlaps. The fundamental inequality is
    alpha lambda Q <= sum_i r(l_i)/r(m).                          (7)
Indeed count sites with multiplicity and apply the single-row deletion argument. This does not require any alignment or upper bound on the strides. In particular one may use the disjoint maximal runs of S along any stride, with lambda=mu(S), beta=nu(S). One cannot substitute the size of a sparse target for the total length of a loose cover.

For all m,l>=1, every k>=3 and integer t>=1,
    2^(t+1) r(l) <= (3^(t+1) l/m + 1) r(m).                     (8)
First r(3l)>=2r(l) by copies at offsets 0 and 2l, since a triple meeting both would have unequal consecutive gaps. If l<=m, let j>=0 be largest with 3^j l<=m. Then r(l)/r(m)<=2^(-j), and 3^(j+1)l>m. It suffices that 2^(1+t-j)<=3^(t-j)+1. For integer b=t-j this holds for b<0, equals at b=0,1, and follows by induction thereafter (three times the RHS minus two remains at least twice the RHS). If l>m, use r(l)/r(m)<=ceil(l/m)<=2l/m and (3/2)^(t+1)>=2. This proves (8) without endpoint exceptions.

In particular
    J/Q >= 2^(t+1) alpha lambda - 3^(t+1) beta.                  (9)
For Q=60 and joint error 1-lambda+beta<1/20, take t=5. Then J>60(64 alpha-729/20). Thus alpha tending to one forces at least 1653 runs eventually along EVERY stride. This holds for the small region itself, even though a loose cover using long rows can cost only 60. Conversely, at most 1500 runs imply alpha<(25+729/20)/64=1229/1280. This is a sufficient condition only. The frequency movement bound in multi17 can be applied with 1500 instead of 52.

### Growth faster than any fixed power

For every integer d>=3 put eta=2/d and K=d 4^(d-1). Then for l<=m,
    r(l)/r(m) <= K(l/m)^(1-eta).
Indeed let u=m/l. For u<2 this is trivial. Otherwise put v=floor(u/2)>=u/4. Copies spaced by 2l with indices in a triple-free set in [v] give r(m)>=r(l) r_3(v). To check the explicit constant, put A=floor(v^(1/d)/2). If v>=2^d then A>=v^(1/d)/4. Among d digits in [A] in base 2A, the most frequent squared norm has at least A^d/(1+d(A-1)^2)>=A^(d-2)/d points. Sums have no carries and a sphere has no nonconstant midpoint triple. Thus r_3(v)>=v^(1-eta)/(d 4^(d-2)), also true for v<2^d since the right side is then at most one. Substitution proves the bound.

Terms with l>m cost at most 2l/m, and concavity applied to the short lengths in (7) gives
    alpha lambda <= 2 beta + K beta^(1-eta) (J/Q)^eta.            (10)
Thus when alpha lambda>=c>0 and beta tends to zero, J/Q grows faster than beta^(-A) for every fixed A: choose d>2(A+1) before the limit. Even log(J/Q)>=Omega_c(log^2(1/beta)) for small beta. Indeed put w=log(1/beta), d=floor(w/(2 log 4)). Then log K<=w/2+O(log w) and taking logarithms of (10) gives log(J/Q)>=(d/2)(w/2-O_c(log w)). This growth does not exceed the trivial opportunity to use singletons by any proved argument. In multi17 the error may tend to zero sufficiently slowly by diagonalization, without a quantitative rate. No matching subexponential-in-w-squared upper bound on the number of runs is available.

### Stronger isolated-cutoff application

In (6) take m0=ceil(N/(fT)). Then r(m0)=(1+o(1)) b/T by the profile. For covers with strides multiples of the same good p, apply (7)'s deletion argument to B_p, including isolates. With lambda the covered fraction of B and beta the total length divided by N, this gives
    (lambda-o(1)) f b <= sum_i r(l_i).
Use (8) at m0 to obtain for fixed t
    J/(fT) >= 2^(t+1) lambda - 3^(t+1) beta - o(1)
for bounded beta, uniformly for good primes in the specified compact band. In particular a joint error below 1/20 forces at least (551/20-o(1)) fT runs at each good stride, since 64-729/20=551/20. For k=3 this is (551/30-o(1))T. This strengthens the earlier (19/30-o(1))T bound. When beta tends to zero and lambda stays positive, the proof of (10) with Q replaced by N/m0, asymptotic to fT, likewise gives log(J/(fT))>=Omega(log^2(1/beta)). The comparison errors on the left are absorbed into a fixed positive lower bound before choosing d; no growing parameter multiplies an uncontrolled error there.

For the adaptive tests this forces large total movements, which is compatible with high frequencies. Nothing yet produces low movement or a cheap cover. These estimates exclude structured isolated candidates only.
