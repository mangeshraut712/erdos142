### A single maximum with rank bounds on both sides of its length

Assume A1 fails for fixed $k$, with $Q(M)\ge a_0>1$ along unbounded lengths. Fix $a\in(1,a_0)$ and $b>0$. Write $L=\log\log M$, $T=(21/13)H(M)\log M$, $V=(\log M)^b$ and
$$
 \sigma=\frac{\log a}{\log(TV)},\qquad p=1-\sigma.
$$
There is $n$ with $\log(n/M)=O_{k,a,b}(L^2)$ and $g=r_k(n)$ such that
$$
 \boxed{r_k(y)\le g(y/n)^p\quad(1\le y\le Vn).}
$$
Here $y$ ranges over **all integers** in the indicated range. In particular $\sigma\log\log n\to\log a/(4k-3+b)$. This uses A1 failure, not just failure of the joining estimate.

**Selection.** Let $m=\lfloor M/T\rfloor$ and choose $a<a_1<a_0$. The mixed-prime estimate of B1 gives $\rho_k(m)\ge a_1\rho_k(M)$ eventually. Choose a fixed integer $C$ so large that $(1+1/C)a<a_1$. Maximize $r_k(y)/y^p=\rho_k(y)y^\sigma$ over $1\le y\le CVM$. For $CM\le y\le CVM$, subdivision at $M$ bounds the objective by
$$
 (1+1/C)\rho_k(M)(CVM)^\sigma
 < a_1\rho_k(M)m^\sigma,
$$
since $(CVM/m)^\sigma\to a$. Hence every maximizing $n$ lies below $CM$ and the comparison extends through $Vn$.

If $n<m$, put $u=\lfloor m/(2n)\rfloor$. When $m/n\ge4$ the free product $2nA+B$ of maxima at lengths $u,n$ yields $r_k(m)\ge r_k(u)g$ by separation of second differences. Thus
$$
 (m/n)^\sigma\le\rho_k(n)/\rho_k(m)\le(m/n)/r_k(u)
 \le\exp(O_k(\sqrt{\log(m/n)}))
$$
by the digit lower bound. This gives $\log(m/n)=O(\sigma^{-2})$. The other cases are immediate, proving the claimed log displacement.

**Exact conditions on the same optimizer.** Every maximum $A\subset[0,n)$ spans both endpoints since $r_k(n-1)<g$. Every arithmetic progression $I$ of length $s\le n$ has $|A\cap I|/g\le(s/n)^p$ by restriction. For every $s\le n$, each end interval of length $s$ contains at least $g(1-(1-s/n)^p)\ge pgs/n$ sites by applying the comparison to its complement. For any partition into $q$ progressions with lengths $s_i$, the total variation between the occupied fractions and $s_i/n$ is at most $q^\sigma-1$ by summing the upper bounds and applying concavity.

For integer $t\ge0$ with $n+t\le Vn$, concavity yields
$$
 r_k(n+t)-g\le\lfloor pgt/n\rfloor.
$$
Consequently for $w=\lceil n/(pg)\rceil-1$ the rank is exactly $g$ through $n+w$. In the enlarged interval $[-u,n+w-u)$ for **every** integer $0\le u\le w$, $A$ is still maximum. Each site in $[-w,0)$ or $[n,n+w)$ must therefore complete a progression as its extreme term with $k-1$ sites of $A$. More generally any free subset of any such enlarged interval obtained by dropping $d$ old sites and inserting new ones inserts at most $d$. These restrictions hold for every maximizing $A$ simultaneously.

**Mixed covers without clipping.** For any $2\le q\le V$, choose arbitrary free sets from $[0,n)$ in the $q$ residue rows of $[0,qn)$, with sizes $g-d_i$. Any cover of the mixed progressions by physical sites must cost at least
$$
 qg(1-q^{-\sigma})-\sum_i d_i,
$$
since deletion leaves at most $gq^p$ sites. At $q=2$ this forces a source cover of size at least $g(1-2^{-\sigma})$ for two copies of $A$, since each source pays for at most two physical sites. At $q=\lfloor V\rfloor$ the relative loss for full rows is bounded below by $1-a^{-b/(4k-3+b)}-o(1)$.

The selected $n$ need not retain score excess or be smooth. This result imposes exact short-scale occupancy and simultaneous expansion losses on a single source. A construction violating one of these bounds would exclude A1 failure. The bounds themselves do not yet give that construction.
