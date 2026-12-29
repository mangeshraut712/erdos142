### BB. Pair covers and the cost of stopping the rounds

Use the same height progression and source as in BA.5. The following finite calculation separates a bound on a packing from the arithmetic input needed to establish that bound. It also gives a converse to the selection step.

#### BB.1 · A finite upper bound with a converse

Let $H$ consist of $m$ heights. At each $h$ let $\mathcal W_h$ be a family of subsets of $A$ of sizes from two to $k$. Write $\tau_h$ for the minimum number of sites meeting every support at that height. Write $R_s$ for the maximum number of different heights at which one can simultaneously choose $s$ disjoint supports per height, with no unordered pair used twice anywhere. Put $K=\binom{k}{2}$.

Give each site a nonnegative price $u_{hx}$ specific to its height and each unordered pair a single nonnegative price $\beta_q$ shared across heights. Require
$$
 \sum_{x\in W}u_{hx}+\sum_{q\in\binom W2}\beta_q\ge1
 \quad(W\in\mathcal W_h).
$$
Let $U_h=\sum_x u_{hx}$ and $B=\sum_q\beta_q$. Every feasible collection of rounds on $I$ satisfies
$$
 \sum_{h\in I}(s-U_h)_+\le B. \tag{244}
$$
Indeed sum over the chosen supports at heights with $U_h<s$. Each local site is charged at most once there and each global pair at most once in total.

For positive integer $t$ let $T_t$ be the infimum of $\#\{h:U_h>t/2\}+2B/t$ over these prices. Then
$$
 R_t\le T_t,\qquad T_{2ks}\le(1+K/k)R_s. \tag{245}
$$
The first assertion follows from (244). For the second, take a maximum collection of $r=R_s$ rounds. Give unit price to each of its at most $Ksr$ used pairs, forming a set $P$. On each unused height discard every support containing a pair in $P$. A maximal disjoint family among those left has at most $s-1$ members, since otherwise we could add a round. Its union meets every remaining support. Price this union at one per site, and on used heights price every site at one. All other prices are zero. Only used heights can exceed $ks$ in local cost. This proves (245), with the change in demand explicit.

#### BB.2 · What an upper bound would imply at individual heights

Put $D_q=\#\{h:\exists W\in\mathcal W_h,\ q\subseteq W\}$ and $D=\max_q D_q$ (zero for an empty index set). For **any inclusion-maximal** collection of $r$ rounds on $I$, the same construction gives
$$
 \sum_{h\notin I}(\tau_h-k(s-1))_+
 \le\sum_{q\in P}(D_q-1)\le Ksr\max(D-1,0). \tag{246}
$$
At an unused height add one endpoint of each active pair in $P$ to the local cover. Each pair has already appeared on a used height. This explains the subtraction of one. One may use the sum of the largest at most $Ksr$ positive values of $D_q-1$ for a bound depending only on the families.

For the actual mixed words of BA.5, let $b_h$ count the original clipped sites, $S$ the common deletion, and $Z_h$ the height deletion. Include every mixed support after these deletions. With $\Delta=2g-r_k(N)$,
$$
 \tau_h\ge(\Delta-b_h)/2-|S|-|Z_h|.
$$
Indeed removing a cover from both rows leaves a free set. If the right side exceeds $k(s-1)$ by at least $L_*>0$ uniformly, (246) yields
$$
 r\ge\frac{mL_*}{L_*+Ks\max(D-1,0)}. \tag{247}
$$
On the B1 sequence take $s=\lceil\delta g/(16k)\rceil$. The two deletion budgets are each at most $\delta g/8$, so one may use $L_*=(11/16-o(1))\delta g$. BA.5 gives $D\le2k(k-1)r_k(M)$. Even a greedy run carried through to maximality must therefore reach the order in (243).

Conversely, suppose $m\asymp M$ and such a run stops at $r=o(M/r_k(M))$. The right side of (246) is $o(Ms)$. For all but $o(M)$ heights we then have $\tau_h\le k(s-1)+o(s)$ by Markov's inequality, including the $r=o(M)$ used heights among possible exceptions. With the same clipping and deletion bounds this implies
$$
 \Delta\le(5/8+o(1))\delta g. \tag{248}
$$
Here $2(|S|+|Z_h|)\le\delta g/2$ and $2k(s-1)<\delta g/8$. This is a sufficient test against B1. Proving such early termination on genuine optimizers remains open.

### BC. What optimality alone forces for three terms

We now drop the B1 gap. There is a second comparison at the **original** length $n$ which explains a difficulty with proving early termination. It forces many rounds with one of two possible defect sizes.

#### BC.1 · Two translates and a joint cover

Let $A\subseteq[n]$ be any maximum triple-free set of size $g$. For $Y\subseteq A$ let $\mathcal D_d(Y)$ consist of supports of triples $x,y,z\in Y$ with $|x+z-2y|=d$, initially allowing repeated entries. Denote the minimum cover size of a family by $\tau$. For positive $h$ put $p_h=|A\cap(A+h)|$ and $b_h^+=|A\cap[n-h,n)|$. Then
$$
 2\tau(\mathcal D_h(A)\cup\mathcal D_{2h}(A))\ge g-p_h-b_h^+. \tag{249}
