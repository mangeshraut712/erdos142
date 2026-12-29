### Saturated costs on near-maxima even when the actual joining loss is negligible

For triples take the parameters of BF.3 with $\zeta=2$, $N=2n$, $g=r_3(n)$ and any positive integer demand $s=o(g)$. For every sufficiently large $n$ there is one free $Y\subset[0,n)$ of size
$$
 |Y|\ge g-9s-o(g/\log\log n)
$$
and a subset of at least $\sqrt m/500$ heights of one BF list on which **both the fractional and integral combined costs equal the sum of all caps**. The subset need not be consecutive. For $s\asymp g/\log\log n$ this includes infinitely many lengths with $2g-r_3(2n)=o(s)$. No exceptional rank gap is assumed.

**Preparation.** Choose a maximum and a good $q$ by BF.3 with $R\to\infty$. Write $T=2mq$ and trim to $[2T,n-2T)$ after the BF deletion, obtaining $A$. The loss is $o(g/\log\log n)$ since $T=O(n/(\log\log n)^3)$ and the separated product with the digit bound gives $r_3(2T)/g\le(\log\log n)^{-3+o(1)}$. This leaves room to move every site by less than $T$ and still fit both physical rows. Write $\tau_h$ for the minimum site cover of defect $h$. Call a height expensive if $\tau_h\ge9s$. On any set of expensive heights the costs are full. Indeed from any fractional cover (579) replace each pair by its price on one endpoint at each active height, paying at most three times by BF.2. At each height this gives local fractional cost at least $(1-c_h)\tau_h/3$ by rounding at one third, with cap price $c_h\in[0,1]$. Thus after summing and dividing by three the total fractional bill is at least the sum of the caps. For integral bills alone the threshold $3s$ suffices by replacing each pair by at most three local payments directly, so the entire proof for integral costs alone gives the improved deficit $3s+o(g/\log\log n)$.

**Transfer.** If the first $\lfloor\sqrt m\rfloor$ odd indices are all expensive we are done. Otherwise choose a cheap $H=jq$ there and remove a minimum $H$-cover from $A$, leaving $E$. For every odd $1\le l\le\sqrt m/3$, the heights $lH$ and $(2l-1)H$ are in the original list. If at least $\sqrt m/20$ of the $lH$ are expensive on $A$, again use $A$. Otherwise at least $\sqrt m/10$ are cheap. For each cheap one,
$$
 \tau_{2lH}(E)\ge |E|-\tau_{lH}(A)-r_3(n+lH)/2
 \ge(1/2-o(1))g.
$$
Indeed deleting both covers leaves a set giving two disjoint free translates at spacing $lH$ by the binary second-difference argument of BC.2. Subdivision gives $r_3(n+lH)\le g+r_3(T)$. A maximal disjoint collection therefore has at least $(1/6-o(1))g$ witnesses of defect $2lH$. All have distinct sites by injectivity modulo $q$ and oddness of $q$.

Apply the **same** full phase map below with height $H$, uniform unit $v$ and phase $c$ to all of $E$. Its image $Y$ is free because ordinary and absolute $H$ defects are absent. The source residues modulo $q$ are multiplied by the unit $-2v$, preserving BF separation. For an ordered witness $(x,y,z)$ of signed defect $2lH$ let $r_w=\{(2v+1)w/H+c\}$. The two endpoint phases are the center phase plus and minus $(2v+1)(x-y)/H$ modulo one. The probability that $r_x+r_z-2r_y=1$ is exactly the distance of this increment to the nearest integer, by taking the center phase in the bottom interval of that length. For negative defect use the top interval. The mean over units is $1/4+o(1)$ by the same reduced-residue estimate as below, since the order of $x-y$ modulo $H$ exceeds $R$. The new absolute defect on this event is $(2l-1)H$. Divisibility by $H$ is essential here.

By linearity some one map transfers at least $g/25$ witnesses per cheap index on average. At any index the transferred collection stays disjoint and has at most $g/3$ members. Hence at least $1/20$ of the cheap indices have at least $g/50$ transferred witnesses each, which makes their distinct output heights expensive eventually. This proves the asserted count.

**Stable lengths.** For $n=2^i$ the nonnegative increments $\log(2r_3(n)/r_3(2n))$ sum to $O(\sqrt J)$ over $J\le i\le2J$ by the digit bound. Some increment is $O(1/\sqrt J)$, giving the stated negligible loss. This shows why a uniformly cheap cover for *every* near-maximum on *every* growing sublist would be too strong. It leaves the original question about genuine maxima and the full list open.

[Check](../erdos142-binary-join/transfer_defect.py) · [Output](../erdos142-binary-join/transfer_defect.log) verifies the transfer probabilities on 976 cases with 42,688 successful phases, using only index multiples of the chosen base.
