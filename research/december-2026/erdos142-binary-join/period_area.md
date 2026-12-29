### Sharp nonalternating phase cost and a count across heights

Use the phase area $A(w)$ defined below with $m=k-1$ gaps. For $m\ge14$ its maximum among nonconstant nonalternating strings is
$$
 B_3(m)=\max_{0\le u<v<3}\frac19
 \left(\frac1{m-u-((m-v)\bmod3)}
       +\frac1{m-v-((m-u)\bmod3)}\right)
 =\frac{2}{9m}+O(m^{-2}).
$$
Every maximizer repeats a nonconstant block of three bits. The proof for $m\ge54$ is analytic and the finite extension uses exact enumeration. At $m=13$ the maximum is attained instead at period seven. This improves the earlier asymptotic upper coefficient $1/4$ to $2/9$.

**Peak denominator.** For positive area choose a maximum of $F$ at a breakpoint $a/q$ in lowest terms. Such a point exists because the range is piecewise linear, the endpoints give zero width, and all changes of maximizing or minimizing index occur at rational crossings with denominator at most $m$. At that point the numbers $ia/q-w_i$ occupy all $q$ residues modulo one, spaced by $1/q$. Since their range is below one it is exactly $1-1/q$. In particular indices differing by $q$ have equal values. Thus $w_{i+q}-w_i=a$ and the gaps are periodic. Denominator two forces alternation.

The endpoint comparison $|mx-w_m|<1$ bounds the support length by $2/m$, so $A(w)\le4/(mq)$. For $q\le m/3$, let $u,v$ be the residue indices modulo $q$ giving the minimum and maximum at the peak. Comparing the last maximum to the first minimum, and the last minimum to the first maximum, gives
$$
 A(w)\le q^{-2}(1/D_++1/D_-),\quad
 D_+=m-u-((m-v)\bmod q),\quad D_-=m-v-((m-u)\bmod q).
$$
Indeed the width on either side is bounded by the positive part of $1/q-D_\pm |x-a/q|$. Each slope magnitude is at least $m-2q+2$. For $4\le q\le m/3$ this gives at most $1/(8(m-6))$, since $q^2(m-2q+2)$ increases there. For $q>m/3$ the bound is strictly below $12/m^2$. Both are below $2/(9m)$ for $m\ge54$ (using strictness in the second bound). For $m\ge96$ all nonalternating words that do not repeat a three-bit block therefore cost at most $1/(8(m-6))$.

**Equality at denominator three.** For $q=3$ and $m\ge8$ both $D_\pm\ge m/2$. On the right of the peak the line joining the indicated extremes is the actual range until the width reaches zero. Indeed any other signed difference starts at least $1/3$ lower or starts tied with no greater slope. Its slope is at most $m$, so it cannot overtake before displacement $1/(3D_+)$. The left argument is identical. These displacements stay inside $[0,1]$. Every pair of distinct extreme residues up to order occurs: take $w_i=\lfloor i/3+j/3\rfloor$ for $j=0,1,2$. The three residues give all cyclic shifts of the minimum and maximum. This proves the formula in the analytic range.

[Exact enumeration](../erdos142-binary-join/period_area.py) · [Output](../erdos142-binary-join/period_area.log) verifies the maximum and excludes other least periods for $14\le m\le55$. It partitions slopes by the fractions of denominator at most $m$, then partitions intercepts by $-ix\bmod1$. The string is constant in each open cell since $w_i=\lfloor ix+y\rfloor$ for an intercept $0\le y<1$. Its intercept measure is exactly $F(x)$. Boundary lines have zero area. Each cell width is affine between slope breakpoints, so midpoint integration with integer scaling by the common denominator is exact. The period test uses constancy of $w_{i+q}-w_i$, equivalent to periodicity of the gap string.

**Counting the expensive words only once.** On a common BF.1 remainder $Y$ injective modulo $q_0$ coprime to $(k-1)!$, use distinct odd heights divisible by $q_0$. Count words up to reversal as below. Let $T_3$ count the nonconstant period-three words across all heights, and let $e_l(Y)$ count ordinary increasing $l$-term progressions. Then
$$
 T_3\le2e_{\lfloor m/3\rfloor+1}(Y).
$$
Indeed the source sites at indices $0,3,6,\ldots$ have a constant gap, the sum of three consecutive gaps. The modular word has nonzero step, hence distinct sites. Fix a canonical orientation. The first two sites of that subsequence recover the full modular word by dividing the residue difference by three. Injectivity recovers all source sites, and any change of gaps recovers the height. Only two orientations of the ordinary progression are possible. This argument holds for any period $2\le q\le m$, replacing three by $q$ throughout.

For $m\ge96$ this bounds the period-three contribution to the summed phase bills by $(B_3(m)+o(1))2e_{\lfloor m/3\rfloor+1}(Y)$, with the smaller coefficient above on every other nonalternating word. Freeness at length $k$ alone does not bound the shorter count at the scale needed in (259).
