# 14 December 2026, 18:40 UTC

For rows of arbitrary correlated finite-group variables, each coordinate walking rapidly on its own, one can force a simultaneous pointwise lower bound in a product of odd abelian groups by independently signing entire blocks columnwise. The first column can be kept positive. If each column across a single fresh block has entropy deficit at most δ, write D_{j,t} for the expected entropy deficit on the first j columns after t blocks, conditioning on the signs. The recurrence is

    D_{j,t} ≤ D_{j−1,t} + D_{j,t−1}/2 + δ/2.

Indeed let S and X be the old and fresh j-th column sums, and W the prefix of the new row sum on the first j−1 columns. The pair S±X is jointly equivalent to S,X by odd order. Averaging the conditional entropy given W bounds it below by H(S,X | W)/2. The joint entropy of W,S,X is at least the entropy of the old j-column sum plus H(X), since conditional on S,X the old prefix is translated by independent noise. This proves the recurrence. Consequently

    D_{j,t} ≤ (2^j−1)δ + 2^-t binom(t+j−1,j−1) d log P.

Two disjoint copies and TV give pointwise lower for all target vectors. For first-contact edges apply this with the actual sites as coordinates, preserving the complete row dependence and permitting arbitrary positive fractions of the rows. The signs differ between columns and generally break the progression relation. For k=3, signing only the step at the midpoint does preserve it. The same proof then needs mixing of the step, or pays its entropy growth when only conditional control of the center is asked for.

A separate Fourier proof gives exponential suppression of every mixed mode with nonzero midpoint frequency for signed steps. If ν is the law of center C and signed step D, then |ν̂(ξ,t)|²≤(1+|μ̂_C(2ξ)|)/2 by real signs and Cauchy. Also Σ |ν̂|^(2m+2) ≤ (P/R) Σ|μ̂_C|^(2m), where R is the number of distinct oriented edges divided by the number of centers. Apply Parseval first on the horizontal direction with vertical phase twist, then spend the final two powers on the conditional vertical transform averaged in absolute value. This yields joint exponential synchronization with the vertical law, with error on scale 1/(P R).

These are consequences for long sums. No conclusion at the one-edge count is claimed.
