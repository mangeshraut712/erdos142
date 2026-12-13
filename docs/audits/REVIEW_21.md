# Mathematical review of the 21 working papers

**13 December 2026** · [Papers and PDFs](../../output/erdos142_dec13/README.md) · [Study guide](../STUDY.md) · [Reproduction](../../VERIFYING.md)

This internal, model-assisted review compares the papers with [the initial release](https://github.com/mangeshraut712/erdos142/tree/bc8cbd9e9c67074851b36ba74ba5c07fc73dd2c8/output/erdos142_dec13). We checked the proof steps, how each paper uses earlier results, and whether the programs test the numerical claims. The repairs preserve the proposed leading estimates. Several intermediate statements needed weaker conclusions or extra hypotheses. Independent mathematical review remains necessary.

**The main question remains open in this work.** There is still a gap between the construction and the upper estimate. Neither convergence of the doubling loss at every scale nor a full limit for a fixed adjacent pair of progression lengths follows from these papers.

## Where the corrections matter

| Detailed review | Papers covered | Main correction |
| --- | --- | --- |
| [Constructions](REVIEW_CONSTRUCTIONS.md) | Convex envelopes, three lifts, encoding, repeated boxes, equal digit counts | The two window lengths can differ after removing a gap. The lower bound survives. The added strip needs the same boundary discard. |
| [Convolution and grids](REVIEW_GRIDS.md) | Convolution bounds, restricted steps, common shifts, two sites | The averaging interval reaches below half the starting width. The actual density gain after removing the background is at least $S/64$. This meets the target because $S\ge64T$. |
| [Moments and shifts](REVIEW_MOMENTS.md) | Positive moments, masks, converse, increasing a moment, two costs, overlap limit | Keep the outer shell fixed while shrinking the inner width parameter. Check the ambient mass and the local probability laws after rounding. |
| [Remaining six papers](#deletion-doubling-counting-ratios-and-sums) | Midpoint deletion, prescribed errors, counting, successive lengths, density windows, reciprocal sums | Reverse the walk potential and distinguish disjointness between triples from distinctness inside a triple. |

## Deletion, doubling, counting, ratios and sums

### [Midpoint deletions](../../output/erdos142_dec13/deletion.tex)

In §1 take the three sites $0,1,2$. The optimal expected numbers of jumps are $0,1,0$, so the midpoint defect of the value function is $-2$. More generally one can prescribe a first jump of length $h$ and then optimize separately at the endpoints. This yields

$$
2V(y)-V(y-h)-V(y+h)\ge 2.
$$

Thus $f=\max V-V$ is the bounded potential required by the labeling argument. The finite-horizon square estimate justifies taking the supremum. In §2 the extra rank needed for the convolution argument is $O(X^3\log X)$. Section 5 rules out a first crossing of half the rank cap by applying the same count to a partial run. The volume argument uses §10, equation (17), of the restricted grid paper. We also checked that the likelihood calculation conditions on the actual label and that the positive transition bound is needed only after the first observation.

### [Prescribed signed errors](../../output/erdos142_dec13/prescribe.tex)

In §1 let $n=2$, $E=\{0,1\}$, $q=1$ and $\delta=1/4$. The doubling hypothesis holds with equality. The image progression $(0,1,2)$ projects to $(0,0,1)$ and the other progression projects to $(0,1,1)$. Both have absolute error one. Neither has three distinct sites. The extraction guarantees disjointness **between** triples. The construction in §§3–6 independently gives the stronger signed matching by separating the source classes. We checked the two-digit comparison, the odd-modulus lift, the three distance ranges and the finite list search in §7.

### [Counting free sets](../../output/erdos142_dec13/counting.tex)

The formula for the error in §2 needs $Q>1$ before taking a fractional power of its logarithm. For the rounded lower endpoint use $t=\sqrt N$. In §4 each prime contributes at most one edge through a fixed pair. Distinct primes divide the same nonzero coordinate difference, so their **product** is at most $N$. Prime powers add no extra copies. In §8 the logarithm of the number of containers divided by $pH$ is bounded by a constant times $(Ju)^{-1/(k-1)}$, which tends to zero since $Ju\ge\sqrt J$. The common logarithmic-density conclusion is already in [Yang, Theorem 5.2](https://arxiv.org/pdf/2611.39808#page=21).

### [Successive lengths](../../output/erdos142_dec13/ratios.tex)

The small ratio is $r_k/r_{k+1}=e^{-g_k}$. The negation of the lower bound $G_d\ge1$ in §4 requires a strict inequality at a bad point. The contact examples in §5 choose suitable endpoint constants. They test which exponents follow from the hypotheses alone. They are numerical sequences, with no construction of progression-free sets attaining their behavior. The 64 endpoint uses the integer estimate in [Raghavan, version 3, Theorem 1.4](https://arxiv.org/pdf/2603.27045v3#page=2). The proposed improvement to 16 depends on the restricted grid paper.

### [Density windows](../../output/erdos142_dec13/window.tex)

In §2 a closed last cell covers a right endpoint on a mesh boundary. At an integer the fractional part wraps to zero. The first range in (9) is nonempty even at the smallest indices because $(A+5)^2(A+1-B)>B^3$. Both programs now require every statistic of (12), including the minimum margin 697. The rational price test checks the exact maximum $233720000/170703229$ in (3) and the power 498 used in §5. The sequence in Theorem 2 need only obey numerical inequalities. The gap between the two window thresholds remains.

### [Reciprocal sums](../../output/erdos142_dec13/reciprocal.tex)

In §3 splitting the interval into lengths $2\cdot3^j-2$, $3^j$ and $2$ gives the lower estimate for the prefix used to show sharpness. Factor four is sharp for the prescribed support. The optimal unrestricted factor remains open here. In §5 a crossing cannot have two initial terms in the prefix when $R>2$, since the next term would be at most $2b$. The covering arc has length below one for all sufficiently large $R$. The [formal audit](../../output/erdos142_dec13/lean/README.md) distinguishes recorded kernel checks from the remaining arguments on paper.

## Reproduce and challenge the review

Run the [paper suite](../../output/erdos142_dec13/README.md#replay-the-finite-checks) with assertions enabled. It includes four new regression programs.

- [Construction boundaries](../../output/erdos142_dec13/check_review_constructions.py) reads the cut tables and checks transitions and rectangle bounds.
- [Grid inputs](../../output/erdos142_dec13/check_review_grids.py) tests regularity, conditioning, moment transfer and divisibility.
- [Moment identities](../../output/erdos142_dec13/check_review_moments.py) tests finite-degree failures, erasures and nested widths.
- [Auxiliary examples](../../output/erdos142_dec13/check_review_auxiliary.py) solves the walk equations over the rationals for all 511 nonempty subsets of nine sites, tests the projection example, and checks all choices of the first three blocks for lengths three through six against small prefix extrema.

These checks can refute specific assertions. Passing them leaves the estimates for arbitrary dimensions, scales and recursive depths dependent on their written proofs. For an independent review, report the first unsupported implication using the [review guide](../PEER_REVIEW_GUIDE.md).
