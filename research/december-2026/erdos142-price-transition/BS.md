### BS. A transition near price one at the first halving

The shorter optimizer used by BR might have too few ordinary progressions to give many choices of omissions. There is a regime in which this sparsity is forced. A small change of price then produces almost the maximum possible number of choices, but also consumes nearly the entire deficit allowance. The following argument uses only the degree bound below price two, comparison with free sets and restriction to two rows.

#### BS.1 · The finite identity

For $0\le z<1/2$ put $F_y(z)=C_{1/(1-z)}(y)$. At any optimizer write $p_y$ for its ordinary edge count and $d_y=r_k(y)-(|Y|-p_y)$. Since the edges are disjoint by (321),
$$
 F_y(z)=r_k(y)+zp_y-d_y,\quad
 0\le d_y,\quad (k-1)p_y\le r_k(y)-d_y .
$$
In particular $F_y$ is nondecreasing with slopes between zero and $r_k(y)/(k-1)$ throughout this range. Write $n=\lceil N/2\rceil$, $r=r_k(N)$, $g=r_k(n)$, $P=r/(k-1)$ and $G=2g-r$. For $0<z<1/2$ let $S(z)=2F_n(z)-F_N(z)\ge0$. Exactly
$$
 \boxed{\displaystyle
 S(z)=(G-zP)+z(P-p_N)+d_N+2(F_n(z)-g).}                        \tag{322}
$$
All terms are nonnegative if $z\le G/P$. At the critical value $z=G/P$ the first term vanishes. This identity holds for every tied parent optimizer. Furthermore each of the parity and consecutive partitions has at most $S(z)/(1-z)$ crossing edges, since restriction adds $1-z$ to the total score per crossing edge. Its two row deficits from $F_n(z)$ sum to $S(z)$ minus this gain.

There is a quantitative bound at the shorter length even when its optimizer changes discontinuously. For $0\le w<z$ and $z<w<1/2$, respectively, one has
$$
 \begin{aligned}
 (z-w)p_n(w)&\le F_n(z)-g,\\
 (w-z)p_n(w)&\ge \tfrac12(wp_N-d_N-G)-[F_n(z)-g].
 \end{aligned}                                                   \tag{323}
$$
In the first inequality test a winner at $w$ at price parameter $z$ and use $F_n(w)\ge g$. In the second, the same test gives $(w-z)p_n(w)\ge F_n(w)-F_n(z)$. Restrict the parent winner at $z$ into two rows at parameter $w$, giving $2F_n(w)\ge r+wp_N-d_N$. This last comparison does not require it to remain optimal at $w$.

#### BS.2 · Forcing the test by modifying BQ

Keep the constants of BQ.1 with $B>0$ and choose
$$
 z=(k-1)(2^\omega-1),\qquad x_*=-\log(1-z).
$$
Eventually $0<z<1/2$ and $x_*<L$. In the selection replace the uniform average in $\log P(y)$ of BQ by half that average and half the value at $x_*$. The price is frozen **before** selecting $N$. The bound $P(M_0)\ge a^{1-\gamma}$ and the upper bound $P(y)\le C_h(y)/r_k(y)$ are unchanged. Thus the same descent and maximization prove (310) and (311) with the integral term replaced by
$$
 \frac{\alpha\gamma}{2L}\int_0^L D_q(x)\,dx
       +\frac{\alpha\gamma}{2} D_q(x_*).                         \tag{324}
$$
In this section $P$ without an argument denotes $r/(k-1)$. This is a new BQ selection. The price law estimates using the integral alone keep half their coefficient.

For $q=2$ the outside case of (310) has a fixed rank gain. Otherwise $R_2=\log(2g/r)-\omega\log2\ge0$. Hence $G\ge zP$ and (322) is a sum of nonnegative terms. Write $K_0=2(1+\alpha)/(\alpha\gamma)$. By (324),
$$
 0\le S(z)\le F_N(z)(e^{K_0 R_2}-1)
       \le r(1+z/(k-1))(e^{K_0 R_2}-1).                         \tag{325}
