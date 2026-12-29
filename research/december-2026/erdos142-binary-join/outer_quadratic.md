### A quadratic bound on the number of distant three-use payments

Keep the full rows and notation of the fourth-triple argument below. The short cycles in DO.1 preclude a uniform strict increase along every transition. For distant pairs a separate count of the three roles improves the cubic estimate.

Fix $0<t\le n$ and put $d_p=(|x-y|-3H)_+$ for $p=\{x,y\}$. Write $F$ for the number of rows, $P=\sum_p P_p$ and $Z$ for total price of three-use pairs whose outer row lies beyond the list. Every pair-only fractional or integral cover with prices at most one satisfies
$$
 3P-F+Z\ \ge\ \frac{5t^2}{8n^2}\sum_{d_p\ge t}P_p .
$$
Thus payment fraction $\lambda$ at distance at least $3H+\theta n$ contributes $5\lambda\theta^2 P/8$ in place of $\lambda\theta^3 P/9$ on the right. The result concerns all rows, without height-specific clipping.

**Proof.** For an interior pair $p$ with $d_p>0$, the forced outer row has its two adjacent pairs of adjusted length at least $3d_p/2$, and its endpoint pair of adjusted length at least $3d_p$. Indeed the actual endpoint distance is at least $3|x-y|-2H$. Conversely a fixed recipient pair $e$ can occur in at most one outer row as endpoints and two as adjacent sites by the residue rules and injectivity of the map to outer rows. Hence the possible incoming adjusted lengths are bounded by $d_e/3,2d_e/3,2d_e/3$.

Use the nondecreasing weight $f(r)=0$ for $r<1$ and $f(r)=(8r^2-3)/5$ otherwise. Then
$$
 f(r)-f(r/3)-2f(2r/3)\ge {\bf1}_{r\ge1}.
$$
Below $3/2$ the child terms vanish. From $3/2$ to just below three the difference is $3/5+8r^2/45$, and from three onward it is $6/5$. In fact $f(r)=r^2$ for $r\ge1$ alone would give no strict gain at large $r$.

Put $w_p=f(d_p/t)$. Multiply each interior outer-row constraint by $w_pP_p$. Charging to recipient pairs as above gives, even with local contributions $L_W$,
$$
 \sum_{p\in I} w_pP_p\le
 \sum_e (w_e-{\bf1}_{d_e\ge t})P_e+
 \sum_{p\in I}w_pP_p L_{W(p)}.
$$
Rearranging bounds the distant price by the weighted noninterior price plus the last local term. In the pair-only case the noninterior price is at most $3P-F+Z$ by summing all constraints, and $w_e\le8n^2/(5t^2)$. This proves the claim. The coefficient $5/8$ is best within the truncated form $ar^2-b$ for this unit-gain argument, since evaluating at one and $3/2$ requires $a-b\ge1$ and $a/4+b\ge1$.

**Cube weights.** The same role count with $w_p=d_p^3$ charges at most $(1/27+2\cdot8/27)w_e=17w_e/27$ to each recipient per unit price. Thus the earlier $1/9$ fraction improves to $10/27$. Neither estimate bounds payments concentrated at short distances or lost through local terms, and neither proves (259).

The [exact check](../erdos142-binary-join/outer_quadratic.py) verifies the weight inequality on a rational grid including the breakpoints and the three-role contraction constant. See [output](../erdos142-binary-join/outer_quadratic.log).
