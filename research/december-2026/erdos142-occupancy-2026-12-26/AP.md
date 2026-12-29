### AP. Exact row restrictions still leave a gap

**Theorem.** For each fixed $k\ge3$ there are nonempty families $\mathcal F_n\subseteq 2^{[n]}$ of actual sets with the following properties. Denote their free ranks by $R(n)$ and their score maxima by $S_v(n)$. All progressions and all costs are the ordinary ones on the integer interval.

1. The families are closed under subsets and **all complete residue rows**, rescaled to start at zero. At every node one may subdivide again. The rank is subadditive with increments zero or one. It agrees with the ordinary rank on any prescribed finite initial range and is $n\exp(-O_k(\sqrt{\log n}))$ or larger for all large $n$.
2. The first comparison of B1 holds with $S,R$. There are infinitely many starting lengths with fixed excess where B1 selects the starting length itself, with the required simultaneous density gains.
3. At each of these selected lengths, for every $t\ge1$ and $0<\eta<1$, **every** qualifying prime is less than $t$. In particular $W=O(t)$ uniformly. The same set gives the full score throughout its nonfree branch, and all of its row sizes, occupied pairs, internal progressions and intersections across moduli are exact.

The restriction is on which sets may compete. This is a separation of hypotheses, not a claim that $R=r_k$ at large lengths. In fact the construction deliberately leaves much better unrestricted competitors. It tests whether arguments using only the listed hypotheses could force the prime weight. It improves on the separate numerical step tables in AN.

#### AP.1 · A rank with small but persistent drops

Use base-two logarithms in the construction. Choose a fixed $A$ sufficiently large as specified below. For real $x\ge1$ put $z=\log_2 x$ and set
$$
 f(z)=\frac1{16}\sum_{i\ge8}
 \min\{1,\max\{0,(z-2^i+i/2)/(i/2)\}\},\qquad
 D(x)=2^{-A\sqrt z-f(z)}.
$$
The disjoint ramps have widths $i/2$ and end at $2^i$. Thus $f(z)=O(\log(2+z))$, $D$ is nonincreasing and $xD(x)$ increases with derivative at most one eventually. Indeed the slope of $A\sqrt z+f(z)$ lies between zero and one there, with one-sided derivatives at the corners. The digit construction of N.1 gives $r_3(l)\ge l\,2^{-C\sqrt{\log_2 l}}$ for all integers $l\ge2$ after increasing $C$. Choose $A$ so large that
$$
                A(1-\sqrt{15/16})>2C+2.
$$
In particular $lD(l)\le r_k(l)$ for every positive integer $l$. Take a sufficiently large fixed cutoff $n_0$ and define
$$
 R(n)=
 \begin{cases}
 r_k(n)&0\le n\le n_0,\\
 \max\{r_k(n_0),\lceil nD(n)\rceil\}&n>n_0 .
 \end{cases}
$$
The derivative bound gives increments zero or one including the join. For $a+b>n_0$, $R(a)+R(b)$ dominates $\lceil(a+b)D(a+b)\rceil$ by the decreasing density, omitting zero terms. It also dominates $r_k(n_0)$ by monotonicity and ordinary subadditivity applied to a split of $n_0$ between the two lengths. This proves subadditivity. The constant branch eventually ends.

#### AP.2 · Building separated blocks with simultaneous row bounds

For large $n$, let $1\le L\le 2\log_2 n$ be integral. Let $J$ be a positive integer satisfying
$$
              \tfrac12 nD(n)\le JL\le 2nD(n).
$$
We will place $J$ intervals of $L$ consecutive sites in $[n]$ with no ordinary $k$-term progression meeting two intervals. Write $B$ for their union, $m=JL$. In every row of stride $2\le q\le n$ and length $l$ we ensure
$$
 \begin{array}{ll}
 |B\cap\text{row}|\le (1+O((\log n)^{-2}))m/q,
       & q\le n^{1/16},\\
 |B\cap\text{row}|\le\lceil lD(l)\rceil,
       & q>n^{1/16}.
 \end{array}                                                     \tag{AP1}
$$
The constants are independent of $q,L,J$. The first estimate is an upper bound for each row, with a simultaneous choice of the blocks.

**Placement.** Put $b=\lfloor n D(2n^{15/16})/8\rfloor$. Choose a prime $P$ between $b/(16L)$ and $b/(8L)$, possible by the prime number theorem. In $[\lfloor P/4\rfloor]$ take a triple-free set of $J$ labels. Indeed the base-two log of the ratio of the digit lower bound there to $2nD(n)/L$ is at least
$$
     (A(1-\sqrt{15/16})-C-o(1))\sqrt{\log_2 n},
