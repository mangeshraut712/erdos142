> **Historical prompt.** Read the [December 18 research handoff](NEXT_AUTONOMOUS_ACTION.md) first. Research is paused.

> **13 December 2026** · [Study guide](docs/STUDY.md) · [Working papers and checks](output/erdos142_dec13/README.md) · [Current checkpoint](checkpoints/AUTONOMOUS_CHECKPOINT_20261213_release.json)
>
> The material below preserves the earlier research record. Later estimates and their dependencies are described in the study guide.

# Erdős problem 142 · Research prompt for the next proof attempt

Resume from the [13 December 2026 density-drop note](output/erdos142_density_drops/drops.tex). Work as an additive combinatorics researcher. Seek a proof, actively try to refute the key new lemma, and report exactly what survives. Use Astra 6.3 Ultra for independent proof and counterexample searches when available. Start with three terms. Keep a separate argument for the full problem.

## What counts as a solution

For integers $k\ge3$ and $N\ge1$, let $r_k(N)$ be the maximum size of a subset of $\{1,\ldots,N\}$ containing no $x,x+d,\ldots,x+(k-1)d$ with integer $d>0$. For **each fixed** $k$, find a positive, independently specified function $f_k(N)$ and prove
$$
\lim_{N\to\infty}\frac{r_k(N)}{f_k(N)}=1.
$$
Exhibit a construction and an upper bound valid for every admissible set. Equivalently, determine $\log(N/r_k(N))$ to additive $o(1)$. A leading term with relative error in this logarithm may still leave an unbounded multiplicative error in $r_k$. Exclude circular formulas that repackage the original maximum. State separately any result confined to $k=3$.

## Recover the starting point

Run from the repository root. Verify the saved files before relying on them.

~~~sh
python3 verification/update_checkpoint_hashes.py --check
(cd output/erdos142_prefix_review && shasum -a 256 -c SHA256SUMS)
(cd output/erdos142_density_drops && shasum -a 256 -c SHA256SUMS)
~~~

Read [the checkpoint guide](output/erdos142_density_drops/README.md) and Sections 1, 6 and 21–24 of the note first. Check each dependency you use, including the hypotheses of any certificate. Rerun the relevant exact verifiers. Hashes establish file integrity only. The [previous prompt](history/resume_20261213/before_updates/AUTONOMOUS_RESUME_PROMPT.md) preserves older research directions.

**Research mode.** Keep the proof work and all private files local. In a user-authorized hybrid run, first consult the public Erdős problem statement, primary papers, recent preprints and corrections on quantitative Roth bounds, progression-free constructions and regularity across lengths. Search with public mathematical terms only. For each useful result record the source link, version, theorem number, hypotheses, exact bound and the step it could change. Check interval versus cyclic models and parameter dependence. Reconstruct the needed argument offline or state the external theorem used. If the run is offline, use the local archive and leave novelty and current literature status unverified. Do not upload drafts, post, push to GitHub or claim a prize.

## First objective for three terms

Write $\rho(n)=r_3(n)/n$ and $D(n)=1-\rho(2n)/\rho(n)$. Determine whether $D(n)\to0$. A proof of this limit would still leave the value of $\rho$ to determine. Two routes in the note reduce the same question to different tests.

