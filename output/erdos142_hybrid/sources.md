# Public inputs and their scope

This register records the hybrid review on 13 December 2026. It separates public estimates from the arguments proved in this folder. No public numerical certificate is an input to the proof of [the construction](tower.tex).

## Problem and normalization

The supplied screenshot and the indexed statement of [Erdős problem 142](https://www.erdosproblems.com/142) ask for an asymptotic formula for the maximum size $r_k(N)$ of a set in $[1,N]$ free of nonconstant $k$-term progressions. Direct access to the problem page was restricted in this run. We use $r_k(N)/f_k(N)\to1$ with $f_k$ independently specified for each fixed $k\ge3$. Translation to $[0,N)$ is exact. The screenshot's separate reciprocal-sum reference plays no part in these tests.

Write $C_2$ for the coefficient in the lower estimate $N\,2^{-(C_2+o(1))\sqrt{\log_2 N}}$ for $r_3(N)$. Its natural-log coefficient is $C_2\sqrt{\log 2}$. A smaller coefficient gives a stronger asymptotic lower bound. The table below concerns this coefficient alone.

## Lower bounds and numerical comparisons

| Public material | Claim and relevant hypotheses | Role in this run |
| --- | --- | --- |
| [C. Elsholtz and A. Roth, v1, 30 November 2026](https://arxiv.org/abs/2611.40206v1), [paper](https://arxiv.org/pdf/2611.40206v1) | Theorems 1.1–1.2 give a tower rate near $0.554993$ and $C_2<2.60685$ for integer intervals. Definition 3.4, Theorem 3.5, Remark 3.6(b) and Section 6 describe the construction, slope variation and potential argument. | Motivates tracking the volumes of slices and using a potential. Our real representatives have period four. We reprove the lifting and transfer for those representatives, including equal endpoints. The finite-group estimate is a different conclusion. |
| A. LaVerdi, proof at c46e51b, 6 December 2026 (source unavailable, archived reference `https://raw.githubusercontent.com/alexanderlvdi/baku-verified-results/c46e51b3626e2715a30a9e473239b3e1e921883b/17-behrend-apex-notch-25857/PROOF_COMPLETE.md`) | Sections 2–6 describe an auxiliary tower with affine cuts and an added region. The stated witness uses $\lambda=0.56029258$ and gives $C_2\le2.5857265253$. | Motivates the second block and the distinction between block and unrestricted outputs. Our modification trades a deleted strip for an enlarged region controlled by several lines. We did not rely on this author's code or numerical assertion. |
| [R. R. Kawane, public summary and review of the 6 December submission](https://www.erdosproblemaday.com/submission/62wqsn) | The review discusses Theorems 1A and 1B, variable slopes and shifted pivots. It flags the earlier notched claim as unverified. | Motivates variable cuts. Our argument never requires the modified output to satisfy the positive-wrap exclusion of a block. |
| [Optimization Problems, Behrend constant, entry Kaw2026](https://teorth.github.io/optimizationproblems/constants/4c.html), [Kawane v5, 12 December 2026](https://doi.org/10.5281/zenodo.25133048) | The catalog reports a depth-four construction at $\lambda=0.56030279$ and $C_2\le2.5856858564$, marked pending independent replay. | A numerical benchmark only. The v5 deposit could not be inspected directly, so the recorded result here is from the catalog. The early review above concerns a different version. |

The coefficient proved in the local note falls below these reported numbers. The comparison concerns asymptotic constants. No assertion of priority, optimality or current record follows. We did not verify other authors' certificates. No correction found in the material examined affects the self-contained geometry in this folder.

## Upper bounds and scale regularity

- [R. Raghavan, Improved Bounds for 3-Progressions, v3, 15 May 2026](https://arxiv.org/abs/2603.27045v3), [Theorem 1.4](https://arxiv.org/pdf/2603.27045v3). For three-term-free sets in $[1,N]$ the stated estimate is $r_3(N)\le N\exp(-c(\log N)^{1/6}/\log\log N)$ with an absolute $c>0$ for sufficiently large $N$. This is a public comparison for the upper-bound work. It is not used in the new lower bound.
- [OpenAI, Quasipolynomial Bounds for Arithmetic Progressions, 23 September 2026, PDF](https://mathcommunity.github.io/oai-math-revised/papers/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/paper.pdf). Theorem 1.1 states $r_k(N)\le C_kN\exp(-c_k(\log N)^{\epsilon_k})$ for every fixed $k\ge3$, with positive constants depending on $k$. Corollary 1.2 is separate. The [review page](https://mathcommunity.github.io/oai-math-revised/papers/Quasipolynomial-Bounds-for-Arithmetic-Progressions-September-23-2026/) notes differences in formalization scope. We treat the displayed quantitative estimate as a paper statement. No step here needs its correctness.
- The public search on regularity across lengths did not yield a proof used here of $r_3(2n)/(2r_3(n))\to1$. The two preceding estimates alone do not compare neighboring scales to relative error. [The change-of-scale note](suffix.tex) derives its own inequalities for actual sets. [The moment note](moments.tex) uses the local [density-drop work](../erdos142_density_drops/drops.tex) and the qualitative decay argument from the [local upper-bound manuscript](../../docs/manuscript/official142_upper.tex). The fractional example concerns a relaxation.

The public review used public problem terms and existing publication links. Unpublished material, candidate constants and proof files were kept local.