$$
by the bound on $f$ and $\log_2 P\le\log_2 n$. There are no nonconstant modular midpoints among the labels since the integer discrepancy is smaller than $P$ in absolute value. Apply the same uniformly random map $x\mapsto ux+v\bmod P$, with $u\ne0$, to every label. Distinct labels have images uniformly distributed on ordered pairs of distinct residues by solving for $u,v$. Take representatives $0\le y<P$, set $d=\lceil n^{1/8}\rceil$ and start the corresponding block at
$$
                  h(y)=4Ly+\lfloor y/d\rfloor.
$$
The blocks are disjoint and lie in $[b]$, since $h(y)+L\le(4L+1)P+L\le b$ for large $n$. Each point equals $(4L+1/d)y$ plus an error in $(-1,L-1]$. For three points in progression the error in their second difference is at most $2L$, forcing the integer second difference of their labels to vanish. The modular midpoint property makes all three labels equal. Apply this to consecutive triples of a longer progression. A row with $q>n^{1/16}$ has $l\le2n^{15/16}$ and $n/q\le2l$, so its intersection with $[b]$ has size at most $\lceil b/q\rceil\le\lceil lD(l)\rceil$.

**Simultaneous small strides.** For $q\le n^{1/16}$ the number of $0\le y<P$ with $h(y)$ in a particular residue class is at most
$$
          (P/q)(1+q/d+q^2d/P).
$$
In each full period of $qd$ inputs write $y=ad+r$ with $0\le r<d$. For fixed $r$ the start is $(4Ld+1)a+4Lr$. Put $g=\gcd(4Ld+1,q)$. The desired residue is hit $g$ times as $a$ traverses $q$ consecutive values if $4Lr$ matches modulo $g$, and zero times otherwise. Since $\gcd(4L,g)=1$ there are at most $d/g+1$ such $r$. This gives $d+q$ hits per period and the remaining part costs at most $qd$. The tilt $1/d$ prevents a fixed divisor of the block spacing from concentrating the starts.

Let $X$ be the number of selected starts in a class. Its expectation is at most $(1+o((\log n)^{-2}))J/q$ and its variance at most its expectation. Indeed the indicators for two labels have nonpositive covariance by the ordered-pair law. Chebyshev's inequality bounds the probability of $X>(1+2(\log n)^{-2})J/q$ by $O(q(\log n)^4/J)$. Summing over all classes and moduli costs $O(n^{3/16}(\log n)^4/J)=o(1)$ since $J=n^{1-o(1)}$. Fix a successful map. Summing the start bounds over the $L$ possible offsets proves (AP1).

#### AP.3 · Generators and closure

Choose $n_0$ large enough that the construction in AP.2 is available beyond it. First include all free sets at lengths at most $n_0$. At $n>n_0$ with $R(n)=r_k(n_0)$, include a maximum free set of $[n_0]$ embedded in $[n]$. At each remaining $n$ include the free set in AP.2 with $L=1,J=R(n)$. All these generators and their complete rows have sizes at most the prescribed ranks at their respective lengths. For the embedded set use its total size at lengths above the cutoff and ordinary freeness below. For the last construction only small strides need checking. Uniformly there $l=n/q+O(1)$ and $l\le\lceil n/2\rceil$, so
$$
   D(l)/D(n)\ge 2^{A(\sqrt{\log_2 n}-\sqrt{\log_2\lceil n/2\rceil})}
                    \ge 1+c_A/\sqrt{\log n}
$$
for large $n$. This absorbs the relative error in (AP1), the one-site rounding in $J$ and the $O(q/n)$ relative length error.

At $N=N_i=2^{2^i}$ for all sufficiently large $i$, use a further generator from AP.2 with
$$
 L=2^i,\qquad \gamma=1/(16k),\qquad
 J=\left\lceil(1+\gamma)R(N)/L\right\rceil .
$$
Denote it by $B_i$. Here $m=JL=(1+\gamma+o(1))R(N)$. Every **free subset** of every complete row has size at most its prescribed rank. For $q>N^{1/16}$ this is (AP1). For $\sqrt L\le q\le N^{1/16}$, $\log_2 l\le 2^i-i/2+o(1)$, so the last ramp gives $D(l)/D(N)\ge 2^{1/16-o(1)}>1+\gamma$. Again (AP1) suffices. For $1\le q<\sqrt L$ each block contributes a consecutive segment of the scaled row of length at least $\lfloor L/q\rfloor$. Disjoint consecutive groups of $k$ sites in each segment force any free subset to omit at least a fraction $1/k-O_k(1/\sqrt L)$ of its sites. Since $(1-1/k)(1+\gamma)<1$, (AP1) and $D(l)\ge D(N)$ suffice. At $q=1$ use the exact size $m$. In particular even the whole generator has internal free rank below $R(N)$.

