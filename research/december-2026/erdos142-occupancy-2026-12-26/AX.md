### AX. An improvement using the end occupancies of a genuine optimizer

The constant obstruction in AW.4 can be bypassed for a full optimizer with a positive lower bound on its penalty as a fraction of its score. We use additional partitions of a **middle interval** whose retained blocks fit in the unused capacities of AW.1. The sites left out have a cost controlled by the availability of unrestricted competitors.

#### AX.1 · The estimate

Fix $k$, a positive integer $r$ and define
$$
 a_r=\lfloor r\log_3 2\rfloor,\qquad
 \alpha_r=\frac{2k}{(k-1)2^{a_r}},\qquad
 \gamma_r=\frac1{32\cdot4^r}.
$$
Here $r$ is a construction parameter. Write $Q=N/n\to\infty$, $v,w>0$, $F=C_v(N)$, $d=e(B)/v$ for any actual optimizer $B$ attaining $F$. Then
$$
 \boxed{\displaystyle
 (3/4+\gamma_r)(1+o(1))Q C_w(n)
 \ \ge\ (3/4+\gamma_r)F+
    \left(3/4+\gamma_r-(1+o(1))\frac{v\log N}{w Q}\right)d
           -\gamma_r\alpha_r F .}                              \tag{222}
$$
The errors are uniform in the prices for fixed $r,k$. In particular for any fixed $\beta_0>0$ choose $r$ with $\alpha_r\le\beta_0/4$. If $d\ge\beta_0 F$ and
$$
                Q\ge\frac{(v/w)\log N}{3/4+\gamma_r/2},
$$
then
$$
 \frac{Q C_w(n)}F
    \ge 1+\frac{\gamma_r\beta_0}{4(3/4+\gamma_r)}-o(1).         \tag{223}
$$
Thus for such optimizers the sufficient scale is strictly below $4/3$ times $(v/w)\log N$ and the comparison also gives a fixed gain. At the original $4/3$ scale, asymptotic equality $Q C_w(n)/F\to1$ requires $d/F\to0$ for every choice of optimizers. These conclusions follow by substitution into (222).

#### AX.2 · Extra paths through the unused widths

Use sufficiently large dyadic $D$ in AW.1. For each integer $1\le u\le\gamma_rD$ put
$$
 x_j=\left\lfloor D/(3\cdot2^j)\right\rfloor+2^j u,
                       \qquad 0\le j\le r .
$$
Add a unit-weight path with boundaries
$$
 x_r,x_{r-1},\ldots,x_0,D-x_0,\ldots,D-x_{r-1},D-x_r .
$$
We verify (215) for the combined collection. The central block has width $h=D-2x_0$ strictly between $D/4$ and $D/3$ for large $D$. It misses the prefix and suffix of width $h$ because $x_0\ge h$. No old internal block has this width. The central widths are distinct as $u$ varies.

For $j<r$ put $L=D/2^j$ and $h=x_j-x_{j+1}$. Then
$$
   L/8<h<L/4,\qquad x_{j+1}\ge h,\qquad x_j+h\le L/2.             \tag{224}
$$
Indeed $h=L/6-2^j u+O(1)$ and $2^j u/L\le1/128$. The second inequality follows from $\lfloor L/3\rfloor-2\lfloor L/6\rfloor\le1$ and $u\ge1$. For the last, the terms in $u$ cancel and $2\lfloor L/3\rfloor-\lfloor L/6\rfloor\le L/2$, as is seen by considering $L\bmod 6$ for even $L$.

At this width any previous internal block comes from a dyadic node of length at least $4h>L/2$, hence at least $L$. Its center is at least $L/2$ from the left endpoint and at least $L/2$ from the right endpoint of the whole interval. Thus $[x_{j+1},x_j)$ fits between the old prefix and the first possible old internal block. Its reflection fits on the right. They are disjoint. The ranges $(L/8,L/4)$ are disjoint at different levels, and at the same level the widths decrease strictly with $u$. This proves (215). No weight on the omitted end intervals is needed.

#### AX.3 · Paying for missing sites by competing in the full interval

Each omitted end, after taking physical boundaries $b_i$, has length at most $\lceil x_r N/D\rceil$, which is at most $\lfloor N/3^{a_r}\rfloor$ for all sufficiently large $N$. Indeed $x_r/D\le(1/3+1/32)2^{-r}$ and $3^{a_r}\le2^r$.

For any interval $I$ of that size the degree bound on $B$ gives
$$
 \frac{k-1}{k}|B\cap I|\le |B\cap I|-e(B\cap I)/v
                                  \le C_v(|I|).
$$
One can place $2^{a_r}$ copies of an optimizer on $I$ in the full interval, in distinct rows modulo $3^{a_r}$ using all ternary residues with digits zero and one. As in AW.4 no progression crosses between them. Thus $2^{a_r} C_v(|I|)\le F$. This is where full interval optimality enters. Summing over the two ends bounds the number of omitted sites on each extra path by $\alpha_r F$.

Finally sum the row estimates from (217) before division by total path weight. Write $V'=V_D+\gamma_rD$. The site count on the left is at least $V'|B|-\gamma_r D\alpha_r F$. The expected total number of rows on the right is at most
$$
                V' Q+ O_r(Q\log(2D)),
$$
since each path covers at most $D$ slots and the combined arc mass is $O_r(D\log(2D))$. The total edge term is at most $e(B)\log N/(w Z)$, by (215), **without** multiplying by $V'$. Divide by $D$, use $|B|=F+d$, $V'/D=3/4+\gamma_r+1/(2D)$ and $DZ=(1+o(1))Q$ as in AW.3. Dropping $(F+d)/(2D)$ on the lower side proves (222).

**Scope for B1.** At $w=1$ the conclusion applies to shorter free ranks. At arbitrary $w$ it tests shorter scores. To use (223) on a given sequence one needs a uniform lower bound for $d/F$ there. Even a fixed gap between $F$ and the free rank does not by itself give that lower bound by the elementary deletion inequality, which only gives $d/F\ge (1-r_k(N)/F)/(v-1)$ when $v>1$. Moreover a higher lower bound for shorter ranks still has the opposite direction from the small-rank test (195).
