### Many distinct points with two blocking pairs on a genuine triple optimizer

First, the missing points in the rooted box below cannot by themselves improve the rank for triples. Each $x-q_\omega t_0=2x_1(\omega)-x_2(\omega)$ has blocking pair $\{x_1(\omega),x_2(\omega)\}$. These pairs are disjoint over roots and vertices. Inserting any subset therefore costs at least its size in original deletions.

Now take $k=3$ in the cube of moduli proof and choose among genuine maxima $A$ one maximizing the sum of its sites. Under its failure hypotheses, there are $\gg_\eta 2^M Dg$ distinct missing points in $[0,n)$, each with at least two blocking pairs in $A$. Each has a designated pair drawn from a source tuple and a second pair using at least one site outside that tuple. The designated pairs are distinct across the points.

**Boundary and parity.** Take $q_0$ even and congruent to one modulo $D$ and the increments even multiples of $D$. Since $D$ is odd this costs at most a constant in the cube probability estimates. Trim both ends by $4QB$ before taking physical matchings, losing $o(g)$ by the separated product estimate. Use the simultaneous pair-disjoint physical families before coloring, with $\gg_\eta Dg$ words per vertex. Write $A'$ for the remainder after the common collision deletion but before trimming.

**Midpoint exchange.** Order the endpoint sources of a selected triple as $a<c$ and write $b$ for its center source. Put
$$
 h=a+c-2b=q_v t,\qquad m=(a+c)/2=b+h/2 .
$$
The signed coefficient $t$ is determined by the modular label triple. Since $h$ is even, $m$ is integral. It lies in the interval and is absent from $A$ by freeness. Replacing $a$ by $m$ would strictly increase the sum at unchanged size, so a pair in $A\setminus\{a\}$ blocks $m$. This pair cannot be $\{b,c\}$. Otherwise $m,b,c$ in some order form a progression, which after substitution gives a nonzero translation-invariant integer relation on $a,b,c$ with coefficients at most four in magnitude. This contradicts the rigid rounds bound for large $D$. Thus in addition to $\{a,c\}$ there is an external blocker.

**No multiplicity loss beyond reversal.** If two selected midpoints coincide then
$$
 2(b-b')=q_{v'}t'-q_vt .
$$
By the common exclusions on $A'$ this forces $v=v'$, $t=t'$ and $b=b'$. The label triple is fixed up to endpoint reversal by its magnitude, so its middle row is fixed. The two words would share the physical site belonging to that middle row and source, impossible in one physical matching. Thus the midpoints are all distinct. The global pair selection already ensures the designated pairs are distinct.

One can also inspect $c'=2b-a=c-h$, in the interval by trimming. Whenever $b>a$, this point exceeds both $a$ and $b$, so separately replacing either by $c'$ forces blockers avoiding each of them. This additional observation is conditional on the order: if $b<a$ neither endpoint completion need be above its blocking pair. No extra factor is claimed.

**Limitation.** The second blocker can still share the larger endpoint $c$. The count does not imply disjoint external blockers or a contradiction to maximality. It identifies a necessary exchange obstruction on one deliberately chosen optimizer.

[Finite check](../erdos142-binary-join/double_block.py) · [Output](../erdos142-binary-join/double_block.log) cover every integral midpoint swap on maximum-sum optimizers through length 15.
