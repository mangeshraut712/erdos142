### One wrap near the original length removes repetitions for all k

Assume only the dyadic loss $\Delta=2g-r_k(2n)\gg g/L$ with $g=r_k(n)$ and $L=\log\log(2n)$. Let $w=\lfloor n/L^3\rfloor$. For every maximum $A\subset[0,n)$ the following holds simultaneously for all integers $H\in[n-w,n+w]$ coprime to $(k-1)!$.

There are at least $(1-o(1))\Delta/(2k)$ site-disjoint length-$k$ progressions modulo $H$ represented by **distinct** sites of $A\cap[0,H)$. In the displayed order of each word all gaps equal a positive $D$ except for one negative gap $D-H$. Moreover one can select $\gg_k w/r_k(w)$ of the heights, retaining $\lfloor\Delta/(4k)\rfloor$ such words per height with no unordered pair repeated anywhere. This number of heights tends to infinity using only qualitative Szemerédi. No residue separation or quantitative density assumption on $A$ is needed.

**Proof.** Use the common subset $Y=A\cap[0,n-w)$ and the two copies $Y,Y+H$. Their union lies in $[0,2n)$ even at the largest height. Thus every deletion making it free costs at least $\Delta-2r_k(w)=(1-o(1))\Delta$ by the separated product estimate below. Each increasing progression crosses the cut once and its step satisfies $(k-1)D<2H$, so $0<D<H$. Reducing modulo $H$ gives the stated gaps. A repetition would require $(j-i)D=H$ for some $1\le j-i\le k-1$, impossible by coprimality and $D<H$. A maximal matching of source words removes at most $2k$ physical sites per member when deleting both copies of all used sites. This proves the first bound.

For clarity the one-wrap condition also gives a **rank bound**. Let $\tau_H(Y)$ be the minimum number of sites hitting all such one-wrap words in $Y$. Removing both copies of a cover gives a free set, while projecting any physical cover gives a source cover. In particular
$$
 \Delta\le 2(g-|Y|)+2\tau_H(Y).
$$
For triples and odd $H$ the one-wrap supports are exactly the triples of distinct sites in $Y$ with absolute defect $H$: if $x+z-2y=H$ then both endpoints exceed $y$, and $x,y+H,z+H$ form an increasing progression. For negative sign both endpoints are below $y$ and $x,y,z+H$ work.

**Selecting heights.** Fix a matching of $b=\lfloor 2\Delta/(5k)\rfloor$ words at each height. For two prescribed sites in prescribed slots and a fixed transition, the source word has form $x_l=u+lD-H e_l$ where $e_l$ is zero before the cut and one afterwards. Solving for $u,D$ from the two sites makes some other $x_l$ a nonconstant affine function of $H$, since the step indicator is not affine on all slots. Partitioning heights by residue modulo the slot distance makes these values integral arithmetic progressions whenever integral at all. Each progression has at most $2w+1$ terms and hence at most $3r_k(w)$ values in $A$. Summing over slot orders, transitions and residue classes bounds the number of matching entries containing the pair by $O_k(r_k(w))$.

There are $\gg_k w$ eligible heights by periodicity. After selecting $s$ heights and retaining the target number of words per height, at most $O_k(s b r_k(w))$ entries of the array use a previously selected pair. For $s\le c_k w/r_k(w)$ with $c_k$ sufficiently small this is less than a quarter of the entries on unselected heights. At some new height at least $3b/4$ remain, enough for the target.

This handles repetitions by changing the lift. It gives one parameter near $n$ and does not remove repetitions from the short independent-offset array. To refute loss via the rank test it suffices to find one eligible height with $\tau_H(Y)=o(g/L)$, which remains unproved.

[Finite check](../erdos142-binary-join/cyclic_cut.py) · [Results](../erdos142-binary-join/cyclic_cut.log) cover 101,223 words and compare both support families for triples.
