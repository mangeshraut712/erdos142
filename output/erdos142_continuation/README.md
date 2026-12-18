# Erdős 142 · Construction and recurrence studies · 13 December 2026

[Latest papers](../erdos142_dec13/README.md) · [Study guide](../../docs/STUDY.md)

**Partial results.** The [problem](https://www.erdosproblems.com/142) asks for an asymptotic formula for $r_k(N)$, the largest size of a subset of $[1,N]$ avoiding progressions of positive step and length $k$. Our target is $r_k(N)/f_k(N)\to1$ for an independently specified $f_k$ at every fixed $k\ge3$. Even a sharp leading term for $\log(N/r_k(N))$ could leave an unbounded multiplicative error. None of the notes proves the requested equivalent. The estimates below describe this stage of the investigation.

The [47-page PDF](research.pdf) has a [reading guide](guide.tex) and bookmarks. Each paper restarts page and equation numbers. The [upper-bound calculation](upper.md) is a separate technical note.

## Strongest conclusions

### Three terms

For all sufficiently large integers $N$ the [family construction](family.tex) gives

$$
r_3(N)\ge N\exp\left(-\sqrt{8\log(10^6/560583)}\,\sqrt{\log N}\right).
$$

Here and below $\log$ is natural unless a base is displayed. The coefficient is between $2.15179546$ and $2.151796$. In $N\,2^{-C_2\sqrt{\log_2 N}}$ the corresponding $C_2$ lies between $2.58456975$ and $2.584570$. The [preceding local proof](../erdos142_hybrid/tower.tex) had natural coefficient between $2.15202095$ and $2.152021$. A smaller coefficient constructs larger sets asymptotically. This comparison gives no practical threshold for $N$.

The new invariant tests triples across different members of a family whenever their real indices form a progression. That permits an affine dependence of a cut on the adjacent coordinate. Clipping the cut creates an additional midpoint case handled in Section 4. Sections 6–8 use exact arithmetic at the knots, curvature estimates between knots and a strict increase of the growth rate from $0.560583$ to $0.56058301$ in the induction. Section 9 uses that strict saving to absorb the rounding and initial-volume losses for large $N$.

### Every fixed length

Let $n=\lceil\log_2 k\rceil$. The [recurrence argument](lifts.tex) and [extension to general integer leading coefficients](cost.tex) give

$$
 B_k=\limsup_{N\to\infty}\frac{\log(N/r_k(N))}{(\log N)^{1/n}}
 \le \mathcal A_k,\qquad
 k^{3/8}(\log k)^{3/2}\ll\mathcal A_k\ll k^{3/8}(\log k)^2.
$$

First take $N\to\infty$ at fixed $k$. The last two comparisons concern the growth in $k$ of the **best coefficient in a specified construction**. This method uses an integer recurrence $H$ at each stage, charges $\log(\|H\|_1/2)$, requires a common recurrence of order at most $k$ for the squares of all real solutions and ends in a singleton. The lower estimate on $\mathcal A_k$ gives **no lower bound on $B_k$**. The power $1/n$ of $\log N$ stays the same.

* A short integer relation forces the real coordinate word to satisfy a recurrence. A thin restriction on the sum of squares lets us continue all coordinates for a growing number of slots. Interpolation makes the polynomial part vary slowly. A fixed multiplier, cleared denominators and small deleted gaps yield ordinary polynomial words. The final selection on the squared radii doubles the degree at each lift.
* Equal power sums give inexpensive recurrences. In the reverse direction, small coefficient sums force repeated roots of unity at many prime orders. Polarization then forces root products at distinct composite orders. This counts against the order allowed for the recurrence of squares.
* The independent [first-degree filter](filters.tex) retains a fraction $(Q/(Q+1))^d\exp(-o(d))$ before selecting radii in dimension $d$. Its first three length thresholds are 5, 9 and 13 for $Q=2,3,4$. The asymptotic family needs length $(155038/250895)Q^2+O(Q)$. The least-degree divisibility test passes for $2\le Q\le93$ and fails its positivity condition at 94. This separate construction is outside the cost class above.

The elementary coefficient in the [local digit construction, (P2)](../../docs/manuscript/official142_products.tex) is $n2^{(n-1)/2}(\log 2)^{(n-1)/n}=k^{1/2+o(1)}$. The same leading coefficient follows on converting [O’Bryant, arXiv 0811.3057v3, Corollary 1](https://arxiv.org/pdf/0811.3057v3) from base two. For fixed $k$, the power of $\log N$ multiplying the density in that corollary has logarithm $O_k(\log\log N)$, negligible on this scale. The comparison uses only its leading coefficient. The optional improvement at powers of two cites [the local parabola lemma (P3)](../../docs/manuscript/official142_parabola_digits.tex). Neither external bounds nor the optional lemma are required for the displayed inequalities.

### Exact and nearly exact weighted optimizers

The [tail replacement note](span.tex) proves an additional restriction for every $k\ge3$. With $w_t(j)=t/((t+j)(t+j+1))$, $t\ge1$, every maximizer of $\sum_{j\in A}w_t(j)$ over free sets of nonnegative integers has at least $(15/784)r_k(H)$ sites in $[H,16H)$ for each integer $H\ge t$. Among sets supported in $[0,H)$ the least cutoff $H\ge t$ needed for relative loss at most $\epsilon$ satisfies
$$
         H/t=\epsilon^{-1+o(1)}\qquad(\epsilon\downarrow0),
$$
uniformly in $k,t$. The proof replaces a tail by a reflected block, compares the remaining distant weight, and uses a separated-digit product for two lengths.

For three terms this explains a limitation of the [crossing example](shift.tex). Under the location alternatives in Section 3 of the tail note, the supremum of the normalized minimum weight for hitting a chosen disjoint family of distant triples is $\epsilon^{2+o(1)}$. This is a result about those matchings. It gives no upper estimate on the weight needed to hit all triples in the copy.

## What remains open

1. Write $\rho(n)=r_3(n)/n$. The [earlier reduction](../erdos142_density_drops/drops.tex) asks whether $D(n)=1-\rho(2n)/\rho(n)\to0$. The [crossing-triple construction](shift.tex) preserves any optimizer prefix for the weighted problem and gives actual free extensions at arbitrarily small relative loss. Every eligible early site can participate in a disjoint matching at each shift. The later sites may depend on the shift. As the tolerance tends to zero, the required span grows and the weight guarantee deteriorates. Counting such triples in near-optimizers alone cannot rule out this configuration. Exact optimality and a fixed-ratio window remain unresolved.
2. The [torus converse](reverse.tex) characterizes the best volume rate $\Lambda_k$ by finite digit tests. Equation (7) gives a sharp infimum for **certified slab masses** with a fixed finite list of measurable blocks and dimension $D\ge c\sqrt{\log N}$ for $0<c<\sqrt{2/\log(1/\Lambda_k)}$. It does not control arbitrary free sets. The one-dimensional construction in (13) encodes extremizers as inputs and cannot serve as an independent asymptotic formula.
3. The [upper-bound calculation](upper.md) changes how the number of frequencies is bounded in [the local iteration](../tex/forecast.tex). In its notation, $R_i\gg L_i^\delta$ at all large non-direct steps would yield $\log M\ll X^{4-\delta}\log X$. A further $O(X^{1-\delta})$ bound on the number of direct steps would yield exponent $4-2\delta$. Both hypotheses remain open. Many steps with bounded $R_i$ have not been excluded. The unconditional exponent in that iteration is unchanged. We did not rederive every earlier upper-bound dependency.

The first missing implication on the density route is to force a small weighted deficit at some scale in every sufficiently large **fixed-ratio** window, uniformly as the requested error decreases. The new tail estimate rules out the long empty interval in the specific extension at exact optimality. The next test is whether a matching that uses the occupied intermediate intervals can force a fixed positive loss at many shifts in one exact optimizer. Even a proof that $D(n)\to0$ would still leave $\rho(n)$ to be evaluated to relative precision.

## Research sources and scope

The [source register](../erdos142_hybrid/sources.md) records versions, hypotheses, comparisons and access limits. We used the supplied screenshot and the indexed [problem statement](https://www.erdosproblems.com/142). Direct access to that problem page was restricted. The construction draws on [Elsholtz and Roth, v1, Sections 3 and 6](https://arxiv.org/pdf/2611.40206v1), LaVerdi, revision c46e51b (source unavailable, archived reference `https://raw.githubusercontent.com/alexanderlvdi/baku-verified-results/c46e51b3626e2715a30a9e473239b3e1e921883b/17-behrend-apex-notch-25857/PROOF_COMPLETE.md`) and [Kawane’s public submission summary](https://www.erdosproblemaday.com/submission/62wqsn). The [public comparison table](https://teorth.github.io/optimizationproblems/constants/4c.html) was used for context. No external numerical witness enters the proof. There is no priority or record claim.

Public research used public terms and publication links. All draft proofs and verification work stayed local. The existing [research prompt](../../AUTONOMOUS_RESUME_PROMPT.md) and older evidence were preserved. The separate reciprocal-sum question is outside this checkpoint.

## Verification

Run from the project root with Python 3.11 or later, NumPy and a C++17 compiler supporting 128-bit integers and the undefined-behavior sanitizer. The replay uses a temporary directory and requires assertions.

~~~sh
PYTHON=.venv/bin/python sh output/erdos142_continuation/verify_all.sh
(cd output/erdos142_continuation && shasum -a 256 -c SHA256SUMS)
python3 -B verification/update_checkpoint_hashes.py --check
python3 -B verification/scripts/official142_predictive.py
python3 -B verification/scripts/official142_forecast_cost.py
~~~

| Check | What was verified locally |
| --- | --- |
| [Python](verify_family.py) and [C++](family.cpp) | Both replay all 40 updates for two $201\times3002$ profiles. The [Python output](family_checks.json) and [C++ output](family_cpp.json) agree byte for byte, with node margins $1416,2188,5282$. Changing the trial rate alone to $0.560595$ fails the required certificate with margins $-10550,-10549,-6006$. This does not exclude another witness. |
| [Error bounds](verify_limits.py) | [Exact fractions](limit_checks.json) give interpolation costs $625$ and $10375/16$, with a conservative remaining margin $1000-650-40-20-2=288$. Twenty-term logarithm bounds certify both coefficient intervals. |
| [Geometry](family_geometry.py) | [2,187 cases](geometry_checks.json) by exact linear elimination, including 16 feasible negative wraps in the enlarged test regions. The convex potential comparison is proved on paper. |
| [Lifts](lifts_check.py) and [general costs](cost_check.py) | [Polynomial tests](lifts_checks.json) cover square recurrences, grid words and optimizer chains. [Additional tests](cost_checks.json) cover 144 nonmonic continuations, 2,880 congruences, 60 prime norms and 23,928 schedule stages. |
| [Filters](filters_check.py) | [Integer checks](filters_checks.json) cover finite cyclotomic quotients, threshold values, rational constants, recursive products and modular words on four grids. |
| [Shifts](shift_check.py) and [torus converse](reverse_check.py) | [Variance, matching and assignment tests](shift_checks.json) and [digit, density-tree and separation tests](reverse_checks.json) are finite diagnostics. |
| [Tail replacement](span_check.py) | [Exact checks](span_checks.json) include 7,880 replacements, 13,330 products, 1,008 reflected weights and the scale comparisons. |
| [Upper schedule](upper_schedule.py) | [1,000 rational tests and 132 numerical cases](upper_checks.txt). These tests cannot establish either missing hypothesis. |

The [replay](verify_all.sh) passed. Independent Astra 6.3 Ultra reviews and independent implementations checked key deductions. Finite tests support the arguments at the stated parameters. Except where explicitly used as finite certificates, they do not prove the limiting assertions. There has been no formal proof-assistant verification or external peer review. The PDF was rendered offline using KaTeX and Chromium because Tectonic lacked its cached LaTeX format. All pages were inspected and the combined PDF was rerendered and compared against the individual pages.
