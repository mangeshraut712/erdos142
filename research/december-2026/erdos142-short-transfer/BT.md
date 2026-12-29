### BT. Transferring a matching to many first-halving tests

In the near-equality case of BS the shorter optimizer at the BR price has few edges relative to its rank. Here we change length **and** price. A matching at the original length forces a definite cumulative rank gain within about $\log_2\log N$ halvings. Before that gain is used up, the same matching forces lower bounds on the number of ordinary edges in every optimizer at the shorter lengths. The argument also works starting with positive excess at any one fixed price strictly between one and two.

#### BT.1 · A finite estimate retaining the actual steps

Write $r=r_k(N)$ and suppose $Y\subseteq[N]$ has $p$ ordinary progressions, pairwise disjoint, and $d=r-|Y|+p$. Put $b=p/r$, $a=d/r$. Thus $0\le a$ and $(k-1)b+a\le1$. Write
$$
 n_i=\lceil N/2^i\rceil,\qquad U_i=2^i r_k(n_i)/r,\qquad
 y_i=\log(U_i/U_{i-1})\quad(i\ge1).
$$
Then $U_0=1$, $0\le y_i\le\log2$ by partition and inclusion. For $w\in[0,1)$ let $F_y(w)=C_{1/(1-w)}(y)$, extending the notation of BS. For every $i$,
$$
 \frac{F_{n_i}(w)}{r_k(n_i)}
 \ge\frac{1-a+wb+(1-w)c_i/r}{U_i}
 \ge\frac{1-a+wb}{U_i},                                       \tag{330}
$$
where $c_i$ counts edges of $Y$ crossing between the $2^i$ consecutive slots of length $n_i$ after padding on the right. Indeed their restricted scores sum to $|Y|-(1-w)(p-c_i)$. The same estimate holds for any partition into that number of arithmetic rows of length at most $n_i$, with its own crossing count.

For $2\le P\le N$ integral, let $\Psi(P)$ and $X_*$ be as in (304), taking $N\ge k$. Some prime power $j\le P$ divides the steps of at most $p X_*/\Psi(P)$ edges. This is the divisor sum proof of (304), valid for this $Y$ independently of optimality. Partition into residue rows modulo $j$, then cut each row into intervals of at most $n_i$ sites in row coordinates. There are at most $N/n_i+j\le2^i+P$ pieces. One deletion per surviving edge proves
$$
 \boxed{\displaystyle
 U_i\ge\frac{1-a+b(1-X_*/\Psi(P))}{1+P/2^i}.}                   \tag{331}
$$
In fact one may replace $X_*/\Psi(P)$ by the smallest actual fraction of divisible steps and $P$ in the denominator by the corresponding $j$ when $p>0$.

#### BT.2 · Rank gain before the excess disappears

Suppose along an unbounded sequence $a\to a_*$ and $b\to b_*$ with $b_*>a_*$. Put $X=\log N$, $P=\lceil X\log X\rceil$, and let $j$ be the least integer with $2^j\ge X(\log X)^2$. Then $j\sim\log X/\log2$ and (331) gives $U_j\ge1-a_*+b_*-o(1)$. Only $\Psi(P)\gg P$ is needed. For $m=\lfloor P/2\rfloor$ the exponent of any prime in $\binom{2m}{m}$ is a sum of differences $\lfloor2m/p^s\rfloor-2\lfloor m/p^s\rfloor$, each at most one. Hence $\Psi(P)\ge\log\binom{2m}{m}\ge2m\log2-\log(2m+1)$.

Choose **any** $0<c<C<\log(1-a_*+b_*)$ and let $I$ be the first index with $\log U_I\ge C$. Among the first $I\le j$ steps call $i$ good when $y_i\ge c/j$. Then
$$
 \sum_{i\ {\rm good}} y_i\ge C-c,\qquad
 \frac{C_{H(n_{i-1})}(n_{i-1})}{r_k(n_{i-1})}
 \ge (1-a_*+b_*)e^{-C}-o(1)\quad(1\le i\le I).                \tag{332}
$$
The other steps sum to at most $c$, and the second bound is (330) at the parent using $\log U_{i-1}<C$. The price diverges uniformly since $n_j\to\infty$. Every good step is a first halving at this parent with
$$
 \ell_i=1-\frac{r_k(n_{i-1})}{2r_k(n_i)}
      =1-e^{-y_i}\ge1-e^{-c/j},\quad
 (\log\log n_{i-1})\ell_i\ge c\log2-o(1).                        \tag{333}
