# Independent check of COLUMN_THRESHOLD.tex

Review at 2026-12-14 19:00 UTC (Dec 15 00:30 IST).
Checked SHA-256 96234c25696bab81ed9bea23889dfa7ef6514223a982e528cd16c370ca0c21cb.
I found no error affecting the theorem. The density test is conditional and non-circular. It is meaningful on actual lengths but is not evidence that the required failure occurs infinitely often.

## Density and normalization

With q→∞ and q/G→c finite, m=floor(N/q) tends to infinity and mq/N→1. Thus q r₃(m)/r₃(N) is exactly the ratio of the two actual interval densities times mq/N. Every low label is ≤q−1, so the image qA+S lies in the prescribed interval with no rounding loss in cardinality. Every increasing AP projects to a modular AP on S even with repeated low labels. Rectification forces zero high second difference. The absence of nonconstant high progressions makes the count exactly |A|e₃(S). Applying the score equivalence from CRITICAL_SCORE gives the displayed necessary bound for each prescribed sequence. A fixed positive limsup excess would give a score excess on these same actual lengths, and the sampling argument in CRITICAL_SCORE then gives failure at a fixed η, even if the product construction has larger cardinality. No inference from an arbitrary dense model or finite exception is used. The test is only one necessary inequality, so satisfying it proves no converse.

For l=ceil(q/2) the normalized score tends to 1−c/64. Uniform sampling with a fixed fraction p has leading normalized score p−(c/64)p³, whose optimizer is min(1,√(64/(3c))) for c>0. The crossover is c=64/3 and the inverted optimized score gives exactly the old two branches. The elementary progression-free product alone would only give q r₃(m)/r₃(N)≤q/r₃(l), which is unbounded as q grows by Roth's theorem. Thus the constant test is informative compared with this unconditional product. No conclusion here is a claim of the absence of other unconditional bounds.

## Nested intervals

At a split the two-left orientation has u,v≥0, u+2v≤z. Since z≤a≤A/2 in a parent of length A with children of length a, ordering and all other interval inequalities follow except for boundary equalities. Area z²/4 is for increasing triples and one orientation only. Counting both orientations in every parent and adding the terminal contributions gives the coefficient in ct:count. A crossing triple stays in retained outer subintervals when z≤a_j because each distance to the appropriate edge is bounded by z. Grid discrepancies O_j(l) are harmless since j is fixed after c is fixed.

The recurrence 3a_i=a_{i−1}+z_i telescopes with weights 3^{i−1}. Weighted Cauchy gives the claimed minimizing vector, with cost (w−1)²/(2K_j). The scale conversion uses l/H→c/16=1/λ and τ_j/λ=(2/3)^j/x. Direct differentiation and substitution recover w and D. At the lower and upper endpoints x=7/(6+τ_j) and x=14/(4+3τ_j), w takes the values x and x/2, respectively. The latter gives z_j=a_j. The preceding unsplit terminal length at this junction is 2a_j, and the coefficients (w−1)/K_j agree at the two levels. Thus the adjacent shapes actually agree up to endpoints. At λ=1 the j=1 value and empty shape both give D=3/4. The transition convention selects a unique j for each 0<λ<1.

For 3/4≤λ<1 the interior optimum has a₁<1/2 and strict concavity gives a strict gain. For smaller λ the derivative test reduces to the convex quadratic displayed in the text, with values −3/4−τ_j and −7−49τ_j/4 at 1 and 7/2. Both are strictly negative. The strict comparison at 3/4 therefore propagates through every transition. The claim is strict against the specific older branch, not against arbitrary shapes or all other tests. The argument optimizes a quadratic upper bound on crossing counts, and the text correctly distinguishes that from an asserted global optimum in all shapes for c>16.

## All rectified alphabets

Integer translation by minus the minimum preserves the rectification property and places 0 in S. With 0 as center no two nonzero opposite residues are possible, even if equal. In odd modulus let U be the transversal of nonzero inversion pairs, f its indicator and s=(q−1)/2. Direct expansion gives the sharper identities

    B_y = s − D_y − f(2y)
    R_{−y}−R_y = −1+f(−y)+f(y/2)+1_{y=0}
    T(U)=s(s+1)/2−|{x∈U: 2x∈U}|.

Hence B_y+2R_y≤2s+1=q by the complementary inequality in the manuscript. The actual deletion cost at y∈U is smaller by two because the constant triple was charged three times. When S includes zero, the number of deletions from U to S without zero is d+1/2. Restoring zero cannot decrease T.

For even q, repeated endpoints exclude both sites of every antipodal pair. When 4 divides q the transversal has q/4 representatives of each parity. For q=4a+2 there are 2a nonzero even residues, all paired by inversion. There are 2a odd residues apart from the excluded q/2. Thus the translated S has at most a+1 even and a odd members. A balanced completion to exactly these two counts is possible since every remaining pair offers both parities. The map y↦2y on this transversal is bijective onto the even residues. Counting endpoints of equal parity gives T(U)=s₀²+s₁², and counting possible middle sites gives R_y=s_{y mod 2}. Again no triple with coincident positions other than the constant occurs, because the antipodal pair is forbidden. Thus each deletion costs at most q−1. These estimates also handle q=2 and small alphabets. The correction d(q/(2H)−1) is bounded above by o(q) at c=16 from either side and by O(1) when c<16. The statement remains valid for c=0.

## Reproduction

Run from this directory

    ./local.sh column_audit.py | cmp - column_audit_expected.json

This is a separate increasing-representative enumeration with a branch mask for wrapped continuations. It checks 454071 odd and 119640 even nonempty normalized rectified sets up to q=31. Separate complete transversals give 18434 odd and 25784 even exact deletion tests. SymPy verifies seven rational identities and the rational comparison is tested at 615 level/transition samples. A failed test is not suppressed. Finite experiments do not replace the proof of the limiting statement.
