### Only a linear conflict cost for adaptive site payments

Under the hypotheses of the unnormalized exchange below put $D=1+D_0$. One can choose a single priority deletion for which the same support exponent holds after any
$$
 H_{\rm lin}=\left\lfloor\frac{b}{16DK^r}\right\rfloor
$$
additional sites and any $mg$ global pairs. More precisely one may pay any set $E$ satisfying $\sum_{x\in E}(1+\deg x)\le b/(16K^r)$, with degree in the BF conflict graph before deletion. In particular isolated sites incur no conflict factor. This conclusion holds simultaneously for all the prescribed tests. It replaces the cubic priority loss below by a linear loss.

**Proof.** At each good modulus take the weight systems of total one constructed below before the priority step. For each test, individual weights are at most $w$ and site loads at most $u=2K^r/b$. At fixed height a pair occurs in at most six supports, since its two ordered positions and defect sign determine the third site, with endpoint symmetry. Discard every support having two sites within conflict distance two. At most $6gD^2$ supports are discarded per test, of total weight $o(1)$ since $w=n^{-2+\rho+o(1)}$ and $\rho<1$.

Write $d_x=1+\deg x$. Retain sites first in their closed neighborhoods under independent continuous uniform priorities. Multiply the weight of each surviving support by the product of its three $d_x$ values. Its three neighborhoods are disjoint, so its expected reweighted contribution equals its old weight.

For a fixed site $x$, temporarily ignore its own retention indicator and its factor $d_x$ in all incident rows. Let $Z_x$ be the sum of the resulting contributions, testing retention of just the other two sites. Its expectation is at most $u$. Changing priority at $v$ affects this sum by at most
$$
 c_v=D^2\sum_{W\ni x:\,(W\setminus\{x\})\cap N[v]\ne\varnothing} w_W ,
$$
where $N[v]$ is the closed neighborhood and $w_W$ the preselection weight. Thus $\max c_v\le6D^3w$ by the pair bound and $\sum c_v\le2D^3u$ by counting each row. Hence
$$
 \Pr(Z_x>2u)\le\exp(-u/(24D^6w)).
$$
Indeed revealing priorities one at a time gives centered conditional expectation increments bounded in absolute value by $c_v$. By convexity the conditional exponential moment at parameter $t$ is at most $\cosh(tc_v)\le\exp(t^2c_v^2/2)$. Multiply and optimize in $t$. The exponent magnitude is $n^{1-\rho-o(1)}$ or larger, so the bound holds outside a negligible exceptional event even after union over all sites and tests.

For the full reweighted mass, changing one priority costs at most $D^4u$, with sum of bounds at most $3D^4$. The same argument gives mass at least $3/4$ simultaneously in every test with probability tending to one. Fix such an ordering satisfying both estimates. Actual load at $x$ is at most $2d_xu$. The allowed local payments cost at most $1/4$ in weight, while global pairs cost at most $6mgD^3w=o(1)$. At least $1/3$ weight remains, giving at least $1/(3D^3w)$ distinct supports and by greedy selection at least $1/(18Du)$ disjoint ones.

**Tradeoff.** The proof below works also with any integer $1\le r\le\lceil\log_2\sqrt{\log n}\rceil$ and $K=1000rn/b$. In this case use $w=n^{-1-(1-\rho)(1-2^{-r})+o(1)}$ in the preceding estimates, still giving polynomial growth of $u/w$. Thus one round alone guarantees order $b^2/(Dn)$ adaptive sites and $n^{1+(1-\rho)/2-o(1)}$ surviving supports. Even with $D=1$ the ratio of this budget to $s$ tends to zero. Concentration during the exchange itself remains unresolved.

[Priority check](../erdos142-binary-join/priority_load.py) · [Output](../erdos142-binary-join/priority_load.log) enumerates all 362,880 orders on a nine-site path and checks unconditional and conditional mean weights. The concentration bounds use the analytic argument above.

