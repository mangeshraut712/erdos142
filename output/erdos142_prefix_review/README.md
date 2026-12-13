# Prefix estimates in the study of Erdős problem 142

[Latest papers](../erdos142_dec13/README.md) · [Study guide](../../docs/STUDY.md)

12 December 2026 · Offline working note

The full fixed-length asymptotic is unresolved here. This local folder does not establish novelty, peer review, eligibility for a prize, or a solution of the separate reciprocal-sum question. It was prepared separately from the previous 1,227-file checkpoint at Git tree `acb0c091942790d3cf702d303d1110b569ebe4cb`. No external submission is intended.

## Results and limits

- [The manuscript](prefixes.pdf) and its [LaTeX source](prefixes.tex) use one infinite set for each fixed progression length. Sections 1–4 prove that every prefix has at least one quarter of the optimal size, with sharpness on the specified support only. The estimate formed from shorter lengths has total worst relative error of order at most the square root of the number of consecutive ternary scales. This allows infinitely many exceptional scales.
- Sections 5–8 quantify the aggregate error, give a second construction with loss at most 5/k as k grows, and prove a finite three-term result. The best minimum prefix ratio through 58 is 15/19. This fraction measures the simultaneous quality of a single set. It does not measure progress toward a prize.
- Sections 9–10 give an equivalent weighted distribution test for the missing limit in (10). The limit itself has not been proved.
- Section 11 establishes a limitation of the interval method from [the earlier doubling proof](../../docs/manuscript/official142_interior_slices.tex). A combination of 45 constraints proves the lower bound 123/104 in the stated model. Integer arrays achieve equality there across 256 source lengths. The arrays need not come from real progression-free sets. Neither the true doubling factor nor the asymptotic upper and lower bounds for the three-term problem were improved by this calculation.

## Reproduce the checks

From the repository root, use the existing local environment. These commands need no network access.

```sh
cd output/erdos142_prefix_review
shasum -a 256 -c SHA256SUMS
../../.venv/bin/python -B check.py
../../.venv/bin/python -B check_grid.py
```

Compare the two JSON outputs to [the finite checks](checks.json) and [the grid check](grid_checks.json). The first script uses the standard library. The second requires NumPy. Both refuse to run with assertions disabled.

The finite verifier computes maxima by branching with exact suffix bounds. It also checks all maximizers directly up to length nine. It tests all choices of ternary blocks of lengths 1, 3 and 9 for k from 3 to 27. The independent five-length obstruction needs only five feasible witnesses. The matching construction uses exact maxima at all lengths through 58. The additional tests cover finite rotations, discarded sites, the specified family of large-k obstructions, and finite-support versions of the weighted identities. They supplement the proofs of the infinite statements.

The grid verifier reads [integer profiles](grid_profiles.json) and [rational row weights](grid_weights.txt). The weights refer to the source in the first line. Row codes m, s, p, w, c and t denote monotonicity, splitting, packing, profile windows, reflection equalities and translated slices. The verifier reconstructs their signed coefficients and checks cancellation exactly. For the other direction it evaluates the full family at the extreme allowed endpoints from (19), after bounding the values to ensure exact signed integer arithmetic. No optimization software is needed to verify either certificate.

The PDF was rendered from the LaTeX body with offline KaTeX and Chromium. The native TeX format was unavailable locally. The 11 pages were inspected after rendering. These are local mathematical and computational checks, without formal proof verification of the full manuscript.
