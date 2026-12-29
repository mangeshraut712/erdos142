### Many heavily blocked outward completions are automatic after regrouping

Use the triple energy estimate (558), with its own parameter $M=mL\log N$ and $g=r_3(n)$. For any triple-free $A\subset[0,n)$ of size $g$, any $1\le J\le M^{O(1)}$ integral and $X\subset A\cap[0,n-w)$ with $w=\lceil n/J\rceil$ and $|X|\ge g/M^{O(1)}$, put
$$
 P=\frac{|X|^2}{8J}.
$$
For every fixed $C>0$, more than $gM^C$ different $z\in[0,n)\setminus A$ eventually have at least $P/(2n)$ disjoint blocking pairs $u<v$ from $X$ with $z=2v-u$ and $v-u<w$. In particular the number of disjoint pairs per such point is $n^{1-o(1)}$. The conclusion concerns different matchings for different points.

**Proof.** Partition the interval into at most $J$ successive cells of length at most $w$. Let $f(z)$ count pairs $u<v$ in a common cell of $X$ giving $z=2v-u$. The end trim ensures $z<n$ and freeness ensures $z\notin A$. By Cauchy–Schwarz,
$$
 \sum_z f(z)\ge (|X|^2/J-|X|)/2\ge 2P
$$
eventually. The second moment is at most $E(A)$: dropping all ordering and cell restrictions counts solutions to $2(v-v')=u-u'$, at most $\sum_d r_{A-A}(d)r_{A-A}(2d)\le E(A)$ by Cauchy–Schwarz, with $r_{A-A}$ the ordered difference count. Values with $f(z)<P/n$ contribute at most $P$ in total. Thus at least $P^2/E(A)$ values remain. By (558) this exceeds $gM^C$ for any fixed $C$, since $P\ge g^2/M^{O(1)}$. At each such $z$ the directed pairs have at most one successor and one predecessor at every site, and strictly increase. The underlying graph consists of paths. Alternating edges give a matching of size at least $f(z)/2$.

**Implication for the localized alternative.** In the cube argument let $B$ be its offset bound, $Q=\lfloor n/B^2\rfloor$, and take $J=B$, so $w\le4QB$ eventually. If a positive fraction of the selected tuples have $b<a$, take $X$ to consist of their distinct center sources $b$. There are $\gg g$ of them since the physical selection has $\gg 2^{M_{\rm cube}}Dg$ such words and each source occurs at most $D$ times per vertex. They meet the end trim. Thus at the same spatial scale one has the stated abundance after regrouping. Exactly the same conclusion follows without block failure by taking all sites of a trimmed maximum, since $r_3(w)=o(g)$ when $J\to\infty$.

This shows why the sheer number of missing sites and even large individual blocker matchings do not distinguish a block drop. Regrouping loses the requirement that each pair come from one selected word at a prescribed modulus. It gives no estimate for the number of distinct completions with that additional requirement.

[Enumeration](../erdos142-binary-join/local_blockers.py) · [Results](../erdos142-binary-join/local_blockers.log) verify the range, pair count and second moment inequalities in 17,516 finite cases.
