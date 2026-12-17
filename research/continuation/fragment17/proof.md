# Private working note: repeated directions and arithmetic fragmentation

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. No claim of independent review, formal verification or priority. This is an obstruction to a proposed route, not a disproof of the uniform inequality.

## What repetition actually implies

Write [n]={0,...,n-1}, k>=3, h=k-1, r(l)=r_k(l). Let s>0 disjoint increasing k-APs (labels) form an induced matching, so there are exactly those progressions on the union U. Let n=Qm, alpha=hs/(Qr(m)). For a finite integer set S let J_d(S) count maximal runs of S at positive integer stride d, including singletons. Thus J_d(S)=|S|-|S intersect (S+d)|. Let c_b count labels with step b and v_d=sum_{d|b} c_b/s.

A run of U has length at most k, since k+1 sites give two overlapping progressions. Exactly c_d runs at stride d have length k. Therefore
    s+(s-c_d)/h <= J_d(U) <= ks-h c_d.                          (1)
Indeed the remaining k(s-c_d) sites occur in runs of length at most h. In particular J_d(U)=s if all steps equal d. Even maximal repetition does not make the run count bounded. Adding or removing a point changes J_d by at most one; this observation alone is too weak when S is much larger than U.

Suppose S in [n] covers fraction lambda of U and has size beta n. More generally cover that fraction by J rows of positive lengths l_i and strides divisible by d, with total length beta n counting overlaps. Assign each covered site to one row. A whole assigned label has step divisible by d, so removing a site per whole label gives
    sum_i r(l_i) >= s max(h lambda, k lambda - v_d).
The first term uses the fact that whole labels use k distinct sites. For S use the disjoint d-runs. Thus for every integer j>=2,
    J/Q >= 2^j alpha max(lambda,(k lambda-v_d)/h) - 3^j beta.     (2)
Here 2^j r(l)<= (3^j l/m+1)r(m) by cover17 (8): when l<=m iterate r(3l)>=2r(l) to the last 3^a l<=m and use 2^(j-a)<=1+3^(j-a) / 3. For l>m use r(l)<=2(l/m)r(m). Two free copies spaced by 2l prove the iteration.

For triples Q=60 and 1-lambda+beta<1/20, (2) at j=6 gives
    J_d(S)/60 > 96 alpha - 32 alpha v_d - 729/20.
For alpha tending to one and v_d=o(1) this forces at least 3573 runs eventually. For example the finite conditions v_d<=1/10 and J_d(S)<=3000 would imply alpha < (50+729/20)/(96-32/10)=1729/1856. There is no reason to assume the run upper bound.

For a uniformly sampled label of step D,
    E v_D = sum_b (c_b/s) sum_{d|b} c_d/s
          <= max_d(c_d/s) max_{b<=n} tau(b)
where tau counts positive divisors. For every fixed epsilon>0, tau(b)<=C_epsilon b^epsilon: for p>=2^(1/epsilon), a+1<=2^a<=p^(epsilon a), and the supremum of (a+1)/p^(epsilon a) is finite for each remaining prime. Thus for polynomially rare directions, max c_d/s<=n^(-delta) for some fixed delta>0, all but o(s) labels have v_D=o(1). Polynomial lower bounds on c_d are compatible with this. The same conclusion for a rare subset follows by bounding the inner sum over just that subset, with exceptional count relative to s.

For large strides also note J_d(S)>=|S|/ceil(n/d); this may easily dominate (2). A contradiction cannot come from treating a large absolute number of runs as incompatible with many repetitions.

## A counterexample to the fragmentation shortcut

For each fixed 0<gamma<1 we construct actual induced triple matchings in intervals of length n divisible by 60. They have all these properties simultaneously:

