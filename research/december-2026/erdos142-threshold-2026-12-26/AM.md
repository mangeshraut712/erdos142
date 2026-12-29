### AM. An exact threshold for (166)

**What is proved.** For each individual prime we can determine exactly when (166) holds for some allowed price. A sampling argument gives a sufficient condition without computing the shorter score curves. Integrating the critical thresholds gives a necessary inequality involving only the full score and shorter free ranks. These results do not establish the required lower bound on the total weight of qualifying primes.

#### AM.1 · Separate the individual test from the contradiction

Fix $N\ge k\ge3$, $H>1$, $F(v)=C_v(N)$, $r=r_k(N)$, $U=F(H)$ and $\Delta=U-r>0$. For a modulus $2\le q\le N$ let $R_q=\sum_i r_k(n_{qi})$ and $J_q(w)=\sum_i C_w(n_{qi})$ on the actual residue rows. Thus $R_q\ge r$. Fix $0<\eta<1$, put $c=\eta\Delta$, and let $t\ge1$. The local statement (166) at $q=p$ is
$$
         \exists v\in[1,H]\qquad J_q(v/t)<F(v)-c.                \tag{167}
$$
Indeed the left side of (166) before its inequality sign is $J_p(v/t)-r$. Necessarily $R_q<U-c$. At $t\ge H$ this necessary condition is sufficient by taking $v=H$. It does not follow from a strict excess alone. For example with $N=k=3$, $r=2$ and $U=3-1/H$, every residue partition with $q\ge2$ has $R_q=3$. There is no qualifying prime at these parameters. This finite example is not a B1 sequence.

For primes with (167), (163) gives
$$
       \eta\Delta\sum_{p\ {\rm qualifying}}\log p
        \ \le\ t\Delta\log\!\left\lfloor\frac{N-1}{k-1}\right\rfloor .
$$
The inequality is strict for a nonempty qualifying family by the strict gap. Thus the requested total log weight above $t\log N/\eta$ is impossible at any genuine finite instance. A proof that the B1 failure assumption forces it would constitute a contradiction to that assumption. The local statement and the weighted assertion must not be conflated.

#### AM.2 · Eliminate the price search

Let $g_j$ be the fewest ordinary edges on a $j$-subset of $[N]$, and $h_j$ the fewest edges with step divisible by $q$ on a $j$-subset. The latter minimum counts exactly the edges internal to the rows. It can also be found by minimizing the sum of the shorter ordinary minima over all allocations of $j$ sites among the rows. With $x=1/v$,
$$
       F(v)=\max_j(j-xg_j),\qquad J_q(v/t)=\max_j(j-txh_j).
$$
For either minimum table $b$, let $r_b=\max\{j:b_j=0\}$ and define
$$
         L_b(z)=\max_{j:b_j>0}\frac{j-z}{b_j},
                    \qquad r_b\le z<N .
$$
This is used only if $r_b<N$. It is positive by testing $j=N$. For $z\ge r_b$ the corresponding score at reciprocal price $x$ is at most $z$ exactly when $x\ge L_b(z)$. Equality holds at $x=L_b(z)$, and for $z>r_b$ strict inequality is equivalent to $x>L_b(z)$. These statements follow line by line, with the zero-edge lines handled by $r_b$.

Define $\theta_q(\eta)=0$ if $R_q\ge U-c$. Otherwise put
$$
 \theta_q(\eta)=\max_{R_q\le z\le U-c}
                  \frac{L_g(z+c)}{L_h(z)} .
 \qquad
 \boxed{\text{(167) holds exactly when }t\theta_q(\eta)>1.}      \tag{168}
$$
In particular equality at the threshold does not qualify. The ratio is at most one because $h_j\le g_j$ and only indices $j>z+c>R_q$ can maximize the positive numerator.

**Proof.** If (167) holds, set $z=F(v)-c>R_q$. Since $z+c>r$, $1/v=L_g(z+c)$, and the strict row comparison yields $tL_g(z+c)>L_h(z)$. Conversely take a point where this last strict inequality holds. If the point is $R_q$, continuity gives a point just to its right with the same strict inequality because the interval has positive length. Now $x=L_g(z+c)$ belongs to $[1/H,1]$ by monotonicity and the endpoint scores. At $v=1/x$ the full score is $z+c$ and the row sum is strictly less than $z$. This proves both directions.

Only finitely many tests are needed. Take the two endpoints and every change of active line in either $L_g(z+c)$ or $L_h(z)$. On a common linearity interval the numerator and denominator interpolate their endpoint values with the same coefficients. The denominator is positive, so their ratio lies between the endpoint ratios. No numerical optimization of a continuous function is required.

#### AM.3 · Proving (166) from rank data in a specified regime

For $R_q<z<N$, retain each site of a $j$-set minimizing $h_j$ independently with probability $s=R_q/z$. Delete at most one point per surviving internal edge. The surviving free rows together have at most $R_q$ points. Taking expectations gives
$$
                 sj-s^k h_j\le R_q=sz .
