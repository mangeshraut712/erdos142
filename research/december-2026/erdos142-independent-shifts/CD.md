### CD. Independent parity shifts in the two rows

In CC the same shift was used twice. Using independent shifts gives three parameters. A mixed word of length at least five remembers all three, even if some indices repeat. The price of using this information is that the ordinary progressions must be controlled separately.

#### CD.1 · A finite inequality with the ordinary costs retained

Let $V$ be a subset of a free source in zero-based coordinates, and $v_a(x)=x+a(x\bmod2)$ for nonnegative even $a$. Take a finite set $I$ of such shifts and a set $H$ of positive odd heights. Assume all lifts fit in the target of length $N$. Put
$$
 T_{t,u,h}=2v_t(V)\cup(2v_u(V)+h),\quad
 B=2|V|-r_k(N),\quad c_a=|V|-r_k(v_a(V)),                      \tag{390}
$$
where $r_k(S)$ for a set means its maximum free subset size. Thus $c_a$ is the minimum ordinary cover in that row. Fix one such cover for each shift. For each $(t,u,h)\in I^2\times H$ use the target after removing those covers from their respective rows. Each surviving progression is mixed and projects to an ordered word of original indices. The hitting number of their source supports is at least
$$
                      (B-c_t-c_u)_+/2.                          \tag{391}
$$
Indeed any further source deletion costs at most two target sites, and a full cover leaves a free target. This also holds when covering just the first four or five positions, if present. For $j=4,5$ with $j\le k$ a maximal family of disjoint prefixes of length $j$ therefore has at least $(B-c_t-c_u)_+/(2j)$ members. Their full extensions need not be disjoint.

#### CD.2 · Recovering the test from a prefix

Write $x,y,z,w$ for the first four original indices in increasing **target** order. Write $a,b$ for the shifts in order of first appearance, $i$ for the initial row (zero for even), $d$ for the odd target step, and $e_x=x\bmod2$. Then
$$
 d=z-x+a(e_z-e_x)=w-y+b(e_w-e_y),\qquad
 (1-2i)h=d-2(y-x+b e_y-a e_x).                                \tag{392}
$$
This follows by subtracting entries two positions apart and then the first two entries. Both parity differences are units $\pm1$ since $d$ is odd and the shifts are even. Hence specifying $a$ determines $d,b$, then the sign determines $i$ and the magnitude determines $h$. This recovers the ordered pair $(t,u)$. If a fifth entry $v$ is present, it has the same parity as $x$ because two parity changes have occurred in its row. Thus $v-x=2d$ and no extra specification is needed.

Let $W_j$ count distinct ordered prefixes extending to actual surviving progressions across the array. For nonempty $I$,
$$
 W_4\ge \frac{|H|}{8|I|}\sum_{t,u\in I}(B-c_t-c_u)_+
       \quad(k\ge4),\qquad
 W_5\ge \frac{|H|}{10}\sum_{t,u\in I}(B-c_t-c_u)_+
       \quad(k\ge5).                                         \tag{393}
$$
Indeed count the disjoint prefix families and divide by the respective multiplicity bounds. These estimates allow repeats and require no density input.

#### CD.3 · Uniform removal of repeated words on each height list

Fix $t,u$. In a repeated word two occurrences of an index $s$ are in opposite rows, by injectivity within a row. At an odd index distance $1\le l<k$ this gives
$$
                    ld=|h+2(u-t)e_s|.                          \tag{394}
$$
The ordered pair $x,z$ determines $d$ once the initial row is given. For each choice of the initial row, $l$, $e_s$ and the sign in (394), at most one height works. Thus over all heights the sum of the numbers of distinct first-and-third pairs of repeated words is at most $8(k-1)|V|^2$, uniformly in the shifts. For each height discard the first index of each such pair from both rows. This kills every repeated word. The summed cost in **source sites** is at most the same bound. The sets discarded may differ across heights.

Consequently (393) holds for prefixes extending to words with all $k$ indices distinct if one replaces each summand $|H|(B-c_t-c_u)_+$ in its numerator by
$$
              \bigl(|H|(B-c_t-c_u)-16(k-1)|V|^2\bigr)_+.        \tag{395}
$$
This follows from (391) after charging twice the discarded count. The proof uses neither independence of rows nor an assumption that the two shifts differ.

#### CD.4 · A dichotomy on a B1 sequence

Use $L,M$ of CC.3, $H=\{1,3,\ldots,2M-1\}$, and the $M$ even shifts $2,4,\ldots,2M$. Take the same trimmed maximum $V$ as in CC.3. Then $B\ge(2-o(1))\delta g$. Call a shift cheap if $c_a\le B/4$.

* If at least half the shifts are cheap, take them as $I$. For $k\ge5$ there are at least $(1-o(1))M^3\delta g/40$ distinct ordered five-site prefixes. For $k\ge4$ there are at least $(1-o(1))M^2\delta g/16$ distinct four-site prefixes. These follow from (393). Under the additional density condition of CC.3 we have $g^2=o(M\delta g)$, so the same bounds hold for extensions with no repeated indices by (395).
* Otherwise each of more than $M/2$ shifts has ordinary cover greater than $B/4$. The first triples of its ordinary progressions have hitting number at least this large, since a cover of the triples hits all the progressions. Take a maximal disjoint family of first triples. Their absolute second difference is $2a$ by CC.1 and each triple has distinct sites. Different shifts therefore give different triples even up to reversal. This yields at least $MB/24$ distinct triples extending to ordinary progressions after their respective shifts.

Thus the mixed alternative requires many more distinct prefixes than a one-parameter test can force by counting one disjoint list per test. It remains possible that most shifts have large ordinary costs. Even in the mixed alternative, the crude upper bounds $g^4$ and $g^5$ do not contradict the displayed estimates. The two rows here are allowed to use different sources. This comparison does not supply the identical-source certificate in (259).
