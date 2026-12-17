# Private checkpoint: rank gains by replacing finite groups of sites

Base 0aaefba696861328e05de3fd2b72c8e7bc3ba30d. Triples only. Internal working proof without independent or formal review. No product hypothesis in the replacement theorems. They require local configurations and do not resolve unrestricted near equality.

## Mixed second differences

Write [n]={0,...,n-1}, r(n) for the maximum size avoiding nonconstant integer triples, and
    D(A,B,C)={a-2b+c : a in A, b in B, c in C}.
Let disjoint input groups x_i+A_i lie in [n]. Suppose every nonconstant triple on their union lies in a single group. This holds, in particular, for disjoint groups of whole labels of an induced matching, or for an arbitrary partition of part of a free set. Let P_i be free and x_i+P_i lie in [n]. Assume
    D(P_i,P_j,P_k) contained in D(A_i,A_j,A_k)                    (1)
for every ordered choice of indices not all equal, including repeated indices. Then all outputs are disjoint and their union is free.

Indeed a zero second difference involving different output groups would give a zero second difference using the same groups of inputs by (1). Since the input groups are disjoint this is nonconstant, hence forbidden, even if the ordering is reversed. A collision between outputs from different groups also gives such a zero second difference by using the same output twice in one group and once in the other. Within one output group use its own freedom. In fact only containment at the value -x_i+2x_j-x_k is needed for each combination. Thus the argument need not assume any separation, shared exterior coordinates, or Cartesian product structure.

## Two repeated labels at a time

Fix any positive integer d and use any mixture of the following types (b,t):
    (1,6), (1,7), (4,1), (5,1).
A pair of labels of common step bd with starts x and x+td occupies x+d F, where F={0,b,2b,t,t+b,t+2b}. Select any family of such pairs with no label reused in an induced matching on [n]. For every chosen pair replace the six sites by x+d P, where
    P={0,1,3,7,8}.
All five sites fit because each input type reaches at least 8. P is free. For all 64 ordered triples of types the set D(F_i,F_j,F_k) contains [-16,16] in the integers. This finite inclusion, which implies (1) after multiplication by d, can be verified by the following full algorithm (the independent bit-set version is in audit.py).

    for A,B,C in all ordered triples of the four sets:
        for v from -16 through 16:
            require some a in A, b in B with v-a+2b in C

Thus r(n)>=5g for g chosen pairs. With n=Qm, s labels, alpha=2s/(Q r(m)) and theta=2g/s,
    alpha <= 4/(5 theta)                                         (2)
when theta>0, since r(n)<=Q r(m). For instance theta>=9/10 gives alpha<=8/9 at every m, in particular for Q=60. Near equality forces theta<=4/5+o(1) for every d, even allowing d to depend on n. This is a test on actual spacings between repeated steps. If every pair instead has type (1,8) or (1,9), the two sets have the same inclusion with [-20,20] and one may use {0,1,3,4,9,10}, obtaining six sites per pair. The two libraries are separate.

An attempted merger fails: the ordered types (1,8),(5,1),(1,8) miss -15 and 13 in the input second differences. A missing number alone need not break the output rule, so the tests below also search for actual mixed failures.

## Arbitrarily many different steps

Use the following five sets of offsets:
    0 1 3 9 10 12
    0 1 3 9 11 12
    0 1 3 10 12 13
    0 1 3 11 12 14
    0 1 3 11 13 14
All are free. Put P={0,1,3,4,9,10,12}. This is free and fits in every input span. For all 125 ordered triples from this library D(P,P,P) is contained in D(A,B,C). The same enumeration as above uses the actual target values a-2b+c with a,b,c in P. There is no assumption about independence of the offsets chosen in different groups.

Fix a positive d and let g be the number of disjoint six-site groups x+d A from this library contained in any free deletion of the matching (choose any two sites of each label). By (1), r(n)>=7g. For theta=6g/(2s)>0 we obtain
    alpha <= 6/(7 theta).                                        (3)
There is no step constraint at all in this version. For a test in terms of repetitions alone, take G groups of six labels, each group of a single step b whose starts are x+d A, with the same d across groups but arbitrary b and A per group. No label may be reused. Retain starts and ends. Both the starts and the ends give six-site groups, the latter translated by 2b. They are disjoint, and all belong to a free set by inducedness. Thus g=2G works and theta=6G/s. In particular at theta>=9/10, alpha<=20/21 uniformly for every m at Q=60. Only selected groups are used. No condition at all is imposed on uncovered labels, and no compatibility between the different step values is required.

For a row-wise variant partition [60m] into 60 rows of length m, for example consecutive intervals. Count only groups of whole labels inside individual rows. Use independent scales d per row in its normalized coordinates. Sum the row estimates 5g_i or 7g_i against 60 r(m). This gives the same numerical bounds for the aggregate coverage in the respective tests. In the free-deletion version the groups can likewise be chosen independently inside the rows. This flexibility does not allow mixing the distinct libraries inside one application of (1).

