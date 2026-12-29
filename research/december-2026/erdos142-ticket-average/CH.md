### CH. Deterministic local costs and slack at the original demand

The groups in CG can be fixed before choosing any caps or local sites. We give two prices for the same pair inside those groups. Their sums bracket the exact residual cost. An integer saving can be certified by the upper sum even if the lower sum alone is inconclusive.

#### CH.1 · Two prices from intersections and unions

Fix a finite list of rows and give each row $e$ a nonempty finite set of tickets $T_e$. The intended choice is (408) with the multiplicity convention of CG.2. Keep the original ticket sets after every deletion. Given a residual list $F$ after paying caps and local sites, let $F_j$ consist of its rows carrying ticket $j$. For every active pair $p$ define
$$
 u_p=\left|\bigcup_{e\in F:\ p\subseteq e} T_e\right|,\qquad
 i_p=\left|\bigcap_{e\in F:\ p\subseteq e} T_e\right|.
                                                                    \tag{412}
$$
Here containment refers to the source support. In each $F_j$ solve the pair cover twice, with prices $1/u_p$ and $1/\max(1,i_p)$. Sum the respective minima over tickets to obtain $L(F),U(F)$. Then
$$
                     L(F)\le p(F)\le\lfloor U(F)\rfloor .       \tag{413}
$$
For the lower bound restrict a global optimal cover to each ticket, paying for a chosen pair only where some eligible row occurs. Each pair costs at most one in total.

For the upper bound fix the upper-price local optima. Order all tickets uniformly at random. Each row uses only its earliest ticket and takes a covering pair from that ticket's optimum. Count each distinct pair only once globally. If a payment for $p$ at ticket $j$ is used, $j$ precedes every other ticket common to the rows containing $p$. This has probability at most $1/\max(1,i_p)$, whether or not $j$ belongs to the intersection. Summing over local payments bounds the expected number of distinct payments by $U(F)$. Some order costs at most its floor. This proof allows unrelated optimal choices at different tickets.

One can tighten the upper price. For a payment at $j$ assign it a nonempty group $G$ of rows it pays for there. Use the price $1/|\bigcap_{e\in G}T_e|$ instead. The same proof applies since $j$ belongs to this intersection. Minimizing over local assignments preserves the bound. This is exact if each ticket group consists of the entire list with identical ticket sets.

#### CH.2 · One fixed collection for the whole optimization

In CG every ticket group has at most $Z$ rows. Let $\alpha=(K-1)\eta<1$ and $A(F)=Z^{-1}\sum_j p(F_j)$. Using any one incident row as reference, each other incident row loses and adds at most $\eta Z$ tickets. Hence $i_p\ge(1-\alpha)Z$ and $u_p\le(1+\alpha)Z$. In particular
$$
 \frac{A(F)}{1+\alpha}\le L(F)\le p(F)\le U(F)
                    \le\frac{A(F)}{1-\alpha}.                  \tag{414}
$$
All inequalities hold simultaneously for every residual list. The sums require no search over partitions. For example, at each center only the distinct positive multiplicities need be sorted. Between consecutive multiplicities the group is unchanged, so multiply its cost by the number of tickets in that range.

For a preliminary choice of retained heights $J$ and local site sets $C_h$, put $c=s(m-|J|)+\sum_{h\in J}|C_h|$. Minimizing $c+L(F)$ and $c+U(F)$ separately gives lower and upper bounds on $U_s$. The floor may be applied to the upper bound. A single choice with $c+U(F)<ms\theta$ proves (259). Local sites are paid once outside the ticket sums.

#### CH.3 · Absorbing the approximation error by a common deletion

Work on the original BF.3 filtered source, with $|S_q|=o(\delta g)$, $D\le k$, $s=\lceil\delta g/(16k)\rceil$ and $\theta=1$. Fix $\alpha\le1/4$, possible with $R$ depending only on $k$. For any nonempty $J$, put $a=\sum_{h\in J}|C_h|$. We claim the following sufficient condition for (259) **after an allowed enlargement of the common deletion**:
$$
                        a+L(F)\le s|J|.                         \tag{415}
$$
Indeed (414) gives $p(F)\le(5/3)L(F)$. Replace each global payment by one endpoint locally at each active height as in BF.4. The total local covering cost on $J$ is at most
$$
             a+k p(F)\le (5k/3)s|J|.                            \tag{416}
$$
Some height therefore admits a site cover of size at most $(5k/3)s\le 5\delta g/48+5k/3$. Since $\delta g\to\infty$ this fits, together with $S_q$, inside $\delta g/8$. Adjoin that cover to the common deletion before choosing rounds. The selected height has no rows left and the other caps cost at most $(m-1)s$. The underlying source is still a genuine maximum before preliminary deletions. This argument does not infer a strict saving on the original filtered instance.

Conversely under B1 failure each initial height needs $(1-o(1))\delta g$ local sites. Applying the same conversion in reverse as a lower estimate yields
$$
             a+L(F)\ge \frac{1-\alpha}{1+\alpha}
                   \frac{(1-o(1))\delta g}{k}|J|.              \tag{417}
$$
Thus the numerical error can be absorbed at the original demand in this modified-instance test. What remains is to obtain (415) independently for some genuine source and nonempty retained family. In particular the trivial choice of paying every cap cannot prove it. The bounded ticket sums give no such arithmetic upper bound by themselves.
