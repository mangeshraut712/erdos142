# Private working note on repeated steps and residues

Revision 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. This is an internal derivation. The unrestricted inequality and isolated-exception question remain open.

## A rank bound for simultaneous concentration

Write [n]={0,...,n-1}, h=k-1, and r for the k-AP free rank. Suppose n=Qm and the sites of s disjoint k-term progressions contain no others. Put R=Qr(m), alpha=hs/R. Deleting one site per label gives hs<=r(n)<=R. Consider any nonempty selection of l labels, for example a single step, an exceptional part of a step class, or a group of different steps. Its starts are free. More generally the first h points on each selected label form a free set U of size hl.

Choose pairwise coprime integers q>=2 with product D<=n, allowed to depend on this selection. Let Y be uniformly distributed on U, and J be the sum over these q of log q minus the entropy of Y mod q (natural units). Define
    L=ceil(n/D),  u=1+floor((n-L)/(2L-1)),  K_n(D)=D/r(u).
Then
    hl/R <= K_n(D) exp(-J).                                     (1)

Indeed the entropy of Y is log(hl). The residue modulo D has entropy at most the sum of the individual entropies by the Chinese remainder theorem and entropy subadditivity. Given this residue, at most r(L) choices remain, since each row is an arithmetic progression, including the shorter rounded rows. Thus hl<=D exp(-J) r(L). Place copies of a maximum free set of [L] at offsets (2L-1)i for i in a maximum k-free subset of [u]. These fit by the definition of u. For any k-AP in the union, every consecutive second difference of the low digits vanishes since it is divisible by 2L-1 and has absolute value at most 2L-2. The high digits thus form a progression, necessarily constant by freedom (reverse if necessary). The low digits now contradict freedom too. This proves R>=r(n)>=r(u)r(L), including L=1.

For labels of one step b one may compute J on the starts when D divides b, since the first h sites have identical residues. Without divisibility the same argument with starts gives (1) with an extra factor h on the right. There is no factor h per modulus. One can also use log(q/number of occupied residues) in place of each deficit. For a selected family concentrated on a prescribed subset of joint residue tuples, log(D/size of that subset) is allowed in place of J. None of these bounds relies on a model of random residues.

Since n>=D(L-1)+1, for L>=2 we have u>=(D-1)/3, and for L=1 we have u=D. Thus log K_n(D)=O_k(sqrt(log(2D))) uniformly even if m grows arbitrarily faster than D. This follows from the elementary lower bound r(u)>=u exp(-C sqrt(log(2u))) in band17. Only a lower bound is needed for r(u); it can always be replaced by a proved construction. The use of rank in (1) removes dependence of this error on n.

## What near equality excludes

Partition any selected fraction lambda>0 of the labels into families indexed by b, of relative sizes w_b within the selection. They may choose unrelated moduli. Taking logs in (1) and averaging gives
    sum w_b [J_b-log K_n(D_b)] <= H(w) + log(1/(alpha lambda)).    (2)
In particular, at Q=60 (or any Q) a uniform gap alpha<=19/20 holds for every m if at least half the labels admit a partition with average left side at least H(w)+log(40/19). This is conditional on measured concentration. The coefficient follows from alpha lambda<=19/40. It is not a proof that the condition occurs. The simpler sum form is alpha lambda<=sum K_n(D_b) exp(-J_b).

For an example of the asymptotic scope, suppose at most n^beta step values carry a fixed positive fraction lambda of labels, and for each such step b there is a divisor D_b of b, D_b>=n^tau, split into pairwise coprime factors q. Assume the product of numbers of occupied start residues over those factors is at most D_b^sigma, 0<=sigma<1. If beta<tau(1-sigma), then
    alpha <= lambda^(-1) n^(beta-tau(1-sigma)+o(1)).
In particular one can rule out polynomially many rare, polynomially repeated steps in this regime, even with different sets of admissible residues for every step. For subpolynomial D this test can still work with (2) when the dispersion entropy is small enough. It does not rule out full projections.

A useful specialization does not assume low entropy for all of the copies at once. In any sequence with alpha bounded below, fix 0<gamma<=1, 0<epsilon<gamma. All but o(s) labels whose step has multiplicity at least n^gamma have the following property, expressed here as a count of exceptions relative to s: for their step b, EVERY coprime factorization of EVERY D dividing b satisfies
    J_b <= (1-gamma+epsilon)log n.
Here J_b uses the full class of b. In fact for a violating class (1) gives l_b/s<=alpha^(-1) n^(-1+gamma-epsilon+o(1)); at most n^(1-gamma) such classes exist. Even a single class of size >=n^gamma satisfies this eventually, by hl_b<=n exp(-J_b) times the harmless rounding factor 2. The benefit of (1) over that last elementary observation is the rank-relative scale in (2), especially when D is small.

