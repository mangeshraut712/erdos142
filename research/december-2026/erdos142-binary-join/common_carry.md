### Unconditional saturation on a prescribed growing list of odd indices

For triples let $g=r_3(n)$, $L=\log\log(2n)$ and use the BF.3 range with $\zeta=2$. There is an absolute $C=10^5$ with the following property for large $n$. Choose a good prime $q$ there for a maximum source. For **any prescribed** $r\le\lfloor\log L/(8\log C)\rfloor$ distinct odd indices below $2m$, there exists one triple-free $Y\subset[0,n)$ with
$$
 |Y|\ge g-O(g/\sqrt L)
$$
supporting at least $g/L^{3/4}$ disjoint triples at **each** of the prescribed defects $jq$. Thus both fractional and integral combined costs on this list equal the sum of the caps for $s=O(g/L)$. In particular the list can be the first $r$ odd multiples. This removes the cheap-input assumption for a shorter growing list, at a larger rank deficit. It does not require B1. The source may depend on the list.

**A common modulus with variable displacement.** By BF.3 and its prime version delete at most $g/L^2$ sites for injectivity modulo $q$. Put $T=2mq$ and trim both ends by $(r+2)T$. This costs $o(g/L)$ by $T=O(n/L^3)$ and the separated product bound as below. There is now room for $r$ moves of size at most $T$ and both physical copies. At a stage for index $j$ draw $a$ uniformly modulo $q$ except for $j^{-1}$, and $c$ uniformly on the unit circle. Use
$$
 r_x=\{ax/q+c\},\qquad f_j(x)=x+jq(c-r_x).
$$
The integer image is congruent to $(1-ja)x$ modulo $q$, preserving separation. For a signed defect $tq$ the new signed defect is $(t-jD)q$ with $D=r_x+r_z-2r_y\in\{-1,0,1\}$. Conversely every image midpoint comes from a source defect divisible by $q$. Thus if the current set is free and has no defect $\pm jq$, the entire image is free. The phase denominator is always $q$, even when the displacement is $jq$.

**Uniform lower tail.** Consider a fixed matching of $M\ge g/(2L)$ triples, all with defects divisible by $q$. Ask to retain carry zero on each, or prescribe a common carry $+1$ or $-1$. Let $Z$ count successes. Uniformly for $L^{-3}\le u\le1$,
$$
 \Pr(Z<uM)\le 200u .
$$
It suffices to check $u<1/200$. Put $w=4u$. For carry $+1$ take the center interval $[0,w)$, for carry $-1$ take $[1-w,1)$, and for zero take the interval of length $w$ centered at $1/2$. The first two work whenever $\|a(x-y)/q\|\ge w$, and the third whenever this norm is below $1/2-w$. Under the allowed multipliers the probability of a bad increment is at most $3w$ eventually by prime grid counting. Since the center is uniform given $a$, the expected bad count inside the interval is at most $3Mw^2$. The probability of losing more than $Mw/4$ to these increments is at most $12w$.

Before excluding one multiplier the center count has mean $Mw$ and variance at most $Mw+M^2w/q$ by the distinct center residues and the phase difference calculation below. Its probability of falling below $Mw/2$ after conditioning is at most $8(1/M+1/q)/w=o(u)$. This proves the tail bound. In particular
$$
 \mathbb E\sqrt{M/\max(Z,M/L^3)}\le401
$$
by integrating the tail at $u=t^{-2}$ for $1\le t\le L^{3/2}$.

**Iteration.** Put $P_i=L^{1/4}C^i$. After $i$ indices maintain matchings of sizes $M_j$ on the current free set with
$$
 \sum_{\text{processed }j}\sqrt{g/M_j}\le P_i .
$$
Initially the sum is zero. At the next index take a maximal disjoint matching. If its size is at least $g/(100P_i^2)$, keep it and do not move the source. The new sum is at most $11P_i$.

Otherwise remove all its sites, costing at most $3g/(100P_i^2)$ and clearing the new defect. Old matchings lose at most that many entries each, hence keep at least $0.97$ of their sizes. The sum of all deletion costs is $O(g/\sqrt L)$ by the geometric series. On the remaining source $E$ the even defect $2jq$ has cover number at least $|E|-r_3(n+jq)/2=(1/2-o(1))g$ by the two-translate argument below. Here $r_3(n+jq)\le g+r_3(T)$. Take a disjoint matching of at least $g/13$ of one sign, using injectivity and a maximal matching as below.

Apply one common $f_j$ to this stage's source. Request zero carry for each old matching and the sign of the even defect for the new matching. All input sizes exceed $g/(2L)$ since $P_i\le L^{3/8}$. The expected new sum with each success count truncated **from below** at its input size divided by $L^3$ is at most $401(2P_i+\sqrt{13})<P_{i+1}$. Choose an outcome at most this threshold. No floor can be active because its term alone would be at least $L^{3/2}>P_{i+1}$. The image is free and the untruncated invariant follows. At the end each matching has size at least $g/P_r^2\ge g/L^{3/4}$.

For large $n$ take $3s$ witnesses at each prescribed height and weight each by $1/3$. A local site has load at most $1/3$ and every pair has load at most one by BF.2 and disjointness. This certifies the full fractional and integral costs. The rank deficit allowed here is larger than the joining accuracy. The proof does not rule out a strict saving for exact maxima or address all $m$ heights simultaneously.

[Finite check](../erdos142-binary-join/common_carry.py) · [Output](../erdos142-binary-join/common_carry.log) verifies 773,970 carry identities, including 393,390 unchanged defects and 76,116 transfers. The tail and iteration estimates are analytic.
