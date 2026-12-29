### A sparse sufficient test for A1 allowing isolated larger joining losses

Let $d_i=r_k(2^i)/2^i$, and $Q(N)=C_{H(N)}(N)/r_k(N)$ with the price in A1. Fix $K=8k+8$. Start at $j_0=4$ and set
$$
 j_{l+1}=j_l+\lceil K\log_2 j_l\rceil,\qquad
 E_l=\log(d_{j_l}/d_{j_{l+1}}).
$$
Then
$$
 0\le\limsup_{N\to\infty}\log Q(N)
 \le\limsup_{l\to\infty}(E_{l-1}+E_l).
$$
In particular **$E_l=o(1)$ alone suffices for A1**, hence for the independent estimator via A2–A3. This uses one rank comparison per disjoint block, with no prescribed rate of convergence.

**Proof.** Choose $j_l$ nearest to $\log_2 N$. Put $a=2^{j_{l-1}}$, $b=2^{j_{l+1}}$ and $v=H(N)$. Both $N/a$ and $b/N$ are at least $j_l^{K/2+o(1)}$ by the half spacings. The prime-power partition comparison below gives
$$
 C_v(N)/N\le(1+Pa/N)d_{j_{l-1}}
$$
with $P=O_k(v\log N)=O_k(j_l^{4k-3})$. Indeed weight strides $p^t\le P$ by $\log p$ with total weight at least $v\log N$ using the elementary lcm bound. Split each residue row into blocks of length $a$ and a tail. Deleting one site per internal progression costs on average at most $e_k(B)/v$ on a trial set $B$ since the sum of log weights dividing a step is at most $\log N$. There are at most $N/a+P$ pieces. Conversely $r_k(b)\le\lceil b/N\rceil r_k(N)$ by subdivision. Thus
$$
 Q(N)\le(1+Pa/N)(1+N/b)\exp(E_{l-1}+E_l).
$$
Both errors vanish uniformly, as claimed. In particular fixed score excess forces at least one neighboring disjoint block to have a fixed positive log drop. Only $O_k(J/\log J)$ comparisons start in $[J,2J)$, and at most $O_k(\sqrt J/\eta)$ have $E_l\ge\eta>0$ by telescoping and the digit product estimate (152).

**Separation from the pointwise target at the level of rank profiles.** The B2 bound $e_i=d_i/d_{i+1}-1=o(1/\log i)$ implies the test by summation. The reverse does not follow from monotonicity, subadditivity and the elementary digit lower bound alone. To see this take a continuous piecewise linear function $f$ with $f(0)=0$, initial slope one, and multiply its slope at each $2^{2^t}$ for integers $t\ge4$ by $1-1/\sqrt t$. Put $R(n)=\lceil f(n)\rceil$. This is nondecreasing and subadditive by concavity before rounding, with increments zero or one. Its density tends to zero but is at least $\exp(-O(\sqrt{\log\log n}))$ for large $n$ by multiplying the slope factors.

On a mesh block starting at $j=j_l$, the interval of logarithmic indices from $j-\lceil\sqrt j\rceil$ to $j_{l+1}$ contains at most one slope change eventually. Relative to the slope at the start of this enlarged interval, both endpoint densities are $1+o(1)$: the possible change is a vanishing fraction, and all earlier lengths contribute at most $2^{-\lceil\sqrt j\rceil}$ in absolute density, negligible by the slope bound. Rounding is negligible too. Yet at $i=2^t$ the average slope up to $2^i$ is at least the pre-change slope, and the next interval of equal length has the reduced slope. Hence $2R(2^i)/R(2^{i+1})-1\ge(1-o(1))/(2\sqrt t)$, violating the pointwise target. This is an abstract profile, not an extremal-set construction.

The missing assertion is uniform vanishing of the disjoint block drops for the actual ranks. Sparsity alone does not imply it.