Another version concerns steps that are individually rare but still each carry at least s/F labels. Then J_b<=log(F/alpha)+O_k(sqrt(log(2D_b))). For prime sets with j factors, if log F+sqrt(log(2D_b))=o(j) and alpha is bounded below, the mean total variation distance from uniform over those primes tends to zero. Indeed the log deficit is the relative entropy from uniform, at least twice the squared total variation by grouping the positive deviations and their complement (log-sum inequality), then using the binary relative entropy's second derivative 1/(x(1-x))>=4 and continuity. Apply Cauchy-Schwarz. This is a restriction on the distribution of starts of each individual step, stronger than equidistribution of the pooled starts.

## A different rank obstruction for separated digit positions

This avoids a cost depending on the gaps between selected digit positions. Give [n] a mixed radix representation with place sizes whose product is n (a larger interval may instead be treated separately). Select any j digit positions of radix 169, even separated by arbitrarily many free digits. Let
    A = {2 sum_{i=0}^3 e_i 3^i : e_i in {0,1}}.
There are 16 elements, all even, between 0 and 80, and no nonconstant triple by ternary digits without carry. Fix a particular word in the j positions. If V is any k-free set in the fiber of this word, freely replacing the word in V by every member of A^j produces a k-free set of size 16^j |V|.

Indeed take any three consecutive sites of a putative k-AP and any selected digit with place value P. The second difference of the components below P is a multiple of P of absolute value <2P, so after division its carry is 0 or ±1. The selected digit second difference plus carry vanishes modulo 169 and has magnitude at most 161. It is thus zero as an integer. Parity forces zero carry. By freedom of A the digit is constant on the triple, hence on the progression. All selected digits are constant. Undoing the replacement is a common translation on these points, contradicting freedom of V. All sites stay within [n] including the top digit.

Consequently, in the first h points per label of ANY induced matching every specified word occurs at most r(n)/16^j times. For any fraction lambda of labels partitioned into groups, suppose group i uses at most B_i words on j_i selected positions, measured over the first h points per label. Even the mixed radix representation may depend on the group. Then
    alpha lambda <= sum_i B_i / 16^j_i.                          (3)
For starts only, multiply the right side by h. This estimate includes arbitrary steps and occupancies of the other digits.

For example at Q=60, for ALL m, if half or more of the labels are in at most (4/3)^j groups with at most 9^j words each on j selected positions, j>=3, then alpha<=2(3/4)^j<=27/32. This is an additional hypothesis on structure and existence of the digit representations; no argument forces it from multiplicities alone. For a growing number of groups the advantage comes from j also growing.

This also excludes the repeat17 tensor as a rank competitor without using its artificial padding. Take its natural host n=3 W 13^d with arbitrary lower digit width W. Use j=floor(d/2) pairs of base-13 digits as radix 169 digits. Across all sites there are at most 2 times 9^j words (two alphabets). Thus even if the lower fibers are changed arbitrarily, any induced matching supported there has hs/r(n)<=2(9/16)^j. More generally any subset supported there with a matching covering all its sites in a residue restriction has the same obstruction if that restriction is itself induced in that host. The union of all tensor matchings is not induced. For that union take a free subfamily of sites, e.g. its two exterior bands, which contain no triple since every triple traverses all three bands. Their size is 2/3 of the total and they use only 9^j words. Thus |B|/r(n)<=1.5(9/16)^j, regardless of the size of its free low set. The same argument works with the 169 positions separated and all unselected digits unrestricted for free subsets. It also works in a larger host with the same points by monotonicity of r.

## At an isolated cutoff

Assume joint17 including optimizer size b, X=log N, T comparable to HX, and nearly saturated prime budget as in repeat17. Set a=4(k-1)+1. For any fixed 0<gamma<1/a, all but o(e) edges have step c with at least N^gamma occurrences and product D of its distinct prime divisors up to T satisfying log D=(1-o(1))X. This follows from the support bound N^(1-u+o(1)) outside o(e) edges for gamma<u<1/a from joint17, and the nonnegative log deficits summing to o(Xe). These statements concern step counts in the original optimizer.

For such a c let X_c be a uniform random start of an edge with that step. CRT counting alone gives
    sum_{p|D} H(X_c mod p) >= gamma X - log ceil(N/D) >= (gamma-o(1))X.
