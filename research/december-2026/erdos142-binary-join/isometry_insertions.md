### A half-density bound for low-cost insertions under shifts and reflections

For triples write $V=C_w(n)$ and let $B,C\subset[0,n)$ be arbitrary. For $y\in[0,n)\setminus B$, let $d_B(y)$ count triples completed by $y$ with two members of $B$. Take any integer isometry $f(x)=\pm x+t$ of the line, allowing part of the interval to leave the domain. Write $L_B$ for the holes with $d_B(y)\le T$, and define $L_C$ likewise. Then for $0\le T<w$,
$$
 (1-T/w)\big(|f(C)\cap L_B|+|f^{-1}(B)\cap L_C|\big)
 \le V+(e_3(B)+e_3(C))/w.                                      \tag{I}
$$

**Proof.** Keep $D=f(C)\cap L_B$ and $E=B\cap f(L_C)$. They are disjoint in the interval. Their internal triple counts sum to at most $e_3(C)+e_3(B)$. Every mixed triple has a singleton side. A singleton in $D$ costs at most $T$ triples through it by definition. A singleton in $E$ costs at most $T$ after applying $f^{-1}$ to the whole triple. Evaluating the price-$w$ score of their union proves (I). One can also replace the left side by the sum of $(1-d_B(y)/w)_+$ over holes in $f(C)$ and the analogous inverse sum, by keeping only positive contributions.

**Price selection.** Put $L=\log\log n$. For sufficiently large $n$ choose $H(n)\le v<w\le H(n)^2$ with
$$
 w/v=\exp(L^{1/3}),\qquad C_w(n)/C_v(n)=1+O(L^{-1/6}).
$$
The log variation estimate in the insertion gap proof below is $O(\sqrt L)$ across this interval. Averaging over $\gg L^{2/3}$ consecutive log steps of length $L^{1/3}$ gives the claim. Set $T=\sqrt{vw}$. Thus $T/v\to\infty$ and $T/w\to0$.

**Arbitrary deletion below one half.** Let $A$ be any price-$v$ winner, $g=|A|$, $B=A\setminus X$ and $b=|B|$. Use $C=B$ in (I). Since $e_3(B)\le vg/3$ and $C_v(n)\le g$, the two low counts sum to at most $(1+o(1))g$ uniformly in $X,f$. In particular, under each reflection at most $(1/2+o(1))g$ sites of $B$ map to low holes. Under a shift $t$ this bound holds on average over the two signs.

Fix $0<\eta<1/2$ and assume $b\ge(1/2+\eta)g$. Choose a constant $0<\lambda<1/4$ so small that each end strip of length $h=\lfloor\lambda n\rfloor$ contains at most $\eta g/8$ points of $A$. This is possible uniformly by the restricted score and separated copy estimate below, giving at most $3g/(2r_3(\lfloor n/(2h)\rfloor))$ per strip. For all but $o(h)$ integers $1\le t\le h$ we have $|A\cap(A+t)|\le\eta g/8$, since the sum of these overlaps is at most $g^2/2$ and $g=o(n)$ by the score density bound below. These exceptional shifts can be fixed before $X$ is chosen.

For each remaining $t$, at least $2b-\eta g/2$ signed incidences $(x,\pm)$ with $x\in B$ land in holes of $B$ inside the interval. Subtracting the low counts shows that at least $\eta g$ land in holes with degree above $T$, for all sufficiently large $n$. In fact the same conclusion holds for holes outside the original $A$, since the overlap loss already allowed for the whole of $A$. Summing over $t$ and using at most $g$ representations per target gives at least
$$
 (\eta-o(1))h
$$
distinct holes outside $A$ with more than $v\exp(L^{1/3}/2)$ completions in $B$. Each such hole admits more than $T/5$ pairwise disjoint completing pairs by greedy selection, since a fixed other site has at most three possible partners.

**Scope.** This gives a positive fraction of the ambient interval after any fixed deletion fraction below one half, with the fraction depending on the deletion margin. The holes can depend on the deletion. The argument is unconditional and applies in particular at a fixed A1 excess by price monotonicity. It does not show that a large free subset exists or that a repair has to use these holes.

The [finite check](../erdos142-binary-join/isometry_insertions.py) exhausts ordered subset pairs on six sites at three prices and 36 isometries, verifying the weighted version of (I). See [output](../erdos142-binary-join/isometry_insertions.log). The asymptotic price and density estimates are separate.
