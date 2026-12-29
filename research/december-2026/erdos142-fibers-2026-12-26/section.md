### AF. A row construction for every divisor

The coprimality hypothesis in AD.2 can be dropped. For triples the same construction strengthens (140) inside a single residue class. The exceptional count now depends logarithmically on the divisor in the range below. The argument uses (57) on the original interval throughout.

#### AF.1 · Inverting the residue map

Fix $t=qa$ with $a,q$ positive integers. Write $[z]_a$ for the least nonnegative residue. For each row $i\in[0,q)$ and each of its sites $x=i+qu$, give $x$ the following $q$ targets
$$
 y=x+r_x+aj,\qquad r_x=[u-x]_a,\quad 0\le j<q.                    \tag{141}
$$
Equivalently these are exactly the integers in $[x,x+t)$ satisfying
$$
                        qy+i\equiv x\pmod t .
$$
Indeed this congruence is $y\equiv u\pmod a$. Within the competitor for one row a target determines the source uniquely, since two candidate sources would be congruent modulo $t$ in $(y-t,y]$. Different rows give separate competitors. For instance at $t=4,q=2,i=0$ the sources 0 and 2 give respectively $\{0,2\}$ and $\{3,5\}$. This resolves the collision in AD.2.

**Theorem.** For every fixed $k\ge3$, under (57) with $e>0$, $D\ge2$ and $v>1$, inequality (137) holds for **every** divisor $q$ of $t$.

**Proof.** Use a minimizing deletion $Z$ for $M_t$, clip the last $t$ places and let $U_i$ be the retained sites in row $i$. Their targets $Y_i$ fit in $[N]$ and $|Y_i|=q|U_i|$. Given an increasing target progression $y_n=y_0+nH$, let $x_n$ be its sources and $\lambda_n=y_n-x_n$. Then $\lambda_n=[(1-q)y_n-i]_t$. With $r=[(1-q)H]_t$,
$$
 x_n=x_0+n(H-r)+t\left\lfloor\frac{\lambda_0+nr}{t}\right\rfloor .
$$
If all sources are distinct, this is an ordinary progression in either direction or a W.1 word. The nonconstant pattern has positive area because the intercept can be shifted slightly up to make all finitely many floor inequalities strict, and a nonconstant pattern requires $0<r<t$.

There are at most $2e$ ordered ordinary words. The number of screened nonconstant words is $O_k(M_t)$ since the least positive weight depends only on $k$ and the deletion loss is nonnegative. Words using an old pair number $O_k(e)$ by fixing the pair, its positions and the pattern, which determines the starting value and gap. Each word belongs to one row and has at most $q^2$ images by specifying its first two targets. For repeated sources specify two coincident positions, the common source and its two targets. These determine the target progression and cost at most $\binom k2 m q^2$ across the rows. Thus
$$
 \sum_i e_k(Y_i)\ll_k q^2(e+M_t+m).
$$
Put $J=D-1$ and $d=e/v$. By (56) at $qv$, the positive part of $q|U_i|-m$ is at most $dJ(q^{1/J}-1)+e_k(Y_i)/(qv)$. Sum over rows and divide by $q$. Restoring at most $b+(e+M_t)/v$ sites, with $b$ as in AD.2, gives (137) since total variation times $m$ is the sum of positive deviations from $m/q$. This proves the theorem.

In a grid $c+sj$, $0\le j<T$, write $g=\gcd(q,s)$. It suffices that $g\mid c$ and $q/g\le T$ to apply the conclusion at some member of the grid. Indeed the indices giving multiples of $q$ form one class modulo $q/g$. In particular all moduli $q\le T$ coprime to the step qualify on a wholly cheap grid. There is no square cutoff.

#### AF.2 · A bound in each direction within the rows

Take $k=3$ under the same hypotheses. Use $U,h,Z,W$ from AE.1. For $q\mid t$ define $n_{+,q}(x)$ as in AE.1 with the partner condition replaced by **both partners congruent to $x$ modulo $q$**. More explicitly, use distinct screened triples of $U$ with unordered endpoints. Count defect $-2t$ at an endpoint and $+2t$ at the middle. For $R\ge1$ let
$$
 S=\{x\in U:x+t\notin U,\ n_{+,q}(x)\le Rv\},\qquad
 K=73e+2M_t+3m .
$$
Then
$$
 \boxed{\displaystyle
 |S|\le 6h+6dJ\big((24qR)^{1/J}-1\big)+\frac{K}{Rv}.}             \tag{142}
$$
The reflected statement uses the opposite signs, $x-t\notin U$ and clipping at the other end. The same deleted sites may be used in the original coordinates.

