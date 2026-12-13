# Erdős 142 · Exceptional density drops

[Latest papers](../erdos142_dec13/README.md) · [Study guide](../../docs/STUDY.md)

13 December 2026 · Working paper

**Status.** We have a wider interval criterion and a second criterion using probabilities. Whether exceptional drops disappear for three terms remains unresolved. The full asymptotic formula, an improvement of the unrestricted upper or lower asymptotic bound, and prize eligibility are all unestablished.

The [proof](drops.pdf) and [LaTeX source](drops.tex) continue the [prefix checkpoint](../erdos142_prefix_review/README.md). Each claim below refers to an equation in this proof. Earlier project files are unchanged. This is a local mathematical review with exact computational checks. No outside literature or novelty check, formal verification, or publication was undertaken.

## What changed

For fixed k ≥ 3 let r(n) count the largest possible size of a subset of [0,n) containing no nonconstant k-term arithmetic progression. Write D(n) = 1 − r(2n)/(2r(n)). A small D means doubling the length preserves almost all the density.

- **Sections 1–6.** To prove D(n) → 0 it suffices to find one n with D(n) → 0 in each integer window [s,4s/3] as s grows. Previously [D148](../../docs/manuscript/official142_short_windows.tex) required ratios strictly below √5 − 1. Equations (1)–(2) quantify how a loss at N forces an entire interval of losses at comparable lengths. Equation (15) applies [the digit argument](../../docs/manuscript/official142_radix_defects.tex) to every nearly optimal three-term set at each such length.
- **Sections 7–15.** A numerical sequence shows why splitting and product inequalities alone fail above ratio 726/527. Two fractional constructions explain the difficulty of using only local probability laws. One can match the leading logarithmic loss while retaining doubling losses of at least 0.09 in the limit superior. These examples do not disprove the conjectured limit for r. The construction uses the local [parity proof](../../docs/manuscript/official142_upper.tex) that r₃(n)/n tends to zero.
- **Sections 16–20.** For probability weights wₜ(j) = t / ((t+j)(t+j+1)), let V(t) be the largest probability of hitting a free set. The upper error in comparing r(n)/n to V(t) is at most 2 log(2) t/n in relative units. Sections 19–20 show that the leading coefficient is sharp within the specified class of nonnegative combinations of tests along arithmetic progressions.
- **Sections 21–24.** Let U(t) be the largest probability of hitting a free set with the sum of two independent draws, allowing the maximizing set to change. Write G(t) = 1 − U(t)/V(t). A drop D(N) ≥ δ forces G(t) ≥ δt/(8N) throughout 0 < t ≤ δN/4. Equation (32) gives an equivalent test for the desired limit. Equation (33) bounds both infinite optima at six small scales with the full tail included. Equation (34) controls the sum of G over any J consecutive doublings by a constant times √J, uniformly in the starting scale.

## Remaining proof obligation

For **one fixed K > 1** prove that the infimum of G(t) over s ≤ t ≤ Ks tends to zero as s tends to infinity. The bound (34) only guarantees an arbitrarily small error when K may grow with the requested accuracy. This distinction allows widely separated drops. Even a proof of their disappearance leaves the slowly varying density to evaluate to relative error for the full problem.

## Reproduce locally

Run from this folder with Python 3.10 or later. All Python verifiers use the standard library. Each refuses to run with assertions disabled. The optional generator requires C++17.

~~~sh
set -eu
shasum -a 256 -c SHA256SUMS
work=$(mktemp -d)
python3 -B verify.py > "$work/checks.json"
cmp checks.json "$work/checks.json"
python3 -B check_clusters.py
python3 -B rigidity.py
python3 -B check_affine.py > "$work/affine_checks.json"
cmp affine_checks.json "$work/affine_checks.json"
python3 -B check_moments.py > "$work/moment_checks.json"
cmp moment_checks.json "$work/moment_checks.json"
python3 -B check_probabilities.py > "$work/probability_checks.json"
cmp probability_checks.json "$work/probability_checks.json"
c++ -O3 -std=c++17 generate.cpp -o "$work/generate"
"$work/generate" > "$work/weights.txt"
cmp weights.txt "$work/weights.txt"
~~~

| Check | Scope |
| --- | --- |
| [Integer certificate](checks.json) | [verify.py](verify.py) recomputes 7,840,800 cases from [43,560 weights](weights.txt). The minimum strict margin is 79,432. The proof uses this inequality directly, independently of convergence of the [generator](generate.cpp). |
| [Covering cases](check_clusters.py) and [rigidity](rigidity.py) | Exact rational inequalities for the four rows in Section 8 and all normalized nine-term images in Section 11. |
| [Affine tests](affine_checks.json) | [check_affine.py](check_affine.py) checks 144 primal and dual systems, including 58,800 signed rays, at lengths 1 through 24. |
| [Translated moments](moment_checks.json) | [check_moments.py](check_moments.py) exhausts sets in four finite intervals through length 15, including 143,220 doubling comparisons and 38,292 instances of the stronger bias bound. These finite optima use zero extension. |
| [Infinite enclosures](probability_checks.json) | [check_probabilities.py](check_probabilities.py) searches exactly through length 64, checks explicit extensions through site 511, and bounds the infinite remainder. The JSON records the witnesses. |

The PDF was rendered locally using KaTeX and Chromium with network requests blocked. All 24 pages were visually checked. A native TeX build was unavailable in this environment.
