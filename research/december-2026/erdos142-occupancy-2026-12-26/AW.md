### AW. A sharp partition bound for mixed prime strides

This improves the B1 comparison constant from $21/13$ to $4/3$. The word sharp concerns the partition weights with a capacity at each position and width, as defined below. It does not assert a sharp constant for progression-free ranks. There is also an exact finite version that counts only edges that can actually fit in a common block.

#### AW.1 · A weighted family of interval partitions

Take $D=2^l\ge2$ unit slots in $[0,D)$. Give half-open integer blocks $[i,j)$ nonnegative weights $f_{ij}$. Require incoming and outgoing weight to agree at every interior boundary. Write $V$ for the outgoing weight at zero. These weights are a sum of weighted partitions, since one can follow positive arcs from zero to $D$, subtract the minimum weight on that path and repeat until no arc remains. For each width $h$ and slot $x$ require
$$
        \sum_{i:\ i\le x<i+h} f_{i,i+h}\le1.                    \tag{215}
$$
The maximum possible $V$ is exactly
$$
                    V_D=3D/4+1/2.                              \tag{216}
$$
There is a maximizer with $\sum f_{ij}=O(D\log(2D))$.

**Upper bound.** Count the first and last blocks, with a single-block partition counted twice. Each width at most $D/2$ contributes at most two by the two endpoint capacities. For $D/2<h<D$ the two blocks at the ends overlap and thus contribute at most one together. Width $D$ contributes at most two. This gives $2V\le D+(D/2-1)+2$.

**Construction.** Give the full block weight one. Give each prefix and suffix of positive width at most $D/2$ weight one, and each of width strictly between $D/2$ and $D$ weight $1/2$. This has the required total at both endpoints. The excess incoming weight at each interior cut strictly to the left of the center is $1/2$. At each cut strictly to the right it is $-1/2$.

On every dyadic interval $[a,a+L)$ in the usual bisection of $[0,D)$ with $L\ge4$, let $c=a+L/2$. For each integer $1\le h\le L/4$ add both $[c-h,c)$ and $[c,c+h)$ with weight one if $h<L/4$, and weight $1/2$ at $h=L/4$. These internal blocks have net **outgoing** weight $1/2$ at all cuts left of the center and $-1/2$ at all cuts right of it, excluding the two endpoints. Indeed this is vacuous for length two. For the induction, the first quarter keeps the left child's $1/2$, its center gets $1/2$, and the second quarter changes from $-1/2$ to $1/2$ by the added unit. The center balances and the right side reflects. This proves conservation.

For fixed $h$, all internal blocks lie outside the two end blocks of width $h$, since each is at least $h$ from both ends of its own dyadic interval. Let $P$ be the smallest power of two at least $2h$. Every such center is a multiple of $P$ since $L/2\ge 2h$ and $L/2$ divides the center. Distinct dyadic nodes have distinct centers, so the intervals $[c-h,c+h)$ are pairwise disjoint. The prefix and suffix themselves satisfy (215), including when each has weight $1/2$. This proves feasibility. Each dyadic level adds at most $D/2$ total weight, proving the size bound.

#### AW.2 · Exact use of shared occupancy

Let $Q=N/n$, $1\le n\le N$ integral. Map slot boundary $i$ to $b_i=\lfloor iN/D\rfloor$. Give a width $h$ the prime set and weight
$$
 \mathcal I_h=\{p\text{ prime}: hQ/D\le p<(h+1)Q/D\},
 \qquad Z_h=\sum_{p\in\mathcal I_h}\log p.
$$
Take $Z=\min_{1\le h\le D}Z_h>0$. Even the full-width block uses the bin starting at $Q$. A mapped block of width $h$ has length at most $\lceil hN/D\rceil\le pn$ for every prime in its bin. Subdivision into $p$ rows gives at most $p$ nonempty arithmetic windows of length at most $n$.

For a set $B\subseteq[N]$ write $\mathcal E(B)$ for its increasing progressions by first site $x$ and step $j$. Define
$$
 \begin{aligned}
 R_D&=\frac1{V_D}\sum_{i,h} f_{i,i+h}
                    \sum_{p\in\mathcal I_h}\frac{p\log p}{Z_h},\\
 \omega_D(x,j)&=\frac1{V_D}\sum_h
   \frac{\sum_{p\in\mathcal I_h,\ p\mid j}\log p}{Z_h}
   \sum_{i:\ b_i\le x,\ x+(k-1)j<b_{i+h}} f_{i,i+h}.
 \end{aligned}
$$
All arc indices in these sums must be valid. For every $w>0$,
$$
 \boxed{\displaystyle
 |B|\le R_D C_w(n)+\frac1w
                 \sum_{(x,j)\in\mathcal E(B)}\omega_D(x,j).}     \tag{217}
