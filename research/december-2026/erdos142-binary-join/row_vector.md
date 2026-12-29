### Independent offsets on every prime row, with unique recovery

In the prime-period setting below let $m\ge1$ and assume $r_k(C_k m q)=o(\Delta)$ for a sufficiently large fixed integer $C_k$, and $m^{p-1}=o(\Delta)$ for every prime $p<k$. These scale conditions hold for fixed $k$ on the BF.3 scale with $\zeta=2$ whenever the separated remainder there is available. For each prime $p<k$ we can impose **$m^{p-1}$ separate packing requirements** on the same $Y$. All primes may now be used together. With $K=\binom k2$ the size per requirement is at least
$$
 W=\left\lfloor\frac{\Delta}{4k(1+K(K-1))}\right\rfloor .
$$
Each family is site-disjoint internally and no source pair repeats anywhere. Consequently at least $W\sum_{p<k,\ p\ {\rm prime}}m^{p-1}$ distinct length-$k$ modular windows up to reversal are necessary.

**Construction.** Choose positive integers $B_p$ successively over increasing primes, starting at $B_2=1$, with $B_{p'}>2(B_p+1)$ at each next prime. In row zero set $b_0=0$. Independently in each row $1\le i<p$ take
$$
 b_i=i+p(B_p m+z_i),\qquad 0\le z_i<m,\quad z_i\in\mathbb Z.
$$
Use physical rows $px+qb_i$ for $x\in Y$. Take $C_k$ larger than all $p(B_p+1)$. The rows are disjoint modulo $p$ and the same subdivision argument as below forces at least $\lfloor p/2\rfloor\Delta-o(\Delta)$ physical deletions. The row indices in any progression cycle through all $p$ residues since a constant row is impossible. As below the sources are distinct and give an affine modular window. The maximal matching bound again permits $b=\lfloor3\Delta/(10k)\rfloor$ witnesses per vector.

**Recovery.** Write the source word in either direction as $x_0,\ldots,x_{k-1}$. Its signed physical step $D$ satisfies
$$
 D=x_p-x_0,\qquad
 D-p(x_{j+1}-x_j)=q(b_{i_{j+1}}-b_{i_j}).
$$
Before knowing $p$, take the range of the source gaps divided by $q$. Among the first $p$ transitions one leaves zero and one enters zero. Thus the normalized range lies between $2B_pm$ and $2(B_p+1)m$, intervals disjoint for different primes. This recovers $p$. The displayed differences now recover the successive offsets up to translation. Their minimum must be zero since all labels occur, fixing that translation. Reduction modulo $p$ identifies each row and recovers the full vector. Reversal does not affect the recovered set of offsets.

For each fixed pair of positions, interpolation as below therefore identifies at most one requirement containing a given source pair oriented by numerical order. The same degree bound $K(K-1)$ and priority argument apply because the total number of vectors is $o(\Delta)$. Distinct selected windows cannot coincide up to reversal since injectivity would repeat a pair.

**Keeping the original odd heights.** One can instead use $b_1=1+2z_1$ at $p=2$, giving the first $m$ odd multiples of $q$. Its normalized gap range is $b_1<2m$, still separated from every larger prime. Thus the additional requirements coexist with a packing on the original list. Only the two-row requirements directly concern (259). The available modular window count has not been bounded sharply enough to contradict this lower bound.

[Recovery check](../erdos142-binary-join/row_vector.py) · [Results](../erdos142-binary-join/row_vector.log)