* There are n^(1-gamma+o(1)) distinct steps, each occurring exactly the same number n^(gamma+o(1)) of times. All steps are divisible by every fixed integer eventually, and all spans are o(n).
* The size s is at least n exp(-C_gamma sqrt(log n)).
* For every fixed lambda_0>0, every cover of at least fraction lambda_0 of the matching sites by arbitrary arithmetic rows of total length beta n with beta tending to zero requires
      log J >= c log^2(1/beta)                                  (3)
  for large n, with c>0 depending on gamma and lambda_0. Overlaps and arbitrary strides are allowed. In particular every sparse region capturing that much mass is fragmented at every stride, including every repeated step simultaneously.
* For any nonempty subset of directions, counting all labels in the selected directions, (3) holds with the right side replaced by c min(log^2(1/beta), log n). This includes each single direction. For total length a sufficiently small fixed fraction of n the proof gives a constant lower bound; we do not assert divergence at every fixed beta.
* Nevertheless 2s/r_3(n) tends to zero. This is not a counterexample to near-extremal impossibility.

### Construction

Use r=r_3 from now on. Let d grow, a=2^d, B=2^(d+32), H=B^d, W=9H, M=3W. Let A be the largest class of equal squared norm among d digits in [a] read in base B. Thus
    a^d/(1+d a^2) <= |A| <= a^d.
For x in A use the label of three sites z_j(x)=jW+(j+1)x, j=0,1,2 in [M]. Distinct bands do not overlap. Any triple of sites has its band indices in arithmetic progression since the low parts are below 3H and twice that bound is less than W. Hence they are constant or 0,1,2. In the equation for the low parts there are no carries since 6(a-1)<B. The middle digit vector is a positive weighted average of the end vectors (weights the two end indices plus one). Equality of squared norms forces all three vectors equal by strict convexity. Therefore all nonconstant triples are the specified labels.

Set t=60 lcm(1,...,d) ceil(H^(gamma/(2(1-gamma)))) and let R be a maximum triple-free set in [t]. Form
    U={4tM y + 2t z_j(x) + r0 : y,r0 in R, x in A, j in [3]},
    n=4t M t.
The two independent free coordinates are essential to the uniform cover estimate below. Triple formation first forces the second difference of the low coordinate to vanish since its magnitude is <2t. Thus r0 is constant. Dividing out 2t, the second difference of the middle coordinate has magnitude <2M, forcing the high indices y to form a progression and hence be constant. Decoding is unique. We obtain precisely the disjoint labels above with step 2t(W+x), repeated r(t)^2 times each, and no other triple. Their spans divided by n are O(1/t).

We have log t=(gamma/(2(1-gamma)))log H+O(d log d) and log n~log H/(1-gamma). The elementary bound r(t)>=t exp(-C sqrt(log(2t))) from band17 and the bounds on |A| give all size and multiplicity assertions. For the rank loss, replace the middle layer by any maximum free set of [M] in the very same construction. Then r(n)>=r(t)^2 r(M). Using a squared-norm shell on [B/2] digits in base B gives r(M)>=(B/2)^d/(1+d(B/2)^2). Thus
    2s/r(n) <= 2|A|/r(M) <= 2(1+d 2^(2d+62)) 2^(-31d) -> 0.
There is no extra padding to manufacture this loss. In contrast the two outer coordinates themselves have maximum possible free size at their length.

### Why all sparse covers are expensive

For any 1<=v<=t we have
    r(v)/r(t) <= (v/t) exp(C sqrt(log(2t/v))).                   (4)
For t>=2v, place free copies of [v]'s maximum set at offsets 2v times a free subset of [floor(t/(2v))]. The second difference argument above gives r(t)>=r(v) r(floor(t/(2v))). Now use the elementary sphere lower bound and floor(t/(2v))>=t/(4v). The case t<2v follows by increasing C.

Write U' for the restriction to any nonempty subset A' of A, with all its outer and low coordinates. For an arbitrary arithmetic row I in [n] of length l let X=n/l. If X<=t, then
    |I intersect U'|/|U'| <= X^(-1) exp(C1 sqrt(log(2X))).         (5)