Define $\mathcal F_n$ to consist of all subsets of all such generators and their complete rescaled rows of length $n$, including the unsplit generators. One may also include their reflections. A row of a row is a complete row at the product stride, since the indices have the form $a+q(b+sj)$ over their entire allowed range. Reflection permutes the rows and reverses their order internally. Thus these families have the asserted closure. The preceding bounds and the free generators prove that their free ranks are exactly $R(n)$.

#### AP.4 · The active price curves and the weight

No later $B_j$ can contribute a nonfree row at $N_i$. Such a row would have stride $q>N_j/(N_i+1)>2^j$ for $j>i$ and $i$ large, whereas every edge of $B_j$ is inside a length-$2^j$ block. At $N=N_i$ the only nonfree possibilities therefore come from subsets of $B_i$ or its reflection. Put $E_L=e_k([L])$, $e=JE_L$. Then **at every price**
$$
                    S_v(N)=\max\{R(N),m-e/v\}.                   \tag{AP2}
$$
Indeed every site has degree at most $k(L-1)/(k-1)<2L$ within its block by counting roles and possible steps. For $v\ge2L$ adding any missing site inside $B_i$ strictly improves the score there. At $v=2L$ the full block union scores below $R(N)$ since
$$
 E_L=\sum_{s\ge1}(L-(k-1)s)_+
     =L^2/(2(k-1))+O_k(L),\qquad
 (1+\gamma)(1-1/(4(k-1)))<1.
$$
Monotonicity handles all smaller prices. This establishes (AP2) against every allowed competitor, including arbitrary partial blocks.

At step $s$ the exact count is $a_s=J(L-(k-1)s)_+$. It decreases, so $p e_p=p\sum_{s\ge1}a_{ps}\le\sum_s a_s=e$. If $p\ge t$, restricting the **same** $B_i$ to its $p$ rows gives
$$
       \sum_j S_{v/t}(n_{pj})\ge m-t e_p/v\ge m-e/v .
$$
Restricting the free generator also gives at least $R(N)$. This proves the assertion on $W$ by (AP2) and the elementary estimate in (179). There is no rounding slack in the restrictions of $B_i$ and no incompatibility across different primes.

#### AP.5 · All B1 checks

At $N_i$, $e/(H m)=O_k(L/H)=o(1)$, so $S_H(N_i)/R(N_i)\to1+\gamma$. In fact the first comparison of B1 holds at all sufficiently large lengths $n$. If $S_H(n)=R(n)$, use subadditivity and monotonicity to get $R(n)\le\lceil n/l\rceil R(l)$ for $l\le n/T(n)$, where $T(n)=(21/13)H(n)\log n$. Otherwise a nonfree winner comes from $B_i$ at some stride $q\le L$, hence $n=N_i/q+O(1)$ and
$$
       S_H(n)/n\le (1+\gamma+o(1))D(N_i)
$$
by (AP1) or by the total size. Uniformly $\log_2 T(n)=(4k-3)i+O_k(1)$, so $l\le n/T(n)$ places $l$ before the final ramp and $R(l)/l\ge 2^{1/16}D(N_i)$. This proves the comparison.

Choose $a=1+\gamma/2$ and $B=a$ in B1 starting at $N=N_i$. Put $T=T(N)$ and $\sigma=\log a/(2\log T)$. Every eligible rival $l$ is at most $N/2$. If $1\le z=\log_2(N/l)\le\log_2 T$, then
$$
  \log_2\frac{R(l)/l}{R(N)/N}
       \ge \frac1{16}\min\{2z/i,1\}-o(1/i)>\sigma z .
$$
For $z\le i/2$ compare the slopes using $\log_2 T=(4k-3)i+O_k(1)$, and for $z\ge i/2$ use $\sigma z\le(\log_2 a)/2<1/16$. The error comes only from rounding at $N$. For $l\le N/T$ the preceding full-ramp gain exceeds $a$ eventually after rounding. This verifies the strict minimizer and every required shorter-density comparison of B1.

**Why this falls short of a genuine counterexample.** The restriction to a short prefix was used to control large strides. For example every $B_i$ lies inside $[N_i/8]$, so appending the last site creates no ordinary progression. It would improve the score at every price. The unrestricted free rank also exceeds the assigned rank eventually by the very digit lower bound used to choose $A$. Thus optimality against sites outside the family is essential to distinguish this example. The model proves no impossibility for arguments that use full interval optimality, or even the availability of all shorter consecutive subintervals as separate competitors.
