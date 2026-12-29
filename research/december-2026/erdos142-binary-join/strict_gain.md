### Many near-maximum triple-free sets resist even one-site gains

There are an absolute $c>0$ and infinitely many lengths $N$ with $g=r_3(N)$ for which at least $N^{1-o(1)}$ different free subsets $Z\subset[0,N)$ satisfy
$$
 1\le g-|Z|\le (g^2/N)\exp(-c\sqrt{\log N}),\qquad
 |Z\setminus B|\ge \exp(c\sqrt{\log N})\,(|B|-|Z|)
$$
for **every** larger triple-free $B$ on the full interval. The sets $Z$ can be chosen with pairwise intersections at most $(1/2+o(1))g$. In particular each is inclusion maximal but suboptimal. The previous conclusion for clipped translates concerned exact rank. The present $Z$ may differ from those translates.

**Many expensive shifts of one maximum.** Use the two simultaneous rank scales of the next proof, including its $M,N,D,w,T,g$ and initial collection of $W\ge g^2/(12D)$ pairs with degree $\Delta\le2.02g/D$. Write
$$
 P=\frac{g^2}{600M},\qquad K=\frac{Tg}{300M},\qquad d=r_3(T).
$$
For each maximum $A$, call $h\in[1,T]$ expensive if the clipped translate has deletion distance at least $P$ from every maximum. Some single maximum has at least $K$ expensive shifts.

Otherwise, at every current maximum there is a nonexpensive step in $[\lceil T/2\rceil,T]$ since $K\le T/300$. Starting at offset zero, choose such a step and cover the next block of offsets of that length, truncating the final block at $3w$. For a nonfinal block make the chosen step, clipping and repairing to a closest maximum. There are at most $6w/T+1\le7w/T$ blocks and at most $6w/T$ repairs. Track the original sites as below. Losses in these repairs account for at most $(6w/T)\Delta P$ pairs.

For each offset in a block try its relative shift from that block's starting maximum. A nonexpensive trial accounts for at most $2P$ surviving pairs by the endpoint argument below. An expensive trial accounts for at most $g$ pairs since $x$ determines $y$ at a fixed offset. There are at most $K$ expensive trials per block. Consequently, using $T\ge g/D$,
$$
 W\le (6w/T)\Delta P+6wP+(7w/T)Kg
 \le\left(\frac{18.12}{600}+\frac7{300}\right)\frac{g^2}{D}
 <\frac{g^2}{12D},
$$
a contradiction. Here $K=N^{1-o(1)}$ by the digit bound and the scale choices.

**From exact repair to strict improvement.** For each expensive shift of that maximum let $S$ be its clipped translate. Among all free sets on the interval maximize
$$
 |Z|-\lambda |S\setminus Z|,\qquad \lambda=2d/P.
$$
The competitor $S$ has size at least $g-d$. Every maximum scores at most $g-2d$, so $|S|\le |Z|<g$. Also $|S\setminus Z|\le P/2$ and $|Z\setminus S|\le P/2+d$. For any free $B$, optimality gives
$$
 |B|-|Z|\le\lambda(|S\setminus B|-|S\setminus Z|)\le\lambda |Z\setminus B|.
$$
Since $d\le4e^{C_1}g^2/(MD)$ and $D=\exp(\Theta(\sqrt{\log N}))$, this gives both displayed estimates with a sufficiently small common $c$. For arbitrary $B$ one also has $|B|-|Z|\le\lambda|Z\setminus B|+(1+\lambda)e_3(B)$ by deleting at most one site per triple and applying the free-set inequality.

Two different shifts of $A$ overlap in at most $g/2$ sites since the pairs of $A$ at a fixed positive difference are disjoint by triple freeness. Thus two resulting sets intersect in at most $g/2+P+2d=(1/2+o(1))g$ by $g/M\to0$. This proves distinctness.

[Finite check](../erdos142-binary-join/strict_gain.py) · [Output](../erdos142-binary-join/strict_gain.log) tests the penalized maximization, the gain inequality against every free competitor, and translate overlaps in 115 positive-distance cases. The many-shift argument is analytic. The size deficit here is already much smaller than $g/\log\log N$. This rules out bounded-size local improvement as a general route to exact rank, without excluding a procedure that stops at the accuracy required for B1.

