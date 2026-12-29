### Smooth selection with the full shorter-length comparisons of B1

The restricted selection below can be enlarged to recover the comparisons at **every** shorter integer $y\le N/K$ as well as every $y=\lceil N/q\rceil$. The selected lengths remain highly divisible. The price is replacing the earlier polynomial list by another polynomial list, in fact of size $O_k(J\log J)$ per starting exponent.

Use the notation and starting multiple $M=tF$ of the next section, so $Q(M)\ge a_0-o(1)$, $J=\lfloor\log_2 X\rfloor$, $D=\lfloor J/(1024k)\rfloor$, $F=2^b W$ and $W=\operatorname{lcm}(1,\ldots,D)^{32k}$. Set
$$
 T=(21/13)H(M)\log M,\quad K=\lceil\log\log M\rceil,\quad
 \sigma=\frac{\log a}{2\log T},\qquad 1<a<a_0.
$$
For all sufficiently large $J$ the following list, independent of $M$ and the ranks, contains a selection $N\in(M/T,M]$ along the failure sequence:
$$
 \mathcal L_J=\{sF/2^h:1\le s\le2D,\ 0\le h\le\lceil4k\log_2 J\rceil+2\}
 \ \cup\ \{t'F/i:1\le t'\le2D,\ 1\le i\le\lceil 2\log J\rceil\}.
$$
Here all indices are integers. The denominator in either family is $D$-smooth and at most $8J^{4k}$. Every listed length is $2D$-smooth and divisible by every $D$-smooth integer up to $J^{4k}$: in the first family $b\gg J$ absorbs the power of two, and in the second use the divisibility of $W$ proved below.

The selection satisfies
$$
 Q(N)\ge\sqrt a-o(1),\qquad
 \frac{\rho_k(y)}{\rho_k(N)}\ge\min(N/y,T)^\sigma
$$
for all the indicated $y\ge1$. In particular every $D$-smooth $q\le J^{4k}$ gives this comparison at the integer $N/q$ without rounding. Partitioning a single optimizer at $N$ modulo any such $q$ gives exactly $q$ rows of identical length.

**Proof.** Fix $a<a_1<a_2<a_0$, set $\sigma_1=\log a_1/(2\log T)$, and use B1 to get $\rho_k(y)\ge a_2\rho_k(M)$ for $y\le M/T$. Minimize $\rho_k(l)l^{\sigma_1}$ in $(M/T,M]$ over the first family restricted to $l\le M/K$ together with $M/i$ for integers $1\le i\le K$. These are all listed since $K\le\lceil2\log J\rceil$ and $K<D$. The minimum exists and $\rho_k(N)\le\sqrt{a_1}\rho_k(M)$. At price $H(M)$, splitting $M$ into pieces of length at most $N$ costs a factor $\lceil M/N\rceil N/M\le1+1/K$ in score density, with equality to one for the exact divisors. The price correction below is $1-o(1)$ uniformly. Thus $Q(N)\ge a_0/\sqrt{a_1}-o(1)$, sufficient for the claim.

If $y\le M/T$, the prime bound already gives a ratio at least $a_2/\sqrt{a_1}>\sqrt a$. For $M/T<y\le M/K$, choose the least $h\ge0$ with $2^h y/F\ge D/2$. It exists within the displayed range since $F<2^{J+1}/D$, $M\ge2^J$ and $T<J^{4k}$. Also $2^h y/F\le2D$, by minimality or $y\le M$. Rounding down the numerator gives a first-family length
$$
 z=\lfloor2^h y/F\rfloor F/2^h,\qquad (1-2/D)y\le z\le y.
$$
Whether $z>M/T$ or not, $\rho_k(z)/\rho_k(N)\ge\min(N/z,T)^{\sigma_1}$ by minimization or the prime bound. Since $r_k(y)\ge r_k(z)$, the logarithmic loss is at most $-\log(1-2/D)=O(1/J)$. For each required $y<N$, $N/y\ge 3/2$ eventually. The margin $(\sigma_1-\sigma)\log(3/2)\gg1/\log J$ absorbs this loss.

Finally if a required $y>M/K$ and $y<N$, we must have $N=M/i$ and $y=\lceil N/q\rceil$ with $q\ge2$. Here $iq<K$ since $M/K$ is integral and $\lceil M/(iq)\rceil>M/K$. Thus $iq$ divides $M$, and $y=M/(iq)$ belongs to the minimization. This gives the comparison directly. The case $y=N$ is automatic.

The selected lengths need not divide the starting length when chosen from the first family. Exact common row lengths alone give no upper bound for the combined cost in (259).