Indeed l>=n/t>=2. The stride q is <=(n-1)/(l-1)<=2X. High blocks have length 4tM and their indices touched by the interval hull of I lie in a consecutive interval of at most
    v=min(t,ceil(qt/X)+2)
indices. Since qt/X>=1, v<=4qt/X and t/v<=X. By (4) the proportion of possible y is at most (4q/X) exp(C sqrt(log(2X))). For each y and z separately the possible low coordinates r0 lie in a single residue modulo q. The row of candidates in [t] has at most u=ceil(t/q) sites. By (4) the fraction of R available is at most (3/q) exp(C sqrt(log(4X))) because q<=2t and t/u<=q. Multiply the bounds and average over the middle choices. This proves (5) with a constant independent of A'. No equidistribution of R is assumed.

For U itself and X>t use |I intersect U|<=l together with n/|U|<=exp(C_gamma sqrt(log n)) and log t~(gamma/2) log n. This proves (5) for every X for U after enlarging the constant. For U' and X>t, split [n] into t consecutive high blocks. If q<=sqrt(t), the row touches at most sqrt(t)+2 high blocks. The uniform law on the high coordinate gives mass at most (sqrt(t)+2)/r(t). If q>sqrt(t), the low coordinate contributes at most (sqrt(t)+1)/r(t) per fixed y,z. Thus the mass of any such row is <=t^(-1/3) eventually, uniformly in U'. Singletons may be assigned stride one.

To conclude for U, set w=log(1/beta), with w tending to infinity. For X>=1 the inequality C1 sqrt(log(2X)) <= eta log(2X)+C1^2/(4 eta) holds for all eta>0. Sum (5) using the enlarged constant and concavity of x^(1-eta) to obtain for 0<eta<1
    lambda_0 <= 2^eta exp(C1^2/(4 eta)) beta^(1-eta) J^eta.
Taking eta=C1^2/(2w) gives log J>=w^2/C1^2-O_{lambda_0,C1}(w+1), proving (3). For U' either the rows with X<=t cover at least lambda_0/2, when the same estimate holds, or J>=(lambda_0/2)t^(1/3) by the short-row bound. This proves the stated minimum. The constants in (3) need not equal those in cover17. No assertion is made that this family passes all numerical tests required of an actual near-maximizer.

The multi17 amplification applies since n(|U|+2s)/|U|^3 tends to zero. Thus the example also has regions produced by the adaptive tests with both errors tending to zero by a slow diagonal choice. The cover obstruction applies to those regions without a rate assumption.

## Isolated case and the unresolved implication

Under the hypotheses of joint17, use its original notation N, b for optimizer size, f=h/k, and T. For a good prime p/T in a fixed compact subinterval of (0,f), trim o(b) sites so the p-internal edges are disjoint. Consider a region S containing fraction lambda of the original b sites with |S|=beta N, and its runs at stride d divisible by p. Write e_d for the original number of edges with step divisible by d. Deleting once per label in the trimmed rows that is whole within a run costs at most e_d and at most 1/k of the covered trimmed sites. With m0=ceil(N/(fT)), r(m0)~b/T from joint17, applying (8) of cover17 to these runs gives for fixed j>=2
    J_d(S)/(fT) >= 2^j max(lambda,(lambda-e_d/b)/f) - 3^j beta - o(1).
The estimate is uniform over d divisible by that p. For any fixed delta>0, the number of d<=N with e_d>=delta b is N^o(1) at most, since sum_d e_d<=e max_{a<=N}tau(a), e<=Hb/k and H is polylogarithmic. This does not control the exceptional d chosen by the optimizer. It gives no incompatible upper bound. The product example is not a model of these simultaneous prime restrictions.

A proof of the desired uniform gap must use more than the growth order of the run counts, large step multiplicity, common divisibility and the exponent of the matching size. The true-rank deficit of the construction is decisive. No contradiction with near equality, exclusion of all isolated exceptions, or resolution of problem 142 follows here.
