# Private working proof — combining exceptional multipliers

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. This is a partial result for triples. The proof uses adaptive Fourier tests, so it does not assert that all the frequencies are large for the original unweighted set.

## Amplification

Write [n]={0,...,n-1}. Let U be a set of z sites, e its number of increasing nonconstant triples, mu the uniform probability on U, nu the uniform probability on [n]. Set rho=z/n. Assume
    n (z+2e)/z^3 -> 0.                                            (A)
For an induced matching of s triples, z=3s, e=s. At fixed Q, n=Qm, a positive lower bound on 2s/(Q r_3(m)) ensures (A) by the elementary sphere construction in band17. The same argument covers the optimizer under joint17, since e<=Hz/3 with polylogarithmic H and z=n^(1-o(1)).

For every fixed 0<epsilon<1, sufficiently far along (A) there is a list of O_epsilon(rho^(-2)) binary tests. Each asks whether a x modulo p lies in a circular interval, with p any prime between 2n and 4n, and a nonzero. A union S of cells of their joint partition satisfies
    mu(S)>1-epsilon,    nu(S)<epsilon.                            (1)
More precisely mu(S complement)+nu(S)<epsilon. The list is common to all sites. Its construction is adaptive, and the number of possible cells can be exponential in the list length.

Here is a proof. For a current partition, on each cell C take mass w_C=min(mu(C),nu(C)) from both sides, proportionally to each conditional distribution. Use zero on empty cells. The resulting nonnegative functions f<=mu, g<=nu have common mass w=sum w_C. If w>=epsilon, the normalized count of ordered progressions in g satisfies
    sum_{x+z'=2y} g(x)g(y)g(z') >= c_epsilon/n.
Indeed the set g>=epsilon/(2n) has at least epsilon n/2 sites. It contains Omega_epsilon(n^2) increasing triples: fix L such that every subset of [L] of density at least epsilon/4 has a triple (qualitative Roth theorem). For every stride from 1 through floor(epsilon n/(16L)), the length-L windows have at least 3 epsilon n L/8 incidences with that set, by discarding at most 2(L-1) times the stride boundary sites. Thus at least epsilon n/8 windows per stride contain a triple. A given triple occurs in at most L^2 windows by the first two positions. This proves the bound with a constant independent of the partition. The corresponding sum for f is at most (z+2e)/z^3. All sums here include constant triples.

For h=f,g write F_h(a)=sum_x h(x) exp(2 pi i a x/p). Orthogonality gives the ordered sum as p^(-1) sum_a F_h(a)^2 F_h(-2a) with no wrap. Telescoping the three factors, Cauchy-Schwarz and Parseval give the absolute count difference at most
    max_a |F_f(a)-F_g(a)| (1/z + 1/sqrt(zn) + 1/n).
Indeed the squared norms of f,g are at most 1/z,1/n respectively. The zero coefficient difference vanishes. Under (A), for large n some nonzero a has difference at least b=c_epsilon rho/6. Rotate to make this difference real positive. By integrating the superlevel indicators of the rotated cosine over [-1,1], there is a circular interval test E with f(E)-g(E)>=b/2. This is a new exceptional multiplier for the current residual distributions, possibly a reused frequency with a different cut.

Let H=sum_C sqrt(mu(C)nu(C)), initially one. Split all cells by E. For conditional E-probabilities u,v the loss in H on C is
    sqrt(mu(C)nu(C)) [1-sqrt(uv)-sqrt((1-u)(1-v))].
The bracket is at least (u-v)^2/2, by applying Cauchy-Schwarz to the difference of the two binary probability vectors factored into sums and differences of square roots. Therefore the total loss is at least
    (1/2) sum w_C (u-v)^2 >= (f(E)-g(E))^2/(2w) >= b^2/8.
Cells of zero weight cost zero. Since H>=0, the process stops in at most floor(8/b^2) splits. When w<epsilon choose S to be the cells with mu(C)>nu(C). The sum of the two errors is w. This proves (1). No independence of frequencies or bins is assumed.

For an explicit finite version stopping at w<9/10, assume n>=2 and n(z+2e)/z^3<=1/10. The count for nu is at least 1/(2n) by direct summation. Replacing nu by g costs at most 3(1-w)/n by telescoping since fixing a site in any role leaves at most n choices for the two others. Thus the count difference is at least 1/(10n). Use b=rho/30 and at most 7200/rho^2 tests. This gives TV>1/10, not (1) for small epsilon at finite n.

## Link to rank, and missing condition

Put h=2, alpha=2s/(Q r_3(m)), n=Qm. Suppose S meets at least fraction 1-epsilon of the sites. If U intersect S is covered by J arithmetic progressions in [n], each of length at most m, assign every covered site to just one row. Each row can be made free by deleting one site per whole assigned label. This leaves at least (2/3)|U intersect S| sites in total (or use all covered sites). Consequently
    alpha <= J / ((1-epsilon)Q).                                 (2)
