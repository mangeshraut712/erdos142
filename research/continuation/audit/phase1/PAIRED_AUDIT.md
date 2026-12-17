# Audit and optimization of the paired frequency proof

14 December 2026 UTC. Inputs were P/notes/paired-slots.md at c37b1edf1e175fa6803c28ca339da3857b1a148880d2581924e43c1444334078, P/audit/sparse/spectral_bridge.tex at 85333a8720528431d6441272c4e890f4ea979272d7cd3638cd2f8ea2eea813a6, and spectrum_energy.tex at 3b4355486932ab0bd4bf8f3026109fa3dff02aed5f95a72b11e2b92e4eb4d195 in the sparse directory.

## Verdict on the cycle of size comparable to N

For t=2 the steps 3 to 5 hold, including the coefficient 3 in the entropy inequality. The facts needed from steps 1 and 2 can be arranged without pointwise information truncation. I detail them to make all conditioning conventions explicit. For the proof below, the costs actually improve by taking fractional tilts and retaining local entropy throughout.

Write M=|Γ_a|, M'=|Γ_b| and b=2(1+ε)a with 0<ε≤1/4. All entropies in the next paragraphs use counting measure on the finite cycle. Restrict first to 2N≤P≤8N or change constants for fixed comparison factors. For t=2 the probability of the good event X+V∈Γ_b for independent uniform X,V on Γ_a is at least exp(−d) with d=2a+log(2/ε), including a=0. Let K=J+d, so b=O(K). The log ratio for the conditioned joint law of (X,X+V) against independent uniforms on Γ_a and Γ_b is at most log(M'/M)+d.

Choose V uniform among v∈Γ_a where T_v={x∈Γ_a:x+v∈Γ_b} has size at least M exp(−d)/2. This set of v has size at least M exp(−d)/2 since the good event has probability at least exp(−d). The weighted inequality (se:weighted) with h=1_{T_v}, w=1_{T_v−T_v}+δ and δ down to zero implies

    |T_v−T_v| ≥ (N/P) exp(−C_k(J+a)) |T_v|² ≥ M² exp(−C_k K).

