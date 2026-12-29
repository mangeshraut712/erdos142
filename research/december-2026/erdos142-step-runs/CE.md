### CE. Covering arithmetic segments with the same step

#### CE.1 · An upper test for (259)

Take a free source $A$ and use the actual retained words after clipping and any specified deletions. Choose heights $J$ to cover and optionally prepay some local sites and global pairs at total cost $c$, dropping all words they cover. Each remaining mixed target progression of odd step $d$ gives two ordered source segments, taking alternate positions starting at positions zero and one respectively. They have lengths $a=\lceil k/2\rceil$ and $b=\lfloor k/2\rfloor$, both with step $d$ whenever their length exceeds one. They may overlap. If their starts are $x,y$, the height satisfies
$$
                         h=|d-2(y-x)|.                         \tag{396}
$$
This follows by subtracting the first two target entries, allowing either row to come first.

For each step $d$ split $A$ into maximal runs of sites at spacing $d$ in the individual residue classes. A run has length $l\le k-1$. For a segment length $j\ge2$, group starts on this run into consecutive blocks of $j-1$ possible starts, using a shorter final block when necessary. There are
$$
                 f_j(l)=\left\lceil (l-j+1)_+/(j-1)\right\rceil  \tag{397}
$$
blocks. All segments in a block contain the pair given by the last possible start in the block and its successor at distance $d$. Indeed the first and last starts are at most $j-2$ steps apart. Thus one global pair pays for the whole block across all heights. For a singleton segment take its local site, keyed by height and site only.

Make a bipartite graph $G$ with one side for each segment position. A vertex stands for the specified resource, identifying equal resources within a side. Each residual word joins its two resources. Then
$$
                U_s(A)\le s(m-|J|)+c+\nu(G).                    \tag{398}
$$
A vertex cover pays for every word, and the bipartite cover theorem of BD.1 gives the bound. If the same resource appears on both sides the cover may overpay. A sufficient upper test for (259) is that the right side be below $ms\theta$ with a valid multiplicity bound. In particular a uniform failure of this test requires a matching of at least $ms\theta-s(m-|J|)-c$ edges for every preprocessing choice. These edges are distinct in their chosen resources within each side, not necessarily in all their sites.

For $k\ge4$ both resources are pairs of gap $d$, so the graph splits by step. Write $n_j(d)$ for the number of active blocks on the length-$j$ side, counting sides separately when $a=b$. Then
$$
        \nu(G)\le\sum_d\min(n_a(d),n_b(d)),\qquad
        n_j(d)\le\sum_{\text{runs at }d} f_j(l).                 \tag{399}
$$
Only steps of residual words need be used. For equal lengths the two arguments of the minimum refer to the two different positions. For triples, keeping singleton vertices shared across steps is important. Splitting them by step still gives an upper bound.

**Limitation on BF moduli.** On the injective family of BF each selected pair has index distance two in the word. Its middle site is uniquely determined by the midpoint residue, and its absolute second difference fixes $h$. Consequently these pair vertices cannot serve different heights there. The singleton vertices already specify the height. Thus on this family the graph separates by height. To save by sharing on such a modulus one must allow other resources, for example prepaying pairs at other index distances before (398). This restriction follows from arithmetic, independently of the matching calculation.

#### CE.2 · An upper bound on the independent-shift alternative

Return to (390) with fixed minimum ordinary covers removed. For each $t$ write $A_t$ for the resulting free row in shifted source coordinates, before multiplying by two. For $j\ge2$ write $P_j(t,d)$ for the starts of length-$j$ segments of step $d$ in $A_t$. A run contributes exactly $(l-j+1)_+$ starts. Suppose $k\ge4$. For ordered shifts $t,u$ and $h\in H$, form two graphs by the block rule, one for each choice of starting row. Keep only words at this height. Let $v(t,u,h)$ be the sum of their matching numbers. A cover in either graph can be implemented by deleting one endpoint of each selected pair in the specified row. Hence
$$
 \sum_{t,u\in I}\sum_{h\in H}v(t,u,h)
       \ge |H|\sum_{t,u\in I}(B-c_t-c_u)_+.                     \tag{400}
$$
Indeed the remaining target is free and each payment here deletes only one target site. The positive part is taken separately for each test.

For $j=a,b$ put $p_j(d)=\sum_{t\in I}|P_j(t,d)|$ and $q_j(d)=\sum_{t\in I}\sum_{\text{runs of }A_t\text{ at }d} f_j(l)$. Then the left side of (400) is at most
$$
 2\sum_{d\ {\rm odd}}\min\{p_a(d)p_b(d),          |H||I|q_a(d),\ |H||I|q_b(d)\}.                       \tag{401}
$$
For one orientation and one step, each ordered pair of starts with their row shifts determines at most one height by (396), and at that height supplies at most one edge. This gives the product bound. Alternatively each block on the first side is used at most once per matching for each choice of opposite shift and height, and likewise on the second side. Exchanging the two rows in the sum gives the factor two. One can sharpen the product by counting only pairs satisfying (396) with $h\in H$ and the required sign.

In particular if $I$ is the cheap family of CD.4 with $|I|\ge M/2$, (401) must be at least $M^3 B/8$. This is a common-step test even at $k=4$, where prefix recovery alone lost one parameter. It counts matching edges with test multiplicity, not distinct four-site words. The derivation gives no uniform estimate below the threshold and does not exclude the expensive-shift alternative.

### DE. Paths of usable pairs in the doubled rows

For every $k\ge3$ use a free source $A$ injective modulo an odd $q$ and positive odd heights $h\in H$ divisible by $q$. Use the actual clipped rows $2A,2A+h$ in $[0,N)$. For $x,x+d\in A$, $d>0$ odd, find the unique $y\in A$ congruent to $x+d/2$ modulo $q$ if present. Set
$$
 s'=2y-2x-d,\quad h=|s'|,\quad b=2x+h{\bf1}_{s'>0}. \tag{516}
$$
Keep $(x,d)$ if $h\in H$ and $b+2d<N$. Join it to $(y,d)$ if that vertex exists.

These vertices correspond exactly to physical odd-step triples $b,b+d,b+2d$ across all heights. Indeed the copy labels alternate and (516) solves the middle equation with the correct sign. A retained successor necessarily has middle $x+d$ by injectivity. Its sign reverses and its start advances by $d$. Conversely every extension by one physical site yields that successor. A predecessor is unique since its start is fixed. Thus components are directed paths, and a path of $t$ vertices gives a maximal physical run of length $L=t+2$.

Every word of length $k$ has odd step by source freeness. Each run has $L\le2k-2$ since otherwise its alternate entries give $k$ source terms. Write $N_j(h)$ for the number of length-$j$ physical odd-step progressions at height $h$. The number of paths at $h$ containing words equals
$$
 R_h=N_k(h)-N_{k+1}(h),\qquad
 U_s\le\sum_h\min(s,R_h). \tag{517}
$$
Indeed each long run contributes one to the difference and has at least two common positions in all its length-$k$ windows. One source payment there suffices. In particular even before a B1 assumption $R_h$ is at least the clipped target size minus $r_k(N)$ by paying a physical site per run.

[Check](../erdos142-row-matching/combined.py) · [Output](../erdos142-row-matching/combined.log). Across 1,200 seeded tests for lengths three through eight the paths reproduce all 2,588 words in 2,039 long runs. In 128 runs the length bound is attained.
