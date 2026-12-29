### AU. What full interval optimality forces at a cluster boundary

For triples we can separate the freedom to change a genuine optimizer from the requirement to keep using the same sites in all its rows. The first test excludes an infinite class of configurations even if their clusters span the whole interval. The second shows a limitation of a possible construction of free competitors.

#### AU.1 · Exact counts at vacancies

Let $L\ge3$, $Q=2L-1$ and $B=\bigcup_{a\in A}(a+[L])\subseteq[N]$. Suppose the starts satisfy
$$
            |a+c-2b|\ge Q\quad (a,b,c\in A\text{ not all equal}).
                                                                  \tag{208}
$$
Repeated starts are included. Thus distinct starts are separated by at least $Q$. Every triple in $B$ lies in a single block because the offsets have second difference at most $2(L-1)$. Let
$$
  E_a(h)=\#\{(b,c)\in A^2:a+c-2b=h\},\qquad
  M_a(h)=\#\{\{b,c\}\subset A:b<c,\ b+c-2a=h\}.
$$
Write $d_B(x)$ for the number of triples created by inserting the vacant site $x$. Whenever the indicated site lies in the interval,
$$
 \begin{aligned}
 d_B(a+L)&=\lfloor L/2\rfloor+E_a(-Q)+2M_a(Q)+M_a(Q+1),\\
 d_B(a-1)&=\lfloor L/2\rfloor+E_a(Q)+2M_a(-Q)+M_a(-Q-1).
 \end{aligned}                                                   \tag{209}
$$

**Proof.** With $a+L$ as an endpoint and partners $b+v$ at the midpoint and $c+u$ at the other endpoint, $a+c-2b=-L-u+2v$. In the same block there are $\lfloor L/2\rfloor$ choices. Otherwise the only possibility is $-Q$, attained just at $u=L-1,v=0$. These give distinct sites. With $a+L$ as midpoint, the two partner starts have discrepancy $2L-u-v$ from twice $a$. Only $Q,Q+1$ are possible. The starts must differ since equal starts would have to be at distance $L$ or a half-integer from $a$. There are two offset choices in the first case and one in the second. Reflect for the other site.

**An unconditional exclusion for genuine optimizers.** Suppose $|A|\ge2$ and all the starts are congruent modulo a common integer $P\ge2L$. Then $B$ cannot optimize $C_v(N)$ at any $v>\lfloor L/2\rfloor+1$. Take the second smallest start $a$. The site $a-1$ is available even if both extremes of $B$ touch the boundary. The terms at $Q,-Q$ vanish by divisibility. In $M_a(-Q-1)$ at least one partner is below $a$, so that partner must be the smallest start and the other is determined. Equation (209) gives $d_B(a-1)\le\lfloor L/2\rfloor+1<v$. Inserting the site strictly improves the score. In particular this excludes the separated generators in AT with $k=3$ at the original large price without using their prefix placement. It also excludes general common spacings $P\ge2L$ when $L=o(v)$.

**Without a common spacing.** If $a$ is the $j$-th start in increasing order, $j\ge2$, each negative $M_a$ in (209) has at most $j-1$ pairs. Therefore every genuine optimizer of this shape must have
$$
                 E_a(Q)\ge v-\lfloor L/2\rfloor-3(j-1).          \tag{210}
$$
If the previous gap is strictly less than $2Q$, replacing $a$ in an $E_a(Q)$ solution by its predecessor makes the discrepancy strictly between $-Q$ and $Q$. By (208) all three resulting starts coincide, leaving at most one such pair. Thus for $3(j-1)<v-\lfloor L/2\rfloor-1$ the previous gap is at least $2Q$. The reflected statement holds at the upper end. For every divisor of $Q$ the pairs in (210) satisfy the same midpoint congruence simultaneously. For fixed $a$, each partner belongs to at most two ordered pairs, since either role determines the other. The requirements are pointwise. They do not assert that a general optimizer is a block union.

#### AU.2 · A sharp obstruction to periodic replacements

One might try to replace each three-site block by a free pattern chosen by its start modulo $P$. There is a sharp limitation independent of the period. Take $L=3$, $Q=5$ in (208). To each residue $i\bmod P$ assign a finite integer offset set $T_i$. Suppose that for **every** finite set of starts satisfying (208), the union of $a+T_{a\bmod P}$ is triple-free on the integer line. Then
$$
                         \sum_{i\bmod P}|T_i|\le2P.             \tag{211}
$$
The constant is attained by $T_i=\{0,1\}$ for all $i$. Thus no universal rule of this type has mean output exceeding the two sites available by ordinary deletion, even before clipping to an interval.

