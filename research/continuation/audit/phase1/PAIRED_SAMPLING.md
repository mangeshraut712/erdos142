# Sampling extension for the paired-slot argument

This supersedes the last paragraph of PAIRED_AUDIT.md on the scope of the ambient groups. All the same powers and constants in the moment estimate can be retained for the integers and every P≥2N−1.

First handle a single base law supported in [0,N). The moment conclusion then holds for each translated invertible dilation by Haar invariance. Finite mixtures preserve the moment bound by convexity and different input laws by Hölder, with total variation approximation for countable mixtures. After obtaining a moment bound at s it is automatic that N |Γ_a|≤exp(O_k(J)+2sa) for each such law or mixture.

Let Ω be the full dual, identified with the circle or the P-point cyclic subgroup. Use N≥2. For integer input put δ=1/(2N). For cyclic input let δ=max(1,floor(P/(2N)))/P. In either case δ≥1/(4N) and δ≤1/(2N−1). Put

    M(a) = max_θ |Γ_a ∩ (θ + {jδ : 0≤j<N})|,    m(a)=log M(a)

with ordinary counting in the intersection. There are N distinct points on each such progression, with circle separation ≥1/(4N). The maximum exists because the cardinality takes only finitely many integer values and 0∈Γ_a. Averaging θ over Haar gives N|Γ_a|≤M(a). Differences of two points of the same progression lie in the centered progression of length 2N−1 and hence can be covered by two progressions of length N. A sum of k differences lies in at most 2k+1 such progressions, including in the event of coincidences modulo one.

## A finite testing inequality

For any set T of frequency points separated in the circle by at least 1/(4N), and any complex coefficients a_ξ,

    ∑_{s=0}^{2N−2} |∑_{ξ∈T} a_ξ e(sξ)|² ≤ (4+8π)N ∑_{ξ∈T}|a_ξ|².

Indeed for a polynomial G(t)=∑_{s=0}^{2N−2} b_s e(st), take disjoint arcs of length 1/(4N) about the sample points. On each arc bound the value |G(ξ)|² by its average plus the integral of 2|G G'|. Parseval and Cauchy–Schwarz give ∑ |G(ξ)|² ≤ (4+8π)N ∑|b_s|². Duality gives the displayed form. In particular M(a)≤(4+8π)exp(L+J+2a) by the atom bound when the samples lie in Γ_a.

Apply the proof of (se:weighted) with h supported on a finite separated T⊂Γ_b and all frequency sums using counting measure. Its physical sumset is inside [0,2N−2], with no wrap by P≥2N−1. Replace the Parseval bound for G_d(s) with the finite testing inequality just proved. In the sum over η for G_d, the points form a subset of T for each d and therefore remain separated. The factor N from the finite testing inequality cancels the N from physical expansion. The result is

    exp(−C_k(J+b))(∑ h)^4 ≤ (∑ w) ∑_{ξ,η∈T} h(ξ)²h(η)² / w(ξ−η).

All weights can be confined to T−T or any larger finite set. Thus |T−T| ≥ exp(−C_k(J+b)) |T|², and the same argument as in (sb:op) gives its counting-measure form ∑_v |∑_ξ f(ξ)g(ξ−v)|^4 ≤ exp(C_k(J+b)) ||f||_2^4 ||g||_2^4 when f is supported on T and g has arbitrary finite support. For the translation argument include only the finitely many differences where the convolution is nonzero and extend weights by zero away from all needed differences. Use a positive epsilon just on the finite union of the needed differences.

Consequently (sb:info) holds with ordinary Shannon entropy when its supporting variable U lies in Γ_b and in a single such length-N progression. For a union of M_0 such progressions, condition on the index of the first one containing U and remove this label at cost at most 3 log M_0 by the same chain rule as for the spectral level label. Merging the progression and spectral labels gives total error at most O_k(J+E[−log|μhat(U)|]+log M_0).

## Input and posterior

Take Λ realizing M(a) on one maximizing progression. Take X and V independently uniform on Λ and −Λ respectively. The same Jensen argument applies without reflection symmetry of Λ. Align phases on Λ and expand one copy of the resulting polynomial against its complex conjugate. The mean of |μhat(X+V)| is at least exp(−2a). Thus the good event X+V∈Γ_b has probability at least exp(−d) for b,d in PAIRED_AUDIT.md.

The chosen T_v⊂Λ is separated. The preceding weighted estimate gives the required |T_v−T_v| bound uniformly. In the joint entropy estimate for X+A_i and X'+A'_i, each output lies in Γ_b in a union of two length-N progressions, so each uniform reference needs cardinality at most 2M(b). For an internal node of height h, its left subtree sum U consists of 2^{h−1} differences of points of −Λ. It therefore uses at most 2^h+1 progressions. Its additional entropy cost is O(h+1), absorbed in the O_k(2^h K) term. Everything else in the finite conditional argument goes through with the same estimates. All entropy and conditional distributions here have finite support even on the circle.

## Transfer

The bound m(a)≤C_k(J+a(log(2+L))^{1/log_2(4/3)}) now applies to the sampled count. Since N|Γ_a|≤M(a), integration gives the moment estimate. Apply the preliminary invariance, convexity, Hölder and Chebyshev steps to obtain all the asserted ambient groups and classes of laws. The character gap for uniform pointwise mixing remains a separate hypothesis.
