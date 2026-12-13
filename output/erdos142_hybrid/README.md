# Erdős 142 · Tower construction and suffix estimates

[Latest papers](../erdos142_dec13/README.md) · [Study guide](../../docs/STUDY.md)

**13 December 2026 · Partial results.** This run produced a stronger three-term construction and a test for exceptional density drops using one fixed set. The asymptotic formula requested in problem 142 remains unproved, even for three terms. No external submission or award claim was made.

## A stronger lower bound

[Proof, eight pages](tower.pdf) · [LaTeX](tower.tex) · [Sources and scope](sources.md)

For all sufficiently large integers $N$, the construction gives
$$
 r_3(N)\ \ge\ N\exp\left(-\sqrt{8\log(200000/112103)}\sqrt{\log N}\right).
$$
The natural-log coefficient is between 2.15202095 and 2.152021. The [earlier local estimate T71](../../docs/manuscript/official142_contact_transport.tex) used 2.2022129624. In base two the new coefficient is between 2.58484059 and 2.584841, compared with the 2.5856858564 entry for Kawane v5 in the [public comparison](https://teorth.github.io/optimizationproblems/constants/4c.html). This is a comparison with a reported value. Priority and external acceptance remain unverified.

**How the gain arises.** Remove a narrow strip from the low part of a torus construction. The deletion lets us insert a larger region in a different part of the same auxiliary set. Several linear constraints bound the new region, and a finite sum of convex functions checks every modular midpoint. Use that auxiliary set only where the recursion requires a potential. The two other sets still forbid a specific wrap around the circle.

**Why the finite computation suffices.** Two integer programs compute profiles on 1,200,000 cells each. After 60 iterations, the minimum next-step increases for the two profiles and the auxiliary mass are 3,006, 3,534 and 8,359. Direct inequalities at that step certify the bound regardless of convergence. The spare margin allows the induction rate to increase from 0.560515 to 0.56051501, with at least 380 units left after all losses. The strict difference absorbs the lower-order error when passing to ordinary integers. The result is asymptotic and the proof gives no useful numerical threshold for $N$.

## A test for a fixed drop in density

[Proof, eight pages](suffix.pdf) · [LaTeX](suffix.tex) · [Earlier probability definitions](../erdos142_density_drops/README.md)

For fixed $k\ge3$ let $A$ maximize $W_t(A)=\sum_{a\in A}t/((t+a)(t+a+1))$ over free subsets of the nonnegative integers and put $V(t)=W_t(A)$. Form the union of the prefix up to cut $i$ with a copy of the entire set translated by $i$. Let $B_t(A)$ be the supremum of the relative weight gains over these cuts. The union may contain progressions.

Sections 6–8 prove that $r_k(2n)/(2r_k(n))\to1$ is equivalent to finding a maximizer with vanishing $B_t(A)$ at some scale in every sufficiently large window $[s,Ks]$ of one fixed ratio $K>1$. A fixed drop forces gains throughout a window. At each such scale the same optimizer and a fixed prefix force many long crossing progressions for every shift in a whole interval. Along an infinite sequence of drops, all but a vanishing fraction of these shifts permit the selections to have distinct source sites even within each progression.

**First missing step.** The selections may differ from shift to shift. A contradiction must show that such families cannot coexist, or obtain small $B_t(A)$ another way. Equation (9) alone would need control of $V(t/2)/V(t)$, which is part of the difficulty. The proposed super-square-root propagation in the [research prompt](../../AUTONOMOUS_RESUME_PROMPT.md) was not established. The weighted argument uses the exact mean of a change-of-scale probability kernel.

## Other results and limitations

- [Moment positivity, nine pages](moments.pdf) and [LaTeX](moments.tex) give a fractional model for three terms. For each fixed local consistency size $C\ge3$, degree-two positivity on arbitrarily many sites and ordered substitutions can coexist with a leading logarithmic loss equivalent to the true one and $\liminf R(2n)/(2R(n))\le0.91$. Here $R$ is the relaxed maximum. The given fifth moments fail at degree three. The proof does not exclude other extensions. Under arbitrary conjunction substitutions, degree-one positivity already forces all finite laws.
- [Upper-bound audit](upper.md) reviews [K11–K17](../tex/forecast.tex). It reduces the cumulative number of axes but the marked axes still dominate. The local argument retains $\log(N/r_3(N))\gg(\log N/\log\log N)^{1/4}$. Its stronger version assumes control of small-penalty stages which has not been proved. This run did not independently re-establish every earlier theorem on which the upper estimate depends.
- For $k\ge4$ the construction gives $r_k(N)\ge r_3(N)$ by inclusion. For $k\ge5$ the [existing higher-order construction P2](../../docs/manuscript/official142_products.tex) has a better power of $\log N$ in the loss. Only the density reductions here work for each $k$ without discarding the extra terms. A full solution would determine $\log(N/r_k(N))$ to additive $o(1)$ for every fixed $k$. Even the density limit would leave this separate task.

## Reproduce locally

Run from the repository root. The replay uses Python with NumPy and a C++17 compiler supporting signed 128-bit integers and the undefined behavior sanitizer. This run used Python 3.14.10, NumPy 2.5.4 and Apple Clang 21.0.0. No network is needed.

~~~sh
set -eu
python3 verification/update_checkpoint_hashes.py --check
(cd output/erdos142_prefix_review && shasum -a 256 -c SHA256SUMS)
(cd output/erdos142_density_drops && shasum -a 256 -c SHA256SUMS)
(cd output/erdos142_hybrid && shasum -a 256 -c SHA256SUMS)
PYTHON=.venv/bin/python sh output/erdos142_hybrid/verify_all.sh
~~~

| Verification | Scope |
| --- | --- |
| [Python](verify_tower.py) and [C++](replay.cpp) | Recompute the full inward-rounded recurrence and compare [Python](tower_checks.json) and [C++](replay.json) outputs to their saved values. The [negative control](negative_control.json) at 0.560520 fails this schedule. This does not bound all possible witnesses. |
| [Margin check](check_run.py) | Cross-check the two datasets and verify the claimed margin, starting values, induction rate and both logarithmic coefficients by [rational enclosures](run_checks.json). A positive difference alone would not certify the stated margin. |
| [Geometry](check_geometry.py) | [1,305 cases](geometry_checks.json) of placements and wraps using exact linear elimination. This checks the implications on enlarged regions. Convexity and exponential domination are proved in the note. |
| [Change of scale](check_suffix.py) and [copy argument](check_copy.py) | [5,880 basis tests](suffix_checks.json), [1,715 further basis tests](copy_checks.json), 12,222 defect checks and 3,484 repeated-source encodings. |
| [Moment checks](check_positive.py) | [Finite tests](positive_checks.json) of the algebra and positivity. The infinite statements rely on the proof. |
| [Upper-bound audit](upper.md) | 48 numerical checks of the proposed schedule. The conditional estimate still requires a mathematical hypothesis. |

The [replay script](verify_all.sh) runs these checks in a temporary directory. The previous checkpoint's 1,227 tracked hashes and both prior output manifests passed. Hashes establish integrity only. The earlier density scripts, including the 7,840,800-case certificate, also replayed successfully.

Independent Astra 6.3 Ultra reviews checked the proof arguments and numerical margins. The programs and reviews are local checks. There has been no external peer review or formal verification of these manuscripts. PDFs were rendered offline with KaTeX and Chromium and visually inspected. Native TeX compilation was unavailable. The original checkpoint and Git index were preserved.
