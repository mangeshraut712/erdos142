### BP. Testing all smaller strides at one rank

Equation (300) permits different partitions at the same $q$. Two suffice to detect any one stride $j\le q$, even when $j$ does not divide $q$. This gives a strict improvement over the smallest BO slope starting just above $\log N$. It also yields a finite price comparison independent of the BO selection.

#### BP.1 · Two partitions with the same number of rows

Let $2\le j\le q\le N$, $n=\lceil N/q\rceil$, $h=j\lfloor q/j\rfloor$ and $f=h/q$. Pad $[N]$ on the right with unoccupied sites to length $qn$. In the first partition take the first $hn$ sites in consecutive blocks of length $jn$, partitioning each block into $j$ residue rows modulo $j$. Split the rest into consecutive intervals of length $n$. In the second partition do the same starting at the right end. In each partition there are $h$ stride rows and $q-h$ ordinary rows. All have length $n$ before undoing the padding.

Since $h>q/2$, the ordinary regions of the two partitions are disjoint. If an edge lies in a single row of each partition it lies in a stride row of at least one, so its step is divisible by $j$. In fact its first site alone determines a partition in whose stride region it starts.

Fix any price $v>0$ and optimizer of size $m$ with $e>0$ edges. Write $C=C_v(N)$, $\beta=e/(vC)$ and $\pi_j$ for the fraction of its steps divisible by $j$, counting edges with multiplicity by step. With $A(t)=qC_t(n)/C$ we obtain, for every $t>0$,
$$
 A(t)\ \ge\ 1+\beta-\frac{v\beta}{t}\frac{1+\pi_j}{2},
 \qquad
 (1-f)A(v)+f A(t)\ \ge\
     1+\beta/2-\frac{v\beta}{t}\pi_j .                          \tag{303}
$$
Indeed, summed over the two partitions, the number of internal edges is at most $(1+\pi_j)e$ by the intersection bound. Price all rows at $t$ and average. For the second estimate price only the stride rows at $t$. The ordinary regions together contain at most $e$ internal edges and the stride rows together contain at most $2\pi_j e$. Restricting the optimizer accounts for every occupied site once per partition. If $j\mid q$ there are no ordinary rows and the first inequality improves by replacing $(1+\pi_j)/2$ by $\pi_j$.

For an immediate arithmetic consequence let
$$
 \Psi(q)=\sum_{p^a\le q,\ a\ge1}\log p,\qquad
 X_*=\log\left\lfloor\frac{N-1}{k-1}\right\rfloor
$$
where $p$ runs over primes. Each positive step $d$ satisfies $\sum_{p^a\le q,\ p^a\mid d}\log p\le\log d\le X_*$. Hence there is a prime power $j\le q$ with
$$
                    \pi_j\le r_*:=\min(1,X_*/\Psi(q)).           \tag{304}
$$
All fractions here refer to a single optimizer. In particular choosing $t=v(1+r_*)/2$ in (303) gives $qC_t(n)\ge C_v(N)$ with **no** asymptotic error. When $e=0$ the same score comparison follows by partitioning a free maximum. This transfer reduces price by a factor at most two. It does not replace (219) for large reductions.

#### BP.2 · The extra rank gain

Use BO with any integer $2\le q\le T$ and $n=\lceil N/q\rceil$. Put $u=q r_k(n)/r_k(N)$ and
$$
 1+E=q w(n)=q^{-\sigma}(qn/N)^{\sigma-1}u^2,\qquad
 z_*=\log\frac{2}{1+r_*}.
$$
If $n>M/T$ then it is eligible by iterated ceiling division. Applying (298) at the price from (304), then integrating the derivative bound of BO.2, gives
$$
 1+E\ge G(z_*)\ge1+\beta J(1-e^{-z_*/J}),\qquad
 u\ge q^{\sigma/2}\sqrt{1+\beta J(1-e^{-z_*/J})}.               \tag{305}
