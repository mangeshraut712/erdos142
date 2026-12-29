### Simultaneous packings across many expansions of a single rank maximum

Assume A1 failure and take the two-sided rank selection below with $V=(\log M)^b$. Write $g=r_k(n)$ and $p=1-\sigma$ as there. Let $b>1$, $1<c<b$ and $d>2b$ be fixed. Take a prime $V/16<P\le V$, put $Z=(\log n)^c$, $T=(\log n)^d$, $W=\lfloor Z/\log n\rfloor$. Assume
$$
 (g/n)(T P^2\log n)^2=o(1).
$$
This follows for triples from the density estimate used in AY.4. For other $k$ it is an explicit extra hypothesis.

For every maximum $A$ in $[0,n)$ there are $\gg T/\log T$ distinct heights $h$ and a common $Y\subseteq A$, $|Y|=(1-o(1))g$, with the following property. At each height use the AY.1 lift
$$
 B_h=\{Px+h b_i:x\in Y,\ 0\le i<P\},\qquad
 b_i=i+3P((i^2\bmod P)+4P(i^3\bmod P)).
$$
One can select $\gg gPW$ physical $k$-progressions at **every** height simultaneously, using each physical site at most $W$ times at that height. All have distinct sources within a word and no unordered source pair occurs twice anywhere, including across different heights. The constants may depend on the fixed parameters and the assumed excess. For instance $b=4,c=3,d=9$ gives order at least $g(\log n)^6$ words per height.

**Common source.** Take $Q=\lfloor n/(100TP^2\log n)\rfloor$. By (265) with cutoff one, choose $q_0\in[Q,2Q)$ coprime to $(k-1)!P$ making the source injective modulo $q_0$ after deleting $O_k(g^2n/Q^2)=o(g)$ sites. Excluding multiples of $P$ removes only $o(Q)$ candidates. Also remove the final $\lceil n/\log n\rceil$ sites of the ambient interval, costing $o(g)$ by the two-sided rank bound. Take $h=q_0t$ for every prime $T/16<t\le T$. These primes exceed $26P^2$ eventually. Since $b_i\le13P^3$, every lift fits in $[0,Pn)$ and has $P|Y|$ sites by reduction modulo $P$. Here and below the log weight of primes in $(u/16,u]$ is $\gg u$ for large $u$: the elementary lcm bounds below give this for prime powers, and higher powers cost $O(\sqrt u\log^2 u)$.

**Bounded reuse before selection.** Physical progressions have nonconstant label sequences modulo $P$, since $Y$ is free. Their source second differences equal $-hL_j$ as in (225), with $0<|L_j|\le26P^2$. Modulo $q_0$ the sources form an arithmetic progression. Its step is nonzero by injectivity and the nonzero second differences, and its first $k$ terms are distinct by coprimality. Assign a fixed ordered source pair to two distinct slots. These assignments recover the whole source word by interpolation modulo $q_0$. The first absolute second difference divided by $q_0$ is $t|L_0|$, so its only prime factor above $26P^2$ is $t$. Hence the height is unique. By AY.1 there are at most two label sequences for these oriented sources. Thus across all lifts any unordered source pair occurs in at most $2k(k-1)$ physical progressions.

**Packing within a height.** For each prime $Z/16<r\le Z$ partition the lift modulo $r$. Any free subset of the lift can have at most
$$
 r r_k(\lceil Pn/r\rceil)\le (1+o(1))Pg(r/P)^\sigma
$$
sites by this row test. The same bound holds if only progressions of step divisible by $r$ are forbidden. The ratio $(r/P)^\sigma$ tends uniformly to $a^{-(b-c)/(4k-3+b)}<1$. Thus even after removing a sufficiently small fixed fraction of the $Pg$ sites, each prime forces $\gg Pg$ progressions of step divisible by it, by deleting one site per progression. Sum with weights $\log r$. One progression contributes at most $\log(Pn)$, so $\gg PgW$ distinct progressions remain after every such removal.

Choose a maximal collection with physical site capacity $W$. If a fixed positive fraction of the sites is saturated, incidence counting gives $\gg PgW$ chosen progressions. Otherwise delete the saturated sites, using the small fraction threshold above. All remaining progressions were chosen, by maximality. This proves the same bound.

**Enforcing the global pair rule.** Join the chosen progressions across and within lifts when they share a source pair. Maximum degree is at most $D=\binom{k}{2}(2k(k-1)-1)$. Give vertices independent continuous priorities and keep each local minimum in its closed neighborhood. At a height with $F$ vertices the expected number kept is at least $F/(D+1)$ and the variance is $O_k(F)$, since indicators at distance greater than two are independent. Chebyshev and a union bound over at most $T=n^{o(1)}$ heights, each with $F\gg PgW=n^{1-o(1)}$ or larger, preserve at least half this expectation everywhere. Site capacities persist.

This strengthens the incidence demand for the encoded lifts. The labels create several defect magnitudes, not just a single odd defect. Also the physical site capacity grows, and the resulting number of pairs is still below the trivial quadratic budget. The result does not prove (259).
