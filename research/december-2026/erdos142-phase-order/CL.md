### CL. Ordering residues before doubling

For triples there is a way to suppress some of the odd rows of CJ without having to pay for them. It changes the target construction, so a saving in this section is a test of the halving gap directly. It need not be a saving on the unmodified words of (259).

#### CL.1 · Exact surviving rows

Take a triple-free source $A$ of nonnegative integers and a positive odd $h$. For a unit $u$ modulo $h$ and a phase $c$, write
$$
 r_x=[(u-2)x+c]_h,\qquad Y_{x,i}=2x+r_x+ih\quad(i=0,1),       \tag{431}
$$
using least nonnegative residues. All $2|A|$ sites are distinct. Equality implies $x=z\pmod h$ since $Y_{x,i}=ux+c\pmod h$, hence equal offsets and $2(x-z)=(j-i)h$, forcing $i=j$ and $x=z$.

Consider a target progression with source endpoints $x,z$ and center $y$. Then $D=x+z-2y$ is divisible by $h$. The offsets from $2x$ lie in $[0,2h)$, so $|2D|<4h$. Zero is impossible by source freeness and the availability of only two copies per site. Thus $D=\pm h$, and the endpoints differ by parity.

For each such source word put $q=(r_x+r_z-2r_y)/h\in\{-1,0,1\}$. A lift requires
$$
                    i_x+i_z-2i_y=-2D/h-q.                     \tag{432}
$$
This is feasible precisely when $q\ne D/h$. Indeed the impossible value on the right has magnitude three, while all remaining cases have magnitude one or two. Any solution gives a nonconstant progression since $x\ne z$ and the map is injective. In every lift the center copy is 1 for positive $D$ and 0 for negative $D$. The argument includes $x=y$ or $y=z$ since occurrences may take different copies.

In particular a word disappears precisely when
$$
              D(r_x-r_y)>0\quad\text{and}\quad D(r_z-r_y)>0.   \tag{433}
$$
For positive $D$ the two differences sum to $h$ exactly when both are positive, by the strict bounds on their magnitudes and divisibility. Negation proves the other sign. The ordinary lift $u=2$ has constant residues and loses no rows.

#### CL.2 · A phase sweep and the original rank margin

Let $C_+(c),C_-(c)$ consist of the centers of surviving positive and negative words, respectively. With $b(c)$ the number of sites of (431) outside $[0,N)$, deleting the indicated center copies gives
$$
  2|A|-r_3(N)\le \min_c\{b(c)+|C_+(c)|+|C_-(c)|\}.           \tag{434}
$$
The two center sets may overlap. Each sign charges only one copy. One may instead pay twice the size of any source cover of the surviving words, or combine the payments.

There is a closed expression for the average center cost. For each nonempty signed list at $y$ and fixed $u$, let $m_{y,+}$ be the largest $[(u-2)(x-y)]_h$ over both endpoints of all positive words there. For the negative list use $[(u-2)(y-x)]_h$. If any difference on a list is zero set its $m$ equal to $h$. Empty lists have $m=0$. Then
$$
      \frac1h\sum_{c=0}^{h-1} (|C_+(c)|+|C_-(c)|)
                       =\frac1h\sum_{y,\pm}m_{y,\pm}.          \tag{435}
$$
In the positive case all comparisons succeed exactly when $r_y<h-m_{y,+}$, since no positive residue increment may wrap. In the negative case all succeed exactly when $r_y\ge m_{y,-}$. These statements for nonempty lists also handle zero differences by the convention above. Thus the phases charging each signed center form one cyclic interval. The minimum in (434) with no clipping can be found by sweeping the ends of these intervals, keeping the common phase. The minimum may be strictly smaller than the average.

At a B1 first halving take a genuine maximum of size $g$ and trim the suffix to $2x+2h-1<N$. In the range (234) this costs $o(\delta g)$ by AZ.4 and removes clipping uniformly. Each phase and unit must then leave at least $(2-o(1))\delta g$ charged center copies by (434). In particular a bound below that scale with fixed relative slack on either the minimum or the average in (435) would exclude the gap. On the BF injective family choosing $u=3$ with $3\nmid h$ ensures no zero increment for three distinct entries. Repeated entries are already excluded there. This does not force the increments to be small or their charging intervals to miss a common phase.