For Q=60 and epsilon=1/20, J<=54 would give alpha<=18/19. Small cardinality of S alone does not give this cover.

For the isolated joint17 cutoff, in each of its nearly saturated normalized rows from force17, take the row length n and use (1). One cannot substitute r(n)~Q r(n/Q) at the bottom of the flat range. To use Q=60 choose the good primes q instead in a compact band 0<q/T<f/60, f=2/3, trimming as in joint17. Pad each row to 60m with m=ceil(N/(60q)). Then 60 q r(m)~f|B| by joint17 at N/m, and 2 sum s_i~f|B| for the trimmed counts. Each 2s_i<=60 r(m), hence alpha_i=1-o(1) in all but o(q) rows. The amplification applies separately there. A cover with the displayed parameters on a positive fraction would contradict this. No such cover is proved, and these cutoff hypotheses are not known to follow from a general exceptional length.

## An actual obstruction to the proposed cover

For each fixed Q>=2 there are induced matchings with arbitrarily large n=Qm and alpha tending to 1/5 for which EVERY arithmetic progression of length at most m meets at most (1+o(1))|U|/Q sites. Hence any S containing at least 1-epsilon of the matching sites requires at least (1-epsilon-o(1))Q such rows, even if S was chosen using all the tests. This remains true for steps divisible by any prescribed fixed integer, with a vanishing span fraction. This example does not approach alpha=1.

Take b a fixed multiple of 2 lcm(1,...,6Q) and of any prescribed divisor. Choose t tending to infinity so that
    r(5bt)=(1-o(1))5b r(t).
This is possible by iterating on powers of 5b: a fixed deficit eventually would give a power loss, contrary to the elementary sphere bound. Partitioning [5bt] into equal blocks gives r(jt)~j r(t) for each divisor j of 5b by the two inequalities r(5bt)<= (5b/j)r(jt) <=5b r(t).

Let A be a maximum free set in [bt]. Write its members as bx+y with 0<=y<b. Every residue y has at most r(t) sites, hence (1-o(1))r(t) uniformly as b is fixed. Use y<b/2 only and place the triples
    b(5x+i)+y,   i=0,1,2.
This is the digit construction of beyond17. The second difference of y has magnitude below b and vanishes modulo b. Then the second difference of i has magnitude below 5 and vanishes modulo 5. Thus the original members of A form a progression, necessarily constant. Disjointness is immediate. There are s~b r(t)/2 labels, n=5bt, m=5bt/Q and alpha tends to 1/5.

For stride d<=6Q, d divides b/2. The intersection with a given progression of length at most m requires one residue y modulo d, so there are b/(2d) possible y values. For each y and i, the x values lie in an interval of length at most dt/Q+1 in integer sites, being spaced by 5b in the physical coordinates. We need r(ceil(dt/Q)+1)~(d/Q)r(t) for an upper bound. To secure this rounding claim choose t=Qv at the outset, taking v along powers of 5bQ with r(5bQv)~5bQ r(v). For any fixed j<=5bQ the first j blocks of length v have rank at least r(5bQv)-(5bQ-j)r(v), so r(jv)~j r(v), without requiring divisibility. The extra site costs at most one. Summing over y,i gives at most (1+o(1))3b r(t)/(2Q).

For d>6Q the length is at most ceil(n/(6Q)), and deletion in that row bounds the occupancy by (3/2)r(ceil(n/(6Q))). Here n/(6Q)=(5b/6)v is integral and the last rank is asymptotic to (5b/6)r(v). The occupancy is thus at most (5/6+o(1))|U|/Q. This proves the assertion uniformly over all rows. One may take b to infinity by a slow diagonal choice of v after b. None of this proves the same phenomenon at near equality.

Even exact extremal free sets at the flat lengths above satisfy (1) with e=0, while any such cover of 1-epsilon of their sites needs at least (1-epsilon-o(1))Q rows by the rank bound alone. An improvement must exploit additional structure of the labels or a different way of using the joint cells.

## Direct sufficient test on the chosen frequencies

For the particular Boolean union S of (1), let R_d be the number of nonempty runs of S along all stride-d residue rows of [n]. Partition those runs into pieces of length at most m, obtaining J<|S|/m+R_d for nonempty S. If the binary tests use multipliers a_i, then
    R_d <= d + sum_i ||d a_i||_p,
where ||y||_p is the least absolute residue. Indeed there are at most d initial runs. The total number of changes on the rows is at most twice the sum on the right excluding d: a circular interval changes membership at at most 2||d a_i||_p inputs under translation by d a_i and x maps injectively to a_i x. Each row has at most one more run than half its change count. Thus for Q=60, epsilon=1/20, a single stride with d+sum_i ||d a_i||_p<=52 implies J<55 and alpha<=18/19. The actual run test R_d<=52 suffices even without the frequency bound. This would be uniform in m wherever the hypothesis holds. The example above instead forces R_d>=55 eventually for every stride with these parameters, since J>=57-o(1) and |S|/m<3. Frequencies with a common short stride have not been forced.
