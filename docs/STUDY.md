# A study of progression-free sets

[Overview](../README.md) · [Working papers and code](../output/erdos142_dec13/README.md) · [Corrections to the 21 papers](audits/REVIEW_21.md) · [Review guide](PEER_REVIEW_GUIDE.md)

## What would count as an answer?

For fixed $k\ge3$, write $\rho_k(N)=r_k(N)/N$ and $E_k(N)=\log(1/\rho_k(N))$. Logs are natural unless stated otherwise. Constructing a large set gives an **upper** bound on $E_k$. Proving that all large sets contain progressions gives a **lower** bound on $E_k$.

This change of variables makes the precision requirement visible. If a prediction $F_k(N)$ differs from $E_k(N)$ by one, the prediction $N\exp(-F_k(N))$ can miss the true maximum by a factor of $e$. An equivalent requires additive error $o(1)$ in the logarithm. Even matching the leading powers below would leave more work.

## Three terms, viewed from both sides

The following are claims of the December 13 working papers. They have different proof obligations. No independent peer review or priority determination is implied.

### Constructing a large set

The [envelope paper, sections 2–10](../output/pdf/envelopes.pdf) proposes, for all sufficiently large $N$,

$$
E_3(N)\le \sqrt{8\log(10^6/560674)}\,\sqrt{\log N}.
$$

The coefficient is approximately 2.151494. The construction starts with regions in products of circles. A convexity inequality controls triples even when addition wraps around a circle. A volume estimate and a transfer to integers then give the claimed size.

One can review a numerical step in isolation. The [witness](../output/erdos142_dec13/envelope/witness.json) records 40 updates on profiles of shape $201\times3002$. Its three node margins are 571, 677 and 954. The [Python](../output/erdos142_dec13/envelope/lower.py) and [C++](../output/erdos142_dec13/envelope/lower.cpp) programs independently evaluate the recurrence. Agreement leaves the geometric hypotheses and the interpolation losses between nodes to check on paper. Compare the [earlier construction](../output/erdos142_continuation/family.tex) at rate 0.560583.

### Forcing a progression

The [restricted grid paper, Theorem 1](../output/pdf/powers.pdf) proposes a lower bound on $E_3(N)$. Its first two factors give, for some absolute $c>0$ and sufficiently large $N$,

$$
E_3(N)\ge c\left(\frac{\log N}{\log\log N}\right)^{1/4}
\left(\frac{\log\log N}{\log\log\log N}\right)^{1/16}.
$$

The full statement uses a finite product of iterated logarithms. The proof invokes [convolution bounds](../output/pdf/concentration.pdf) at order eight and a separate order-two interval estimate. Review how changing a probability law affects both averages, then check that the restrictions on the common step survive induction. The [finite tests](../output/erdos142_dec13/check_powers.py) examine selected inequalities and examples. The gap between the quarter power and the square root remains.

## What happens on doubling?

Splitting $[1,2N]$ into two intervals gives $r_k(2N)\le2r_k(N)$. Define the loss $D(N)=1-r_k(2N)/(2r_k(N))$. For three terms we have $D(4)=1/3$ from $r_3(4)=3$ and $r_3(8)=4$. This example shows why averaging across scales can hide an individual loss.

The [window paper](../output/pdf/window.pdf) reduces convergence $D(N)\to0$ to finding a small loss in **every** sufficiently late interval $[s,Ls]$, with $L=2/\lambda$ and $\lambda^2(\lambda-1)=1$, $\lambda>1$. Here $L\approx1.36466$. The reduction has a [finite computation](../output/erdos142_dec13/check_window.py). The existence of such small losses at all late scales remains open. For context see the [earlier density-drop argument](../output/erdos142_density_drops/drops.pdf).

## Varying the length

The [encoding paper](../output/pdf/encoding.pdf) first fixes $k$, sets $n=\lceil\log_2 k\rceil$ where the logarithm is base two, and proposes

$$
\limsup_{N\to\infty}\frac{E_k(N)}{(\log N)^{1/n}}\le C(\log k)^3.
$$

This is a construction bound. The threshold in $N$ may depend on $k$. A separate [ratio paper](../output/pdf/ratios.pdf) uses the integer estimate specified in [Raghavan, Theorem 1.4](https://arxiv.org/abs/2603.27045v3). It distinguishes a length chosen for each starting scale from a single length between 3 and 64 that works on arbitrarily late intervals. Neither quantifier proves convergence of $r_k(N)/r_{k+1}(N)$ to zero along all integers. The version with upper endpoint 16 additionally requires the restricted grid claim above.

## Estimating the maximum from small sets

The [follow-up working note](../output/erdos142_sparse_counts/small_sets.pdf) studies how early one can stop counting free subsets. Its estimate uses counts at sizes asymptotically smaller than the maximum. The proposed relative error tends to zero along a common set of logarithmic density one, which can still miss infinitely many lengths. Section 7 gives a rule for selecting lengths using only the counts. The [gap analysis and verification record](../output/erdos142_sparse_counts/README.md) explains the remaining all-length condition and the scope of the three Lean checks.

## How to read the older record

- [December 11 correction](audits/LOCAL_TARGET_20261211.md) explains the earlier logarithmic target. The [spectral](audits/CR26_CANONICAL_CEILING_20261211.md) and [geometric](audits/GEOMETRY_20261211.md) audits supersede the November closure claims.
- The [December 12 manuscript](../output/pdf/official142_offline.pdf) and [equation ledger](../CURRENT_STATUS.md) preserve earlier constants and intermediate steps. The [continuation volume](../output/erdos142_continuation/research.pdf) collects subsequent constructions and obstructions.
- The [reciprocal-sum note](../output/pdf/reciprocal.pdf) treats a related problem. The [Lean audit](../output/erdos142_dec13/lean/README.md) applies [external theorems](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/lean/OAI/Combinatorics/Progressions/Results/Conclusions.lean) to specific deductions. It gives no formal certification of the analytic bounds above.