$$
Indeed choose a partition proportionally to its weight, then a prime in each block proportionally to its log weight. The occupied sites are counted once. An edge is counted precisely if both extremes lie in the block and its step is divisible by the chosen prime. Apply the score inequality in every row and take expectations. Equivalently this follows just by summing over arcs, with no independence required.

The capacity (215) at the first occupied site bounds each inner sum by one. The bins are disjoint. Thus
$$
 \omega_D(x,j)\le \frac{\log\operatorname{rad}(j)}{V_D Z},
 \qquad
 R_D\le Q\left(1+\frac{\sum f_{ij}}{D V_D}\right).               \tag{218}
$$
Here $\sum_{i,h} h f_{i,i+h}=DV_D$ by covering the slots. Retaining both ends in (217) discards a charge whenever that particular edge would cross a block boundary.

#### AW.3 · The comparison and the B1 consequence

As $Q\to\infty$ take $D$ dyadic tending to infinity sufficiently slowly. For fixed $D$ the prime number theorem gives $Z_h=(1+o(1))Q/D$ uniformly over its finitely many bins. For each successive $D$ choose an increasing cutoff beyond which the relative errors are at most $1/D$ and $Q\ge D^2$, switching to that $D$ at its cutoff. This suffices uniformly in $N,n$ with no prime theorem for shrinking intervals. Thus $R_D\le(1+o(1))Q$ and $1/(V_D Z)\le(4/3+o(1))/Q$. If $v,w>0$ satisfy
$$
                   Q\ge(4/3)(v/w)\log N ,
$$
then
$$
                      C_v(N)\le(1+o(1))Q C_w(n).                \tag{219}
$$
Indeed apply (217) to a genuine optimizer and subtract $e/v$. The possible remainder is at most $o(1)e/v$, which is $o(C_v(N))$ by $k e\le v|B|$. This treatment of the remainder allows equality in the displayed cutoff. The errors depend only on $Q$ for fixed $k$.

In B1 take $v=H(M_0)$ and $w=1$. One may therefore use $T=(4/3)H(M_0)\log M_0$ in the mixed-prime comparison and subsequent minimization. The proof of AR also works with this choice of $T$. Keeping the former value in those sections makes their original quantifiers explicit. The leading coefficient in (200) does not change.

There is an additional quantitative test. For a fixed optimizer at $v$ with $e>0$, put $F=C_v(N)$, $d=e/v$, $t=v/w$ and $\overline\omega=e^{-1}\sum_{\mathcal E(B)}\omega_D$. For $0<\xi<1$,
$$
 R_D C_{v/t}(n)<(1-\xi)F
 \quad\Longrightarrow\quad
 t\overline\omega>1+\xi F/d.                                    \tag{220}
$$
This is (217) with the costs retained. In particular the witness on the left requires $Q<(4/3+o(1))t\log N/(1+(k-1)\xi)$ as $Q\to\infty$. The exact right side of (217) can be much smaller than the radical bound. Conversely small overlap forces a high shorter score. This is a restriction on possible witnesses, not a proof that enough of them exist.

#### AW.4 · Even partitions chosen after seeing an occupied set

There is a matching obstruction for the **mean actual edge charge** in this class of partitions. This time no positionwise bound such as (215) is assumed. Fix $k$ and let
$$
     Q=N/n,\quad Q/\log N\to\infty,\qquad Q\le(\log N)^C