1. **Interval route, equations (1)–(2).** Prove $\min_{s\le n\le4s/3}D(n)\to0$ for integer $s,n$. Under a contrary hypothesis $D(N_j)\ge\delta>0$ along $N_j\to\infty$, use (2) and (15) to derive simultaneous restrictions on actual near-extremizers throughout a comparable window. Identify an incompatibility forced by a single globally progression-free set. Track which disjoint triples are selected separately for each offset.
2. **Probability route, equations (28)–(34).** Let $I,J$ be independent nonnegative integers with mass $w_t(j)=t/((t+j)(t+j+1))$ for real $t>0$. Over three-term-progression-free sets $A\subseteq\mathbb Z_{\ge0}$ put
$$
V(t)=\max_A\Pr(I\in A),\qquad U(t)=\max_A\Pr(I+J\in A),\qquad G(t)=1-U(t)/V(t).
$$
The two maximizing sets may differ. Prove the following statement with **one fixed ratio**.
$$
\exists K>1\quad\forall\varepsilon>0\quad\exists S_\varepsilon\quad
\forall s\ge S_\varepsilon\quad\exists t\in[s,Ks]\quad G(t)<\varepsilon .
$$
For instance, fix $K=2$. At a drop $D(N)\ge\delta$, (31) gives $G(t)\ge\delta^2/64$ for every $t\in[\delta N/8,\delta N/4]$. Explain why a proposed estimate excludes this entire interval. The current bound $\sum_{j=1}^L G(2^j s)\le C\sqrt L$ allows the required ratio to grow as the error decreases.

## Start with a falsifiable lemma

Try to prove a stronger consequence of a bad scale. For each fixed $\eta>0$, can $G(t)\ge\eta$ force
$$
\sum_{j=1}^L G(2^jt)\ge c_\eta L^{1/2+\alpha_\eta}
$$
for all sufficiently large integers $L$ and all $t\ge T(\eta,L)$ satisfying that hypothesis, with $c_\eta,\alpha_\eta>0$ independent of $L,t$? If so, choose $L$ first to contradict (34), then take $t$ large. This is a proposed lemma. Derive the extra lower bound from arithmetic structure, without assuming the limit.

- Stress-test any proof based only on averaging against $g(t)=2^{-\operatorname{dist}(\log_2 t,\{m^2:m=1,2,\ldots\})}$. Each square contributes a bounded geometric sum, and only $O(\sqrt L)$ squares fall in an interval of length $L$. The two outside tails are bounded. Yet $g(t)\ge1/K$ on $[2^{m^2},K2^{m^2}]$ for every fixed $K>1$. Identify the precise step that excludes this behavior for $G$.
- If propagation fails, use the translated deficits $b_i(A,t)=1-\Pr(i+J\in A)/V(t)$. The identity $G(t)=\min_A\sum_i w_t(i)b_i(A,t)$ requires **the same set** for every shift. Investigate how near-optimal pieces can coexist without creating crossing triples. Quantify the cost of deletions relative to $V(t)$ and control the infinite tail. Compare against the fractional obstructions in Sections 10–15.
- One concrete test is positivity of the finite moment matrices $(\nu(S\cup T))_{|S|,|T|\le d}$ for a random indicator. Find where a fractional example fails positivity, then test whether a strengthened inequality controls the true window. State how $d$ and the number of sites scale. Excluding one example alone cannot establish a bound for all free sets.

## Continue toward the full formula

Pursue matching bounds even if the density-drop route stalls. Compare the upper-bound cost in [K11–K17](output/tex/forecast.tex) with the construction loss in [T71–T76](docs/manuscript/official142_contact_transport.tex). Isolate one loss that can be reduced, recompute its effect on the final exponent and constants, and check uniformity in $N$. If a different route gives a direct equivalent, follow it. For $k>3$, identify each place using the midpoint equation, replace it with a valid argument for length $k$ and specify the exact range proved.

## Deliver a reviewable result

Save a fresh local LaTeX note and reproducible checks in a new output folder. Preserve earlier evidence. Give definitions, lemmas, proofs, source dependencies, parameter choices, rounding and boundary cases. Have an independent reader test the weakest implication, especially the order of limits and whether different optimizers were silently interchanged. Verify every finite certificate used in a proof and explain the argument extending it to arbitrary $N$.

End with the strongest verified statement, its exact scope, and the first unproved implication if one remains. Distinguish a numerical observation, a conditional reduction, the density limit and a full equivalent. Keep the [separate reciprocal-sum question](docs/audits/RECIPROCAL_REWARD_20261212.md) and any award decision outside the mathematical success criterion.
