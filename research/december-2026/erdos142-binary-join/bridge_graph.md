### A bipartite graph for a single crossing, with an exact run count

Let $Y\subset[0,H)$ be $k$-free. In $Y\cup(Y+H)$ mark the last site $x$ before the cut and first site $H+y$ after it in each increasing $k$-term progression. Make an edge from $x$ in a left copy of $Y$ to $y$ in a right copy. For each possible step $D$ with $(k-1)D<2H$, define
$$
 R_D(x)=\max\{a\ge1:x,x-D,\ldots,x-(a-1)D\in Y\},
 \quad
 L_D(y)=\max\{b\ge1:y,y+D,\ldots,y+(b-1)D\in Y\}
$$
on occupied sites. Then the edge test is exactly
$$
 D=H+y-x,\qquad R_D(x)+L_D(y)\ge k.
$$
Indeed the edge fixes the step, and the two runs concatenate. Each run has length at most $k-1$, so all length-$k$ windows in their concatenation cross the cut and there are exactly $R_D(x)+L_D(y)-k+1$ of them when the test holds. In particular the last left and first right sites belong to every one of these windows. For fixed $D$ the edges form a matching. Also $y<D$ and $x\ge H-D$.

Write $\nu_H$ for the graph matching number. By bipartite matching duality a minimum vertex cover costs $\nu_H$ physical deletions and destroys every progression. Conversely a physical deletion set may hit a progression away from its crossing, so equality with the unrestricted deletion cost is not assumed. For the common $Y$ and $H$ of the one-wrap lemma this gives
$$
 \Delta-2(g-|Y|)\le\nu_H
 =|Y|-\max_{S\subseteq Y}(|S|-|N_H(S)|).
$$
There is no factor two on the left loss term $\Delta$. The two physical copies are paid separately. This condition holds even without coprimality.

**A count using only one end at a time.** Let $s=\lceil k/2\rceil$ and $J=[n-w,n+w]\cap\mathbb Z$. For each step $D$ let $a_D$ count $x\in Y$ with $x\ge n-w-D$ and $R_D(x)\ge s$, and $b_D$ count $y\in Y$ with $y<D$ and $L_D(y)\ge s$. Put $F=r_k(2w+1)$. Then
$$
 \sum_{H\in J}\nu_H\le
 \sum_{1\le D<2(n+w)/(k-1)}
 \left[a_D\min(F,b_D^{(1)})+b_D\min(F,a_D^{(1)})\right],
$$
where the superscript replaces $s$ by one. In fact at least one run has length $s$ or more. For fixed $D,x$ the partners $y=x+D-H$ lie in a single interval of $2w+1$ integers and in the initial region $y<D$. The reverse bound follows by fixing $D,y$. Counting edges gives the inequality. For odd $k$ double counting is possible when both sides have long runs, as it is for even $k$.

**Robustness under deletions.** The same bound holds after replacing $Y$ by any subset $Z$, with the lower bound $(2w+1)(\Delta-2(g-|Z|))$. Thus even after any $o(\Delta)$ source deletions the number of long end runs counted by $\sum_D(a_D+b_D)$ must be at least $(1-o(1))(2w+1)\Delta/F$. Equivalently a smaller count on one such remainder would contradict the assumed gap. This is a necessary estimate for that gap, with no independent upper bound at the required scale yet.

**Charging a long run at its crossing site.** For each $x$ sum $\min(F,b_D^{(1)})$ over the steps contributing to $a_D$ at $x$, calling the result $U_x$. Define $V_y$ symmetrically. Then
$$
 \sum_{H\in J}\nu_H\le\sum_{x\in Y}\min(|J|,U_x)+\sum_{y\in Y}\min(|J|,V_y).
$$
Choose a maximum matching at each height and charge each edge to a long side, breaking ties arbitrarily. Each physical site receives at most one charge per height and the previous interval count bounds its total. This refinement discounts many long runs concentrated at a few sites.

[Enumeration](../erdos142-binary-join/bridge_graph.py) · [Output](../erdos142-binary-join/bridge_graph.log) compare the crossing multiplicities with direct progression counts on 15,225 free-set and length instances.
