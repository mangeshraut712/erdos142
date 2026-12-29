### BD. Odd defects and bipartite matchings

The question after BC is whether odd heights admit a small upper bound. We first solve the finite problem of choosing a pair from each word to make a matching bound as small as possible. We then quantify exactly where that approach needs new arithmetic input.

#### BD.1 · An exact choice of pairs at one height

Use the actual clipped mixed words of BA on the remaining source sites at height $h$. Let $\mathcal W_h$ consist of their supports. For any set $P$ of unordered pairs of distinct source sites, let $\mathcal F_h(P)$ consist of supports containing **no** member of $P$. Pairs in $P$ may have either parity pattern. Write $A_0,A_1$ for the even and odd sites of $A$.

Since $y_0+y_2-2y_1=\pm h$ and $h$ is odd, $y_0,y_2$ have opposite parity. Thus each support meets both sides, even with repeated entries. Choose **one** opposite-parity pair in each $W\in\mathcal F_h(P)$, with choices denoted by $\pi$. Make a bipartite graph $G_h(P,\pi)$ of the chosen pairs, merging duplicates. Let $\nu$ denote maximum matching size. Then
$$
 \boxed{\displaystyle
 c_h(P):=\min_\pi \nu(G_h(P,\pi))=\tau(\mathcal F_h(P)).
 } \tag{253}
$$
Here $\tau$ is the minimum number of sites meeting every support. For any projection, a vertex cover of the graph hits every support. Conversely, given a minimum support cover, choose a covered vertex in each support and pair it with any vertex of the opposite parity in that support. The same cover hits all chosen edges.

For completeness, in any such graph take a maximum matching and start alternating paths at unmatched even sites, using unmatched edges forward and matched edges back. Write $X,Y$ for the reached even and odd sites. No unmatched odd site is reached, since that would allow augmentation. All neighbors of $X$ are in $Y$, including the matched partners of reached matched even sites. The set $(A_0\setminus X)\cup Y$ covers the graph and contains exactly one endpoint of each matched edge and no unmatched site. This proves equality of minimum vertex cover and maximum matching, including the empty case. It also gives
$$
 c_h(P)=|A_0|-\max_{\pi,\,X\subseteq A_0}
                    (|X|-|N_{G_h(P,\pi)}(X)|). \tag{254}
$$
Indeed the complement of any $X$ on the even side together with its neighbors is a cover. The maximum is over choices at this height only. Computing a matching for a fixed choice is easy. Minimizing over choices still encodes the support cover problem.

For triples, when an endpoint and the center have the same parity one may replace that endpoint by the center in the selected pair. This can be decisive. At $n=6$, $N=12$, $A=\{1,2,4,5\}$ and $h=5$, the clipped mixed source words are
$$
 (2,1,5),\qquad(1,4,2),\qquad(4,2,5).
$$
The endpoint graph contains the disjoint edges $\{1,2\}$ and $\{4,5\}$. All three supports contain 2, so the optimized matching size is one. The set is free and maximum since each of the two consecutive blocks of length three contributes at most two sites. Every word has distinct entries. For even defect the argument can fail already at the first step, as $(0,4,10)$ has defect 2 and only even sites.

#### BD.2 · A simultaneous upper bound and its converse

Let $H$ contain $m$ heights and let $R_t$ have the meaning in BB.1. For integer $t\ge1$ and real $0\le a<t$ define
$$
 \Phi_{t,a}=\min_P\left[
 \frac{|P|}{t-a}+
 \sum_{h\in H}\min\left(1,\frac{(c_h(P)-a)_+}{t-a}\right)
 \right].
$$
One may replace the minima in (253) by any explicit choices to obtain a computable upper estimate. Put $K=\binom k2$. Then
$$
 R_t\le\Phi_{t,a},\qquad
 \Phi_{t,a}\le\left(1+\frac{Ks}{t-a}\right)R_s
 \quad\text{if }k(s-1)\le a<t. \tag{255}
$$
For the first inequality consider a feasible collection and fix $P$. At a selected height at most $c_h(P)$ words avoid $P$, because their projected edges form a matching for every choice. The other words each consume a different pair of $P$, even across heights. Thus the sum of $(t-c_h(P))_+$ on selected heights is at most $|P|$. The deficit from one of each summand in $\Phi$ is at most $(t-c_h(P))_+/(t-a)$. This proves the upper bound.