**Proof.** For each row take its base targets (141). For each $x\in S$ additionally include $y+t$ for every base target $y$ of $x$ satisfying $2(y-x)<t$. Denote the expanded set by $Y_i$. For $q\ge2$ at least $\lfloor q/2\rfloor\ge q/3$ targets qualify, since $r_x<a$. For $q=1$ the only row has $r_x=0$, and the target qualifies. All targets fit after the $2t$ clipping. Extra targets are distinct by base injectivity. An extra target $y+t$ coinciding with a base target would have base source $x+t$, by the congruence and the unique representative in $(y,y+t]$. This was excluded. Thus
$$
                  \sum_i |Y_i|\ge q(m-h)+q|S|/3.                 \tag{143}
$$
Every displacement is in $[0,3t/2)$ and still satisfies the target congruence. For a target triple write its displacements as $I,J',K'$ in increasing **target** order. Their second difference $I+K'-2J'$ is a multiple of $t$ strictly between $-3t$ and $3t$, equal to the negative of the source defect. At $2t$ at least one endpoint is extra and the middle is base. At $-2t$ the middle is extra and both endpoints are base. Therefore every distinct screened source triple of magnitude $2t$ that occurs is counted at a site of $S$ with the required sign and row. There are at most $Rv|S|$ such source triples.

For defect zero there are at most $e$ unordered endpoint triples. For magnitude $t$ the screened count is at most $2M_t$. Each positive magnitude contributes at most $36e$ further triples involving old pairs, as in (126). For each distinct source triple choose the target of the numerically smaller source endpoint and the target of the middle. The other endpoint is forced, even if the source order was reversed. This costs at most $(2q)^2$ choices. Repeated sources give at most $3m(2q)^2$ choices by specifying two positions and their common source and targets. Consequently
$$
              \sum_i e_3(Y_i)\le4q^2(K+Rv|S|).                   \tag{144}
$$
Set $P=Rv$ and $L'=dJ((24qR)^{1/J}-1)$. Apply (56) at $24qP$ to each row and use $C_v(N)\le m$. Summing and using (143) and (144) gives
$$
 q(m-h)+q|S|/3\le q(m+L')+\frac{4q^2(K+P|S|)}{24qP}.
$$
Divide by $q$ and move $|S|/6$ to the left. This gives (142).

#### AF.3 · Simultaneous divisors with the same witnesses

On the N.2 failure sequence take $t\le A$ with $M_t=O(e)$ and $r(t)=o(m)$. As in AE.2, $h\le |W|+O(d)$, $m=O(e)$ and $d/m\le1/D$. If $\log(24qR)\le J$, the number of retained sites deficient in either orientation, measured after restoring the clipped ends, is at most
$$
             2r(t)+O\big(|W|+d\log(24qR)\big).                   \tag{145}
$$
This follows by adding the two exceptional sets, including the two end strips, and using $\exp(z)-1\le2z$ on $[0,1]$. The screen always refers to $B$.

In particular take $|W|=o(m)$, $R=\exp(\sqrt D)$ and **any** divisor $q$ of $t$ with $\log q=o(D)$. All but $o(m)$ retained sites have more than $Rv$ counted incidences in each orientation within their row. The same witnesses work for every divisor of this $q$.

For example, choose $Q=\lfloor D^{3/4}\rfloor$ and let $q$ be the least common multiple of all divisors of $t$ up to $Q$. It divides $t$ and $\log q\le Q\log Q=o(D)$. Thus all divisors up to $Q$ work simultaneously, with common partner pairs per site and orientation. This improves the range, the coprimality restriction and the separate witnesses of AE.2. In fact **every $Q=o(D)$ suffices**. Write $F(n)=\operatorname{lcm}(1,\ldots,n)$. Then $F(2n)/F(n)$ divides $\binom{2n}{n}$. Indeed its prime factors correspond to powers $p^j\in(n,2n]$, at most one per prime. Such a power contributes one to the valuation of the binomial coefficient by counting multiples of $p^j$ in the factorials, and all other powers contribute nonnegatively. Iterating at powers of two and using $\binom{2n}{n}\le4^n$ gives $\log F(Q)\le 2Q\log 4$ by rounding up. Now $q\mid F(Q)$. On a grid of (118) only $o(T)$ heights need be excluded for overlap by AA.1.

**Remaining implication.** This is a necessary condition for cheap heights. It would obstruct a proposed wholly cheap grid if it forced too many local triples at $2t$ for the available partners. Even the crude capacity per site in a row of size $n$ is of order $n$ (one partner and the role determine the other). In the range above the average row size $m/q$ is $N^{1-o(1)}$, much larger than $Rv=N^{o(1)}$. The capacity comparison alone gives no contradiction. There is still no proof of N.12 or A1.

