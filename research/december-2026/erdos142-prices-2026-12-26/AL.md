### AL. One set of residue tests for the entire price interval

**Result.** This argument applies at each length whatever the shape of the rank profile. It excludes the two-line scores attached to AI and AK.4, even if one changes the step assignments. A different numerical score curve passes the resulting comparison. No conclusion excluding all B1 sequences follows yet.

#### AL.1 · A price comparison with a common divisibility bound

Fix $N\ge k\ge3$, $H>1$ and a real factor $t\ge1$. Write $F(v)=C_v(N)$, $r=r_k(N)$, and $\Delta=F(H)-r$. For $2\le q\le N$ let $n_{qi}$ be the actual lengths of the residue rows modulo $q$ in $[N]$. Define
$$
 G_q(v)=\sum_{i=0}^{q-1} C_{v/t}(n_{qi}),\qquad
 D_q=\max_{1\le v\le H}\big(F(v)-G_q(v)\big)_+ .
$$
Let $\lambda_q\ge0$ be arbitrary, and put
$$
 b=\max_{1\le d\le\lfloor(N-1)/(k-1)\rfloor}
              \sum_{q\mid d,\ q\ge2}\lambda_q .
$$
Then
$$
                  \boxed{\sum_q \lambda_q D_q\le tb\Delta.}       \tag{163}
$$
In particular the worst price can be chosen **separately** at each modulus. A bound on the sum at one common price would not justify interchanging the sum and the maxima.

**Proof.** At $v=1$, $F(1)=r$ by deleting a site per edge. The same reasoning at $1/t$ and restriction of a free maximum to the rows give $G_q(1)\ge r$. All score functions are maxima of finitely many affine functions of $1/v$. In particular they are continuous and piecewise affine in that coordinate.

Choose a common finite mesh $1=v_0<\cdots<v_s=H$ including all score breakpoints and a maximizing price for each $D_q$. On $[v_{j-1},v_j]$ fix one full-interval optimizer active on the entire segment, including the endpoints by continuity. Write $m_j,e_j$ for its size and edge count, and $e_{qj}$ for the count with step divisible by $q$. Use this same optimizer for all moduli. With $h_j=1/v_{j-1}-1/v_j$,
$$
 F(v_j)-F(v_{j-1})=e_j h_j,\qquad
 G_q(v_j)\ge m_j-t e_{qj}/v_j .
$$
The second comparison uses the actual sites in each row. An ordinary progression is internal to one row if and only if its step is divisible by $q$.

If the gap is positive at the right endpoint then $e_j<t e_{qj}$. Because $G_q$ is nondecreasing, the increase of the positive gap across this segment is at most $e_jh_j$. If the gap ends at zero, there is no positive increase. Therefore
$$
 D_q\le\sum_{j:e_j<t e_{qj}} e_jh_j
       \le t\sum_j e_{qj}h_j .                                  \tag{164}
$$
Indeed one sums up to the maximizing endpoint and can then extend the nonnegative upper bound to the entire mesh. For each segment $\sum_q\lambda_q e_{qj}\le b e_j$ by charging each step once with its total divisor weight. Summing and telescoping proves (163). The argument is valid for any choices of ties active on each segment. If $t=1$, direct restriction gives zero gap for every modulus.

#### AL.2 · Consequences for every B1 length, including nonflat profiles

For $t=2$, a positive gap requires **more than half** of the active progressions to have step divisible by $q$. For prime moduli use weights $\log p$, giving $b\le\log N$. For any $P\le N$, if $\Delta>0$ and $\eta>0$, all but at most
$$
                 \frac{2t\log N}{\eta\log P}                     \tag{165}
$$
primes in $[\sqrt P,P]$ satisfy **simultaneously** for every $1\le v\le H$
$$
             \sum_i C_{v/t}(n_{pi})\ge C_v(N)-\eta\Delta .
$$
This follows by summing the weights of primes with $D_p>\eta\Delta$. In particular, for fixed $\epsilon>0$, take $P=(\log N)^{1+\epsilon}$, $t=(\log N)^{\epsilon/3}$ and $\eta=(\log N)^{-\epsilon/3}$. Only a vanishing fraction is exceptional by the elementary prime count in AG.2.

A useful exact test for nonflat profiles uses
$$
 A_p=\sum_i r_k(n_{pi})-r,\qquad
 B_p(v)=\sum_i\big(C_{v/t}(n_{pi})-r_k(n_{pi})\big).
$$
Both are nonnegative. At every good prime, $A_p+B_p(v)\ge F(v)-r-\eta\Delta$. In particular if $A_p\le(1-2\eta)\Delta$, then $B_p(H)\ge\eta\Delta$. At least one row length has score ratio at price $H/t$ at least $1+\eta\Delta/(r+A_p)$ by weighted averaging. If the rank already gained nearly all of $\Delta$, this propagation need not occur. This distinction matters for B1, which imposes lower bounds on the shorter densities.

**A sufficient contradiction.** It suffices to force, on the required hypothetical sequence, primes of total log weight greater than $t\log N/\eta$ for which at some individually chosen $v_p$,
$$
         A_p+B_p(v_p)<F(v_p)-r-\eta\Delta .                      \tag{166}
$$
Equation (163) then fails. This is a test, not a conclusion that such primes exist.

#### AL.3 · The earlier nonflat model fails the joint test