Given V=v, choose a uniform difference from this support and one ordered representative Z=(X,X') for each difference. This gives a density ≤ exp(C_k K) relative to the product of the three uniforms on Γ_a. D=X−X' has conditional atom bound exp(C_k K)/M². Restrict Z to points whose probability is at least 1/(2M²). The retained mass is at least 1/2. After renormalization the marginal atom bound for D deteriorates by at most a factor two. For every retained z, the posterior law of V has density ≤ exp(C_k K) relative to the uniform on Γ_a. For every posterior value both X+V and X'+V lie in Γ_b. We do not need either conditional marginal of the chosen pair to be uniform.

In step 3, conditional independence of n pairs from this posterior gives density ≤ exp(O_k(nK)) against the product of 2n original uniform laws on Γ_a. After any further conditional tilt with log density bounded by R, the information between D and D+B_i is at most 2 log(M'/M)+O_k(R+nK) by comparing the transformed tuple (X,X',X+A_i,X'+A_i') against the four uniforms on Γ_a, Γ_a, Γ_b, Γ_b. Indeed the map is invertible and the ratio of cardinalities is (M'/M)². Passing to differences cannot increase mutual information. This argument also works with total relative entropy in place of a log density bound. The density bound is not required leaf by leaf if one only seeks the original note's estimate.

In step 4 the characteristic of B=A−A' is real and nonnegative. For φ=|μ̂|², E φ(B)≥exp(−4b) follows by Cauchy–Schwarz as in the note. The repeated unit tilts preserve the required symmetry. For the hard cutoff, the bad event at any node implies the whole product of all the φ terms is at most the chosen cutoff, since all other factors are ≤1. Thus a single bound on the total normalizer suffices. One need not sum costs over all leaves. More precisely the optimization below removes the hard cutoff.

In step 5 put W=D+U+V, where U and V are the two child sums. Conditional (sb:info) with its slot set to −D and supporting variable U gives

    Δ_I ≤ 2I(D;U|W)+2I(D;D+U|W)+error.

Here Δ_I=H(D|W) and i_I=I(D;W). There are exact identities

    I(D;U|W)   = i_right−i_I + I(D;U|D+V),
    I(D;D+U|W) = i_left−i_I  + I(D;V|D+U).

Indeed (U,W) and (U,D+V) determine one another, as do (D+U,W) and (D+U,V). Each last term is bounded by the multi-information of (D,U,V), for example I(D;U|D+V)≤I((D,V);U). Substitution of i_I=H(D)−Δ_I yields exactly

    3 Δ_I ≥ 2 Δ_left+2 Δ_right−error.

Consequently the average child Δ is at most 3/4 the parent Δ plus an additive cost. The sign of the rearrangement is important. At the root Δ≤H(D). At each leaf Δ≥H(D)−2 log(M'/M)−error. Hence (1−(3/4)^r) H(D)≤2 log(M'/M)+error. The original note's coefficient for m(b) at t=2 is precisely 1/(2−(3/4)^r), after using H(D)≥2 log M−O_k(K).

## Stronger bound via fractional tilts

The following refinement gives an exponent 1/log_2(4/3)=2.4094… on log(2+L) with no extra logarithmic factors. It applies directly on the finite cycles above.

Tilt the law of each subtree at height h=0,…,r by φ(B_I)^{λ_h} with λ_h=(3/4)^{r−h}. Work throughout conditionally on z. Products are taken over the complete binary tree of n=2^r leaves. Let m_h denote the pretilt expectation of φ for its root sum, t_h the posttilt expectation, and Z_h the normalizer E φ^{λ_h}. The child law before merging is its own fully tilted construction. The leaf estimate gives m_0≥exp(−4b). All the tilted sum laws are symmetric, as the tilt is even. The characteristic of the tilted child is therefore real. It need not be nonnegative. Averaging its square against μ*reflect(μ) gives m_h≥t_{h−1}². Positive association of increasing functions of one real variable gives t_h≥m_h. Since E φ^{1+λ_h}≥m_h^{1+λ_h}, setting y_h=−log m_h, x_h=−log t_h, z_h=−log Z_h gives

    z_h ≤ (1+λ_h) y_h − x_h,     y_h ≤ 2 x_{h−1} for h>0,     0≤x_h≤y_h≤4b·2^h.

The full conditional normalizer Z is the product of Z_h to the power n/2^h. Summing the last inequalities telescopes the x terms and gives

    −log Z ≤ n·4b (1+∑ λ_h) ≤ 20nb.

Crucially this also controls the weighted expected spectral costs. If Π denotes the fully tilted conditional joint law and Π₀ the original posterior product, then

    KL(Π||Π₀) + ∑_{I} λ_{h(I)} E_Π[−log φ(B_I)] = −log Z.

Hence both terms on the left are O(nb). No further restriction of the law is needed.

Tree automorphisms preserve Π and act transitively on nodes of each fixed height. Thus each height-h node has E[−log φ(B_I)]≤20·2^h b/λ_h. The total conditional divergence to the 2n independent uniforms on Γ_a is O_k(nK), by the posterior density bound. Relative entropy superadditivity for a product reference on disjoint subtrees and transitivity imply that the conditional law of the leaf variables at any height-h subtree has divergence O_k(2^h K) against the corresponding original uniforms. Averaging in z and appending Z itself costs only O_k(K). This proves the needed local multi-information bound O_k(2^h K) and the stronger leaf estimate I(D;D+B_i)≤2 log(M'/M)+O_k(K).

To use (sb:info) without a hard cutoff, condition further on Λ=ceil(−log|μ̂(U)|) where U is the left child sum. The variable is finite almost surely under Π. Removing that conditioning costs at most 3H(Λ). Indeed H(D|W)≤H(D|W,Λ)+H(Λ), I(D;U|W,Λ)≤I(D;U|W) since Λ is a function of U, and I(D;U+D|W,Λ)≤I(D;U+D|W)+H(Λ). A geometric reference gives H(Λ)≤(1+EΛ)log 2. Hence total error at height h≥1 is O_k(2^h K/λ_{h−1}).

When averaging toward the leaves a cost at height h is multiplied by (3/4)^{h−1}. Therefore the combined cost is bounded by

    O_k(K)∑_{h=1}^r (3/2)^h / λ_{h−1} = O_k((3/2)^r K)

because (3/2)·(3/4)>1. We obtain

    m(a) ≤ m(2(1+ε)a)/(2−(3/4)^r)
             + C_k(3/2)^r (J+a+log(2/ε)).

Here m(a)=log|Γ_a| again.

## Endpoint iteration

Take j=ceil(log_2(2+L)), ε_i=(i+2)^{−2}, and r_i minimal nonnegative with (4/3)^{r_i}≥min(i²,j), for i=1,…,j. One may instead require r_i≥1. Since ∑ (3/4)^{r_i} is bounded absolutely, every prefix product of the recurrence coefficients is O(2^{−i}). Likewise the thresholds at step i are O(2^i a). The terms in J+log(2/ε_i) have a convergent geometrically weighted sum O_k(J) since (3/2)^{r_i} grows at most polynomially in i. The terms in a have total cost at most

    C_k a j·j^{log_{4/3}(3/2)} = C_k a j^{1/log_2(4/3)}.

The terminal Parseval bound is L+O_k(J)+O(2^j a). The level estimate is thus

    m(a) ≤ C_k [J + a (log(2+L))^{1/log_2(4/3)}].

Integration as in spectral_bridge gives the corresponding moment and pointwise bounds once the number of slots is at least a sufficiently large constant times that log power, plus exp(C_k J) for pointwise inversion under the character gap.

## Other ambient groups

For integer-valued input supported in [0,N), the integral of |μ̂|^{2t} is exactly the return probability for t positive and t negative independent slots. It is no larger than the return probability modulo 2N+1. Thus the moment estimate transfers with unchanged constants. Invertible affine changes preserve Haar moments and mixtures follow by convexity or Hölder. For P much larger than N, a simple comparison to the integer return probability loses a factor O(t) from counting possible multiples of P and using maximality of the zero lag. A separate argument would be needed to remove that factor in a common-constant moment statement for all such P. The preceding proof uses counting entropy on cycles with P comparable to N.