$$
In fact, remove a joint cover leaving $E$. Any increasing triple in $(E\cup(E+h))\cap[n]$ has a representation with labels $e_i\in\{0,1\}$ indicating translation. Constant labels contradict freeness. For nonconstant labels $|e_0+e_2-2e_1|$ is one or two, so its sources would violate the cover. Thus $2|E|-p_h-b_h^+\le g$ by maximal size.

Take $N=2n$ or $2n-1$, any progression of $M$ odd heights in (234), and assume $r_3(M)/M=o(1)$. Allow an arbitrary common deletion of $o(g)$ sites and arbitrary further deletions uniformly of size $o(g)$ per height. Also delete the suffix $[n-h,n)$ and both ends of every pair at distance $h$ or $2h$. Call the remainder $Y_h$. The suffix costs $o(g)$ by the copying proof of AZ.4, since the entire length $h$ fits inside $\lfloor n/q\rfloor$ there for large $n$. For $j=1,2$,
$$
 \sum_h p_{jh}\le g r_3(M)
$$
by fixing the lower endpoint and varying the upper along an arithmetic progression. Thus on $m=M-o(M)$ good heights $|Y_h|=g-o(g)$ uniformly, by Markov's inequality. The translates now fit and are disjoint. Repeated entries are impossible in either family, since adjacent equal entries force a gap $h$ or $2h$, and equal endpoints force a gap $h/2$ or $h$ with $h$ odd. Repeating the proof of (249) gives
$$
 \tau(\mathcal D_h(Y_h))+\tau(\mathcal D_{2h}(Y_h))
 \ge \tau(\mathcal D_h(Y_h)\cup\mathcal D_{2h}(Y_h))
 \ge |Y_h|-g/2. \tag{250}
$$

#### BC.2 · The multiplier must be kept fixed

On at least $m/2$ heights the **same** $j\in\{1,2\}$ gives cover size at least $g/5$ for $\mathcal D_{jh}(Y_h)$. For each fixed pair, assigning its two sites to two of the three positions and choosing a sign leaves the third coordinate affine in $h$ with nonzero slope. Its integral values lie in a progression of length at most $M$, so $D\le12r_3(M)$. Apply (246) on those heights with $s_0=\lceil g/100\rceil$ and $\tau_h-3(s_0-1)\ge17g/100$. It follows that
$$
 R_{s_0}\big((\mathcal D_{jh}(Y_h))_h\big)\gg M/r_3(M)
 \quad\text{for some fixed }j\in\{1,2\}. \tag{251}
$$
The implicit constant is absolute. If $j=1$, every support lifts to a mixed triple in the required rows $2Y_h,2Y_h+h$. For positive signed defect use endpoints $2x,2z$ and midpoint $2y+h$, and for negative defect shift both endpoints instead. The suffix deletion ensures containment even for $N=2n-1$. The endpoints are distinct and may be reordered. If $j=2$, this argument gives no such lift at the prescribed odd height.

In particular, if $\tau(\mathcal D_{2h}(Y_h))\le(1/2-\eta)g$ on a positive proportion of heights for fixed $0<\eta<1/2$, (250) and (246) force **odd** rounds of size $\lceil\eta g/12\rceil$ on $\gg_\eta M/r_3(M)$ heights. Indeed the odd cover is at least $\eta g/2$ there. Thus a shortage of even-defect supports would work against a proposed upper bound on odd rounds.

#### BC.3 · A necessary midpoint condition for early termination

Suppose the odd families on these $Y_h$ have $R_s=o(M/r_3(M))$ for $1\le s=o(g)$. By (246), outside $o(M)$ heights we can remove $o(g)$ more sites and obtain $E_h$ with no odd defect $h$. Equation (250) forces even cover size at least $(1/2-o(1))g$ there. More specifically let $\operatorname{Mid}(E)$ be the integer midpoints of distinct elements of $E$. Write $E=E_h$. Then
$$
 \sum_{\pm}|\{y\in E:y\pm h\in\operatorname{Mid}(E)\}|
 \ge 2|E|-g=(1-o(1))g. \tag{252}
$$
Indeed in $E\cup(E+h)$ a triple with endpoints in different rows would have odd defect. Every remaining triple has its center in the row opposite its endpoints. Remove the shifted centers $y+h$ with $y+h\in\operatorname{Mid}(E)$ and the unshifted centers $y$ with $y-h\in\operatorname{Mid}(E)$. The disjoint union becomes free in $[n]$, proving (252).

**Scope.** Equation (252) is a consequence of an attempted small packing bound. It is not a consequence of B1 failure. Optimality forces (251), but the proof neither chooses its multiplier in advance nor bounds the number of odd rounds from above. No contradiction to every B1 exception follows.
