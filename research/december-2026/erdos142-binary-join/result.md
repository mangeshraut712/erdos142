### A powers-of-two criterion for the two-piece joining problem

For every fixed $k\ge3$ write $r=r_k$, $J_k(N)=2r(\lceil N/2\rceil)-r(N)$ and
$$
 D_j=\max_{2^j\le N<2^{j+1}} J_k(N)/r(N),\qquad
 e_i=J_k(2^{i+1})/r(2^{i+1}).
$$
Then
$$
 \limsup_{i\to\infty}(\log i)e_i
 \le \limsup_{j\to\infty}(\log j)D_j
 \le 6\limsup_{i\to\infty}(\log i)e_i.
$$
In particular the little-oh joining estimate in B2 holds for all lengths if and only if it holds on powers of two. Moreover, uniformly in integers $s\ge0$, $M\ge1$,
$$
 \sum_{j=s}^{s+M-1}D_j\ll_k\sqrt M.
$$
Thus in $[J,2J)$ at most $O_k(\sqrt J(\log J)^2)$ blocks contain any relative loss above $(\log J)^{-2}$, removing the earlier $\log\log J$ factor for this test.

**Binary addition.** Fix $N$ in block $j$, put $n=\lceil N/2\rceil$, $b=2^{j+1}-N$, and $\epsilon=2n-N$. Split each of $n,n,b$ separately into its binary powers. Write $R_i=r(2^i)$ and $\Delta_i=2R_i-R_{i+1}$. Subadditivity bounds $2r(n)+r(b)$ by the sum of the ranks of the pieces. Each binary carry joining two pieces of size $2^i$ decreases this sum by $\Delta_i$. The final lengths are $2^{j+1}$ and possibly a unit. Since $r(N)+r(b)\ge R_{j+1}$,
$$
 J_k(N)\le \epsilon+\sum_{i=0}^j c_i\Delta_i,
 \quad c_i=\left\lfloor\frac{2(n\bmod 2^{i+1})+(b\bmod 2^{i+1})}{2^{i+1}}\right\rfloor.
$$
Indeed $c_i$ counts carries out of the low $i+1$ bits. It is at most two, and $c_j=1$ because all three summands are below $2^{j+1}$.

**Summing the bound.** Monotonicity gives
$$
 D_j\le R_j^{-1}+2e_j+2\sum_{d=1}^j (R_{j-d+1}/R_j)e_{j-d}.
$$
By (152) each ratio is at most $w_d=2^{1-d}\exp(C\sqrt{d-1})$, a summable sequence. Also $\sum_j 1/R_j<\infty$ by the digit lower bound. On every interval of $M$ nonnegative indices the sum of $e_i$ is $O_k(\sqrt M)$, since $e_i\le1$, $e_i\le2\log(1+e_i)$ and the logarithms telescope to the density drop in (152). Extend $e_i$ by zero at negative indices and sum the convolution to prove the uniform interval bound.

**Limsup.** The first inequality follows from $e_i\le D_{i+1}$. If the left limsup is finite then $e_i\to0$. For fixed $d\ge1$, $R_{j-d+1}/R_j\to2^{1-d}$ by multiplying the successive ratios $(1+e_i)/2$. Terms with $d>j/2$ contribute $o(1)$ after multiplication by $\log j$, by the exponential tail of $w_d$. For $d\le j/2$, $(\log j)e_{j-d}$ is uniformly bounded for large $j$, so one can pass to the limsup after truncation and then send the truncation to infinity. The factor is $2+2\sum_{d\ge1}2^{1-d}=6$. Finally $\log\log N=\log j+O(1)$ in block $j$.

[Exhaustive check](../erdos142-binary-join/check.py) · [Output](../erdos142-binary-join/check.log) verifies the carry identity and inequality in 113,505 cases over all 7,567 normalized monotone subadditive unit-increment profiles through length 16. This reduction does not transfer the B1 score inequality itself to powers of two. A failure forcing positive scaled joining loss would force positive scaled dyadic loss, which still needs exclusion.