$$
Thus $h_j\ge(z/R_q)^{k-1}(j-z)$, so $L_h(z)\le(R_q/z)^{k-1}$. Evaluating (168) at $z=U-c>R_q$ and using $L_g(U)=1/H$ proves
$$
 \theta_q(\eta)\ge\frac1H\left(\frac{U-c}{R_q}\right)^{k-1}.
$$
Consequently a sufficient condition for (166) at a prime $p$ is
$$
 \boxed{\displaystyle
 R_p<U-\eta\Delta,\qquad
 t>H\left(\frac{R_p}{U-\eta\Delta}\right)^{k-1}.}                 \tag{169}
$$
In fact $v_p=H$ works in this regime. Replacing $U,H$ in the two tests by $F(v),v$ for any $1\le v\le H$, while **keeping the original** $c=\eta\Delta$, gives a sufficient test at that $v$ by the same proof.

**An exact interior example at the notebook price.** Take $N=5,k=3$, $H=8\cdot4^8$, $p=2$, $\eta=1/2$ and $t=10$. The full interval has four triples and free rank four by deleting its middle site. The parity rows have ranks two and two and only one internal triple. Hence $F(v)=\max(4,5-4/v)$ and $J_2(v/10)=\max(4,5-10/v)$. At $v=10$ the gap is $3/5>\Delta/2$, so (166) holds for this prime with a genuine full-set optimizer. At $v=H$ the gap is $6/H<\Delta/2$. This also gives $\theta_2=(1-\Delta/2)/4$ by (168). It refutes testing only the endpoint for necessity.

#### AM.4 · A simultaneous bound across all tolerances

Use the divisor budget $b$ and weights $\lambda_q$ of AL.1. Then
$$
 \boxed{\displaystyle
 \sum_q\lambda_q\int_0^1\theta_q(\eta)\,d\eta\le b .}             \tag{170}
$$
For clarity use $D_q(t)$ for AL.1's maximum gap with reduction factor $t$. For $0<u\le1$ and $0<\eta<1$,
$$
       u<\theta_q(\eta)
       \quad\Longleftrightarrow\quad D_q(1/u)>\eta\Delta .
$$
Integrating the indicator over the unit square gives
$\Delta\int_0^1\theta_q(\eta)\,d\eta=\int_0^1D_q(1/u)\,du$ since $0\le D_q\le\Delta$. The functions are monotone in their respective parameters. Endpoints have measure zero.

Fix the full-score segments and their optimizers once, independently of $u$. Use $h_j'$ for their reciprocal-price widths, $e_j$ for edge counts and $e_{qj}$ for internal counts. The first bound in (164) gives
$$
 D_q(1/u)\le\sum_{j:e_j>0} e_j h_j'\,{\bf1}_{u<e_{qj}/e_j}.
$$
One may refine the mesh separately for each $u$ while keeping the same full optimizer on each subsegment. The total widths add back to $h_j'$. Integrating gives at most $\sum_j e_{qj}h_j'$. Summing with weights and using the divisor constraint gives $b\sum_j e_j h_j'=b\Delta$, proving (170). This integrates the strict trigger, avoiding the divergent integral of $1/u$ that would arise from the coarser last bound of (164).

Substitute the lower bound from AM.3 over $0<\eta<(U-R_q)_+/\Delta$. This yields a necessary inequality without shorter score curves,
$$
 \boxed{\displaystyle
 \sum_q\lambda_q\frac{(U^k-R_q^k)_+}{kH R_q^{k-1}}
                   \le b\,(U-r).}                               \tag{171}
$$

#### AM.5 · The outstanding B1 implication

The exact missing assertion for this strategy is that B1 would force some $t\ge1$ and $0<\eta<1$ for which
$$
              \sum_{p:\ \theta_p(\eta)>1/t}\log p
                         > t\log N/\eta .
$$
No such implication has been derived. In particular (169) needs an upper bound on shorter ranks. B1 supplies lower density gains. Even the new integrated constraint (170) for prime log weights is compatible with AL.4's numerical curve, interpreted via its gap areas. Indeed for $p\ge3$ its gap is zero when $\min(t,H)\le p-2$, as shown in AL.4. Thus only primes $p<H+2$ can contribute, each normalized area at most $\min(1,1/(p-2))$, with the prime 2 charged at most one. Bounding by the sum over integers gives $O((\log H)^2)=o(\log N)$ at the prescribed polylogarithmic $H$. For these prime weights the available budget is of order $\log N$ by taking a prime between $\sqrt{\lfloor(N-1)/(k-1)\rfloor}$ and $\lfloor(N-1)/(k-1)\rfloor$ as the step, using AG.2. This compatibility test uses no claim of actual optimizer realization. Further information about genuine simultaneous step assignments is needed.