$$
Here $G(z)=W(v)/W(ve^{-z})$. If $n\le M/T$, then $u>\sqrt b$ and $q^\sigma\le\sqrt b$. Thus (305) holds there too for sufficiently large starting lengths, since $G(z_*)\le e^{z_*/J}$ by the upper log derivative bound $1/J$ on $W$, and $(qn/N)^{\sigma-1}=1-o(1)$ uniformly for $q\le T$. The derivative bound follows from $x/(1+x)\le\log(1+x)$.

For every fixed $\epsilon>0$, uniformly over $(1+\epsilon)\log N\le q\le T$,
$$
 \frac{u}{q^{\sigma/2}}\ \ge\
 1+\left(\tfrac12\log\frac{2(1+\epsilon)}{2+\epsilon}-o(1)\right)\beta .
                                                                    \tag{306}
$$
Indeed $\Psi(q)\sim q$ by the prime number theorem used in AW, $J\to\infty$ and $\beta\le1/J$. In particular the near equality $u=q^{\sigma/2}(1+o(1/L))$ is impossible throughout this range by $\beta\ge c_0/L$. Only the finite estimate (305) is needed if one uses the actual sum $\Psi(q)$.

There is a converse restriction below that scale. In the eligible case apply (303) at $t=v(1+\pi_j)/2$ separately for each $j$. Since $G(z)\ge1+\beta(1-e^{-z})$,
$$
       1-\pi_j\le2E/\beta\quad(2\le j\le q).                     \tag{307}
$$
If $qE/\beta=o(1)$, then all but $o(e)$ edges have step divisible by $\operatorname{lcm}(1,\ldots,q)$ by the union bound, and all but $o(e)$ are inside a single length-$n$ slot of the consecutive partition by (300). Consequently $\operatorname{lcm}(1,\ldots,q)\le(n-1)/(k-1)$ eventually. Without the factor $q$ in the hypothesis, (307) still gives individual bounds. For example near equality at $q=3$ forces almost every step to be divisible by six, using only the rank at the third, without a rank assumption at the half.

#### BP.3 · A growing improvement for larger ratios

Suppose $n>M/T$ and $R=\Psi(q)/X_*\ge2$ with $X_*>0$. Use the second estimate in (303) at $t=2v/R$ for the stride of (304). Its right side is at least one. Applying (298), $f>1/2$ and the lower log derivative bound of BO.2 yields
$$
 1+E\ge\frac{1}{1-f+f/G(\log(R/2))}
 \ge\frac{2}{1+\exp(-c_0\min(\log(R/2),\log v)/L)}.             \tag{308}
$$
For the last step integrate the log derivative down to price $\max(1,2v/R)$ and use monotonicity if the actual price is lower. Thus whenever $q/\log N\to\infty$ and $q\le T$, one has $L(u/q^{\sigma/2}-1)\to\infty$. Here $v\ge J+1\to\infty$, and the outside case has a fixed margin. This assertion concerns the gain above the tilted base, not just above one.

#### BP.4 · Consequence for the cover problem

For $q=2^j\le T$ let $n_i=\lceil N/2^i\rceil$ and $\ell_i=1-r_k(n_{i-1})/(2r_k(n_i))$. For any certified lower bound $1+E\ge B_q\ge1$ from (305) or (308), telescoping gives
$$
 \max_{1\le i\le j}\ell_i\ge1-2^{-\sigma/2} B_q^{-1/(2j)} .     \tag{309}
$$
Indeed $\prod_i(1-\ell_i)=1/u$. At a maximizing index, with $g_i=r_k(n_i)$, every clipped odd-height family of BD.4 has local cover cost at least $\ell_i g_i-b_h/2-|S|-|Z_h|$ by deletion from both copies. Thus (256) applies with this stronger lower bound whenever its demand condition holds. In particular, for $2^j$ the first power of two above $2\log N$, (306) improves the guaranteed loss at some index by $\gg\beta/j$ over $1-2^{-\sigma/2}$. The index need not be one. This rules out a chain with all losses within $o(\beta/j)$ above that baseline, but leaves open how to obtain a cheap cover at the selected index. The estimate does not establish (259).
