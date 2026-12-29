### AN. How one short interval can supply many primes

**Scope.** We give a lower bound for the total qualifying weight from a single shorter score, then test the missing hypothesis. Even integer step counts consistent with further subdivision at every modulus allow the B1 numerical conditions and too little qualifying weight. This leaves the question for actual sets open.

#### AN.1 · A lower bound with no prime-row optimizations

Use AM.1 with $0<\eta<1$, $t\ge1$. Write $W$ for the log weight of all primes satisfying (167), and $\vartheta(x)=\sum_{p\le x}\log p$. Take any integer $1\le n\le N$, set $Q=N/n$, and suppose for some $1\le v\le H$ and $0<\epsilon<1$ that
$$
          (1+\epsilon)Q C_{v/t}(n)< F(v)-\eta\Delta.          \tag{172}
$$
Then with $L=\lfloor1/\epsilon\rfloor$,
$$
 W\ \ge\ \vartheta(\epsilon Q)
  +\sum_{j=1}^{L}\big[\vartheta((1+\epsilon)Q/j)-\vartheta(Q/j)\big]
  \quad\text{if }(1+\epsilon)Q\le N.                           \tag{173}
$$
**Proof.** Partition each $p$-row into at most $\lceil Q/p\rceil$ consecutive pieces of length at most $n$. This many suffice since $n\lceil Q/p\rceil\ge\lceil N/p\rceil$. Discarding crossing edges can only increase the score, and each piece scales to an interval. Thus
$$
 J_p(v/t)\le p\lceil Q/p\rceil C_{v/t}(n).
$$
For $p\le\epsilon Q$, the multiplier is strictly below $Q+p$. On $Q/j<p\le(1+\epsilon)Q/j$ it is at most $pj$. This proves qualification. The intervals are disjoint because $j\epsilon\le1$ implies $(1+\epsilon)/(j+1)\le1/j$, and $Q/L\ge\epsilon Q$. Sum their weights. In fact the same proof permits $Q/j$ itself whenever it is prime. For several witnesses at the same $t,\eta$, take the union of the prime sets before counting, even if the prices $v$ differ.

For fixed $\epsilon$ and $Q\to\infty$, the prime number theorem in the form $\vartheta(x)\sim x$ used in B3 gives
$$
 W\ge (\epsilon(1+\textstyle\sum_{j=1}^L1/j)+o(1))Q.             \tag{174}
$$
Only finitely many endpoints are involved and a prime at an endpoint costs $O(\log Q)$. This yields a factor of order $\log(1/\epsilon)$ over using only the initial segment as the **fixed** tolerance is chosen smaller. No uniform asymptotic in shrinking $\epsilon$ is needed.

**Application to B1.** At selected lengths let $U/r\ge b>1$ eventually, for instance $1<b<\sqrt a$. Set $t=v=H$. If a shorter length $n\ge2$ has
$$
 \frac{\rho_k(n)}{\rho_k(N)}
 < \frac{1+(1-\eta)(b-1)}{1+\epsilon},
 \qquad
 \liminf \frac{Q}{H\log N}>
 \frac{1}{\eta\epsilon(1+\sum_{j=1}^L1/j)},                     \tag{175}
$$
along a subsequence for fixed $\eta,\epsilon$, then (172) follows from $C_1(n)=r_k(n)$ and (174) contradicts AM.1. For $t<H$ the same conclusion holds with $H$ in the liminf replaced by $t$ and $\rho_k(n)$ in the numerator replaced by $C_{H/t}(n)/n$. The latter version can use much longer intervals. These are conditional tests. In the free case B1 already has a strong mixed-prime bound. Its shorter-density inequalities have the wrong direction to provide (175).

#### AN.2 · Integer step counts consistent across all subdivisions

Here is a stronger test of that missing inference than checking (163) in isolation. Use the triples profile $d$ and $R_*(n)=\lceil nd(n)\rceil$ from AL.4, including $R_*(0)=0$. At each length take a free option of size $R_*(n)$ and zero cost. For every even integer $h\ge32$ with $h<n$, add an option of size and step counts
$$
 m(n,h)=\lceil n d(h)\rceil,\qquad
 a_s(n,h)={\bf1}_{hs<n}\lfloor (n-2s)d(h)\rfloor
 \quad(s=1,2,\ldots).                                          \tag{176}