Take the triples model in AI with the growing correction $R_*$ in AK.4 and scores $S_v(n)=\max(R_*(n),m_n-e_n/v)$ from AI.2. Use $P_n=\lceil\log_2(2n)\rceil^4$. Eventually $L_n=m_n$, $e_n=2P_nm_n$. The following two conclusions have different hypotheses.

**At the selected ramp lengths with the prescribed step counts.** Take $N=2^j$ from AI.3, $P=P_N$, $v=1024P$, $t=2$. This is below $H(N)=8P^2$ for large $j$. For $n=N,N/2$, both arguments $\lceil n/P_n\rceil$ are on the plateau immediately before the ramp. Write its density as $\alpha$. Thus $m_n=\alpha n+O(1)$ and $P_{N/2}/P=1+o(1)$. At these two lengths $R_*(n)/(\alpha n)\le2^{-1/64}+o(1)$, since the shift of one dyadic index changes $g$ by $O(1/w_i)$. As $2^{-1/64}<1-1/256$, the high branches win at the indicated prices. Consequently
$$
 S_v(N)-2 S_{v/2}(N/2)=(1/512+o(1))\alpha N>0 .
$$
The strict test $e<2e_2$ is impossible for the prescribed uniform step counts, since $e_2=2P\lfloor m_N/2\rfloor\le e/2$. This rejects that joint assignment at the selected lengths themselves.

**Without any prescribed step counts.** To test the entire numerical score family choose different lengths $N=2^j$, $j=i^2+3w_i$, $w_i=\lceil\log_2(i^2)\rceil$. These are original excess lengths of the model, not asserted to be B1 minimizers. Put $P=P_N$, $v=1024P$, $t=2$ again. Consider every prime $p\in[j^{3/4},j^{3/2}]$. For $n=N$ and for every actual row length $n=n_{pi}$ we have uniformly
$$
 i^2+\tfrac32 w_i-O(1)\le\log_2 n\le i^2+3w_i,\qquad
 \log_2 P_n=4w_i+O(1),\qquad P_n/P=1+o(1).
$$
Hence $n$ is after the ramp but before the next, and $\lceil n/P_n\rceil$ is before the ramp but after the preceding one. With $\alpha=2^{-(i-4)/32}$,
$$
 R_*(n)=(2^{-1/32}+o(1))\alpha n,\qquad
 m_n=(1+o(1))\alpha n .
$$
The errors are uniform since $n$ is exponential in $i^2$ and $\alpha=2^{-O(i)}$. Again the high branches win. Since the row lengths sum to $N$, each prime gives
$$
 S_v(N)-\sum_i S_{v/2}(n_{pi})=(1/512+o(1))\alpha N .
$$
But $\Delta\le (1+o(1))\alpha N$ in the model. The total prime log weight is $\gg j^{3/2}$ by AG.2, whereas (163) permits only $O(\log N)=O(j)$. This contradiction does not depend on how any steps were assigned. It rules out the numerical **score family** as an interval score, including errors $o(\alpha n)$ at the tested lengths and prices if $\Delta=O(\alpha N)$ persists. It does not rule out the rank formula $R_*$ by itself. The second test uses a common price, so even the pointwise version suffices for this example.

#### AL.4 · Why B1 alone has not given (166)

The following stress test keeps $R_*$ and changes the numerical scores. It checks the scope of (163), without asserting any underlying progression set. Put $d(y)=\min(1,D(y)+y^{-2/3})$ for real $y>0$, where $D$ is AI.2's decreasing function. Then $R_*(n)=\lceil nd(n)\rceil$ for $n\ge1$. Define
$$
 U_v(n)=\max\left\{R_*(n),\ \sup_{u\ge1} n d(n/u)(1-u/v)\right\}.
$$
This is increasing weakly in price, convex in reciprocal price and equal to $R_*(n)$ for $v\le1$. It never exceeds $n$. The AI.3 selected lengths retain fixed excess by taking $u=P_N$ at $v=8P_N^2$. The rank minimization is unchanged, and for $n\le N/((21/13)H\log N)$ one has $U_H(N)/N\le R_*(n)/n+1/N$ since positive branches use $u<H$. The additive $1/N$ is negligible relative to the density. Subadditivity of $R_*$ follows from the decreasing density before rounding.

**Test against (163).** For $H=H(N)$, let $t'=\min(t,H)$, which leaves all shorter scores at the tested prices unchanged if $t>H$. If $q\ge\lfloor t'\rfloor+2$, every row length $s$ satisfies $t's\le N$ eventually, uniformly since $H(H+1)=o(N)$ and $s\le N/q+1$. For any positive branch indexed by $u\ge t'$, use $u/t'$ on each row at price $v/t'$ to get
$$
 \sum_i U_{v/t'}(n_{qi})\ge N d(N/u)(1-u/v).
$$
Indeed $n_{qi}t'/u\le N/u$. If $u<t'$ use the free branch of each row instead. Subadditivity handles the full free branch. Thus $D_q=0$ for these moduli. At the remaining at most $\lfloor t'\rfloor$ moduli we have $D_q\le\Delta$ since all row sums dominate $R_*(N)$. Each remaining modulus is below the largest possible step for large $N$, hence $\lambda_q\le b$. This proves (163) for this numerical family for every choice of weights and reduction factor at large $N$.

Only the aggregate test has been passed. This construction does not supply an integer edge realization, an actual optimizer, the segment-by-segment incidence assignment in (164), or the full collection of earlier necessary conditions. Excluding all nonflat B1 profiles still requires an additional argument.
