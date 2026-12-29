## Exactly when a prime satisfies (166)

**Status.** The individual-prime question has an exact answer. The requested contradiction for an entire prime family remains open.

Fix $U=C_H(N)$, $r=r_k(N)$, $\Delta=U-r>0$, $0<\eta<1$, $c=\eta\Delta$ and $t\ge1$. Let $R_p$ be the sum of the free ranks of the actual residue rows modulo $p$. Inequality (166) asks for some $1\le v\le H$ with
$$
             \sum_i C_{v/t}(n_{pi})<C_v(N)-c .
$$
This is impossible if $R_p\ge U-c$. Otherwise let $g_j$ be the minimum number of ordinary progressions on $j$ sites, and $h_j$ the minimum number internal to the rows on $j$ sites. For either table write $L_b(z)=\max_{j:b_j>0}(j-z)/b_j$. Then (166) holds exactly when
$$
 t\,\theta_p(\eta)>1,\qquad
 \theta_p(\eta)=\max_{R_p\le z\le U-c}
                   \frac{L_g(z+c)}{L_h(z)} .
$$
Set $\theta_p=0$ in the impossible case.

**Proof.** A score above free rank equals $z+c$ at reciprocal price $L_g(z+c)$ by solving all the affine score inequalities. For $z>R_p$ the row sum is strictly below $z$ precisely when its reciprocal price exceeds $L_h(z)$. This gives the test in both directions. A strict ratio at the left endpoint persists immediately to its right by continuity. On each common linearity interval the ratio lies between its endpoint ratios, so a finite check suffices.

**A sufficient condition using only free ranks and the full score.** If
$$
 R_p<U-c,\qquad t>H\left(\frac{R_p}{U-c}\right)^{k-1},
$$
then (166) holds at $v=H$. Indeed, set $z=U-c$ and retain sites of an internal-edge minimizer independently with probability $s=R_p/z$. Deletion of one point per surviving internal edge gives $sj-s^k h_j\le R_p=sz$. Thus $L_h(z)\le s^{k-1}$ and $L_g(U)=1/H$, proving the strict comparison.

**A genuine example.** For triples in $[5]$ at $H=524288$, take $p=2,t=10,\eta=1/2$. The full and row scores are $\max(4,5-4/v)$ and $\max(4,5-10/v)$. The gap at $v=10$ is $3/5>\Delta/2$. The gap at $H$ is only $6/H<\Delta/2$. Testing the endpoint alone can miss a qualifying prime.

**The remaining quantifier.** To obtain the requested contradiction, B1 would have to force primes with $\theta_p(\eta)>1/t$ of total log weight greater than $t\log N/\eta$. The preceding all-price theorem forbids that weight at every genuine finite instance. A single qualifying prime cannot resolve the conflict. [AM.4–AM.5](ERDOS_142.md#am-an-exact-threshold-for-166) also prove the simultaneous bound
$$
 \sum_p(\log p)\int_0^1\theta_p(\eta)\,d\eta\le\log N
$$
and derive the rank-only inequality (171). B1 supplies lower bounds on shorter densities, while the sufficient condition above needs upper control of the shorter ranks. That implication is missing.