For the converse take the used pairs of any maximal collection at demand $s$. On unused heights the remaining supports have disjoint packing number below $s$, hence cover size at most $k(s-1)$ by taking the union of a maximal disjoint family. Equation (253) makes their summands zero. Each used height contributes at most one and accounts for at most $Ks$ pairs. In particular one can take $t=ks$ and $a=k(s-1)$, or $t=2ks$ and $a=ks$ for a constant factor independent of $s$. The change in demand matters.

#### BD.3 · How much a global pair set can save

For a pair $q$ write $D_q$ for the number of heights at which a support contains it. Put $D=\max(1,\max_q D_q)$ with empty maximum zero. If $c_h(\varnothing)\ge L\ge t$ for every height, then
$$
 \boxed{\displaystyle
 \Phi_{t,a}\ge m\min\left(1,\frac{L-a}{D(t-a)}\right).
 } \tag{256}
$$
To see this, let $d_h$ count the pairs of $P$ active at height $h$. Restoring the discarded words costs at most one endpoint per such pair, so $c_h(P)\ge L-d_h$. The summand at $h$ is at least $(1-d_h/(L-a))_+$. This follows directly for $d_h\le L-t$ and $d_h\ge L-a$, and by linear interpolation in between. Sum using $\sum_h d_h\le D|P|$. The objective is at least
$$
 |P|/(t-a)+\max(0,m-D|P|/(L-a)).
$$
Its minimum over nonnegative real $|P|$ occurs at zero or at the breakpoint, proving (256). In particular if $L-a\ge D(t-a)$ even the best global pair choice gives exactly $m$.

For triples on the consecutive heights $1,3,\ldots,2M-1$ there is a smaller bound on $D$ than the generic BA estimate. For $x,z$ of opposite parity, the third site must lie among
$$
 (x+z\pm h)/2,\qquad 2x-z\pm h,\qquad 2z-x\pm h.
$$
Each of these three signed families sweeps a **single** progression of length $2M$, because the signed heights are consecutive odd integers. For equal parity the first family is absent. Each value in one family determines the positive height uniquely. Freeness therefore gives
$$
 D_{\{x,z\}}\le
 \begin{cases}
 3r_3(2M)&x\not\equiv z\pmod2,\\
 2r_3(2M)&x\equiv z\pmod2 .
 \end{cases} \tag{257}
$$
A subset of these heights inherits the bound. For progressions with arbitrary offset use BA.5 instead. This estimate applies also before removing repeated sites.

#### BD.4 · The exact missing inequality at the B1 scale

Let $s=\lceil\delta g/(16k)\rceil$ as in (243). At any good height the full clipped family after $S,Z_h$ satisfies
$$
 c_h(\varnothing)\ge
 (2g-r_k(N)-b_h)/2-|S|-|Z_h|
 \ge(3/4-o(1))\delta g
$$
under B1, by deleting a support cover from both rows. Consequently (256) gives
$$
 \Phi_{s,0}\ge m\min(1,(12k-o(1))/D). \tag{258}
$$
A contradiction could be obtained by finding, from the arithmetic of the optimizer, a single $P$ and projections and cuts $X_h$ with
$$
 |P|+\sum_{h\in H}\min\{s,\ |A_0\setminus X_h|+
             |N_{G_h(P,\pi_h)}(X_h)|\}
 < ms\min(1,(12k-\epsilon)/D) \tag{259}
$$
for fixed $0<\epsilon<12k$ and sufficiently large selected lengths. One may use any proved upper bound for $D$ on both right sides. There is also a simpler route for **one** height. With no prior deletions and $P=\varnothing$, any cut of cost below $\delta g-b_h/2$ contradicts B1 directly. It need not reach the smaller demand $s$.

**Limitation.** By (253) the optimal local projection cost equals the original integral cover cost. Parity permits a matching certificate and improves the pair counts for triples, but it gives no automatic small cut. We have neither proved (259) nor found a sequence of B1 exceptions. The parity reduction works for all fixed $k\ge3$. Only (257) uses triple freeness.
