### Full-interval deletion cost can exceed the rank deficit by an unbounded factor

For triples there is an absolute $c>0$ and infinitely many $N$ such that, writing $g=r_3(N)$, some **maximum** $A$ and positive integer $h$ give
$$
 S=(A+h)\cap[0,N),\qquad
 1\le g-|S|\le \frac{g^2}{N}\exp(-c\sqrt{\log N}),\qquad
 \min_{B\ {\rm maximum}}|S\setminus B|\ge \frac{g^2}{150N}.
$$
In particular the ratio of the necessary deletions to the size deficit is at least $\exp(c'\sqrt{\log N})$ for some $c'>0$. All interval sites are available. The conclusion is about reaching exact rank, not an arbitrary strict improvement.

**Finite translation inequality.** Assume every maximum contains zero. Let $P(T)$ be the maximum, over all maxima and shifts $1\le h\le T$, of the minimum deletion distance above. Fix a starting maximum and any collection of distinct ordered pairs $(x,y)$ of its sites below $N-3w$ with $1\le y-2x\le3w$. Write $W$ for the count and $\Delta$ for the maximum number incident to a site. Then
$$
 W\le\left(\Delta\left\lfloor\frac{3w-1}{T}\right\rfloor+6w\right)P(T).
$$
Starting at offset zero, move through offsets $s=0,T,2T,\dots<3w$. At each full step translate the current maximum by $T$, clip and choose a closest maximum. Track the original sites at their translated positions until first lost. None of the tracked sites can be clipped up to offset $3w$. Each full step therefore loses at most $P(T)$ tracked sites. All pairs touching any such loss cost at most the first term.

For each remaining pair put $t=y-2x$ and take the unique $s$ with $s<t\le s+T$. From the maximum at offset $s$, separately try the shift $h=t-s$ and a closest repair. This trial does not change the sequence of full steps. The two sites become $x+t$ and $2(x+t)$, so the repaired maximum containing zero must lose at least one. For fixed $t$ each site is in at most two such pairs. Summing $2P(T)$ over the $3w$ trials proves the inequality.

**Two simultaneous rank scales.** As below put $f(j)=\log(2^j/r_3(2^j))\le C\sqrt j$. Take $l=\lfloor\epsilon\sqrt J\rfloor$ and $b=\lceil K\sqrt J\rceil$ where $\epsilon$ is small and $K>\epsilon+C\sqrt2/\log 2+2$ is fixed. There is $J\le j\le2J$ such that
$$
 f(j)-f(j-l)\le\log(1.01),\qquad f(j)-f(j-b)\le C_1
$$
for a fixed $C_1$. Indeed for step $u=l,b$ the sum of these nonnegative differences over the interval is at most $u C\sqrt{2J}$ by telescoping. Choose $\epsilon$ small enough and then $C_1$ large enough that each test excludes less than one third of the indices.

Set $M=2^j$, $D=2^l$, $w=M/D$, $g=r_3(M)$, and take $N$ minimal with rank $g$. As below $N\ge0.98M$ eventually and all maxima contain zero. Take $T=\lceil g/D\rceil$. Since $g/M\ge\exp(-C\sqrt{2J})$ we have $T\ge2^{j-b}$. Subdivision at that shorter length gives
$$
 r_3(T)\le 2e^{C_1}Tg/M\le 4e^{C_1}g^2/(MD).
$$
This bounds clipping loss for every trial by restriction to the suffix.

**Many witnesses.** Restrict any starting maximum to $[0,N-3w)$. At most $3r_3(w)$ sites are lost. The good-cell proof below uses only this size bound and freeness, so it gives $W\ge g^2/(12D)$ by taking cells $i$ and $2i+2$. Each site has at most one partner cell per role, hence $\Delta\le2r_3(w)\le 2.02g/D$. The finite inequality gives
$$
 W\le (6.06w+6w)P(T),\qquad P(T)\ge g^2/(145M)\ge g^2/(150N).
$$
A maximizing trial has positive deficit since its clipped translate omits zero. As $D=\exp(\Theta(\sqrt{\log N}))$, the stated result follows.

[Finite check](../erdos142-binary-join/chained.py) · [Output](../erdos142-binary-join/chained.log) tracks original sites through closest repairs and verifies both charges in 190 nonempty systems. The argument does not place these lengths on a B1 exception sequence. The lower bound on absolute deletions remains below the scale $g/\log\log N$ by AY.4. In particular this rules out a uniform conversion estimate proportional to the deficit, without ruling out a sufficiently small additive loss.

