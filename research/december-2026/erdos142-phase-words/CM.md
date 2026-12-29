### CM. Exact phase intervals for every fixed length

CL uses the fact that a free triple source contains no ordinary triple. For $k>3$ a source word may have zero second differences at several positions. We instead keep its whole sequence of gaps. All coordinates here are zero-based.

#### CM.1 · The two possible gaps

Let $A$ be $k$-free and use (431) with $h$ odd and $u$ a unit. Write a target progression in increasing order as $Y_j=2x_j+s_j$, with $0\le s_j<2h$ and $s_j\equiv(u-2)x_j+c\pmod h$. Its positive step $D$ satisfies
$$
 D=2(x_{j+1}-x_j)+s_{j+1}-s_j,\qquad
 D\equiv u(x_{j+1}-x_j)\pmod h.                               \tag{436}
$$
Hence all source gaps are congruent modulo $h$ and lie strictly between $D/2-h$ and $D/2+h$. They cannot be constant. A constant nonzero gap violates freeness even in reverse order, and a zero gap would require at least three copies of one site. Thus the gaps take **exactly** the two values $d,d+h$ with $d$ their minimum, possibly negative.

Let $w_j$ count the larger gaps before position $j$, so $w_0=0$ and $x_j=x_0+jd+hw_j$. Put $t=D-2d$. Occurrence of both gaps and (436) imply
$$
  0<t<2h,\qquad t\equiv(u-2)d\pmod h,\qquad
  s_j=s_0+jt-2hw_j.                                            \tag{437}
$$
In particular every block of $l$ gaps has either $\lfloor lt/(2h)\rfloor$ or $\lceil lt/(2h)\rceil$ large gaps. Indeed the count starting at $j$ is $\lfloor(s_j+lt)/(2h)\rfloor$. This excludes words with two blocks of equal length whose counts differ by two or more, before any phase search.

#### CM.2 · A whole-word lift test

For a given ordered word with these two gaps, try the at most two integers $t$ of (437) satisfying $2d+t>0$. Set $b_j=jt-2hw_j$. The allowed starting offsets are exactly the integers in
$$
        [-\min_j b_j,\ 2h-\max_j b_j),\qquad
        c\equiv s_0-(u-2)x_0\pmod h.                            \tag{438}
$$
Necessity follows from the bounds on $s_j$. Conversely (437) propagates the residue condition to every position and (438) places every offset in the required range. Thus each is one of the two permitted copies and the step is positive. No assumption of distinct source entries was used.

For $k\ge4$ at a fixed $u,c$ there is at most one lift of the ordered word. Subtract two lifts and divide by $h$. The differences form an integer progression in $\{-1,0,1\}$, hence are constant. A nonzero constant would place the entire lower lift at offsets in $[0,h)$. Equation (436) would then confine the gaps to an open interval of length $h$, impossible. For triples the word $(0,4,3)$ at $h=5,u=3,c=1$ lifts to both $(6,8,10)$ and $(1,8,15)$ on the free source $\{0,1,3,4\}$.

For each $u$ the number of target progressions summed over the $h$ phases is exactly
$$
                 \sum_{\text{ordered words}}\sum_t
                   (2h-\max_j b_j+\min_j b_j)_+.                \tag{439}
$$
Count words with two gaps as above, with repetitions permitted. Injectivity in CL.1 gives a unique source word for each target progression. The inner sum counts lifts with multiplicity even in the triple exception.

#### CM.3 · Charging a forced center once

In each candidate word choose one position $j$ where the gap changes, and let $\sigma=(x_{j-1}+x_{j+1}-2x_j)/h\in\{-1,1\}$. Every lift uses copy 1 at that center when $\sigma=1$ and copy 0 otherwise, by (432) on this triple. The argument of (432) only needs a nonzero defect there. For each site and sign let $I_{x,\sigma}$ be the union of the phase intervals (438) reduced modulo $h$ after subtracting $(u-2)x_0$, for words assigned to that signed center. Then
$$
 2|A|-r_k(N)\le
 \min_c\left(b(c)+\sum_{x,\sigma}1_{c\in I_{x,\sigma}}\right)
 \le \frac{\sum_c b(c)+\sum_{x,\sigma}|I_{x,\sigma}|}{h}.       \tag{440}
$$
Here $b(c)$ counts clipped sites as in CL. Delete the specified copies and clip. Every progression loses its assigned center. The last inequality averages the bill. Unlike summing (439), this charges a given copy only once even when it blocks many words. One may assign different $t$ values separately to eligible centers.

At a B1 first halving trim a maximum as in CL.2. The same boundary estimate applies for fixed $k$. For every unit and every assignment the phase intervals must then have total size at least $(2-o(1))h\delta g$. An independent upper estimate with strict relative slack would contradict the gap. The lift changes the target, so this need not lower the original cost (259). No such uniform estimate has been obtained.

The finite check enumerates the lifts from the floor formula and compares them with direct progression enumeration on all maxima of lengths $k$ through nine, for $3\le k\le6$, odd $h\le7$, all units and phases. Of 14,862 target progressions, 1,923 have at least one zero source second difference.