**Proof.** Group the displacements by the target residue instead of the start. Let $O_r=\{u:u\in T_{r-u}\}$, indices taken modulo $P$. This rearranges the individual entries bijectively. For $r+s=2t\bmod P$ and $u\in O_r,w\in O_s,v\in O_t$ one must have
$$
                           |u+w-2v|\le4.                         \tag{212}
$$
Otherwise take a target triple of residues $r,t,s$ with arbitrarily large positive step in the class $t-r\bmod P$. Subtract $u,v,w$ respectively to get three starts. The indicated ordering has discrepancy at least five, the other two choices of midpoint have discrepancies tending to infinity, and repeated-start discrepancies also tend to infinity. The resulting starts satisfy (208) but their images include the target triple.

Each nonempty $O_r$ has diameter at most two by (212) with equal residues and repeated choices. Write $z$ for the number of empty columns. If $z\ge P/3$ the bound follows. Otherwise let $D$ be the diameter of all displacements together. If $D\le2$ each original $T_i$ is a free subset of at most three consecutive sites, giving the result. Assume $D\ge3$. Translate the displacements for the following calculation so the minimum is zero. For nonempty columns write $l_r,h_r$ for their extremes. Reflect residues about a column containing $D$. At least $P-2z$ residues and their reflections are both nonempty, and on those pairs (212) gives $l_r+l_{2t-r}\ge2D-4$. Hence $\sum l_r\ge(P-2z)(D-2)$. Reflecting about a column containing zero likewise gives $\sum(D-h_r)\ge(P-2z)(D-2)$. Both sums are over the nonempty columns. Therefore
$$
 \sum_r|O_r|\le(P-z)(1+D)-2(P-2z)(D-2)
               =2P-(D-3)(P-3z)\le2P .
$$
This rules out a universal replacement rule. It allows a construction that uses additional structure of the particular starts or changes different clusters jointly.

#### AU.3 · A separate obstruction for starts divisible by five

For the critical spacing in AV one can restrict the input much more than in AU.2. Suppose that for every finite triple-free $A\subset\mathbb Z$ the union of $5a+T_{a\bmod m}$ over $a\in A$ is triple-free, with fixed period $m\ge1$ and finite integer offset sets. Then
$$
                      \sum_{i\bmod m}|T_i|\le 8m/3 .           \tag{AU3}
$$
In particular no such universal periodic rule can retain three sites per start on average, even under this restricted hypothesis. The bound is not claimed sharp.

**Proof.** Give entry $(i,u)$ the target residue $5i+u\bmod 5m$. Whenever three entries have target residues $r,t,s$ with $r+s=2t\bmod 5m$, their offsets must satisfy $u+w=2v$ in the integers. Otherwise choose a target progression with those residues and arbitrarily large step, subtract the offsets and divide by five. The resulting labels are integers of the prescribed classes. They are increasing for a large step and do not form a progression, a contradiction. Repetitions of entries are allowed in the argument. In particular equal target residues force equal offsets by taking equal endpoints. Equal offsets at the same target force equal labels modulo $m$. Thus each occupied target has a unique entry.

For each digit $j\bmod5$ let $y_j$ be the number of occupied targets in that digit divided by $m$. Write $S=\sum y_j$ and assume $S>8/3$. Within a single digit of density $y$, reflect its targets about one having the smallest offset there. At least $(2y-1)m$ occupied targets have occupied reflections in this digit. All of them must have that smallest offset by the midpoint identity. Repeating with the largest offset shows that if the two differ then $2(2y-1)\le y$. Thus every digit with density greater than $2/3$ has a unique offset.

Let $u$ and $w$ be the overall minimum and maximum offsets. They differ, since one offset allows at most $m$ entries. For the digit $j$ of either extreme, reflect about a target with that extreme offset. The other four digits pair off into two pairs, each of combined density at most one. Indeed any two reflected occupied partners must both have the extreme offset and hence digit $j$. So $y_j\ge S-2>2/3$ and this digit has a unique offset. The two extremes therefore lie in distinct digits.

Let $t$ be the digit halfway between them modulo five. Any occupied target of digit $t$ reflects the two extreme digits into one another. Their densities sum to more than one, so some occupied pair is matched. This forces its midpoint offset to be $(u+w)/2$. Also $y_t\ge S-2$ because the two reflections about the extremes pair each extreme digit with a different one of the remaining two digits other than $t$, each pair of combined density at most one. The three digits just found all have density greater than $2/3$. But a single label class cannot contain all three offsets $u,(u+w)/2,w$, by applying the hypothesis to one label. Counting entries over the $m$ classes gives at most $2m$ in these three digits, a contradiction.
