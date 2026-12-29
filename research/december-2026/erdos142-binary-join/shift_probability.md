### Independent shifts are exponentially unlikely at positive rank fraction

Use the pruned three-box set $G\subset[0,W)$ below, $m=M^d$, $g=|G|$, and fix $\alpha>0$. Fix any set $Y$ of $s$ indices of complete blocks of length $4W$ in $[0,N)$, with $sg\ge\alpha r_3(N)$. Independently choose $u_i$ uniformly from the integers in $[0,W)$ and place $4Wi+u_i+G$ in block $i$. With probability at least $1-\exp(-c s)$ there are at least $c s$ exact triples using mutually disjoint blocks, for some absolute $c>0$ and sufficiently large $N$ depending on $P,\alpha$. In particular the construction with a triple-free quotient below cannot be extended to positive rank fraction by typical independent shifts. The statement is for each fixed $Y$.

**Many target discrepancies.** There is a set $T\subset G-G$ of at least $(2M)^d/2$ values of magnitude below $W/4$. Work in tag zero, where fewer than $0.018m$ vectors were removed. Choose $x$ uniformly from $[0,M)^d$ integral, and independent uniform bits $e_i$. Set $y_i=M-1-x_i+e_i$ without wrapping. The probability of leaving the box is at most $d/M$. Conditional on the bits the map is injective, so with probability at least $1-0.036-d/M$ both vectors survive. Every pair of inputs $(x,e)$ gives a different vector $x-y$ by parity. Different such vectors yield distinct encoded differences by low-part separation and reduction in base $4M$. The tag cancels, giving magnitude below $FB^d+F<W/4$. Take all these successful differences as $T$, and put $p=|T|/W$.

**Enough index triples with bounded overlap.** Write $R_*=r_3(2W)$. The explicit digit bound in the residue estimate gives
$$
 \log(R_*/g)\ge(2+4\log 4-4\sqrt{2\log 2}-o(1))l,
 \qquad \log p\ge-(2+4\log 2+o(1))l.
$$
Indeed $\log F=2l+o(l)$ and $\log W=4l^2+o(l^2)$. Consequently $p(R_*/g)^2\to\infty$. Put $D=\lceil 1/p\rceil$. Any subset of at least $s/2$ indices has more than $sD$ index triples eventually. To see this apply the weighted quotient proof below with one unit per selected index. It uses only the bound $C_1(\lceil N/(4W)\rceil)\le2r_3(N)/R_*$, so applies to arbitrary indices. For $s'\ge s/2$ the lower bound is
$$
 \frac{s'}2\left(\frac{s'R_*}{4r_3(N)}\right)^2
 \ge\frac{s}{4}\left(\frac{\alpha R_*}{8g}\right)^2.
$$
Choose greedily a maximal family of index triples with maximum degree at most $D$. It has at least $sD/6$ edges, since otherwise fewer than half the indices are saturated and the unsaturated indices span more edges than the whole family.

**From shifts to a matching.** Mark a chosen triple $i<j<k$ if $u_i+u_k-2u_j\in T$. For $t=a-b\in T$ the low entries $b,a,a$ cancel the discrepancy. Each target occurs with probability at least $1/(100W)$ for large $W$ by taking $u_i,u_j$ in $[0.43W,0.57W]$ and solving for $u_k$. The mark probability is at most $p$ by fixing two shifts. Two distinct triples are both marked with probability at most $p^2$ by conditioning on all but one private index of each and using injectivity even at coefficient $-2$.

Let $X$ count marks and $Z$ count unordered intersecting pairs of marks. Then $\mathbb E X\ge s/600$, $\mathbb E X\le sDp/3$ and $\mathbb E Z\le sD^2p^2/2$. The maximum number $J$ of disjoint marks satisfies $J(X+2Z)\ge X^2$ by taking local minima of a random ordering in the intersection graph and applying Cauchy–Schwarz. Thus $\mathbb E J\ge(\mathbb E X)^2/\mathbb E(X+2Z)\gg s$. Changing one shift changes $J$ by at most one, since a matching loses at most one edge. The bounded differences inequality gives the claim.

**Limit.** This does not exclude a specially chosen assignment of shifts. The probability estimate does not support a union bound over all assignments, and the matching size is measured in blocks rather than individual sites. No uniform optimizer bound follows.
