### CC. A larger translation array for counting actual progressions

For the incidence question in (383) we can avoid modular separation. We lose global uniqueness of marked pairs but can count disjoint full words within each test. The argument works even with a single prescribed odd height repeated in every test.

#### CC.1 · The finite comparison

Use zero-based coordinates, a free set $A$ in length $n$, and a subset $V$ far enough from the right boundary for the following two copies to fit in length $N$. For an even shift $t$ and odd $0<h<t$ put
$$
             v(x)=x+t(x\bmod2),\qquad T=2v(V)\cup(2v(V)+h).
$$
The shift preserves parity and is injective on each parity, so $|T|=2|V|$. Project every increasing $k$-term progression of $T$ onto its ordered original indices $x_0,\ldots,x_{k-1}$. Each consecutive triple has absolute second difference in
$$
             D(t,h)=\{2t,t-h,t+h\}.                            \tag{385}
$$
Indeed an even target step gives a progression of the $v(x_i)$, whose step must be odd since otherwise the original word is an ordinary progression in $A$. The parity bits alternate. For an odd target step $d$, the row labels alternate and $v(x_{i+2})-v(x_i)=d$. Thus parity bits two apart differ and their second difference is $\pm1$, while the second difference before undoing the shift is $\pm h$. This proves (385) without a modulus.

For any deletion $Z\subseteq V$, the supports of the first triples of words avoiding $Z$ have hitting number at least
$$
                     b-|Z|,\qquad b=|V|-\lfloor r_k(N)/2\rfloor. \tag{386}
$$
Deleting both copies of a cover together with $Z$ leaves a free set. This is also true if a different consecutive triple is chosen separately for every word. The estimate uses no assignment of network arcs.

#### CC.2 · Avoiding all repeated indices at low cost

If an index repeats, the step $d$ is odd and $jd=h$ for some odd $1\le j<k$, since the two occurrences must be the two different copies. In particular $x_2-x_0=d\pm t$. For fixed $h$ remove all endpoints of pairs in $A$ at distances $t\pm h/j$ over such divisors $j$. Denote this set by $E(t,h)$. Then
$$
               \sum_{t>h,\ t\ {\rm even}} |E(t,h)|
                  \le 4(k-1)\binom{|A|}{2}.                    \tag{387}
$$
Each pair and divisor permits at most two shifts, each charging both endpoints. All remaining words have $k$ distinct indices.

Let $M$ odd heights be listed with repetitions allowed, each at most $2M$. Suppose $|A|=g$ and $4(k-1)\binom g2 < M e$ for some $e>0$. For each entry choose an even $2M<t\le14M$ so all sets (385) are disjoint and $|E(t,h)|\le e$. Among $6M$ candidates fewer than $M$ fail the latter condition for the current height by (387), and at most $5(M-1)$ collide by CB.1. Thus greedy choice always succeeds. After deleting $Z$ and the test-specific $E(t,h)$, a maximal family of disjoint full supports has at least $(b-|Z|-e)/k$ members by (386). Each supplies $k-2$ different consecutive triples up to reversal, since the indices are distinct. No such triple recurs in a different test by (385). Consequently the array contains at least
$$
                  M(k-2)(b-|Z|-e)/k                            \tag{388}
$$
different triples extending to actual words. This counts triples up to reversal with the middle distinguished.

#### CC.3 · The length scale and remaining gap

Take $L=\log\log N$, $M=\lfloor n/(40L^{1+\zeta})\rfloor$ for fixed $\zeta>0$, and $V$ the part of a maximum $A$ with $2(x+14M)+2M<N$. Under the B1 gap, $b\ge(1-o(1))\delta g$ by AZ.4. The additional density input needed for (387) to allow $e=o(\delta g)$ is only $g/n=o(L^{-2-\zeta})$, since $\delta\gg1/L$. For example take $e=1+4(k-1)g^2/M$. This density condition follows from the estimate used in BF.3. With $Z$ empty, (388) is at least
$$
             (1-o(1))\frac{k-2}{40k}
                       \frac{n\delta g}{L^{1+\zeta}} .         \tag{389}
$$
If repetitions are allowed, the direct hitting estimate (386) and disjoint defect allocation require no density estimate at all.

A more local upper test follows from (386). For each test take the union of the sites of the first triples of remaining words, after deleting $Z$ and $E(t,h)$. Its size must be at least $b-|Z|-e$. Summing these sizes over the $M$ tests gives a version of (383) on this larger scale. A bound on the number of all triples in $A$ alone is insufficient. The triples have to be controlled at the prescribed defects and, for longer words, with the extension requirement. These arguments neither supply that upper estimate nor construct one common switch for (259).