## Conditional isolated cutoff

Assume joint17 with k=3, f=2/3, optimizer size B0, and choose good primes p/T in a fixed compact interval inside (0,f/60). Trim to disjoint triples in each residue row and discard isolates. Their combined count S is B0/3+o(B0). Pad each normalized row to 60m with m=ceil(N/(60p)), so 60p r(m)~f B0 by the profile at N/m. This uses N/(mT)~60p/T bounded away from zero and below f. Thus 2S/(60p r(m)) tends to one. Applying the replacements per residue row (or per subblock of length m) shows that even optimal independent choices per row can pair at most (4/5+o(1))S labels in the first test and group at most (6/7+o(1))S in the six-start test. The same bounds hold in all but o(p) residue rows up to o(1) errors since their rank deficits are nonnegative and sum to o(B0). Consequently an isolated cutoff with a fixed excess of such groups in a positive fraction of the rows is excluded. Neither the cutoff nor these excesses follow from multiplicity alone.

## Why frequency alone does not supply the groups

Here is an actual family avoiding even more than the listed patterns. Fix 0<gamma<1. All its triples are labels; in fact the only triples of sites whose two gaps have sum at most 14 after division by their gcd are labels. It has n^(1-gamma+o(1)) distinct steps, each used n^(gamma+o(1)) times, all steps divisible by every fixed integer eventually, spans o(n), and s>=n exp(-O_gamma(sqrt(log n))). Nevertheless its ratio 2s/r(n) tends to zero. It is a counterexample to forcing the local patterns from these weaker conditions alone.

For positive integer d let a=2^d, B=2^(d+32), H=B^d. Let A be a largest equal squared-norm class of d digits below a, read in base B. Thus a^d/(1+d a^2)<=|A|<=a^d. With W=64H and M=3W use middle words z_j(x)=jW+(j+1)x for x in A and j=0,1,2. In increasing order a triple of distinct integers of normalized gap sum at most 14 satisfies
    u X + v Z = (u+v) Y
with u,v positive coprime, u+v<=14. The coefficients are the opposite gaps divided by their gcd. The second expression u X + v Z - (u+v)Y on the low parts of the middle words has magnitude less than 42H<W. Thus any solution in middle words projects to an exact solution in band indices. If they are not constant the three indices must be 0,1,2, forcing u=v=1. In either case the low digit equality is carry-free since 42(a-1)<B. The middle vector is a positive weighted average of the outer vectors, with weights u(j_first+1), v(j_last+1), whose sum is (u+v)(j_middle+1). Equal norm forces all vectors equal by strict convexity. Thus any nonconstant solution is precisely one original label. The same argument without band indices shows that a single digit shell has no nonconstant such solution.

Take D=max(1,floor(d sqrt(gamma/(2(1-gamma))))) and t=2^(D(D+32)). Use the analogous D-digit shell R in [t]. Let L=60 lcm(1,...,d), V=16Lt and P0=16VM. Use sites
    P0 y + V z_j(x) + r0,    y,r0 in R, x in A, j=0,1,2,
in n=P0 t. Decoding is unique. For a weighted equation as above, the low part has magnitude of the discrepancy below 14t<V so r0 is constant. The middle discrepancy after division by V is below 14M<16M. Therefore y is constant, and the middle argument applies. This proves the assertion for every normalized gap sum up to 14.

Each label has step V(W+x), repeated |R|^2 times. The total count is |A||R|^2. The estimates on the shells, log L=O(d log d) and the formulas for D and n give the stated exponents and size bound, and the span divided by n is O(1/t). No group in any of the tests can occur even after translation and dilation: each contains at least four distinct points among offsets 0 through 14, so among them some triple is not an arithmetic progression but has normalized gap sum at most 14. The same exclusion holds in normalized residue rows.

Finally, replace the middle words by any maximum free set in [M], leaving the two outer coordinates unchanged. The no-carry checks for u=v=1 give r(n)>=|R|^2 r(M). A shell with d digits below B/2 in base B gives r(M)>=(B/2)^d/(1+d(B/2)^2). Thus 2s/r(n)<=2(1+d 2^(2d+62)) 2^(-31d), which vanishes. This rank loss is checked for the example only. It does not prove the general claim.

## A finite failure of a stronger replacement

Mix two (1,8) pairs with one (5,1) pair, with scale one and starts of the three groups 0,36,59 respectively, in that order with (5,1) in the middle. Their 18 sites have precisely six triples. Replacing each group by its anchor plus {0,1,3,4,9,10} creates (3,36,69), among others. Checking just the input shapes separately would miss this failure. This does not affect (2) or (3).

## Open

A direction can be repeated polynomially often with no bounded-gap pattern of these kinds. One needs a new argument using near equality at the true rank to obtain enough compatible replacements or another gain. Neither the uniform matching inequality nor the elimination of isolated exceptions has been proved. All new material remains private.
