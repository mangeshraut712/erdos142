## What shared residue incidences rule out

**Finite theorem.** Let $F$ be a maximum free subset of $[N]$, $m=|F|$, $\delta=m/N$. For integers $Q,\ell\ge1$ with $4Q\ell<N$ put
$$
 D=(r_k(\ell)-\delta\ell)_+,\qquad
 E=\max_{\ell\le t<2\ell}(r_k(t)-\delta t)_+ .
$$
Then
$$
 \boxed{(m-4Q\ell)_+\big(1-r_k(Q)/Q\big)\le ND+\ell(Q+1)E.}
$$

**Proof.** Fix an occupied site $x$ at least $2Q\ell$ places from the ends. The indices $1\le q\le Q$ for which $x+q\ell\in F$ are free, since an index progression would give an actual progression in $F$. Thus at least $Q-r_k(Q)$ translates are missing for each such $x$.

Fix $q$ and consider consecutive windows of length $\ell$ in each row modulo $q$. If $x+q\ell$ is missing, moving the window starting at $x$ forward one position loses one point. The new window is at least one below rank. Distinct starting sites charge distinct windows at this stride.

To count the deficits, partition each row with a prefix of length $\ell+a$, full middle windows, and a suffix of length between $\ell$ and $2\ell-1$. As $a$ runs from $0$ through $\ell-1$, every charged window occurs exactly once. In one partition with $z$ middle windows the two ends in each row exceed their combined density allowance by at most $2E$. The total middle deficit is at most $zD+2qE$ since the whole set has density $\delta$. Sum over all phases using $z\le N/\ell$, then over $q$, and divide by $Q$. This proves the inequality. [AJ.1](ERDOS_142.md#aj-shared-sites-in-sliding-residue-windows) also gives the correction terms for a set containing progressions, retaining the same original sites across strides.

**Consequence for the AI model.** Before ramp $i$, take $N=2^{i^2-1}$, $A=2^{i^2-i}$ and $\alpha=2^{-(i-4)/32}$. The model prescribes $r_3(t)=\lceil\alpha t\rceil$ at $N$ and throughout $[A,4A]$. The rounding argument in AJ.2 finds $\ell\in[A,2A]$ with $D\le\alpha/4$, while $E\le1$. Use $Q=9$ and $r_3(9)\le6$ from three disjoint triples. The theorem forces $\alpha N\le264\ell$, contradicting $\alpha N/\ell\to\infty$. Thus these exact large-length rank prescriptions cannot occur for actual progression-free sets.

**Why the exceptional blocks remain possible under this test.** B1 requires no exact rounded plateau. In AJ.3, raising the artificial ranks by at most two sites preserves the model's fixed excess and selected blocks while making $ND\ge m$ in the free-set inequality. This modified numerical profile has no claimed realization by actual sets. The argument eliminates the original profile but does not exclude an unbounded B1 sequence.

