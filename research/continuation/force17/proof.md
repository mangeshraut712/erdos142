# Private checkpoint, forced bias and the exceptional scales

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. Working arguments only. The required uniform gap and the exclusion of isolated exceptions remain open. The estimates below distinguish an existence statement about a bias from a sufficient certificate for a rank loss.

## A forced bias at a common multiplier (triples)

Write [n]={0,...,n-1}, n=Qm, R=Q r_3(m). Let U consist of the 3s sites of an induced matching of triples with s>0. Put z=3s and alpha=2s/R. We have alpha<=1 by deletion and subdivision. Choose a prime 2n<p<4n (Bertrand's postulate suffices) and put
    F(a) = (1/z) sum_{x in U} exp(2 pi i a x/p),  delta=z/p.
Write G for the corresponding mean over [n]. Define
    D = (n+2 floor((n-1)^2/4))/n^3 - (z+2s)/z^3.
Assume D>0, automatic for large n with alpha bounded below at fixed Q by the elementary lower bound in band17. There exists a nonzero a modulo p with
    |F(a)-G(a)| >= b := D/(1/z + 1/sqrt(nz) + 1/n).             (1)
Indeed summing F(t)^2 F(-2t) over the residues gives p(z+2s)/z^3 by geometric summation. There is no wrap since 2(n-1)<p. There are z constant solutions and exactly two ordered end choices per label. Similarly the sum for G is p times the first term of D, since summing n-2d over feasible positive strides d gives floor((n-1)^2/4) increasing triples. Subtract and telescope the three factors one at a time. Bound each difference by the maximum nonzero difference (the zero coefficient difference vanishes). Cauchy-Schwarz bounds the remaining products by p/z, p/sqrt(nz), p/n respectively, by orthogonality and the permutation t to -2t. Divide by p. This comparison removes the spurious frequency bias of the host interval itself.

Set M=ceil(4 pi/b), taking n large enough that M<=p. In this regime b is comparable to delta and M is subpolynomial in n. For y in [M] let P_y be the fraction of sites with floor(M (a x mod p)/p)=y. Write I_y for the corresponding fraction in [n]. Replacing each phase by its bin midpoint changes the two means in total by at most 2 pi/M<=b/2. Thus
    TV(P,I) >= b/4.
Some subset of bins has excess mass at least b/4 relative to the interval. By grouping the positive deviations and using the binary entropy estimate in rare17, the relative entropy of P with respect to I is at least b^2/8. These are lower bounds, not upper bounds on possible concentration. Since z=(3/2) alpha Q r_3(m), the near-rank hypothesis gives an explicit size scale for b.

The same multiplier and the same surplus set of bins work on a fraction at least b/8 of the labels by weight when grouped by their steps: groups with surplus at least b/8 must carry this much total weight, by averaging the signed surpluses (each at most one). One may first form a submatching of any specified positive fraction of the labels and redo (1) there. This includes the rare repeated steps if they carry that fraction. The multiplier can change when the submatching changes.

## What would suffice at that multiplier

This part holds for every nonzero a. Write L=ceil(p/M), T=2L-1, u=1+floor((p-1-2(L-1))/(2T)), assuming 2(L-1)<p. Each bin contains at most L consecutive residues. If V is a free set in any one bin, translate its original sites by t_j in [p] solving a t_j = jT mod p for each j in a maximum free set of [u]. The copies in [n+p] are disjoint: after subtracting the common bin origin in phase coordinates, the residues lie in intervals jT+[L], disjoint and contained in [p]. Any triple projects to an equality modulo p of second differences. The absolute value of the integer difference is at most 2(u-1)T+2(L-1)<=p-1. Hence it vanishes, the low difference has magnitude <T, and the indices form a progression, necessarily constant. The original sites in V cannot give a nonconstant triple. Consequently
    r_3(u)|V| <= r_3(n+p) <= C R,   C=ceil((n+p)/n)<=5.
In particular if a set of B bins contains fraction lambda of U, and l labels are wholly within individual bins of that set (summed over bins), delete once per such label. Each selected bin is free separately. Therefore
    (3s lambda - l) r_3(u) <= B C R.
Since 3l<=3s lambda, alpha<=BC/(lambda r_3(u)). These bounds can use a lower bound on r_3(u), without knowing the unknown host rank. Keeping the exact l can help. If no such whole labels occur and the selected sites are numerous, there is a factor 3/2 improvement.

The lower bound on surplus in (1) is insufficient. For example, against a uniform reference, a probability law with half its bins weighted (1+b)/M and half (1-b)/M (even M, b small) has surplus b/2 on one half but mass at most (1+b)B/M on every B bins. Thus even the stronger version with l=0 need not give a gap from the surplus alone, as r_3(u)<=u and C>=3. This is a comparison of numerical thresholds, not an example of an induced matching. The true bias might be larger or have useful geometry.

## Most affine multipliers cannot do this even with adaptive bins

For any nonempty set V in [n] of size v and 2<=M<=p, choose a uniformly random nonzero multiplier and a uniformly random residue shift t, independently. The images of two distinct sites under ax+t are uniform distinct residues by the two linear equations over the prime field. Let P be the binned image distribution and q the binned uniform distribution of [p]. Then
    E sum_y (P_y-q_y)^2 = (p-v)/(v(p-1)) (1-sum_y q_y^2).
Indeed the single-site variance is q_y(1-q_y), and the covariance at two distinct sites is its negative divided by p-1. Hence E TV(P,q)^2<=M/(4v) by Cauchy-Schwarz. TV(q,uniform on [M])<=M/(2p). This conclusion is simultaneous over all choices of subsets of bins at a given map. Shifts preserve both the magnitude of the Fourier difference and the translate proof. To compare directly with the interval, the expected square of TV(P,I) is <= M/(2v)+M/(2n) by the triangle inequality and the same variance calculation for [n].

For predetermined disjoint classes V_i (such as individual steps) of sizes at least n^gamma, weighting by their relative sizes gives expected weighted mean squared TV at most M/(4n^gamma). For M<=n^(gamma-epsilon), both the weighted fraction of classes and the fraction of maps with large discrepancy are controlled by Markov's inequality. Concretely, except on at most n^(-epsilon/4)/4 of maps, at most n^(-epsilon/4) of the weight can have TV(P_i,q)>n^(-epsilon/4). This argument needs the classes fixed before drawing the map. It does not rule out an adversarial multiplier.

## Ordinary integer digits at many place values

Here no modular transformation of the points is used. Let V be any v distinct elements of [n], P>=2 an integer, M>=2. For primes p in [P,2P] let Y_p=floor(x/p) mod M for x uniform on V. Write Delta_p for its total variation distance to uniform. Then
    sum_p (max(0,2 Delta_p - M/p))^2 <= (4MP^2+4 pi n)/v.       (2)
In particular, if v=n^(1-o(1)), P=floor(sqrt(n)) and M<=n^(1/2-epsilon) with fixed 0<epsilon<1/2, then outside a vanishing fraction of primes the whole word Y_p is asymptotically uniform. For example the fraction with Delta_p>2 n^(-epsilon/4) tends to zero by (2) and the prime number theorem. For M=169^j the estimate holds at once for all subcollections of the j digits, even chosen after seeing V and p, because projection cannot increase total variation and the uniform law projects to uniform. This applies to the first k-1 sites per label, all sites, and any fixed positive fraction selected in advance, along a putative near-extremal sequence for fixed k and Q. The size input follows from band17. The interval can be padded to a multiple of pM by adding o(n) points at its end without changing these digits. No rank comparison for padded intervals is assumed.

Proof of (2). Let G(t) be the mean of exp(2 pi i t x) over V. Split the probability vector on [pM] of x mod pM into a part constant on residues modulo M (the conditional average over the p lifts) and a remainder. The first part is a probability law. For a single residue modulo M, its p equally weighted lifts put either floor(p/M) or ceil(p/M) points into each length-p block. Hence the first part, after binning, has L1 distance at most M/p from uniform. By finite Fourier orthogonality the remainder has squared L2 norm
    (1/(pM)) sum_{0<=t<pM, p does not divide t} |G(t/(pM))|^2.
Indeed averaging over the lifts keeps just the frequencies divisible by p. Binning increases this squared norm by at most p, then passing to squared L1 costs at most M. Use the triangle inequality.

All retained frequencies are distinct on the circle and have spacing at least 1/(4MP^2): for different primes equality would force the first numerator to be divisible by its own prime by cross multiplication, and the common denominator divides M p p'. For a single prime use spacing 1/(pM). Put disjoint circular intervals of length d=1/(4MP^2) around the frequencies. At a center |G|^2 is bounded by its interval average plus the integral there of 2|G G'|. Sum and apply Cauchy-Schwarz and orthogonality on the unit circle. The squared integral norms of G and G' are at most 1/v and (2 pi n)^2/v, respectively. This gives (2).

The shared frequencies really can matter. If M is even and V consists of all numbers in [n] with residue modulo M below M/2, take n a multiple of pM and p odd coprime to M with p<M/2. The p consecutive residues in each block start at a uniformly enumerated residue modulo M as the block index runs through [M]. At least M/2-p+1 blocks are empty, so Delta_p>=1/2-(p-1)/M. This can hold simultaneously for many such primes by taking a common multiple. This set is not asserted to be free. The example tests the general sampling lemma and the need to account for the shared component.

## How exceptional is the witness, and what happens at an isolated cutoff?

For U in (1), every a with |F(a)-G(a)|>=b gives the same magnitude after any common shift. In fact Parseval directly bounds the number of such multipliers by
    p(1/z-1/n)/b^2.
This follows by taking the squared norm of the difference of the two probability mass functions. Thus the guaranteed witness belongs to a nonempty set of size O((n/z)^3)=n^o(1) at near-extremal rank. This count concerns the Fourier witness, not all possible bin tests. It does not give an algorithm for locating the witness from the step list alone.

In joint17 at k=3 let B be the optimizer, original length N, optimizer size v=N^(1-o(1)), and e its number of increasing triples. Apply (1) with n=N,z=v and replace 2s by 2e. The exact same proof works because the Fourier identity counts all triples. Since e<=Hv/3 with H polylogarithmic, the term (v+2e)/v^3 is o(1/N). Hence the whole optimizer must have excess of order at least v/N relative to the interval on some affine bin set, with the same upper count on its exceptional multipliers. This observation does not allow treating the optimizer as an induced matching in the lift proof.

For a good prime q of joint17 with q/T in [1/4,1/2], trim and retain whole matching labels in its q residue rows. Write n=ceil(N/q) for the common padded row length, and s_i for the individual counts. The hypotheses give sum 2s_i~(2/3)v and q r_3(n)~(2/3)v by the profile with rounding (the padding costs at most q=o(v)). Every 2s_i<=r_3(n), so outside o(q) rows one has 2s_i/r_3(n)=1-o(1). This follows by Markov with a sufficiently slowly decreasing tolerance. For those rows (1) applies individually with Q=1, as does the lift. The exceptional multipliers may depend on the row. No o(1) trimming error is treated as smaller than the forced bias.

For any fixed eta>0, a sufficient contradiction would be a fixed positive fraction of rows admitting bins with BC/(lambda r_3(u))<=1-eta, in the notation of the lift. Nothing forces such a strong certificate. Nor is there a proof for other exceptional regimes. This is the precise unresolved implication in this approach.
