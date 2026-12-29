## A lower bound on qualifying prime weight

**Conditional result.** Fix the same $t,\eta$ for all primes. Write $W$ for their qualifying log weight. A single shorter length $n\ge2$ suffices if, writing $Q=N/n$, we can prove
$$
 (1+\epsilon)Q C_{v/t}(n)<C_v(N)-\eta\Delta
$$
for some $1\le v\le H$ and fixed $0<\epsilon<1$, with $Q$ sufficiently large relative to $t\log N/\eta$. More precisely, as $Q\to\infty$,
$$
 W\ge\left[\epsilon\left(1+\sum_{j=1}^{\lfloor1/\epsilon\rfloor}\frac1j\right)+o(1)\right]Q.
$$

**Proof.** Split each residue row into at most $\lceil Q/p\rceil$ pieces of length at most $n$. Ignoring edges between pieces gives a row sum at most $p\lceil Q/p\rceil C_{v/t}(n)$. All primes up to $\epsilon Q$ qualify. So do those in each interval $(Q/j,(1+\epsilon)Q/j]$ for the indicated $j$. These ranges are disjoint. Summing their log weights by the prime number theorem gives the bound. See [AN.1](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) for the finite form and the precise contradiction threshold.

**Why B1 has not supplied this witness.** At $v=t=H$ the test needs an upper bound on the shorter free density. At smaller $t$ it needs an upper bound on the shorter score. B1's density gains alone supply neither.

**A stronger obstruction.** [AN.2–AN.3](ERDOS_142.md#an-how-one-short-interval-can-supply-many-primes) construct a numerical triples model with the B1 excess and minimizer. Each option has integer counts $a_s$ by step, decreasing in $s$. At every subdivision the child counts at step $s$ sum to at most the parent count at step $qs$, and the child sizes cover the parent size. Thus for cost $e=\sum_s a_s$ the internal cost satisfies $e_q=\sum_s a_{qs}\le e/q$. Whenever $q\ge t$, the row score at $v/t$ is at least the parent score at $v$. Every qualifying prime is below $t$, so $W=O(t)$, far below the required weight. The model allows slack when subdividing. It does not realize the rows as restrictions of a common set. **The proof for genuine B1 sequences remains open.**