$$
Write $e(n,h)=\sum_s a_s(n,h)$ and $S_v(n)$ for the largest size minus cost divided by $v$, with cost $e$ on these options. Use $a_s(n,h)=0$ also when $n\le h$. Counts are nonnegative, integral, nonincreasing in step and at most the number of possible triples at each supported step. At $n>h$, $a_1\ge m-3$ by rounding and $d(h)\le1$. Since $R_*(n)\ge3$ there, $S_v(n)=R_*(n)$ for $0<v\le1$.

For every modulus $2\le q\le n$, let $l_i$ be the actual row lengths. In row $i$ choose option $h$ if $l_i>h$, and the free option otherwise. Their sizes sum to at least $m(n,h)$ by monotonicity of $d$ and rounding. **For every step separately**,
$$
              \sum_i a_s(l_i,h)\le a_{qs}(n,h).                 \tag{177}
$$
Indeed if any row contributes then $\lceil n/q\rceil>hs$, so $n>qhs$. The capacities $(l_i-2s)_+$ sum to $(n-2qs)_+$ by counting possible triples of step $qs$. Multiply by $d(h)$, drop inactive rows and round down termwise. The free option at the parent uses just subadditivity of $R_*$. This comparison can be repeated down any tree of row subdivisions since the child options belong to the same tables.

Consequently with $e_q=\sum_{s\ge1}a_{qs}(n,h)$,
$$
 \sum_i S_w(l_i)\ge m(n,h)-e_q/w,\qquad q e_q\le e(n,h).        \tag{178}
$$
The second inequality groups consecutive blocks of $q$ decreasing counts. For $q\ge t$, taking $w=v/t$ and maximizing gives $\sum_i S_{v/t}(l_i)\ge S_v(n)$ at **every** price. Thus every qualifying prime is strictly below $t$. Uniformly in $t\ge1$ and $0<\eta<1$,
$$
                      W\le\vartheta(t^-)=O(t)=o(t\log n/\eta).
                                                                    \tag{179}
$$
The elementary upper bound follows by bounding the prime product on $(m,2m]$ by $\binom{2m}m\le4^m$ and summing over dyadic intervals. Moreover the first inequality in (178) supplies the actual numerical comparison used in (164) on each price segment with the same integer step table for all moduli. It also implies (146) by taking $w=1$ and summing over primes.

#### AN.3 · Checking persistent excess and selection

For $n>h$ each supported count is at least $(1-2/h)nd(h)-1\ge m(n,h)/2$ since $nd(h)\ge h d(h)\ge 16$. There are $\lceil n/h\rceil-1\ge n/(2h)$ supported steps. Hence a positive score at price $H$ requires $h>n/(4H)$. For $l\le n/((21/13)H\log n)$ and large $n$, every winning size is therefore at most $nd(l)+1$, including the free option. This gives the first B1 comparison since $1/n=o(d(n))$.

Now take $n=2^j$ in AI.3, $P=(j+1)^4$, $H=8P^2$, and $h=2\lceil n/(2P)\rceil$. This is an allowed option eventually. Its argument $\log_2(1+h)=j-4\log_2(j+1)+o(1)$ is before the current ramp. The gain in $g$ to length $n$ is at least $1/64$, and the correction in $d$ and the rounding at $n$ give vanishing relative errors. Since $e\le Pm$,
$$
             S_H(n)/R_*(n)\ge 2^{1/64}-o(1)>2^{1/128}.
$$
The rank function is unchanged from AK.4. In AI.3 the relative correction is $o(1/w_i)$ uniformly over the selection range, preserving the strict minimizer and the shorter-density bounds with $B=a=2^{1/128}$ (the latter for $l\le n/T$ also follow directly from $d(l)\ge D(h)$). Thus (179) holds even at the selected lengths.

**Limit.** These options can have slack in both size and step counts upon subdivision. They do not specify a subset whose restrictions give exact occupancies and exact triples simultaneously. The scores need not be optimal over actual subsets or satisfy every inequality derived by exchanging sites. The construction rules out deducing the required weight just from these numerical B1 and row comparisons. It does not refute A1 or exclude genuine B1 sequences.