$$
Consequently the one-height test of BD.4 can use $1-e^{-c/j}$ in place of $\delta$ at any such parent, as can the demand in (259) under the same clipping, deletion and pair bounds. This does not assert simultaneous B1 tests at arbitrary subdivisions of the new parent.

#### BT.3 · When many omission choices are forced

Take a fixed $w_0\in(0,1/2)$ and now require $C<\log(1-a_*+w_0 b_*)$. Define $\eta=(1-a_*+w_0 b_*)e^{-C}-1>0$. There are two alternatives after passage to a subsequence.

* At some step $i\le I$ the halving loss is bounded below by a fixed positive constant. The parent still has the excess in (332).
* Otherwise $\max_{i\le I} y_i=o(1)$. There are at least $(C-c)/\max_{i\le I}y_i\to\infty$ good steps. At **every** $i\le I$, including the last, and every $w_0\le w<1/2$, write $g_i=r_k(n_i)$ and let $p_i,d_i$ be the edge count and deficit of any optimizer of $F_{n_i}(w)$. Then
$$
 \frac{p_i}{g_i}\ge\frac{\eta-o(1)}{w},\qquad
 0\le\frac{d_i}{g_i}\le
       \frac{w-(k-1)(\eta-o(1))}{k-1+w}.                        \tag{334}
$$

Indeed $\log U_i\le C+o(1)$ even at the overshoot. Equation (330) gives $wp_i-d_i\ge(\eta-o(1))g_i$. Combine this with $(k-1)p_i+d_i\le g_i$. The coefficient of $d_i$ in the upper bound is obtained by retaining it in this last inequality. In particular each such optimizer yields $k^{p_i}$ different free subsets of size $g_i-d_i$ by independent omissions. This exponential count alone supplies no upper estimate for the mixed cost. The bound on $d_i/g_i$ may be constant even when $\ell_i$ is small. Using (320) still requires charging $d_i$ in full.

#### BT.4 · Application to BS and a separate fixed-price criterion

In the near-equality branch of BS take its actual parent optimizer at $z$. By (322)–(326), $a_*=0$ and $b_*=1/(k-1)$. Therefore (333) is available for every fixed $c<\log(k/(k-1))$ with positive retained excess. To obtain (334) as well in the second alternative one can use any $c<\log(1+1/(2(k-1)))$, choosing $w_0$ sufficiently close to $1/2$ first and $C$ between the bounds. These constants are independent of the initial excess that led to BS. The lengths here have been reselected. Equation (326) concerns the original shorter length at prices approaching one, so its sparsity conclusion does not conflict with (334).

More generally suppose $0<z_0<1/2$ and $F_N(z_0)\ge(1+\epsilon)r$ infinitely often for fixed $\epsilon>0$. Use any winning $Y$ there and pass to limits of $a,b$ by compactness. Since $z_0 b_*-a_*\ge\epsilon$ and $a_*\ge0$,
$$
      b_*-a_*\ge\epsilon/z_0,\qquad
      w_0 b_*-a_*\ge w_0\epsilon/z_0\quad(z_0\le w_0<1/2).        \tag{335}
$$
Thus (332)–(333) apply for $c<\log(1+\epsilon/z_0)$, and the two alternatives including (334) apply for $c<\log(1+w_0\epsilon/z_0)$. In the complementary case of no fixed-price excess below two, (329) alone would not suffice to exclude the BS branch, but (330) at $i=0$ does. It forces excess at **every** such fixed price from a BS matching. The complementary case can still have excess at growing prices. Neither this case nor the fixed-loss alternative has been ruled out.

There is a uniform sparsity statement in that complementary case. For any fixed $0<w_0<w_1<1/2$ and **all** optimizers at $0\le w\le w_0$, testing the same set at $w_1$ gives
$$
 (w_1-w_0)p_N(w)\le F_N(w_1)-r=o(r).                            \tag{336}
$$
Conversely such uniform sparsity for each $w_0<1/2$ implies absence of fixed-price excess there by $F_N(w)-r\le wp_N(w)$. This criterion concerns all lengths, without a BQ selection. It does not justify replacing $o(g)$ by $o(g/\log\log N)$ in the BR budget.
