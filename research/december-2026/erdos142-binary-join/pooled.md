### Exact optimum and limitation of the truncated joining test

Use $J,G,a,c$ from the next section. Let $R$ be the infimum of the **mean** count $a^{-1}\int_0^a e(Z_p)\,dp$ over allowed replacements under its pooled budget $cJ(a)$. Then
$$
 R=\max_{t\ge a}\frac{\int_a^t J(v)\,dv/v-(c-1)J(a)}{t},
 \qquad
 e^{-ac}G\le R\le\frac{G}{eac},
$$
where $e$ in the denominator is Euler's number. Both constants are sharp among finite score profiles up to approximation for the upper constant. For the arithmetic problem the upper constant need not be attained.

**Exact duality.** Testing the replacements at $tp/a$ as in the next proof gives the lower bound by each displayed quotient. For equality use $Z_p=Y_{tp/a}$, extending winners beyond one by maximum free sets. Write $d(v)=2g-|Y_v|$. The size loss integrated against $dp/p$ is exactly $\int_a^t d(v)\,dv/v$, by substitution and cancellation since $d=0$ near zero. This continuous function starts at zero and tends to infinity for $G>0$ since $d(v)=G$ for $v>1$. At budget equality the score comparison is equality as well, and the mean is $J(t)/t$. If $G=0$ all claims are immediate. This argument is for unrestricted allowed replacements with the pooled budget, not for the deletion-only rule.

**Sharp comparison.** The lower bound is the chord estimate below. Write the concave piecewise linear profile as
$$
 J(v)=\sum_j w_j\min(1,v/b_j),\qquad
 0<b_j\le1,\quad w_j>0,\quad \sum_j w_j=G .
$$
Indeed $w_j$ equals the slope drop at $b_j$ times $b_j$. The dual maximum is subadditive in this sum. For a single unit term at $b$, its size deficit is zero below $b$ and one above it. Thus the optimal dilation endpoint is $\max(a,b)\exp(c\min(1,a/b))$ by the budget equation. Its mean is
$$
 u\exp(-acu),\qquad u=1/\max(a,b).
$$
This gives the finer bound $R\le\sum_j w_j u_j\exp(-ac u_j)$. Its single-term maximum is $1/(eac)$ at $u=1/(ac)$ since $1<c<1/a$. The lower constant is attained by $b=1$. For sharpness of the upper constant among finite profiles take the two affine deficits $Ev$ and $G$ with positive integers $G\le E$ and $G/E$ approaching $ac$. These numerical profiles alone say nothing about realizability by arithmetic sets.

**An arithmetic example.** For triples on $[0,20)$ with parity rows the two row ranks are five, the full rank is nine and the minimum number of crossings at size ten is two. Thus $J(v)=\min(2v,1)$, giving $R/G=2\exp(-2ac)$ for $a\le1/2$. This tends to two as $a$ decreases to zero. [Enumeration](../erdos142-binary-join/pooled.py) · [Results](../erdos142-binary-join/pooled.log) check every pair of free rows. The example concerns one fixed length.

**Consequence for the research plan.** With $a=1/H$ the worst profile factor grows like $H/(e\log H)$. Even the optimal pooled mean can therefore be a much stronger target than a small joining loss on the basis of concavity alone. The deletion-only mean can only be larger. In the finer bound the terms with $b_j\le a$ have coefficient $\exp(-ac)$, while the largest coefficient occurs near $a c$. To use this route one needs arithmetic information about where size changes occur, or a different upper certificate. No asymptotic obstruction on genuine optimizers is asserted.