In particular for any 0<delta<gamma at least ((gamma-delta)/(1-delta)-o(1))X of prime log weight has entropy at least delta log p. This follows by bounding the remaining normalized entropies by delta, the others by one. These primes have at least p^delta occupied residues. This does not specify which band of primes carries that weight.

For steps with multiplicity at least b/F, a sharper conclusion holds if log F=o(X/log X), for example any fixed power of log N. With X_c as above, the sum of marginal log deficits is at most log(2NF/b)=O_k(sqrt(X))+log(2F), by b>=r(N) and D<=N. For steps with log D~X, the weighted mean total variation from uniform with weights log p over p|D is o(1), since log T=O(log X) and the weighted mean square is at most (log T)/(2 log D) times the total deficit. Thus even directions rare by a polylogarithmic factor must be broadly distributed across their own prime rows. The argument does not give that conclusion for multiplication counts N^gamma with gamma bounded strictly below one.

Under the same cutoff an alternative use of (3) can avoid assuming the whole optimizer is induced. In [T/4,T/2] choose a good prime as in repeat17. Its trimmed matching has (1/k+o(1))b labels, one induced matching per residue, and b=N^(1-o(1)). Normalize the rows separately. In each row the first h points per internal label are free. If conditions of (3) hold in every row with sum B_i/16^j_i<=c<1 covering the entire matching, summed over rows this gives
    (f+o(1))b <= c R(p) = (cf+o(1))b,   f=(k-1)/k,
a contradiction. Even a fixed fraction of the total row rank subject to such a restriction suffices, using the trivial bound in other rows. One may pad each row to the same length n'=ceil(N/p) when using a radix model for that length, as p r(n')-R(p)<=p=o(b). Further padding to any integer (1+o(1))N/p is allowed by the locally uniform rank profile of joint17 at N/(n'T), with n' now denoting the padded length. Thus divisibility of the exact rounded lengths is not necessary. These are exclusions of specified structured cases only.

## Counterexample to forced modular bias from repetitions and the size exponent

Fix k and 0<gamma<1. For a parameter d tending to infinity put a=2^d, B=2ka, W=3k B^d. Take the largest squared-norm shell A of d digits in [a] in base B. In the high coordinate use labels jW+(j+1)x for x in A and 0<=j<k, as in dispersion17. These are induced: consecutive second differences force the band indices to form a progression since twice the low bound k B^d is below W. They are constant or traverse all bands. In either case equality of the low parts is digitwise without carry, with the middle vector a positive weighted average of its neighbors. Equal norm forces equality; thus only an original label can occur.

Put t=ceil(2^(gamma d^2/(1-gamma))), let R be a maximum triple-free subset of [t], and take
    L=2^ceil(d^(3/2)) lcm(1,...,d),  P=2L^3,  V=2Pt.
For each high coordinate y replace it by
    Vy + P r + z + 2L z^2,   r in R, 0<=z<L.
Use the same r,z across a label. The low component z+2Lz^2 lies in [P]. In any triple, reducing first modulo V makes the low part P r+z+2Lz^2 have second difference zero since its magnitude of second difference is <2Pt=V. Reducing next modulo 2L forces the z second difference to vanish. After division by 2L the second difference of the squares vanishes modulo L^2, but its magnitude could initially be as large as 2(L-1)^2. Since the z values already form a progression the difference of squares is twice the squared gap, at most (L-1)^2/2. Hence z is constant. The r values form a progression and are constant by freedom. This proves inducedness (and disjointness follows by decoding digits). No carry assumption modulo P was used.

In n=60 d k W V sites there are |A| distinct steps V(W+x), each repeated exactly L|R| times. Every such class has exactly uniform starts modulo L and every divisor, including all fixed moduli eventually. In particular this family defeats an assertion that repetition forces measurable residue bias at these moduli. All spans are o(n). We have log_2 |A|=d^2+O_k(d) by pigeonholing the at most 1+d a^2 possible norms, log_2 L=d^(3/2)+O(d log d), and log_2 |R|=log_2 t+O_k(d) by the elementary lower bound. Thus s=n^(1-o(1)), the number of steps is n^(1-gamma+o(1)) and their multiplicity is n^(gamma+o(1)). Yet s/r(n) tends to zero since s/n<=1/L^2 and r(n)/n>=exp(-O_k(d)). This is not a counterexample to the desired gap or a claim of unbiasedness at every divisor of each step.

## Remaining obligation

No argument above forces the CRT or digit restrictions in a general near-extremal matching. The counterexample only addresses substitutes for near-extremal rank. In particular the uniform fixed-Q inequality, unrestricted isolated cutoff and all-length result remain open. No independent mathematical or formal review has been performed.