#### CL.3 · A strict saving after a common trim

In zero-based length ten take $A_0=\{0,1,3,4,9\}$, a maximum by the finite search excluding all six-site subsets. Use $N=20$, $h=5$ and the common trim $A=\{0,1,3,4\}$. The ordinary lift with $c=0$ needs two physical deletions, whereas $u=3,c=0$ gives $\{0,3,5,8,9,12,14,17\}$ and needs none. The latter is free by checking the midpoint of every pair. This example has a large boundary loss relative to the saving and supplies no asymptotic contradiction.

The checks compare (433) to direct target enumeration and test the forced center copy for all maxima in lengths four through fourteen, odd heights from three to the length, all units and all phases, both before and after the common trim. Each pass has 16,078 parameter choices.

### DI. A degree test for averaged covers

Use BF.2 for any $k$, with distinct labelled supports at each height, and $K=\binom k2$. Fix $J$ before ordering. At each height use a marginally uniform site order with arbitrary dependence across heights. Write $d_h(x)$ for the original local row degree and $M$ for the expected minimum payment in (522), before rounding. Then
$$
 M\ge\sum_{h\in J,x}\frac{\min(d_h(x),K)}{kK}. \tag{527}
$$
In fact any pair belongs to at most $K$ labelled rows. Orient the pair in a prescribed direction and fix its two slots. BF.2 determines every residue and thus every site, then the absolute second difference determines the height. In each group of $u$ rows won by one site put total weight $\min(1,u/K)$ uniformly on the rows. A surviving group costs one locally and every paid pair removes weight at most one. Thus even adaptive payment costs at least the total weight. At each site mark any $\min(d_h(x),K)$ incident rows before ordering. Each is won with probability $1/k$, and the group weight dominates the number of marked wins divided by $K$. This proves (527).

For triples a strict test below $s|J|$ via (522) or (525) therefore needs some height with
$$
 n_1+2n_2+3n_{\ge3}<9s, \tag{528}
$$
where $n_i$ counts sites of degree $i$. Indeed (525) bounds the common-order adaptive cost from above. This applies before initial pair payments, after any fixed local preprocessing. In particular the smaller active parity alone then costs below $9s/2$, within the BF.3 common deletion allowance for large lengths. This screen does not apply to optimized deterministic orders.

**Separation for every fixed length of progression.** Take $m,r\ge1$, $B=8k$, and an odd $q>100kB^{mr}$ coprime to $(k-1)!$. Assign $r$ distinct indices from $0,\ldots,mr-1$ to each of the first $m$ odd multiples $h_i$ of $q$ (indexed by arm). Take the union of arms
$$
 a_{ij}=jB^i+\lfloor j/2\rfloor h_i,\qquad 0\le j<k.
$$
Choose the interval large enough to avoid clipping. Modular second differences lift exactly on representatives $jB^i$ by size. Base separation forces every digit separately to be affine, since the lowest nonzero coefficient would have magnitude below $B$. A nonconstant digit in $[0,k-1]$ traverses its full range, forcing all other digits zero. Thus only whole arms or reversals occur. They have absolute second difference $h_i$, so the source is free. Each arm occurs at its assigned height by lifting to $j(2B^i+h_i)$. Each height costs exactly one by paying for site $0$ locally, while every pair occurs only once. Thus adaptive pairs cannot improve the average, at least $r(k-1)/k$ per height from private winners. For fixed $m$ and $r\to\infty$ this separates the two tests at every integer demand $1\ll s=o(r)$ tending to infinity. Even the scale $s=\lceil |A|/(16k\log\log N)\rceil$ works if $q=1+100k!B^{mr}$ and $N=4kmq$. These sources are sparse and the construction does not address maximality or BF.3 growth of $m$.

[Check](check.py) · [Counts](checks.log).
