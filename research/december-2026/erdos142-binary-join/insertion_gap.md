### A large insertion gap on residue classes of a genuine score maximizer

For triples put $L=\log\log n$ and use the price $H(n)$ from A1. There are absolute constants $c,\beta>0$ such that for every sufficiently large $n$ one can choose $H(n)\le v\le H(n)^2$ with the following property. Set $m=\lfloor(\log n)^\beta\rfloor$. For every maximizer $A$ of $C_v(n)$, all but a vanishing fraction of the integers $q\in[n/(2m),n/m]$ have the following property, with exceptions allowed to depend on $A$.

For all but $o(|A|)$ sites $x\in A$ there are at least $m^{1-o(1)}$ distinct holes $x+tq\in[0,n)\setminus A$ with $0<|t|\le 5m/L$, each completing at least
$$
 v\exp(c\sqrt L)
$$
distinct triples with two points of $A\setminus\{x\}$. At fixed good $q$ the counted holes for different retained $x$ are disjoint. Every occupied point has degree at most $v$ by deletion optimality. If A1 fails for triples, the same winners on the failure sequence have $C_v(n)\ge(1+\delta)r_3(n)$ for fixed $\delta>0$ by monotonicity.

**Selecting the price.** Uniformly for $H(n)\le z\le H(n)^2$,
$$
 r_3(n)\le C_z(n)\le r_3(n)\exp(O(\sqrt L)).
$$
Indeed use the prime-power comparison in the sparse test at $a=\lfloor n/(\log n)^{20}\rfloor$, since $z\log n=O((\log n)^{17})$. The separated digit product gives $r_3(n)\ge r_3(a)r_3(\lfloor n/(2a)\rfloor)$, and the elementary digit lower bound in the repeated-box argument gives the estimate. Divide the log price interval into consecutive steps $c_0\sqrt L$ discarding a possible final remainder. For sufficiently small fixed $c_0>0$ the total log variation bound implies some step with endpoints $v,w=v\exp(c_0\sqrt L)$ satisfies $C_w(n)\le2C_v(n)$, since $\log H(n)\sim8L$.

**Preparing columns.** Write $g=|A|$. Degree control gives $C_v(n)\le g\le3C_v(n)/2$. In particular $g/n$ is smaller than every fixed inverse power of $\log n$ by the triple density estimate used in AY.4. Each pair of sites collides modulo at most $2m$ candidate moduli by counting quotients of its difference. Thus the averaged proportion of collision participants is $O(m^2g/n)=o(1)$. Remove them at a good modulus. Also trim both ends by $\lceil6n/L\rceil$ sites of the ambient interval. This costs $o(g)$ members since on an interval of length $a$ the restriction has size at most $3C_v(a)/2$, and packing score copies at spacing $2a$ indexed by a triple-free set gives $C_v(n)\ge C_v(a)r_3(\lfloor n/(2a)\rfloor)$. Call the remainder $Y$. For every $x\in Y$ no other member of the original $A$ has its residue.

Write $x=qz_x+y_x$ with $0\le y_x<q$. Put $J=\lceil L\rceil$, $R=r_3(\lfloor m/2\rfloor)$ and $B=\lfloor R/J^3\rfloor$. The same product with high digits at multiples of $2q$ gives $C_w(q)\le C_w(n)/R\le2g/R$. The digit estimate gives $\log(m/B)\le O(\sqrt{\beta L})+O(\log L)$ with absolute constants. Fix $\beta$ small enough that this is below $c_0\sqrt L/3$ eventually.

**Forcing many insertions.** For each integer $B\le b\le2B$ partition $Y$ by
$$
 \left(\lfloor Jz_x/(2m)\rfloor,\ z_x\bmod 2b\right).
$$
There are at most $2bJ$ cells. On each cell take all ordinary triples of the residues $y_x$ and strip vertices of degree below $w/2$ until none remain. If the number of stripped vertices in a cell is $u$, they span at most $wu/2$ triples by charging to the first removed vertex. Thus $u/2\le C_w(q)$, and over all cells at most $8bJg/R=O(g/J^2)$ vertices are stripped. By counting incidences, all but $O(g/J^2)$ sites of $Y$ survive for at least half the values of $b$.

Fix a surviving site and divisor. For a residue triple with ordered sources $a,d,e$ put $h=z_a+z_e-2z_d$. Then $2b\mid h$ and $|h|<4m/J$. Replace the chosen site by its translate by $tq$, where $t=-h$ at an endpoint and $t=h/2$ at the center. This creates a nonconstant exact triple because the residues are distinct. At most $v$ incident triples have $h=0$. Every other translation lies in the interval by trimming, is a hole by injectivity, and has $b\mid t$. There are at most $8m/B$ possible nonzero translations. Different incident residue triples producing the same translation give different completing pairs. Thus some translation gives at least
$$
 (w/2-v)B/(8m)\ge v\exp(c_0\sqrt L/2)
$$
completions eventually. A fixed nonzero $t$ can serve at most $4m/B$ divisors by counting $|t|/b$. The site therefore has at least $B^2/(8m)=m^{1-o(1)}$ such holes, proving the assertion.

**Scope.** This conclusion is unconditional at a selected price. To exclude A1 failure one must still connect this insertion gap to the fixed excess over rank. For the separate (259) route, the triple cap-degree bound and (258) already force $3(X+P)\ge(36-o(1))s\sum_h(1-c_h)$ under B1 on the good list, by the direct rounding inequality. Merely optimizing the coefficients of the preceding rounding test cannot resolve that contradiction without an independent structural estimate.

A [finite check](../erdos142-binary-join/insertion_gap.py) verifies the three translation rules, divisibility and distinctness for small moduli, including even moduli. See [output](../erdos142-binary-join/insertion_gap.log). It does not test the asymptotic estimates.
