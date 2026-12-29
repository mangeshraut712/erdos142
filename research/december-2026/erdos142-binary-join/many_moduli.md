### One fixed triple-free source across consecutive odd moduli

Fix $\gamma>1$, let $Q$ tend to infinity through odd integers, $L=\log\log Q$, $m=\lceil\exp(L^\gamma)\rceil$, $n=\lceil4QmL^2\rceil$. Let $J=Q^{o(1)}$ be any positive integer sequence and take $R=\lceil\exp(L^2)\rceil$. There exists **one** triple-free source of size $G=n^{1-o(1)}$ in $[0,n)$ such that for every
$$
 q_j=Q+2j,\quad 0\le j<J,\qquad h=q_j(2t+1),\quad 0\le t<m,
$$
it satisfies BF.1 separation through $R$ and admits $(1/3-o(1))G$ disjoint mixed triples per height, with no pair repeated **even across moduli**. Thus all projected flows are full up to this demand on the entire union. The heights are distinct because $2J(2m-1)<Q$ eventually. Consecutive moduli already have gcd one.

**Construction.** Put $B=\lceil\sqrt{mL}\rceil$, $C=\lceil\sqrt{2JmL}\rceil$. Use indices $z=(i,x,y)$ with $i\in\{0,1,2\}$, $x\in[0,B)^4$, $y\in[0,C)^4$ integral. Write $K=3B^4C^4$, $U=10C^2$, $w=\lfloor Q/(UK^5R^4)\rfloor$, and let $T$ be a triple-free maximum in $[0,w)$. For an integer vector $c$ of length nine with entries in $[0,Q)$ use sites
$$
 A(z,u)=c\cdot z+Q(\|x\|^2+{\bf1}_{i=2})+\|y\|^2+Uu,\qquad u\in T.
$$
Choose the entries of $c$ uniformly and independently in $[0,M)$ with $M=\lfloor Q/(10C)\rfloor$. The linear term is $O(Q)$ and all sites are $o(n)$ since $QB^2=O(QmL)$ and $C^2=Q^{o(1)}$. Both physical rows fit.

**Separation and freeness.** For $z\ne z'$ exclude choices where $A(z,0)-A(z',0)$ lies within $Uw$ of a multiple of $q_j/\gcd(q_j,b)$ for any $1\le b\le R$. Conditional on all but one coefficient with nonzero multiplier, the varying difference ranges over an interval of length $O(Q)$ with distinct integer values. Hence the probability is $O(RUw/M)$ per test. For every ordered index triple with nonzero vector second difference exclude choices with absolute site defect at $u=0$ at most $2Uw$. The same reasoning costs $O(Uw/M)$ per triple. The union costs
$$
 O((K^2JR^2+K^3)Uw/M)=o(1)
$$
since $J,C\le K$ and $Uw/M\ll C/(K^5R^4)$. Fix surviving coefficients. Within one index, nonzero site differences have magnitude below $Uw<Q/R$, giving the remaining separation and injectivity.

Any ordinary midpoint must now have index second difference zero. Write $v,p$ for its vector steps in $x,y$. Its defect before the $Uu$ terms is
$$
 Q(2\|v\|^2+{\bf1}_{\rm nonconstant\ tags})+2\|p\|^2 .
$$
The $Q$ term must vanish since $2Uw<Q$. The remaining term is below $U$, so it too must vanish by divisibility. The indices coincide, and freeness of $T$ finishes the proof.

**Simultaneous packing.** By the four-square theorem choose nonnegative integral vectors with $\|v\|^2=t$ and $\|p\|^2=j(2t+1)$. From a common $u$ and center $x,y$ use tags $0,1,2$ and coordinate pairs $(x-v,y-p),(x,y),(x+v,y+p)$. Their defect is $Q(2t+1)+2j(2t+1)=h$. Thus the two doubled endpoints and the shifted doubled center form a progression. Restrict coordinates to margins $\lceil\sqrt m\rceil$ and $\lceil\sqrt{2Jm}\rceil$ respectively. The available proportion is $1-O(L^{-1/2})$. For fixed height these words are disjoint. Any pair determines the coordinate steps by dividing differences by tag differences, hence determines $t,j$. This proves the claim since $G=K r_3(w)$ and $w=Q^{1-o(1)}$.

One can also arrange unboundedly many **prime** moduli. For example choose $J=\lceil\exp(\sqrt{\log Q})\rceil$. By the prime number theorem, partitioning $[X,2X]$ into blocks of $\lfloor\exp(\sqrt{\log X})/2\rfloor$ successive odd numbers gives some block with $\gg\exp(\sqrt{\log X})/\log X$ primes. Use its first odd number as $Q$.

**Limitation.** With $b=\lfloor n/(2w)\rfloor$ we have $b\ge K^5$ eventually, so $G/r_3(n)\le K/r_3(b)\le K^{-4+o(1)}$ by the separated product and digit bound. The moduli also occupy a vanishing fraction of the BF range. The construction excludes arguments based only on freeness, size exponent and simultaneous separation on a prescribed short block. It gives no such result for a rank optimizer or a positive proportion of moduli.

[Reduced-dimensional check](../erdos142-binary-join/many_moduli.py) · [Output](../erdos142-binary-join/many_moduli.log) uses one and three coordinates for the two squared norms. It tests the identities on two coprime moduli and four heights, independently of the asymptotic box choices.
