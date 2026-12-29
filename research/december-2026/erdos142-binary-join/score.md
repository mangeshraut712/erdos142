### A dyadic score test with a weaker unconditional rank requirement

Fix $k$ and write $Q(N)=C_{H(N)}(N)/r_k(N)$ with the A1 price. Set $R_j=r_k(2^j)$, $e_j=2R_j/R_{j+1}-1$, $E=\limsup_j e_j$, $A=\limsup_j Q(2^j)$. Then
$$
 A\le\limsup_N Q(N)\le A\min\{2,1+4E/(1-E^2)\}.
$$
Take the second factor inside the minimum as infinity for $E=1$. In particular if $e_j=o(1)$ then fixed score excess transfers to dyadic lengths with arbitrarily small loss. This first condition needs no logarithmic rate.

**Price and carries.** At a price $v$ any maximizing set of size $s$ and edge count $p$ has $kp\le vs$, by deleting each vertex in turn. Hence $p/v\le C_v/(k-1)$ and for $u\le v$,
$$
 C_u\ge C_v\left(1-\frac{v/u-1}{k-1}\right).
$$
For $2^j\le N<2^{j+1}$ split $N$ into its binary pieces. At a common price their scores sum to at least the score of the whole interval by ignoring crossing progressions. Use only piece exponents $i\ge j-\lfloor j^{2/3}\rfloor$. Then $H(N)/H(2^i)=1+O_k(j^{-1/3})$ and the discarded pieces have total length $O(2^{j-j^{2/3}})=o(R_j)$ by (152).

Write $S(N)$ for the sum of the dyadic ranks of the binary pieces. For finite $A$ this gives $C_{H(N)}(N)\le(A+o(1))S(N)+o(R_j)$. Add the binary pieces of $b=2^{j+1}-N$. Each column has at most one carry since there are only two summands. Using $r_k(N)+S(b)\ge R_{j+1}$ gives
$$
 0\le S(N)-r_k(N)\le\sum_{i=0}^j (2R_i-R_{i+1}).
$$
A direct estimate valid for all $E$ is obtained by dividing the carry sum by $R_j$ and using (152). For fixed $d\ge1$,
$$
 \limsup_j R_{j-d+1}/R_j\le ((1+E)/2)^{d-1}.
$$
For $E<1$ the term $i=j$ contributes at most $2E/(1+E)$ in the limit, since $\Delta_j/R_j=2e_j/(1+e_j)$ for $\Delta_j=2R_j-R_{j+1}$. The remaining terms contribute at most $2E/(1-E)$ by the geometric series, with exchange of sum and upper limit justified by the summable envelope in the powers-of-two criterion below. Their sum is $4E/(1-E^2)$. Independently, monotonicity in length and price gives $C_{H(N)}(N)\le C_{H(2^{j+1})}(2^{j+1})$ and $R_{j+1}\le2r_k(N)$, proving the cap of two. Infinite $A$ is immediate.

**A sufficient pair of dyadic tests for A1.** It suffices to show both
1. $e_j\to0$ unconditionally.
2. On dyadic lengths $N=2^{j+1}$ retaining any fixed positive score excess, $e_j=o(1/\log j)$.

Indeed if the first holds and A1 fails, the comparison gives dyadic $M$ with $Q(M)\ge a>1$. Put $T=(21/13)H(M)\log M$. By the mixed-prime estimate in B1, $\rho_k(t)\ge B\rho_k(M)$ for all $t\le M/T$ with $B=a-o(1)$. Fix $0<\theta<1$, put $\sigma=\theta\log B/\log T$ and minimize $\rho_k(l)l^\sigma$ over **dyadic** $M/T<l\le M$. The minimizer $N$ has $\rho_k(N)\le B^\theta\rho_k(M)$. Exact subdivision at price $H(M)$ and the price comparison above give $Q(N)\ge a^{1-\theta}-o(1)$. For every dyadic $t<N$,
$$
 \frac{\rho_k(t)}{\rho_k(N)}
 \ge \min\{(N/t)^\sigma,B^{1-\theta}\}.
$$
This follows by minimization inside the window and the prime estimate below it. In particular $1+e_j\ge2^\sigma$ at $N=2^{j+1}$ eventually. Thus
$$
 \liminf (\log j)e_j\ge \frac{\theta\log a\,\log 2}{4k-3},
$$
contradicting the second test. This selection preserves all exact dyadic subdivisions but does not assert the rounded non-dyadic comparisons of B1. Neither test has been established in general.
