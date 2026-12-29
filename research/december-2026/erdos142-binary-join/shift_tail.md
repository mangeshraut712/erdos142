### An arithmetic cutoff for the parity joining integral

Use the parity partition in the next section. Put $g=r_k(n)$, $L=\log\log(2n)$ and $D=n/g$. For every fixed $k\ge3$ the contribution to the joining loss from $0<p<p_0$ is $o(g/L)$, where one may take
$$
 p_0=\frac{n}{g^2 L^2}\begin{cases}
 1&k=3,\\
 1+D^{1/42}/L^4&k\ge4 .
 \end{cases}
$$
Thus the same cutoff works for the deletion-only residual integral. This improves the elementary cutoff by a factor at least $D$. It still leaves a long interval up to inverse polylogarithmic penalty.

**Finite estimate.** Let $A$ be any maximum free source in $[0,n)$ and $E(A)=\sum_d |A\cap(A+d)|^2$. For integers $1\le W<n$, take $B=A\cap[0,n-W)$ and use $2A\cup(2B+h)$ for the $W$ positive odd heights below $2W$. For $0<p_0<1$,
$$
 \int_0^{p_0}e(Y_p)\,dp\le r_k(W)+\frac{p_0}{W}
 \begin{cases}
 g^2 r_k(W)&k=3,\\
 E(A)&k\ge4 .
 \end{cases}
$$
Indeed the integral is $2g$ minus the winning score at $p_0$. The competitors lose at most $r_k(W)$ sites. All their progressions alternate. For triples the outer source pair determines the physical step. For either outer row the possible middle sources lie in an interval of $W$ integers, and each determines the height. The two choices of outer row give at most $2\binom g2 r_k(W)$ triples over the whole list. For longer words the first four sites specify one increasing pair per row of the same source difference $d>0$. Given these pairs and the initial row, the step is $d$, the height is determined by the first physical gap, and there is at most one continuation. The count is at most $2\sum_{d>0}|A\cap(A+d)|^2$. Average the scores.

**Energy saving from the rank itself.** For every fixed $k\ge3$ one has
$$
 E(A)\ll_k g^3 D^{-1/42}.
$$
Here is a proof including the compression step. Set $K=g^3/E(A)\ge1$ and $\alpha=1/(2K)$. Join two copies of $A$ at differences of multiplicity at least $\alpha g$. The discarded energy is at most $\alpha g^3$, so at least $\alpha g^2$ edges remain, with at most $g/\alpha$ difference labels.

Call an ordered pair on the left bad if it has fewer than $\eta g$ common neighbors, $\eta=\alpha^2/64$. The neighborhood $U$ of a uniform right vertex has expected squared size at least $\alpha^2g^2$ and expected bad pair count at most $\eta g^2$. Choose $U$ with $|U|^2-32\,\#\mathrm{bad}(U)\ge\alpha^2g^2/2$. Discard vertices with more than $|U|/4$ bad partners in $U$. The remainder $X$ has size $\gg\alpha g$. Every two members have at least $|U|/2$ intermediate left vertices good with both. Hence they are linked by $\gg\alpha^5g^3$ walks of length four. Fix one endpoint pair per difference in $X-X$. The four edge labels recover the walk from its initial vertex and their alternating sum determines the difference. Thus $|X-X|\ll g\alpha^{-9}$.

For completeness minimize $\lambda=|Y-X|/|Y|$ over nonempty $Y\subset X$ allowing equality. Then $|Y-X+C|\le\lambda|Y+C|$ by adding translates one by one. If $Z\subseteq Y$ is the part already covered in the new translate, at most $|Y-X|-|Z-X|\le\lambda(|Y|-|Z|)$ new points enter the expanded union. Taking $C=-X$ gives $|Y-X-X|\le\lambda^2|Y|$. Fix $d=s_d-t_d$ for each $d\in2X-2X$ with $s_d,t_d\in X+X$. The injection $(d,y)\mapsto(y-t_d,y-s_d)$ gives
$$
 |2X-2X|\le\lambda^4|Y|\ll g K^{40}.
$$

Put $P=8|2X-2X|$. For uniform real $\xi\in[0,1)$, each nonzero $d$ in this difference set has probability $4/P$ of satisfying $\|d\xi\|\le2/P$. Choose $\xi$ avoiding all these events. The map $x\mapsto\lfloor P\{\xi x\}\rfloor$ is injective on $X$ and reflects every midpoint equation, since rounding an exact image midpoint gives original defect of norm below $2/P$ after multiplication by $\xi$. Hence the image is $k$-free by consecutive midpoint equations and $r_k(P)\ge |X|$.

If $2P>n$, the desired $D\ll K^{42}$ already follows. Otherwise separated products with base $2P$ give $g\ge |X|r_k(\lfloor n/(2P)\rfloor)$, since the low digits have second differences of magnitude below $2P$. The elementary bound $r_k(u)\gg\sqrt u$ follows from ternary digits zero and one. Consequently $g\gg(g/K)\sqrt{n/(gK^{40})}$ as required.

**Cutoff.** Take $W=\lfloor n/L^4\rfloor$. The same separated product gives $r_k(W)/g\ll L^{-4+o(1)}$ by the digit lower bound $r_k(u)\ge u^{1-o(1)}$ used in DS. The first-three-sites argument works for every $k$, since the remaining sites are forced. It bounds the contribution at penalty $n/(g^2L^2)$ by $O(gL^{-2+o(1)})$. For $k\ge4$ use the smaller of the two average edge bounds for the same competitors. Its product with the extra penalty $nD^{1/42}/(g^2L^6)$ is $O(g/L^2)$ by the energy estimate. This proves the displayed cutoff without requiring a quantitative lower bound on $D$.

[Finite check](../erdos142-binary-join/shift_tail.py) · [Output](../erdos142-binary-join/shift_tail.log) verifies the two shift counts on 46,644 free-set and window instances.

