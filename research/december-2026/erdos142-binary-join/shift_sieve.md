### A deterministic divisibility bound for coordinated shifts

For triples let $V=C_v(N)$, taking $v=1$ for rank. Suppose an exact winner contains complete translated copies $4Wi+u_i+G$ in $s$ distinct complete blocks, $0\le u_i<W$, $g=|G|$, $sg\ge\alpha V$ for fixed $0<\alpha\le1$. The pattern can be arbitrary in $[0,W)$. Put $R=r_3(2W)$, $D=\alpha R/g$, and assume $D\to\infty$. For every integer $2\le q\le D/64$ there are at least
$$
 vsD^2/(512q)
$$
index progressions $i<j<k$ with **nonzero** discrepancy $\Delta=u_i+u_k-2u_j$ divisible by $q$. This is simultaneous for every deterministic choice consistent with optimality.

**Proof.** The quotient score at price $v$ is at most $2V/R\le2s/D$ by the residue product. Choose independent uniform $a,c$ on the unit circle and keep indices for which
$$
 \{ai+c+u_i/q\}<p,\qquad p=1/(4q).
$$
Each index survives with probability $p$ and each distinct pair with probability $p^2$ since multiplication by the nonzero index difference preserves uniform measure. A surviving progression has $\|\Delta/q\|_{\mathbb R/\mathbb Z}<2p<1/q$, so $q\mid\Delta$. Independently thin the survivors with retention probability $t=32q/D\le1/2$. Expected size is $8s/D$, so expected progression count is at least $6vs/D$. Each divisible progression survives with probability at most $p^2t^3=2048q/D^3$. Hence at least $3vsD^2/(1024q)$ progressions are divisible.

Each zero discrepancy gives $g$ physical triples by repeating the same pattern entry. These triples are distinct across index progressions. In a score winner each physical site has degree at most $v$ by deletion, giving at most $vs/3$ zero discrepancies. In a rank winner there are none. Subtraction proves the claim for large $D$.

**Large discrepancies with many distinct divisors represented.** For $D/1024<q\le D/64$ sum over prime powers $q=p_0^j$ with weight $\log p_0$. The total weight is $\gg D$ by the elementary Chebyshev bounds on the log lcm. Explicitly $\log\operatorname{lcm}(1,\ldots,n)$ is between $(\log 2-o(1))n$ and $(2\log 2+o(1))n$ by the central binomial coefficient dividing the lcm at even $n$ and by bounding each dyadic increment by the log central binomial coefficient, rounding the half upwards. Each nonzero discrepancy pays at most $\log(2W)$ in weight. Thus
$$
 \#\{(i,j,k):i+k=2j,\ i<j<k,\ |\Delta|>D/1024\}
 \gg vsD^2/\log(2W).
$$
The same order remains after excluding any prescribed collection of $o(D/\log(2W))$ nonzero discrepancy magnitudes, since their combined prime-power weight is $o(D)$ and one can omit all their divisors before summing. Also one may first restrict to any half of the indices by replacing $\alpha$ by $\alpha/2$ and halving the discrepancy threshold.

For the signed example $D/F\to\infty$ by the numerical margin in the random-shift estimate. Consequently even on half the blocks the shifts cannot agree to within $O(F)$ with a real affine function of the index, or with any function satisfying the midpoint equation on the retained index progressions. The estimate forces large discrepancies but does not put them in $-(G+G-2G)$. It leaves coordinated shifts with an unrestricted range unresolved.
