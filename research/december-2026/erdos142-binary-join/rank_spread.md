### Rank excludes concentrated parts of the quadratic obstruction

Let $A\subset[0,n)$ be $k$-free, $g=r_k(n)$, $q\le n$, and $\phi(x)=ax\bmod q$ for any unit $a$. Let $B$ be a nonempty set of residues and $X=A\cap\phi^{-1}(B)$. Put $E=B+B-2\cdot B$, where $2\cdot B$ denotes dilation. If $\Lambda$ is a set of residues such that
$$
 l_1+l_3-2l_2\in E,\quad l_i\in\Lambda
 \quad\Longrightarrow\quad l_1=l_2=l_3,
$$
then
$$
 |X|\,|\Lambda|\le r_k(n+q-1)\le g+r_k(q).
$$
Indeed translate $X$ by the unique representative of $-a^{-1}l$ in $[0,q)$ for each label $l$. The translates are disjoint since $B-B\subset E$ and the label test allows two equal inputs. In a progression the label defect equals the residue defect of the untranslated sites, hence belongs to $E$. Every consecutive triple then forces equal labels, leaving a forbidden progression in one translate. Subdivision proves the bound on the right.

For arbitrary $B$, greedily build labels with the test. With $t$ old labels, a violation using the new label once or twice forbids at most $12(t+1)^2|E|$ possibilities, since there are six nonempty proper slot choices, and the new coefficient is $\pm1$ or $\pm2$ with at most two preimages. This includes old labels. Thus $|X|\ll g\sqrt{|E|/q}$.

For an interval of $w$ consecutive residues, including wraparound, take $b=\lfloor q/(8w)\rfloor\ge1$. Use labels $3wT$ for a maximum triple-free $T\subset[0,b)$. Their integer defects have magnitude below $6wb\le3q/4$ and nonzero ones have magnitude at least $3w$. Since $E$ has representatives of magnitude at most $2(w-1)$, the test holds. Consequently
$$
 |X|\le 2g/r_3(b).
$$
This also covers progressions of unit step after changing the multiplier. Neither bound requires injectivity on $A$.

**Simultaneous consequence at the original demand.** At a BF modulus put $L=\log\log n$, $R=\lceil\exp(L^2)\rceil$, $w=\lceil q/R\rceil$. At each height separately take any collection of at most $R^{1-\epsilon}$ such intervals for fixed $0<\epsilon<1$, allowing different unit multipliers even within one collection. Delete all source sites they capture. The total loss per height is at most
$$
 2g R^{1-\epsilon}/r_3(\lfloor q/(8w)\rfloor)
 \le g R^{-\epsilon+o(1)}=o(g/L).
$$
Here $q/R\to\infty$ and the digit bound applies. Alternatively a single arbitrary $B$ with $|E|=o(q/L^2)$ costs $o(g/L)$ by the greedy estimate. Removing $u_h$ sites reduces the local cover number by at most $u_h$. Thus under B1 the BF.4 lower bound remains $(1-o(1))\delta g$ at every height, and the combined cost is still exactly $ms$ by (268). This holds even for collections chosen after seeing all the words. In particular any packing of $s$ site-disjoint words per height has only $o(s)$ words touching the indicated regions at each height.

The quadratic source below lies entirely in one such narrow band (allow translation and replace $L$ by $L_0$ there). Its mechanism cannot supply even a fixed fraction of the demanded words through a subpower number of such bands in a genuine maximum. The estimate does not preclude configurations spread over many bands, or control their joint cover cost from above.
