### AE. Local degrees at twice a cheap height

For triples, (125) controls a total bill. The following test identifies **which sites must participate**, with a specified sign and a restriction on both partners. It uses the same supporting power (57). There is no primality or exact-divisor condition.

#### AE.1 · A finite bound for one orientation

Take $k=3$, (57), $D\ge2$, $J=D-1$, $e>0$, $v>1$. Write $t=ap$ with positive integers $a,p$, allowing $p=1$. Fix integers $\ell,w$ with
$$
 \gcd(1+a\ell,p)=1,\qquad 1\le w\le\lceil p/2\rceil .
$$
Write $\|b\|_p$ for distance to the nearest multiple of $p$. Take a minimizing deletion $Z$ at $t$, and allow **any further deletion** $W\subseteq B$. Set
$$
 U=(B\setminus(Z\cup W))\cap[0,N-2t),\qquad h=m-|U|.
$$
Use the empty set if the interval is empty. For $x\in U$ count screened distinct triples in $U$ with unordered endpoints and distinguished middle role, using the original old pairs of $B$ for the screen. Define $n_+(x)$ by counting only

* triples with endpoint sum minus twice the middle equal to $-2t$ if $x$ is an endpoint, or $+2t$ if $x$ is the middle,
* with $\|\ell(y-x)\|_p\le 2w-2$ for **each** other site $y$.

These signs are those corrected by moving $x$ to the right by $t$. For $R\ge1$ put $S=\{x\in U:x+t\notin U,\ n_+(x)\le Rv\}$. Then
$$
 \boxed{\displaystyle
 \frac{w}{2p}|S|
 \le h+dJ((16R)^{1/J}-1)
       +\frac{8(73e+2M_t)+24m}{16Rv}.}                         \tag{139}
$$
Reflection gives the opposite signs with $x-t\notin U$ and the first $2t$ places clipped instead. The same $Z,W$ work after reflection.

**Proof.** For a phase $c$ let $i(x)=[\ell x+c]_p$. Use all images $x+ai(x)$ of $U$ and, only for $x\in E=\{x\in S:i(x)<w\}$, add $x+a(i(x)+p)$. All fit. An equality of images forces equal source residues modulo $p$ by the gcd condition, hence equal base labels. A collision between sheets would require $x+t\in U$ for an extra source. Thus the set $Y$ has $m-h+|E|$ sites.

For a target triple in increasing order write its source roles as $x,y,z$ and its actual labels as $i,j,b$. The source roles form a progression modulo $p$ by the same gcd condition. Hence $i+b-2j$ is divisible by $p$. Its absolute value is at most $2(p+w-1)<3p$. The source defect is $-a(i+b-2j)$.

When $i+b-2j=2p$, both endpoints have labels at least $p-w+1$, the middle has label at most $w-1$, and at least one endpoint is extra. When the value is $-2p$, the middle is extra and $i+b\le2w-2$. In either case every other label is within cyclic distance $2w-2$ of an extra label, by subtracting $p$ from the high labels. Thus each screened distinct extreme triple charges an incidence counted at an extra source in $E$.

For distinct sources a fixed unordered endpoint pair and middle have at most eight images by choosing one sheet per site. Defect zero uses at most $e$ source triples. At magnitude $t$ the screened count is at most $2M_t$ by nonnegative score loss. At either positive magnitude at most $36e$ triples use old pairs by (126). Repeated sources cost at most $24m$ by fixing the coincident roles, their source and the three sheet bits, since the remaining target value is forced. Therefore
$$
 e_3(Y)\le 8(73e+2M_t+Rv|E|)+24m.
$$
Apply (56) at $16Rv$, bounding $C_v(N)$ by $m$. Absorb $|E|/2$ and average over the $p$ phases. Membership of $S$ was independent of the phase, so the mean of $|E|$ is $w|S|/p$. This proves (139).

**Width matters.** At $p=2,w=2,a=2,\ell=1,c=0$ the sources $1,10,7$ with labels $3,0,3$ produce $7,10,13$ from defect $-3t$. Neither extra source has its translate by $t=4$ among the three. Thus allowing all widths breaks the two-magnitude count.

#### AE.2 · Consequences on the selected sequence

Suppose $M_t=O(e)$ and $t\le A$ on the N.2 failure sequence. By W.2 the two end strips of length $2t$ cost $o(d)$ sites (or use the interval bound there at twice the length). Also $|Z|\le(e+M_t)/v$, $m=O(e)$ and $d/m\le1/D$. For $\log(16R)\le J$, (139) gives
$$
 |S|=O\!\left(\frac p w (|W|+d\log(16R))\right).                \tag{140}
$$
To count in $B\setminus(Z\cup W)$ without clipping, add back the boundary exceptions. Sites with a translate present cost at most $r(t)$ more exceptions in each direction. The retained triples only increase when the boundary is restored.

On every grid of (118), $r(t)=o(m)$ outside $o(T)$ heights by AA.1. At **each cheap height outside that exception**, whenever
$$
 |W|+d\log(16R)=o(mw/p),\qquad \log(16R)\le J,
$$
all but $o(m)$ retained sites have more than $Rv$ incidences **in each orientation**. This holds for each allowed multiplier separately, with a uniform bound on the number of exceptions. The exceptional sites can depend on the multiplier and on $W$. For instance take $w=1$, $p\le D^{1/3}$, $\ell=1$ when admissible and $R=\exp(D^{1/3})$, $W=\varnothing$. Both partners must then lie in the very same residue class as the site. More generally for any divisor $p$ one can take $w=\lceil p D^{-1/3}\rceil$ for sufficiently large $D$ and the same $R$. This gives a shrinking window even at large prime heights.

**Simultaneous small divisors.** With $W$ empty and $R=\exp(D^{1/3})$, the same $m-o(m)$ sites pass both orientations for **all** $p\mid t$ up to $D^{1/4}$ with $\gcd(1+t/p,p)=1$, taking $w=1,\ell=1$. Indeed remove overlap and boundary exceptions just once. Summing (140) over these divisors costs $O(dD^{1/3}D^{1/2})=O(mD^{-1/6})$. The partner pairs need not be common across divisors.

In particular a proposed cheap grid can be ruled out by finding, outside the overlap exceptions, a positive proportion of sites deficient in just one of these two local counts, even after an allowed further deletion. For this test the counts may be taken directly in $B$ if $W$ is empty, by monotonicity and $|Z|=O(d)$. The argument gives no upper bound forcing such a deficiency. Abundant triples at $2t$ remain compatible with a cheap grid avoiding doubles. A1 and N.12 remain open.