$$
for fixed $C$. A permitted partition cuts $[N]$ into consecutive blocks. A block labeled by a prime $p$ has length at most $pn$ and costs $p$ rows. A progression is charged if it lies wholly in a block and its step is divisible by that block's label. Let $P$ be the total row cost. For fixed $0<\delta<1/20$ there are sets $B$ of size at least $N\exp(-O_{C,k,\delta}(\sqrt{\log N}))$ such that **simultaneously for every partition with $P\le(1+\delta)Q$**,
$$
  \frac{\#\{\text{charged progressions of }B\}}{e(B)}
          \ge \left(\frac{2}{3/2+8\delta}-o(1)\right)
                                  \frac{\log N}{Q}.              \tag{221}
$$
They satisfy every deletion comparison at price $H$ and $e(B)/|B|\sim H/(4(k-1))$. Partitions may depend on the entire set. The sets fail the insertion test for full optimality.

**Three regions.** Use the leftmost and rightmost $\lfloor\delta N\rfloor$ sites and a central region of the same length centered up to rounding. Form three lists of primes. The two end lists are identical, each containing
$$
              p\le(1/2+3\delta)Q
       \quad\text{or}\quad (1-3\delta)Q\le p\le(1+\delta)Q .
$$
The center list contains the intervening primes. In a permitted partition with the indicated cost, the total excess of the nominal lengths $pn$ over actual lengths is at most $\delta N$, since the lengths sum to $N$. Thus a block labeled by a center prime has length greater than $(1/2+2\delta)N$ and less than $(1-3\delta)N$. There is at most one. It contains the whole central region and cannot touch both end regions. If it exists the center and at least one entire end region have their own listed labels at every point. Otherwise both end regions have this property. These assertions allow all rounding for large $N$.

**Grouping the primes.** Put $L=\lfloor H/2\rfloor$ and $J=\lceil Q^2\rceil$. Divide each region into $J$ consecutive cells of lengths differing by at most one. Group each prime list in batches of
$$
       b=\left\lfloor
       \frac{\log(N/(\log N)^A)}{\log((1+\delta)Q)}
       \right\rfloor
$$
primes, allowing one final smaller nonempty group per list. The fixed $A$ will be taken sufficiently large in terms of $C,k$. Every group product is at most $N/(\log N)^A$. Since $b\sim\log N/\log Q$ and $Q/\log N\to\infty$, the total number of groups, including the repeated end list, is
$$
             G=(3/2+8\delta+o(1))Q/\log N
$$
by the prime number theorem. For each group and each cell of **its own region** we will put the same positive number of runs of $L$ sites inside that cell. Their step will be divisible by every prime of that group. All edges will be inside individual runs.

Assuming the placement, a region covered by its own labels has at most $P$ cells split by block boundaries. In every unsplit cell at least the runs of the group containing the actual block label are charged in full, including edges at all multiples of their generating step. There are $GJ$ group-cell pairs altogether. Each pair has the same number of edges. The two guaranteed regions therefore give a fraction at least $2(J-P)/(GJ)$, proving (221).

**Exact placement.** There are $GJ=O(Q^3)$ pairs. Assign them distinct residues modulo $R=3^d$, with $d=\lceil\log_2(GJ)\rceil$, using ternary digits zero and one. These residues have no nonconstant modular midpoint triple. Indeed the maximum representative is $(R-1)/2$, so a modular midpoint lifts to equality, and digit addition has no carries. Thus any ordinary progression of occupied sites stays within a single pair, by applying this argument to consecutive triples. Here $R=O(Q^5)$.

Within its cell the assigned residue gives a consecutive interval in the rescaled coordinate of length at least $\delta N/(2RJ)$ eventually. Set
$$
                D_0=\left\lfloor\frac{\delta N}{20RJL}\right\rfloor .
$$
Choose $A>7C+4(k-1)+5$ so each group product is at most $D_0$ eventually. For each pair take a multiple $d'$ of the product in $[D_0,2D_0]$. Starting at the first rescaled position, use runs $a+d'[L]$ with $a$ in a common triple-free subset of $[\lfloor D_0/4\rfloor]$. These fit. The digit sphere argument with bounded coefficients in AT.1 (take the coefficient bound two) supplies at least $D_0\exp(-O(\sqrt{\log D_0}))$ starts. In a midpoint equation the discrepancy of the three starts is a multiple of $d'$ of absolute value less than $d'$. Hence it vanishes and the starts agree. All edges are therefore exactly internal to single runs. This also proves the asserted size bound since $D_0=N/(\log N)^{O_{C,k,\delta}(1)}$ up to constant factors.

In each run the number of edges is $L^2/(2(k-1))+O_k(L)$. Each site has degree at most $k\lfloor(L-1)/(k-1)\rfloor<H$. Deleting any nonempty collection strictly decreases the score, since the number of edges removed is bounded by the sum of these degrees. In contrast a site nearest $N/8$ lies in no triple with two occupied sites for sufficiently small $\delta$, for instance $\delta<1/40$. In normalized coordinates the occupied sites are within $\delta+O(1/N)$ of $\{0,1/2,1\}$. A midpoint or an extrapolation of two of them is within $3\delta+O(1/N)$ of a multiple of $1/4$. A new $k$-term progression would include a consecutive triple through the new site. Thus insertion strictly improves the score.

**Interpretation.** For random partitions of expected cost $(1+o(1))Q$ the same bound on the mean charged fraction follows with $o(1)$ adjusted. Indeed $P\ge Q$ always, so $\Pr(P>(1+\delta)Q)=o(1)$ at fixed $\delta$. Letting $\delta$ be arbitrarily small shows that no constant below $4/3$ works uniformly for this charge even with the deletion property and adaptive randomization. Conversely (217)–(218) achieve $4/3+o(1)$ for every occupied set with positive edge count. The obstruction concerns charging entire internal progressions. It leaves open using a cheaper cover of the charged edges, changing the class of partitions, or exploiting unrestricted optimality.
