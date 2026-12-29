### CI. Distinct old centers after removing an odd defect

This section concerns triples. BC.3 counted translated centers blocked by old endpoints. We examine the remaining candidates and keep track of the old centers that obstruct their simultaneous insertion.

#### CI.1 · A rank bound on every subset

Use a free $E$ in the interval of length $n$, $g=r_3(n)$ and $d=g-|E|$. Suppose there is no $x,y,z\in E$ with $|x+z-2y|=h$ for a fixed positive odd $h$, allowing repetitions. For either sign $s\in\{-1,1\}$ let $U$ consist of the translates $x+sh$ in the interval which are outside $E$ and are not midpoints of two distinct elements of $E$. Join distinct $u,v\in U$ when $(u+v)/2\in E$, and label that edge by its center. Write $C(T)$ for the set of labels on edges internal to $T\subseteq U$. Then
$$
                            |C(T)|\ge |T|-d.                    \tag{418}
$$
Indeed $(E\setminus C(T))\cup T$ is free. A triple with one endpoint from each part gives absolute defect $h$ on undoing the translations, regardless of which part contains the center. A new center between old endpoints is excluded by definition. The other mixed case loses its center, and each part separately is free. Apply the rank bound. The argument allows other arbitrary free candidate pools whenever these same exclusions hold.

More generally, for a partition of $U$ into $b$ nonempty parts at least $b-d$ distinct labels occur on edges between parts. Apply (418) to a transversal. This has the following simultaneous consequence.

#### CI.2 · A forest with different centers

There is a forest on $U$ with at least $|U|-d$ edges having pairwise distinct labels. To prove it, write $m=|U|$ and suppose $m>d$. Let $l$ be the number of labels, at least $m-d$ by (418). Orient edges arbitrarily and represent $uv$ by the difference of its two standard basis vectors in $\mathbb R^U$. For a subset $J$ of the labels the rank of their edge vectors is $m-b_J$, where $b_J$ counts connected components including isolated vertices. Indeed the vectors sum to zero on each component in the sense of coordinate sums, and along paths they span every difference within a component. All edges between components have labels outside $J$. The partition bound gives
$$
                       m-b_J\ge |J|-(l-m+d).                     \tag{419}
$$
Add $l-m+d$ new independent coordinate vectors in a complementary space, offering all of them to each label in addition to its edge vectors. The union of the choices of any $j$ labels now has rank at least $j$.

For completeness this rank condition permits independent representatives. Induct on the number of lists, with the empty and single-list cases immediate. If a nonempty proper subfamily has rank equal to its size, solve it first and quotient by its span. The remaining rank conditions follow by adjoining that subfamily before quotienting. Otherwise select any nonzero vector from the first list and quotient by its line. Each nonempty remaining subfamily had at least one unit of slack and loses at most one rank. In both cases lift the remaining representatives. At most $l-m+d$ chosen vectors are new, leaving at least $m-d$ independent edges. A cycle would give a signed dependence, proving the assertion.

In particular the forest has at most $d$ components. Edges preserve parity. Also every clique $Q$ has distinct unordered pair sums. A repeated sum on different pairs would have four distinct sites $a,b,c,e$ with $a+b=c+e$. The three centers $(a+c)/2,(a+b)/2,(b+e)/2$ would be a nonconstant arithmetic progression in $E$. Thus $\binom{|Q|}{2}\le |E|$. When $d=1$, (418) forces the entire pool to be a clique. When $d=0$ the pool is empty by (418) on a singleton.

#### CI.3 · Application to the odd cover test

On the BF source for triples remove also a suffix ensuring both lifted rows fit at $h$, as in BC.2. Write $Y$ for the remaining subset of a maximum and $a=g-|Y|$. Let $P$ hit its actual mixed supports at this height. Then $E=Y\setminus P$ has no defect $h$ by the two lifts of BC.2, including repeated-site representations (the endpoints must differ by parity). Use $P\subseteq Y$. For either translated pool above, with $f(U)$ the maximum size of a forest with distinct center labels, we obtain
$$
                      |U|-f(U)\le a+|P|.                       \tag{420}
$$
The finite certificate is tied to the actual remaining set. In particular a cover of cost at most $s$ would require a forest with at most $a+s$ components for each sign. At an injective modulus with $q\mid h$, the same unordered pair of original endpoints cannot be used with different translated centers across the two signs or across distinct positive heights on one common source. Its midpoint residue fixes its old center uniquely, and subtracting the actual midpoint of the original endpoints recovers the signed translation. Thus these forests have distinct original endpoint pairs across the family even if the local deletions vary.

This is a necessary condition for cheap odd covers, not a lower bound on the size of either pool. Empty pools are possible. The conclusion does not prove (415) or rule out an exceptional sequence. The finite checks enumerate 966 cases for lengths four through twelve with deficit at most two, of which five require a nonempty forest. They check the positive shift, (418), the clique condition and the forest bound.
