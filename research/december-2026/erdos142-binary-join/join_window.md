### A truncated joining test with a growing deletion budget

Use the two-free-row score below with $N=2n$, $g=r_k(n)$ and $G=2g-r_k(2n)$. For any $0<a<1$ put
$$
 c=\frac{\log(1/a)}{1-a},\qquad
 J(t)=2g-\max_{Y\ {\rm allowed}}(|Y|-t e(Y)).
$$
Let $Y_p$ be winners. On $0<p<a$ only, choose allowed replacements $Z_p$ with absolutely integrable size change against $dp/p$ and
$$
 \int_0^a (|Y_p|-|Z_p|)\frac{dp}{p}\le c J(a).
$$
The budget is available pointwise in the form $c p e(Y_p)$ since $J(a)=\int_0^a e(Y_p)\,dp$. Then
$$
 \boxed{\displaystyle
 G+\int_a^1\left[J(t)-\frac{(1-t)J(a)+(t-a)G}{1-a}\right]\frac{dt}{t}
 \le \frac{\exp(ac)}a\int_0^a e(Z_p)\,dp .}
$$
In particular the mean residual count over this short interval bounds the whole loss from above up to a factor tending to one as $a\to0$. The unused integral on the left is nonnegative by concavity of $J$, a minimum of affine functions. The estimate applies separately to either row partition.

**Proof.** The endpoint values are $J(0)=0$ and $J(t)=G$ for $t\ge1$ by deleting one point per progression. Test $Z_p$ at penalty $p\exp(c)$. Subtract the winning deficit at $p$ and integrate against $dp/p$. The difference of the two deficit integrals is $\int_a^{a\exp(c)} J(t)\,dt/t$ since $J(t)=O(t)$ near zero. Consequently
$$
 \exp(c)\int_0^a e(Z_p)\,dp
 \ge \int_a^1 J(t)\frac{dt}{t}+acG-(c-1)J(a).
$$
Here $\log(a\exp(c))=ac$. The integral of the chord between $a$ and one against $dt/t$ is exactly $(c-1)J(a)+(1-ac)G$. Substitution proves the bound since $\exp(c)=\exp(ac)/a$.

**Explicit window at the original A1 scale.** Take the parity partition, $L=\log\log(2n)$, $a=1/H(2n)$ and $p_1=D^{1/84}/(gL^2)$ with $D=n/g$. For each winner repeatedly delete a site of current crossing degree at least $1/(cp)$ until none remains. This uses at most $cp e(Y_p)$ deletions because removed batches are disjoint. Minimize the residual count $T_c(p)$ over winners and orders. Then
$$
 G\le o(g/L)+\frac{1+o(1)}a\int_{a p_1}^{a} T_c(p)\,dp .
$$
For the lower endpoint we need a bound uniform over winners, because the clipping term of the shift estimate below cannot simply be divided by $a$. For any two free rows $A,B$ in source coordinates, an alternating progression starting in the even row has first three sources satisfying $x+z=2y+1$ with $x,z\in A$ and $y\in B$. Thus there are at most $\sqrt{g E(A)}$ such progressions by Cauchy–Schwarz on the sum counts, whose squared norm equals additive energy. The other orientation has bound $\sqrt{g E(B)}$. The energy proof below applies to any free row of size at most $g$ (or use the same popular difference argument with isolated vertices padding each side to $g$). Hence $e(Y_p)\ll g^2D^{-1/84}$ uniformly. This bounds the omitted integral divided by $a$ by $O(g/L^2)$. One can also use the larger of $a p_1$ and any cutoff for which the finite shift bound is $o(ag/L)$.

The test now uses only penalties at most $1/H(2n)$ and permits a deletion multiplier $c\sim\log H(2n)$. It requires a bound on the **normalized** integral. The width of the interval alone gives no saving. The high-penalty part is controlled through the chord inequality, without claiming that its actual contribution is negligible. The missing step remains an $o(g/L)$ bound on this mean at selected lengths.

[Finite integration](../erdos142-binary-join/join_window.py) · [Output](../erdos142-binary-join/join_window.log) tests the upper bound without the chord remainder on 144 instances, rounding the budget multiplier down to six decimal places. Breakpoints and areas are rational, with a floating final comparison.

