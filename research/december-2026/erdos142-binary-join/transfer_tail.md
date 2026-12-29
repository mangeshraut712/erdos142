### Simultaneous transfer to both neighboring odd heights

In the triple transfer below let $L=\log\log n$, take BF separation through $R=\lceil(\log n)^4\rceil$ and put $\epsilon=\max(400s/g,L^{-2})$ for $s=o(g)$. Suppose $H=jq$ is cheap on the trimmed source $A$, and remove a minimum $H$-cover to form $E$ as below. Prescribe any nonempty list of odd $l$ for which $lH$ is cheap and $(2l+1)H$ is in range. There is **one** full phase image of $E$ in which both $(2l-1)H$ and $(2l+1)H$ have disjoint matchings of size at least $9s$ for all but an $O(\epsilon)$ fraction of this list. If the prescribed list has size $o(1/\epsilon)$ there need be no exceptions.

In particular if the first $r$ odd multiples of $H$ are cheap and $(4r-1)H$ fits, the output covers all but an $O(\epsilon)$ fraction of the first $2r$ odd multiples. For $s\asymp g/L$ this gives a complete list when $r=o(L)$. The same conclusion holds if only $H$ has a cover of size below $9s$ and the other input cover sizes are uniformly $o(g)$, since that suffices for the even matchings. It does not imply such a list of cheap input heights exists.

**Proof.** For each input take a site-disjoint matching of defect $2lH$ on $E$ as in the next argument. Keep a single sign occurring at least half the time, leaving $M\ge g/13$ triples eventually. For uniform $v$ among units modulo $H$ and independent uniform $c$, write
$$
 r_x=\{(2v+1)x/H+c\},\qquad D_{xy}=\|(2v+1)(x-y)/H\|.
$$
Here $y$ is the center and $x$ either endpoint. If $D_{xy}\ge\epsilon$, then $r_y\in[0,\epsilon)$ forces carry $+1$ and $r_y\in[1-\epsilon,1)$ forces carry $-1$, up to null boundaries. These give the two target defects in some order fixed by the common sign.

For either boundary interval, let $Z$ count its centers. Initially allow $v$ uniform over **all** residues. Then $\mathbb E Z=M\epsilon$. For distinct centers the phase difference is uniform on an evenly spaced grid of order $H/\gcd(H,y-y')>R$ since $H$ is odd and BF separation holds. The first phase is independent of this difference because of $c$. The joint probability is therefore at most $\epsilon(\epsilon+1/R)$, giving
$$
 \operatorname{Var} Z\le M\epsilon+M^2\epsilon/R .
$$
Conditioning back to units multiplies the Chebyshev bound for $Z<M\epsilon/2$ by at most $H/\varphi(H)\ll\log(2H)$, since the product of $1+1/p$ over prime divisors is at most the harmonic sum through $H$ and the remaining product of $(1-p^{-2})^{-1}$ is bounded. The resulting probability is $o(\epsilon)$.

For a unit multiplier the probability of $D_{xy}<\epsilon$ is at most $2\epsilon+O(R^{-1/2})$. Indeed the order $a=H/\gcd(H,x-y)$ exceeds $R$, and the reduced-residue discrepancy is $O(2^{\omega(a)}/\varphi(a))=O(a^{-1/2})$ by inclusion-exclusion and the prime factor formula (each prime at least seven contributes at most one to the ratio after multiplication by $\sqrt a$). Conditional on the multiplier, the center still lands in the designated interval with probability $\epsilon$. Thus the expected number of bad increments there is at most $3M\epsilon^2$. Markov bounds the probability of losing more than $M\epsilon/4$ by $12\epsilon$. No independence of the increments is needed. With probability $1-O(\epsilon)$ both intervals consequently supply at least $M\epsilon/4\ge9s$ transferred triples each. Averaging failed indices gives the result.

[Finite check](../erdos142-binary-join/transfer_tail.py) · [Output](../erdos142-binary-join/transfer_tail.log) tests both carry rules in 728,866 cases and the first moment on 139 windows. The variance bound is proved analytically.