$$
For example, if every induced matching at the parent has size at most $(1-\eta)P$, then $p_N\le(1-\eta)P$ since the union of the disjoint progressions in a winner has no other progressions. It follows that $R_2\ge K_0^{-1}\log(1+\eta z/(k-1+z))$. This yields an explicit extra loss at the first halving for this selection.

#### BS.3 · The alternatives for all shorter optimizers

Suppose $R_2=o(1/L)$ along the modified selection. Then $z\asymp1/L$, $G\sim zP$ and $S(z)=o(G)$. By (322), at the parent $p_N=(1-o(1))P$, $d_N=o(G)$ and $F_n(z)-g=o(G)$. Only $o(G)$ edges cross either of the two partitions. For every fixed $a_0\ge0$, at $w=a_0 z$ one has
$$
 \begin{aligned}
 F_n(w)-g&=(a_0-1)_+G/2+o(G),\\
 p_n(w)&=o(g) &&(a_0<1),\\
 p_n(w)&=(1-o(1))g/(k-1),\qquad d_n(w)=(1+o(1))G/2 &&(a_0>1).
 \end{aligned}                                                   \tag{326}
$$
Indeed below $z$ use monotonicity and (323). Above $z$ the parent restriction gives the lower bound $(a_0-1)G/2-o(G)$ on the score excess. The upper bound follows from the slope cap $g/(k-1)$ and $F_n(z)-g=o(G)$, since $zg/(k-1)\sim G/2$. The lower bound in (323) now forces saturation of the edge count, and $d_n(w)=wp_n(w)-(F_n(w)-g)$ gives the last estimate. These estimates hold for all ties and uniformly for bounded $a_0$ separated from one. At one only the score statement is asserted.

In particular the price used in BR.2 has $w=(k-1)\delta_c/4$ with $w/z=2^{-\omega}/4$. There are $o(g)$ omission indices at that price and at price one. This need not be $o(\delta_c g)$. Above the transition the deficit alone is asymptotic to $\ell g=G/2$. Thus one cannot infer the positive margin required in (320) at the original demand from the large edge count in (326).

The same small-gap behavior cannot hold at the next halving with the same $z$. Indeed set $n'=\lceil n/2\rceil$, $g'=r_k(n')$. If $2g'-g\ge zg/(k-1)$ then
$$
         2F_{n'}(z)-F_n(z)\ge zg/(k-1)-o(G) .                   \tag{327}
$$
This follows from $F_{n'}(z)\ge g'$ and (326). It does not say that the next length is also selected.

#### BS.4 · A connection to the fixed multiplier problem in F

The parent matching gives $(k-1)M_k(N)\ge(1-o(1))r$. If in addition for every fixed $i$ we have $2^i r_k(\lceil N/2^i\rceil)/r\to1$, then for **each fixed** $Q\ge2$ and $m=\lceil N/Q\rceil$,
$$
             \frac{(k-1)M_k(Qm)}{Q r_k(m)}\longrightarrow1 .     \tag{328}
$$
Indeed $M_k(Qm)\ge M_k(N)$. For fixed $i$ cover $[m]$ by at most $\lceil 2^i/Q\rceil$ pieces of length at most $\lceil N/2^i\rceil$, since the product of these two ceilings is an integer at least $N/Q$. Hence $\limsup Qr_k(m)/r\le1+Q/2^i$. Let $i$ tend to infinity after taking the limsup, and use the elementary upper bound of F. In fact (328) for $Q=2$ needs only the first halving and follows already from $R_2=o(1/L)$.

Consequently a uniform matching gap at some fixed multiplier as sought in F would, in the near-equality branch, force a fixed positive loss at a bounded dyadic depth along a subsequence. This conclusion is conditional. Neither the fixed multiplier gap nor the exclusion of large halving losses is proved here. Equations (322)–(328) do not give the upper bound (259).

There is a separate check using the original cap. In this branch the parent optimizer at $z$ itself scores $r-d_N+(1-1/H(N))p_N$ at the original price. Thus
$$
             \liminf C_{H(N)}(N)/r\ge k/(k-1).                  \tag{329}
$$
If the global limsup lies strictly between one and $k/(k-1)$, the modified selection therefore has $\liminf L R_2>0$. Otherwise one could pass to the near-equality subsequence just analyzed. This excludes only near equality at the prescribed slope, not the underlying excess.
