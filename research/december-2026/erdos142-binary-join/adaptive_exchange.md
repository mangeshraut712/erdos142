### Two exchanges with adaptive forbidden sites

The quadratic exponent below survives a larger adaptive deletion budget than direct degree counting gives. The following finite version also allows a large shared forbidden set.

At each of $J$ positive distinct heights let the list of $b$ site-disjoint triples avoid a set $C_h$ in a common source $A\subset[0,n)$. Write $N_h$ for the number of distinct three-site supports of absolute defect $h$ avoiding $C_h$. Put $H=\max_{p,h}|C_h\setminus C_p|$. Then
$$
 H\le Jb^2/(100n^2)\quad\Longrightarrow\quad
 \sum_h(N_h+n)\ge J^2b^4/(384n^3).
$$
Here $J<2n$ for nonempty lists.

Use the reference list $p$ and pair records of the next proof. Discard a record $(X,z)$ with attached $y,h$ if $y\in C_h$ or $X\in C_p$. For each $h$ the first exclusion costs at most $2|C_h\setminus C_p|$ records since $y$ fixes the reference entry and there are at most two values $X=2y-z\pm h$. The second costs at most $2|C_p\setminus C_h|$ since $X$ fixes its entry at $h$ and each value $a=2y-z$ occurs at most twice in the reference list (its first endpoint must be $a\pm p$). Thus the remaining pair set $P$ has size at least $Jb^2/(3n)-4JH\ge Jb^2/(4n)$.

Now every replacement endpoint pair belongs to $(A\setminus C_p)^2$. At a fixed sum the ordered pairs are a matching between two copies of the sites. So for each record at most $2H$ replacement pairs meet $C_h$. This costs only $2H$ per record even when the full source degree is large. The surviving distinct outputs number at least
$$
 |P|\left(|P|/(2n)-2H\right)\ge |P|^2/(4n).
$$
Comparing with $6\sum_h(N_h+n)$ proves the bound.

**After common separation.** In the setting of DV.2 take $b=\lfloor\delta g/4\rfloor$ and put
$$
 J_0=\lceil Q/m^2\rceil,\qquad H_0=\lfloor J_0 b^2/(100 n^2)\rfloor,\qquad
 B=\lfloor J_0 b^4/(2000 n^3)\rfloor.
$$
Both $H_0=n^{1-o(1)}$ and $B=n^{2-o(1)}$. Fix an index and one common forbidden set of size at most $s$. Fewer than $J_0$ good moduli admit an additional mask of size at most $H_0$ leaving at most $2B$ supports before separation. Otherwise take one such mask per modulus on $J_0$ moduli. The B1 cover argument supplies the lists even after these deletions since $H_0=o(\delta g)$. Apply the finite result to the unions with the common set. This contradicts $2B+n<J_0 b^4/(384n^3)$. A union bound over all $m$ indices costs $o(Q)$ moduli. The common set may be prescribed separately per index.

Excluding conflicting supports costs $O(gD_0)=o(B)$ as below. At each index choose $B$ compatible supports with maximum site degree at most $K=\lceil 6B/H_0\rceil$. Greedily add supports respecting the bound. If stuck earlier, removing the at most $3B/K$ saturated sites leaves fewer than $B$ supports, a contradiction. The common random priority deletion below retains at least $\eta B/2$ selected supports per index with positive probability simultaneously, where $\eta=[3(1+D_0)]^{-3}$. Indeed the variance per index is at most $3B(1+D_0)^2 K$ by counting supports meeting the distance-two neighborhoods. Chebyshev gives failure probability $O((1+D_0)^2K/(\eta^2 B))=n^{-1+o(1)}$ per index.

After this choice one may pay any $mg$ global pairs and any $\lfloor\eta H_0/100\rfloor$ further local sites per height. Each height retains at least $\eta B/4$ selected supports since the two charges remove at most $3mg+7\eta B/100$. This combines the quadratic support exponent with degree control. Relative to direct counting at the same $B$, the adaptive budget gains a factor of order $gH_0/B\asymp ng/b^2$. The earlier DW argument permits a larger adaptive budget with a weaker support exponent. Neither reaches $s$.

[Finite check](../erdos142-binary-join/adaptive_exchange.py) · [Output](../erdos142-binary-join/adaptive_exchange.log) checks both exclusion bounds and output injectivity on 7,791 reference lists, including 10,860 first-stage and 4,900 second-stage exclusions. These tests exercise the finite charges without imposing the asymptotic size restrictions.
