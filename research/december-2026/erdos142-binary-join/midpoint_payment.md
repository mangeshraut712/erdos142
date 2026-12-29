### A local midpoint inequality and the limits of averaging

At the selected length $t$ below for $k=3$, take $1\le h\le n-t$. From a maximum $A$ delete $D$ so $E=A\setminus D$ has no equation $x+z-2y=\pm h$, allowing repetitions. Put $B=E+h$. These sets are disjoint since a difference $h$ would give a repeated-entry equation. Write $d=r_3(t+h)-|E|\le |D|+\lfloor\mu h\rfloor$. In $B$ let $U$ be the sites that can be inserted individually into $E$, with $u=|U|$.

A mixed progression with midpoint and one endpoint in the same row would give a forbidden odd-index defect $\pm h$ (here the argument works even for even $h$). Thus the sites excluded from $U$ are precisely the translated centers $y+h$ with $x+z-2y=2h$ in $E$. All remaining conflicts are pairs $v,w\in U$ with $v+w=2x$ for $x\in E$, corresponding to the opposite defect $-2h$. Let $F_x$ be these unordered pairs at $x$ and $a_x=|F_x|$. Each $F_x$ is a matching since $w=2x-v$.

For arbitrary probabilities $p_v\in[0,1]$,
$$
 \sum_{v\in U}p_v-d\le
 \sum_{x\in E}\left(1-\prod_{\{v,w\}\in F_x}(1-p_vp_w)\right).
$$
Indeed sample independently, deleting each old center hit by at least one selected pair. The remaining union is free. The matching property makes the product exact. Comparing expected size with rank proves the inequality. The argument also applies with the two rows interchanged.

**Why local tests matter.** For any $V\subset U$ the number of different midpoints hit by pairs of $V$ is at least $|V|-d$, by taking indicator probabilities. In particular the test detects isolated subsets invisible to the earlier aggregate tail bound. To illustrate the distinction for abstract insertion data take ten candidates $2\cdot 5^i$, $0\le i<10$, and old sites $5^i+5^j$ for $0\le i<j<7$. Base five has no carry in the progression equation. For an old midpoint the only distinct endpoints with the required digit sum are its two defining candidates, and a candidate cannot be a nonconstant midpoint. Thus there are 21 unit charges. With proposed budget $d=2$ the aggregate inequalities
$$
 100\le(2+j)(10+2(21-j)),\qquad 0\le j\le21,
$$
all hold by concavity and the endpoint values. But the last three candidates hit no midpoint, disproving that budget. This is a separation of tests on abstract data, not a pair of translated optimizers. The full graph independence test also detects this example.

**Averaging loses strength.** Taking $p_v=p$ and integrating the positive part of $pu-d$ against $p^{-2}$ for $0<d<u$ gives
$$
 u\log(u/d)-u+d\le
 \sum_x\int_0^1\frac{1-(1-p^2)^{a_x}}{p^2}\,dp
 \le\sqrt\pi\sum_x\sqrt{a_x}.
$$
Indeed for integer $a\ge1$ integration by parts gives $-1+\sqrt\pi\,\Gamma(a+1)/\Gamma(a+1/2)$ for the integral. Cauchy–Schwarz in the gamma integral bounds the ratio by $\sqrt{a+1/2}$, giving the claim (zero charges contribute zero). The leading coefficient $1/\sqrt\pi$ is weaker than the earlier $1/\sqrt2$. The useful information is the dependence on the chosen subset. There is still no upper bound for (259).
